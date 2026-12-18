# IteraCompute/Matilda-Quokka-1-40B-NVFP4

## Resumen

Matilda-Quokka-1-40B-NVFP4 es una cuantizacion en precision mixta NVFP4 (W4A16) del modelo base Maincode/Matilda-Quokka-1-40B, un transformer hibrido denso de 40.000 millones de parametros desarrollado por Maincode y cuantizado por IteraCompute. El modelo combina 96 capas hibridas: 72 capas Gated DeltaNet (atencion recurrente lineal con compuertas) y 24 capas de atencion completa, con hidden_size de 5120, intermediate_size de 17408 y un vocabulario de 248.000 tokens.

El problema que resuelve esta variante es el coste de despliegue: el checkpoint BF16 original ocupa 72,88 GiB y requiere 1-2 GPU de 80 GB, mientras que esta version NVFP4 lo comprime a 24,02 GiB (-67,0%), lo que permite ejecutarlo en una unica RTX 5090 de 32 GB o una L40S de 48 GB. La cuantizacion aplica NVFP4 E2M1 con group_size=16 y escalas FP8-E4M3 a las 600 proyecciones lineales 2D, manteniendo en BF16 nativo todos los modulos sensibles (compuertas de estado Gated DeltaNet, embeddings, lm_head, layer norms y QK-norms) para preservar la estabilidad del estado recurrente en las 96 capas.

Es relevante ahora porque demuestra que un modelo de razonamiento de 40B con arquitectura hibrida puede desplegarse en hardware consumer Blackwell sin perdida apreciable de fidelidad (SQNR medio de 20,461 dB, RMSE aproximado del 9,48%). La licencia Apache-2.0 y la trazabilidad completa del proceso de cuantizacion (commit fijado, SHA256SUMS, quantization-run.json) facilitan su adopcion en entornos de produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrido: 96 capas (72 Gated DeltaNet + 24 Full-Attention), QuokkaForCausalLM |
| Parametros totales | 40B (modelo denso, sin parametros activos) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | NVFP4 E2M1 W4A16 con group_size=16 y escalas FP8-E4M3; modulos sensibles en BF16 nativo |
| Idiomas soportados | Ingles, chino y multilingue |
| Licencia | Apache-2.0 |
| Formato de pesos | Safetensors (compressed-tensors), 6 shards, 2.477 tensores, 24,02 GiB |

## Arquitectura y entrenamiento

El modelo base es un transformer hibrido de 96 capas que alterna 72 capas Gated DeltaNet con 24 capas de atencion completa. Gated DeltaNet es un mecanismo de atencion lineal recurrente con compuertas que reduce el coste computacional frente a la atencion cuadratica clasica, manteniendo un estado recurrente por capa. La configuracion incluye hidden_size=5120, intermediate_size=17408 y un vocabulario de 248.000 tokens con embeddings y lm_head no atados (untied).

La cuantizacion de IteraCompute aplica NVFP4 a las 600 proyecciones lineales 2D (19,12 GiB del checkpoint) y conserva 4,91 GiB en BF16 nativo. Los modulos protegidos incluyen todas las compuertas de estado de las 72 capas Gated DeltaNet (in_proj_a, in_proj_b, conv1d, A_log, dt_bias), los embeddings y lm_head de 248K, y todas las layer norms y QK-norms. Las proyecciones hermanas cofusionadas comparten escalas globales NVFP4 exactas. El proceso se ejecuto mediante cuantizacion en streaming desde el commit 86b1d4e3462822e60f077c1454d501cd24adfb15, con validacion estructural previa (scripts/validate_artifact.py) y ficheros SHA256SUMS y quantization-run.json. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO en el modelo base.

## Capacidades

- Generacion de texto conversacional y razonamiento (el modelo base esta etiquetado como reasoning model).
- Razonamiento multi-paso y cadenas de pensamiento (el tag reasoning indica soporte de modo de razonamiento extendido).
- Generacion de codigo y matematicas (capacidad esperada de un modelo de razonamiento de 40B, aunque no se detalla en la informacion disponible).
- Capacidades multilingues: ingles, chino y otros idiomas.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes: no disponible en la informacion proporcionada.
- Capacidades de vision o audio: no disponibles.
- Modo de pensamiento (thinking mode): el tag reasoning sugiere soporte, sin detalles adicionales.

## Casos de uso

