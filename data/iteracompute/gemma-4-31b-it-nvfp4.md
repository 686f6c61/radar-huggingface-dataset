# IteraCompute/gemma-4-31B-it-NVFP4

## Resumen

IteraCompute/gemma-4-31B-it-NVFP4 es una cuantizacion NVFP4 (W4A16, formato compressed-tensors) del modelo multimodal google/gemma-4-31B-it, publicada por IteraCompute. El modelo base es un Gemma 4 de 31B parametros con arquitectura Gemma4ForConditionalGeneration (60 capas, hidden_size de 5376) que acepta entradas de texto e imagen (pipeline image-text-to-text). La cuantizacion reduce el checkpoint de 58,25 GiB en BF16 a 19,04 GiB (-67,3 %), lo que permite servir el modelo en una sola GPU de 24-32 GB en lugar de requerir una A100/H100 de 80 GB o dos GPU de 48 GB.

La propuesta diferencial de esta build es la fidelidad de la cuantizacion: las 410 matrices lineales densas del LLM se cuantizan a NVFP4 E2M1 con group_size=16 y escalas de bloque FP8-E4M3, obteniendo un SQNR medio de 20,471 dB (minimo 20,36 dB, RMSE aproximado del 9,47 %). Ademas, el tower de vision completo (355 tensores model.vision_tower.*), la proyeccion model.embed_vision.embedding_projection, los embeddings de vocabulario de 262K y todas las RMSNorm y layer_scalar se conservan en BF16 nativo. El modelo esta pensado para inferencia con vLLM sobre NVIDIA Blackwell (RTX 5090, RTX PRO 6000, B200), con una build hermana MXFP4 para ecosistemas mas amplios.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (Gemma4ForConditionalGeneration), 60 capas, hidden_size 5376 |
| Parametros totales | 31B (segun nombre del modelo; recuento sin verificar) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | NVFP4 (W4A16, E2M1, group_size=16, escalas FP8-E4M3); vision, embeddings y normas en BF16 nativo |
| Idiomas soportados | en, zh, multilingue |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (5 shards, 2008 tensores), libreria vllm / compressed-tensors |

## Arquitectura y entrenamiento

El modelo base google/gemma-4-31B-it es un transformer multimodal de 60 capas con hidden_size de 5376, capaz de procesar texto e imagen (pipeline image-text-to-text) y con capacidad de razonamiento segun las etiquetas del repositorio. Esta build no entrena el modelo: es una cuantizacion post-entrenamiento derivada del commit fijado 842da3794eaa0b77d5f08bae87a17459d91ff475 del modelo base.

La cuantizacion aplica NVFP4 E2M1 con group_size=16 a las 410 matrices lineales densas del LLM (15,34 GiB en total), usando escalas de bloque FP8-E4M3 y weight_global_scale co-fusionado de forma identica en bits para los pares gate_proj/up_proj y q_proj/k_proj/v_proj. Los 3,70 GiB restantes corresponden a vision tower, embeddings, proyeccion de vision y normas, preservados en BF16. El pipeline de cuantizacion es abierto y verificable (scripts/validate_artifact.py, SHA256SUMS, quantization-run.json).

## Capacidades

- Generacion de texto conversacional multi-turno (pipeline conversational).
- Comprension de imagen y texto (image-text-to-text): OCR, interpretacion de graficos y descripcion visual, con el tower de vision en BF16 nativo.
- Razonamiento (etiquetas think segun los tags del repositorio).
- Capacidades multilingues: ingles, chino y multilingue.
- Integracion con vLLM y el formato compressed-tensors para despliegue en produccion.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y multi-step reasoning: no disponible en la informacion proporcionada.

## Casos de uso

