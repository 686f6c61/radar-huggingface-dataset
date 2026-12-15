# IteraCompute/gemma-4-31B-it-MXFP4

## Resumen
IteraCompute/gemma-4-31B-it-MXFP4 es una cuantizacion de precision mixta en formato OCP MXFP4 (W4A16, group_size=32, escalas E8M0 calibradas por MSE) del modelo google/gemma-4-31B-it, publicado por IteraCompute bajo licencia Apache-2.0. El objetivo es reducir el peso en BF16 de 58,25 GiB a 18,19 GiB (-68,8 %), permitiendo desplegar un modelo multimodal de 31B en una unica GPU de 24-32 GB (RTX 4090, A100, H100 con kernel Marlin, Blackwell RTX 5090/RTX PRO 6000 y AMD ROCm).

La cuantizacion afecta a 410 matrices lineales densas del LLM en las 60 capas, mientras que el vision tower completo (355 tensores), la proyeccion embed_vision, los 262K embed_tokens, los layer_scalar y todas las RMSNorms se conservan en BF16 nativo. El checkpoint ocupa 18,19 GiB repartidos en 5 shards (1.598 tensores) y se sirve con vLLM mediante compressed-tensors.

Es relevante porque demuestra que es posible llevar un modelo multimodal con capacidad de razonamiento a hardware consumer de gama alta manteniendo una fidelidad de cuantizacion media de 18,938 dB SQNR (minimo 18,53 dB), con un pipeline abierto y verificable (SHA256SUMS, quantization-run.json y scripts de validacion).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (Gemma4ForConditionalGeneration), con vision tower y proyeccion embed_vision |
| Parametros totales | 31B (segun nombre del modelo base; no verificado en la informacion disponible) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | OCP MXFP4 (W4A16, group_size=32, escalas E8M0 calibradas por MSE); vision tower, embeddings, layer_scalar y RMSNorms en BF16 nativo |
| Idiomas soportados | Ingles, chino y multilingue |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (5 shards, 1.598 tensores), compatible con vLLM via compressed-tensors |

## Arquitectura y entrenamiento
El modelo base google/gemma-4-31B-it es un transformer multimodal de la familia Gemma 4, con un vision tower y una proyeccion embed_vision que alimentan al LLM. Esta publicacion no reentrena el modelo: aplica una cuantizacion post-entrenamiento OCP MXFP4 sobre 410 matrices lineales densas en las 60 capas del LLM, usando busqueda de exponente por bloque con criterio MSE (E8M0) y group_size=32. El resultado es un checkpoint W4A16 de 18,19 GiB, de los cuales 14,49 GiB corresponden a las matrices cuantizadas y 3,70 GiB a tensores BF16 preservados.

La innovacion tecnica destacable es la preservacion 100 % en BF16 de las capas sensibles (vision tower completo, embed_vision.embedding_projection, embed_tokens de 262K, layer_scalar y RMSNorms), lo que reduce el impacto de la cuantizacion en la parte multimodal. El pipeline es abierto y verificable, con scripts de validacion estructural y sumas SHA256, y se construyo desde el commit fijado 842da3794eaa0b77d5f08bae87a17459d91ff475 del modelo base. No se dispone de informacion sobre datos de entrenamiento, numero de tokens, composicion del dataset ni procesos de RLHF o DPO del modelo base en la informacion proporcionada.

## Capacidades
- Generacion de texto y razonamiento, segun la etiqueta reasoning de la model card.
- Procesamiento multimodal image-text-to-text (pipeline declarado image-text-to-text).
- Capacidades multilingues (ingles, chino y multilingue).
- Conversacion multi-turno (etiqueta conversational).
- Compatible con vLLM via compressed-tensors, lo que habilita despliegues con batching continuo.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte explicito de agentes y multi-step reasoning: no disponible en la informacion proporcionada (solo etiqueta reasoning).
- Modo thinking con etiquetas think: no disponible en la informacion proporcionada.
- Capacidades de audio: no disponible.

