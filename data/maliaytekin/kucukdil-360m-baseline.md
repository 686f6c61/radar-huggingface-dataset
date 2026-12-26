# mAliAytekin/kucukdil-360m-baseline

## Resumen

kucukdil-360m-baseline es un modelo de lenguaje de tipo base derivado de SmolLM2-360M (360 millones de parametros) al que se ha aplicado un preentrenamiento continuado sobre texto en turco conservando el tokenizador original. Lo desarrolla el usuario de Hugging Face mAliAytekin y sirve como linea base dentro del articulo *Borrowing a Turkish model's vocabulary: tokenizer and embedding transfer to SmolLM2-360M*, en el que se compara con una variante entrenada con el mismo presupuesto pero tras sustituir el tokenizador.

El modelo resuelve un problema concreto de investigacion: medir cuanto se gana (o se pierde) en turco al adaptar un modelo pequeno multilingue sin cambiar su vocabulario, frente a la alternativa de transferir el tokenizador y los embeddings de un modelo turco. Con 361,8 millones de parametros, una ventana de contexto que no se documenta en la informacion disponible y un coste de entrenamiento de 83 minutos en una sola A100 de 80 GB, es una pieza util para estudiar eficiencia de tokenizacion y degradacion de capacidades en modelos pequenos.

Es relevante ahora porque el ajuste de vocabularios es una de las vias mas baratas para llevar modelos reducidos a idiomas infrarrepresentados, y este checkpoint publica una bateria de evaluacion en turco (BPB, TurBLiMP, HellaSwag-TR, ARC-TR, PIQA-TR, Belebele-TR) que permite cuantificar el intercambio entre rendimiento en turco y mantenimiento del ingles. No es un modelo de instrucciones ni de chat.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only tipo Llama (heredada de SmolLM2-360M) |
| Parametros totales | 361.821.120 |
| Parametros activos | no disponible (modelo denso) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (formato original en safetensors; no se documentan variantes cuantizadas) |
| Idiomas soportados | turco (tr) e ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria transformers; tamano del repo 1,4 GB) |

## Arquitectura y entrenamiento

La arquitectura es la de SmolLM2-360M sin modificaciones: un transformer decoder-only denso con 361.821.120 parametros, preentrenado en ingles como base. El tokenizador y la matriz de embeddings se mantienen tal cual venian del modelo original; con ese vocabulario, el turco consume 3,80 tokens por palabra. El unico cambio respecto al tokenizador original es que el de este checkpoint antepone el token `<|endoftext|>` (id 0) al inicio de cada entrada, al ser el separador de documento usado durante el entrenamiento y en la evaluacion del articulo.

El preentrenamiento continuado uso 500 MB de turco de FineWeb-2 (239,5 millones de tokens) con un 10 % de relleno (replay) de ingles de FineWeb-Edu para contener el olvido. Se ejecutaron 7309 pasos de 32 secuencias de 1024 tokens con AdamW, learning rate pico de 2×10⁻⁴ para el cuerpo y 1×10⁻³ para los embeddings, un 3 % de warm-up y decaimiento coseno. La ejecucion completa duro 83 minutos en una A100 de 80 GB. No se documenta RLHF, DPO ni ninguna tecnica de alineacion: es un modelo base puro.

## Capacidades

- Generacion de texto autoregresiva en turco e ingles, con calidad limitada por el tamano y el breve entrenamiento.
- Modelado de lenguaje y puntuacion de secuencias: permite calcular log-probabilidades y bits por byte (BPB) sobre texto de evaluacion, que es el uso previsto en el articulo.
- Capacidad de continuar texto en tareas de tipo cloze y multiple-choice mediante log-verosimilitud normalizada (acc_norm), tal como se ha evaluado en TurBLiMP, HellaSwag-TR, ARC-TR, PIQA-TR y Belebele-TR.
- Tokenizacion y generacion en turco mejorada frente a SmolLM2-360M original tras el preentrenamiento continuado (BPB en turco de 1,774 a 1,082).
- No dispone de tool calling, function calling, modo de razonamiento ni capacidades de vision o audio.
- No esta ajustado a instrucciones; no es apto para conversacion sin un posterior fine-tuning.

## Casos de uso

- Linea base de investigacion en tokenizacion: se usa para medir el efecto de adaptar un modelo pequeno al turco sin cambiar el vocabulario, comparando directamente sus resultados con la variante de transferencia de tokenizador en el mismo conjunto de evaluacion.
- Evaluacion de modelos de lenguaje en turco: sus log-probabilidades permiten calcular BPB en texto web retenido y acc_norm en pruebas de multiple-choice, actuando como referencia reproducible (seed 0) en articulos y experimentos.
- Punto de partida para ajuste supervisado (SFT) en turco: al ser un checkpoint base con licencia Apache 2.0, puede servir de inicializacion para tareas posteriores de generacion o clasificacion en turco cuando no se requiere el modelo completo.
- Docencia y experimentacion con recursos limitados: con 361,8 millones de parametros y 83 minutos de entrenamiento en una A100, es un caso realista para explicar preentrenamiento continuado, replay de datos y evaluacion por log-verosimilitud.
- Ablaciones sobre mezcla de datos: el esquema de 10 % de ingles FineWeb-Edu como replay permite estudiar el equilibrio entre mejora en turco y perdida en ingles en modelos pequenos.
- Prototipado de tokenizacion y analisis de coste en tokens: sirve para cuantificar cuantos tokens consume el turco con un tokenizador disenado para ingles (3,80 tokens por palabra) frente a alternativas con vocabulario turco.

