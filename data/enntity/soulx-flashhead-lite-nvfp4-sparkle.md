# Enntity/SoulX-FlashHead-Lite-NVFP4-Sparkle

## Resumen

SoulX-FlashHead-Lite-NVFP4-Sparkle es un paquete de inferencia publicado por Enntity que adapta el modelo generativo de talking-head SoulX-FlashHead 1.3B (Lite), desarrollado originalmente por Soul AI Lab, para ejecutarse sobre una única NVIDIA DGX Spark mediante el runtime Glitter del propio autor. El modelo transforma audio de voz en vídeo facial en tiempo real: recibe una señal de habla y genera fotogramas sincronizados de un rostro, lo que lo sitúa en la categoría de sistemas audio-to-video para avatares parlantes.

La contribución de este repositorio no es un nuevo entrenamiento, sino una conversión a NVFP4 (formato de cuantización de 4 bits de NVIDIA) junto con la compilación de los codificadores y decodificadores asociados como motores TensorRT. El paquete incluye el modelo de vídeo cuantizado, un codificador de audio wav2vec2-base-960h en FP16, y los codificadores y decodificador VAE de LTX-Video 0.9. El conjunto ocupa 2,4 GB y está pensado para el hardware GB10 de la DGX Spark.

Es relevante porque demuestra la viabilidad de ejecutar generación de vídeo facial en un dispositivo de borde con aceleración TensorRT y cuantización de 4 bits, con una latencia declarada de 424 ms por bloque de 24 fotogramas. No obstante, su uso está restringido a investigación: los componentes de LTX-Video 0.9 imponen la licencia RAIL-M, que prohíbe el uso comercial sin autorización de Lightricks.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo de difusion para generacion audio-a-video (talking-head); componentes VAE de LTX-Video 0.9 y codificador wav2vec2-base-960h |
| Parametros totales | 1,3 mil millones (modelo base SoulX-FlashHead 1.3B Lite) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de video, no de texto) |
| Tipos de cuantizacion | NVFP4 para el modelo de video; FP16 para codificador de audio y VAE (motores TensorRT) |
| Idiomas soportados | no disponibles |
| Licencia | Apache 2.0 (modelo de video y codificador de audio) + LTX Video 0.9 RAIL-M (decodificador y codificadores de video), solo uso academico/investigacion |
| Formato de pesos | `.glit` (NVFP4), `.plan` (motores TensorRT 10.13.3.9), manifiesto `sparkle.json` |

## Arquitectura y entrenamiento

El modelo subyacente, SoulX-FlashHead 1.3B, es un sistema generativo de difusión para síntesis de vídeo facial condicionado por audio. La arquitectura combina un codificador de audio wav2vec2-base-960h que extrae representaciones del habla, un modelo de difusión de 1.3 mil millones de parámetros que genera los fotogramas, y un VAE de LTX-Video 0.9 que codifica y decodifica el espacio latente visual. En esta conversión, el modelo de difusión se cuantiza a NVFP4 y los componentes auxiliares se compilan como motores TensorRT optimizados para la GPU GB10.

No se dispone de información sobre el dataset de entrenamiento, el número de tokens o muestras, ni sobre si se aplicaron técnicas de RLHF o DPO. La model card del repositorio no documenta el proceso de entrenamiento original, solo la conversión e integración con Glitter. La innovación técnica destacable de este paquete es la compilación de los codificadores VAE a 9 y 33 fotogramas como motores TensorRT separados, lo que permite codificar retratos y clips de movimiento de avatares, y la cuantización NVFP4 del modelo de difusión para reducir el uso de memoria y acelerar la inferencia en hardware de borde.

## Capacidades

- Generación de vídeo facial a partir de audio de voz (audio-to-video) con sincronización labial.
- Síntesis de avatares parlantes a partir de un retrato y clips de movimiento.
- Codificación de retratos (9 fotogramas) y de clips de movimiento (33 fotogramas) mediante VAE de LTX-Video.
- Generación de vídeo a 25 fotogramas por segundo en bloques de 24 fotogramas (0,96 s de vídeo).
- Inferencia acelerada con TensorRT y cuantización NVFP4 en GPU GB10.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso ni multilingüismo textual.

## Casos de uso

