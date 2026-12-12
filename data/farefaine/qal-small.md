# farefaine/qal-small

## Resumen

Qal small es un modelo de lenguaje de tipo GPT entrenado desde cero para tigriña (ti), una lengua semítica etíope de bajos recursos. Lo desarrolla el autor independiente farefaine dentro de la serie *Building Qal*, que entrena cinco tamanos con el mismo corpus, tokenizador y receta para permitir comparaciones controladas. Esta es la variante pequena, con 13,4 millones de parametros, 4 capas y una ventana de contexto de solo 128 tokens.

El modelo resuelve un problema concreto: la practicamente nula oferta de modelos de lenguaje abiertos especializados en tigriña. Frente a los modelos multilingues generalistas, que dedican una fraccion minima de su capacidad a esta lengua, Qal small concentra toda su capacidad en un corpus de aproximadamente 79 millones de tokens de texto noticioso y academico en tigriña, con un vocabulario BPE de 8.192 tokens adaptado al alfabeto ge'ez.

Es relevante ahora como pieza de investigacion reproducible y como base para experimentacion en procesamiento de lengua tigriña: es pequeno (0,1 GB de pesos), entrenable en una sola GPU y publica su receta completa. No obstante, sus dimensiones lo sitúan como modelo de investigacion, no como asistente listo para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only estilo GPT |
| Parametros totales | 13.434.624 (segun model card); 13.500.160 en safetensors |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 128 tokens |
| Tipos de cuantizacion | no disponible (pesos en BF16; sin GGUF publicados) |
| Idiomas soportados | tigriña (ti) |
| Licencia | CC BY-SA 4.0 |
| Formato de pesos | safetensors, PyTorch (libreria pytorch) |

Otros datos de arquitectura: 4 capas, 6 cabezas de atencion, dimension de embedding 384, vocabulario de 8.192 tokens (BPE) y embeddings posicionales absolutos aprendidos.

## Arquitectura y entrenamiento

Se trata de un transformer decoder-only clasico con atencion causal, embeddings posicionales absolutos aprendidos y tokenizador BPE de 8.192 unidades. No incorpora innovaciones como atencion lineal, decodificacion especulativa ni mezcla de expertos; el interes esta en la receta de entrenamiento reproducible y en la adaptacion del vocabulario al tigriña.

El entrenamiento uso una version limpiada del dataset `farefaine/tigrinya-pretraining`, con unos 79 millones de tokens por epoca, durante 30 epocas (96.420 pasos). El batch fue de 192 secuencias de 128 tokens, con AdamW (betas 0,9 y 0,99), weight decay 0,1, dropout 0,1, precision mixta BF16 en una sola GPU y un schedule warmup-stable-decay con pico de learning rate 0,003 mantenido durante el 80% del entrenamiento. No se menciona RLHF ni DPO; es un modelo puramente preentrenado. Las fuentes de datos citadas son TLMD (Gaim, Yang y Park, 2021), el Tigrinya NLP Corpus de la SeReT Foundation y TiQuAD (Gaim, Yang, Park y Park, 2023).

## Capacidades

- Generacion de texto autoregresiva en tigriña, con calidad de fluidez limitada por el tamano y el corpus.
- Continuacion de texto y modelado de lenguaje: es su funcion principal, no la instruccion.
- No dispone de ajuste por instrucciones: no responde de forma fiable a comandos directos.
- Sin soporte de tool calling ni function calling.
- Sin capacidades de agente ni razonamiento multi-paso.
- Sin modo de razonamiento explicito (thinking mode).
- Sin vision ni audio.
- Monolingue en la practica: solo tigriña, con vocabulario BPE especializado.

## Casos de uso

- Investigacion en lenguas de bajos recursos: servir como linea base reproducible (13,4 M de parametros) para comparar tecnicas de tokenizacion, curricula o aumentos de datos en tigriña, gracias a que la serie Qal entrena cinco tamanos con la misma receta.
- Generacion de texto sintetico y aumento de datos: producir continuaciones de texto en tigriña para ampliar corpus de entrenamiento de modelos mayores, aceptando la necesidad de filtrado por calidad.
- Experimentos de destilacion o inicializacion: usar sus pesos como punto de partida para ajuste fino supervisado en tareas concretas (clasificacion de noticias, etiquetado), dado su tamano manejable.
- Evaluacion de modelos de lenguaje en tigriña: medir perplejidad (32,9 en test) como referencia frente a modelos multilingues generalistas en esta lengua.
- Docencia y divulgacion: ejemplo didactico completo de entrenamiento de un GPT desde cero, con codigo publico, dataset y pesos, apto para cursos de NLP.
- Prototipado de bajo coste en entornos sin GPU dedicada: inferencia en CPU o GPU consumer por su reducido tamano (0,1 GB) y ventana de 128 tokens, adecuado para demos de continuacion de texto.