## Casos de uso
- Asistente multimodal en una unica GPU de 24-32 GB: el checkpoint de 18,19 GiB permite servir el modelo en una RTX 4090, RTX 5090, A100 40 GB o H100 con margen para KV cache, algo inviable con el BF16 de 58,25 GiB.
- Analisis de documentos con imagenes: al conservar el vision tower en BF16 nativo, el modelo mantiene la calidad de percepcion visual para tareas de extraccion de informacion de capturas, formularios o graficos.
- Atencion al cliente multilingue: el soporte de ingles, chino y multilingue permite conversaciones multi-turno con usuarios de distintos idiomas en un unico despliegue.
- Generacion de codigo asistida: el modelo base Gemma 4 31B Instruct esta orientado a instrucciones; la cuantizacion W4A16 reduce el coste de inferencia manteniendo la fidelidad lineal (18,938 dB SQNR medio).
- Razonamiento en entornos con VRAM limitada: la etiqueta reasoning indica capacidad de razonamiento; el formato MXFP4 habilita su uso en estaciones de trabajo con GPU consumer.
- Despliegue en infraestructura AMD ROCm: la model card declara compatibilidad con ROCm, lo que permite servir el modelo en aceleradores AMD sin recompilar el checkpoint.
- Evaluacion comparativa de cuantizaciones: al ser un build abierto y verificable (SHA256SUMS, quantization-run.json), sirve para reproducir estudios de fidelidad NVFP4 frente a MXFP4.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible. La unica metrica de calidad reportada es la fidelidad de cuantizacion:

| Metrica | Valor |
|---|---|
| Mean Linear SQNR | 18,938 dB |
| Min Linear SQNR | 18,53 dB |
| RMSE | ~11,30 % |
| Tamano del checkpoint | 18,19 GiB (-68,8 % frente a 58,25 GiB BF16) |
| Matrices cuantizadas | 410 lineales en 60 capas |
| Tensores BF16 preservados | Vision tower (355), embed_vision, embed_tokens (262K), layer_scalar, RMSNorms |

## Requisitos de hardware
- VRAM estimada para inferencia: 18,19 GiB de pesos; con overhead de vLLM y KV cache, se recomienda una GPU de 24-32 GB para contexto moderado.
- GPU recomendadas: NVIDIA RTX 4090 (24 GB, via Marlin), A100 40 GB, H100, Blackwell RTX 5090 y RTX PRO 6000, y aceleradores AMD con ROCm.
- Cabe en GPU consumer: si, en RTX 4090 (24 GB) y RTX 5090 (32 GB) con kernel Marlin o nativo Blackwell.
- Opciones de despliegue: vLLM con compressed-tensors (soporte declarado); llama.cpp, Ollama y TGI no se mencionan en la informacion disponible.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Tamano | Contexto | SQNR lineal | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| google/gemma-4-31B-it (BF16) | 58,25 GiB | No disponible | Referencia | Apache-2.0 | Hugging Face |
| IteraCompute/gemma-4-31B-it-NVFP4 | 19,04 GiB (-67,3 %) | No disponible | 20,471 dB | Apache-2.0 | Hugging Face |
| IteraCompute/gemma-4-31B-it-MXFP4 (este) | 18,19 GiB (-68,8 %) | No disponible | 18,938 dB | Apache-2.0 | Hugging Face |

La version NVFP4 ofrece mayor fidelidad (~1,5 dB mas de SQNR) en Blackwell gracias a group_size=16 y escalas FP8-E4M3, mientras que MXFP4 prioriza compatibilidad cruzada (Marlin en RTX 4090/A100/H100 y ROCm) con un footprint ~0,8 GiB menor.

## Limitaciones y advertencias
- La cuantizacion W4A16 introduce perdida de fidelidad (RMSE ~11,30 %, SQNR minimo 18,53 dB); puede degradar tareas sensibles a precision numerica como matematicas o codigo complejo.
- Riesgo de alucinacion inherente al modelo base; no se han publicado evaluaciones especificas del checkpoint cuantizado.
- La longitud de contexto no esta documentada en la informacion disponible; debe consultarse la model card del modelo base.
- Idiomas declarados: ingles, chino y multilingue; el rendimiento en castellano no esta verificado.
- Licencia Apache-2.0: permite uso comercial, pero deben revisarse las condiciones del modelo base google/gemma-4-31B-it.
- El soporte se limita a vLLM con compressed-tensors; otros runtimes (llama.cpp, Ollama) no estan confirmados.
- El checkpoint se publico el 15 de diciembre de 2026 con 0 descargas y 0 likes; no hay evidencia de uso en produccion ni validacion independiente.
- El recuento de parametros de 31B procede del nombre del modelo y no esta verificado en la informacion disponible.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/IteraCompute/gemma-4-31B-it-MXFP4
- Modelo base: https://huggingface.co/google/gemma-4-31B-it
- Version NVFP4 hermana: https://huggingface.co/IteraCompute/gemma-4-31B-it-NVFP4
- Coleccion de cuantizaciones FP4 de IteraCompute: https://huggingface.co/collections/IteraCompute/nvfp4-and-mxfp4-open-weight-quantizations-6b17b7402d966c3919ccd775
- Pagina de modelos de IteraCompute: https://iteracompute.com/models/
- IteraBot Desktop: https://iteracompute.com/harness/
- Repositorio del pipeline de cuantizacion: https://github.com/IteraCompute/qwen4-35b-a3b-quant
