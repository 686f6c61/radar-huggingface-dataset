# divagr1925/Qwen3-4B-Layer20

## Resumen

Layer 20 es un adaptador experimental publicado por divagr1925 sobre el modelo base Qwen3-4B. Su propuesta es convertir el LLM en un modelo híbrido que actúa a la vez como generador de texto y como clasificador de decisiones, mediante una "puerta" (gate) de salida temprana situada en la capa 20 de la red. Un cabezal de 28 millones de parámetros lee los estados ocultos de esa capa y decide si la petición es una decisión con una opción claramente ganadora, una decisión con opciones reñidas o una petición de texto normal.

La motivación es evitar cargar dos modelos distintos (un clasificador y un LLM) para aplicaciones que deciden y además conversan. El adaptador pesa unos 85 MB y comparte las capas congeladas de Qwen3-4B, de modo que existe un único punto de servicio. Cada ruta del gate tiene un comportamiento distinto: salida inmediata en la capa 20 para decisiones fáciles, razonamiento breve con etiquetas think y capas 21-36 activas para decisiones dudosas, y comportamiento idéntico a Qwen3-4B para el resto de peticiones.

El propio autor lo describe como una prueba de arquitectura, no como un modelo optimizado para decisiones: para llevarlo a producción haría falta un post-entrenamiento específico orientado a tareas de decisión. El tamaño del repositorio es de 0,2 GB y la licencia es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3-4B (transformer) + cabezal de decision de 28M parametros en la capa 20 y LoRA en capas 21-36; salida temprana por puerta |
| Parametros totales | Modelo base Qwen3-4B + adaptador de unos 85 MB (el censo exacto de parametros del adaptador no esta disponible) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la model card; el demo de decision admite prompts de hasta 256 tokens por defecto, ampliable con `--max-state-len` |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | Pesos de transformers; repositorio de 0,2 GB con adaptador LoRA y cabezal de decision sobre Qwen/Qwen3-4B |

## Arquitectura y entrenamiento

Layer 20 mantiene congelados los pesos de Qwen3-4B y añade dos piezas: un cabezal de 28 millones de parámetros que lee los estados ocultos de la capa 20 y una LoRA que solo se activa en las capas 21 a 36. Una petición de decisión llega como prompt más lista de opciones. Ambas se procesan en una única pasada por las primeras 20 capas con una máscara de atención especial: cada opción ve el prompt y a sí misma, pero no a las demás, y todas arrancan en la misma posición, por lo que el orden de la lista no altera las puntuaciones. Cada opción se formula como pregunta ("Proposed option: ... Is this the best option for the state above?").

En la capa 20, el cabezal agrupa (pooling) el prompt en un vector y cada opción en otro, aplica un pequeño bloque de atención para comparar las opciones entre sí y produce una probabilidad por opción. Un clasificador independiente usa el vector del prompt y la presencia o ausencia de opciones para determinar si la petición es o no una decisión. Según la salida del gate se elige una de tres rutas: salida inmediata si hay una opción con ventaja clara, ruta "think" con capas 21-36 y LoRA activa si las dos primeras opciones están a menos de 0,3 de probabilidad (aproximadamente el 20 % de los casos de DecisionBench), y ruta "LLM" con la LoRA desactivada para el resto, con logits idénticos bit a bit a Qwen3-4B según las comprobaciones del autor.

Existe además un mecanismo de continuación (`src/handoff.py`) que reutiliza el cálculo de las capas 1-20 hecho durante el gate cuando se elige la ruta "think": conserva la caché de atención y los estados ocultos de la capa 20 y reenvía solo las opciones y las capas 21-36. Según el autor, reutiliza el 84 % de los tokens del prompt en las capas inferiores. No se detalla en la información disponible el volumen de datos de entrenamiento del cabezal ni del LoRA, ni si se emplearon RLHF o DPO.

## Capacidades

- Generación de texto conversacional heredada de Qwen3-4B en la ruta "LLM".
- Clasificación de decisiones: selección de la mejor opción entre una lista de hasta 16 opciones según el autor (el demo acepta hasta 8).
- Salida temprana en la capa 20 para decisiones con un margen de probabilidad amplio, sin ejecutar las capas 21-36.
- Modo "think" breve con etiquetas think cuando las dos primeras opciones están reñidas.
- Margen configurable (`--min-margin`) para ajustar la proporción de peticiones que piensan frente a las que salen antes.
- Continuación desde la capa 20 para reutilizar el cálculo de las capas inferiores en prompts largos.
- Razonamiento sobre opciones mediante la relectura de la lista como conjunto tras el gate.
- Compatibilidad con el pipeline `text-generation` de transformers.
- Soporte de tool calling, agentes, visión, audio y capacidades multilingües: no disponibles en la información proporcionada.

## Casos de uso

