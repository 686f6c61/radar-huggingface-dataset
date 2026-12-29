# EastonS/qwen3-1.7b-conlang-v3-GGUF

## Resumen

Qwen3-1.7B Conlang v3 GGUF es la version cuantizada en formato GGUF de EastonS/qwen3-1.7b-conlang-v3, un modelo especializado de 1.720.574.976 parametros derivado de Qwen3-1.7B y ajustado por EastonS para traducir lenguas construidas (conlangs) que el modelo no ha visto previamente, partiendo unicamente de una gramatica, un glosario y unos pocos ejemplos proporcionados en el propio prompt. La cuantizacion la publica el mismo autor (EastonS) para permitir ejecucion local con llama.cpp y Ollama en equipos de consumo.

El modelo resuelve un problema concreto de razonamiento simbolico y linguistica computacional: inducir reglas morfologicas y sintacticas de un idioma inventado a partir de su descripcion y aplicarlas a una oracion nueva. Segun la model card, sobre 480 puzzles nuevos el modelo completo acierta un 19,7 %, frente al 3,0 % de Qwen3-4B, mas del doble de tamano; en la evaluacion ampliada de 2.176 puzzles el Q8_0 alcanza un 22,4 % ± 1,8.

Es relevante para desarrolladores que necesiten un modelo pequeno (repo de 3,3 GB, ficheros Q8_0 de 1,8 GB y Q6_K de 1,4 GB) capaz de razonar paso a paso sobre reglas gramaticales, con licencia Apache 2.0 y compatibilidad directa con Ollama y llama-server.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only de la familia Qwen3 (derivada de Qwen3-1.7B) |
| Parametros totales | 1.720.574.976 |
| Parametros activos | No aplica (no es MoE; no disponible en la informacion) |
| Longitud de contexto | No disponible en la model card; el ejemplo de llama-server usa `-c 8192` |
| Tipos de cuantizacion | GGUF Q8_0 y Q6_K; el autor descarta Q4_K_M por perdida de precision (14,0 %) |
| Idiomas soportados | Ingles (`en` en metadatos); la tarea implica traduccion desde conlangs al ingles |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (safetensors bfloat16 en el modelo base) |

## Arquitectura y entrenamiento

La arquitectura corresponde a Qwen3-1.7B, un transformer decoder-only con atencion causal; los metadatos del Hub confirman 1.720.574.976 parametros en el checkpoint base. El modelo ha sido ajustado sobre el dataset EastonS/conlang-translation-puzzles, orientado a puzzles de traduccion de lenguas construidas y a razonamiento paso a paso. La model card indica que el modelo "traduce construyendo paso a paso" y que fue entrenado con un formato concreto de prompt (reglas, glosario, ejemplos, oracion a traducir y peticion final de respuesta entre etiquetas de tipo answer).

No se especifican en la informacion disponible el numero exacto de tokens de entrenamiento, la composicion completa del dataset, ni si se emplearon RLHF o DPO; el nombre del repositorio de codigo asociado (conlang-rl) sugiere entrenamiento con refuerzo, pero este dato no se detalla en la model card. La innovacion tecnica destacable no es arquitectonica sino de procedimiento: el autor evalua cada nivel de cuantizacion sobre el mismo conjunto de 2.176 puzzles y descarta deliberadamente Q4_K_M al detectar una caida de 7,7 puntos respecto al modelo sin cuantizar.

## Capacidades

- Generacion de texto y razonamiento paso a paso sobre reglas gramaticales explicitadas en el prompt.
- Traduccion desde una lengua construida no vista al ingles, aplicando morfologia (prefijos, sufijos, armonia/insercion de vocales) y sintaxis (orden de palabras, casos, marcas de tiempo, negacion, interrogacion, clausulas relativas).
- Seguimiento de formatos de salida estrictos: el autor recomienda pedir la respuesta final entre etiquetas de tipo answer y evalua coincidencia exacta con la referencia.
- Conversacion multiturno en el sentido de la etiqueta `conversational`, aunque el uso previsto es de un unico puzzle por prompt.
- No se documentan capacidades de vision, audio, tool calling ni function calling en la informacion disponible.

