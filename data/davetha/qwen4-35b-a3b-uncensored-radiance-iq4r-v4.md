# davetha/Qwen4-35B-A3B-Uncensored-Radiance-IQ4R-V4

## Resumen

Qwen4-35B-A3B-Uncensored-Radiance-IQ4R-V4 es una cuantizacion de cuatro bits del modelo OpenUncensored/Qwen4-35B-A3B-Uncensored, un derivado del Qwen4-35B-A3B al que se le ha aplicado una ablacion direccional de rango 2 para reducir los rechazos. El autor de la cuantizacion es davetha, que la publica como contenedor en formato Radiance (IQR-V4), un esquema de compresion orientado a hardware AMD ROCm y RDNA4. El modelo base lo desarrolla OpenUncensored bajo licencia Apache-2.0.

La relevancia de esta publicacion es doble. Por un lado, demuestra un pipeline de cuantizacion especifico para GPUs de consumo con 32 GB de VRAM, con el objetivo declarado de servir un modelo MoE de 35B parametros totales a aproximadamente 200K tokens de contexto en una sola tarjeta (`tp: 1`). Por otro, forma parte de la familia de variantes "abliterated" que eliminan la capa de rechazo del modelo original, lo que plantea consideraciones de uso que se detallan en la seccion de limitaciones.

El estado de la publicacion es "en progreso": el autor indica que los resultados de rechazos, la divergencia KL frente al modelo bf16 y las cifras de velocidad se publicaran cuando la cuantizacion este terminada. En el momento de redactar esta ficha no hay descargas ni likes, y no se han publicado resultados de evaluacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (mixture of experts) derivada de Qwen4-35B-A3B; cuantizacion Radiance IQR-V4 |
| Parametros totales | 35B (heredado del modelo base Qwen4-35B-A3B) |
| Parametros activos | 3B (heredado del modelo base Qwen4-35B-A3B) |
| Longitud de contexto | ~200K tokens (objetivo declarado del contenedor Radiance) |
| Tipos de cuantizacion | IQR-V4: trellis de 4 bits para expertos (ajustado con GPTQ), trellis de 5 bits para las entradas mas anchas del tronco, int8 en el resto, tabla n-gram en RAM del host |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | Contenedor Radiance (IQR-V4); no es safetensors ni GGUF |

## Arquitectura y entrenamiento

El modelo base es un transformer con arquitectura de mezcla de expertos (MoE) de 35B parametros totales y 3B activos por token, segun la nomenclatura A3B. Sobre ese modelo, OpenUncensored aplica una ablacion direccional de rango 2, una tecnica de edicion de pesos que proyecta fuera del espacio de activaciones las direcciones asociadas a respuestas de rechazo, sin reentrenamiento adicional. Esta variante se publica bajo Apache-2.0.

La cuantizacion de davetha emplea el esquema Radiance IQR-V4: los expertos se comprimen en trellis de 4 bits ajustados mediante GPTQ, las entradas mas anchas del tronco usan trellis de 5 bits e int8 en el resto de tensores. Ademas, se mantiene una tabla n-gram en la RAM del host. El autor declara que sigue la misma receta que su variante previa davetha/Qwen4-35B-A3B-Radiance-IQ4R-V4. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo etapas de RLHF o DPO en el modelo original.

## Capacidades

- Generacion de texto y razonamiento multi-turno, heredados del modelo base Qwen4-35B-A3B.
- Capacidad de mezcla de expertos con 3B parametros activos, lo que reduce el coste computacional por token frente a un modelo denso de 35B.
- Ventana de contexto de aproximadamente 200K tokens en el contenedor Radiance, adecuada para documentos largos y conversaciones extensas.
- Respuestas a peticiones que el modelo original rechazaria, como consecuencia de la ablacion direccional de rango 2.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Capacidades de agente y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible en la informacion proporcionada.
- Capacidades especiales (modo thinking, vision, audio): no disponible en la informacion proporcionada.

## Casos de uso

