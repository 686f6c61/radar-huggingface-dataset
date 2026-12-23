# IteraCompute/Mistral-Small-3.2-24B-Instruct-2506-MXFP4

## Resumen

Mistral-Small-3.2-24B-Instruct-2506-MXFP4 es una cuantizacion de precision mixta en formato OCP MXFP4 del modelo multimodal Mistral-Small-3.2-24B-Instruct-2506 de Mistral AI, publicada por IteraCompute. El modelo base combina un backbone de lenguaje de 24B parametros y 40 capas con una torre de vision Pixtral de 24 capas (218 tensores de vision) y tokenizer nativo Tekken v7, orientado a tareas image-text-to-text con soporte de function calling.

La relevancia de esta version radica en la compresion: reduce el checkpoint de 44,73 GiB en BF16 a 14,32 GiB (-68,0%), lo que permite desplegar el modelo completo en una unica GPU de 16-24 GB (Blackwell, Marlin en Hopper/Ampere o AMD ROCm). Se cuantizan 280 proyecciones lineales con OCP MXFP4 (group_size=32, escalas E8M0 seleccionadas por busqueda MSE de 3 candidatos por bloque), manteniendo en BF16 nativo todos los tensores sensibles: la torre de vision Pixtral completa, el multi_modal_projector, patch_merger, embeddings, lm_head y RMSNorms.

El resultado es un checkpoint de 15,4 GB de repositorio, con una fidelidad media de 18,963 dB SQNR (minimo 18,02 dB), pensado para inferencia con vLLM en entornos de un solo acelerador.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mistral3ForConditionalGeneration: backbone de lenguaje de 40 capas + torre de vision Pixtral de 24 capas; cuantizacion OCP MXFP4 con compressed-tensors |
| Parametros totales | 24B (modelo base); recuento sin verificar en el repo cuantizado |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | OCP MXFP4 (group_size=32, escalas E8M0, busqueda MSE de 3 candidatos por bloque); BF16 nativo en modulos sensibles |
| Idiomas soportados | en, zh, multilingue |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (4 shards, 865 tensores), libreria vllm |

## Arquitectura y entrenamiento

El modelo base es un transformer multimodal de tipo Mistral3: un backbone de lenguaje de 24B parametros y 40 capas acoplado a una torre de vision Pixtral de 24 capas con 218 tensores, mas un multi_modal_projector y patch_merger que conectan ambos dominios. Usa el tokenizer nativo Tekken v7 (tekken.json, params.json) y dispone de embeddings y lm_head no atados (131K).

Esta version de IteraCompute no reentrena el modelo: aplica cuantizacion post-entrenamiento en streaming desde el commit fijado 95a6d26c4bfb886c58daf9d3f7332c857cb27b43 del modelo base. Se cuantizan 280 proyecciones elegibles (11,00 GiB) con OCP MXFP4 y se preservan 3,32 GiB en BF16/FP32 nativo. La cuantizacion busca compatibilidad cruzada de proveedor: NVIDIA Blackwell, Marlin para Hopper/Ampere y AMD ROCm. El proceso es reproducible, con validacion estructural (scripts/validate_artifact.py), SHA256SUMS y quantization-run.json. No se dispone de informacion sobre datos de entrenamiento, RLHF o DPO del modelo base en la informacion proporcionada.

## Capacidades

- Generacion de texto y razonamiento en el backbone de lenguaje de 24B parametros.
- Capacidades multimodales de imagen a texto: descripcion de imagenes, razonamiento sobre documentos, graficos y diagramas, gracias a la torre Pixtral preservada en BF16.
- Function calling / tool calling, segun los tags del modelo.
- Soporte de agentes y razonamiento multi-paso (instruct).
- Capacidades multilingues con enfasis en ingles y chino.
- Tokenizer nativo Tekken v7.
- Modo instruct optimizado para seguimiento de instrucciones (variante 2506).

## Casos de uso

- Atencion al cliente automatizada: conversaciones multi-turno con entrada de imagenes (capturas, documentos, facturas) aprovechando el pipeline image-text-to-text y el soporte de function calling para consultar sistemas internos.
- Extraccion de informacion de documentos: procesamiento de facturas, formularios y graficos en una unica GPU de 16-24 GB, con la torre de vision en BF16 para mantener precision en lectura de texto en imagen.
- Generacion de codigo en produccion: el soporte de tool calling permite integrar el modelo en pipelines de CI/CD para revision de codigo, generacion de tests o explicacion de errores a partir de capturas de logs.
- Asistentes de escritorio con IA: el checkpoint cabe en GPUs consumer de 16-24 GB (RTX 4090, RTX 5090, L4), lo que habilita despliegues locales de un asistente multimodal (el autor menciona IteraBot Desktop como caso de uso).
- Analisis de imagenes tecnicas: interpretacion de diagramas de arquitectura, grafos y capturas de dashboards para resumenes y diagnostico, con el projector y patch_merger sin cuantizar.
- Agentes autonomos multi-paso: tareas que combinan razonamiento, llamadas a herramientas y lectura de imagenes, desplegables con vLLM en una sola GPU.
- Despliegue en AMD ROCm: alternativa para entornos con aceleradores AMD, ya que la cuantizacion MXFP4 declara soporte ROCm.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. Los unicos datos de rendimiento proporcionados son metricas de fidelidad de cuantizacion:

