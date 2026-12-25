# mlboydaisuke/LFM2.5-1.2B-Instruct-MLX-w4h8

## Resumen

LFM2.5-1.2B-Instruct-MLX-w4h8 es una version cuantizada en formato MLX del modelo instructivo LiquidAI/LFM2.5-1.2B-Instruct, publicada por el usuario mlboydaisuke. El modelo pertenece a la familia LFM2.5 de LiquidAI, con aproximadamente 1,2 mil millones de parametros y disenado para generacion de texto conversacional y tareas de razonamiento en entornos con recursos limitados.

La cuantizacion emplea un esquema mixto de 4 y 8 bits por peso: las capas lineales del cuerpo usan 4 bits, mientras que la embedding de tokens (y la cabeza de salida, que esta atada a la embedding) usa 8 bits, con un tamano de grupo de 32. Los tensores pequenos, como las 55 normas, se mantienen en bfloat16. El resultado es un repositorio de aproximadamente 0,8 GB, pensado para ejecutarse con mlx-lm sobre Apple silicon (y tambien comprobado en CPU x86_64 Linux).

Su relevancia reside en la comparabilidad: los anchos de cuantizacion coinciden exactamente con los de la variante int4.litertlm de litert-community y del GGUF Q4_0-head-emb-Q8_0, lo que permite comparar runtimes sobre el mismo modelo sin sesgos de compresion. Las descargas son limitadas (98 en el momento de la consulta) y no tiene likes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia LFM2.5), no disponible detalle adicional en la informacion proporcionada |
| Parametros totales | no disponible (el ID indica 1.2B, no verificado) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | MLX affine: capas lineales a 4 bits/grupo 32; embedding de tokens y salida atada a 8 bits/grupo 32; tensores pequenos (55 normas) en bfloat16 |
| Idiomas soportados | no disponible |
| Licencia | LFM Open License v1.0 |
| Formato de pesos | MLX safetensors |

## Arquitectura y entrenamiento

Esta ficha corresponde a un artefacto derivado, no a un entrenamiento nuevo. La conversión se realizó desde los ficheros de LiquidAI/LFM2.5-1.2B-Instruct en la revisión b9d816ab510f9a28dca37cb182e9da8b0226e13c, usando mlx-lm 0.32.2 con cuantización affine. Una función de predicado (`quant_predicate`) asigna 8 bits con grupo 32 a las capas que contienen `embed_tokens` o `lm_head`, y 4 bits con grupo 32 a todas las demás capas lineales; los módulos sin `to_quantized` (normas) quedan en bfloat16.

No se dispone de información sobre datos de entrenamiento, tokens procesados, composición del dataset ni si hubo RLHF o DPO, porque la model card se centra únicamente en la conversión y sus condiciones de reproducibilidad. La innovación técnica destacable en este caso es la coherencia de anchos de bits con otras distribuciones del mismo modelo dentro de edge-llm-bench, que exige que cuerpo, embedding de tokens y cabeza de salida compartan anchos para comparar runtimes.

## Capacidades

- Generación de texto y generación conversacional (pipeline text-generation), según los metadatos del repositorio.
- Funcionamiento verificado en una comprobación funcional básica: respondió correctamente cuatro preguntas cortas con mlx-lm 0.32.2 en CPU x86_64 Linux.
- Compatible con el flujo de mlx-lm (`mlx_lm.generate`) con prompt y `max-tokens`.
- Capacidades adicionales como razonamiento, código, matemáticas, tool calling, agentes, visión o audio: no disponible en la información proporcionada.
- Soporte multilingüe: no disponible; los idiomas no están listados.
- Modo de pensamiento con etiquetas think: no disponible.

## Casos de uso

- Benchmarks comparativos de runtimes en Apple silicon: el propósito declarado es comparar runtimes (MLX frente a LiteRT o llama.cpp) cuando cada distribución almacena cuerpo, embedding y cabeza al mismo ancho de bits. Se ejecutaría el modelo desde mlx-lm y se contrastaría con la variante litertlm o el GGUF equivalente de edge-llm-bench-files.
- Prototipado local de asistentes conversacionales en un Mac: un modelo de ~0,8 GB en disco se carga con `mlx_lm.generate` y permite probar prompts cortos sin servidor GPU externo.
- Evaluación de cuantización en una estación de trabajo Apple: el esquema mixto 4/8 bits permite medir el impacto de mantener la embedding en 8 bits frente a un 4 bits homogéneo, útil para decidir el formato de distribución de modelos pequeños.
- Pruebas de regresión de infraestructura MLX: aprovechar la comprobación funcional sencilla (cuatro preguntas cortas) como test de humo tras actualizar mlx-lm o el hardware.
- Generación de texto en entornos con poca VRAM o memoria unificada: al ocupar menos de 1 GB en disco, es adecuado para pruebas rápidas de generación en portátiles con Apple silicon sin requerir un servidor dedicado.
- Pérdida de alucinación en pipelines experimentales de investigación: su tamaño pequeno y ligero permiten ejecuciones repetidas y controladas dentro de estudios sobre calidad de modelos cuantizados, siempre teniendo en cuenta la licencia y los bajos datos de adopción disponibles.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El autor solo reporta una comprobación funcional: cuatro preguntas cortas respondidas correctamente con mlx-lm 0.32.2 en CPU x86_64 Linux, sin cifras de precisión ni latencia.

