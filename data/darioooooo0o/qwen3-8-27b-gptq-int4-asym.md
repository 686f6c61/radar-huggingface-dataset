# darioooooo0o/Qwen3.8-27B-GPTQ-Int4-asym

## Resumen
Qwen3.8-27B-GPTQ-Int4-asym es una cuantizacion de 4 bits del modelo Qwen/Qwen3.8-27B, publicada por el usuario independiente darioooooo0o (conocido como @imdariotoo en X). No es un modelo entrenado desde cero, sino un artefacto de compresion pensado para ejecutar el modelo original en una unica GPU Intel Arc Pro B70, un escenario de hardware modesto para un modelo de 27.781 millones de parametros.

La relevancia tecnica de esta ficha esta en el metodo de cuantizacion: GPTQ asimetrico (uint4 con escala y cero por grupo de 128), busqueda de clip sobre 11 ratios minimizando |err|^2.4, y preservacion en BF16 de la torre de vision, la cabeza MTP y el lm_head. El autor reporta una divergencia KL de 0,039 frente a BF16 (frente a 0,078 de una cuantizacion simetrica equivalente) y un 93,8% de coincidencia top-1.

El modelo base Qwen3.8-27B es multimodal (image-text-to-text) y emplea una arquitectura hibrida con capas de atencion lineal GDN (Gated DeltaNet) ademas de atencion estandar, lo que explica el interes en el estado de atencion lineal en fp32 y en la variante fp16 para concurrencia. El contexto servido con vision alcanza 262.144 tokens en la configuracion probada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrido con capas de atencion lineal GDN (Gated DeltaNet) y atencion estandar; torre de vision; cabeza MTP (multi-token prediction) |
| Parametros totales | 27.781.427.952 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 262.144 tokens con vision en la configuracion probada (needle de 237K recuperado) |
| Tipos de cuantizacion | GPTQ int4 asimetrico (uint4, grupo 128, escala + cero por grupo); lm_head, capas MTP, torre de vision y GDN in_proj_a/in_proj_b en BF16 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors en formato GPTQ v1 estandar (`sym: false`, qzeros almacena z-1) |

## Arquitectura y entrenamiento
El modelo base Qwen3.8-27B combina capas de atencion lineal GDN con atencion convencional, una torre de vision para entrada image-text-to-text y una cabeza MTP para decodificacion especulativa (el autor sirve con MTP k=4). Esta ficha describe la cuantizacion, no el entrenamiento original: no se dispone de datos sobre tokens de preentrenamiento, composicion del dataset ni fases de RLHF/DPO del modelo base.

El proceso de cuantizacion esta documentado con detalle. Se uso `b70quant.py` del cookbook con GPTQ (damping 0,01, act-order desactivado), uint4 asimetrico con escala y cero por grupo, y busqueda de clip sobre 11 ratios minimizando |err|^2.4, una capa a la vez en la B70 durante aproximadamente una hora. La calibracion empleo 128 ventanas de 2048 tokens: 40 muestras de razonamiento/agenticas de datasets propios no publicados, 44 ventanas de codigo Python y 44 de prosa tecnica (documentacion de Linux), disjuntas de las ventanas de evaluacion. La exportacion a GPTQ v1 requirio ajustar dos grupos con z=0 a z=1 (dos pesos modificados), verificandose contra la semantica de dequantizacion de GPTQModel.

## Capacidades
- Generacion de texto conversacional multi-turno con contexto largo.
- Razonamiento con modo thinking (el autor reporta 12/12 en el test aritmetico con thinking activado, frente a 5/6 con thinking desactivado y greedy).
- Entrada multimodal image-text-to-text mediante la torre de vision preservada en BF16.
- Generacion de codigo (evaluada con ventanas de codigo Python en calibracion y pruebas de aritmetica en cabeza).
- Prosa tecnica y documentacion.
- Decodificacion especulativa via cabeza MTP (k=4 en la configuracion del cookbook).
- Soporte de tool calling y razonamiento multi-paso: no confirmado explicitamente en la informacion disponible, aunque el autor menciona muestras "agenticas" en calibracion.
- Capacidades multilingues: no disponible.

## Casos de uso
- Despliegue de un modelo multimodal de 27B en una unica GPU Intel Arc Pro B70: la cuantizacion reduce el peso a 19,6 GB, permitiendo servir con 262K de contexto y vision en una sola tarjeta de consumo profesional.
- Asistente de codigo en local: el modelo mantiene buena fidelidad en ventanas de codigo Python (KL 0,037) y puede integrarse en editores o pipelines, si bien el autor advierte de un fallo ocasional en una pregunta aritmetica concreta con thinking desactivado.
- Analisis de documentos tecnicos largos: con 237K tokens de needle recuperado, es adecuado para resumir o consultar documentacion de Linux, manuales o repositorios extensos.
- Atencion al cliente con contexto largo: la ventana de 262K permite conversaciones multi-turno con historial extenso; el autor documenta 0/32 salidas corruptas con 8 peticiones concurrentes de thinking-length.
- Procesamiento de imagenes y texto combinados: al conservar la torre de vision en BF16, sirve para tareas de image-text-to-text como descripcion, extraccion o VQA sobre capturas y diagramas.
- Inferencia en entornos con restricciones de VRAM: al ser GPTQ v1 estandar asimetrico, puede cargarse con GPTQModel, transformers o vLLM en CUDA, aunque el autor solo lo probo en Intel XPU.
- Servicio con muchos usuarios concurrentes: con `--mamba-ssm-cache-dtype float16` se reduce el coste del estado GDN en fp32 (medido en un modelo hermano: 49 a 42-45 ms por token con 64 usuarios).