| Metrica | Valor |
|---|---|
| Tamano del checkpoint BF16 de referencia | 44,73 GiB (48,02 GB) |
| Tamano de esta version MXFP4 | 14,32 GiB (15,37 GB) |
| Reduccion frente a BF16 | -68,0% |
| SQNR medio (proyecciones lineales) | 18,963 dB |
| SQNR minimo | 18,02 dB |
| RMSE de cuantizacion | ~11,27% |
| Proyecciones cuantizadas | 280 (11,00 GiB) |
| Modulos preservados en BF16/FP32 | 3,32 GiB |

## Requisitos de hardware

- VRAM estimada para inferencia: el checkpoint pesa 14,32 GiB; con overhead de KV cache y activaciones, el autor indica un tier practico de 1x 16-24 GB.
- GPU recomendadas: NVIDIA Blackwell (RTX 5090, RTX PRO 6000, B200), Marlin en Hopper/Ampere, AMD ROCm; el modelo base en BF16 requeria 1x 48 GB L40S o 80 GB A100.
- Cabe en GPU consumer: si, en RTX 4090 (24 GB) y RTX 5090 (32 GB), segun el tier indicado por el autor.
- Opciones de despliegue: vLLM (libreria declarada del repo), con kernels Marlin y soporte Blackwell/ROCm. No se mencionan llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Formato | Tamano | SQNR medio | GPU objetivo | Licencia |
|---|---|---|---|---|---|
| Mistral-Small-3.2-24B-Instruct-2506 (BF16) | BF16 | 44,73 GiB | referencia | 1x 48 GB L40S / 80 GB A100 | Apache-2.0 |
| Mistral-Small-3.2-24B-Instruct-2506-NVFP4 (IteraCompute) | NVFP4 | 14,96 GiB (-66,5%) | 20,453 dB | 1x 16-24 GB RTX 5090 / 4090 / L4 | Apache-2.0 |
| Mistral-Small-3.2-24B-Instruct-2506-MXFP4 (esta version) | OCP MXFP4 | 14,32 GiB (-68,0%) | 18,963 dB | 1x 16-24 GB Blackwell / Marlin / ROCm | Apache-2.0 |

La version NVFP4 ofrece mayor fidelidad (20,453 dB frente a 18,963 dB) pero esta orientada a NVIDIA Blackwell y ocupa ligeramente mas (14,96 GiB frente a 14,32 GiB). La version MXFP4 prioriza portabilidad cruzada (Blackwell, Marlin, ROCm) y un tamano algo menor.

## Limitaciones y advertencias

- La cuantizacion a 4 bits introduce degradacion respecto al BF16: SQNR medio de 18,963 dB y RMSE de ~11,27%; no hay evaluaciones de tareas publicadas que cuantifiquen la perdida de calidad real.
- La torre de vision, el projector y los embeddings se mantienen en BF16, por lo que el ahorro de memoria se concentra en las proyecciones del backbone de lenguaje.
- Riesgo de alucinacion inherente a los modelos de lenguaje; no se documentan mitigaciones especificas en esta version.
- Sesgos conocidos del modelo base no documentados en la informacion disponible.
- Licencia Apache-2.0: permite uso comercial, pero conviene verificar los terminos del modelo base de Mistral AI.
- El recuento de parametros del repo no esta verificado; no debe inferirse VRAM a partir de el.
- El soporte de idiomas declarado se limita a en, zh y multilingue generico; no hay evaluacion detallada para castellano.
- Requiere vLLM con soporte de compressed-tensors y kernels MXFP4/Marlin; otros runtimes no estan documentados.
- El modelo fue creado y actualizado en diciembre de 2026 segun los metadatos del repo; verificar la vigencia de las versiones de vLLM recomendadas.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/IteraCompute/Mistral-Small-3.2-24B-Instruct-2506-MXFP4
- Modelo base: https://huggingface.co/mistralai/Mistral-Small-3.2-24B-Instruct-2506
- Version NVFP4 hermana: https://huggingface.co/IteraCompute/Mistral-Small-3.2-24B-Instruct-2506-NVFP4
- Coleccion de cuantizaciones FP4 de IteraCompute: https://huggingface.co/collections/IteraCompute/nvfp4-and-mxfp4-open-weight-quantizations-6b17b7402d966c3919ccd775
- Web de IteraCompute: https://iteracompute.com/models/
- IteraBot Desktop: https://iteracompute.com/harness/
