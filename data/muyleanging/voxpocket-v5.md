# muyleanging/VoxPocket-v5

## Resumen

VoxPocket-v5 es un modelo de texto a voz (TTS) especializado en jemer (khmer) y en habla con mezcla de codigo jemer-ingles, desarrollado por el usuario muyleanging sobre el modelo base openbmb/VoxCPM1.5. Con 0,89 mil millones de parametros y una tasa de muestreo de 44,1 kHz, el modelo es capaz de sintetizar voz en jemer, jemer con palabras en ingles y ingles puro, ademas de clonar una voz a partir de un clip corto de 4 a 9 segundos y aplicar estilos emocionales o descripciones de voz.

El modelo aborda un problema concreto: la escasez de sistemas TTS de calidad para jemer, un idioma con recursos limitados. VoxPocket-v5 se entrena con 778.028 clips (unas 1.010 horas de audio unico), combinando 237 horas de habla real en jemer con unas 600 horas de habla sintetica destilada de VoxCPM2, el modelo profesor de 2,38B de parametros. La relevancia actual radica en que, segun las mediciones del autor, un modelo 2,7 veces mas pequeno supera al profesor en calidad de lectura de jemer (4,3% frente a 4,8% de error mediano de letras) con un 33% mas de velocidad y un 38% menos de consumo energetico.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | TTS basado en VoxCPM 1.5 (no se detalla la arquitectura interna en la informacion disponible) |
| Parametros totales | 801.729.856 (aproximadamente 0,89B) |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | km (jemer), en (ingles); incluye mezcla de codigo jemer-ingles |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |
| Frecuencia de muestreo de audio | 44.1 kHz |
| Libreria | voxcpm |
| Tamano del repositorio | 13.2 GB |
| Modelo base | openbmb/VoxCPM1.5 |

## Arquitectura y entrenamiento

VoxPocket-v5 parte del checkpoint anterior de VoxPocket (VoxCPM 1.5 afinado en jemer) y se somete a una pasada completa adicional de entrenamiento. Los datos de entrenamiento ascienden a 778.028 clips, equivalentes a unas 1.010 horas de audio unico (1.247 horas contando dos veces el habla real). La composicion del dataset es la siguiente: 237 horas de habla real en jemer con doble peso para preservar la naturalidad de las voces; aproximadamente 600 horas de habla sintetica generada por VoxCPM2, filtrada por un reconocedor de voz que solo conserva clips con un error de letras inferior o igual al 15%, e incluye 340 horas de nuevos datos con estilos emocionales (susurro, enfado, alegria, sorpresa, tristeza), lectura larga de varias frases y frases en jemer con palabras en ingles; y 157 horas de pares de clip de voz mas estilo para permitir cambios de tono en voces clonadas.

El entrenamiento empleo una tasa de aprendizaje de 2e-5 con calentamiento, un tamano de lote efectivo de 18 clips y 43.200 pasos. El checkpoint principal corresponde al paso 30.000, que obtuvo la mejor calidad de lectura en las pruebas del autor (3,7% de error mediano de letras), aunque los checkpoints posteriores (pasos 35.000, 40.000 y 43.200) puntuan muy cerca (4,0%). No se dispone de informacion sobre innovaciones tecnicas especificas como decodificacion especulativa o atencion lineal.

## Capacidades

- Generacion de texto a voz en jemer, en ingles y en habla con mezcla de codigo jemer-ingles.
- Clonacion de voz a partir de un clip de referencia limpio de 4 a 9 segundos, junto con la transcripcion exacta de lo que se dice en el clip.
- Control de estilo emocional mediante indicaciones entre corchetes: susurro, enfado, alegria, sorpresa, tristeza, excitacion, calma y tono de locutor de noticias.
- Diseno de voz sin clip de referencia: descripcion de la voz en corchetes (por ejemplo, mujer joven de voz clara y brillante).
- Sintesis a 44,1 kHz con salida en formato WAV.
- Tiempo hasta el primer sonido de 64 ms en modo streaming.
- No se menciona soporte de tool calling, function calling, agentes ni capacidades de vision o audio de entrada.
- No se menciona modo de razonamiento ni etiquetas think.

## Casos de uso

- Atencion al cliente automatizada en jemer: el modelo puede sintetizar respuestas habladas en jemer con una voz clonada de la marca, gestionando frases cortas que se encadenan en una conversacion multi-turno; su tiempo hasta el primer sonido de 64 ms facilita respuestas casi instantaneas.
- Locucion de noticias y contenidos informativos: con el estilo "serious and clear news-reader tone" y una voz de referencia limpia, puede generar locuciones de noticias en jemer con una calidad de lectura del 3,7% de error mediano de letras en frases de evaluacion.
- Audiolibros y lectura de parrafos: dividiendo el texto en frases y uniendo el audio resultante, el modelo puede narrar contenidos largos en jemer; la version actual lee mejor parrafos de hasta unas tres frases, aunque para parrafos muy largos (mas de 450 caracteres) se recomienda dividir.
- Contenido con mezcla de codigo jemer-ingles: adecuado para medios, publicidad o educacion donde se intercalan palabras en ingles dentro de frases en jemer, un caso frecuente en el contexto camboyano.
- Doblaje y contenido emocional: los 157 horas de pares de voz y estilo permiten que una voz clonada cambie de tono (susurro, enfado, alegria, tristeza) para doblaje de videos o audios dramatizados.
- Diseno de voces para personajes o asistentes: sin necesidad de un clip de referencia, se puede describir una voz en corchetes para generar voces de personajes en videojuegos, aplicaciones o asistentes virtuales.
- Accesibilidad y lectura de texto para personas con discapacidad visual: sintesis de textos en jemer a 44,1 kHz con un modelo de 0,89B que cabe en GPU de consumo y consume 1,9 GB de RAM de CPU.

