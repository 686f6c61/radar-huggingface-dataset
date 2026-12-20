# IteraCompute/DeepSeek-R1-Distill-Llama-70B-NVFP4

## Resumen

DeepSeek-R1-Distill-Llama-70B-NVFP4 es una version cuantizada en formato NVFP4 (W4A16) del modelo de razonamiento denso DeepSeek-R1-Distill-Llama-70B, publicada por IteraCompute. El modelo base es un LlamaForCausalLM de 70.000 millones de parametros y 80 capas, destilado por DeepSeek a partir de DeepSeek-R1 para tareas de razonamiento, matematicas y programacion. Esta build comprime el checkpoint BF16 original de 131,42 GiB hasta 39,78 GiB (-69,7 %), lo que permite servir el modelo en una sola GPU de 48 GB, 80 GB o 96 GB en lugar de requerir dos GPU de 80 GB.

La cuantizacion se aplica exclusivamente a las 560 proyecciones lineales densas mediante NVFP4 E2M1 con group_size=16 y escalas FP8-E4M3 por bloque, manteniendo en BF16 nativo las capas sensibles (embed_tokens, lm_head y las 161 RMSNorms). El resultado es una fidelidad de cuantizacion de 20,633 dB de SQNR medio (minimo 20,42 dB), superior a la variante MXFP4 del mismo autor (18,962 dB). El modelo esta orientado a despliegue con vLLM sobre hardware NVIDIA Blackwell y Hopper, y se distribuye bajo licencia MIT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (LlamaForCausalLM), 80 capas, hidden_size=8192, intermediate_size=28672 |
| Parametros totales | ~70.000 millones (modelo base; recuento sin verificar en este repo) |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (el modelo base usa 128K segun la model card, no confirmado para esta build) |
| Tipos de cuantizacion | NVFP4 W4A16 (E2M1, group_size=16, escalas FP8-E4M3 por bloque); capas sensibles en BF16 nativo |
| Idiomas soportados | en, zh, multilingue |
| Licencia | MIT |
| Formato de pesos | safetensors (compressed-tensors), 9 shards, 1.843 tensores, 42,7 GB en repo |

## Arquitectura y entrenamiento

El modelo base es un transformer denso de tipo Llama con 80 capas, dimension oculta de 8192 y dimension intermedia de 28672, destilado por DeepSeek a partir de DeepSeek-R1. La destilacion transfiere capacidades de razonamiento paso a paso (cadenas de pensamiento) desde el modelo profesor al estudiante Llama-70B, lo que produce un modelo especializado en matematicas, programacion y razonamiento multi-paso. La model card de esta build no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si hubo fases de RLHF o DPO; esos datos corresponden al modelo base y no se reproducen aqui.

La innovacion tecnica de esta publicacion es la cuantizacion NVFP4: se cuantizan las 560 proyecciones lineales densas con formato E2M1 de 4 bits y group_size=16, usando escalas FP8-E4M3 por bloque y una escala global co-fundida de forma identica en bits para los pares gate_proj/up_proj y q_proj/k_proj/v_proj. Las capas consideradas sensibles (embed_tokens y lm_head sin atar, de 128K entradas, y las 161 RMSNorms) permanecen intactas en BF16. El artefacto se construye desde el commit fijado b1c0b44b4369b597ad119a196caf79a9c40e141e con validacion estructural previa y sumas SHA256 verificables.

## Capacidades

- Generacion de texto y razonamiento multi-paso con cadenas de pensamiento (etiquetas think heredadas del modelo base).
- Razonamiento matematico y resolucion de problemas cuantitativos.
- Generacion y depuracion de codigo.
- Conversacion multi-turno (pipeline text-generation, conversational).
- Capacidades multilingues, con enfasis en ingles y chino.
- No se documenta soporte explicito de tool calling, function calling, agentes, vision ni audio en la informacion disponible.

## Casos de uso

- Servicio de razonamiento en una sola GPU: el checkpoint de 39,78 GiB cabe en una L40S de 48 GB o una A100/H100 de 80 GB, lo que permite desplegar un modelo de 70B con vLLM sin necesidad de paralelismo tensor en dos nodos o dos GPU.
- Asistente de resolucion de problemas matematicos: el modelo destilado de R1 genera cadenas de razonamiento paso a paso adecuadas para tutoria o correccion automatica de ejercicios.
- Generacion de codigo en pipelines internos: puede integrarse como backend de vLLM para autocompletado, explicacion de codigo o generacion de pruebas unitarias en entornos con GPU unica.
- Analisis y sintesis de documentacion tecnica larga: el modelo base soporta contextos extensos (128K segun la model card del base), util para resumir informes o extraer requisitos de especificaciones.
- Chat multilingue en ingles y chino: atencion a usuarios en ambos idiomas con un unico despliegue.
- Evaluacion comparativa de tecnicas de cuantizacion: al publicarse junto a la variante MXFP4 del mismo autor, sirve como banco de pruebas para medir el impacto de NVFP4 frente a MXFP4 en tareas de razonamiento.
- Prototipado en estaciones de trabajo Blackwell: con una RTX PRO 6000 de 96 GB se puede ejecutar el modelo completo en local para experimentacion e investigacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo reporta metricas de fidelidad de cuantizacion:

