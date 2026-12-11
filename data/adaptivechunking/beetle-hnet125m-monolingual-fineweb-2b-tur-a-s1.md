# AdaptiveChunking/beetle-hnet125m-monolingual-fineweb-2b-tur-a-s1

## Resumen

beetle-hnet125m-monolingual-fineweb-2b-tur-a-s1 es un modelo de lenguaje de 124.979.328 parametros desarrollado por AdaptiveChunking dentro del proyecto beetle-hnet. Se trata de una ejecucion (run) de investigacion sobre la arquitectura H-Net con tokenizacion a nivel de byte (byte-level), entrenada con un objetivo de tipo "ratio" y decodificacion por chunking dinamico con estrategia EMA. El identificador indica que es un modelo monolingue con foco en turco ("tur"), entrenado sobre un subconjunto de 2.000 millones de bytes de FineWeb, en la semilla 1.

El modelo es relevante como artefacto de investigacion sobre segmentacion dinamica de secuencias y tokenizacion byte-level, no como modelo listo para produccion. El repositorio incluye multiples checkpoints intermedios organizados en ramas `step-N` siguiendo una programacion logaritmica por fases (0, 1, 2, 4, 6, 8, 16... hasta 2^k), lo que permite estudiar la evolucion del entrenamiento. El entrenamiento completo abarca 19.481 pasos con batches de 32 secuencias de 2.048 bytes.

La model card no proporciona informacion sobre pipeline, idiomas soportados ni resultados de evaluacion. El tamano del repositorio (17,0 GB) se explica por la acumulacion de checkpoints completos, cada uno con pesos, configuracion y estado reanudable del entrenador.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | H-Net (hnet), tokenizacion byte-level con chunking dinamico |
| Parametros totales | 124.979.328 |
| Parametros activos | no disponible (no es MoE segun la informacion) |
| Longitud de contexto | 2.048 bytes por secuencia de entrenamiento (contexto de inferencia no especificado) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponibles (el identificador sugiere foco en turco; el entrenamiento declara langs ['en', 'de', 'vi', 'tr', 'fi', 'ru', 'el', 'hi', 'ta', 'th', 'zh', 'my']) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (con pesos atados almacenados una sola vez; `config.json["tied_weights"]` mapea los nombres eliminados) |

## Arquitectura y entrenamiento

La arquitectura es H-Net, una variante de red jerarquica orientada a operar sobre bytes en lugar de tokens subword, combinada con un mecanismo de chunking dinamico. El objetivo de entrenamiento es de tipo "ratio" con decodificacion `dechunk=ema` y `schedule=None`. El modelo se entreno durante 19.481 pasos con un batch efectivo de 32 secuencias de 2.048 bytes cada una, lo que equivale aproximadamente a 1.277 millones de bytes procesados por el optimizador a lo largo de la ejecucion (unos 2.000 millones de bytes de datos de FineWeb segun el identificador del run).

El corpus declarado en la model card incluye 12 idiomas: en, de, vi, tr, fi, ru, el, hi, ta, th, zh y my, aunque el identificador del modelo lo etiqueta como monolingue con foco en turco. No se especifica si hubo fases de RLHF, DPO o ajuste por preferencias; la informacion disponible solo describe el preentrenamiento con objetivo de ratio. La innovacion principal es el uso de tokenizacion byte-level con chunking adaptativo, que evita el vocabulario fijo de subwords y permite procesar cualquier secuencia de bytes sin tokens fuera de vocabulario.

## Capacidades

- Generacion de texto a nivel de byte: el modelo predice secuencias de bytes, lo que en teoria permite procesar cualquier idioma o alfabeto sin tokenizador externo.
- Modelado de lenguaje base: no se documentan capacidades de instruccion, chat ni seguimiento de instrucciones.
- Razonamiento y matematicas: no disponibles ni documentadas.
- Generacion de codigo: no documentada.
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: el entrenamiento cubre 12 idiomas segun la model card, aunque el run se etiqueta como monolingue turco.
- Capacidades especiales: chunking dinamico con decodificacion EMA; multiples checkpoints intermedios para analisis de la evolucion del entrenamiento.

## Casos de uso

- Investigacion sobre tokenizacion byte-level: el modelo sirve para estudiar como aprende representaciones sin vocabulario subword fijo, comparando con modelos BPE o SentencePiece del mismo tamano.
- Analisis de chunking dinamico: permite evaluar la estrategia de segmentacion adaptativa (EMA) frente a segmentacion fija en tareas de modelado de lenguaje, usando los checkpoints `step-N` para trazar la evolucion.
- Experimentos de ablacion con semillas: al estar etiquetado como semilla 1, se puede comparar con otras semillas del mismo run para medir varianza en el entrenamiento.
- Procesamiento de texto turco y multilingue de bajo recurso: el entrenamiento incluye turco, hindi, tamil, tailandes y birmano, idiomas con tokenizadores subword habitualmente ineficientes; el enfoque byte-level puede reducir la fragmentacion.
- Reproduccion de entrenamiento: el repositorio incluye `training_state/checkpoint.pt` reanudable, lo que permite retomar el entrenamiento desde cualquier checkpoint intermedio para experimentos de curricula o ajuste fino.
- Evaluacion de fronteras de chunk: la model card menciona sondas de frontera FLORES+ (`probe/`) generadas al finalizar el run, utiles para medir la calidad de la segmentacion en traduccion multilingue.
- Base para ajuste fino en tareas downstream: con 125M parametros y licencia Apache 2.0, puede servir como punto de partida para clasificacion o etiquetado sobre texto en los idiomas cubiertos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card menciona sondas de frontera FLORES+ en el directorio `probe/` que se generan al finalizar el run, pero no se incluyen sus resultados numericos en los datos proporcionados.

