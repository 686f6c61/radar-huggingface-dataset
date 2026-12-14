# DimQ1/alloy-asr-multilingual-onnx

## Resumen

alloy-asr-multilingual-onnx es un reconocedor de voz en streaming para diez idiomas europeos (ingles, ruso, aleman, espanol, frances, italiano, neerlandes, portugues, polaco y griego) empaquetado en un unico conjunto de ficheros ONNX de 727 MB. Lo publica el usuario DimQ1 en Hugging Face y su interes tecnico esta en que se construye sin ningun paso de entrenamiento por gradiente: combina por medios analiticos (regresion ridge, analisis discriminante lineal y minimos cuadrados) el tronco de Parakeet Ultra con la pila superior de GigaAM-v4.

El modelo parte de Parakeet-TDT-0.6B-v3 (post-entrenado como Parakeet Ultra) como tronco compartido de 20 capas, y anade un identificador de idioma dentro del propio grafo que enruta el ingles y el ruso hacia la pila superior de GigaAM-v4 y el resto de idiomas hacia las capas 20-23 y la cabeza TDT de Parakeet. Solo se ejecuta la rama seleccionada gracias a un nodo `If` de ONNX, de modo que el coste por ventana es el tronco compartido mas una unica pila superior.

La relevancia practica es doble: por un lado demuestra que se puede mejorar un idioma concreto (el ruso baja de 5,5-5,7 % a 2,66 % de WER) sin reentrenar, fusionando pesos y cabezas de dos modelos abiertos; por otro, entrega todo en ONNX Runtime para CPU en streaming, pensado para el reconocedor `ParakeetTdtRecognizer` del proyecto VoiceType / SpeechLib, con texto revisable en vivo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Hibrida: tronco Parakeet (transformer, TDT) compartido + pila superior GigaAM-v4 (RNN-T) para en/ru + capas 20-23 y cabeza TDT de Parakeet para el resto; enrutado por LDA dentro del grafo ONNX |
| Parametros totales | no disponible (repo de 0,7 GB; el modelo base Parakeet-TDT es de 0,6 B) |
| Parametros activos | no aplica (no es MoE; solo se ejecuta una rama superior por ventana) |
| Longitud de contexto | ventana de streaming de 5 s a la izquierda y 0,96 s a la derecha, paso de 0,32 s; 640 muestras por frame de salida (80 ms) sobre rejilla de 1280 muestras |
| Tipos de cuantizacion | INT4 (MatMulNBits, bloque 64) para la parte Parakeet; INT8 (bloque 128, `accuracy_level` 4) para la parte GigaAM; convoluciones pointwise reescritas como MatMul para cuantizarlas |
| Idiomas soportados | en, ru, de, es, fr, it, nl, pt, pl, el (los 25 idiomas europeos de Parakeet v3 en la rama Parakeet; en y ru por la rama GigaAM) |
| Licencia | CC-BY-4.0 (incluye textos MIT de GigaAM y Apache-2.0) |
| Formato de pesos | ONNX (`encoder-model.onnx`, `decoder_joint-model.onnx`, `nemo128.onnx`, `vocab.txt`) |

## Arquitectura y entrenamiento

El modelo es una fusion sin entrenamiento de dos reconocedores. Parakeet Ultra aporta las capas 0 a 19 como tronco compartido (cuantizadas a INT4). Sobre los frames de la capa 19 se aplica un analisis discriminante lineal con tres clases (en, ru, resto) promediado sobre la ventana de 5 s, que decide la rama. Para ingles y ruso, un adaptador ridge (contexto de un frame a cada lado) ajustado sobre audio de validacion de Common Voice 17 (CC0) transforma los frames de Parakeet en la entrada de la capa 10 de GigaAM-v4; por encima se enganchan la pila de GigaAM, su cabeza RNN-T y su tokenizador, en INT8. Para el resto de idiomas se usan las capas 20-23 y la cabeza TDT de Parakeet en INT4.

Los pasos de construccion son exclusivamente en forma cerrada: regresion ridge, LDA, asignacion y minimos cuadrados, sin ningun paso de gradiente. Ambas pilas superiores y ambos decodificadores se fusionan en un unico grafo y un unico vocabulario (8193 piezas de Parakeet mas 1024 de GigaAM, con el blank id 8192 compartido). El eje temporal de la cabeza TDT (80 ms) y el de la RNN-T (40 ms) se reconcilian dentro del grafo del decodificador. El extractor de caracteristicas es `nemo128`.

