# ayunabe/ZUIHO-0.5B-base-1.2B

## Resumen

ZUIHO-0.5B-base-1.2B es un modelo de lenguaje causal especializado en japones, desarrollado por el autor independiente ayunabe y publicado en Hugging Face bajo licencia Apache 2.0. Se trata de un modelo de 515 millones de parametros (0,52B) entrenado integramente desde cero, sin destilacion ni continuacion de pesos de modelos existentes, partiendo de inicializacion aleatoria pura. Su interes principal no reside en el rendimiento absoluto, sino en la metodologia: demuestra que es posible construir un modelo funcional con un presupuesto de computo extremadamente reducido (una sola GPU A100 y 1.200 millones de tokens de gradiente).

La arquitectura es un transformer hibrido personalizado (`ZuihoForCausalLM`) de 24 capas con GQA (20 cabezas de consulta, 2 de clave/valor), dimension de modelo 1280, dimension de feed-forward 5120, normalizacion RMSNorm, RoPE y activacion ReLU al cuadrado. Incorpora innovaciones poco habituales como convoluciones causales depthwise de 4 taps en cada capa, conexiones residuales de valor en capas impares y una memoria de n-gramas con hashing multiple (Engram-64K).

El modelo emplea una tecnica de inicializacion analitica sin retropropagacion denominada Zero-Grad Genesis v3, que construye los embeddings y la cabeza de salida a partir de estadisticas de coocurrencia de un corpus publico de 200 millones de tokens. Esto reduce la perplejidad de validacion de 37.470,4 a 3.002,7 antes de comenzar el entrenamiento con gradientes. El contexto maximo no esta especificado en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal hibrido (`ZuihoForCausalLM`): 24 capas, GQA, RMSNorm, RoPE, ReLU al cuadrado, Canon Conv4, Value-Residual, Engram-64K |
| Parametros totales | 515.323.136 (0,52B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; no se documentan variantes GGUF/AWQ/GPTQ) |
| Idiomas soportados | Japones (ja) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (requiere `trust_remote_code=True` y `modeling_zuiho.py`) |

## Arquitectura y entrenamiento

El backbone es un transformer causal de 24 capas con dimension de modelo 1280 y dimension de feed-forward 5120, usando atencion con consultas agrupadas (GQA) de 20 cabezas de consulta y 2 de clave/valor, RMSNorm y RoPE. Sobre esta base se anaden tres componentes propios: convoluciones causales depthwise de 4 taps (Canon Conv4) antes de la atencion y del MLP en las 24 capas, conexiones residuales de valor que inyectan el valor del token inicial en las capas impares, y una memoria de n-gramas con hashing multiple (Engram-64K) que referencia 2-gramas, 3-gramas, 4-gramas y skip-gramas combinada en paralelo con la capa de embeddings. La activacion del MLP es ReLU al cuadrado.

El entrenamiento consta de dos fases. La primera es una inicializacion analitica sin gradientes (Zero-Grad Genesis v3) que construye `embed_tokens` y `value_embed` mediante PPMI-SVD multi-lag, inicializa la atencion de induccion a partir del operador de transicion lag-1, y genera `lm_head` con un analisis discriminante lineal coseno con blanqueado de Cholesky, anadiendo un sesgo log-unigramo. La segunda fase aplica 9.155 pasos de 131.072 tokens cada uno (1.200 millones de tokens de gradiente en total) en una unica A100, con un optimizador que combina Rho-1 (seleccion de tokens de alta informacion), AdaBeliefLookaheadTR con ortogonalizacion de Newton-Schulz de 5 iteraciones al 30%, y un paso de gradiente natural de segundo orden sobre `lm_head` mediante la raiz inversa de la covarianza de la ultima capa oculta. Los datos provienen exclusivamente de cinco corpus publicos: fineweb-2-edu-japanese, fineweb-2, Wikipedia, un dataset sintetico de matematicas en japones y databricks-dolly-15k-ja. El tokenizador es un ByteLevel BPE de 32.768 tokens con plantilla ChatML.

## Capacidades

