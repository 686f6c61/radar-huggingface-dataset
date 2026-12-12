# AdrienBrault/Qwen4-35B-A3B-NVFP4A16-4o6-FP8-15-24

## Resumen

Qwen4-35B-A3B-NVFP4A16-4o6-FP8-15-24 es un checkpoint cuantizado del modelo Qwen/Qwen4-35B-A3B, publicado por AdrienBrault. Se trata de una cuantizacion mixta de precision sin datos de calibracion (data-free) que combina FP8 E4M3 en los expertos enrutados de la banda central de capas (15-24) con el esquema Four-Over-Six NVFP4 en las otras 30 capas. El objetivo es reducir el peso en VRAM manteniendo una divergencia KL lo mas cercana posible al modelo base en BF16.

El modelo base es un transformer MoE (qwen4_moe) con capacidades de imagen-a-texto, 44.743.666.323 parametros totales en safetensors y una ventana de contexto que no se detalla en la informacion disponible. El checkpoint ocupa 50,5 GB en disco (frente a 113,6 GB en BF16) y se distribuye en aproximadamente 29,9 GB de VRAM mas 20,5 GB de RAM de host para la tabla N-gram PLE en FP8.

Su relevancia actual radica en que permite servir un MoE de gran tamano en configuraciones de 2x24/32 GB o una unica GPU de 48 GB o mas, con una perdida de calidad medida (KL media de 0,0341 en muestreo frente a BF16) y un recetario reproducible publicado bajo licencia MIT. La licencia del checkpoint es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | qwen4_moe (transformer MoE con vision y MTP) |
| Parametros totales | 44.743.666.323 (safetensors) |
| Parametros activos | no disponible (el nombre indica 3B activos, sin confirmar en la informacion) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | NVFP4 W4A16 (4/6, grupo 16) en expertos enrutados de capas 0-14 y 25-39; FP8 E4M3 por canal en expertos de capas 15-24; BF16 en densas, atencion, GDN, vision y MTP; tabla N-gram PLE en FP8 E4M3 por tensor |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (compressed-tensors), libreria vLLM |

## Arquitectura y entrenamiento

El checkpoint deriva del modelo base Qwen/Qwen4-35B-A3B (commit c93e56b8), un MoE con modulos de vision y MTP (multi-token prediction) segun los componentes descritos en la model card. La cuantizacion es data-free: no se empleo corpus de calibracion, y la receta en recipe/ (licencia MIT) reproduce el checkpoint byte a byte. La estrategia mixta aplica NVFP4 Four-Over-Six (paper arXiv:2512.02010) sobre los expertos enrutados de 30 capas y FP8 E4M3 con escala por canal en las capas 15-24, identificadas como la banda sensible donde la cuantizacion a 4 bits degrada mas la distribucion.

El resto de componentes (capas densas, atencion, GDN, vision y MTP) se conservan en BF16 como copia exacta del base. La tabla N-gram PLE de 20B parametros, dividida en 128 shards, se almacena en FP8 E4M3 con escala por tensor y se mantiene en RAM de host fijada por vLLM; segun el autor, el paso a FP8 cuesta menos de 0,001 nats. No se detallan en la informacion disponible los datos de entrenamiento del modelo base ni si hubo RLHF o DPO.

## Capacidades

- Generacion de texto y razonamiento, con modo chat y modo think (etiquetas think) segun los corpus de evaluacion citados (chat, chat-think, code, code-think, math, math-think, tool, tool-think).
- Generacion de codigo, incluyendo profundidad de contexto larga (pruebas a 16K y 64K).
- Razonamiento matematico, con divergencia KL especialmente baja en las categorias math y math-think.
- Capacidades de vision: pipeline image-text-to-text, con pruebas de imagenes a 1, 16, 32 y 64 imagenes superadas.
- Soporte de tool calling / function calling, con corpus de evaluacion especifico (tool y tool-think).
- Decodificacion especulativa mediante MTP (multi-token prediction), soportada en la pila de vLLM.
- Capacidades multilingues: no disponible.

## Casos de uso

