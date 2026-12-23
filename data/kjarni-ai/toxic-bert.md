# kjarni-ai/toxic-bert

## Resumen

`kjarni-ai/toxic-bert` es un modelo de clasificación de texto multi-etiqueta en inglés para detectar toxicidad en comentarios. No es un modelo nuevo: se trata de un reempaquetado de `unitary/toxic-bert` (el modelo original de Detoxify, desarrollado por Laura Hanu y el equipo de Unitary) con los pesos sin modificar bit a bit, adaptado para ejecutarse localmente mediante la librería Kjarni sin runtime de Python ni servicios en la nube.

El modelo puntúa cada comentario de 0 a 1 en seis etiquetas independientes: `toxic`, `severe_toxic`, `obscene`, `threat`, `insult` e `identity_hate`. Con 109,5 millones de parámetros y un tamaño de repo de 0,4 GB, está pensado para moderación de contenido en aplicaciones locales y despliegues ligeros, con bindings en Python, Rust, C#, C++ y Go.

Su relevancia actual radica en la propuesta de despliegue: una única librería nativa que descarga el modelo en el primer uso, eliminando la dependencia de servidores de inferencia o APIs externas para una tarea de moderación sensible a la latencia y a la privacidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BERT (transformer encoder, base) |
| Parametros totales | 109.486.854 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (modelo BERT base, tipicamente 512 tokens) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en (ingles) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (con `tokenizer.json` anadido) |

## Arquitectura y entrenamiento

El modelo es un transformer encoder de tipo BERT con 109,5 millones de parámetros y una cabeza de clasificación multi-etiqueta que produce seis scores independientes por comentario. Cada etiqueta se evalúa por separado, de modo que un mismo texto puede activar varias simultáneamente (por ejemplo, `toxic`, `insult` y `obscene`).

Los pesos provienen del modelo original `unitary/toxic-bert`, entrenado sobre comentarios de Wikipedia en inglés del Jigsaw Toxic Comment Classification Challenge de 2018. El reempaquetado de Kjarni no altera los pesos: elimina el buffer `position_ids` no utilizado de `model.safetensors`, genera un `tokenizer.json` a partir del `vocab.txt` original y reguarda configuración y tokenizador con una versión más reciente de transformers. Según el autor, los scores coinciden con transformers ejecutando el modelo original hasta seis decimales en cuatro frases de prueba. No se detallan en la información disponible datos sobre número de tokens de entrenamiento, composición exacta del dataset ni si hubo RLHF o DPO.

## Capacidades

- Clasificación de texto multi-etiqueta en inglés con seis etiquetas de toxicidad: `toxic`, `severe_toxic`, `obscene`, `threat`, `insult` e `identity_hate`.
- Puntuación independiente por etiqueta en el rango 0 a 1, lo que permite aplicar umbrales configurables (el ejemplo de la model card usa 0,5).
- Ejecución local sin Python, servidor ni servicio en la nube mediante la librería Kjarni.
- Bindings oficiales en Python, Rust, C# (C++23) y Go, además de interfaz de línea de comandos (`kjarni classify`).
- Compatibilidad de los archivos con la librería transformers de Hugging Face.
- No dispone de generación de texto, razonamiento, tool calling, capacidades de agente ni visión: es exclusivamente un clasificador.

## Casos de uso

- Moderación de comentarios en foros y plataformas UGC: el modelo puntúa cada comentario en las seis etiquetas y permite derivar a revisión humana los que superen un umbral, reduciendo la carga manual en comunidades con alto volumen.
- Filtrado previo en pipelines de ingesta de datos: descartar o marcar comentarios tóxicos antes de almacenarlos o usarlos para entrenar otros modelos, evitando contaminar datasets con contenido abusivo.
- Moderación en tiempo real de chats y secciones de comentarios: al ejecutarse localmente con la librería nativa, la latencia no depende de una API externa y el contenido sensible no sale del entorno del operador.
- Integración en aplicaciones de escritorio o móviles con C#, Rust, C++ o Go: el modelo se descarga en el primer uso (unos 440 MB) y funciona sin conexión, útil en herramientas de moderación embebidas.
- Señal auxiliar en sistemas de reputación o confianza: combinar los scores de toxicidad con otras señales (historial del usuario, tasa de reportes) para priorizar revisiones o aplicar restricciones graduales.
- Investigación sobre sesgos y toxicidad: el modelo sirve como baseline reproducible para estudiar falsos positivos en lenguaje humorístico, autodespectivo o soez sin intención dañina.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 109,5 millones de parámetros en safetensors y un repo de 0,4 GB, la inferencia en CPU es viable y el modelo ocupa del orden de cientos de MB en memoria.
- GPU recomendadas: no disponible; el ejemplo de la model card se ejecuta en CPU (`Device: Cpu`).
- Cabe en GPU consumer: sí, por tamaño (el modelo completo ronda los 440 MB), aunque no se especifican modelos concretos de GPU.
- Opciones de despliegue: librería Kjarni (CLI, Python, Rust, C#, C++, Go) y transformers de Hugging Face; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| kjarni-ai/toxic-bert | 109,5 M | no disponible | Clasificacion de toxicidad multi-etiqueta (6 etiquetas) | Apache 2.0 | Hugging Face + Kjarni |
| unitary/toxic-bert | 109,5 M | no disponible | Clasificacion de toxicidad multi-etiqueta (6 etiquetas) | Apache 2.0 | Hugging Face + Detoxify |
| Otros modelos de toxicidad | no disponible | no disponible | no disponible | no disponible | no disponible |

La única comparación documentada es con el modelo original `unitary/toxic-bert`, del que este es un reempaquetado con pesos idénticos; la diferencia está en el formato de distribución (tokenizer.json añadido, buffer eliminado) y en el ecosistema de ejecución (Kjarni frente a Detoxify/transformers).

## Limitaciones y advertencias

- Sesgo conocido: los comentarios con tacos, insultos o blasfemias se marcan como tóxicos independientemente del tono o la intención, incluidos los humorísticos o autodespectivos; esto puede perjudicar a colectivos ya vulnerables.
- Riesgo de falsos positivos en lenguaje coloquial o soez no dañino; los scores deben tratarse como señal para revisión humana, no como decisión final.
- Entrenado únicamente con comentarios de Wikipedia en inglés de 2018: el dominio y la distribución temporal están acotados, y no hay soporte multilingüe.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero se recomienda revisar las condiciones del modelo original y de Detoxify para atribución.
- El reempaquetado solo se ha validado con Kjarni 0.9.5 y con cuatro frases de prueba frente a transformers; no hay evaluación exhaustiva publicada de la versión reempaquetada.
- No es un modelo generativo: no puede explicar sus decisiones ni razonar sobre el contexto más allá de la clasificación.

## Enlaces

- Hugging Face: https://huggingface.co/kjarni-ai/toxic-bert
- Modelo original: https://huggingface.co/unitary/toxic-bert
- Detoxify: https://github.com/unitaryai/detoxify
- Kjarni: https://kjarni.ai
- Guia de analisis de sentimiento en C#: https://kjarni.ai/blog/sentimentanalysis/
- Repositorio Kjarni: https://github.com/kjarni-ai/kjarni
- Releases de Kjarni: https://github.com/kjarni-ai/kjarni/releases/latest
- Jigsaw Toxic Comment Classification Challenge: https://www.kaggle.com/c/jigsaw-toxic-comment-classification-challenge
- transformers: https://github.com/huggingface/transformers