| Metrica | Valor |
|---|---|
| Tamano del checkpoint | 39,78 GiB (42,71 GB) |
| Reduccion frente a BF16 | -69,7 % (desde 131,42 GiB) |
| SQNR medio | 20,633 dB |
| SQNR minimo | 20,42 dB |
| RMSE | ~9,30 % |
| Capas lineales cuantizadas | 560 |
| Capas preservadas en BF16 | embed_tokens, lm_head, 161 RMSNorms (3,92 GiB) |

## Requisitos de hardware

- VRAM estimada para inferencia: ~40 GiB de pesos; con cache KV y overhead de vLLM se recomienda al menos 48 GB para contextos moderados.
- GPU recomendadas: 1x L40S (48 GB), 1x RTX 6000 Ada (48 GB), 1x A100 (80 GB), 1x H100 (80 GB), 1x RTX PRO 6000 Blackwell (96 GB).
- No cabe en GPU de consumo (24 GB o menos) en esta cuantizacion; para ello seria necesario un formato GGUF de menor precision no disponible en esta publicacion.
- Opciones de despliegue: vLLM (libreria declarada, formato compressed-tensors NVFP4); no se documentan builds GGUF, Ollama ni TGI para este repo.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tamano en disco | Licencia | Despliegue |
|---|---|---|---|---|---|
| IteraCompute/DeepSeek-R1-Distill-Llama-70B-NVFP4 | ~70B densos | no disponible | 39,78 GiB | MIT | 1x 48-96 GB GPU (vLLM, Blackwell/Hopper) |
| IteraCompute/DeepSeek-R1-Distill-Llama-70B-MXFP4 | ~70B densos | no disponible | 37,78 GiB | MIT | 1x 48-80 GB (Blackwell, Marlin, ROCm) |
| deepseek-ai/DeepSeek-R1-Distill-Llama-70B (BF16) | ~70B densos | 128K (segun model card del base) | 131,42 GiB | MIT | 2x 80 GB A100/H100 o 4x 48 GB |

La variante NVFP4 prioriza fidelidad (20,633 dB de SQNR frente a 18,962 dB de la MXFP4) a cambio de un checkpoint ligeramente mayor; la MXFP4 ofrece mayor compatibilidad de hardware (Marlin, ROCm) y un tamano menor.

## Limitaciones y advertencias

- Riesgo de alucinacion inherente a los modelos de lenguaje, especialmente en contextos largos o tareas fuera del dominio de razonamiento.
- La cuantizacion introduce una perdida de fidelidad (~9,30 % de RMSE en las capas lineales); no se han publicado evaluaciones de tareas que cuantifiquen el impacto en precision final.
- El soporte de idiomas se limita a ingles, chino y multilingue generico; el rendimiento en castellano no esta documentado.
- El despliegue requiere hardware NVIDIA Blackwell o Hopper y vLLM con soporte compressed-tensors NVFP4; no hay builds GGUF para GPU de consumo.
- La licencia MIT permite uso comercial sin restricciones, pero el usuario debe verificar el cumplimiento de la licencia del modelo base (tambien MIT).
- El recuento de parametros del repo no esta verificado y no debe usarse para inferir el tamano de los pesos.
- La fecha de creacion del repo (diciembre de 2026) y el bajo numero de descargas (66) indican un artefacto reciente con poca validacion comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/IteraCompute/DeepSeek-R1-Distill-Llama-70B-NVFP4
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-R1-Distill-Llama-70B
- Variante MXFP4: https://huggingface.co/IteraCompute/DeepSeek-R1-Distill-Llama-70B-MXFP4
- Coleccion de cuantizaciones FP4 de IteraCompute: https://huggingface.co/collections/IteraCompute/nvfp4-and-mxfp4-open-weight-quantizations-6b17b7402d966c3919ccd775
- Web del autor: https://iteracompute.com/models/
- IteraBot Desktop: https://iteracompute.com/harness/