- Despliegue de un MoE de gran tamano en hardware de consumo de gama alta: con 29,9 GB de VRAM en pesos, cabe en 2x RTX 5090 (24/32 GB) o en una GPU de 48 GB o mas, lo que permite servir el modelo en estaciones de trabajo sin clúster.
- Inferencia con contexto largo en produccion: las pruebas a 16K y 64K con cache KV en NVFP4 muestran una KL de 0,0231, adecuada para tareas de resumen de documentos extensos o analisis de repositorios de codigo.
- Asistentes de codigo integrados en IDE: el modo code-think y el soporte de tool calling permiten construir agentes que consultan herramientas y generan parches con contexto de varias decenas de miles de tokens.
- Analisis de documentos con imagenes: el pipeline image-text-to-text y las pruebas de hasta 64 imagenes lo hacen apto para extraccion de informacion de capturas, graficos o paginas escaneadas.
- Razonamiento matematico asistido: la baja divergencia en math y math-think (0,0104 y 0,0128 en el corpus muestreado) lo respalda para tutorizacion o verificacion de calculos paso a paso.
- Evaluacion comparativa de tecnicas de cuantizacion: al publicarse la receta reproducible y las metricas KL por categoria, sirve como referencia para investigar cuantizacion mixta data-free en MoE.
- Servicio de atencion al cliente multi-turno: el modo chat con tool calling y la ventana de contexto no especificada en la informacion permiten gestionar conversaciones con acceso a herramientas, siempre que se valide el comportamiento en el idioma objetivo.

## Benchmarks y rendimiento

La model card no incluye benchmarks clasicos (MMLU, HumanEval, GSM8K), sino metricas de divergencia KL media contra el modelo base en BF16 y acuerdos top-1, sobre 1.718 posiciones congeladas y 23.482 posiciones muestreadas.

| Checkpoint | Expertos | GPU GB | KL congelada | KL muestreada |
|---|---|--:|--:|--:|
| primitive-ai mixed | W4A16 + 20x FP8 | 33,5 | 0,0153 (96,4%) | 0,0310 (95,7%) |
| Este checkpoint (4o6-FP8-15-24) | W4A16 + 10x FP8 | 29,9 | 0,0158 (95,3%) | 0,0341 (95,3%) |
| AdrienBrault 4o6 | W4A16 (4/6) | 26,4 | 0,0171 (94,9%) | 0,0408 (94,9%) |
| philbert440 | W4A16 | 26,4 | 0,0175 (95,6%) | 0,0427 (94,9%) |
| primitive-ai NVFP4A16 | W4A16 (min-max) | 26,4 | 0,0197 (95,6%) | 0,0443 (94,7%) |
| ProCreations | W4A4 nativo | 26,4 | 0,0273 (94,2%) | 0,0624 (93,6%) |
| RadixArk | W4A4 nativo | 26,4 | 0,0265 (94,6%) | 0,0653 (93,6%) |
| Enntity | W4A4 + MXFP8 | 25,0 | 0,0955 (89,8%) | 0,2028 (88,4%) |

Con cache KV en NVFP4 y pila parcheada, este checkpoint obtiene KL congelada de 0,0178, muestreada de 0,0376 y a 16K/64K de 0,0231. Desglose por categoria (corpus muestreado): chat 0,0779, chat-think 0,0819, code 0,0216, code-think 0,0280, math 0,0104, math-think 0,0128, tool 0,0163, tool-think 0,0166. La eleccion de las capas 15-24 elimina el 17% de la KL muestreada del checkpoint todo-NVFP4 (0,0455 a 0,0376), recuperando el 45% de la brecha hacia FP8 completo, a cambio de un 13,2% menos de pool KV y un 3,0-5,1% mas de tiempo por paso de decodificacion.

## Requisitos de hardware