- Despliegue en una unica GPU de 32 GB: el contenedor esta disenado explicitamente para `tp: 1` en una tarjeta de 32 GB, lo que permite servir un MoE de 35B sin infraestructura multi-GPU. Es adecuado para laboratorios y desarrolladores con estaciones de trabajo AMD ROCm.
- Analisis de documentos extensos: con aproximadamente 200K tokens de contexto, el modelo puede procesar contratos, informes o bases de codigo completas en una sola pasada, manteniendo coherencia entre secciones.
- Investigacion sobre alineacion y rechazo: al ser una variante abliterated, sirve para estudiar como la ablacion direccional afecta a la tasa de rechazos y a la calidad general, comparando con el modelo base.
- Evaluacion de tecnicas de cuantizacion: el esquema IQR-V4 con trellis de 4 y 5 bits y GPTQ es un caso de estudio para medir la perdida de calidad frente al bf16 mediante divergencia KL, metrica que el autor se compromete a publicar.
- Prototipado de asistentes conversacionales sin filtros: en entornos controlados de investigacion donde se necesita estudiar el comportamiento del modelo ante peticiones diversas sin la capa de rechazo.
- Pruebas de rendimiento en hardware RDNA4: el contenedor esta etiquetado para ROCm y RDNA4, por lo que es util para validar el rendimiento de Radiance en GPUs AMD de consumo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor indica que los resultados de rechazos (con juez estricto, donde las respuestas sustitutivas cuentan como fallos), la divergencia KL frente al modelo bf16 y las cifras de velocidad se publicaran cuando la cuantizacion este completada.

## Requisitos de hardware

- VRAM estimada: el contenedor esta pensado para una GPU de 32 GB; la tabla n-gram se aloja en la RAM del host, por lo que se requiere memoria del sistema adicional no cuantificada.
- GPU recomendadas: tarjetas AMD con 32 GB de VRAM y soporte ROCm/RDNA4, segun las etiquetas del autor. No se especifican modelos Nvidia.
- GPU de consumo: si, en tarjetas de 32 GB; no cabe en GPUs de 24 GB o menos segun el diseno declarado.
- Opciones de despliegue: Radiance (codeberg.org/StillDeadcode/radiance), requiriendo el soporte de Qwen4 incluido en el PR 801. No se menciona compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Estado |
|---|---|---|---|---|---|
| davetha/Qwen4-35B-A3B-Uncensored-Radiance-IQ4R-V4 | 35B totales / 3B activos | ~200K | IQR-V4 (4/5 bits + int8) | Apache-2.0 | En progreso, sin benchmarks |
| davetha/Qwen4-35B-A3B-Radiance-IQ4R-V4 | 35B totales / 3B activos | no disponible | IQR-V4 | no disponible | Receta previa del mismo autor |
| OpenUncensored/Qwen4-35B-A3B-Uncensored | 35B totales / 3B activos | no disponible | bf16 | Apache-2.0 | Modelo base sin cuantizar |
| Qwen4-35B-A3B (original) | 35B totales / 3B activos | no disponible | bf16 | no disponible | Modelo de referencia con rechazos |

## Limitaciones y advertencias

- El modelo ha sido sometido a una ablacion direccional de rango 2 que elimina parte de la capa de rechazo; el autor advierte explicitamente que cumplira peticiones que el original rechaza y que la responsabilidad de uso recae en el usuario.
- No se han publicado metricas de rechazos, divergencia KL ni velocidad, por lo que no es posible cuantificar la perdida de calidad frente al bf16.
- La cuantizacion de 4 bits en los expertos puede degradar tareas de razonamiento fino y matematicas; no hay datos que lo confirmen o descarten.
- El despliegue depende de Radiance y de un PR especifico (801) para el soporte de Qwen4; no hay compatibilidad declarada con ecosistemas como vLLM o llama.cpp.
- La tabla n-gram en RAM del host anade un requisito de memoria del sistema no especificado.
- Riesgo de alucinacion: no documentado para este modelo; el modelo base Qwen4-35B-A3B no aporta datos en la informacion disponible.
- Idiomas soportados: no disponible; no se puede confirmar el rendimiento multilingue.
- La licencia Apache-2.0 permite uso comercial, pero la ausencia de evaluaciones de seguridad y la naturaleza sin filtros del modelo desaconsejan su uso en produccion orientada a usuarios finales sin moderacion adicional.
- El estado "en progreso" implica que los artefactos pueden cambiar; no se debe tratar como una version estable.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/davetha/Qwen4-35B-A3B-Uncensored-Radiance-IQ4R-V4
- Modelo base: https://huggingface.co/OpenUncensored/Qwen4-35B-A3B-Uncensored
- Variante previa del mismo autor: https://huggingface.co/davetha/Qwen4-35B-A3B-Radiance-IQ4R-V4
- Repositorio Radiance: https://codeberg.org/StillDeadcode/radiance
- PR de soporte Qwen4 en Radiance: https://codeberg.org/StillDeadcode/radiance/pulls/801
- Comunidad Launch80 (Discord): https://discord.gg/launch80
