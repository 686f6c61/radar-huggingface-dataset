# micdun/ct-dense-v1

## Resumen

ct-dense-v1 es un ajuste fino denso del modelo vision-lenguaje Qwen2.5-VL-3B-Instruct, desarrollado por el usuario micdun, orientado especificamente a la generacion de informes y hallazgos sobre tomografias computarizadas (CT). El modelo parte de la arquitectura Qwen2.5-VL de 3B parametros (3.754.622.976 pesos) y se ha entrenado con todos los pesos ajustables sobre una mezcla de tres conjuntos de datos de CT, sumando 78.136 filas y aproximadamente 290 millones de tokens.

La innovacion principal es el tratamiento de volumenes de CT como secuencias de video: los cortes axiales se empaquetan como videos de 64 slabs a 336 px y 1 fotograma por segundo, de modo que el modelo procesa el volumen de cabeza a pies de forma secuencial. Combina tareas de generacion de hallazgos, informes radiologicales, subtitulado y dialogos multi-turno sobre presencia de hallazgos, localizacion, region, trastornos y tamano.

Es relevante ahora como experimento de investigacion reproducible sobre modelos VLM pequenos aplicados a imagen medica volumetrica, aunque no ha superado ninguna evaluacion held-out y no debe usarse en contexto clinico.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer vision-lenguaje (Qwen2.5-VL), ajuste fino denso completo |
| Parametros totales | 3.754.622.976 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible (heredada de Qwen2.5-VL-3B-Instruct) |
| Tipos de cuantizacion | no disponible (pesos guardados en bf16; sin variantes GGUF/AWQ publicadas) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors |
| Modelo base | Qwen/Qwen2.5-VL-3B-Instruct |
| Tamano del repositorio | 7.5 GB |
| Entrada multimodal | Video de slabs axiales (hasta 64 a 336 px, 1 fps) e imagenes (1-16) |

## Arquitectura y entrenamiento

El modelo conserva la arquitectura de Qwen2.5-VL-3B-Instruct: un transformer multimodal con encoder de vision y LLM, cargable mediante `Qwen2_5_VLForConditionalGeneration` en `transformers`. El ajuste fino es denso (todos los pesos entrenables), con pesos maestros en float32, autocast bf16 en forward/backward y guardado final en bf16. Se entreno durante 1 epoca con AdamW, learning rate 2e-5, warmup del 10%, semilla 42, gradient checkpointing y batch efectivo de 192 (1 por GPU x 48 pasos de acumulacion x 4 GPU), completando 407 pasos de optimizador. La perdida final fue de aproximadamente 0.95 (1.07 de media en la epoca) usando la cross-entropy fusionada de Liger.

Los datos de entrenamiento combinan tres fuentes de CT: Merlin (32.349 filas de CT abdominal, hallazgos e informe), RadGenome-ChestCT sobre volumenes CT-RATE (24.128 filas con dialogos multi-turno sobre presencia, anormalidad, localizacion, region, trastornos, tamano e informe) y figuras de CT de MultiCaRe (21.659 filas de caption y hallazgos con 1-16 imagenes). No se usaron los splits de validacion. En las filas multi-turno se supervisa cada turno del asistente, enmascarando tokens de imagen y video, turnos de usuario y cabeceras de rol. La innovacion tecnica clave es la representacion del volumen CT como video de cortes axiales secuenciales.

## Capacidades

- Generacion de texto y razonamiento sobre contenido visual medico (CT).
- Subtitulado y generacion de hallazgos e informes radiologicales a partir de volumenes de CT y figuras.
- Razonamiento multi-turno: respuesta a preguntas sobre presencia de hallazgos, anormalidad, localizacion, region anatomica, trastornos y tamano.
- Procesamiento de video de slabs axiales (hasta 64 fotogramas a 336 px, 1 fps) e imagenes multiples (1-16).
- Capacidades heredadas del modelo base Qwen2.5-VL-3B-Instruct (vision general, texto, posible tool calling del base, no verificado en este ajuste).
- Capacidades multilingues: no disponibles de forma especifica para este ajuste.

