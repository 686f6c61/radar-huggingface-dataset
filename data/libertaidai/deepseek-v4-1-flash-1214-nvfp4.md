# LibertAIDAI/DeepSeek-V4.1-Flash-1214-NVFP4

## Resumen

DeepSeek-V4.1-Flash-1214-NVFP4 es una cuantización NVFP4 del modelo multimodal `deepseek-ai/DeepSeek-V4.1-Flash-1214`, publicada por el usuario LibertAIDAI. Se trata de un checkpoint de arquitectura MoE (mezcla de expertos) con torre de visión, orientado a tareas image-text-to-text y conversacionales, y empaquetado para su uso con vLLM en GPU NVIDIA Blackwell. El repositorio ocupa 399,51 GiB repartidos en 48 shards, frente a los 475,24 GiB del modelo base.

La publicación destaca por su enfoque de transcodificación sin pérdida: los expertos enrutados, que DeepSeek distribuye en MXFP4, se reexpresan a NVFP4 manteniendo intactos los códigos de 4 bits y recalculando únicamente las escalas de bloque. El resto de tensores (atención, expertos compartidos, embeddings, torre de visión, router y cabezal de salida) se conserva byte a byte respecto al modelo original. El resultado es un checkpoint con el mismo esquema de configuración y layout de tensores que la versión NVFP4 de NVIDIA.

Es relevante ahora porque reduce el espacio en disco en unos 75 GiB y habilita kernels FP4 en Blackwell, aunque con una salvedad importante: al no existir calibración de activaciones para la revisión 1214, todas las proyecciones de expertos enrutados llevan `input_scale = 1.0` (centinela W4A16), lo que obliga a ejecutar en modo weight-only.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE multimodal (transformer con torre de visión y expertos enrutados), layout DeepSeek V4.1 |
| Parametros totales | no disponible (el recuento del Hub no está verificado) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | NVFP4 (expertos enrutados), MXFP4 (tablas Engram y expertos MTP/DSpark), FP8 E4M3 (atención, expertos compartidos, proyecciones Engram), BF16 (embeddings, cabezal, torre de visión, router), F32 (normas, parámetros mHC) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (48 shards, 188.245 tensores, 399,51 GiB), librería vllm |

## Arquitectura y entrenamiento

El modelo base es un MoE multimodal de DeepSeek con 40 capas de expertos enrutados (384 expertos por capa, proyecciones w1/w2/w3), expertos compartidos, tablas Engram en las capas 1 y 14, expertos MTP/DSpark en 3 capas de 128 expertos, torre de visión con aligner, router y mecanismos de atención con bloques de cuantización 32×32. El checkpoint cuantizado no aporta datos sobre el entrenamiento del modelo base (número de tokens, composición del dataset, RLHF/DPO), por lo que esa información no está disponible.

La innovación técnica de esta publicación es la transcodificación MXFP4 → NVFP4 de los expertos enrutados. Los bloques NVFP4 de 16 elementos refinan los bloques MXFP4 de 32, y toda escala E8M0 (potencia de dos) es representable exactamente como E4M3 multiplicado por una escala global de potencia de dos, de modo que los códigos de 4 bits se preservan sin error. Cada peso se reconstruye como `w[r,c] = E2M1[code[r,c]] * weight_scale[r, c//16] * weight_scale_2`, con `weight_scale_2 = 2^(mayor exponente de bloque de origen − 8)` compartido entre w1 y w3 de cada experto. Las tablas Engram sí se almacenan en MXFP4 con pérdida (coseno 0,9934 frente a la fuente FP8). Las escalas de activación `input_scale` son 1.0 en las 46.080 proyecciones de expertos enrutados, lo que selecciona kernels MoE weight-only.

## Capacidades

- Generación de texto conversacional multi-turno.
- Comprensión de imágenes y texto combinados (pipeline image-text-to-text) mediante torre de visión y aligner.
- Razonamiento y matemáticas: no hay datos específicos publicados en la información disponible.
- Generación de código: no hay datos específicos publicados en la información disponible.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponible.
- Modo de razonamiento con etiquetas think: no disponible.
- Ejecución en GPU Blackwell con kernels FP4 a través de vLLM.

## Casos de uso