## Benchmarks y rendimiento

Los resultados publicados por el autor se miden con el mismo clip de voz, cfg 2.0, 10 pasos y semilla 0. Un reconocedor de voz en jemer (seanghay/Qwen3-ASR-0.6B-Khmer) transcribe el audio generado y se cuentan los errores de letras en jemer (menor es mejor). Las frases de prueba no se usaron en entrenamiento.

| 40 frases reservadas | Error mediano | Error medio | Frases con mas del 10% de errores |
|---|---|---|---|
| VoxPocket (esta version) | 4,3% | 6,1% | 8 / 40 |
| VoxPocket (version anterior) | 6,6% | 7,2% | 10 / 40 |
| VoxCPM2 (2,38B) | 4,8% | 7,0% | 12 / 40 |

En una segunda maquina, la misma prueba da 3,7% (paso 30.000) frente a 5,1% de la version anterior.

| En 1x NVIDIA GeForce RTX 5090 | VoxPocket | VoxCPM2 |
|---|---|---|
| Parametros | 0,89B | 2,38B |
| Velocidad | 3,6x tiempo real | 2,7x |
| Tiempo hasta el primer sonido (streaming) | 64 ms | 77 ms |
| Memoria GPU maxima (texto corto / largo) | 3,8 / 6,3 GB | 6,5 / 8,9 GB |
| Potencia de GPU al hablar | 173 W | 205 W |
| Energia por minuto de habla | 0,80 Wh | 1,29 Wh |
| RAM de CPU | 1,9 GB | 3,1 GB |

Checkpoints alternativos del propio modelo:

| Carpeta | Paso de entrenamiento | Error mediano de letras |
|---|---|---|
| (principal) | 30.000 | 3,7% |
| checkpoints/step-35000 | 35.000 | 4,0% |
| checkpoints/step-40000 | 40.000 | 4,0% |
| checkpoints/final-43200 | 43.200 (final) | 4,0% |

## Requisitos de hardware

- VRAM estimada para inferencia: 3,8 GB de pico en texto corto y 6,3 GB en texto largo, medidos en una RTX 5090 con el modelo en su configuracion evaluada.
- GPU recomendadas: cualquier GPU con al menos 6-8 GB de VRAM; el autor midio en una NVIDIA GeForce RTX 5090. No se han publicado mediciones en A100, H100 ni RTX 4090.
- Cabe en GPU de consumo: si, segun los datos de memoria de la RTX 5090 (3,8-6,3 GB de pico); no se especifican modelos concretos de gama media o baja.
- RAM de CPU: 1,9 GB.
- Opciones de despliegue: la model card muestra uso mediante la libreria voxcpm (VoxCPM.from_pretrained con hf_model_id y load_denoiser=False). No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 3,6x tiempo real y 64 ms hasta el primer sonido en streaming, medidos en RTX 5090.

## Comparativa con modelos similares

| Modelo | Parametros | Idiomas | Error mediano de letras (jemer) | Velocidad | Memoria GPU pico (corto/largo) | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|---|
| VoxPocket-v5 | 0,89B | km, en | 4,3% | 3,6x tiempo real | 3,8 / 6,3 GB | apache-2.0 | Hugging Face |
| VoxCPM2 | 2,38B | no disponible | 4,8% | 2,7x tiempo real | 6,5 / 8,9 GB | no disponible | modelo profesor citado por el autor |
| VoxPocket (version anterior) | no disponible | km, en | 6,6% | no disponible | no disponible | no disponible | version previa del mismo autor |

No se dispone de datos de otros modelos TTS comparables en jemer en la informacion proporcionada.

## Limitaciones y advertencias

- En parrafos muy largos (mas de 450 caracteres) el modelo comete muchos errores y VoxCPM2 es mejor en ese escenario; se recomienda dividir el texto en frases y unir el audio.
- La calidad de la clonacion depende de que el clip de referencia sea limpio y de 4 a 9 segundos, y de que se proporcione la transcripcion exacta de lo que se dice en el clip.
- Las palabras duplicadas con el signo jemer de repeticion deben escribirse desarrolladas o expandirse en un paso previo de texto.
- Riesgo de alucinacion y sesgos: no se documentan en la informacion disponible; al ser un modelo TTS, el riesgo se centra en errores de pronunciacion o prosodia, no en contenido generado.
- La evaluacion de calidad se basa en un reconocedor de voz automatico (Qwen3-ASR-0.6B-Khmer) y en frases reservadas del propio autor; no hay evaluaciones independientes publicadas.
- Parte del entrenamiento usa habla sintetica generada por VoxCPM2, lo que puede introducir artefactos heredados del modelo profesor.
- Licencia apache-2.0: permite uso comercial, pero conviene revisar las condiciones del modelo base openbmb/VoxCPM1.5 y del dataset asociado.
- El identificador del modelo en la model card (muyleanging/VoxPocket-TTS-Khmer) difiere del ID del repositorio (muyleanging/VoxPocket-v5), lo que puede afectar a la carga directa con from_pretrained.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/muyleanging/VoxPocket-v5
- Demo en Hugging Face Spaces: https://huggingface.co/spaces/muyleanging/VoxPocket-TTS-Demo
- Dataset de entrenamiento: muyleanging/VoxPocket-TTS-Khmer-Data-Preview (referenciado en la model card; no se proporciona URL directa)
- Modelo base: openbmb/VoxCPM1.5 (referenciado en los metadatos; no se proporciona URL directa)
- Reconocedor usado en la evaluacion: seanghay/Qwen3-ASR-0.6B-Khmer (referenciado en la model card; no se proporciona URL directa)
