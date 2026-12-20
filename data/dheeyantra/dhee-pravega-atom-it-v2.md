# dheeyantra/dhee-pravega-atom-it-v2

## Resumen
Dhee-Pravega-Atom-IT v2 es un modelo de lenguaje de 708 millones de parametros, decoder-only y entrenado desde cero (sin pesos preentrenados de terceros) por el equipo Dhee/Yantra. Su proposito principal es la generacion de texto con enfasis en llamadas a funciones (function calling / tool use) en 23 idiomas, con una cobertura destacada de lenguas indias (14 idiomas indios mas ingles, arabe, espanol, frances, aleman, ruso, malayo, tailandes, indonesio, vietnamita, chino y urdu).

La version actual del repositorio (v2.3, actualizado el 20 de diciembre de 2026) es un ajuste fino sobre v2.2 orientado a corregir tres fallos concretos: nombres de lugar escritos en escrituras indias que deben llegar a la herramienta con su forma habitual, fechas ausentes que deben preguntarse en lugar de inventarse, y peticiones parcialmente cubiertas por las herramientas disponibles. El modelo se distribuye como research preview y no esta pensado para produccion.

Su relevancia radica en ser un modelo pequeno (708M) disenado para ejecucion on-device con soporte multilingue amplio y capacitacion especifica para seleccion de herramientas y rellenado de argumentos, un nicho poco cubierto por modelos de este tamano.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (DheeForCausalLM) con GQA (10 query heads, 2 KV heads), SwiGLU, RoPE (theta = 1.000.000), RMSNorm y embeddings de entrada/salida atados |
| Parametros totales | 707.995.648 (embeddings: 226,2M, 32%) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (la model card menciona intercalado local:global con sliding_window pero indica que "en esta release todas las capas ejecutan atencion completa"; no se especifica la ventana concreta) |
| Tipos de cuantizacion | No disponible en la informacion proporcionada |
| Idiomas soportados | 23: as, bn, gu, hi, kn, ml, mr, or, pa, sa, sd, ta, te (indios), en, ar, es, fr, de, ru, ms, th, id, vi, zh, ur |
| Licencia | dhee-research-only-v1.0 (licencia propia, solo investigacion) |
| Formato de pesos | safetensors (libreria transformers, requiere custom_code) |

## Arquitectura y entrenamiento
El modelo es un transformer decoder-only que combina tres tecnicas publicadas y con licencias permisivas para estabilizar y optimizar el entrenamiento: normas de subcapa reordenadas al estilo OLMo-2 (la normalizacion se aplica a la salida de cada subcapa dentro del residual), QK-norm por cabeza al estilo Qwen3 (queries y keys se normalizan con RMS sobre head_dim, manteniendo el logit maximo de atencion en torno a 14 durante todo el preentrenamiento) e intercalado de atencion local:global 5:1 al estilo Gemma-3, aunque en esta release todas las capas usan atencion completa. El vocabulario es de 176.739 tokens (176.733 SentencePiece mas 6 tokens de control).

El preentrenamiento consume 76,4B tokens (frente a 48,9B en la v1) sobre 23 idiomas, con arquitectura, tokenizador, corpus y pesos propios en todas las etapas. El ajuste de instrucciones cubre 1,37M de conversaciones (614M tokens). Sobre esa base se han aplicado sucesivas iteraciones: v2.1 anadio 170K conversaciones sinteticas de function calling (118M tokens, 1 epoca, LR 2e-5) con 97% de conversaciones multi-herramienta y 75% con la herramienta correcta no listada primero; v2.2 reentreno con ~840K conversaciones multilingues de tool calling mas 40% de replay; v2.3 anadio 118K conversaciones nuevas centradas en toponimos en escrituras indias, fechas ausentes y cobertura parcial de herramientas, tambien con 40% de replay. Parte de las conversaciones de ajuste fueron escritas por Gemma 4 26B, mientras que las llamadas y valores de argumentos se generaron por codigo.