## Casos de uso

- Investigacion en linguistica computacional y adquisicion de lenguas artificiales: evaluar hasta que punto un modelo de 1.7B puede inducir gramaticas completas a partir de descripciones formales, comparando su tasa de acierto con modelos mayores sobre conjuntos como los 2.176 puzzles del autor.
- Generacion de ejercicios didacticos de linguistica: el modelo puede resolver y explicar paso a paso puzzles de traduccion de conlangs, util para crear baterias de problemas con solucion verificable en cursos de morfosintaxis.
- Herramientas de worldbuilding y desarrollo de idiomas ficticios: escritores y disenadores de juegos pueden darle una gramatica preliminar y un glosario y obtener traducciones provisionales para validar que las reglas propuestas son aplicables.
- Prototipado de asistentes para lenguas de bajos recursos: dado que el modelo aprende solo del prompt, sirve para experimentar con esquemas de traduccion sin datos paralelos masivos.
- Evaluacion local de modelos pequenos de razonamiento: con ficheros Q8_0 de 1,8 GB cabe en portatiles y permite reproducir los resultados del autor sin GPU dedicada, usando Ollama (`ollama run hf.co/EastonS/qwen3-1.7b-conlang-v3-GGUF:Q8_0`) o llama-server.
- Estudio del efecto de la cuantizacion en tareas de razonamiento simbolico: el autor documenta comparativas Q8_0, Q6_K y Q4_K_M con intervalos de confianza al 95 %, lo que permite medir la degradacion de precision por bits.
- Integracion en pipelines de validacion de prompts: como servidor llama.cpp local (`llama-server -c 8192 --temp 0.6 --top-p 0.95 --top-k 20 --min-p 0`), se puede usar para comprobar automaticamente si una gramatica nueva produce respuestas deterministas en un formato fijo.

## Benchmarks y rendimiento

Evaluacion sobre 2.176 puzzles nuevos (coincidencia exacta con la referencia; intervalos de confianza del 95 %):

| Variante | Tamano | Aciertos | Con gramatica dada | Diferencia vs modelo completo |
|---|---|---|---|---|
| Q8_0 | 1,8 GB | 22,4 % ± 1,8 | 42,2 % | +0,6 (−0,3 a +1,6) |
| Q6_K | 1,4 GB | 20,8 % ± 1,7 | 38,9 % | −1,0 (−2,0 a +0,0) |
| Modelo completo (bfloat16) | 3,4 GB | 21,7 % ± 1,6 | 40,8 % | referencia |
| Q4_K_M (descartado por el autor) | 1,1 GB | 14,0 % | No disponible | −7,7 |

Otras cifras reportadas en la model card:

| Evaluacion | Resultado |
|---|---|
| 480 puzzles nuevos, modelo completo | 19,7 % correcto |
| 480 puzzles nuevos, Qwen3-4B | 3,0 % correcto |
| Puzzle de ejemplo, 8 intentos | Q8_0: 8 aciertos; Q6_K: 8 aciertos |

