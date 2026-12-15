# IteraCompute/gemma-4-31B-it-NVFP4

## Resumen

IteraCompute/gemma-4-31B-it-NVFP4 es una cuantizacion de precision mixta NVFP4 (W4A16) del modelo multimodal google/gemma-4-31B-it, publicada por IteraCompute bajo licencia Apache-2.0. El objetivo es reducir el peso del checkpoint BF16 original de 58,25 GiB a 19,04 GiB (-67,3 %), permitiendo servir un modelo de 31B parametros con torre de vision en una unica GPU de 24-32 GB (RTX 5090, A100 40 GB, L40S) en lugar de requerir 80 GB. El modelo base es un transformer denso de 60 capas con hidden_size 5376, arquitectura Gemma4ForConditionalGeneration, pipeline image-text-to-text y contexto de 262K segun la model card.

La cuantizacion aplica NVFP4 E2M1 con group_size=16 y escalas de bloque FP8-E4M3 a las 410 matrices lineales densas del LLM, logrando un SQNR medio de 20,471 dB (minimo 20,36 dB, RMSE aproximado del 9,47 %). La torre de vision (355 tensores model.vision_tower.*), la proyeccion embed_vision, los embeddings de vocabulario de 262K y todas las RMSNorm se mantienen en BF16 nativo para preservar la precision en OCR y tareas visuales. El despliegue esta pensado para vLLM con compressed-tensors sobre GPUs NVIDIA Blackwell, con una variante hermana MXFP4 para ecosistemas Marlin/ROCm.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso multimodal (Gemma4ForConditionalGeneration, 60 capas, hidden_size 5376) |
| Parametros totales | 31B (segun nombre del modelo; recuento no verificado) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 262K tokens (segun la model card) |
| Tipos de cuantizacion | NVFP4 E2M1 W4A16 con group_size=16 y escalas FP8-E4M3; vision, embeddings y normas en BF16 |
| Idiomas soportados | Ingles, chino, multilingue |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (compressed-tensors, 5 shards, 2008 tensores, 19,04 GiB) |

## Arquitectura y entrenamiento

El modelo base google/gemma-4-31B-it es un transformer denso multimodal de 60 capas con hidden_size 5376 y una torre de vision integrada mediante embed_vision.embedding_projection, con vocabulario de 262K tokens. Esta build no reentrena el modelo: es una cuantizacion post-entrenamiento construida a partir del commit fijado 842da3794eaa0b77d5f08bae87a17459d91ff475 del checkpoint original.

La cuantizacion NVFP4 (formato microscaling de NVIDIA) usa group_size=16 con escalas de bloque FP8-E4M3 y weight_global_scale co-fusionado de forma identica en bits para gate_proj/up_proj y q_proj/k_proj/v_proj. Se cuantizan las 410 matrices lineales densas del LLM (15,34 GiB en NVFP4), mientras que 3,70 GiB corresponden a tensores preservados en BF16: torre de vision completa, proyeccion de vision, embed_tokens, layer_scalar y RMSNorms pre/post. La model card reporta verificacion estructural mediante scripts/validate_artifact.py, SHA256SUMS y un fichero quantization-run.json, con pipeline abierto en el repositorio GitHub de IteraCompute.

## Capacidades

- Generacion de texto conversacional en modo instruct (pipeline image-text-to-text).
- Comprension multimodal de imagenes: OCR, lectura de graficos y descripcion visual, con torre de vision en BF16 nativo.
- Razonamiento y modo de razonamiento (etiquetas think mencionadas en los tags del modelo).
- Capacidades multilingues con soporte principal de ingles y chino.
- Soporte de contexto largo de hasta 262K tokens.
- Despliegue optimizado para vLLM con compressed-tensors.
- Tool calling y comportamiento agente: no disponible en la informacion proporcionada.

## Casos de uso