- Investigación en síntesis de avatares parlantes: el modelo permite generar vídeo facial sincronizado con audio para estudios académicos sobre generación de habla visual, aprovechando su licencia de investigación y su ejecución en un único dispositivo.
- Prototipado de asistentes virtuales con rostro: integrado en SparkLive, puede alimentar demos de atención al cliente con avatar animado en tiempo real, con latencia de 424 ms por bloque.
- Generación de contenido divulgativo: creación de vídeos explicativos con un presentador sintético a partir de un retrato y una locución, útil para producción de material educativo sin equipo de grabación.
- Pruebas de sincronización labial: evaluación de algoritmos de lip-sync comparando el audio de entrada con los fotogramas generados, gracias a la separación entre codificador de audio y modelo de difusión.
- Demostración de inferencia en el borde: validación de pipelines de vídeo generativo en hardware DGX Spark con cuantización NVFP4, como referencia para despliegues en dispositivos con recursos limitados.
- Investigación sobre compresión de modelos generativos de vídeo: análisis del impacto de la cuantización de 4 bits en la calidad visual de talking-heads, comparando con el modelo base en FP16.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo aporta datos de latencia: 424 ms por bloque de 24 fotogramas (0,96 s de vídeo a 25 fps) en una DGX Spark con otros cinco modelos cargados en el mismo proceso, de los cuales 285 ms corresponden a los cuatro pasos de difusión y 139 ms al decodificador.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; el paquete ocupa 2,4 GB en disco y está cuantizado a NVFP4 para reducir memoria, pero se desconoce el consumo en ejecución.
- GPU recomendada: NVIDIA DGX Spark con GPU GB10, única plataforma soportada.
- Los motores TensorRT se compilaron con TensorRT 10.13.3.9 (imagen `nvcr.io/nvidia/pytorch:25.10-py3`) y no cargan en otras GPU ni en otras versiones de TensorRT.
- No cabe en GPU de consumo convencionales (RTX 4090, etc.) porque los motores están compilados específicamente para GB10.
- Despliegue mediante el runtime Glitter (`glitter install flashhead`) y el proyecto SparkLive.
- Latencia: 424 ms por bloque de 24 fotogramas (0,96 s de vídeo a 25 fps) en DGX Spark con cinco modelos adicionales cargados.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SoulX-FlashHead-Lite-NVFP4-Sparkle | 1,3 B | no disponible | 424 ms/bloque de 24 fotogramas en DGX Spark | Apache 2.0 + LTX RAIL-M (solo investigacion) | Hugging Face (Enntity) |
| SoulX-FlashHead 1.3B (base) | 1,3 B | no disponible | no disponible | no disponible | Hugging Face (Soul-AILab) |
| Alternativas de talking-head audio-to-video | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks ni de especificaciones de modelos comparables en la información proporcionada, por lo que la comparación cuantitativa no es posible.

## Limitaciones y advertencias

- Uso exclusivamente académico o de investigación: el decodificador y los codificadores VAE provienen de LTX-Video 0.9, cuya licencia RAIL-M prohíbe el uso comercial sin autorización de Lightricks.
- Restricciones éticas de la licencia RAIL-M: no suplantar la identidad de personas sin consentimiento y declarar que el contenido es generado por máquina.
- Los motores TensorRT están compilados para GB10 y TensorRT 10.13.3.9; no son portables a otras GPU ni versiones.
- No se incluyen avatares en el paquete; es necesario generarlos con el estudio de SparkLive.
- No hay información sobre sesgos, riesgo de alucinación visual, calidad en distintos idiomas ni robustez ante audio ruidoso.
- El repositorio no registra descargas ni likes, y su fecha de creación es reciente, por lo que no hay validación comunitaria.
- La licencia combinada (Apache 2.0 + RAIL-M) exige revisar `LICENSE.md` y `NOTICE` para conocer los cambios introducidos por Enntity.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Enntity/SoulX-FlashHead-Lite-NVFP4-Sparkle
- Modelo base: https://huggingface.co/Soul-AILab/SoulX-FlashHead-1_3B
- Runtime Glitter: https://github.com/Enntity/glitter
- Proyecto SparkLive: https://github.com/Enntity/sparklive