## Capacidades
- Generacion de texto multilingue en 23 idiomas, con especial atencion a lenguas indias.
- Function calling / tool use: seleccion entre varias herramientas ofrecidas, rellenado de argumentos, rechazo cuando ninguna herramienta encaja.
- Manejo de resultados fallidos o vacios de herramientas y de dos llamadas en un mismo turno.
- Copia de valores de slots (ciudades, personas, organizaciones, fechas, horas) a partir de las palabras del usuario en lugar de sustituirlos por valores familiares.
- Peticiones parcialmente cubiertas: atiende la parte cubierta por las herramientas disponibles.
- Pregunta por datos ausentes (por ejemplo fechas) en lugar de inventarlos.
- Capacidad de declinar cuando la peticion no encaja con ninguna herramienta ofrecida.
- No se mencionan capacidades de vision, audio, thinking mode ni agentes multi-paso mas alla de las llamadas a herramientas descritas.

## Casos de uso
- Asistentes de voz o chat on-device en lenguas indias: con 708M de parametros y soporte para 14 idiomas indios, el modelo puede ejecutar llamadas a funciones locales (calendario, mapas, clima) en dispositivos con recursos limitados, donde modelos de mayor tamano no caben.
- Enrutado de herramientas en agentes ligeros: la capacitacion especifica en seleccion entre multiples herramientas (con la correcta no listada primero en el 75% de los datos) lo hace adecuado como capa de decision en pipelines que ofrecen varias APIs al modelo.
- Extraccion estructurada de parametros: copia fiel de ciudades, fechas y nombres desde el texto del usuario a los argumentos de la funcion, util en formularios conversacionales y reservas.
- Atencion al cliente multilingue con respuestas controladas: el modelo pregunta por datos faltantes en lugar de inventarlos, lo que reduce errores en flujos con campos obligatorios.
- Investigacion en entrenamiento desde cero: al no usar pesos preentrenados de terceros y publicar detalles de arquitectura y datos, sirve como referencia reproducible para estudiar tecnicas de estabilizacion (QK-norm, reordered norms) en modelos pequenos.
- Prototipado de asistentes para idiomas de bajos recursos: cubre idiomas como asamés, oriya, sánscrito o sindhi que rara vez aparecen en modelos de este tamano.
- Evaluacion de function calling multilingue: los benchmarks publicados (37 conjuntos de idioma) permiten usarlo como linea base en investigacion sobre tool use en lenguas no inglesas.

## Benchmarks y rendimiento
Los datos disponibles corresponden a evaluaciones internas de tool calling, no a benchmarks estandar (MMLU, HumanEval, GSM8K no aparecen en la informacion proporcionada).

Conjunto de prueba multilingue de slots con multiples herramientas (700 conversaciones, 23 idiomas):

| Version | Decision | Valid call | Right tool | Exact args | Slot accuracy |
|---|---|---|---|---|---|
| v2.0 | 0.82 | 0.88 | 0.51 | 0.12 | 0.18 |
| v2.1 | 0.94 | 0.95 | 0.83 | 0.34 | 0.49 |

Benchmark original v2 (37 conjuntos de idioma):

| Version | Right tool | Exact args |
|---|---|---|
| v2.0 | 0.82 | 0.63 |
| v2.1 | 0.68 | 0.39 |
| v2.2 | 0.78 | 0.57 |
| v2.3 | 0.77 | 0.56 |

Prueba multi-herramienta de 3.600 conversaciones (v2.2): llamada correcta o rechazo 0.90 (v2.1: 0.70); rechazo cuando ninguna herramienta encaja 0.77 (v2.1: 0.24).

Prueba de 1.100 conversaciones para los fallos objetivo de v2.3: llamadas totalmente correctas 0.22 (v2.2: 0.17), precision de argumentos 0.42 (v2.2: 0.36), llamada o rechazo correctos 0.90 (v2.2: 0.88).

