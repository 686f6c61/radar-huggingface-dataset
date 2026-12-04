# anaaaaaa13421312/zenz-kana-slm-190m-v4-morph32k

## Resumen

zenz-kana-slm-190m-v4-morph32k es un modelo de lenguaje pequeno (SLM) de 191.396.608 parametros desarrollado por el usuario anaaaaaa13421312, disenado especificamente para generar respuestas en katakana delimitado por fronteras morfologicas (simbolo `▁`, U+2581). Se trata de un `Qwen3ForCausalLM` de 14 capas con vocabulario de 32.768 tokens, entrenado desde cero sobre 3.600 millones de tokens de texto japones transformado a katakana con segmentacion morfologica mediante `haqumei 0.12.4` (basado en jpreprocess y NAIST-JDIC).

El modelo resuelve un problema muy concreto dentro del ecosistema de sintesis de voz y procesamiento del japones: producir una representacion intermedia en katakana que pueda convertirse directamente a fonemas legibles por un decodificador TTS (como Zenz) para generar kanji-kana mixto. La salida del modelo se lee tal cual eliminando el caracter `▁`, o se pasa por un decodificador Zenz para reconstruir la escritura japonesa estandar.

La relevancia de este modelo es acotada pero clara: es un SLM extremadamente ligero (0,8 GB de repo, cuantizable a menos de 200 MB) que sirve como pieza de un pipeline TTS japones, no como asistente general. La version `main` es el resultado de un SFT de 2 epocas sobre 135.888 dialogos japoneses, partiendo de un checkpoint preentrenado disponible en la rama `pretrain`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3ForCausalLM (transformer decoder-only denso) |
| Parametros totales | 191.396.608 |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; no se documentan GGUF ni otras variantes) |
| Idiomas soportados | japones (ja) |
| Licencia | other (licencia compuesta, ver LICENSE del repositorio) |
| Formato de pesos | safetensors |

Detalles arquitectonicos adicionales: 14 capas, `hidden_size=1024`, `intermediate_size=2816`, atencion con 16 cabezas de consulta y 4 de clave/valor (GQA), `head_dim=64`, `vocab=32768`, QK-Norm y embeddings atados (tied embeddings).

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only denso de la familia Qwen3, con estructura y numero de parametros identicos al modelo `kanji-bpe-32k-v2` (misma arquitectura, mismo vocabulario de 32.768 tokens y mismos 191.396.608 parametros), lo que permite comparar directamente ambos tokenizadores. Incorpora QK-Norm y embeddings atados, practicas habituales en modelos pequenos para estabilizar el entrenamiento y reducir parametros.

El preentrenamiento se realizo sobre 3.599.892.480 tokens en una TPU v5e-8 de Kaggle (11.160,6 s), con un corpus compuesto aproximadamente por un 70% de FineWeb-2-Edu japones (muestra de 10 BT con score >= 2,5), un 25% de Wikipedia japonesa (junio de 2025) y un 5% de Aozora Bunko. Todo el texto se transformo a katakana delimitado por morfemas usando `haqumei 0.12.4` con reglas de desambiguacion contextua de polifonos, correccion de lectura de digitos y contadores, y proteccion de ASCII, Markdown y puntuacion. El checkpoint preentrenado alcanzo `val_bpc_raw=2.38729`, `val_bpb_raw=0.86498` y `val_ppl=14.513`. El SFT se aplico durante 2 epocas (2.122 pasos, 135.888 filas conservadas, 7.722 truncadas, 54.087.869 tokens validos) con perdida de entropia cruzada solo sobre turnos del asistente, logrando `val_loss=1.25809` y `val_ppl=3.519` sobre 390.810 tokens de asistente. El entrenamiento se ejecuto en JAX sobre TPU (herramienta `haqumei`).

## Capacidades

- Generacion de texto en katakana delimitado por morfemas, pensado para alimentar decodificadores TTS japoneses.
- Dialogo conversacional multi-turno en japones (formato `<|bos|><|user|>...<|end|><|assistant|>...<|eos|>`).
- Conversion de texto japones a una representacion fonetica intermedia (katakana con `▁` como separador de morfemas).
- Manejo de polifonos contextuales y lecturas de digitos y contadores gracias al preprocesado con `haqumei`.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso explicito.
- No se documenta modo thinking, vision ni audio.
- Capacidad multilingue limitada al japones.

## Casos de uso

- Pipeline TTS japones: el modelo genera katakana morfologicamente segmentado que se pasa a un decodificador Zenz para producir kanji-kana mixto y, posteriormente, fonemas para sintesis de voz. Es su proposito principal y el unico documentado por el autor.
- Prototipado de front-end linguistico para TTS: util para investigadores que necesitan una capa ligera de conversion texto-a-katakana sin depender de reglas heuristicas o de un modelo grande.
- Normalizacion de lectura de digitos y contadores: el modelo incorpora reglas de lectura de cifras y clasificadores, util en aplicaciones de lectura de textos con numeros (noticias, documentos).
- Generacion de dialogos japoneses en katakana para evaluacion de sistemas de voz: permite probar decodificadores Zenz con respuestas controladas y reproducibles.
- Investigacion sobre tokenizacion morfologica: al compartir arquitectura y parametros con `kanji-bpe-32k-v2`, sirve para comparar el efecto del tokenizador BPE de kanji frente al BPE de katakana morfologico.
- Despliegue en entornos con recursos muy limitados: con 191 M de parametros y 0,8 GB de repo, puede ejecutarse en CPU o en GPUs de gama baja para tareas de conversion de texto a katakana en lote.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. Los unicos datos de rendimiento son las metricas de validacion del propio entrenamiento:

| Metrica | Valor |
|---|---|
| val_bpc_raw (preentrenamiento) | 2.38729 |
| val_bpb_raw (preentrenamiento) | 0.86498 |
| val_ppl (preentrenamiento) | 14.513 |
| val_loss (SFT, mejor) | 1.25809 |
| val_ppl (SFT, mejor) | 3.519 |
| Tokens de validacion SFT | 390.810 |

## Requisitos de hardware

- VRAM estimada para inferencia en fp16/bf16: aproximadamente 0,4 GB para los pesos (191 M de parametros x 2 bytes), mas overhead de activaciones y cache KV.
- VRAM estimada en cuantizacion de 8 bits: aproximadamente 0,2 GB; en 4 bits, aproximadamente 0,1 GB.
- Cabe holgadamente en cualquier GPU consumer (RTX 3060, RTX 4090, etc.) e incluso en CPU para inferencia en lote.
- El autor entreno en TPU v5e-8 (JAX), pero la inferencia se distribuye en formato transformers/safetensors, por lo que es compatible con vLLM, TGI, llama.cpp (previa conversion a GGUF, no publicada) y Ollama (previa conversion).
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| zenz-kana-slm-190m-v4-morph32k | 191,4 M | no disponible | other (compuesta) | Hugging Face |
| kanji-bpe-32k-v2 (referencia del autor) | 191,4 M | no disponible | no disponible | no disponible |
| Zenz v3.2 small (decodificador GGUF) | no disponible | no disponible | no disponible | Hugging Face (Miwa-Keita/zenz-v3.2-small-gguf) |

No se dispone de datos de rendimiento comparativo entre estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo especializado exclusivamente en japones en katakana morfologico; no es un asistente general ni produce texto en kanji-kana mixto directamente.
- Requiere un paso posterior (decodificador Zenz u otro) para obtener texto japones legible; sin ese paso, la salida es katakana con separadores `▁`.
- No se documentan capacidades de tool calling, agentes ni razonamiento multi-paso.
- Riesgo de alucinacion inherente a un SLM de 191 M de parametros; la calidad factual sera limitada.
- Licencia `other` compuesta: el uso comercial depende de las licencias de los datasets de origen (ODC-By v1.0, CC-BY-SA 4.0, CC-BY 4.0, Apache-2.0) y del LICENSE incluido en el repositorio; es necesario revisarlo antes de uso en produccion.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica ausencia de validacion externa por la comunidad.
- No se documenta la longitud de contexto soportada, lo que dificulta planificar despliegues con entradas largas.
- Los sesgos conocidos no estan documentados en la informacion disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/anaaaaaa13421312/zenz-kana-slm-190m-v4-morph32k
- Rama de preentrenamiento: https://huggingface.co/anaaaaaa13421312/zenz-kana-slm-190m-v4-morph32k/tree/pretrain
- Dataset de preentrenamiento: https://huggingface.co/datasets/anaaaaaa13421312/zenz-kana-slm-v4-pretrain-shards
- Dataset de SFT: https://huggingface.co/datasets/anaaaaaa13421312/zenz-kana-slm-v4-sft-ja
- Dataset de assets: https://huggingface.co/datasets/anaaaaaa13421312/zenz-kana-slm-v4-assets
- Decodificador Zenz v3.2 small GGUF: https://huggingface.co/Miwa-Keita/zenz-v3.2-small-gguf
- haqumei (PyPI): https://pypi.org/project/haqumei/
- jpreprocess: https://github.com/jpreprocess/jpreprocess
- FineWeb-2-Edu japones: https://huggingface.co/datasets/hotchpotch/fineweb-2-edu-japanese
- Wikipedia japonesa 202506: https://huggingface.co/datasets/OmniAICreator/Japanese-Wikipedia-202506
- Aozora Bunko clean: https://huggingface.co/datasets/globis-university/aozorabunko-clean
- Magpie SFT v1.0: https://huggingface.co/datasets/llm-jp/magpie-sft-v1.0
- Magpie Tanuki 8B 97k: https://huggingface.co/datasets/Aratako/Magpie-Tanuki-8B-97k
- Extraction Wiki JA: https://huggingface.co/datasets/llm-jp/extraction-wiki-ja
- Chatbot Arena JA: https://huggingface.co/datasets/llm-jp/llm-jp-chatbot-arena-conversations
- LLM-jp instructions: https://huggingface.co/datasets/llm-jp/llm-jp-instructions
