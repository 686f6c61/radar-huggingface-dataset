# IteraCompute/gemma-4-31B-it-MXFP4

## Resumen

IteraCompute/gemma-4-31B-it-MXFP4 es una cuantizacion de precision mixta OCP MXFP4 (W4A16, `group_size=32`, escalas E8M0 con busqueda MSE) del modelo multimodal google/gemma-4-31B-it, publicada por IteraCompute bajo licencia Apache-2.0. El objetivo es reducir el checkpoint BF16 original de 58,25 GiB a 18,19 GiB (-68,8 %), de modo que un modelo de 31B con torre de vision pueda servirse en una unica GPU de 24-32 GB (RTX 4090, A100, H100 via Marlin, Blackwell RTX 5090/RTX PRO 6000 y AMD ROCm).

La cuantizacion afecta a 410 matrices lineales densas del LLM a lo largo de sus 60 capas (14,49 GiB en MXFP4), mientras que se conservan intactos en BF16 la torre de vision completa (355 tensores `model.vision_tower.*`), `embed_vision.embedding_projection`, los `embed_tokens` de 262K, `layer_scalar` y todas las RMSNorms (3,70 GiB en total). El artefacto se distribuye en formato safetensors con metadatos `compressed-tensors` para vLLM, en 5 shards y 1.598 tensores.

Su relevancia actual es practica: permite desplegar un modelo multimodal con capacidad de razonamiento en hardware consumer de gama alta y en aceleradores AMD, algo inviable con el BF16 original, a cambio de una perdida de fidelidad lineal medida en 18,938 dB de SQNR medio (minimo 18,53 dB, RMSE aproximado del 11,30 %).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (Gemma4ForConditionalGeneration, segun la model card); detalles internos de capas no disponibles |
| Parametros totales | 31B (segun el nombre del modelo base; recuento no verificado) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | OCP MXFP4 W4A16 con `group_size=32` y escalas E8M0 calibradas por MSE; vision, embeddings y normas en BF16 nativo |
| Idiomas soportados | Ingles, chino y multilingue (segun tags de la model card) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (5 shards, 1.598 tensores) con metadatos `compressed-tensors`; libreria vLLM |

## Arquitectura y entrenamiento

El modelo base es google/gemma-4-31B-it, un modelo multimodal de tipo image-text-to-text con torre de vision y capacidad de razonamiento, segun los tags de la model card. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO en el modelo original.

Esta publicacion no es un modelo entrenado desde cero, sino una cuantizacion post-entrenamiento construida desde el commit fijado `842da3794eaa0b77d5f08bae87a17459d91ff475` del modelo base. La innovacion tecnica es el esquema OCP MXFP4 con busqueda de exponente E8M0 por bloque para minimizar el error cuadratico medio: se cuantizan 410 matrices lineales densas en las 60 capas del LLM, dejando en BF16 los tensores sensibles (torre de vision, proyeccion de embeddings, embeddings de tokens, `layer_scalar` y RMSNorms). El pipeline de cuantizacion es abierto y verificable, con `scripts/validate_artifact.py`, `SHA256SUMS` bit-exacto y `quantization-run.json`; el codigo esta en el repositorio IteraCompute/qwen4-35b-a3b-quant. Existe una variante hermana NVFP4 con `group_size=16` y escalas FP8-E4M3 que logra unos 1,5 dB mas de SQNR lineal (20,471 dB) pero con mayor huella (19,04 GiB).

## Capacidades

- Generacion de texto conversacional en modo instruct (`-it`).
- Razonamiento: el modelo base esta etiquetado como `reasoning`; no se detalla si usa etiquetas think.
- Multimodalidad image-text-to-text: entrada de imagenes y texto mediante torre de vision conservada en BF16 nativo.
- Capacidades multilingues: ingles, chino y otros idiomas (tag `multilingual`).
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades de codigo, matematicas o audio: no disponibles en la informacion proporcionada.

## Casos de uso

- Despliegue multimodal en una sola GPU consumer: con 18,19 GiB de pesos, el modelo cabe en una RTX 4090 de 24 GB usando Marlin, lo que permite montar un asistente vision-lenguaje local sin infraestructura de centro de datos.
- Analisis de documentos e imagenes en entornos con requisitos de soberania de datos: la torre de vision en BF16 nativo preserva la calidad de extraccion visual, adecuada para digitalizacion de facturas, formularios o capturas de pantalla en local.
- Servicio de chat multilingue en ingles y chino: el modelo base soporta ambos idiomas y el tag multilingue, por lo que es apto para atencion al cliente bilingue siempre que se valide el contexto maximo (no disponible).
- Inferencia en aceleradores AMD ROCm: la model card declara compatibilidad ROCm, lo que permite desplegar el modelo en GPUs AMD con 24-32 GB como alternativa a NVIDIA.
- Prototipado rapido de aplicaciones de razonamiento multimodal: la reduccion del 68,8 % de VRAM frente a BF16 acelera la carga del modelo y reduce el coste por instancia en pruebas de concepto.
- Evaluacion comparativa de esquemas de cuantizacion: al publicarse junto a la variante NVFP4 y con telemetria de SQNR, sirve para medir el impacto de MXFP4 frente a NVFP4 en tareas reales antes de fijar un estandar de despliegue.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La unica metrica de calidad reportada es la fidelidad de cuantizacion:

| Metrica | Valor |
|---|---|
| SQNR lineal medio | 18,938 dB |
| SQNR lineal minimo | 18,53 dB |
| RMSE aproximado | 11,30 % |
| Matrices cuantizadas | 410 (60 capas) |
| Tamano del checkpoint | 18,19 GiB (-68,8 % frente a 58,25 GiB en BF16) |

## Requisitos de hardware

- VRAM estimada para inferencia: 18,19 GiB de pesos en MXFP4; con KV cache y overhead de runtime, el objetivo declarado es una GPU de 24-32 GB.
- GPU recomendadas: NVIDIA RTX 4090 (24 GB, via Marlin), A100 y H100 (via Marlin), Blackwell RTX 5090 y RTX PRO 6000; AMD ROCm.
- Cabe en GPU consumer: si, en RTX 4090 de 24 GB y en RTX 5090; el BF16 original requeria 1x 80 GB A100/H100 o 2x 48 GB.
- Opciones de despliegue: vLLM con `compressed-tensors` (soporte nativo declarado); no se mencionan llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / cuantizacion | Licencia | VRAM objetivo |
|---|---|---|---|---|---|
| IteraCompute/gemma-4-31B-it-MXFP4 | 31B | No disponible | MXFP4 W4A16, 18,19 GiB | Apache-2.0 | 1x 24-32 GB |
| IteraCompute/gemma-4-31B-it-NVFP4 | 31B | No disponible | NVFP4, 19,04 GiB, SQNR 20,471 dB | Apache-2.0 | 1x 24-32 GB (Blackwell) o 1x 40-48 GB |
| google/gemma-4-31B-it (BF16) | 31B | No disponible | BF16, 58,25 GiB | Apache-2.0 | 1x 80 GB o 2x 48 GB |

La diferencia clave entre las dos cuantizaciones de IteraCompute es el compromiso entre fidelidad y portabilidad: NVFP4 ofrece mayor SQNR pero esta orientada a Blackwell, mientras que MXFP4 es un estandar abierto OCP con soporte en Marlin (RTX 4090, A100, H100) y ROCm, con un checkpoint ligeramente menor.

## Limitaciones y advertencias

- La cuantizacion introduce un error de reconstruccion lineal con RMSE aproximado del 11,30 % y SQNR minimo de 18,53 dB; no se han publicado evaluaciones de tareas (MMLU, HumanEval, etc.) que cuantifiquen la degradacion real.
- El recuento de parametros de 31B procede del nombre del modelo y no esta verificado.
- No se dispone de datos sobre longitud de contexto, sesgos, tasa de alucinacion ni comportamiento en idiomas distintos del ingles y el chino.
- Compatibilidad de despliegue limitada a vLLM con `compressed-tensors`; no se documentan alternativas como llama.cpp u Ollama.
- La licencia Apache-2.0 permite uso comercial, pero debe verificarse que el modelo base google/gemma-4-31B-it se distribuye efectivamente bajo esa misma licencia, ya que los modelos Gemma de Google suelen usar licencias propias.
- El modelo tiene un uso muy reducido en el momento de la ficha (31 descargas, 0 likes), por lo que la validacion comunitaria es practicamente inexistente.
- La torre de vision se mantiene en BF16, de modo que el ahorro de VRAM se concentra en el LLM; el coste de activaciones y KV cache del componente visual no se detalla.

## Enlaces

- Hugging Face: https://huggingface.co/IteraCompute/gemma-4-31B-it-MXFP4
- Modelo base: https://huggingface.co/google/gemma-4-31B-it
- Variante NVFP4: https://huggingface.co/IteraCompute/gemma-4-31B-it-NVFP4
- Coleccion de cuantizaciones FP4 de IteraCompute: https://huggingface.co/collections/IteraCompute/nvfp4-and-mxfp4-open-weight-quantizations-6b17b7402d966c3919ccd775
- Repositorio del pipeline de cuantizacion: https://github.com/IteraCompute/qwen4-35b-a3b-quant
- Web de IteraCompute: https://iteracompute.com/models/
- IteraBot Desktop: https://iteracompute.com/harness/