- Razonamiento en produccion con una sola GPU: el modelo puede desplegarse en una RTX 5090 de 32 GB o L40S de 48 GB gracias a sus 24,02 GiB de pesos, lo que permite servir tareas de razonamiento multi-paso sin infraestructura de 80 GB.
- Asistentes conversacionales multilingues: con soporte de ingles, chino y multilingue, es adecuado para atencion al cliente o chatbots que requieran alternar idiomas en la misma conversacion.
- Generacion de codigo asistida: un modelo de 40B con modo de razonamiento puede integrarse en pipelines de desarrollo para completar, revisar o explicar codigo, siempre que se valide el soporte de tool calling en el modelo base.
- Analisis de documentos largos: la arquitectura hibrida con 72 capas Gated DeltaNet reduce el coste de atencion en secuencias largas, lo que favorece tareas de resumen y extraccion sobre documentos extensos (la longitud de contexto exacta no esta disponible).
- Investigacion sobre cuantizacion FP4: el checkpoint sirve como referencia reproducible para estudiar la fidelidad de NVFP4 en modelos hibridos, con SQNR medio de 20,461 dB y metricas verificables.
- Despliegue en entornos con restricciones de memoria: para equipos con una unica GPU consumer Blackwell, esta variante permite ejecutar un modelo de 40B que en BF16 exigiria 72,88 GiB.
- Evaluacion comparativa NVFP4 frente a MXFP4: IteraCompute publica una build hermana MXFP4 (~24,1 GiB) para comparar fidelidad y compatibilidad entre GPUs Blackwell, Hopper/Ampere (Marlin) y AMD ROCm.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. Los unicos datos de rendimiento son metricas de fidelidad de cuantizacion:

| Metrica | Valor |
|---|---|
| Tamano del checkpoint BF16 | 72,88 GiB (78,25 GB) |
| Tamano del checkpoint NVFP4 | 24,02 GiB (25,80 GB) |
| Reduccion de VRAM | -67,0% |
| SQNR medio de proyecciones lineales | 20,461 dB |
| SQNR minimo | 20,43 dB |
| RMSE aproximado | 9,48% |
| Proyecciones cuantizadas | 600 (19,12 GiB) |
| Modulos preservados en BF16 | 4,91 GiB |

## Requisitos de hardware

- VRAM estimada para inferencia: 24,02 GiB de pesos en NVFP4; con overhead de KV cache y activaciones, el modelo cabe en una GPU de 32 GB.
- GPU recomendadas: 1x RTX 5090 (32 GB, Blackwell), 1x L40S (48 GB), NVIDIA PRO 6000 o B200 para maximo rendimiento Blackwell.
- Compatibilidad consumer: si, en RTX 5090 de 32 GB; no cabe en GPUs de 24 GB.
- Modelo BF16 de referencia: requiere 1-2 GPU de 80 GB (A100/H100) o 2 GPU de 48 GB.
- Opciones de despliegue: vLLM (libreria declarada en el repo, con soporte de compressed-tensors NVFP4); la build hermana MXFP4 anade compatibilidad con Marlin (Hopper/Ampere) y AMD ROCm.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Hardware objetivo |
|---|---|---|---|---|---|
| IteraCompute/Matilda-Quokka-1-40B-NVFP4 | 40B denso | No disponible | NVFP4 W4A16 (24,02 GiB) | Apache-2.0 | 1x RTX 5090 32 GB / L40S 48 GB |
| Maincode/Matilda-Quokka-1-40B (BF16) | 40B denso | No disponible | BF16 (72,88 GiB) | Apache-2.0 | 1-2x 80 GB o 2x 48 GB |
| IteraCompute/Matilda-Quokka-1-40B-MXFP4 | 40B denso | No disponible | MXFP4 (~24,1 GiB) | Apache-2.0 | 1x RTX 5090, Marlin, AMD ROCm |

No se dispone de datos de benchmarks que permitan comparar el rendimiento en tareas con modelos de otros autores. La comparativa se limita a las tres variantes del mismo modelo base publicadas por Maincode e IteraCompute.

## Limitaciones y advertencias

- La cuantizacion NVFP4 introduce un error de cuantizacion medido (RMSE aproximado del 9,48%, SQNR medio de 20,461 dB); aunque los modulos sensibles se conservan en BF16, no se han publicado evaluaciones de tareas que cuantifiquen el impacto en calidad.
- La compatibilidad de NVFP4 esta orientada a NVIDIA Blackwell (RTX 5090, PRO 6000, B200); para Hopper/Ampere o AMD ROCm debe usarse la build MXFP4.
- No se dispone de informacion sobre sesgos conocidos, tasas de alucinacion ni limitaciones de contexto del modelo base.
- La longitud de contexto no esta documentada en la informacion disponible, lo que impide planificar cargas de trabajo con secuencias largas sin validacion previa.
- El soporte de tool calling y de agentes no esta confirmado en la informacion proporcionada.
- La licencia Apache-2.0 permite uso comercial, pero el modelo base y la cuantizacion deben verificarse contra los terminos del repositorio original de Maincode.
- El recuento de parametros no esta verificado por la plataforma; el tamano de 40B procede de la model card del autor.
- El modelo se publico el 18 de diciembre de 2026 y no registra descargas ni likes, por lo que no existe validacion comunitaria independiente.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/IteraCompute/Matilda-Quokka-1-40B-NVFP4
- Modelo base: https://huggingface.co/Maincode/Matilda-Quokka-1-40B
- Build hermana MXFP4: https://huggingface.co/IteraCompute/Matilda-Quokka-1-40B-MXFP4
- Coleccion de cuantizaciones FP4 de IteraCompute: https://huggingface.co/collections/IteraCompute/nvfp4-and-mxfp4-open-weight-quantizations-6b17b7402d966c3919ccd775
- Web de IteraCompute (modelos): https://iteracompute.com/models/
- IteraBot Desktop: https://iteracompute.com/harness/
