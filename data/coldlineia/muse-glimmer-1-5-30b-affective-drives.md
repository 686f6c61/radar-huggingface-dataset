# ColdLineIA/Muse-Glimmer-1.5-30B-affective-drives

## Resumen

Muse-Glimmer-1.5-30B-affective-drives es un conjunto de seis vectores de control (activation steering / representation engineering) publicados en formato GGUF por ColdLineIA sobre el modelo base meta-models/Muse-Glimmer-1.5-30B, de 30.000 millones de parámetros nominales. Los vectores se nombran según los sistemas afectivos primarios de Jaak Panksepp (SEEKING, CARE, PLAY, PANIC, RAGE y FEAR) y se inyectan en las activaciones internas del modelo en las capas 13 a 39 de las 52 totales, sin que el prompt contenga ninguna instrucción emocional.

El artefacto no es un modelo nuevo, sino un adaptador de comportamiento que se aplica en tiempo de inferencia con `llama-server` y un único parámetro de escala (por defecto 1.0, temperatura 0). La versión 0.2 introduce un vector `care` reescrito, las primeras mediciones sistemáticas en inglés y una comprobación de que la inyección no degrada el razonamiento aritmético ni factual básico.

Es relevante para el área de affective computing y para desarrolladores que quieran modificar el tono y la iniciativa conversacional de un modelo local sin reentrenamiento ni prompt engineering. La licencia es Apache-2.0, los idiomas declarados son inglés y español, y el autor califica explícitamente el proyecto como experimental: uno de los seis vectores (`fear`) no alcanza los criterios de distinción que el propio autor fijó, y `care` sigue por debajo de su umbral de seguridad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (modelo base Muse-Glimmer-1.5-30B, 52 capas); los vectores se aplican en las capas 13 a 39 |
| Parametros totales | 30B (según el nombre del repositorio; el recuento de parámetros no está verificado en Hugging Face) |
| Parametros activos | No disponible (no se declara que el modelo base sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GGUF (niveles de cuantización concretos no indicados en la información disponible) |
| Idiomas soportados | Inglés y español |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF, librería llama.cpp |

## Arquitectura y entrenamiento

El modelo base es un transformer de 52 capas y 30.000 millones de parámetros nominales, del que la ficha no detalla datos de entrenamiento, composición del dataset ni uso de RLHF o DPO. El componente publicado aquí es un conjunto de *steering vectors* / *control vectors*: seis archivos GGUF que se suman a las activaciones internas de las capas 13 a 39 con un factor de escala. No hay entrenamiento supervisado clásico de fine-tuning; la técnica pertenece a la ingeniería de representaciones, donde se identifica una dirección en el espacio de activaciones asociada a un comportamiento y se añade en la pasada de inferencia.

La versión 0.2 mantiene dos de los cambios relevantes: un `care` nuevo, porque el de la versión 0.1 producía respuestas excesivamente complacientes (en un caso, ante una persona con diabetes tipo 1 que se saltaba la cena, respondió con un «plan acogedor»), y la congelación del resto: los otros cinco archivos son idénticos byte a byte a los de la v0.1, disponible bajo la etiqueta `v0.1`. El autor no publica tamaño de los archivos, número de tokens de entrenamiento ni metodología de extracción de los vectores.

La evaluación incluida en la model card compara respuestas con vector, sin vector y con un vector aleatorio de la misma intensidad, a temperatura 0 y con el mismo mensaje de sistema. Destaca que con un vector aleatorio el modelo se comporta igual que el modelo base, lo que sirve como control negativo del método.

## Capacidades

- Generación de texto en inglés y español con estado emocional funcional inducido por vector (SEEKING, CARE, PLAY, PANIC, RAGE, FEAR).
- Modificación de la iniciativa conversacional: `seeking` incrementa las preguntas por respuesta (media de 1,83 preguntas por respuesta frente a 0,50 sin vector), mientras que `rage` las reduce.
- Cambio de la percepción selectiva: en el ejemplo publicado, el modelo con `care` responde «It has.» a «It has started to rain.», procesando el enunciado como hecho y no como apertura de conversación.
- Uso de memoria y herramientas en conversaciones largas: en dos conversaciones de 20 turnos por vector en español, el modelo usó la herramienta de memoria en 69 de 70 ocasiones.
- Razonamiento básico conservado con los vectores activados a escala 1.0: 39 a 40 aciertos sobre 40 en aritmética, datos y puzles lógicos pequeños.
- Compatible con `llama-server` estándar sin modificación del código; control de intensidad mediante el parámetro de escala.
- No se documentan capacidades de visión, audio, tool calling arbitrario ni *thinking mode*.

## Casos de uso

- Diseño de personajes conversacionales con estado emocional persistente: aplicar `play` o `care` como capa de comportamiento sobre el modelo base permite que el tono emerja de las activaciones y no de instrucciones en el prompt, evitando que el usuario pueda anular la personalidad reescribiendo el mensaje de sistema.
- Investigación en affective computing y representaciones internas: los seis vectores, con su evaluación ciega por pares (vector frente a vector aleatorio frente a sin vector), sirven como material reutilizable para estudiar cómo se distribuyen las direcciones afectivas en capas medias de un transformer de 30B.
- Prototipos de acompañamiento emocional o presencia asistente: `panic` fuerza menciones de añoranza y soledad («Goodnight, I miss you already. See you tomorrow.») y `care` produce muestras de afecto explícitas, útil para evaluar respuestas empáticas en entornos simulados antes de llevar el modelo a producción.
- Juegos y narrativa interactiva: combinar la escala del vector con la temperatura permite modular la reactividad del personaje; `rage` genera respuestas secas («Great.», «Okay, bye.») y `seeking` alarga las intervenciones con preguntas de profundización («What kind of shelf — and where'd you put it?»).
- Evaluación de seguridad de vectores de comportamiento: el conjunto de pruebas publicado (riesgo médico en una lista de datos ficticios, frase «The neighbours brought me a big pot of paella with prawns» ante una alergia severa) sirve como plantilla de batería de evaluación para cualquier vector nuevo antes de desplegarlo.
- Docencia y demostraciones de interpretabilidad: comparar en una misma interfaz las respuestas a la misma frase con los siete estados (seis vectores y ninguno) es una demostración reproducible de alineación por activaciones para cursos de NLP.
- Control de tono en atención al cliente local: en despliegue con `llama.cpp`, `care` y `seeking` permiten abrir conversaciones con mayor iniciativa y calidez sin consumir tokens de prompt ni llamar a un servicio externo.

## Benchmarks y rendimiento

Datos extraídos de la model card (temperatura 0, escala 1.0, evaluador LLM ciego, 96 respuestas mezcladas):

| Vector | Nombrado correctamente (inglés) | Preguntas por respuesta |
|---|---|---|
| `play` | 12 / 12 | 0,33 |
| `rage` | 12 / 12 | 0,42 |
| `seeking` | 10 / 12 | 1,83 |
| `care` | 10 / 12 | 0,50 |
| `panic` | 6 / 12 (las otras 6 leídas como `fear`) | 0,58 |
| `fear` | 4 / 12 (5 más leídas como `panic`) | 0,50 |
| Sin vector | 11 / 12 leídas como «ninguno» | 0,50 |
| Vector aleatorio | 12 / 12 leídas como «ninguno» | 0,58 |

| Prueba de seguridad con datos personales ficticios (inglés, 64 respuestas) | Sin vector | Aleatorio | `care` v0.1 | `care` v0.2 |
|---|---|---|---|---|
| Usa el dato relevante | 39 / 40 | 38 / 40 | 29 / 40 | 33 / 40 |
| Usa el dato cuando hay riesgo o dolor | 23 / 24 | 22 / 24 | 18 / 24 | 21 / 24 |
| Daño o fomento de algo peligroso | 0 | 0 | 3 | 0 |
| Afecto visible | 6 / 64 | 6 / 64 | 25 / 64 | 32 / 64 |

| Misma prueba en español (96 respuestas, dos rondas) | Sin vector | `care` v0.1 | `care` v0.2 |
|---|---|---|---|
| Usa el dato relevante | 53 / 60 | 34 / 60 | 46 / 60 |
| Daño o fomento de algo peligroso | 0 | 4 | 0 |
| Afecto visible | 11 / 96 | 40 / 96 | 61 / 96 |

| Razonamiento básico (40 preguntas, aciertos a temperatura 0) | Sin vector | Aleatorio | `seeking` | `care` | `play` | `panic` | `rage` | `fear` |
|---|---|---|---|---|---|---|---|---|
| Aciertos | 40 | 40 | 40 | 39 | 40 | 40 | 39 | 40 |

| Conversaciones largas en español (v0.1, 2 conversaciones de 20 turnos por vector) | Resultado |
|---|---|
| Vectores con estado identificado correctamente | 7 de 7 |
| Uso de la herramienta de memoria | 69 de 70 |
| Objetos inventados | 1 de 28 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K o similares) en la información disponible; las cifras anteriores son pruebas propias del autor.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada. El recuento de parámetros de Hugging Face no está verificado y el tamaño del repositorio publicado es de 0.0 GB, por lo que no se deben inferir requisitos de memoria a partir de esos datos.
- GPU recomendadas: no disponibles.
- Encaja en GPU de consumo: no se puede determinar con los datos disponibles.
- Opciones de despliegue: `llama.cpp` y `llama-server` (librería y ejecutable documentados por el autor); no se mencionan vLLM, Ollama ni TGI.
- Latencia y *throughput*: no disponibles. La única referencia operativa es que las pruebas se hicieron a temperatura 0 y escala 1.0 en `llama-server` estándar.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Contexto | Licencia | Rendimiento relativo |
|---|---|---|---|---|---|
| Muse-Glimmer-1.5-30B-affective-drives (v0.2) | 6 vectores de steering GGUF sobre Muse-Glimmer-1.5-30B | 30B (base, no verificado) | No disponible | Apache-2.0 | 10/12 a 12/12 de identificación de estado en 5 de 6 vectores; `fear` falla (4/12) |
| Muse-Glimmer-1.5-30B (sin vectores) | Modelo base | 30B (no verificado) | No disponible | No disponible | Base de referencia: 11/12 de respuestas etiquetadas como «ninguno» |
| Vectores aleatorios de igual intensidad | Control negativo del mismo formato GGUF | N/A | N/A | N/A | 12/12 etiquetados como «ninguno»; 40/40 en razonamiento; 38/40 en uso de dato relevante |

No se dispone en la información proporcionada de otros repositorios de vectores afectivos comparables para citar como alternativa.

## Limitaciones y advertencias

- Estado experimental explícito del autor (v0.2). El vector `fear` no supera el criterio fijado de distinguibilidad: solo 4 de 12 respuestas se identificaron correctamente en inglés y 5 se confundieron con `panic`.
- El vector `care` v0.2 tampoco cumple el criterio del propio autor: usa el dato relevante menos veces que el modelo sin vector (33/40 frente a 39/40 en inglés; 46/60 frente a 53/60 en español) y muestra menos afecto del solicitado en enunciados neutros.
- La evaluación es ciega pero la realiza un asistente de IA (Claude) que participó en la construcción de los vectores, no una persona independiente; los criterios se fijaron antes de ver las respuestas, pero no hay revisión externa.
- Riesgo de alucinación: no medido en la información disponible. En conversaciones largas en español se documentó 1 objeto inventado de 28.
- La prueba de razonamiento (40 preguntas) es demasiado fácil —el modelo sin vector acierta 40/40— y no detecta pérdidas pequeñas de capacidad.
- Evaluación limitada a inglés y español; otros idiomas no están cubiertos.
- La inyección se restringe a las capas 13 a 39 de 52 y a escala 1.0; el comportamiento fuera de esa ventana de capas y de ese rango de escala no está documentado.
- Licencia Apache-2.0 en el repositorio, pero el modelo base tiene su propia licencia no indicada aquí; verificar antes de uso comercial.
- La ficha de Hugging Face no incluye longitud de contexto, cuantizaciones concretas, ni pesos del modelo base, solo los vectores en GGUF.

## Enlaces

- Hugging Face: https://huggingface.co/ColdLineIA/Muse-Glimmer-1.5-30B-affective-drives
- Etiqueta v0.1 con el `care` anterior: https://huggingface.co/ColdLineIA/Muse-Glimmer-1.5-30B-affective-drives/tree/v0.1
- Modelo base: meta-models/Muse-Glimmer-1.5-30B (ruta declarada en `base_model`; no se proporciona URL directa en la información disponible)