- Atencion al cliente automatizada: el modelo puede gestionar conversaciones multi-turno con contexto largo; el checkpoint de 19,04 GiB permite servir la conversacion completa en una sola GPU de 32 GB sin trocear el modelo.
- Procesamiento de documentos con OCR: el tower de vision se conserva en BF16 nativo, lo que mantiene la precision de lectura de charts, formularios y capturas en pipelines de extraccion de datos.
- Asistentes de escritorio locales: la build cabe en una RTX 5090 de 32 GB, lo que permite ejecutar un modelo multimodal de 31B en estaciones de trabajo sin acceso a la nube.
- Analisis de imagenes medicas o tecnicas con requisitos de privacidad: al desplegarse en una unica GPU on-premise, los datos no salen de la infraestructura del cliente.
- Generacion de codigo y razonamiento asistido: el modelo base es un instruct de 31B con modo de razonamiento; con vLLM se puede exponer como endpoint compatible con OpenAI para integracion en IDE y CI/CD.
- Investigacion en cuantizacion: la build incluye pipeline abierto, SHA256SUMS y telemetria de SQNR, por lo que sirve como referencia reproducible para comparar NVFP4 frente a MXFP4 y BF16.
- Despliegue en entornos con GPU de 24 GB: con contexto corto, el checkpoint de 19,04 GiB entra en una GPU consumer de 24 GB, habilitando inferencia multimodal local en tarjetas de gama media-alta.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo reporta metricas de fidelidad de cuantizacion:

| Metrica | Valor |
|---|---|
| SQNR medio de matrices lineales | 20,471 dB |
| SQNR minimo | 20,36 dB |
| RMSE aproximado | 9,47 % |
| Tamano del checkpoint | 19,04 GiB (-67,3 % frente a BF16) |

## Requisitos de hardware

- VRAM estimada: 19,04 GiB de pesos (20,45 GB) mas overhead de KV cache y activaciones; viable en 24 GB con contexto corto y en 32 GB con contexto largo.
- GPU recomendadas: RTX 5090 (32 GB), RTX PRO 6000, B200 (Blackwell, con soporte nativo NVFP4); A100/L40S de 40-48 GB como alternativa.
- Cabe en consumer GPU: si, en RTX 5090 de 32 GB y en tarjetas de 24 GB con contexto reducido.
- Opciones de despliegue: vLLM (libreria declarada), con compressed-tensors; la build hermana MXFP4 cubre Marlin (RTX 4090, A100, H100) y AMD ROCm.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tamano checkpoint | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| google/gemma-4-31B-it (BF16) | 31B | no disponible | 58,25 GiB | apache-2.0 | Hugging Face |
| IteraCompute/gemma-4-31B-it-NVFP4 | 31B | no disponible | 19,04 GiB | apache-2.0 | Hugging Face (esta build) |
| IteraCompute/gemma-4-31B-it-MXFP4 | 31B | no disponible | 18,19 GiB | apache-2.0 | Hugging Face |

La build NVFP4 ofrece mayor fidelidad (20,471 dB frente a 18,938 dB de MXFP4) a cambio de un checkpoint 0,85 GiB mayor y de requerir hardware Blackwell; la MXFP4 amplia la compatibilidad a Marlin y ROCm.

## Limitaciones y advertencias

- El recuento de parametros de 31B no esta verificado por la plataforma; no debe inferirse VRAM a partir de el.
- La cuantizacion NVFP4 requiere hardware Blackwell para el maximo rendimiento; en GPU anteriores el soporte depende de kernels de terceros y no esta garantizado.
- La fidelidad de cuantizacion se mide con SQNR, no con benchmarks de tareas; el impacto real en calidad de generacion no esta cuantificado en la informacion disponible.
- No se han publicado resultados de benchmarks (MMLU, HumanEval, GSM8K, etc.) para esta build.
- Riesgo de alucinacion y sesgos conocidos del modelo base: no documentados en la informacion proporcionada.
- El alcance multilingue declarado se limita a en, zh y multilingue generico; no hay lista completa de idiomas.
- La licencia apache-2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base google/gemma-4-31B-it.
- El repositorio tiene solo 40 descargas y 0 likes en el momento de la consulta, por lo que la validacion comunitaria es practicamente nula.

## Enlaces

- Hugging Face: https://huggingface.co/IteraCompute/gemma-4-31B-it-NVFP4
- Modelo base: https://huggingface.co/google/gemma-4-31B-it
- Build hermana MXFP4: https://huggingface.co/IteraCompute/gemma-4-31B-it-MXFP4
- Coleccion de cuantizaciones FP4: https://huggingface.co/collections/IteraCompute/nvfp4-and-mxfp4-open-weight-quantizations-6b17b7402d966c3919ccd775
- Pipeline de cuantizacion: https://github.com/IteraCompute/qwen4-35b-a3b-quant
- Sitio del autor: https://iteracompute.com/models/
- IteraBot Desktop: https://iteracompute.com/harness/
