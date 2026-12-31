# IteraCompute/gemma-4-E2B-it-NVFP4

## Resumen

IteraCompute/gemma-4-E2B-it-NVFP4 es una version cuantizada en NVFP4 (W4A16) del modelo multimodal google/gemma-4-E2B-it, publicado por IteraCompute bajo licencia Apache 2.0. El modelo base es un modelo any-to-any de Gemma 4 (clase Gemma4ForConditionalGeneration) que procesa texto, imagen y audio, e IteraCompute lo redistribuye con las matrices lineales del backbone de lenguaje comprimidas a 4 bits.

El objetivo de la cuantizacion es reducir la huella de pesos para poder ejecutar el modelo en GPU de consumo y de borde de 6 a 8 GB. Segun la model card, el artefacto pasa de 9,54 GiB (BF16 upstream) a 7,06 GiB (-26,0%), cuantizando 245 matrices lineales del backbone de lenguaje mientras se mantienen en BF16 el vision tower, el audio tower, las proyecciones PLE, los embeddings y todas las normalizaciones (6,09 GiB protegidos).

Es relevante porque ofrece un modelo multimodal completo en un formato estandar compatible con compressed-tensors y vLLM, lo que permite desplegarlo en RTX 3060, RTX 4060 o GPU de portatil sin sacrificar los componentes de percepcion multimodal, que suelen ser los mas sensibles a la cuantizacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal any-to-any (texto, vision, audio) de la familia Gemma 4; clase Gemma4ForConditionalGeneration |
| Parametros totales | no disponible (el tamano del repo es de 7,6 GB; el recuento de parametros no esta verificado) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 32.768 tokens (valor usado en el ejemplo de despliegue con --max-model-len 32768) |
| Tipos de cuantizacion | NVFP4 W4A16 con esquema de doble escala: E2M1, grupo 16, escala de bloque FP8 E4M3 y escala global FP32; formato compressed-tensors nvfp4-pack-quantized; el resto del modelo en BF16 |
| Idiomas soportados | Ingles (en), chino (zh) y multilingue |
| Licencia | Apache 2.0 (heredada del modelo upstream) |
| Formato de pesos | safetensors en 3 shards, con configuracion compressed-tensors; compatible con transformers y vLLM |

## Arquitectura y entrenamiento

El modelo base google/gemma-4-E2B-it es un modelo multimodal de la familia Gemma 4 con arquitectura transformer y pipeline any-to-any: incluye un backbone de lenguaje, un vision tower y un audio tower, ademas de tablas y proyecciones PLE. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO en el modelo base.

IteraCompute no reentrena el modelo: aplica una cuantizacion post-entrenamiento NVFP4 W4A16 sobre 245 matrices lineales del backbone de lenguaje (0,97 GiB empaquetados), dejando en BF16 el vision tower, el audio tower, las proyecciones PLE, embed_tokens, layer_scalar y todas las normalizaciones (6,09 GiB). La reconstruccion de pesos medida alcanza un SQNR medio de 20,439 dB (minimo 20,14 dB, RMSE equivalente del 9,51%) evaluado sobre 2.501 tensores de salida frente a la revision 4adf1574 del modelo upstream. La integridad se verifico con divisibilidad por grupo 16, formas de doble escala, ausencia de NaN/Inf y sumas SHA256.

## Capacidades

- Generacion de texto y razonamiento conversacional (variante instruct, sufijo -it).
- Procesamiento de imagen (vision tower en BF16) y audio (audio tower en BF16) en un unico pipeline any-to-any.
- Entrada y salida multimodal: pipeline_tag any-to-any con image-text-to-text.
- Soporte multilingue con enfasis en ingles y chino.
- Compatibilidad con vLLM y transformers como librerias de inferencia.
- Tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Modo de razonamiento explicito (thinking): no disponible en la informacion proporcionada.

## Casos de uso

- Asistentes multimodales en portatil: el modelo cabe en GPU de 6 a 8 GB, lo que permite ejecutar un asistente que responde a preguntas sobre imagenes y audio sin depender de la nube.
- Analisis de imagenes en borde: el vision tower se mantiene en BF16, de modo que la calidad de percepcion visual no se degrada por la cuantizacion y puede usarse en inspeccion de documentos o lectura de capturas.
- Transcripcion y comprension de audio local: el audio tower en BF16 permite procesar clips de audio y responder en texto dentro del mismo pipeline any-to-any.
- Despliegue con vLLM en servidores modestos: el formato compressed-tensors nvfp4-pack-quantized es compatible con vLLM en Ampere, Ada, Hopper y Blackwell, lo que facilita servir el modelo con contexto de hasta 32.768 tokens.
- Prototipado de aplicaciones multilingues (ingles y chino): el modelo cubre ambos idiomas y sirve para pruebas de chat o resumen en entornos de desarrollo con una sola GPU.
- Investigacion sobre cuantizacion W4A16: el repositorio incluye telemetria de SQNR y comprobaciones de integridad, lo que lo hace util como referencia reproducible para estudiar el impacto de NVFP4 en modelos multimodales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El model-index del autor aparece con la lista de resultados vacia. El unico dato de rendimiento publicado es la metrica de reconstruccion de pesos: SQNR medio de 20,439 dB (minimo 20,14 dB, RMSE equivalente 9,51%) sobre 2.501 tensores.

