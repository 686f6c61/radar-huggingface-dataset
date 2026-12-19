# aangelakis/whisper-large-v3-turbo-el

## Resumen

`aangelakis/whisper-large-v3-turbo-el` es un ajuste fino de `openai/whisper-large-v3-turbo` para reconocimiento automatico del habla (ASR) en griego moderno. Lo ha publicado el usuario de Hugging Face aangelakis y esta entrenado sobre STOMA, un corpus de habla leida grabada en estudio con seis hablantes nativos (tres hombres y tres mujeres), 14.552 clips y unas 23 horas de audio remuestreado de 44,1 kHz a 16 kHz.

El modelo parte de la arquitectura Whisper Large v3 Turbo de OpenAI, un transformer encoder-decoder con unos 808,9 millones de parametros, y se ha especializado en transcripcion de griego limpio y leido. En el conjunto de test de STOMA (dos hablantes no vistos en entrenamiento) reduce la tasa de error de palabras (WER) del 14,84 % del modelo base al 12,83 %, es decir, unos 2,01 puntos porcentuales menos y aproximadamente un 14 % menos de errores.

Su relevancia es acotada pero clara: ofrece una alternativa abierta bajo licencia MIT para transcripcion griega en dominios de habla leida y de calidad, aunque el propio autor advierte de que no se ha evaluado en habla espontanea, ruidosa, de campo lejano o telefonica, y de que el corpus de entrenamiento cubre muy pocas voces.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Whisper Large v3 Turbo) |
| Parametros totales | 808.878.080 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | Ventana de audio de 30 s por fragmento (`chunk_length_s=30` en el ejemplo de uso); contexto de texto no disponible |
| Tipos de cuantizacion | no disponible en la informacion proporcionada (pesos en safetensors; el modelo base admite cuantizacion a 8 y 4 bits en herramientas externas) |
| Idiomas soportados | Griego (`el`) |
| Licencia | MIT |
| Formato de pesos | safetensors (libreria `transformers`) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura Whisper Large v3 Turbo: un encoder de audio que procesa espectrogramas Mel de 30 segundos y un decoder autorregresivo que genera tokens de texto, con atencion encoder-decoder estandar. El ajuste fino se realizo con `transformers` (version 5.27.0), PyTorch 2.15.0+cu132, Datasets 5.2.0 y Tokenizers 0.23.3, mediante el flujo `generated_from_trainer`.

Los hiperparametros documentados son: tasa de aprendizaje 1e-5 con planificador lineal y 500 pasos de calentamiento, 3.000 pasos de entrenamiento (unas 5 epocas), tamano de lote 4 con 4 pasos de acumulacion (lote efectivo 16), lote de evaluacion 8, optimizador AdamW fusionado con betas (0,9; 0,999) y epsilon 1e-8, semilla 42. El checkpoint seleccionado fue el paso 1.000, que alcanzo un WER del 6,67 % en el conjunto de desarrollo; a partir de ahi la perdida de entrenamiento siguio bajando (de 0,24 a 0,11) mientras el WER de desarrollo oscilaba entre el 7,08 % y el 7,70 %, senal de sobreajuste.

La particion de datos es disjunta en frases entre train, dev y test, y disjunta en hablantes entre entrenamiento y test: train y dev usan los hablantes F, M, F1 y M1, mientras que test usa F2 y M2. No se documenta el uso de RLHF, DPO ni tecnicas de decodificacion especulativa.

## Capacidades

- Transcripcion de voz a texto en griego moderno (`task: transcribe`), con soporte de la tarea de traduccion heredada del modelo base Whisper (no evaluada en este ajuste).
- Procesamiento de audio en fragmentos de hasta 30 segundos mediante `chunk_length_s=30` en el pipeline de `transformers`.
- Deteccion de idioma y fijacion explicita del idioma mediante `generate_kwargs={"language": "greek"}`.
- Generacion de marcas de tiempo a nivel de segmento (capacidad estandar de Whisper, no verificada en la model card).
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, vision, audio generativo ni modo de pensamiento; es un modelo exclusivamente de ASR.

## Casos de uso

- Transcripcion de audiolibros y locuciones de estudio: el modelo esta entrenado sobre habla leida grabada en estudio, exactamente el dominio de STOMA, por lo que es adecuado para convertir narraciones y lecturas en texto con una calidad superior al modelo base en ese registro.
- Subtitulado de contenido en griego grabado en condiciones controladas: con el pipeline de `transformers` y fragmentos de 30 segundos se pueden generar transcripciones por segmentos para videos de produccion propia.
- Creacion de corpus y datasets de texto griego: permite transcribir grabaciones de estudio para alimentar corpus lingueisticos o modelos de lenguaje en griego, siempre que se respete la licencia MIT y las condiciones de los textos fuente de terceros.
- Investigacion en ASR griego: sirve como punto de partida (checkpoint de referencia) para experimentos de ajuste fino, comparacion de metricas WER y evaluacion de tecnicas de normalizacion de texto.
- Prototipos de dictado para dominios controlados: en entornos donde el hablante y la calidad de grabacion son conocidos, puede integrarse en una aplicacion de dictado con latencia baja gracias a los 808,9 millones de parametros del modelo turbo.
- Evaluacion comparativa de modelos ASR: util como linea base afinada frente a `openai/whisper-large-v3-turbo` en pruebas internas de reconocimiento de habla griega leida.

