# asf0/NVIDIA-Nemotron-3.5-Bolt-E4B-W8A16

## Resumen

NVIDIA-Nemotron-3.5-Bolt-E4B-W8A16 es una cuantizacion W8A16 del modelo base nvidia/NVIDIA-Nemotron-3.5-Bolt-E4B-BF16, publicada por el usuario asf0 en Hugging Face. El modelo original lo desarrolla NVIDIA y la cuantizacion emplea el formato `compressed-tensors` (`pack-quantized`, simetrico `uint8b128`, `group_size=128`), pensado para ejecutarse sin kernels personalizados en vLLM estandar sobre NVIDIA, AMD ROCm y GPU de memoria unificada.

El objetivo de esta derivada es reducir la huella de memoria del BF16 (15 GB en disco, 14.3 GiB de VRAM) hasta 12.2 GB en disco y 11.41 GiB de VRAM, de modo que quepa comodamente en GPU de 12-16 GB, manteniendo una fidelidad practicamente identica al original: KLD de BOS de 0.00434 frente a 0.11521 de la variante W4A16, un 97.92% de acuerdo top-1 con BF16 y un resultado en GSM8K emparejado de 231/250 frente a 232/250 del modelo de referencia.

Es relevante ahora porque permite desplegar un modelo multimodal (image-text-to-text) de NVIDIA bajo licencia OpenMDW-1.1 en hardware de consumo o semiprofesional, con soporte de tool calling y modo de razonamiento mediante los parsers `gemma4` de vLLM.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (tag `gemma4`), con embeddings por capa; backbone denso |
| Parametros totales | no disponible (el recuento del repositorio no esta verificado) |
| Parametros activos | no aplica (no es MoE segun la informacion disponible) |
| Longitud de contexto | 65536 tokens (segun el ejemplo de despliegue con `--max-model-len 65536`) |
| Tipos de cuantizacion | W8A16 simetrico `uint8b128`, `group_size=128`, formato `compressed-tensors` (`pack-quantized`); pesos en BF16 para `embed_tokens`, `lm_head`, embeddings por capa y RMSNorms |
| Idiomas soportados | no disponible |
| Licencia | OpenMDW-1.1 (hereda la licencia del modelo base de NVIDIA) |
| Formato de pesos | safetensors (libreria `transformers`, repo de 12.2 GB) |

## Arquitectura y entrenamiento

La derivada mantiene la arquitectura del modelo base Nemotron-3.5-Bolt-E4B (etiquetado como `gemma4` en Hugging Face), con un backbone transformer denso de 258 proyecciones lineales cuantizadas a W8A16-g128 directamente desde los pesos BF16 sin modificar. Las 502 normalizaciones BF16 se conservan bit-exactas, junto con `embed_tokens`, `lm_head` y los embeddings por capa (`per_layer_*`), que representan aproximadamente 8.4 GB en BF16 y explican por que subir de 4 a 8 bits solo incrementa el peso en unos 2.1 GiB.

No se dispone de informacion sobre los datos de entrenamiento del modelo base (numero de tokens, composicion del dataset, uso de RLHF o DPO) ni sobre innovaciones tecnicas especificas del entrenamiento. La cuantizacion se evaluo en vLLM V1 sobre WikiText-2 retenido con `depth=2048` y prefijo `<bos>`, y con GSM8K emparejado en modo greedy con `n=250` y razonamiento desactivado.

## Capacidades

- Generacion de texto conversacional (pipeline `text-generation`).
- Capacidad multimodal de tipo image-text-to-text (tag del repositorio y del encoder `gemma4`).
- Tool calling y function calling mediante `--enable-auto-tool-choice` y `--tool-call-parser gemma4`.
- Modo de razonamiento gestionado por el parser `gemma4` (`--reasoning-parser gemma4`).
- Razonamiento matematico verificable: 231/250 aciertos en GSM8K en modo greedy, practicamente identico al BF16 (232/250).
- Inferencia con contexto largo de hasta 65536 tokens.
- Compatibilidad de endpoints (`endpoints_compatible`) con el ecosistema de vLLM.

## Casos de uso

- Atencion al cliente automatizada: con 65536 tokens de contexto, el modelo puede mantener conversaciones multi-turno con historial extenso y documentos adjuntos sin truncar el contexto.
- Asistentes con llamada a herramientas: integrado en vLLM con `--enable-auto-tool-choice` y el parser `gemma4`, puede orquestar busquedas, consultas a bases de datos o APIs en flujos de agentes.
- Asistencia de codigo en entornos con GPU de 12-16 GB: al caber en 11.41 GiB de VRAM, permite servir un modelo NVIDIA de forma local en estaciones de trabajo con una sola GPU.
- Analisis de imagenes y texto combinados: la capacidad image-text-to-text permite describir capturas, extraer datos de documentos escaneados o responder preguntas sobre imagenes dentro del mismo pipeline conversacional.
- Despliegue en GPU AMD con memoria unificada: el formato es compatible con ROCm y con el stack `strix-vllm`, con 43.0 tok/s de decodificacion a 2k y 2157 tok/s de prefill en un Strix Halo (Radeon 8060S).
- Evaluacion de modelos en investigacion: la fidelidad practicamente identica al BF16 (97.92% top-1, KLD 0.00434) permite usar esta variante como sustituto economico del modelo original en experimentos comparativos.
- Punto de partida para cuantizaciones posteriores: el checkpoint sirve como referencia intermedia entre BF16 y W4A16 en pipelines de compresion.