## Requisitos de hardware

- VRAM estimada para inferencia: con 124.979.328 parametros, en fp32 los pesos ocupan aproximadamente 500 MB; en fp16/bf16 unos 250 MB; en cuantizacion de 8 bits unos 125 MB y en 4 bits unos 62 MB (estimacion a partir del numero de parametros, no confirmada por el autor).
- GPU recomendadas: cualquier GPU consumer con al menos 2 GB de VRAM puede alojar los pesos en fp16; una RTX 3060, RTX 4060 o superior es suficiente. Para entrenamiento o ajuste fino se recomienda al menos 8-16 GB (RTX 3090, RTX 4090, A100).
- Cabe en GPU consumer: si, practicamente en cualquier GPU moderna con 4 GB o mas, dado el tamano reducido del modelo.
- Opciones de despliegue: el repositorio usa PyTorch y safetensors; no se documenta soporte para vLLM, llama.cpp, Ollama o TGI. La arquitectura H-Net con chunking dinamico probablemente requiere codigo personalizado del proyecto beetle-hnet (https://github.com/suchirsalhan/beetle-hnet) y no es compatible directamente con los runners estandar.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| beetle-hnet125m-monolingual-fineweb-2b-tur-a-s1 | 124.979.328 | 2.048 bytes (entrenamiento) | Apache 2.0 | Hugging Face (repo de investigacion) | Byte-level, H-Net, chunking dinamico |
| GPT-2 small | 124M | 1.024 tokens | MIT | Hugging Face, ampliamente soportado | Tokenizacion BPE, arquitectura transformer estandar |
| SmolLM-135M | 135M | 2.048 tokens | Apache 2.0 | Hugging Face, integrado en transformers | Transformer decoder, entrenado con datos multilingues |
| Pythia-160M | 160M | 2.048 tokens | Apache 2.0 | Hugging Face, EleutherAI | Transformer, con checkpoints intermedios publicados |

La comparativa se limita a tamano y licencia, ya que no hay datos de rendimiento publicados para el modelo beetle-hnet. Frente a GPT-2 small, SmolLM-135M y Pythia-160M, la diferencia principal es la tokenizacion byte-level y el chunking dinamico, que evitan el vocabulario fijo pero requieren infraestructura de inferencia especifica.

## Limitaciones y advertencias

- Modelo de investigacion sin evaluacion publicada: no hay resultados de MMLU, HumanEval, GSM8K ni otras tareas estandar, por lo que no se puede comparar su calidad con alternativas.
- Sin ajuste por instrucciones: la model card no menciona RLHF, DPO ni SFT, por lo que no se espera que siga instrucciones ni mantenga conversaciones de forma fiable.
- Riesgo de alucinacion: al ser un modelo base de 125M entrenado con unos 2.000 millones de bytes, la coherencia a largo plazo y la factualidad seran limitadas.
- Idiomas: aunque el entrenamiento declara 12 idiomas, el identificador lo etiqueta como monolingue turco y no se especifica la cobertura real ni el equilibrio del corpus.
- Contexto limitado: la ventana de entrenamiento es de 2.048 bytes, inferior en tokens efectivos a modelos con tokenizacion subword; el contexto de inferencia no esta documentado.
- Compatibilidad: la arquitectura H-Net con chunking dinamico no es estandar en transformers, vLLM ni llama.cpp; el despliegue requiere el codigo del proyecto beetle-hnet.
- Licencia Apache 2.0: permite uso comercial, pero al no haber evaluacion de calidad ni garantias, no se recomienda para produccion sin validacion previa.
- Repositorio pesado: 17,0 GB por la acumulacion de checkpoints; la descarga completa no es necesaria para inferencia, basta con una rama `step-N` o `main`.
- Pesos atados: `model.safetensors` almacena cada tensor atado una sola vez; cargar los pesos requiere aplicar el mapeo de `config.json["tied_weights"]`, lo que puede romper cargadores genericos.

## Enlaces

- Hugging Face: https://huggingface.co/AdaptiveChunking/beetle-hnet125m-monolingual-fineweb-2b-tur-a-s1
- Repositorio beetle-hnet: https://github.com/suchirsalhan/beetle-hnet
- FineWeb (dataset de entrenamiento): no disponible en la informacion proporcionada
- FLORES+ (sondas de frontera): no disponible en la informacion proporcionada
