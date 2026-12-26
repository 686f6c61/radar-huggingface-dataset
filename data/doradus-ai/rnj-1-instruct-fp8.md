# Doradus-AI/RnJ-1-Instruct-FP8

## Resumen

RnJ-1-Instruct-FP8 es la version cuantizada a FP8 de EssentialAI/rnj-1-instruct, un modelo denso de instrucciones de aproximadamente 8.836 millones de parametros con arquitectura similar a Gemma 3 (gemma3_text). La cuantizacion la ha realizado Doradus-AI mediante llmcompressor (Neural Magic) con un esquema FP8 dinamico W8A8 (pesos y activaciones en FP8 E4M3), reduciendo el tamano de pesos de unos 16 GB en BF16 a unos 8 GB.

El modelo esta disenado para generacion de texto conversacional, seguimiento de instrucciones y razonamiento matematico, con una ventana de contexto maxima de 32.768 tokens y un vocabulario de 128.256 tokens. Su relevancia practica es que permite inferencia nativa en FP8 sobre GPUs Ada Lovelace, Hopper y Blackwell, de modo que cabe en una unica GPU de consumo de 12 GB o mas (RTX 3060, RTX 4070) con soporte nativo en vLLM y SGLang, manteniendo una perdida de calidad reducida gracias a la cuantizacion dinamica.

La ficha se basa en la informacion disponible del repositorio de Hugging Face y de la model card del autor; los datos no publicados se indican explicitamente como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso, familia gemma3_text (similar a Gemma 3) |
| Parametros totales | ~8,84 mil millones (8.835.837.952 segun metadatos del Hub) |
| Parametros activos | No disponible (modelo denso, no MoE) |
| Longitud de contexto | 32.768 tokens |
| Tipos de cuantizacion | FP8 dinamico W8A8 (pesos y activaciones FP8 E4M3; lm_head en BF16) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (formato compressed-tensors para FP8) |
| Tamano del repositorio | 12,0 GB (pesos cuantizados ~8 GB) |
| Capas | 32 |
| Hidden size | 4096 |
| Cabezas de atencion / KV heads | 32 / 8 (GQA) |
| Intermediate size | 16384 |
| Vocabulario | 128.256 tokens |
| Modelo base | EssentialAI/rnj-1-instruct |
| Herramienta de cuantizacion | llmcompressor 0.12.2 (Neural Magic) |
| Descargas / likes | 35 / 5 |

## Arquitectura y entrenamiento

Es un transformer denso encoder-decoder textual (pipeline text-generation) con arquitectura similar a Gemma 3: 32 capas, hidden size de 4096, 32 cabezas de atencion, 8 KV heads con Grouped-Query Attention (GQA), capa intermedia de 16384 y un vocabulario de 128.256 tokens. La longitud de contexto maxima es de 32.768 tokens. El modelo original tiene unos 8.836 millones de parametros; la version FP8 conserva la misma arquitectura y solo cambia la precision de los pesos lineales.

La cuantizacion se ha realizado con llmcompressor 0.12.2 aplicando `QuantizationModifier` sobre todas las capas `Linear` con el esquema `FP8_DYNAMIC` (W8A8, pesos y activaciones en FP8 E4M3), dejando `lm_head` en BF16. Al ser una cuantizacion dinamica, no requiere datos de calibracion. Respecto al entrenamiento del modelo base (numero de tokens, composicion del dataset, fases de SFT, RLHF o DPO), no se detalla en la informacion proporcionada; no disponible.

## Capacidades

- Generacion de texto conversacional multi-turno y seguimiento de instrucciones.
- Razonamiento matematico: GSM8K 87,19% en 5-shot strict.
- Conocimiento multidominio: MMLU-Pro 44,45% global, con mayor rendimiento en biologia (63,18%), psicologia (56,64%) y economia (54,98%).
- Cumplimiento estricto de instrucciones: IFEval 55,27% (prompt-strict).
- Ventana de contexto extendida de 32.768 tokens para documentos largos.
- Inferencia optimizada en FP8 nativo en GPUs Ada Lovelace, Hopper y Blackwell.
- Despliegue con API compatible OpenAI via vLLM y SGLang.
- Idiomas: solo ingles.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes, razonamiento multi-paso explicito o modo thinking: no disponible.
- Capacidades de vision o audio: no disponibles (el tag gemma3_text indica variante de texto, no multimodal).

