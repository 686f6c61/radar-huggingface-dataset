# mstrasser/Jeff-Gemma4-E2B

## Resumen

Jeff-Gemma4-E2B es un ajuste fino (fine-tune) del modelo Gemma 4 E2B de Google, desarrollado por mstrasser, orientado a la clasificación zero-shot como modelo de decisión. A diferencia de los modelos generativos convencionales, Jeff no produce texto libre: recibe una descripción de situación y una lista de opciones en lenguaje natural, y devuelve una probabilidad calibrada para cada opción en un único forward pass. Esto elimina la necesidad de parsear salidas y permite integrarlo directamente en código de producción como un componente de decisión.

El modelo está pensado para tomar decisiones rápidas y bien calibradas entre alternativas arbitrarias: intenciones de usuario, etiquetas de moderación, comandos de voz o movimientos de juego. Con 4.628 millones de parámetros y una latencia de aproximadamente 29 ms por decisión en una RTX PRO 6000, se posiciona como una alternativa local y de baja latencia frente a soluciones basadas en APIs de modelos cerrados.

Es relevante en el contexto actual de despliegue local de IA porque demuestra que un modelo de 4,6B parámetros puede alcanzar una precisión de panel del 81,6% en un conjunto de cinco benchmarks públicos, acercándose a sistemas publicados de mayor tamaño como Jev (83,0%) o AutoJev-27B (84,9%), con un error de calibración (ECE) de 0,031. El proyecto es independiente y se distribuye bajo licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Gemma 4 E2B, fine-tune) |
| Parametros totales | 4.628.569.344 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |
| Modelo base | google/gemma-4-E2B-it |
| Pipeline | zero-shot-classification |
| Tamano del repo | 9,3 GB |
| Libreria | transformers |

## Arquitectura y entrenamiento

El modelo parte de Gemma 4 E2B, un transformer de 4.628 millones de parámetros. El fine-tune convierte el modelo base generativo en un clasificador de decisión que emite probabilidades por opción en un solo forward pass, sin generación de texto ni parsing posterior. Soporta tres tipos de pregunta: `choice` (selección entre opciones, hasta 26 con este modelo), `noul` (sí/no devuelto como probabilidad) y `score` (un punto en una escala descrita por el usuario). Varias preguntas independientes pueden responderse conjuntamente en una misma petición.

El entrenamiento se realizó íntegramente en hardware local: una GPU de estación de trabajo RTX PRO 6000 (aproximadamente 3,5 horas para el modelo de 2B), con datos sintéticos generados por un modelo abierto (Qwen3.8-Flash-Next) sobre dos DGX Sparks y pruebas en un MacBook. No se emplearon GPUs en la nube ni salidas de modelos cerrados en los datos de entrenamiento; un modelo cerrado se usó únicamente para verificar la calidad de una muestra de los datos sintéticos. El código de entrenamiento parte de la receta open source AutoJev. Este modelo concreto (Jeff-Gemma4-E2B) no fue reentrenado en la versión v1.1 y permanece en v1.0.

## Capacidades

- Clasificación zero-shot: asigna probabilidades calibradas a opciones descritas en lenguaje natural, sin necesidad de que las categorías aparezcan en el entrenamiento.
- Decisión entre opciones: selección de una opción entre hasta 26 alternativas con este modelo (los modelos Qwen de la familia v1.1 aceptan hasta 254).
- Preguntas de sí/no: devuelve una probabilidad para respuestas binarias.
- Puntuación en escala: asigna un punto en una escala definida por el usuario.
- Múltiples preguntas por petición: responde varias preguntas independientes en una sola llamada.
- Salida estructurada: probabilidad por opción, opción elegida y nivel de confianza, sin texto generado que requiera parsing.
- Calibración: error de calibración (ECE) de 0,031, lo que permite usar las probabilidades directamente como umbrales de decisión.
- Idiomas: únicamente inglés.
- No dispone de tool calling, capacidades de agente multi-paso, visión ni audio según la información disponible.

## Casos de uso

- Enrutamiento de intenciones en asistentes de voz: el modelo recibe la transcripción y la pantalla actual, y devuelve la probabilidad de cada intención (por ejemplo, "carta de compromiso", "bandeja de entrada", "ajustes del acuerdo"), integrándose en el flujo de decisión con latencias de decenas de milisegundos.
- Moderación de contenido: clasificación de textos o mensajes en etiquetas de moderación definidas por el usuario, con probabilidades calibradas que permiten fijar umbrales de revisión humana.
- Clasificación de tickets de soporte: asignación de colas o categorías de soporte a partir de descripciones en lenguaje natural, sin necesidad de entrenar un clasificador específico por dominio.
- Comandos de juego o interfaces: selección entre movimientos o acciones posibles en un juego o interfaz, aprovechando la capacidad de decisión rápida y local.
- Filtrado previo en pipelines de LLM: uso como modelo de decisión barato que descarta o enruta peticiones antes de invocar un modelo generativo mayor, reduciendo coste y latencia.
- Clasificación de intenciones en dominios personalizados: dado que las opciones se describen en texto, se puede adaptar a nuevos dominios sin reentrenamiento; el autor documenta que un fine-tune corto sobre ejemplos propios eleva la precisión retenida del 31,7% al 95,8% en menos de media hora en una GPU.
- Evaluación automática de respuestas: uso del tipo `score` para puntuar respuestas o candidatos en una escala definida, como componente de un pipeline de evaluación.