## Capacidades

- Reconocimiento de voz en streaming en ingles, ruso, aleman, espanol, frances, italiano, neerlandes, portugues, polaco y griego.
- Enrutado automatico de idioma dentro del grafo (tres clases: en, ru, resto) sin selector externo.
- Texto revisable en vivo (preview) con el reconocedor `ParakeetTdtRecognizer` de VoiceType / SpeechLib.
- Ejecucion en CPU mediante ONNX Runtime, sin GPU.
- Dos cabezas de decodificacion (TDT y RNN-T) sobre vocabulario fusionado.
- Empaquetado en un unico subdirectorio `int4-int8/` listo para descargar y usar tal cual.
- No soporta idiomas fuera de los 25 europeos de Parakeet v3 (por ejemplo chino, japones, arabe o hindi): la rama Parakeet no tiene vocabulario para ellos.

## Casos de uso

- Transcripcion en directo en CPU para aplicaciones de escritorio o servidores sin GPU: el modelo esta disenado para ONNX Runtime en CPU con ventana de 5 s y paso de 0,32 s, lo que permite subtitulado en vivo con texto revisable.
- Dictado multilingue en herramientas ofimaticas: al enrutar en/ru por GigaAM y el resto por Parakeet, un usuario que alterna espanol, ingles y ruso obtiene una sola instalacion de 727 MB en lugar de dos modelos.
- Atencion al cliente con transcripcion de llamadas en diez idiomas europeos: el bajo WER en ruso (2,66 %) y espanol (4,89 %) lo hace util para analitica de conversaciones en centros de contacto con mezcla de idiomas.
- Subtitulado de reuniones y videoconferencias: el modo streaming con contexto derecho de 0,96 s reduce la latencia perceptible y permite corregir el texto a medida que llega el audio.
- Procesado por lotes de archivos de audio en infraestructura modesta: al ser ONNX en CPU, se puede desplegar en contenedores sin acelerador y escalar horizontalmente.
- Investigacion en fusion de modelos: sirve como referencia reproducible de merging sin entrenamiento (ridge + LDA + asignacion) para experimentar con otros pares de reconocedores.
- Aplicaciones de accesibilidad (subtitulado para personas con discapacidad auditiva) en entornos donde no hay GPU disponible.

## Benchmarks y rendimiento

Resultados en Common Voice 17 TEST, streaming, CPU, 250 clips por idioma, con el arnes `WerEval parakeet --streaming` del proyecto VoiceType (paso 0,32 s, ventana 5 s izquierda / 0,96 s derecha). WER micro-promediado; entre parentesis, numero de errores.

| Idioma | Palabras | alloy (este modelo) | Parakeet Ultra FP32 | Parakeet Ultra INT4 |
|---|---:|---:|---:|---:|
| en | 2253 | 11,10 % (250) | 10,30 % (232) | 10,87 % (245) |
| ru | 2068 | **2,66 % (55)** | 5,66 % (117) | 5,51 % (114) |
| de | 2357 | 5,60 % (132) | 4,88 % (115) | 5,64 % (133) |
| es | 2391 | 4,89 % (117) | 4,68 % (112) | 4,85 % (116) |
| fr | 2619 | 7,29 % (191) | 6,95 % (182) | 7,56 % (198) |
| it | 2531 | 4,19 % (106) | 4,19 % (106) | 4,39 % (111) |
| nl | 2142 | 8,68 % (186) | 8,59 % (184) | 9,01 % (193) |
| pt | 1577 | 8,94 % (141) | 8,24 % (130) | 8,81 % (139) |
| pl | 1835 | 5,01 % (92) | 4,58 % (84) | 4,90 % (90) |
| el | 1617 | 22,26 % (360) | 21,09 % (341) | 21,89 % (354) |
| media (10 idiomas) | 21390 | 7,62 % | 7,49 % | 7,91 % |

El autor indica que la mejora en ruso es estadisticamente significativa (51 clips mejores frente a 10 peores, p < 0,001) y que el resto de idiomas queda al nivel del Parakeet Ultra INT4, con aleman y griego ligeramente por detras del FP32. Los demas idiomas de Parakeet v3 no se midieron. Las cifras de alloy proceden de ejecuciones en una CPU en reposo, segun el autor.