## Requisitos de hardware

- Huella en disco: 0,8 GB en el repositorio; el peso en memoria estará en ese orden más el overhead de creación de tensores, aunque no se ha publicado una medida exacta de VRAM.
- GPU recomendadas: Apple silicon (el destino natural de MLX); no se especifican modelos concretos como A100, H100 o RTX 4090, y MLX no es el runtime típico para GPUs NVIDIA.
- Compatibilidad con GPU consumer: cabe en cualquier Mac con Apple silicon por tamano; en tarjetas consumer de NVIDIA o AMD no se indica soporte de este formato.
- CPU: se ha probado funcionamiento en CPU x86_64 Linux con mlx-lm 0.32.2.
- Opciones de despliegue: mlx-lm 0.32.2 (`mlx_lm.generate`). No se mencionan vLLM, llama.cpp, Ollama ni TGI para esta carga; para runtimes comparables existe el GGUF Q4_0-head-emb-Q8_0 y el int4.litertlm del mismo modelo.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LFM2.5-1.2B-Instruct-MLX-w4h8 | ID indica 1.2B (no verificado) | no disponible | MLX: cuerpo 4 bits, embedding 8 bits, grupo 32 | LFM Open License v1.0 | Hugging Face, 98 descargas |
| LFM2.5-1.2B-Instruct_int4.litertlm (litert-community) | no disponible | no disponible | Int4 LiteRT, anchos coincidentes con esta distribución | LFM Open License v1.0 (presumible, no confirmado en la información) | Hugging Face |
| LFM2.5-1.2B-Instruct-Q4_0-head-emb-Q8_0.gguf (mlboydaisuke/edge-llm-bench-files) | no disponible | no disponible | GGUF Q4_0 cuerpo, Q8_0 cabeza/embedding | LFM Open License v1.0 (presumible, no confirmado) | Hugging Face |
| LiquidAI/LFM2.5-1.2B-Instruct (base, sin cuantizar) | ID indica 1.2B | no disponible | pesos originales | LFM Open License v1.0 | Hugging Face |

Las tres variantes cuantizadas comparten anchos de bits por diseño, por lo que son directamente comparables en precisión y velocidad de ejecución entre runtimes.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible en la información proporcionada.
- Riesgo de alucinación: no se han publicado evaluaciones; con 1.2B de parámetros y cuantización a 4 bits en el cuerpo, la precisión puede degradarse respecto al modelo base, aunque no hay cifras que lo confirmen.
- Limitaciones de contexto e idioma: no se especifican longitud de contexto ni idiomas soportados.
- Licencia: LFM Open License v1.0 permite copias y obras derivadas bajo las condiciones de su sección 4, que exigen entregar a cada destinatario una copia de la licencia; el uso comercial solo se autoriza a personas o entidades jurídicas con ingresos anuales inferiores a 10 millones de dólares (secciones 1 y 5). Debe leerse antes de usarlo.
- Este repositorio solo difiere del modelo fuente en la cuantización descrita; no es un modelo nuevo ni un reentrenamiento.
- El recuento de parámetros del ID no está verificado; no se debe inferir el tamaño de los pesos ni la VRAM a partir de él.
- Adopción muy baja (98 descargas, 0 likes) y sin verificación de calidad más allá de cuatro preguntas cortas; no se recomienda para producción sin evaluación propia.
- Formato MLX: no es portable directamente a runtime servidor estándar como vLLM o TGI; para ello deben usarse las variantes LiteRT o GGUF.
- No es un modelo multimodal: los metadatos solo indican text-generation.

## Enlaces

- Hugging Face: https://huggingface.co/mlboydaisuke/LFM2.5-1.2B-Instruct-MLX-w4h8
- Modelo base: https://huggingface.co/LiquidAI/LFM2.5-1.2B-Instruct
- Proyecto de comparación: https://github.com/john-rocky/edge-llm-bench
- Variante LiteRT: https://huggingface.co/litert-community/LFM2.5-1.2B-Instruct
- Variante GGUF: https://huggingface.co/mlboydaisuke/edge-llm-bench-files
- Licencia: https://huggingface.co/mlboydaisuke/LFM2.5-1.2B-Instruct-MLX-w4h8/blob/main/LICENSE
