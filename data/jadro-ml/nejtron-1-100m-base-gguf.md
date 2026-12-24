# Jadro-ML/Nejtron-1-100M-Base-GGUF

## Resumen

Nejtron-1-100M-Base-GGUF es la distribucion en formato GGUF del modelo base Nejtron-1-100M-Base, desarrollado desde cero por Jadro-ML. Se trata de un modelo de lenguaje pequeno (105,4 millones de parametros) entrenado sobre TinyStories, un corpus de cuentos infantiles sencillos en ingles. El modelo es de tipo base: dado el inicio de una historia, continua escribiendo; no mantiene conversaciones ni sigue instrucciones.

Su relevancia practica reside en el despliegue: al estar cuantizado en GGUF, puede ejecutarse en llama.cpp y en las aplicaciones construidas sobre el (LM Studio, Ollama, y un chat en navegador en chat.jadroml.com que ejecuta el archivo Q4_K_M). El repositorio incluye practicamente todas las cuantizaciones que ofrece llama.cpp, desde F16 (211,1 MB) hasta 1 bit (19,4 MB), lo que permite seleccionar el compromiso entre calidad y huella en memoria. La licencia Apache 2.0 facilita su uso comercial y su integracion en proyectos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (detalles de capas y atencion: no disponibles) |
| Parametros totales | 105.404.160 (105,4 M) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | F16, Q8_0, Q6_K, Q5_K_M, Q5_K_S, Q5_1, Q5_0, Q4_K_M, Q4_K_S, Q4_1, Q4_0, IQ4_NL, IQ4_XS, Q3_K_L, Q3_K_M, Q3_K_S, IQ3_M, IQ3_S, IQ3_XS, IQ3_XXS, Q2_K, Q2_K_S, Q2_0, IQ2_M, IQ2_S, IQ2_XS, IQ2_XXS, IQ1_M, IQ1_S, Q1_0 |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp); modelo base en otro formato no disponible |

## Arquitectura y entrenamiento

No se dispone en la informacion proporcionada de detalles sobre el numero de capas, cabezas de atencion, dimensiones ocultas ni sobre la composicion exacta del dataset de entrenamiento. La model card indica que el modelo fue entrenado desde cero por Jadro-ML sobre TinyStories, un dataset de cuentos infantiles simples en ingles, con un proceso de aprendizaje autorregresivo estandar (predecir el siguiente token). No se menciona uso de RLHF, DPO ni tecnicas de alineacion; al ser un modelo base, no esta ajustado para instrucciones.

La distribucion GGUF conserva la tabla de tokens a mayor precision que el resto de pesos. En un modelo de este tamano, dicha tabla representa una porcion significativa del total, por lo que los bits por peso efectivos son superiores a los que sugiere el nombre de cada cuantizacion. Las cuantizaciones distintas de F16 y Q8_0 se generaron con una matriz de importancia calculada sobre texto de entrenamiento de TinyStories. Los archivos terminan la historia en `<|endoftext|>` y no anteponen un token de inicio de secuencia al prompt, replicando el formato de entrenamiento.

## Capacidades

- Generacion de texto en ingles en formato de cuento infantil sencillo: dado un inicio de historia, continua de forma coherente y gramatical.
- Finalizacion controlada: los archivos GGUF detienen la generacion en el token de fin de historia.
- No dispone de modo chat ni de seguimiento de instrucciones (es un modelo base).
- No tiene soporte documentado de tool calling, function calling ni agentes.
- No dispone de capacidades de vision, audio ni modo de razonamiento extendido.
- Capacidades multilingues limitadas al ingles.

## Casos de uso