## Casos de uso

- Atencion al cliente automatizada en ingles: el modelo gestiona conversaciones multi-turno con hasta 32.768 tokens de contexto, suficiente para historiales de sesion y politicas internas extensas, desplegado con vLLM en una unica GPU de 12 GB o mas.
- Generacion de codigo asistida en entornos con presupuesto de VRAM limitado: con conocimiento de Computer Science del 47,56% en MMLU-Pro, es util para autocompletado, explicacion de codigo y transformaciones sencillas dentro de un servidor vLLM compatible con la API OpenAI.
- Tutorizacion y resolucion de problemas de matematicas: con GSM8K del 87,19% en 5-shot, puede servir como asistente de ejercicios escolares en ingles con verificacion de pasos.
- Analisis y resumen de documentos largos: la ventana de 32.768 tokens permite procesar informes o articulos completos en una sola pasada, usando hasta 11 GB de VRAM en una RTX 4090 con el contexto completo.
- Evaluacion y prototipado academico: su licencia Apache 2.0 y su reducido tamano de ~8 GB facilitan experimentos de investigacion en GPU individual (RTX 4080 o 4090) con despliegue en SGLang o vLLM.
- Backend de chatbot en produccion con requisitos de latencia: con ~80-120 tok/s estimados en GPUs de consumo de gama media y alta, es adecuado para aplicaciones interactivas en ingles con carga moderada.
- Clasificacion y extraccion de informacion estructurada: su capacidad de seguimiento de instrucciones (IFEval 55,27%) permite tareas de etiquetado y extraccion de campos en pipelines de datos en ingles.

## Benchmarks y rendimiento

Resultados publicados en la model card para la version FP8, evaluados el 2025-12-07 en RTX PRO 6000 Blackwell (96 GB) con lm-evaluation-harness y vLLM 0.12.0:

| Benchmark | Resultado | Notas |
|---|---|---|
| GSM8K (5-shot strict) | 87,19% | Razonamiento matematico |
| MMLU-Pro | 44,45% | Conocimiento multidominio |
| IFEval (prompt-strict) | 55,27% | Seguimiento de instrucciones |

Desglose de MMLU-Pro por categoria:

| Categoria | Resultado |
|---|---|
| Biology | 63,18% |
| Psychology | 56,64% |
| Economics | 54,98% |
| Math | 54,92% |
| Computer Science | 47,56% |
| Business | 46,89% |
| Physics | 45,11% |
| Philosophy | 41,88% |
| Chemistry | 37,72% |
| Engineering | 37,67% |
| History | 37,80% |
| Health | 39,61% |
| Law | 21,98% |

No se han publicado en la informacion disponible resultados comparativos directos frente al modelo base en BF16 ni frente a modelos de otros proveedores.

## Requisitos de hardware

- Pesos cuantizados: ~8 GB (frente a ~16 GB en BF16).
- VRAM estimada segun contexto (cache KV en FP16):
  - 4K tokens: ~0,3 GB de KV, total ~9 GB.
  - 8K tokens: ~0,6 GB de KV, total ~9 GB.
  - 16K tokens: ~1,2 GB de KV, total ~10 GB.
  - 32K tokens: ~2,4 GB de KV, total ~11 GB.
- GPUs recomendadas por configuracion (datos del autor):
  - 1x RTX 3060 (12 GB): hasta ~8K de contexto, ~50 tok/s.
  - 1x RTX 4070 (12 GB): hasta ~8K, ~80 tok/s.
  - 1x RTX 4080 (16 GB): hasta ~16K, ~100 tok/s (recomendada para consumo).
  - 1x RTX 4090 (24 GB): hasta 32K, ~120 tok/s.
  - 1x RTX 6000 Ada (48 GB): 32K, ~150 tok/s.