## Benchmarks y rendimiento

Los unicos datos publicados son de perdida y perplejidad sobre el corpus de tigriña:

| Split | Loss | Perplexity |
|---|---|---|
| Validacion | 3,481 | 32,5 |
| Test | 3,492 | 32,9 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K ni equivalentes en tigriña) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en BF16 (13,4 M de parametros); cabe holgadamente en cualquier GPU consumer y en CPU.
- GPU recomendadas: cualquiera; no requiere A100 ni H100. Una RTX 4090 o incluso una GPU integrada es suficiente.
- Cabe en GPU consumer: si, en todas las gamas actuales; tambien en CPU.
- Opciones de despliegue: el autor solo documenta inferencia con PyTorch y el codigo del repositorio `farefaine/qal` (clase `GPT.from_pretrained`). No hay soporte oficial para vLLM, llama.cpp, Ollama ni TGI, ni pesos GGUF publicados.
- Latencia y throughput: no disponibles en la informacion proporcionada; el cuello de botella practico es la generacion token a token en Python puro.

## Comparativa con modelos similares

No se dispone de datos de benchmarks comparables en tigriña en la informacion proporcionada. Como referencia estructural, se compara con otras familias de modelos pequenos y multilingues:

| Modelo | Parametros | Contexto | Idiomas | Licencia | Notas |
|---|---|---|---|---|---|
| Qal small | 13,4 M | 128 | tigriña | CC BY-SA 4.0 | Entrenado desde cero para tigriña |
| GPT-2 small | 124 M | 1.024 | ingles | MIT | Referencia de arquitectura GPT; no cubre tigriña |
| Modelos multilingues tipo mT5-small | ~300 M | 512 | ~100 | Apache 2.0 | Cobertura de tigriña marginal |
| Qal (otros tamanos de la serie) | no disponible | no disponible | tigriña | CC BY-SA 4.0 | Misma receta y datos; comparacion directa prevista por el autor |

Los datos de GPT-2 small y mT5-small son de conocimiento general y no proceden de la informacion proporcionada; no se dispone de comparaciones de rendimiento en tigriña.

## Limitaciones y advertencias

- Modelo entrenado sobre unos 79 millones de tokens de texto mayoritariamente noticioso: produce tigriña con apariencia fluida pero no es fiable para hechos.
- No ha sido ajustado por instrucciones; no debe usarse como asistente conversacional sin ajuste fino previo.
- Ventana de contexto muy corta (128 tokens), lo que limita tareas de documento largo o conversaciones multi-turno.
- Hereda los sesgos de sus fuentes (prensa y corpus academicos), sin filtrado documentado.
- Riesgo alto de alucinacion en cualquier tarea factual.
- Licencia CC BY-SA 4.0: permite uso comercial con atribucion y obliga a compartir las obras derivadas bajo la misma licencia (copyleft), lo que puede ser incompatible con productos propietarios.
- Vocabulario BPE de 8.192 tokens muy especializado: no apto para mezclar texto en otros idiomas.
- Sin soporte oficial de runtimes de inferencia optimizados ni pesos cuantizados publicados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/farefaine/qal-small
- Codigo del proyecto: https://github.com/farefaine/qal
- Serie de blogs *Building Qal*: https://fanus.dev/blogs
- Dataset de preentrenamiento: https://huggingface.co/datasets/farefaine/tigrinya-pretraining
- TLMD (Gaim, Yang y Park, 2021): https://zenodo.org/records/5139094
- Tigrinya NLP Corpus (SeReT Foundation): https://github.com/TigrinyaNLP/corpus
- TiQuAD (Gaim, Yang, Park y Park, 2023): https://github.com/fgaim/TiQuAD