- Generacion de texto en japones con calidad basica de modelo pequeno; los ejemplos de la model card muestran respuestas correctas a preguntas factuales simples ("La capital de Japon es Tokio") y respuestas imprecisas o erroneas en explicaciones cientificas.
- Razonamiento de sentido comun en japones a nivel basico (JCommonsenseQA 52,64% en crudo).
- Resolucion de esquemas de Winograd en japones (XWinograd-JA 52,03%, ligeramente por encima del azar).
- Modelo base: no esta afinado para instrucciones ni para seguir conversaciones de forma fiable, aunque el tokenizador incluye plantilla ChatML.
- Soporte de tool calling / function calling: no documentado; no disponible.
- Soporte de agentes y razonamiento multi-paso: no documentado; improbable en un modelo base de este tamano.
- Capacidades multilingues: limitadas al japones; no se declara soporte de otros idiomas.
- Capacidades especiales: ninguna de vision, audio o modo de razonamiento extendido. Incluye guardas de desbordamiento FP32 para ReLU al cuadrado en GPUs sin bfloat16 y ejecucion con unpadding estricto y attention sink `<|bos|>` para evaluacion reproducible.

## Casos de uso

- Investigacion en inicializacion sin gradientes: el modelo sirve como caso de estudio reproducible de Zero-Grad Genesis v3, permitiendo a investigadores medir el efecto de la inicializacion analitica sobre la perplejidad inicial y la convergencia en un presupuesto de una sola GPU.
- Experimentacion academica con arquitecturas hibridas: util para comparar el efecto de Canon Conv4, Value-Residual y Engram-64K frente a un transformer estandar del mismo tamano en tareas de modelado de lenguaje en japones.
- Evaluacion de optimizadores de segundo orden: el codigo y los pesos permiten reproducir el pipeline Rho-1 + AdaBeliefLookaheadTR + blanqueado de `lm_head` y medir su impacto frente a AdamW en regimenes de pocos tokens.
- Generacion de texto japones de bajo coste en entornos con hardware limitado: al ser un modelo de 0,52B, cabe en GPUs de consumo y puede ejecutar generacion offline en aplicaciones donde la calidad no sea critica (autocompletado de plantillas, generacion de variaciones de texto breve).
- Base para afinado posterior (fine-tuning) en dominios japoneses concretos: al ser un modelo base con licencia Apache 2.0, puede servir de punto de partida para ajuste supervisado en tareas especificas con presupuestos pequenos.
- Docencia y divulgacion: ejemplo didactico completo de construccion de un modelo de lenguaje desde cero, con curva de entrenamiento documentada (perplejidad 37.470,4 inicial, 3.002,7 tras inicializacion analitica, 33,32 final).

## Benchmarks y rendimiento

Resultados declarados por el autor en la model card (no verificados de forma independiente), medidos con flexeval en FP32 y `trust_remote_code=True`:

| Modelo | Parametros | Tokens de entrenamiento | xwinograd_ja (0-shot, byte_norm) | jcommonsenseqa_mc (byte_norm) | jcommonsenseqa_mc (raw) |
|---|---|---|---|---|---|
| ayunabe/ZUIHO-0.5B-base-1.2B | 0,52B | 1,2B (1x A100) | 52,03% (raw: 51,82%) | 43,88% | 52,64% |
| cyberagent/open-calm-small | 0,16B | ~100B | 54,64% | 48,35% | no disponible |
| Qwen/Qwen2.5-0.5B-Instruct | 0,49B | 18.000B | 57,77% | 48,35% | no disponible |
| cyberagent/open-calm-medium | 0,40B | ~100B | 57,98% | 53,89% | no disponible |

