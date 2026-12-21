# Beling86/NemoChonk-Nano-95B-A7B-MXFP4-W8A8

## Resumen

NemoChonk-Nano-95B-A7B-MXFP4-W8A8 es una cuantizacion del modelo base mistralai/NemoChonk-Nano-95B-A7B-Preview, publicada por el usuario Beling86. Se trata de un modelo Mixture-of-Experts (MoE) de 95.000 millones de parametros totales con 7.000 millones activos por token, disenado para despliegue en una unica GPU Ampere SM80 de 64 GiB de VRAM (NVIDIA CMP 170HX) con alta concurrencia (hasta 50 secuencias paralelas).

La cuantizacion combina dos esquemas: los expertos enrutados mantienen su formato nativo QAT MXFP4 sin modificar (46,22 GiB, 59.392 pesos uint8 con escalas UE8M0), mientras que 221 capas lineales del tronco se convierten a W8A8 INT8 (pesos simetricos por canal, activaciones dinamicas por token). El checkpoint resultante ocupa 53,2 GiB en 12 shards y deja 6,65 GiB de margen para la cache KV, equivalente a aproximadamente 1,35 millones de tokens con contexto de 262.000.

Es relevante porque demuestra una via practica para servir modelos MoE de gran tamano en hardware consumer/legacy SM80 sin recurrir a GPUs Hopper o Blackwell, manteniendo una divergencia KL media de 0,0032 frente a la referencia MXFP4/BF16 y un 98,1% de coincidencia en top-1.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE) transformer, con 28 capas MoE en el backbone mas 1 capa MTP; incluye DSA indexers y torre de vision (eliminada en esta cuantizacion) |
| Parametros totales | 95B |
| Parametros activos | 7B (A7B) |
| Longitud de contexto | 262.000 tokens (segun el margen KV calculado) |
| Tipos de cuantizacion | MXFP4 nativo QAT en expertos enrutados; W8A8 INT8 en 221 lineales del tronco; BF16 en embeddings, LM head, routers, indexers DSA, w_beta, w_decay y normas |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (12 shards, <= 4,5 GiB cada uno); repo de 57,2 GB |

## Arquitectura y entrenamiento

El modelo base es un transformer Mixture-of-Experts con 95B de parametros totales y 7B activos por token. La cuantizacion preserva bit-exacto el 100% de los pesos MXFP4 de los expertos enrutados (59.392 tensores uint8 y escalas UE8M0, 46,22 GiB repartidos en 28 capas MoE del backbone mas 1 capa MTP), lo que implica que no hay perdida de precision en la parte dominante de los parametros. Las 221 lineales del tronco se cuantizan a W8A8 INT8 con cuantizacion simetrica por canal en pesos y dinamica por token en activaciones. El resto de componentes (embeddings, LM head, routers, indexers DSA, w_beta, w_decay y normas) permanecen en BF16.

La model card menciona una torre de vision eliminada en esta version (3,11 GiB, 276 tensores), por lo que el resultado es un modelo solo-texto. Tambien se incluye una cabeza MTP (multi-token prediction) de 3 tokens, lo que sugiere soporte para decodificacion especulativa. No se detallan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO en el modelo base.

## Capacidades

- Generacion de texto en un modelo MoE de 95B totales con 7B activos, orientado a inferencia de alta concurrencia.
- Razonamiento multi-paso y decodificacion especulativa mediante la cabeza MTP de 3 tokens incluida en el checkpoint.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Vision: eliminada en esta cuantizacion (torre de vision eliminada, 276 tensores, 3,11 GiB).
- Modo thinking: no disponible en la informacion proporcionada.
- Contexto largo de hasta 262.000 tokens, con margen KV de 6,65 GiB que permite aproximadamente 1,35 millones de tokens en cache a maxima longitud.

## Casos de uso

