# lEGlGnoml/Ornith-1.5-122B-NVFP4-Basalt

## Resumen

Ornith-1.5-122B-NVFP4-Basalt es un empaquetado en formato `.basalt` del modelo multimodal ornith-ai/Ornith-1.5-122B-NVFP4, publicado por el usuario lEGlGnoml. No se trata de un modelo reentrenado, sino de una conversión de formato: los pesos originales se repackean bit a bit en un único archivo de 69,2 GiB (el repositorio ocupa 74,3 GB en total) pensado para el motor de inferencia Basalt. El modelo subyacente emplea la arquitectura `qwen35moe`, un transformer de mezcla de expertos con 48 capas, 256 expertos y 8 activos por token, tamaño oculto de 3072 y una ventana de contexto de 262.144 tokens.

La relevancia de este repositorio radica en que agrupa en un solo paquete el tokenizador, la torre de visión y el drafter MTP (multi-token prediction), además de mantener la cuantización NVFP4 de los expertos enrutados del checkpoint original. Está orientado a despliegues en GPU con el runtime Basalt y licencia MIT, lo que facilita su uso tanto en investigación como en producción, siempre que se disponga del hardware y el motor adecuados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (`qwen35moe`), 48 capas, 256 expertos, 8 activos por token, hidden size 3072 |
| Parametros totales | 122B (segun el nombre del modelo; no se detalla el desglose exacto) |
| Parametros activos | No disponible (8 de 256 expertos activos por token) |
| Longitud de contexto | 262.144 tokens |
| Tipos de cuantizacion | NVFP4 (expertos enrutados y proyecciones NVFP4), FP8 E4M3 (proyecciones FP8), Q8_0 (proyecciones BF16 y tensores densos del bloque MTP), BF16 (torre de vision incluida) |
| Idiomas soportados | No disponible |
| Licencia | MIT (licencia del modelo upstream) |
| Formato de pesos | `.basalt` (Basalt model file version 2, 69,2 GiB) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura `qwen35moe`, un transformer de mezcla de expertos con 48 capas, 256 expertos por capa y 8 expertos activados por token, con un tamaño oculto de 3072. El paquete incluye además una torre de visión (0,85 GiB en BF16) y un bloque MTP (multi-token prediction) que actúa como drafter para decodificación especulativa, con sus tensores densos en Q8_0 y sus expertos enrutados redondeados a NVFP4 (1,3 GiB). La cuantización de los expertos enrutados conserva los códigos y escalas NVFP4 del checkpoint original sin modificar, repackeados bit a bit (60,8 GiB).

No se dispone de información sobre el proceso de entrenamiento del modelo base: no se indican número de tokens, composición del dataset, ni si hubo RLHF, DPO u otras técnicas de alineación. Este repositorio concreto es únicamente una conversión de formato; el autor declara explícitamente que los pesos no se reentrenaron y que no existe afiliación con Ornith ni con Qwen.

## Capacidades

- Generación de texto y razonamiento multimodal (pipeline `image-text-to-text`).
- Procesamiento de imágenes mediante la torre de visión incluida en el paquete (activable o desactivable en el runtime).
- Decodificación especulativa mediante el drafter MTP incluido (`spec` en la configuración de Basalt).
- Contexto largo de hasta 262.144 tokens, adecuado para documentos extensos y conversaciones multi-turno.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Soporte de tool calling y agentes: no disponible en la información proporcionada.
- Modo de razonamiento o etiquetas think: no disponible en la información proporcionada.

## Casos de uso

