# IteraCompute/Magistral-Small-2506-NVFP4

## Resumen

IteraCompute/Magistral-Small-2506-NVFP4 es una cuantizacion en NVFP4 (W4A16) del modelo de razonamiento Mistral Small 2506 de Mistral AI, publicada por IteraCompute bajo licencia Apache 2.0. El modelo base es un transformer denso de 40 capas orientado a cadena de pensamiento (chain-of-thought), entrenado con refuerzo (RL) en matematicas, codigo y logica multilingue, con tokenizador nativo Tekken v7. La cuantizacion reduce el checkpoint de 43,91 GiB en BF16 a 14,15 GiB (-67,8 %), lo que permite desplegarlo en una unica GPU de 16-24 GB como RTX 5090, RTX 4090 o L4.

El modelo resuelve el problema de servir un modelo de razonamiento de gran tamano en hardware de consumo o de gama media, manteniendo una fidelidad de pesos alta: 20,453 dB de SQNR medio en las 280 proyecciones cuantizadas, con escalas FP8-E4M3 por bloque y `group_size=16`. Es relevante ahora porque el formato NVFP4 esta disenado para las unidades tensor de las GPU NVIDIA Blackwell, y esta build demuestra que es posible ejecutar un modelo de razonamiento de 24B en una sola tarjeta de 24 GB.

La ficha describe la build cuantizada; los datos de arquitectura, entrenamiento y capacidades del modelo base provienen de la informacion del repositorio y de la model card del autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso, MistralForCausalLM, 40 capas |
| Parametros totales | 24B (modelo base, segun la model card) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | NVFP4 W4A16 (E2M1, `group_size=16`, escalas FP8-E4M3 y `weight_global_scale` FP32); embeddings, `lm_head` y RMSNorms en BF16 nativo |
| Idiomas soportados | en, zh, multilingue |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (4 shards, 923 tensores), compatible con vLLM |

## Arquitectura y entrenamiento

El modelo base es un transformer denso de 40 capas con atencion estandar y tokenizador Tekken v7 (`tekken.json`), entrenado con aprendizaje por refuerzo sobre tareas de matematicas, codigo y logica multilingue. La model card del autor no detalla el numero de tokens de entrenamiento ni la composicion del dataset; esos datos no estan disponibles en la informacion proporcionada.

La innovacion de esta build es la cuantizacion mixta: se cuantizan 280 proyecciones lineales elegibles a NVFP4 E2M1 con `group_size=16` (11,65 GiB) y se preservan en BF16 nativo los 131K embeddings no atados (`embed_tokens` y `lm_head`) y los 81 RMSNorms de capa (`input_layernorm`, `post_attention_layernorm`, `model.norm`), lo que suma 2,50 GiB de modulos sensibles. La cuantizacion se genero desde el commit fijado `ad2fce5b4113139e1877dcadfd826c9262ad8e8c` mediante un proceso reproducible con validacion estructural (`scripts/validate_artifact.py`), `SHA256SUMS` y `quantization-run.json`. La build hermana MXFP4 (`group_size=32`, escalas E8M0) ofrece menor huella (13,50 GiB) pero menor SQNR (18,958 dB) y mayor compatibilidad con AMD ROCm y Ampere/Hopper via Marlin.

## Capacidades

- Generacion de texto con modo de razonamiento explicito (etiquetas think) para problemas de matematicas y logica.
- Generacion y asistencia de codigo, con entrenamiento RL especifico en tareas de programacion.
- Razonamiento multi-paso y cadenas de pensamiento largas.
- Capacidades multilingues, con soporte destacado de ingles y chino.
- Soporte de tool calling y function calling: no confirmado en la informacion proporcionada.
- Capacidades de vision o audio: no disponibles.
- Tokenizador Tekken v7 nativo con `params.json` y `SYSTEM_PROMPT.txt` preservados.

## Casos de uso

- Razonamiento matematico asistido: el modelo puede resolver problemas paso a paso usando su modo de cadena de pensamiento, adecuado para tutoria o generacion de soluciones verificables.
- Generacion de codigo en produccion: su entrenamiento RL en programacion lo hace util para autocompletado, refactorizacion y generacion de tests en pipelines de CI/CD.
- Agentes de razonamiento multi-paso: la combinacion de thinking mode y contexto multilingue permite tareas de planificacion y descomposicion de problemas.
- Despliegue en una sola GPU de consumo: al ocupar 14,15 GiB, cabe en una RTX 4090 o RTX 5090 de 24 GB, ideal para prototipado local e investigacion.
- Servicio de inferencia con vLLM en una L4 o GPU de 16-24 GB: permite atender cargas moderadas de generacion de texto con razonamiento en entornos cloud economicos.
- Evaluacion de tecnicas de cuantizacion: la build incluye metricas de SQNR y scripts de validacion reproducibles, util para investigar fidelidad de cuantizacion NVFP4 frente a MXFP4.
- Aplicaciones multilingues en ingles y chino: traduccion asistida, resumen y analisis de documentos en esos idiomas.