## Benchmarks y rendimiento
Calidad frente a BF16 (divergencia KL sobre top-20 logits en ventanas de 2048 tokens retenidas; menor es mejor):

| Metrica | GPTQ int4 simetrico (SergiioB) | Esta cuantizacion | Esta + fp8 lm_head |
|---|---|---|---|
| KL codigo | 0,087 | 0,037 | 0,038 |
| KL prosa tecnica | 0,103 | 0,057 | 0,058 |
| KL chat | 0,050 | 0,025 | 0,025 |
| KL global | 0,078 | 0,039 | 0,039 |
| Coincidencia top-1 | 91,3% | 93,8% | 93,5% |

Rendimiento en Intel Arc Pro B70 a 275 W, una peticion a la vez:

| Metrica | Valor |
|---|---|
| Decode, prompts cortos | 66-119 tok/s greedy (35 ms por paso de verificacion MTP) |
| Decode a 65K / 100K contexto | ~72 / 65-67 tok/s greedy; 73-77 / 66-69 muestreado |
| Prefill | 2042 tok/s a 5,7K; 1422 a 74K; 824 a 237K |
| Contexto | 262.144 tokens con vision; needle de 237K recuperado |
| Canary de 6 preguntas (cookbook) | 4/6 esta cuantizacion; 6/6 la simetrica |
| 100 preguntas sembradas | 48/100 esta; 49/100 la simetrica |

## Requisitos de hardware
- VRAM estimada: el repo pesa 19,6 GB, por lo que la inferencia requiere aproximadamente 20 GB de VRAM mas el estado KV y el estado GDN; con fp8 KV y contexto de 262K el consumo crece de forma significativa.
- GPU recomendadas: Intel Arc Pro B70 (unica configuracion probada por el autor); en CUDA deberia cargar con GPTQModel, transformers o vLLM, pero no esta verificado.
- Cabe en GPU de consumo: si, en tarjetas con 24 GB o mas (RTX 4090, RTX 3090) segun el tamano del repo, aunque sin pruebas publicadas.
- Opciones de despliegue: vLLM XPU v0.31.0/v0.32.0 con la imagen `ghcr.io/riceharvest/b70-vllm:v0.32.0-b70.7`; GPTQModel y transformers como alternativas. El vLLM XPU estandar no carga GPTQ asimetrico correctamente sin el cambio del cookbook (PR vllm#61731).
- Latencia y throughput: ver tabla de benchmarks (66-119 tok/s decode, 824-2042 tok/s prefill en B70).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Calidad (KL vs BF16) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Esta cuantizacion (GPTQ int4 asimetrico) | 27,78B | 262K con vision | 0,039 | Apache 2.0 | Hugging Face |
| GPTQ int4 simetrico de SergiioB | 27,78B | no disponible | 0,078 | Apache 2.0 | GitHub cookbook |
| Qwen3.8-27B BF16 (base) | 27,78B | no disponible | referencia | Apache 2.0 | Hugging Face |

No se dispone de datos de benchmarks comparativos con otros modelos de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias
- Con thinking desactivado y greedy, el modelo puede responder 30 en lugar de 14 a la expresion `sum(i*i for i in range(4))` segun la formulacion; con thinking activado responde correctamente (12/12).
- El autor solo ha probado la cuantizacion en Intel XPU; el soporte en CUDA es teorico.
- El vLLM XPU estandar no carga GPTQ asimetrico correctamente sin el parche del cookbook.
- El estado GDN en fp32 por defecto encarece la inferencia con muchas peticiones concurrentes; se recomienda la variante fp16.
- La calibracion usa datasets privados no publicados, lo que dificulta la reproducibilidad exacta.
- Riesgo de alucinacion inherente a un modelo de 27B cuantizado a 4 bits, no cuantificado en la informacion disponible.
- Sesgos conocidos: no disponible.
- Idiomas soportados: no disponible; conviene validar el comportamiento multilingue antes de produccion.
- Licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantias sobre el artefacto cuantizado.

## Enlaces
- Hugging Face: https://huggingface.co/darioooooo0o/Qwen3.8-27B-GPTQ-Int4-asym
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Cookbook de referencia: https://github.com/riceharvest/b70-qwen38-cookbook
- Cookbook de SergiioB: https://github.com/SergiioB/intel-arc-pro-b70-inference-cookbook
- PR de vLLM para GPTQ asimetrico: https://github.com/vllm-project/vllm/pull/61731
- Resultados de concurrencia en B70: https://riceharvest.github.io/awesome-b70/results/vllm-64-users.html
- Perfil del autor en X: https://x.com/imdariotoo