- Cache KV en BF16/FP16 implicita en las estimaciones anteriores; el autor no detalla el tipo exacto de cache KV.
- Requisito de FP8 nativo: CUDA compute capability 8.9+ (Ada Lovelace) o 9.0+ (Hopper/Blackwell) para rendimiento optimo.
- Si cabe en GPU de consumo: si, en tarjetas de 12 GB o mas (RTX 3060 12 GB, RTX 4070, RTX 4080, RTX 4090).
- Opciones de despliegue: vLLM (recomendado, incluyendo imagen Docker vllm/vllm-openai v0.12.0 con `--trust-remote-code` y `--max-model-len 8192` en el ejemplo), SGLang, y cualquier runtime que soporte compressed-tensors FP8; se menciona tambien compatibilidad con text-generation-inference en los tags. No se menciona soporte de GGUF ni llama.cpp.
- Latencia y throughput: solo el rango aproximado por GPU indicado arriba (~50 a ~150 tok/s); no se publican cifras de latencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento publicado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| RnJ-1-Instruct-FP8 (este modelo) | ~8,84 B (FP8) | 32.768 | GSM8K 87,19% (5-shot strict); MMLU-Pro 44,45%; IFEval 55,27% | Apache 2.0 | Hugging Face, vLLM, SGLang |
| EssentialAI/rnj-1-instruct (base BF16) | ~8,84 B | 32.768 | No disponible en la informacion proporcionada | Apache 2.0 (segun el tag heredado) | Hugging Face |
| Gemma 3 (familia, arquitectura similar) | No disponible en la informacion proporcionada | No disponible | No disponible en la informacion proporcionada | No disponible en la informacion proporcionada | No disponible |

No hay en la informacion proporcionada datos de benchmarks de los modelos comparables, por lo que la comparativa se limita a parametros, contexto y licencia.

## Limitaciones y advertencias

- El modelo esta entrenado y documentado solo para ingles; su uso en castellano u otros idiomas no esta garantizado.
- La cuantizacion FP8 dinamica introduce una perdida de calidad no cuantificada en la informacion proporcionada: no se publican comparativas directas entre la version BF16 y la FP8.
- Los benchmarks publicados son del propio autor de la cuantizacion, en una configuracion concreta (RTX PRO 6000 Blackwell, vLLM 0.12.0); pueden variar segun el hardware y el prompt.
- Riesgo de alucinacion inherente a modelos de ~8B sin datos publicados de entrenamiento con RLHF/DPO; no disponible.
- MMLU-Pro law (21,98%) y history (37,80%) son bajos, lo que sugiere conocimiento limitado en dominios legales e historicos.
- Requiere `--trust-remote-code` en vLLM y SGLang segun los ejemplos del autor; conviene auditar el codigo remoto antes de ejecutarlo.
- Rendimiento FP8 nativo depende de CUDA compute capability 8.9+; en GPUs Ampere o anteriores el rendimiento y la compatibilidad pueden verse degradados o no estar garantizados.
- Licencia Apache 2.0: permite uso comercial e investigacion, con obligacion de incluir avisos y mantener la licencia en distribuciones.
- El tamano del repositorio (12 GB) incluye artefactos adicionales; los pesos utiles son de ~8 GB, por lo que hay que planificar el espacio en disco.
- El modelo base se etiqueta en el Hub como `gemma3_text`; las capacidades multimodales de Gemma 3 no estan disponibles en esta variante de texto.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Doradus-AI/RnJ-1-Instruct-FP8
- Modelo base: https://huggingface.co/EssentialAI/rnj-1-instruct
- Docker compose del autor: https://huggingface.co/Doradus-AI/RnJ-1-Instruct-FP8/raw/main/docker/docker-compose.yml
- Herramienta de cuantizacion llmcompressor: https://github.com/vllm-project/llm-compressor
- lm-evaluation-harness: https://github.com/EleutherAI/lm-evaluation-harness
- Imagen Docker de vLLM: https://hub.docker.com/r/vllm/vllm-openai
- Sitio del autor de la cuantizacion: https://doradusonline.com/