- Inferencia de alta concurrencia en una sola GPU: el checkpoint esta disenado para servir B = 50 secuencias paralelas en una NVIDIA CMP 170HX de 64 GiB, con 6,65 GiB de margen para cache KV. Es adecuado para entornos donde el coste por GPU es critico y no se dispone de Hopper o Blackwell.
- Servicio de chat multi-turno con contexto largo: los 262.000 tokens de contexto y el margen KV de 1,35 millones de tokens permiten mantener conversaciones extensas o documentos largos en memoria sin paginacion agresiva.
- Despliegue en infraestructura legacy SM80: el repositorio incluye parches especificos para vLLM (vllm_sm80_nemochonk.patch, sm80_vllm_patch.py) y un fork de Mistral (Mistral5-NemoChonk-Preview @ 16916ca8d8), lo que facilita poner en produccion el modelo sobre Ampere sin migrar de hardware.
- Evaluacion de tecnicas de cuantizacion hibrida: al combinar MXFP4 QAT en expertos con W8A8 INT8 en el tronco, sirve como referencia para estudiar el impacto de cuantizar selectivamente solo las lineales densas manteniendo intactos los expertos.
- Generacion de codigo y tareas de razonamiento en produccion: el modelo base es un MoE de 95B con 7B activos, lo que ofrece un equilibrio entre calidad y coste de inferencia para pipelines de generacion de codigo, siempre que se valide el comportamiento tras la cuantizacion.
- Sustitucion de checkpoints MXFP4/BF16 mas pesados: el checkpoint de 53,2 GiB frente al baseline de 55,83 GiB permite reducir huella de memoria manteniendo una divergencia KL media de 0,0032 y un 98,1% de coincidencia top-1, adecuado para entornos con VRAM limitada.

## Benchmarks y rendimiento

La model card proporciona metricas de divergencia frente al baseline MXFP4/BF16 (55,83 GiB) evaluadas sobre 24 x 512 posiciones con vocabulario completo en FP32:

| Metrica | Valor |
|---|---|
| KL Mean (±SEM) | 0,0032 ± 0,0001 |
| KL Median | 0,0007 |
| KL P99 | 0,031 |
| Top-1 Accuracy Match | 98,1% |
| Perplexity (Ref → Quant) | 3,69 → 3,68 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: 53,2 GiB de checkpoint mas 6,65 GiB de margen KV en una GPU de 64 GiB, para B = 50 secuencias paralelas y contexto de hasta 262.000 tokens.
- GPU recomendadas: NVIDIA CMP 170HX (SM80, 64 GiB), que es el objetivo de diseno. El modelo requiere parches SM80 especificos para vLLM incluidos en el repositorio.
- Cabe en consumer GPU: no en GPUs consumer tipicas (24 GiB o menos). Requiere al menos 64 GiB de VRAM, lo que excluye RTX 4090 (24 GiB) y similares.
- Opciones de despliegue: vLLM con el fork mistral/Mistral5-NemoChonk-Preview @ 16916ca8d8 y los parches SM80 incluidos (vllm_sm80_nemochonk.patch, sm80_vllm_patch.py). No se mencionan llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput: no disponibles en la informacion proporcionada, aunque el diseno apunta a alta concurrencia (B = 50).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Beling86/NemoChonk-Nano-95B-A7B-MXFP4-W8A8 | 95B totales / 7B activos | 262.000 | MXFP4 QAT + W8A8 INT8 + BF16 | Apache 2.0 | Hugging Face (31 descargas) |
| mistralai/NemoChonk-Nano-95B-A7B-Preview | 95B totales / 7B activos | no disponible | no disponible | no disponible | Hugging Face (modelo base) |
| Baseline MXFP4/BF16 (55,83 GiB) citado en la model card | 95B totales / 7B activos | 262.000 | MXFP4 + BF16 | no disponible | Referencia interna de la model card |

No se dispone de datos de benchmarks comparativos con otros modelos de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- La torre de vision ha sido eliminada, por lo que el modelo no puede procesar imagenes.
- La cuantizacion W8A8 INT8 en las 221 lineales del tronco introduce una divergencia medida (KL media 0,0032, P99 0,031, top-1 98,1%), lo que implica que aproximadamente un 1,9% de las predicciones top-1 difieren del baseline; conviene validar en tareas sensibles.
- El despliegue requiere un fork especifico de vLLM y parches SM80, lo que anade complejidad operativa y riesgo de mantenimiento frente a un despliegue estandar.
- No se documentan idiomas soportados ni sesgos conocidos del modelo base en la informacion disponible.
- No hay datos de benchmarks estandar (MMLU, HumanEval, GSM8K) ni de latencia/throughput, por lo que la evaluacion de calidad en produccion debe hacerse por cuenta del usuario.
- El modelo esta orientado a un hardware concreto (CMP 170HX, SM80, 64 GiB); no cabe en GPUs consumer de 24 GiB y puede no aprovechar kernels optimizados para Hopper o Blackwell.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base es una preview de Mistral y conviene verificar los terminos del modelo base antes de produccion.
- El numero de descargas (31) y likes (0) es bajo, por lo que la comunidad de validacion es reducida.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Beling86/NemoChonk-Nano-95B-A7B-MXFP4-W8A8
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Fork de vLLM referenciado: mistral/Mistral5-NemoChonk-Preview @ 16916ca8d8 (repositorio de Mistral en GitHub)
- Archivos incluidos en el repo: how_to_serve.md, vllm_sm80_nemochonk.patch, sm80_vllm_patch.py