Perplejidad de validacion: 37.470,4 en inicializacion aleatoria, 3.002,71 tras Zero-Grad Genesis v3 (reduccion de 12,5x) y 33,32 al finalizar el entrenamiento con gradientes (9.155 pasos x 131.072 tokens).

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial. Para 0,52B parametros, en FP16 serian aproximadamente 1,0-1,1 GB de pesos; en FP32, unos 2,1 GB. La memoria adicional para activaciones y cache KV depende de la longitud de contexto, que no esta documentada.
- GPU recomendadas: el autor entreno en una A100. Para inferencia, cualquier GPU con al menos 4-8 GB de VRAM deberia ser suficiente en FP16 o FP32.
- GPU de consumo: si, cabe en RTX 3060, RTX 4060, RTX 4090 y similares. El codigo incluye guardas para GPUs sin bfloat16 (Pascal, Turing) que ejecutan en FP16 sin desbordamiento de ReLU al cuadrado.
- Opciones de despliegue: transformers con `trust_remote_code=True` es la via documentada. No se confirma soporte de vLLM, llama.cpp, Ollama o TGI, y no se publican pesos GGUF.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Idiomas | Notas |
|---|---|---|---|---|---|
| ZUIHO-0.5B-base-1.2B | 0,52B | no disponible | Apache 2.0 | ja | Entrenado desde cero con 1,2B tokens; modelo base |
| Qwen2.5-0.5B-Instruct | 0,49B | no disponible en la informacion | Apache 2.0 | multilingue | Afinado para instrucciones; 18.000B tokens de entrenamiento; mejor rendimiento en los benchmarks citados |
| cyberagent/open-calm-small | 0,16B | no disponible | no disponible en la informacion | ja | Modelo japones de CyberAgent; ~100B tokens |
| cyberagent/open-calm-medium | 0,40B | no disponible | no disponible en la informacion | ja | Modelo japones de CyberAgent; ~100B tokens |

## Limitaciones y advertencias

- Modelo base sin afinado de instrucciones: las respuestas conversacionales son fragiles y pueden ser incoherentes, como muestran los propios ejemplos de la model card (la explicacion de la fotosintesis es incorrecta).
- Riesgo elevado de alucinacion: con solo 1,2B tokens de entrenamiento y 0,52B parametros, el conocimiento factual es muy limitado y las afirmaciones pueden ser erroneas.
- Rendimiento por debajo de alternativas en los benchmarks publicados: pierde frente a open-calm-small, open-calm-medium y Qwen2.5-0.5B-Instruct en jcommonsenseqa_mc y xwinograd_ja.
- Limitacion idiomatica: solo japones; no se garantiza un comportamiento correcto en castellano ni en otros idiomas.
- Longitud de contexto no documentada: no se puede planificar su uso en tareas de contexto largo sin verificacion previa.
- Requiere `trust_remote_code=True` y ejecucion de codigo personalizado (`modeling_zuiho.py`), lo que implica revisar el codigo antes de desplegarlo en produccion.
- Resultados de benchmarks no verificados de forma independiente (`verified: false` en el model-index).
- Licencia Apache 2.0 permite uso comercial, pero la calidad del modelo en tareas de produccion reales es limitada; no se recomienda para sistemas de atencion al cliente o generacion de contenido sin supervision.
- Sin soporte documentado de cuantizacion ni de frameworks de inferencia de alto rendimiento (vLLM, llama.cpp), lo que complica el despliegue a escala.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ayunabe/ZUIHO-0.5B-base-1.2B
- Dataset hotchpotch/fineweb-2-edu-japanese: https://huggingface.co/datasets/hotchpotch/fineweb-2-edu-japanese
- Dataset HuggingFaceFW/fineweb-2: https://huggingface.co/datasets/HuggingFaceFW/fineweb-2
- Dataset wikimedia/wikipedia: https://huggingface.co/datasets/wikimedia/wikipedia
- Dataset yamaTK/japanese-math-synthetic-108k: https://huggingface.co/datasets/yamaTK/japanese-math-synthetic-108k
- Dataset kunishou/databricks-dolly-15k-ja: https://huggingface.co/datasets/kunishou/databricks-dolly-15k-ja
- Dataset llm-book/JGLUE (JCommonsenseQA): https://huggingface.co/datasets/llm-book/JGLUE
- Dataset Muennighoff/xwinograd: https://huggingface.co/datasets/Muennighoff/xwinograd
- Modelo comparable cyberagent/open-calm-small: https://huggingface.co/cyberagent/open-calm-small
- Modelo comparable cyberagent/open-calm-medium: https://huggingface.co/cyberagent/open-calm-medium
- Modelo comparable Qwen/Qwen2.5-0.5B-Instruct: https://huggingface.co/Qwen/Qwen2.5-0.5B-Instruct