Conviene senalar que los ficheros pequenos se evaluaron con 1 intento por puzzle y el modelo completo con 4, de modo que la comparacion entre variantes no es estrictamente homogenea en numero de intentos.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1,4 GB para Q6_K y 1,8 GB para Q8_0 en pesos; anadir el espacio de la ventana KV para el contexto (8.192 tokens en la configuracion de ejemplo). El autor indica que los ficheros son "lo bastante pequenos para un portatil".
- GPU recomendadas: no se especifican modelos concretos en la informacion disponible; por tamano cabe en cualquier GPU de consumo con al menos 2 a 4 GB de VRAM libre (por ejemplo, gamas GTX 1650/RTX 3050 en adelante), y tambien en CPU con llama.cpp.
- Cabe en GPU de consumo: si, en practicamente todas las GPU modernas con 4 GB o mas.
- Opciones de despliegue: Ollama (`ollama run hf.co/EastonS/qwen3-1.7b-conlang-v3-GGUF:Q8_0`) y llama.cpp (`llama-server -hf EastonS/qwen3-1.7b-conlang-v3-GGUF:Q8_0 -c 8192 --temp 0.6 --top-p 0.95 --top-k 20 --min-p 0`). No se documentan configuraciones para vLLM o TGI.
- Latencia y throughput: no disponibles en la informacion proporcionada.
- Recomendacion del autor: usar Q8_0 salvo que se necesite el fichero mas pequeno; evitar Q4_K_M y probar cualquier cuantizacion mas agresiva antes de usarla.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en la tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3-1.7B Conlang v3 GGUF (Q8_0) | 1.720.574.976 | No disponible (ejemplo con 8192) | 22,4 % ± 1,8 en 2.176 puzzles | Apache 2.0 | GGUF en Hugging Face, Ollama, llama.cpp |
| Qwen3-1.7B Conlang v3 (completo, bfloat16) | 1.720.574.976 | No disponible | 21,7 % ± 1,6 en 2.176 puzzles | Apache 2.0 | safetensors en Hugging Face |
| Qwen3-4B | No disponible en la informacion | No disponible | 3,0 % en 480 puzzles | No disponible en la informacion | No disponible en la informacion |
| Qwen3-1.7B sin ajuste | No disponible en la informacion | No disponible | No disponible en la informacion | No disponible en la informacion | No disponible en la informacion |

La comparacion directa disponible es con Qwen3-4B en el subconjunto de 480 puzzles, donde el modelo ajustado de 1,7B obtiene 19,7 % frente al 3,0 % del modelo mayor sin especializar.

## Limitaciones y advertencias

- El propio autor advierte de que "es un especialista y sigue equivocandose a menudo": incluso la mejor variante solo acierta en torno al 22 % de los puzzles, por lo que las respuestas deben verificarse.
- El modelo esta entrenado con un formato de prompt muy concreto (reglas, glosario, ejemplos, oracion y peticion final de una respuesta entre etiquetas); otros formatos pueden funcionar peor.
- La evaluacion exige coincidencia exacta con la referencia, de modo que pequenas variaciones de redaccion cuentan como fallo; las cifras no equivalen a una medida de calidad semantica.
- El modelo no esta pensado para chat general: el autor recomienda usar el Qwen3 original para conversacion.
- La cuantizacion Q4_K_M degrada gravemente el rendimiento (14,0 %, 7,7 puntos por debajo), por lo que no se recomienda sin validacion previa.
- El entrenamiento y la evaluacion se limitan al ingles como lengua de destino; no hay datos de rendimiento en castellano ni en otros idiomas.
- No se documentan sesgos especificos, pero al tratarse de un ajuste sobre un dataset sintetico de puzzles puede presentar sobreajuste al formato y a la distribucion de reglas del dataset EastonS/conlang-translation-puzzles.
- Licencia Apache 2.0: permite uso comercial, pero al ser un derivado de Qwen3 conviene revisar tambien los terminos del modelo base.
- Riesgo de alucinacion: en un 78 % aproximado de los puzzles la respuesta es incorrecta; en uso en produccion se requiere verificacion o un sistema de reserva.

## Enlaces

- Repositorio GGUF: https://huggingface.co/EastonS/qwen3-1.7b-conlang-v3-GGUF
- Modelo completo: https://huggingface.co/EastonS/qwen3-1.7b-conlang-v3
- Demo en vivo: https://huggingface.co/spaces/EastonS/read-an-invented-language
- Coleccion de modelos conlang: https://huggingface.co/collections/EastonS/conlang-small-models-that-read-invented-languages-6b32dbf20444e0ac9af36de8
- Codigo: https://github.com/EastonSell/conlang-rl
- Dataset: https://huggingface.co/datasets/EastonS/conlang-translation-puzzles
- Fichero Q8_0: https://huggingface.co/EastonS/qwen3-1.7b-conlang-v3-GGUF/blob/main/Qwen3-1.7B-Conlang-v3-Q8_0.gguf
- Fichero Q6_K: https://huggingface.co/EastonS/qwen3-1.7b-conlang-v3-GGUF/blob/main/Qwen3-1.7B-Conlang-v3-Q6_K.gguf
- Ollama: https://ollama.com
- llama.cpp: https://github.com/ggml-org/llama.cpp