## Benchmarks y rendimiento

Resultados publicados por el autor sobre 4.599 preguntas de cinco benchmarks públicos, más el nivel difícil público de JevBench (105 ítems, puntuado por separado):

| Benchmark | Gemma 4 E2B sin entrenar | Jeff-Gemma4-E2B | Jev (publicado) | AutoJev-27B (publicado) |
|---|---|---|---|---|
| Overall (5 benchmarks) | 62,5 | 81,6 | 83,0 | 84,9 |
| BBH | 51,3 | 66,4 | 94,3 | 82,8 |
| Financial PhraseBank | 36,0 | no disponible en el extracto | no disponible | no disponible |

| Metrica | Valor |
|---|---|
| Precisión de panel (Jeff-Gemma4-E2B) | 81,6% |
| Error de calibración (ECE) | 0,031 |
| Tiempo de decisión (RTX PRO 6000) | 29 ms |
| Precisión del modelo base sin entrenar | 62,5% |

La tabla completa de benchmarks por benchmark no está disponible en el extracto proporcionado; los datos de Financial PhraseBank y siguientes quedaron truncados en la información recibida.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; con 4.628 millones de parámetros en safetensors (9,3 GB de repo), la inferencia en fp16 requiere del orden de 9-10 GB de VRAM, y en cuantizaciones de 8 o 4 bits se reduce sustancialmente, aunque el autor no publica cifras de cuantización.
- GPU recomendadas: RTX PRO 6000 (medición oficial de 29 ms por decisión); el autor menciona también entrenamiento en una RTX PRO 6000 y pruebas en un MacBook.
- GPU de consumo: no se especifica compatibilidad con RTX 4090 u otras GPU de consumo en la información disponible.
- Opciones de despliegue: transformers (librería indicada en la model card); no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia: aproximadamente 29 ms por decisión en RTX PRO 6000; throughput no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Precisión de panel | ECE | Tiempo de decisión | Licencia |
|---|---|---|---|---|---|
| Jeff-Gemma4-E2B | 4,63B | 81,6% | 0,031 | 29 ms (RTX PRO 6000) | Apache 2.0 |
| Jeff-Qwen3.5-2B | no disponible | 82,0% | 0,026 | 24 ms (RTX PRO 6000) | no disponible |
| Jeff-Qwen3.5-0.8B | no disponible | 79,1% | 0,021 | 22 ms (RTX PRO 6000) | no disponible |
| Jev (publicado) | no disponible | 83,0% | ≈0,06 | 212 ms por llamada vía API | no disponible |
| AutoJev-27B (publicado) | 27B (aproximado por el nombre) | 84,9% | no disponible | no disponible | no disponible |

Jeff-Gemma4-E2B ofrece una precisión de panel cercana a Jev y AutoJev-27B con un modelo de 4,6B parámetros, una calibración mejor que la de Jev (0,031 frente a ≈0,06) y una latencia muy inferior (29 ms frente a 212 ms por llamada de API). Frente a los modelos Qwen de la misma familia, la precisión es similar pero el límite de opciones es menor (26 frente a 254).

## Limitaciones y advertencias

- Modelo superado: la model card indica que esta versión está superseded y ya no se actualiza; la release actual es Jeff v1.3 (mstrasser/jeff-base).
- Modelo muy pequeño: el autor advierte que su razonamiento no iguala al de Jev, que se ejecuta sobre un modelo mucho mayor.
- Límite de opciones: acepta como máximo 26 opciones, frente a las 254 de los modelos Qwen de la familia v1.1.
- Idioma: solo inglés.
- Precisión zero-shot limitada: si la precisión no es suficiente para el caso de uso, el autor recomienda un fine-tune corto con ejemplos propios.
- Benchmarks débiles en tareas de razonamiento: BBH queda en 66,4 frente a 94,3 de Jev, lo que indica limitaciones en razonamiento complejo.
- Sin datos publicados sobre sesgos, alucinación o cuantización en la información disponible.
- Licencia Apache 2.0 para el fine-tune, pero el modelo base Gemma 4 tiene su propia licencia enlazada (gemma_4_license), que conviene revisar para uso comercial.
- Proyecto independiente no afiliado a TypeSafe, fabricante de Jev.

## Enlaces

- Hugging Face: https://huggingface.co/mstrasser/Jeff-Gemma4-E2B
- Release actual Jeff v1.3: https://huggingface.co/mstrasser/jeff-base
- Jeff-Qwen3.5-0.8B: https://huggingface.co/mstrasser/Jeff-Qwen3.5-0.8B
- Jeff-Qwen3.5-2B: https://huggingface.co/mstrasser/Jeff-Qwen3.5-2B
- Repositorio AutoJev: https://github.com/denis-pplx/autojev
- Issue reportado sobre listas largas: https://github.com/firelex/jeff/issues/1
- Licencia Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license