Comparativa v1 frente a v2 en herramientas desconocidas (media de 18 idiomas): herramienta correcta 0.71 frente a 0.65; argumentos exactos 0.47 frente a 0.39.

## Requisitos de hardware
- VRAM estimada: no disponible en la informacion proporcionada. Con 708M de parametros, en fp16 ocuparia aproximadamente 1,4 GB de pesos mas overhead de activaciones y KV cache; en cuantizacion de 8 bits o 4 bits el peso se reduce a la mitad o a un cuarto, pero no se publican cifras oficiales.
- GPU recomendadas: no disponible. Por tamano, cabe en GPUs de consumo como RTX 3060, RTX 4070 o RTX 4090 en fp16, aunque no se confirma en la model card.
- Opciones de despliegue: la libreria indicada es transformers con custom_code (requiere cargar codigo propio del repositorio). No se mencionan vLLM, llama.cpp, Ollama ni TGI; al no haber pesos GGUF publicados, llama.cpp y Ollama no estan disponibles de forma directa.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia |
|---|---|---|---|---|
| Dhee-Pravega-Atom-IT v2 | 708M | No disponible | Tool calling en 23 idiomas, entrenado desde cero | Solo investigacion (dhee-research-only-v1.0) |
| Dhee-Pravega-Atom-IT v1 | 645,6M | No disponible | Tool calling en 18 idiomas | Solo investigacion |
| Qwen3 (variantes pequenas) | No disponible en la fuente | No disponible | Multilingue general | Permisiva (segun la fuente, Qwen3 es el origen de la QK-norm) |
| Gemma-3 (variantes pequenas) | No disponible en la fuente | No disponible | Multilingue general | Permisiva (origen del intercalado local:global) |

No se dispone de datos de rendimiento de los modelos comparables en la informacion proporcionada, por lo que la comparativa se limita a parametros, enfoque y licencia.

## Limitaciones y advertencias
- Research preview explicito: la model card indica que no esta pensado para uso en produccion.
- Licencia dhee-research-only-v1.0: restringe el uso a investigacion; no se permite uso comercial segun el nombre de la licencia (los terminos exactos estan en el archivo LICENSE del repositorio).
- Riesgo de alucinacion en argumentos: la precision exacta de argumentos es de 0.56 en el benchmark original y 0.42 en la prueba de fallos objetivo de v2.3; el modelo puede inventar valores o fechas si no se le fuerza a preguntar.
- Seleccion de herramienta imperfecta: la tasa de herramienta correcta es 0.77 en el benchmark original; en v2.1 cayo a 0.68 y se recupero parcialmente en v2.2/v2.3.
- Idiomas de bajos recursos: aunque se declaran 23 idiomas, los datos de evaluacion por idioma corresponden a v2.0 y no se han reejecutado en v2.2/v2.3.
- Longitud de contexto no documentada: no se especifica la ventana de contexto efectiva, lo que dificulta planificar despliegues con conversaciones largas.
- Requiere custom_code: la carga en transformers depende de codigo del repositorio, con el riesgo de seguridad asociado a ejecutar codigo remoto.
- Parte de los datos de ajuste fueron generados por Gemma 4 26B, lo que puede introducir sesgos heredados de ese modelo.
- No hay resultados en benchmarks estandar (MMLU, HumanEval, GSM8K), por lo que no se puede comparar en capacidades generales.

## Enlaces
- Repositorio Hugging Face: https://huggingface.co/dheeyantra/dhee-pravega-atom-it-v2
- Pesos v2.0 (tag git): https://huggingface.co/dheeyantra/dhee-pravega-atom-it-v2/tree/v2.0
- Modelo base: https://huggingface.co/dheeyantra/pravega-atom-v2
- Licencia (archivo LICENSE en el repositorio): https://huggingface.co/dheeyantra/dhee-pravega-atom-it-v2/blob/main/LICENSE
