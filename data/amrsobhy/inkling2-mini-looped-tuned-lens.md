# amrsobhy/inkling2-mini-looped-tuned-lens

## Resumen

`amrsobhy/inkling2-mini-looped-tuned-lens` es un repositorio de pesos auxiliares —no un modelo de lenguaje completo— publicado por el usuario amrsobhy para la fase 2 de su Looped Lens Challenge. Se trata de un conjunto de lectores pequenos (redes lineales y de dos capas ocultas, junto con una compuerta lineal) que se aplican sobre las activaciones internas del modelo base `thinkingmachines/Inkling-2-Mini`, es decir, sobre el estado recurrente y los estados de bloque de cada visita del bucle.

El problema que resuelven estos pesos es la sonda interpretativa: intentan predecir, a partir de las representaciones ocultas del modelo base, dos fenomenos concretos —la palabra final probable de una estrofa rimada (`p2_wrd_v162`) y el resultado de una suma de un paso con operandos entre 0 y 999 (`p2_one_v166`)— para comprobar si el modelo planifica la rima o el calculo antes de emitir la respuesta. Es relevante ahora por su valor metodologico: el autor documenta honestamente que sus lectores de pareados rinden de forma equivalente a una tabla de frecuencias de rima, lo que pone en duda que se este leyendo un plan real, y aporta una linea base negativa util para la investigacion en interpretabilidad.

