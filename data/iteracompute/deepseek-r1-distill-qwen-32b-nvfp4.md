# IteraCompute/DeepSeek-R1-Distill-Qwen-32B-NVFP4

## Resumen
IteraCompute/DeepSeek-R1-Distill-Qwen-32B-NVFP4 es una cuantizacion en formato NVFP4 (W4A16) del modelo de razonamiento deepseek-ai/DeepSeek-R1-Distill-Qwen-32B, publicada por IteraCompute. El objetivo es reducir el peso del checkpoint de 61,03 GiB en BF16 a 19,25 GiB (-68,5 %), permitiendo ejecutar un modelo de 32B y 64 capas en una unica GPU de 24-32 GB, como RTX 4090, L4, A10G, RTX 5090 o RTX PRO 6000, en lugar de requerir una A100/H100 de 80 GB o dos GPUs de 48 GB.

La cuantizacion emplea el formato NVFP4 E2M1 con `group_size=16` y escalas por bloque FP8-E4M3, aplicado a las 448 matrices lineales densas del modelo base Qwen2ForCausalLM. Las capas sensibles (`embed_tokens` de 152K, `lm_head`, los 192 sesgos de atencion QKV y las 129 RMSNorms) se conservan en BF16 nativo. La ficha tecnica esta orientada a desarrolladores que necesitan desplegar modelos de razonamiento de 32B en hardware consumer o de gama media con vLLM.

La relevancia actual radica en que DeepSeek-R1-Distill-Qwen-32B es un modelo de razonamiento con etiquetas think que hasta ahora exigia VRAM de gama alta; esta build NVFP4 lo hace viable en GPUs Blackwell y en GPUs de 24 GB con vLLM y `compressed-tensors`, manteniendo una fidelidad de pesos medida de 20,477 dB de SQNR medio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2ForCausalLM), 64 capas |
| Parametros totales | 32B (modelo base); recuento exacto no disponible en la informacion proporcionada |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | NVFP4 E2M1 W4A16 con `group_size=16` y escalas FP8-E4M3 por bloque; capas sensibles en BF16 nativo |
| Idiomas soportados | Ingles (en), chino (zh), multilingue |
| Licencia | MIT |
| Formato de pesos | Safetensors (formato `compressed-tensors`, 5 shards, 1.667 tensores) |

## Arquitectura y entrenamiento
El modelo base es DeepSeek-R1-Distill-Qwen-32B, un transformer decoder-only de arquitectura Qwen2 con 64 capas, destilado por DeepSeek a partir de DeepSeek-R1 sobre la base Qwen2-32B. Esta build concreta no reentrena el modelo: aplica cuantizacion post-entrenamiento NVFP4 (W4A16) sobre las 448 matrices lineales densas, manteniendo en BF16 nativo `embed_tokens`, `lm_head`, los 192 sesgos de atencion QKV y las 129 RMSNorms. Los detalles de datos de entrenamiento del modelo base (tokens, composicion del dataset, RLHF/DPO) no estan disponibles en la informacion proporcionada.

La innovacion tecnica de esta build es la cuantizacion microscaling NVFP4 con escalas FP8-E4M3 por bloque de 16 elementos y `weight_global_scale` co-fusionada de forma bit-identica para los pares `gate_proj`/`up_proj` y `q_proj`/`k_proj`/`v_proj`. El resultado medido es un SQNR medio de 20,477 dB (minimo 20,39 dB, RMSE aproximado del 9,47 %). El checkpoint ocupa 19,25 GiB: 16,35 GiB en capas lineales NVFP4 y 2,90 GiB en capas BF16 preservadas. Existe una build hermana en MXFP4 (~17,6 GiB) para GPUs no Blackwell como RTX 4090, A100, H100 (Marlin) y AMD ROCm.

## Capacidades
- Generacion de texto y razonamiento multi-paso con etiquetas think (modo de razonamiento de DeepSeek-R1).
- Resolucion de problemas matematicos, logicos y de codigo, heredados del proceso de destilacion de DeepSeek-R1.
- Generacion y comprension de codigo en lenguajes habituales.
- Soporte multilingue: ingles, chino y otros idiomas (etiqueta `multilingual`).
- Conversacion multi-turno (pipeline `text-generation`, tag `conversational`).
- No se documenta soporte explicito de tool calling, function calling, vision, audio ni agentes en la informacion proporcionada.