- Generacion de cuentos infantiles en ingles: se introduce un prompt inicial y el modelo completa la narracion; es adecuado porque fue entrenado especificamente con TinyStories.
- Prototipado de pipelines de generacion de texto: permite probar integraciones con llama.cpp, LM Studio u Ollama con un modelo de menos de 100 MB en cuantizacion 4 bits.
- Experimentacion educativa sobre LLM: su tamano reducido y la disponibilidad de todas las cuantizaciones permiten estudiar el efecto de la precision en la calidad de la salida.
- Evaluacion comparativa de cuantizaciones: el repositorio ofrece desde F16 hasta 1 bit, util para medir degradacion de calidad entre formatos.
- Ejecucion en navegador: el chat en chat.jadroml.com ejecuta el archivo Q4_K_M en el cliente, lo que sirve como demostracion de inferencia local sin instalacion.
- Pruebas de despliegue en hardware muy restringido: con archivos desde 19,4 MB (Q1_0) hasta 211,1 MB (F16), cabe en entornos con memoria muy limitada.
- Generacion de datos sinteticos de texto simple: util para crear corpus de historias cortas en ingles para tareas auxiliares.

## Benchmarks y rendimiento

No se han publicado resultados numericos de benchmarks en la informacion disponible. La model cardincluye graficas (loss de validacion, calidad de historias, HellaSwag, ARC-Easy, PIQA, BLiMP, LAMBADA, comparativa de chat frente a SmolLM2-135M y TinyLlama-1.1B) sin valores numericos en el texto. Segun esas graficas, el modelo escribe historias simples de calidad comparable a otros modelos entrenados en historias y mejor que GPT-2, pero en benchmarks estandar de conocimiento del mundo puntua cerca del azar; en chat queda por detras de SmolLM2-135M y TinyLlama-1.1B con un margen de 12 a 16 puntos.

## Requisitos de hardware

- VRAM estimada: entre 19,4 MB (Q1_0) y 211,1 MB (F16) solo para los pesos; con el contexto y el estado de KV, el consumo total es inferior a 1 GB en la mayoria de configuraciones.
- GPU recomendadas: cualquier GPU consumer, integrada o incluso CPU; no requiere aceleradores de gama alta.
- Cabe en GPU consumer: si, en cualquier GPU con al menos 1 GB de memoria disponible.
- Opciones de despliegue: llama.cpp, LM Studio, Ollama y cualquier aplicacion basada en llama.cpp; ejecucion en navegador mediante chat.jadroml.com.
- Latencia y throughput: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Entrenamiento | Licencia | Formato |
|---|---|---|---|---|---|
| Nejtron-1-100M-Base-GGUF | 105,4 M | No disponible | TinyStories | Apache 2.0 | GGUF |
| GPT-2 | No disponible | No disponible | No disponible | No disponible | No disponible |
| SmolLM2-135M | No disponible | No disponible | No disponible | No disponible | No disponible |
| TinyLlama-1.1B | 1,1 B | No disponible | No disponible | No disponible | No disponible |

La model card menciona comparaciones cualitativas con GPT-2, SmolLM2-135M y TinyLlama-1.1B (historias y chat), pero los datos comparativos detallados no estan disponibles en la informacion proporcionada.

## Limitaciones y advertencias

- Es un modelo base: no sigue instrucciones ni mantiene conversaciones; usarlo como chatbot produce resultados pobres.
- Entrenado exclusivamente en cuentos infantiles en ingles: su conocimiento del mundo real es practicamente nulo y puntua cerca del azar en benchmarks estandar.
- Solo soporta ingles.
- Riesgo de repeticiones y degeneracion en cuantizaciones extremas: la propia model card indica que Q1_0 esta roto (repite una palabra).
- Las cuantizaciones por debajo de IQ1_S degradan la calidad aunque mantengan texto legible.
- No se dispone de informacion sobre sesgos, ventana de contexto exacta ni evaluaciones de seguridad.
- La licencia Apache 2.0 permite uso comercial, pero el corpus de entrenamiento (TinyStories) tiene sus propias condiciones que conviene revisar.

## Enlaces

- Hugging Face: https://huggingface.co/Jadro-ML/Nejtron-1-100M-Base-GGUF
- Modelo base: https://huggingface.co/Jadro-ML/Nejtron-1-100M-Base
- Dataset TinyStories: https://huggingface.co/datasets/roneneldan/TinyStories
- Demo en navegador: https://chat.jadroml.com
- Paper de referencia (arxiv:2305.07759): https://arxiv.org/abs/2305.07759