- VRAM: aproximadamente 29,9 GB de pesos en GPU (15,0 GB por GPU con TP2); con cache KV adicional, el autor recomienda 2x 24/32 GB o 1x 48 GB o mas.
- RAM de host: 20,5 GB fijados en DRAM por vLLM para la tabla N-gram PLE en FP8 (41,0 GB en BF16).
- Disco: 50,5 GB (85.867 tensores) frente a 113,6 GB en BF16.
- GPU recomendadas: 2x RTX 5090 (configuracion medida con TP2), GPUs de 48 GB o mas; no cabe en una unica GPU de 24 GB con este checkpoint, aunque la variante todo-NVFP4 del mismo autor ocupa 26,4 GB de VRAM para GPUs de 32 GB.
- Despliegue: vLLM (imagen vllm/vllm-openai:qwen4), con soporte de --kv-cache-dtype nvfp4, --moe-backend humming y MTP. No se mencionan llama.cpp, Ollama ni TGI.
- Rendimiento: el paso a FP8 en capas 15-24 anade un 3,0-5,1% de tiempo por paso de decodificacion respecto al checkpoint todo-NVFP4; no se publican cifras absolutas de latencia o throughput.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Calidad (KL muestreada) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este checkpoint | 44,7B totales | no disponible | 0,0341 | Apache 2.0 | Hugging Face, vLLM |
| primitive-ai mixed NVFP4-FP8 | mismo base | no disponible | 0,0310 | no disponible | Hugging Face |
| AdrienBrault 4o6 (todo-NVFP4) | mismo base | no disponible | 0,0408 | Apache 2.0 | Hugging Face |
| primitive-ai NVFP4A16 | mismo base | no disponible | 0,0443 | no disponible | Hugging Face |

Todos los comparables son cuantizaciones del mismo Qwen4-35B-A3B, por lo que la comparacion se centra en el compromiso entre VRAM y fidelidad al BF16. La variante primitive-ai mixed ofrece mejor KL a costa de 3,6 GB mas de VRAM; la variante todo-NVFP4 del mismo autor reduce 3,5 GB de VRAM con peor KL.

## Limitaciones y advertencias

- La cuantizacion data-free no garantiza fidelidad en todos los dominios: la KL en chat y chat-think (0,0779 y 0,0819) es notablemente superior a la de code o math.
- En una prueba de ciudad capital, la generacion greedy cambio una casi-empate de 0,125 nats del BF16 de "Canberra" plano a "**Canberra**" en negrita markdown; conviene validar formatos estrictos en produccion.
- El checkpoint Enntity comparable muestra problemas de compatibilidad con vLLM estandar (10.159 de 10.240 expertos con escalas globales desalineadas), lo que ilustra el riesgo de usar checkpoints cuantizados fuera de la pila validada.
- Requiere la imagen especifica vllm/vllm-openai:qwen4 y, para el maximo rendimiento, backend Humming y pila parcheada; en vLLM estandar algunas metricas no estan disponibles.
- La tabla N-gram PLE consume 20,5 GB de RAM de host fijada, lo que limita el despliegue en nodos con poca memoria.
- Idiomas soportados no disponibles: no se puede confirmar el comportamiento multilingue sin evaluacion propia.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base y los componentes de terceros deben verificarse por separado.
- Riesgo de alucinacion y sesgos del modelo base: no se documentan en la informacion disponible.

## Enlaces

- Hugging Face: https://huggingface.co/AdrienBrault/Qwen4-35B-A3B-NVFP4A16-4o6-FP8-15-24
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Variante todo-NVFP4 del mismo autor: https://huggingface.co/AdrienBrault/Qwen4-35B-A3B-NVFP4A16-4o6
- Paper Four-Over-Six NVFP4: https://arxiv.org/abs/2512.02010
- Checkpoint comparable primitive-ai: https://huggingface.co/primitive-ai/Qwen4-35B-A3B-mixed-NVFP4-FP8
- Checkpoint comparable philbert440: https://huggingface.co/philbert440/Qwen4-35B-A3B-NVFP4A16
- Checkpoint comparable primitive-ai NVFP4A16: https://huggingface.co/primitive-ai/Qwen4-35B-A3B-NVFP4A16
- Checkpoint comparable ProCreations: https://huggingface.co/ProCreations/Qwen4-35B-A3B-NVFP4
- Checkpoint comparable RadixArk: https://huggingface.co/RadixArk/Qwen4-35B-A3B-NVFP4
- Checkpoint comparable Enntity: https://huggingface.co/Enntity/Qwen4-35B-A3B-NVFP4