- Enrutado de tickets de soporte: ante un ticket y una lista de acciones posibles (reembolsar, escalar, cerrar), la ruta "Exit" devuelve la acción en una sola pasada por 20 capas, sin generar texto, lo que reduce el coste frente a pedir al LLM que razone la respuesta.
- Validación de políticas internas: con una regla de gastos y varias opciones de aprobación, la ruta "Think" produce un bloque think breve y una justificación cuando la elección no es obvia, útil para auditoría.
- Clasificación de registros JSON en procesos de software: las 1.071 decisiones de DecisionBench v4 sobre registros JSON de tareas reales de software muestran el caso de uso objetivo del autor.
- Chatbots híbridos: el mismo modelo atiende consultas conversacionales normales (ruta "LLM", idéntica a Qwen3-4B) y decisiones estructuradas, simplificando el despliegue a un único endpoint.
- Ahorro en prompts largos: con el módulo de continuación, peticiones de 1.600 a 3.200 tokens reducen el tiempo hasta iniciar el razonamiento de 113 ms a 80 ms en una L40S según el autor.
- Prototipado de investigación sobre salida temprana: el código y el gate son abiertos y permiten experimentar con la posición de la capa de corte y el margen, adecuado para estudiar inferencia adaptativa.
- Filtrado previo en pipelines de agentes: decidir si una petición requiere acción sobre herramientas o es conversación genérica antes de invocar el modelo completo.

## Benchmarks y rendimiento

El autor menciona DecisionBench v4 (1.071 decisiones sobre registros JSON de tareas reales de software) como conjunto de evaluación, pero la información proporcionada no incluye puntuaciones de precisión sobre él. Los únicos datos cuantitativos publicados son de latencia del mecanismo de continuación en una NVIDIA L40S:

| Longitud de prompt | Empezar de cero | Continuar desde capa 20 |
|---|---|---|
| Menos de 800 tokens | 50 ms | 53 ms |
| 800-1.600 tokens | 62 ms | 55 ms |
| 1.600-3.200 tokens | 113 ms | 80 ms |

Para el resto de benchmarks (MMLU, HumanEval, GSM8K y similares) no se han publicado resultados en la información disponible.

## Requisitos de hardware

- Es necesaria una GPU NVIDIA según el quickstart del autor.
- Descarga inicial de Qwen3-4B de aproximadamente 8 GB, además del adaptador (0,2 GB de repositorio).
- VRAM estimada para inferencia: no disponible de forma explícita; por el tamaño del modelo base, el umbral habitual se sitúa en torno a 8-10 GB en precisión nativa, pero el autor no publica cifras.
- GPU recomendadas: el autor usa una NVIDIA L40S como referencia para las mediciones de latencia. No se indican otras.
- Compatibilidad con GPUs de consumo: no disponible en la información proporcionada.
- Opciones de despliegue: transformers vía el repositorio de GitHub (scripts/demo.py con `--cuda-graphs`); no se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: los únicos datos son los tiempos hasta el inicio del razonamiento en la L40S y los márgenes del gate descritos arriba.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia |
|---|---|---|---|---|
| divagr1925/Qwen3-4B-Layer20 | Qwen3-4B + adaptador de ~85 MB | no disponible | Salida temprana con gate en la capa 20 | Apache 2.0 |
| Qwen/Qwen3-4B (base) | 4B | no disponible en la informacion proporcionada | LLM denso estándar | Apache 2.0 |

No hay en la información proporcionada comparativas con otros modelos de salida temprana ni con clasificadores de decisión, por lo que no se dispone de una tabla comparativa más amplia.

## Limitaciones y advertencias

- El autor lo declara una prueba de arquitectura: no está optimizado como modelo de decisión y requeriría post-entrenamiento específico para producción.
- Margen del gate de 0,3: alrededor del 20 % de los casos de DecisionBench entran en la ruta "think", lo que limita el ahorro real en esas consultas.
- La ruta "think" relee las opciones como lista conjunta; el demo no usa todavía el módulo de continuación y empieza de cero, lo que anula el beneficio en prompts cortos (incluso 53 ms frente a 50 ms por debajo de 800 tokens).
- El demo limita a 8 opciones y 256 tokens de prompt por defecto; el modelo se diseñó para 16 opciones como máximo según el autor.
- No se han documentado sesgos, idiomas soportados ni calidad multilingüe.
- Riesgo de alucinación: no evaluado en la información disponible; la salida temprana devuelve una opción sin texto explicativo, lo que puede ocultar incertidumbre del modelo.
- Dependencia de la GPU NVIDIA en el código de demo y ausencia de soporte documentado para motores de despliegue estándar (vLLM, llama.cpp, Ollama).
- Licencia Apache 2.0: permite uso comercial, con la obligación de conservar avisos de licencia y atribución; el modelo base Qwen3-4B tiene la misma licencia según los metadatos.

## Enlaces

- Hugging Face: https://huggingface.co/divagr1925/Qwen3-4B-Layer20
- ModelScope: https://www.modelscope.ai/models/Spartan1925/Qwen3-4B-Layer20
- Repositorio GitHub: https://github.com/divagr18/layer-20
- Módulo de continuación: https://github.com/divagr18/layer-20/blob/main/src/handoff.py
- DecisionBench: https://github.com/atlanai/decision-bench