| Metrica | Upstream BF16 (google) | IteraCompute NVFP4 |
|---|---|---|
| Huella del artefacto | 9,54 GiB (10,25 GB, 1 shard) | 7,06 GiB (7,58 GB, 3 shards, -26,0%) |
| Matrices lineales cuantizadas | ninguna | 245 (0,97 GiB empaquetados) |
| Precision protegida en BF16 | modelo completo | 6,09 GiB (vision, audio, PLE, embeddings, normas) |
| SQNR de reconstruccion | referencia | 20,439 dB medio |
| GPU minima | 1x 16 GB | 1x 6-8 GB |

## Requisitos de hardware

- VRAM estimada: el artefacto de pesos ocupa 7,06 GiB; con activaciones y cache KV en BF16 se recomienda al menos 8 GB para contexto moderado y 10-12 GB para contexto largo.
- GPU recomendadas: RTX 3060, RTX 4060 y GPU de portatil de 8 GB como objetivo minimo del autor; para contextos largos, GPU de 12-16 GB.
- Compatibilidad con consumer GPU: si, en el rango de 6-8 GB segun la model card.
- Opciones de despliegue: vLLM (>=0.8.5) con compressed-tensors, transformers (>=4.51.0); llama.cpp, Ollama y TGI no estan mencionados en la informacion disponible.
- Latencia y throughput: no disponible; el formato W4A16 usa kernels Marlin/Blackwell, pero no se publican cifras.
- Plataformas soportadas: Ampere, Ada, Hopper y Blackwell.

## Comparativa con modelos similares

| Modelo | Precision de pesos | Huella aproximada | Contexto | Licencia | Notas |
|---|---|---|---|---|---|
| google/gemma-4-E2B-it (BF16) | BF16 | 9,54 GiB | no disponible | Apache 2.0 | Referencia upstream; requiere GPU de 16 GB |
| IteraCompute/gemma-4-E2B-it-NVFP4 | NVFP4 W4A16 | 7,06 GiB | 32.768 | Apache 2.0 | Vision, audio, PLE y normas en BF16; SQNR 20,44 dB |
| IteraCompute/gemma-4-E2B-it-MXFP4 | MXFP4 | no disponible | no disponible | Apache 2.0 | Edicion alternativa con formato OCP MXFP4 del mismo autor |

## Limitaciones y advertencias

- La cuantizacion W4A16 introduce error de reconstruccion: SQNR medio de 20,439 dB (RMSE equivalente del 9,51%), que puede afectar a tareas sensibles a precision numerica como matematicas o generacion de codigo.
- Solo se cuantiza el backbone de lenguaje; el resto del modelo (6,09 GiB) permanece en BF16, por lo que el ahorro total es del 26% y no permite bajar de 8 GB en todos los escenarios.
- Riesgo de alucinacion: no se han publicado evaluaciones de fidelidad ni benchmarks, por lo que no hay datos cuantitativos sobre alucinacion en texto, vision o audio.
- Cobertura de idiomas limitada segun la metadata a ingles, chino y multilingue sin detalle; el comportamiento en castellano no esta documentado.
- Requiere versiones de vLLM >=0.8.5 y transformers >=4.51.0; los kernels NVFP4 dependen de GPU NVIDIA Ampere o posteriores.
- La licencia Apache 2.0 permite uso comercial, pero conviene revisar las condiciones del modelo upstream google/gemma-4-E2B-it.
- El repositorio no incluye evaluation de calidad multimodal; la proteccion en BF16 de los towers sugiere, pero no garantiza, la preservacion de su rendimiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/IteraCompute/gemma-4-E2B-it-NVFP4
- Modelo base: https://huggingface.co/google/gemma-4-E2B-it
- Edicion MXFP4: https://huggingface.co/IteraCompute/gemma-4-E2B-it-MXFP4
- Organizacion en Hugging Face: https://huggingface.co/IteraCompute
- Plataforma de IteraCompute: https://iteracompute.com/
- Catalogo de modelos: https://iteracompute.com/models/
- Notebook de reproduccion en Colab: https://colab.research.google.com/github/IteraCompute/qwen4-35b-a3b-quant/blob/main/notebooks/57_colab_gemma_4_e2b_it_nvfp4_mxfp4.ipynb
- Repositorio compressed-tensors: https://github.com/vllm-project/compressed-tensors