El repo ocupa 7,1 GB, se distribuye bajo licencia MIT y no declara pipeline ni idiomas soportados. No es un modelo desplegable para inferencia generativa: su uso requiere cargar el modelo base y ejecutar los lectores sobre sus activaciones.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Lectores auxiliares (red lineal con compuerta y red de dos capas ocultas; red de una capa oculta por visita) sobre activaciones de `thinkingmachines/Inkling-2-Mini`. El modelo base no se detalla en la informacion disponible |
| Parametros totales | No disponible (tamano del repo: 7,1 GB; los pesos incluyen los tensores de los lectores, sin recuento explicito) |
| Parametros activos | No disponible (no se indica que el modelo base sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (no se documentan variantes GGUF, AWQ, GPTQ ni FP8/FP16) |
| Idiomas soportados | No disponibles (el corpus de entrenamiento de los lectores incluye poemas en ingles de Gutenberg Poetry Corpus y Tatoeba, pero el campo de idiomas no esta declarado) |
| Licencia | MIT |
| Formato de pesos | No disponible (no se especifica si son safetensors, PyTorch .bin u otro) |

## Arquitectura y entrenamiento

Los pesos describen tres cabezas de lectura por cada visita del bucle del modelo base. La red `p2_wrd_v162` opera sobre una capa oculta del estado corriente y los estados de bloque para nombrar la palabra en la que es probable que termine la segunda linea de un pareado. Se entreno con aproximadamente 166.000 primeras lineas etiquetadas con las probabilidades de siguiente token que el propio Inkling 2 Mini asigna a las palabras que riman, 43.000 pareados escritos por humanos y 446 pareados de WorkspaceBench. Las lineas de entrada provienen del Gutenberg Poetry Corpus, de Tatoeba (CC BY 2.0) y de lineas generadas por Inkling 2 Mini; las rimas se derivaron del CMU Pronouncing Dictionary y las frecuencias de palabra de `wordfreq`.

La red `p2_one_v166` combina una compuerta lineal y una red de dos capas ocultas sobre el estado corriente y los estados de bloque para nombrar el resultado de una suma de un paso entre 0 y 999. Se entreno con 100.000 sumas generadas por codigo en formatos plano y de chat, manteniendo fuera de entrenamiento todas las parejas numericas de las sumas de test. Los negativos de la compuerta son sumas de varios pasos y texto ordinario, que incluyen algunos prompts publicos de WorkspaceBench. En 60 sumas held-out, en el marcador de respuesta, el voto de diez visitas acierta en 48 casos; si se le dan los readouts de otra suma, acierta en torno a 5.

## Capacidades

- Prediccion de la palabra final probable de una linea de pareado a partir de las activaciones internas del modelo base (lector `p2_wrd_v162`).
- Prediccion del resultado de una suma de un paso (0 a 999) a partir de las activaciones internas del modelo base (lector `p2_one_v166`).
- Evaluacion por visita del bucle: ambos lectores se aplican en cada visita del estado recurrente, lo que permite agregar votos entre visitas (el autor reporta un voto de diez visitas).
- Funcion de sonda interpretativa, no de generacion: el repositorio no documenta capacidades de generacion de texto, codigo, vision, audio ni tool calling por si mismo.
- Lectores adicionales de la fase 2 mencionados por el autor (`p2_verse_v104`, `p2_wrd_v162`) entrenados parcialmente con pareados de WorkspaceBench; `p2_wrd_v162` no se usa en las entradas enviadas por el autor.
- No se documenta soporte multilingue, modo thinking, ni function calling en los pesos publicados.

## Casos de uso

- Auditoria de planificacion en modelos recurrentes: cargar `thinkingmachines/Inkling-2-Mini` y ejecutar `p2_wrd_v162` sobre el estado corriente y los estados de bloque para comprobar si la palabra final de la segunda linea es linealmente separable antes de que la linea se genere.
- Investigacion en interpretabilidad con linea base negativa: reproducir la comparacion del autor entre la precision del lector y una tabla de la rima habitual por ultima palabra, para descartar lecturas que no superan un baseline de frecuencias.
- Validacion de circuitos aritmeticos de un paso: usar `p2_one_v166` con la compuerta lineal para medir si la suma se representa en el estado recurrente antes del marcador de respuesta, y contrastar con sumas de varios pasos como control negativo.
- Deteccion de contaminacion de benchmark: revisar que pareados de WorkspaceBench estan incluidos en `p2_verse_v104` y `p2_wrd_v162` para no reportar sus puntuaciones como test limpio.
- Diseno de nuevos lectores por visita: reutilizar la arquitectura de dos capas ocultas y la agregacion por voto de diez visitas como plantilla para sondear otras propiedades del estado recurrente.
- Reproduccion de experimentos de la fase 2: ejecutar los pesos con el modelo base para replicar las cifras reportadas (48/60 con voto de diez visitas frente a ~5/60 con readouts mezclados).
- Analisis de sensibilidad a la mezcla de datos: variar las proporciones de lineas humanas, generadas y de benchmark en el entrenamiento del lector de rimas para estudiar el efecto en la precision held-out.

## Benchmarks y rendimiento

| Tarea | Metrica | Resultado | Condicion |
|---|---|---|---|
| Suma de un paso (0-999) | Aciertos sobre 60 sumas held-out | 48/60 | Voto de diez visitas, en el marcador de respuesta |
| Suma de un paso (0-999) | Aciertos sobre 60 sumas held-out | ~5/60 | Con los readouts de otra suma (control) |
| Pareados (`p2_wrd_v162`) | Rendimiento comparado | Equivalente a una tabla de la rima habitual por ultima palabra | Lineas held-out; el autor lo describe como no evidencia de lectura de un plan |

No se han publicado resultados de benchmarks en la informacion disponible para MMLU, HumanEval, GSM8K u otras tareas estandar, ni comparativas con modelos de la misma categoria.

## Requisitos de hardware

- VRAM estimada: no disponible. El repo ocupa 7,1 GB, pero el autor no documenta el desglose entre pesos de los lectores y otros artefactos, ni el consumo del modelo base `thinkingmachines/Inkling-2-Mini`, que debe cargarse adicionalmente.
- GPU recomendadas: no disponibles. Al tratarse de lectores pequenos aplicados sobre activaciones, el cuello de botella previsible es la memoria del modelo base, no la de los lectores.
- Cabe en GPU de consumo: no disponible; depende del modelo base y de la precision de carga, que no se especifica.
- Opciones de despliegue: no disponibles (no se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI). El uso descrito implica ejecutar el modelo base con acceso a las activaciones por visita del bucle.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| amrsobhy/inkling2-mini-looped-tuned-lens | No disponible (repo 7,1 GB) | No disponible | Sumas 0-999: 48/60 con voto de diez visitas; pareados equivalentes a tabla de rimas | MIT | Hugging Face (0 descargas, 0 likes) |
| thinkingmachines/Inkling-2-Mini | No disponible | No disponible | No disponible | No disponible | Modelo base sobre el que se aplican los lectores |
| No disponible | No disponible | No disponible | No disponible | No disponible | No disponible |

No se conocen en la informacion disponible otros repositorios de lectores o sondas comparables; el autor menciona el Looped Lens Challenge (fase 2) como marco, sin listar modelos rivales.

## Limitaciones y advertencias

- No es un modelo de proposito general: son pesos de sondas y no deben presentarse como un LLM funcional para tareas de generacion.
- El lector de pareados `p2_wrd_v162` rinde como una tabla de frecuencias de rima, segun el propio autor, por lo que no evidencia planificacion.
- Contaminacion de benchmark: `p2_verse_v104` y `p2_wrd_v162` se entrenaron parcialmente con pareados de WorkspaceBench, cuyos autores piden que no se usen para entrenamiento; las puntuaciones en esos pareados no son un test limpio.
- Los negativos de la compuerta de `p2_one_v166` incluyen prompts publicos de WorkspaceBench, lo que puede afectar la interpretacion en ese dominio.
- `p2_wrd_v162` no se usa en las entradas enviadas por el autor, pero si se publica en el repo y puede confundir a quien lo evalue como componente de la solucion final.
- La licencia MIT de los pesos no cubre el modelo base ni los corpus de terceros; deben revisarse las condiciones de `thinkingmachines/Inkling-2-Mini`, Tatoeba (CC BY 2.0) y de WorkspaceBench.
- Campos sin declarar (idiomas, arquitectura del base, cuantizacion, formato de pesos) limitan la reproducibilidad directa.
- La muestra de evaluacion de sumas es muy pequena (60 casos held-out), con una caida de ~48/60 a ~5/60 en el control; las cifras deben tratarse como indicativas.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/amrsobhy/inkling2-mini-looped-tuned-lens
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Gutenberg Poetry Corpus: https://github.com/aparrish/gutenberg-poetry-corpus
- Tatoeba (CC BY 2.0): https://tatoeba.org
- wordfreq: https://github.com/rspeer/wordfreq
- CMU Pronouncing Dictionary: no disponible (sin enlace en la model card)
- Paper, blog, repositorio de codigo o demo del Looped Lens Challenge: no disponibles