## Benchmarks y rendimiento

Todas las puntuaciones son de log-probabilidades del modelo; las tareas de multiple-choice usan acc_norm (log-verosimilitud dividida por la longitud de la respuesta en bytes). BPB son bits por byte UTF-8 en texto web retenido (menor es mejor). Resultados del checkpoint con seed 0.

| Modelo | BPB TR ↓ | TurBLiMP | HellaSwag-TR | ARC-TR | PIQA-TR | Belebele-TR | BPB EN ↓ | ARC-EN | PIQA-EN | Belebele-EN |
|---|---|---|---|---|---|---|---|---|---|---|
| SmolLM2-360M (original) | 1,774 | 0,525 | 0,338 | 0,255 | 0,506 | 0,311 | **0,778** | **0,369** | **0,725** | **0,400** |
| Este modelo | 1,082 | 0,872 | 0,407 | 0,230 | 0,554 | 0,296 | 1,051 | 0,305 | 0,639 | 0,324 |
| Modelo con transferencia de tokenizador | **1,015** | **0,889** | **0,470** | **0,293** | **0,587** | **0,326** | 0,924 | 0,329 | 0,669 | 0,349 |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada; con 361,8 millones de parametros en float32 el repo ocupa 1,4 GB, por lo que la inferencia cabe con holgura en memoria de GPU de consumo.
- GPU recomendadas: no se documentan requisitos de inferencia; el entrenamiento se realizo en una A100 de 80 GB durante 83 minutos.
- Cabe en GPU de consumo: no disponible (no se especifica hardware probado); por tamano de pesos, es compatible con tarjetas de gama media y baja con memoria suficiente.
- Opciones de despliegue: transformers (biblioteca declarada); los tags del Hub incluyen text-generation-inference y endpoints_compatible. No se documenta soporte verificado de vLLM, llama.cpp u Ollama.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Turco (BPB ↓ / TurBLiMP) | Ingles (BPB ↓ / Belebele-EN) | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| kucukdil-360m-baseline | 361,8 M | no disponible | 1,082 / 0,872 | 1,051 / 0,324 | Apache 2.0 | Hugging Face |
| kucukdil-360m (transferencia de tokenizador) | no disponible (misma base) | no disponible | 1,015 / 0,889 | 0,924 / 0,349 | no disponible | Hugging Face |
| SmolLM2-360M (original) | 361,8 M (misma base) | no disponible | 1,774 / 0,525 | 0,778 / 0,400 | no disponible | Hugging Face |

## Limitaciones y advertencias

- Modelo pequeno y entrenado brevemente (239,5 millones de tokens de turco, 83 minutos en una A100): el texto generado suele ser repetitivo o incorrecto.
- El ingles empeora de forma notable tras el entrenamiento en turco: BPB en ingles sube de 0,778 a 1,051 y ARC-EN, PIQA-EN y Belebele-EN caen respecto al original, con una perdida mayor que en el modelo con transferencia de tokenizador.
- Varios benchmarks en turco son traducciones (HellaSwag-TR, ARC-TR, PIQA-TR); ARC-TR (0,230) y Belebele-TR (0,296) quedan cerca del azar (0,25), por lo que no deben interpretarse como capacidad solida.
- No esta ajustado a instrucciones ni pensado para chat; usarlo como asistente conversacional dara resultados pobres.
- El tokenizador antepone `<|endoftext|>` (id 0) al inicio de cada entrada; si se integra con pipelines que no esperan ese token inicial, el comportamiento puede diferir.
- La puntuacion publicada corresponde a un unico seed (seed 0); el articulo reporta medias sobre tres seeds, de modo que las diferencias pequenas frente al modelo de transferencia de tokenizador pueden no ser significativas.
- Los resultados en turco se obtienen con el tokenizador original disenado para ingles (3,80 tokens por palabra), lo que penaliza el coste y la calidad frente a vocabularios especificos de turco.
- Licencia Apache 2.0: permite uso comercial con atribucion y cumplimiento de los terminos de la licencia; el modelo base SmolLM2-360M tiene su propia licencia que conviene revisar.
- Riesgo de alucinacion: al ser un modelo base pequeno sin alineacion, puede producir continuaciones factualmente incorrectas; no debe usarse para tareas que requieran fiabilidad factual sin validacion.
- Longitud de contexto no documentada: no conviene asumir ventanas largas en produccion sin verificar la configuracion del modelo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mAliAytekin/kucukdil-360m-baseline
- Variante con transferencia de tokenizador: https://huggingface.co/mAliAytekin/kucukdil-360m
- Repositorio de codigo, splits de datos y resultados: https://github.com/mAliAytekin/kucukdil-360m
- Articulo: pendiente de publicacion en arXiv (sin enlace disponible en la informacion proporcionada)
- Modelo base: https://huggingface.co/HuggingFaceTB/SmolLM2-360M