- Atencion al cliente multimodal: el modelo puede gestionar conversaciones multi-turno con imagenes adjuntas (capturas, facturas) gracias a su torre de vision en BF16 y a una ventana de 262K tokens, desplegado en una unica GPU de 24-32 GB.
- Procesamiento de documentos con OCR: extraccion de texto y tablas de imagenes escaneadas manteniendo la torre de vision sin cuantizar, lo que reduce perdida de precision en caracteres pequenos.
- Asistente local en estacion de trabajo: ejecucion en una RTX 5090 de 32 GB con vLLM para tareas de razonamiento y vision sin depender de la nube.
- Analisis de graficos y dashboards: interpretacion de figuras y series numericas en informes, con el modelo servido en un A100 40 GB para contexto largo.
- Chat multilingue EN/ZH: atencion en ingles y chino en un mismo despliegue, util para equipos con documentacion en ambos idiomas.
- Prototipado de agentes con razonamiento: uso del modo de razonamiento del modelo base para tareas multi-paso, siempre que se valide el soporte de tool calling en el stack vLLM elegido.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. La model card solo reporta metricas de fidelidad de cuantizacion:

| Metrica | Valor |
|---|---|
| SQNR medio (matrices lineales) | 20,471 dB |
| SQNR minimo | 20,36 dB |
| RMSE aproximado | 9,47 % |
| Reduccion de peso vs BF16 | -67,3 % (58,25 GiB a 19,04 GiB) |
| Matrices cuantizadas | 410 (NVFP4 E2M1, group_size=16) |
| Tensores preservados en BF16 | Vision tower (355), embed_vision, embed_tokens 262K, layer_scalar, RMSNorms |

## Requisitos de hardware

- VRAM estimada: 19,04 GiB de pesos; con overhead de KV cache y activaciones, encaja en 24 GB para contexto corto y en 32 GB (RTX 5090) o 40 GB (A100/L40S) para contexto largo.
- GPU recomendadas: NVIDIA Blackwell (RTX 5090, RTX PRO 6000, B200) por el soporte nativo NVFP4; A100 40 GB y L40S como alternativas para contexto extendido.
- Cabe en GPU consumer: si, en RTX 5090 de 32 GB; en 24 GB solo con contexto reducido.
- Opciones de despliegue: vLLM con compressed-tensors (libreria declarada); para GPUs no Blackwell o ROCm, la variante hermana MXFP4.
- Latencia y throughput: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Peso en disco | Licencia | Notas |
|---|---|---|---|---|---|
| google/gemma-4-31B-it (BF16) | 31B | 262K | 58,25 GiB | Apache-2.0 | Referencia sin cuantizar; requiere 80 GB o 2x48 GB |
| IteraCompute/gemma-4-31B-it-NVFP4 | 31B | 262K | 19,04 GiB | Apache-2.0 | SQNR 20,471 dB; orientado a Blackwell |
| IteraCompute/gemma-4-31B-it-MXFP4 | 31B | 262K | ~19,5 GiB | Apache-2.0 | Estandar OCP MXFP4 (group_size=32); compatible con Marlin, Blackwell y ROCm |

## Limitaciones y advertencias

- La cuantizacion NVFP4 introduce un RMSE aproximado del 9,47 % en las matrices lineales; puede degradar tareas sensibles a precision numerica frente al BF16 original.
- El soporte NVFP4 depende de hardware NVIDIA Blackwell y de la version de vLLM/compressed-tensors; en GPUs Ampere o Ada conviene usar la variante MXFP4.
- El recuento de parametros de 31B proviene del nombre del modelo y no esta verificado; no debe inferirse VRAM adicional a partir del mismo.
- El modelo hereda los sesgos y el riesgo de alucinacion del modelo base google/gemma-4-31B-it; no se han publicado evaluaciones de seguridad especificas de esta cuantizacion.
- Idiomas: la model card declara ingles, chino y multilingue, pero no detalla cobertura por idioma; el rendimiento en castellano no esta documentado.
- El modo de razonamiento (etiquetas think) y el tool calling no estan verificados en esta build cuantizada; deben probarse antes de usarlos en produccion.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; no hay validacion comunitaria publica del artefacto.

## Enlaces

- Hugging Face: https://huggingface.co/IteraCompute/gemma-4-31B-it-NVFP4
- Modelo base: https://huggingface.co/google/gemma-4-31B-it
- Variante MXFP4: https://huggingface.co/IteraCompute/gemma-4-31B-it-MXFP4
- Coleccion de cuantizaciones FP4 de IteraCompute: https://huggingface.co/collections/IteraCompute/nvfp4-and-mxfp4-open-weight-quantizations-6b17b7402d966c3919ccd775
- Repositorio del pipeline de cuantizacion: https://github.com/IteraCompute/qwen4-35b-a3b-quant
- Web de IteraCompute: https://iteracompute.com/models/
- IteraBot Desktop: https://iteracompute.com/harness/