## Casos de uso

- Generacion automatica de borradores de informes de CT abdominal: el modelo recibe el volumen como video de slabs axiales y produce hallazgos e informe, adecuado para experimentos de asistencia a la redaccion radiologica.
- Investigacion en report generation sobre CT de torax: aprovecha el entrenamiento con RadGenome-ChestCT para generar informes estructurados a partir de volumenes CT-RATE.
- Sistemas de pregunta-respuesta multi-turno sobre estudios CT: responde a consultas encadenadas sobre presencia de hallazgos, localizacion y tamano, util para prototipos de asistente radiologico.
- Anotacion y subtitulado de figuras de CT en articulos y publicaciones: entrena sobre MultiCaRe para generar captions de figuras con 1-16 imagenes.
- Generacion de datasets sinteticos de hallazgos para aumento de datos en investigacion de vision medica, dado su bajo coste de inferencia (3B parametros).
- Evaluacion comparativa de VLM pequenos frente a modelos mayores en tareas de CT, sirviendo como linea base reproducible con configuracion de entrenamiento documentada.
- Prototipado de pipelines de investigacion en imagen medica volumetrica tratando volumenes como video, sin necesidad de arquitecturas 3D especificas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor indica explicitamente que no se ha ejecutado ninguna evaluacion held-out; solo se reporta la perdida de entrenamiento (aproximadamente 0.95 al final, 1.07 de media en la epoca).

## Requisitos de hardware

- VRAM estimada para inferencia: en bf16, los 3.754.622.976 parametros requieren aproximadamente 7,5 GB solo para pesos, mas memoria para el encoder de vision y las activaciones de video (64 slabs a 336 px), lo que eleva el consumo practico por encima de los 10-12 GB.
- GPU recomendadas: A100 o H100 para entrenamiento y lotes grandes; para inferencia, RTX 4090 (24 GB) o GPUs profesionales con 16-24 GB.
- Cabe en GPU consumer: si, en tarjetas con 16 GB o mas (RTX 4090, RTX 4080, A4000); en GPUs de 8-12 GB puede requerir cuantizacion o reducir el numero de slabs.
- Opciones de despliegue: `transformers` (clase `Qwen2_5_VLForConditionalGeneration`); el tag `text-generation-inference` sugiere compatibilidad con TGI. No se han publicado pesos GGUF para llama.cpp u Ollama.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Especializacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ct-dense-v1 | 3,75B | no disponible | CT (informes, hallazgos) | no disponible | Hugging Face |
| Qwen/Qwen2.5-VL-3B-Instruct | 3,75B | no disponible | VLM general | no disponible | Hugging Face |
| Qwen2.5-VL-7B-Instruct | ~7B | no disponible | VLM general | no disponible | Hugging Face |

La comparativa con modelos especificos de CT (por ejemplo, variantes ajustadas sobre CT-RATE) no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo de investigacion: el autor declara explicitamente que no es para uso clinico.
- No se ha ejecutado ninguna evaluacion held-out; el rendimiento real es desconocido.
- Licencia no disponible: no puede confirmarse el uso comercial ni las restricciones derivadas del modelo base Qwen2.5-VL-3B-Instruct.
- Idiomas soportados no especificados; el entrenamiento se realizo sobre datasets en ingles presumiblemente, sin confirmacion.
- Riesgo de alucinacion en hallazgos e informes: al ser un ajuste sobre datos limitados (1 epoca, 407 pasos), puede generar hallazgos no presentes en la imagen.
- Sesgos potenciales derivados de la composicion de los datasets (Merlin, RadGenome-ChestCT, MultiCaRe) y de la poblacion de los estudios originales.
- Limitacion de contexto y de resolucion: los volumenes se reducen a 64 slabs a 336 px, lo que puede perder detalle fino.
- Restricciones de uso: no apto para diagnostico, decision clinica ni produccion sanitaria sin validacion exhaustiva.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/micdun/ct-dense-v1
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-VL-3B-Instruct