- Análisis de documentos extensos con imágenes: el modelo puede procesar hasta 262.144 tokens de contexto, lo que permite ingerir informes, contratos o expedientes completos junto con figuras y tablas escaneadas, manteniendo coherencia entre turnos.
- Atención al cliente multimodal: gestión de conversaciones multi-turno donde el usuario adjunta capturas de pantalla o fotos de productos, aprovechando la torre de visión y el contexto largo para mantener el historial de la sesión.
- Generación de código asistida: con temperatura recomendada de 0,6 para tareas de programación precisa (según la model card del modelo base), puede integrarse en asistentes de IDE o pipelines de revisión de código.
- Procesamiento de documentación técnica con diagramas: extracción de información de manuales, planos o esquemas técnicos combinando visión y razonamiento textual en un único modelo.
- Despliegue en inferencia de alto rendimiento con decodificación especulativa: el drafter MTP incluido permite acelerar la generación en el runtime Basalt, útil en servicios con requisitos de latencia ajustados.
- Investigación en cuantización NVFP4: el paquete sirve como referencia reproducible para estudiar el impacto de NVFP4 en modelos MoE de gran tamaño, ya que conserva los códigos y escalas originales sin alterarlos.
- Evaluación de formatos de empaquetado: útil para desarrolladores que quieran comparar el rendimiento del formato `.basalt` frente a GGUF o safetensors en el mismo modelo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el archivo pesa 69,2 GiB; con la reserva de VRAM configurada (256 MiB) y el modo `peer` para repartir expertos entre dos GPU, se necesita un total de al menos ~70 GiB de VRAM. La torre de visión (0,85 GiB) permanece fuera de VRAM mientras `vision` esté en `off`.
- GPU recomendadas: dos GPU con memoria agregada suficiente para 70 GiB, por ejemplo 2x A100 80GB, 2x H100 80GB o 2x RTX 6000 Ada. El modo `gpu-mode: peer` está pensado para repartir expertos entre dos tarjetas.
- Cabe en consumer GPU: no de forma individual; se requiere al menos un par de GPU de gama profesional o数据中心 con memoria agregada superior a 70 GiB.
- Opciones de despliegue: exclusivamente el motor Basalt (build que soporte packs `qwen35moe`), con configuración JSON que incluye `kv: int8`, `spec: 3`, `max-context: 262144` y `fit-max-tokens: true`. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Ornith-1.5-122B-NVFP4-Basalt (este) | 122B (MoE, 8/256 activos) | 262.144 | MIT | `.basalt` | Conversion de formato, sin reentrenamiento |
| ornith-ai/Ornith-1.5-122B-NVFP4 | 122B (MoE) | 262.144 | MIT | NVFP4 (checkpoint original) | Modelo base del que deriva este paquete |
| Otros modelos MoE de ~120B | No disponible | No disponible | No disponible | No disponible | No se dispone de datos comparables en la informacion proporcionada |

## Limitaciones y advertencias

- Este repositorio no es un modelo original: es una conversión de formato de ornith-ai/Ornith-1.5-122B-NVFP4 y no ha sido reentrenado. Cualquier limitación del modelo base se hereda íntegramente.
- El autor declara no estar afiliado con Ornith ni con Qwen; la procedencia y el mantenimiento del paquete dependen de un único usuario.
- El formato `.basalt` requiere un build específico del motor Basalt que lea packs `qwen35moe`; no es compatible con runtimes estándar como vLLM, llama.cpp u Ollama.
- Los datos de idiomas soportados no están disponibles, por lo que no se puede garantizar el rendimiento multilingüe.
- No hay información sobre sesgos, riesgo de alucinación ni evaluación de seguridad del modelo base.
- La licencia MIT permite uso comercial, pero al tratarse de una conversión de terceros conviene verificar la licencia y condiciones del checkpoint original antes de desplegar en producción.
- El tamaño del paquete (69,2 GiB) exige hardware de gama alta; no es viable en una única GPU de consumo.
- No se han publicado benchmarks que permitan validar el rendimiento tras la conversión de formato.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/lEGlGnoml/Ornith-1.5-122B-NVFP4-Basalt
- Modelo base: https://huggingface.co/ornith-ai/Ornith-1.5-122B-NVFP4