## Casos de uso
- Razonamiento matematico en produccion: el modelo puede resolver problemas de varios pasos usando el modo de razonamiento con etiquetas think; su tamano de 32B ofrece mayor precision que variantes de 7B/14B manteniendo despliegue en una sola GPU de 24 GB.
- Asistente de codigo en IDE o CI/CD: generacion y revision de codigo en pipelines con vLLM como backend, aprovechando el formato `compressed-tensors` y el soporte nativo de vLLM para servirlo como endpoint OpenAI-compatible.
- Analisis y depuracion de codigo en entornos con VRAM limitada: al caber en RTX 4090 (24 GB) o RTX 5090 (32 GB), permite ejecutar un modelo de razonamiento de 32B en estaciones de trabajo sin GPU de datacenter.
- Investigacion en tecnicas de cuantizacion: el checkpoint incluye `quantization-run.json`, `SHA256SUMS` y script de validacion estructural, lo que lo convierte en referencia reproducible para estudios de fidelidad NVFP4 frente a BF16 y MXFP4.
- Evaluacion comparativa de formatos FP4: la disponibilidad de builds gemelas NVFP4 y MXFP4 del mismo modelo base permite comparar fidelidad (SQNR) y rendimiento entre ambos formatos en Blackwell y en GPUs con Marlin.
- Despliegue multilingue en ingles y chino: atencion o generacion de contenido en ambos idiomas con un unico checkpoint, util en entornos empresariales con usuarios de habla china e inglesa.
- Servicio de inferencia con vLLM en una unica GPU L40S/A100 de 40-48 GB: el checkpoint de 19,25 GiB deja margen para cache KV y batching, permitiendo mayor throughput que el BF16 de 61 GiB que exigiria 80 GB.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. Los unicos datos de rendimiento publicados son de fidelidad de cuantizacion:

| Metrica | Valor |
|---|---|
| Tamano del checkpoint | 19,25 GiB (20,67 GB) |
| Reduccion frente a BF16 | -68,5 % (BF16: 61,03 GiB) |
| SQNR medio de capas lineales | 20,477 dB |
| SQNR minimo | 20,39 dB |
| RMSE aproximado | 9,47 % |
| Capas lineales cuantizadas | 448 |
| Tensores totales | 1.667 (5 shards) |

## Requisitos de hardware
- VRAM estimada para inferencia: 19,25 GiB de pesos; con cache KV y overhead de vLLM, el modelo cabe en GPUs de 24 GB con contexto moderado y en 32 GB con mayor margen.
- GPU recomendadas: NVIDIA Blackwell (RTX 5090, RTX PRO 6000, B200) para NVFP4 nativo; tambien RTX 4090, L4, A10G (24 GB) y A100/L40S (40-48 GB) segun la model card.
- Cabe en GPU consumer: si, en RTX 4090 (24 GB) y RTX 5090 (32 GB); para GPUs no Blackwell la model card recomienda la build gemela MXFP4 con Marlin.
- Opciones de despliegue: vLLM con `compressed-tensors` (libreria declarada del repo); no se documentan otras opciones como llama.cpp, Ollama o TGI en la informacion proporcionada.
- Latencia y throughput estimados: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Tamano checkpoint | Contexto | Licencia | Notas |
|---|---|---|---|---|---|
| IteraCompute/DeepSeek-R1-Distill-Qwen-32B-NVFP4 | 32B | 19,25 GiB | No disponible | MIT | NVFP4 W4A16, SQNR 20,477 dB, orientado a Blackwell y 24-32 GB |
| IteraCompute/DeepSeek-R1-Distill-Qwen-32B-MXFP4 | 32B | ~17,6 GiB | No disponible | MIT | MXFP4, compatible con Marlin (RTX 4090, A100, H100) y AMD ROCm |
| deepseek-ai/DeepSeek-R1-Distill-Qwen-32B (BF16) | 32B | 61,03 GiB | No disponible | MIT | Referencia sin cuantizar; requiere 80 GB o 2x48 GB |

## Limitaciones y advertencias
- La cuantizacion NVFP4 introduce un RMSE aproximado del 9,47 % en pesos lineales; aunque el SQNR medio es 20,477 dB, puede haber degradacion en tareas sensibles a precision numerica frente al BF16.
- El formato NVFP4 esta orientado a NVIDIA Blackwell; en GPUs anteriores el rendimiento puede no aprovecharse o requerir la build MXFP4 con Marlin.
- El modelo base es un destilado de DeepSeek-R1: puede heredar sesgos de los datos de entrenamiento originales y presenta riesgo de alucinacion en tareas factuales, no cuantificado en la informacion disponible.
- La longitud de contexto no esta documentada en la informacion proporcionada; no debe asumirse el contexto del modelo base sin verificarlo.
- Los idiomas declarados son en, zh y multilingue; el rendimiento en castellano no esta verificado.
- La licencia MIT permite uso comercial sin restricciones adicionales conocidas, pero debe verificarse la licencia y condiciones del modelo base deepseek-ai/DeepSeek-R1-Distill-Qwen-32B.
- El repo tiene 0 descargas y 0 likes en el momento de la consulta; es una publicacion reciente sin validacion comunitaria extensa.
- El recuento de parametros no esta verificado por la plataforma; no debe inferirse VRAM a partir de el.

## Enlaces
- Hugging Face: https://huggingface.co/IteraCompute/DeepSeek-R1-Distill-Qwen-32B-NVFP4
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-R1-Distill-Qwen-32B
- Build hermana MXFP4: https://huggingface.co/IteraCompute/DeepSeek-R1-Distill-Qwen-32B-MXFP4
- Coleccion de modelos FP4 de IteraCompute: https://huggingface.co/collections/IteraCompute/nvfp4-and-mxfp4-open-weight-quantizations-6b17b7402d966c3919ccd775
- Repositorio del pipeline de cuantizacion: https://github.com/IteraCompute/qwen4-35b-a3b-quant
- Web de IteraCompute (modelos): https://iteracompute.com/models/
- Web de IteraCompute (IteraBot Desktop): https://iteracompute.com/harness/