- Asistente multimodal de atención al cliente: el modelo acepta entradas de imagen y texto, por lo que puede gestionar conversaciones donde el usuario adjunta capturas de pantalla o fotos de productos; la ventana de contexto exacta no está documentada.
- Análisis de documentos con imágenes: extracción de información de facturas, informes o gráficos combinando la torre de visión con la generación de texto del modelo.
- Despliegue en clústeres Blackwell con vLLM: el checkpoint está empaquetado para vLLM con layout compatible con `nvidia/DeepSeek-V4.1-Flash-NVFP4`, lo que simplifica la integración en infraestructura existente.
- Evaluación de cuantizaciones FP4: sirve como referencia para comparar el impacto de NVFP4 frente a MXFP4 y FP8 en un MoE grande, dado que los pesos de los expertos son bit-exactos.
- Investigación en eficiencia de inferencia: permite medir el rendimiento de kernels weight-only (`--moe-backend marlin`) frente a kernels W4A4 en Blackwell.
- Prototipado de aplicaciones conversacionales con imágenes: el pipeline image-text-to-text y la licencia MIT facilitan pruebas y desarrollo sin restricciones comerciales.
- Base para futuras revisiones W4A4: cuando existan escalas calibradas para 1214, este checkpoint sirve de punto de partida para generar una versión con activaciones cuantizadas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo incluye verificaciones de integridad del checkpoint (reconstrucción de pesos de expertos en los shards, coseno 0,9934 para las tablas Engram) y cifras de tamaño, no métricas de calidad como MMLU, HumanEval o GSM8K.

## Requisitos de hardware

- VRAM estimada: el checkpoint completo ocupa 399,51 GiB en disco; la inferencia requiere cargar los pesos en memoria de GPU, por lo que se necesitan al menos ~400 GiB de VRAM agregada, sin contar caché KV ni activaciones.
- GPU recomendadas: NVIDIA Blackwell (requerida para los tensor cores FP4); no se especifican modelos concretos como B200 o GB200 en la información disponible.
- GPU de consumo: no cabe en ninguna GPU de consumo actual (RTX 4090, 5090, etc.) por el tamaño del checkpoint.
- Opciones de despliegue: vLLM con `--moe-backend marlin` en Blackwell; no se debe forzar un kernel W4A4 (`flashinfer_cutlass` o `flashinfer_trtllm`) con esta revisión porque `input_scale = 1.0` no es una calibración.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Tamano | Cuantizacion | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DeepSeek-V4.1-Flash-1214-NVFP4 (este) | 399,51 GiB | NVFP4 / MXFP4 / FP8 / BF16 | no disponible | MIT | Hugging Face, vLLM |
| deepseek-ai/DeepSeek-V4.1-Flash-1214 (base) | 475,24 GiB | MXFP4 / FP8 / BF16 | no disponible | no disponible en la informacion | Hugging Face |
| nvidia/DeepSeek-V4.1-Flash-NVFP4 | no disponible | NVFP4 (con calibración NVIDIA) | no disponible | no disponible en la informacion | Hugging Face |
| LibertAIDAI/DeepSeek-V4.1-Flash-1017-NVFP4 | no disponible | NVFP4 (escalas calibradas V4.1) | no disponible | no disponible en la informacion | Hugging Face |

La diferencia clave frente a la versión de NVIDIA y la 1017 es que este checkpoint usa escalas de activación sin calibrar (1.0), lo que limita la ejecución a kernels weight-only; a cambio, reproduce los pesos de los expertos sin pérdida respecto al modelo base.

## Limitaciones y advertencias

- Las escalas de activación `input_scale = 1.0` son un centinela W4A16, no una calibración real; forzar kernels W4A4 produciría resultados incorrectos.
- Las tablas Engram se almacenan en MXFP4 con pérdida (coseno 0,9934 frente a FP8), lo que introduce una degradación pequeña pero medible.
- No se han publicado benchmarks de calidad; el impacto de la cuantización en tareas reales es desconocido.
- El tamaño de 399,51 GiB exige infraestructura de múltiples GPU Blackwell; no es desplegable en hardware de consumo.
- No hay datos sobre idiomas soportados, sesgos, alucinación o capacidades de tool calling.
- La licencia MIT se declara en el Hub, pero no se detallan términos adicionales del modelo base.
- El recuento de parámetros del Hub no está verificado; no deben inferirse tamaños de pesos o VRAM a partir de él.
- La model card está truncada en la sección de verificación, por lo que no se dispone del listado completo de comprobaciones.

## Enlaces

- Hugging Face: https://huggingface.co/LibertAIDAI/DeepSeek-V4.1-Flash-1214-NVFP4
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- Versión NVFP4 de NVIDIA: https://huggingface.co/nvidia/DeepSeek-V4.1-Flash-NVFP4
- Versión 1017 NVFP4 del mismo autor: https://huggingface.co/LibertAIDAI/DeepSeek-V4.1-Flash-1017-NVFP4