## Requisitos de hardware

- Inferencia en CPU con ONNX Runtime; el modelo esta pensado para CPU y no requiere GPU.
- Tamano de descarga: 727 MB (subdirectorio `int4-int8/`); el repo completo ocupa 0,7 GB.
- VRAM estimada: no aplica en el modo previsto (CPU); no se publican requisitos de memoria RAM.
- GPU recomendadas: no disponible; no se documenta despliegue en GPU.
- Cabe en cualquier equipo capaz de ejecutar ONNX Runtime en CPU con suficiente RAM para cargar los ficheros (no se especifica la cifra exacta).
- Opciones de despliegue: ONNX Runtime con el reconocedor `ParakeetTdtRecognizer` del proyecto VoiceType / SpeechLib; no se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a un modelo ASR ONNX).
- Latencia y throughput: no se publican cifras de latencia ni de throughput; solo la configuracion de streaming (paso 0,32 s, ventana 5 s / 0,96 s).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / ventana | WER ruso (CV17) | WER espanol (CV17) | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| alloy-asr-multilingual-onnx | no disponible (repo 0,7 GB) | streaming 5 s / 0,96 s | 2,66 % | 4,89 % | CC-BY-4.0 | ONNX, CPU |
| Parakeet Ultra FP32 (base) | 0,6 B (Parakeet-TDT) | no disponible | 5,66 % | 4,68 % | no disponible en la informacion | no disponible |
| Parakeet Ultra INT4 (base) | 0,6 B (Parakeet-TDT) | no disponible | 5,51 % | 4,85 % | no disponible en la informacion | no disponible |
| GigaAM-v4 (componente) | no disponible | no disponible | no disponible | no disponible | MIT | no disponible |

La comparacion directa disponible es contra Parakeet Ultra en sus variantes FP32 e INT4, que son los modelos de origen. Frente a ellos, alloy mejora el ruso de forma clara y mantiene el resto de idiomas en un rango equivalente al INT4. No se aportan datos de otros reconocedores multilingues (por ejemplo Whisper) en la informacion disponible.

## Limitaciones y advertencias

- Solo cubre los 25 idiomas europeos de Parakeet v3; no soporta chino, japones, arabe, hindi ni otros idiomas fuera de ese conjunto.
- El griego presenta un WER alto (22,26 %) y el neerlandes y el portugues superan el 8 %; no son adecuados para produccion sin revision.
- El aleman y el griego quedan ligeramente por detras del Parakeet Ultra FP32, segun el propio autor.
- Los demas idiomas de Parakeet v3 (fuera de los diez medidos) no se han evaluado.
- Las cifras de benchmark se obtuvieron en una CPU en reposo; el autor advierte de variacion entre ejecuciones, por lo que el rendimiento puede fluctuar.
- El identificador de idioma es un LDA de tres clases promediado sobre 5 s: en audio muy corto o con cambio de idioma dentro de la ventana puede enrutar mal.
- Riesgo de alucinacion y sesgos: no se documentan en la informacion disponible; al ser un modelo ASR, los errores se manifiestan como sustituciones, omisiones e inserciones de texto.
- La licencia CC-BY-4.0 permite uso comercial con atribucion; el modelo incorpora componentes con licencia MIT (GigaAM) y Apache-2.0, cuyos textos se incluyen en `licenses/`.
- Depende del reconocedor `ParakeetTdtRecognizer` de VoiceType / SpeechLib; no se documenta su uso con otros runtimes.
- El modelo no ha recibido entrenamiento adicional: su calidad esta acotada por la de los modelos de origen y por la fidelidad del adaptador ridge.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/DimQ1/alloy-asr-multilingual-onnx
- Modelo base Parakeet: https://huggingface.co/nvidia/parakeet-tdt-0.6b-v3
- Modelo base Parakeet Ultra: https://huggingface.co/moondream/parakeet-ultra
- Scripts de construccion: `tools/converters/Alloy` (`build_multi.py`) en el repositorio VoiceType (no se proporciona URL directa en la informacion disponible)
- Proyecto VoiceType / SpeechLib (arnes `WerEval parakeet`): no se proporciona URL directa en la informacion disponible
- Common Voice 17 (datos de validacion, CC0): no se proporciona URL directa en la informacion disponible