## Benchmarks y rendimiento

Word error rate (%), menor es mejor. Calculado sin normalizacion de texto, por lo que las diferencias de mayusculas y puntuacion cuentan como errores.

| Split | Hablantes | Frases | Modelo base | Este modelo |
|---|---|---|---|---|
| STOMA dev | Vistos en entrenamiento | Reservadas | 10,73 | 6,67 |
| STOMA test | Reservados (F2, M2) | Reservadas | 14,84 | 12,83 |

En el conjunto de test, el WER baja 2,01 puntos (aproximadamente un 14 % menos de errores). El conjunto de desarrollo se uso para seleccionar el checkpoint (paso 1.000) y sus hablantes tambien aparecen en entrenamiento, por lo que su mejora mayor no se traslada a hablantes nuevos. El resultado de test cubre un unico pliegue con solo dos hablantes.

Evolucion en desarrollo (extracto de la tabla de entrenamiento):

| Paso | Epoca | Perdida de entrenamiento | Perdida de validacion | WER (%) |
|---:|---:|---:|---:|---:|
| 250 | 0,43 | 0,43 | 0,07 | 8,78 |
| 500 | 0,86 | 0,35 | 0,06 | 7,86 |
| 1000 | 1,72 | 0,24 | 0,06 | 6,67 |
| 1500 | 2,58 | 0,15 | 0,06 | 7,36 |
| 2000 | 3,44 | 0,13 | 0,06 | 7,70 |
| 3000 | 5,15 | 0,11 | 0,06 | 7,32 |

No se han publicado resultados de benchmarks estandar (como Common Voice, FLEURS o MLS) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en precision completa (fp32): aproximadamente 3,2 GB solo para pesos (808,9 millones de parametros), mas el estado de activaciones y el buffer de audio; en la practica, unos 4-6 GB.
- En fp16/bf16: aproximadamente 1,6 GB de pesos, con un total tipico de 2-4 GB de VRAM.
- GPU recomendadas: cualquier GPU con 4 GB o mas de VRAM; tarjetas de consumo como RTX 3060, RTX 4060, RTX 4090 funcionan sin problema. En GPU de datacenter (A100, H100) el modelo ocupa una fraccion minima de memoria y queda limitado por latencia, no por capacidad.
- Cabe en GPU de consumo: si, en practicamente todas las tarjetas modernas con 4 GB o mas, e incluso en CPU mediante cuantizacion.
- Opciones de despliegue: `transformers` con pipeline `automatic-speech-recognition` (metodo documentado), y en general los formatos y motores compatibles con Whisper Large v3 Turbo (por ejemplo, conversiones a GGUF para llama.cpp/whisper.cpp, aunque no se documentan en la model card).
- Latencia y throughput estimados: no disponibles en la informacion proporcionada. El tamano de repo de 22,6 GB sugiere la presencia de multiples checkpoints o artefactos de entrenamiento, no un requisito de memoria de inferencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto de audio | Idioma | WER STOMA test | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| `aangelakis/whisper-large-v3-turbo-el` | 808,9 M | 30 s por fragmento | Griego | 12,83 % | MIT | Hugging Face |
| `openai/whisper-large-v3-turbo` (base) | 808,9 M | 30 s por fragmento | Multilingue (99 idiomas) | 14,84 % | MIT | Hugging Face |
| Otros ajustes de Whisper para griego | no disponible | no disponible | Griego | no disponible | no disponible | no disponible |

El modelo base de OpenAI es el unico comparable directo documentado en la informacion proporcionada. Este ajuste mejora el WER en STOMA test en 2,01 puntos, pero no se ha comparado con el base fuera de STOMA, por lo que puede rendir peor en otros dominios o registros.

## Limitaciones y advertencias

- Los datos de entrenamiento son habla leida y limpia grabada en estudio. El rendimiento en habla espontanea, ruidosa, de campo lejano o telefonica no se ha evaluado.
- STOMA tiene solo seis hablantes (tres hombres y tres mujeres), por lo que el modelo se ha entrenado con muy pocas voces. Los acentos, dialectos y grupos de edad estan mal cubiertos.
- El modelo no se ha comparado con el base fuera de STOMA; puede ser peor que el modelo base en material distinto al del corpus de entrenamiento.
- El resultado de test procede de un unico pliegue con solo dos hablantes no vistos, lo que da una estimacion con alta varianza.
- La metrica WER se calcula sin normalizacion de texto: diferencias de mayusculas y puntuacion cuentan como errores, lo que puede inflar el WER frente a evaluaciones normalizadas.
- Riesgo de alucinacion tipico de Whisper en segmentos silenciosos o con ruido de fondo; no se documenta mitigacion especifica.
- La licencia del modelo es MIT, pero las grabaciones y anotaciones de STOMA son CC BY 4.0 y esa licencia no cubre los textos fuente de terceros, que siguen sujetos a sus terminos originales.
- Uso previsto declarado por el autor: investigacion en reconocimiento de habla griega. No hay garantias documentadas para uso comercial en produccion.
- El modelo esta limitado al griego; no se documenta soporte multilingue en este ajuste.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/aangelakis/whisper-large-v3-turbo-el
- Modelo base: https://huggingface.co/openai/whisper-large-v3-turbo
- Dataset STOMA: https://huggingface.co/datasets/aangelakis/STOMA
- Articulo de STOMA (DOI): https://doi.org/10.1007/s10579-026-09973-1