## Benchmarks y rendimiento

Datos publicados por el autor de la cuantizacion en vLLM V1 (WikiText-2 retenido, `depth=2048`, y GSM8K emparejado con `n=250` en modo greedy):

| Checkpoint | Disco | VRAM (vLLM) | BOS-KLD @ 2k (↓) | p95 KLD (↓) | Top-1 vs BF16 (↑) | Masa top-20 Δ | GSM8K emparejado (n=250) |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Bolt-E4B-BF16 (referencia) | 15 GB | 14.3 GiB | 0.00000 | 0.0000 | 100.0% | 0.0000 | 232/250 (92.8%) |
| Bolt-E4B-GSQ-W4A16 | 10 GB | 9.31 GiB | 0.11521 | 0.4963 | 88.12% | -0.0016 | 233/250 (93.2%) |
| Bolt-E4B-W8A16 (este repo) | 12.2 GB | 11.41 GiB | 0.00434 | 0.0164 | 97.92% | +0.0002 | 231/250 (92.4%) |

- Prueba de McNemar emparejada en GSM8K: solo BF16 acierta en 1 caso, solo W8A16 acierta en 0 casos, p = 1.0000 (249/250 respuestas identicas).
- No se han publicado resultados de MMLU, HumanEval ni de otros benchmarks en la informacion disponible.
- En AMD Strix Halo (Radeon 8060S): 43.0 tok/s de decodificacion a 2k y 2157 tok/s de prefill a 2k.

## Requisitos de hardware

- VRAM estimada: 11.41 GiB en vLLM (frente a 14.3 GiB del BF16) con contexto de 2k; el ejemplo de despliegue usa configuracion de hasta 65536 tokens, por lo que la cache KV adicional debe dimensionarse segun la longitud de contexto efectiva.
- GPU recomendadas: NVIDIA de 12-16 GB o superior; AMD ROCm; GPU de memoria unificada (por ejemplo, AMD Radeon 8060S / Strix Halo).
- Cabe en GPU de consumo de gama alta: si, en tarjetas de 12 GB o mas con vLLM compilado para NVIDIA Marlin.
- Opciones de despliegue: vLLM upstream (soporte nativo `compressed-tensors`, sin operadores personalizados). No se mencionan soporte con llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput: 43.0 tok/s de decodificacion y 2157 tok/s de prefill a 2k en Strix Halo; para NVIDIA no disponible.
- Opciones adicionales en Strix Halo: `--attention-backend=TRITON_ATTN`, `--kv-cache-dtype=int8_per_token_head` y variable de entorno `STRIX_LM_HEAD_W8=w4rescore`.
- Configuracion de generacion recomendada: `temperature=1.0`, `top_p=0.95`, `top_k=64`.

## Comparativa con modelos similares

| Modelo | Formato | Disco | VRAM (vLLM) | BOS-KLD @ 2k | Top-1 vs BF16 | GSM8K emparejado | Licencia |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| nvidia/NVIDIA-Nemotron-3.5-Bolt-E4B-BF16 | BF16 | 15 GB | 14.3 GiB | 0.00000 | 100.0% | 232/250 (92.8%) | OpenMDW-1.1 |
| asf0/NVIDIA-Nemotron-3.5-Bolt-E4B-GSQ-W4A16 | W4A16 | 10 GB | 9.31 GiB | 0.11521 | 88.12% | 233/250 (93.2%) | OpenMDW-1.1 |
| asf0/NVIDIA-Nemotron-3.5-Bolt-E4B-W8A16 | W8A16 | 12.2 GB | 11.41 GiB | 0.00434 | 97.92% | 231/250 (92.4%) | OpenMDW-1.1 |

No se dispone de comparativas con modelos de otros autores de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- El recuento de parametros del repositorio no esta verificado; no debe inferirse tamano de pesos ni de VRAM a partir de el.
- No se dispone de informacion sobre sesgos del modelo base ni sobre su comportamiento en idiomas distintos al ingles.
- Como cuantizacion, existe una deriva minima del modelo original: KLD de 0.00434 y 97.92% de acuerdo top-1 con BF16, con casos marginales en los que la respuesta puede diferir del original.
- El riesgo de alucinacion del modelo base no se cuantifica en la informacion disponible; deben aplicarse las precauciones habituales en produccion.
- La licencia OpenMDW-1.1 es una licencia "other": es necesario revisar sus terminos en https://openmdw.ai/license/1-1/ antes de cualquier uso comercial.
- Los criterios cuantitativos de evaluacion se obtuvieron con contexto de 2k en WikiText-2 y GSM8K, no con el maximo de 65536 tokens; el rendimiento a longitudes de contexto mayores no esta verificado.
- Las cifras de throughput solo se han medido en AMD Strix Halo; no hay mediciones publicadas para NVIDIA.
- Para el modo de razonamiento, las etiquetas think son gestionadas por el parser `gemma4`; no debe confiarse en el formato literal de esas etiquetas en la salida.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/asf0/NVIDIA-Nemotron-3.5-Bolt-E4B-W8A16
- Modelo base BF16: https://huggingface.co/nvidia/NVIDIA-Nemotron-3.5-Bolt-E4B-BF16
- Variante W4A16: https://huggingface.co/asf0/NVIDIA-Nemotron-3.5-Bolt-E4B-GSQ-W4A16
- Licencia OpenMDW-1.1: https://openmdw.ai/license/1-1/
- Stack de inferencia para AMD Strix Halo: https://github.com/asf0/libstrix