## Benchmarks y rendimiento

La informacion proporcionada incluye metricas de fidelidad de cuantizacion, no benchmarks de tareas:

| Metrica | Valor |
|---|---|
| Mean Linear SQNR | 20,453 dB |
| Min SQNR | 20,42 dB |
| RMSE | ~9,49 % |
| Tamano safetensors | 14,15 GiB (15,19 GB) |
| Reduccion vs BF16 | -67,8 % |
| Proyecciones cuantizadas | 280 |
| Tensores totales | 923 (4 shards) |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: ~14,15 GiB de pesos en NVFP4; con overhead de KV cache y activaciones, el despliegue practico cabe en 16-24 GB.
- GPU recomendadas: NVIDIA Blackwell (RTX 5090, RTX PRO 6000, B200) por el soporte nativo de NVFP4; la model card indica compatibilidad practica con RTX 5090, RTX 4090 y L4.
- Cabe en GPU de consumo: si, en RTX 4090 (24 GB) y RTX 5090 (24 GB); en L4 (24 GB) para entornos cloud.
- Opciones de despliegue: vLLM (libreria declarada en el repo, con `compressed-tensors`); no se mencionan llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la informacion proporcionada.
- Para GPUs Ampere/Hopper o AMD ROCm, la build hermana MXFP4 es la alternativa recomendada por el autor.

## Comparativa con modelos similares

| Modelo | Parametros | Formato / tamano | SQNR | Licencia | GPU objetivo |
|---|---|---|---|---|---|
| mistralai/Magistral-Small-2506 (BF16) | 24B | BF16, 43,91 GiB | referencia | Apache 2.0 | 48 GB L40S / 80 GB A100 |
| IteraCompute/Magistral-Small-2506-NVFP4 | 24B | NVFP4 W4A16, 14,15 GiB | 20,453 dB | Apache 2.0 | 16-24 GB Blackwell (RTX 5090, 4090, L4) |
| IteraCompute/Magistral-Small-2506-MXFP4 | 24B | MXFP4, 13,50 GiB | 18,958 dB | Apache 2.0 | 16-24 GB (Blackwell, Marlin, AMD ROCm) |

Las tres builds comparten el mismo modelo base y licencia; la diferencia esta en el formato de cuantizacion, la fidelidad de pesos y la compatibilidad de hardware. No se dispone de comparativas con otros modelos de razonamiento de tamano similar en la informacion proporcionada.

## Limitaciones y advertencias

- La cuantizacion a 4 bits introduce perdida de fidelidad (RMSE ~9,49 %); puede afectar a tareas de razonamiento sensibles a precision numerica.
- NVFP4 requiere hardware Blackwell para rendimiento nativo; en otras GPU el soporte es limitado o inexistente.
- La model card no documenta sesgos conocidos, riesgo de alucinacion ni evaluaciones de seguridad.
- La longitud de contexto no esta disponible en la informacion proporcionada; conviene verificarla en la model card del modelo base.
- El soporte de tool calling y function calling no esta confirmado.
- La licencia Apache 2.0 permite uso comercial, pero las obligaciones de atribucion deben respetarse.
- El recuento de descargas (100) y likes (0) indica una build reciente y poco validada por la comunidad; se recomienda validar el artefacto con `SHA256SUMS` y `scripts/validate_artifact.py` antes de usarlo en produccion.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/IteraCompute/Magistral-Small-2506-NVFP4
- Modelo base: https://huggingface.co/mistralai/Magistral-Small-2506
- Build hermana MXFP4: https://huggingface.co/IteraCompute/Magistral-Small-2506-MXFP4
- Coleccion de cuantizaciones FP4 de IteraCompute: https://huggingface.co/collections/IteraCompute/nvfp4-and-mxfp4-open-weight-quantizations-6b17b7402d966c3919ccd775
- Web de IteraCompute: https://iteracompute.com/models/
- IteraBot Desktop: https://iteracompute.com/harness/
