# kjarni-ai/toxic-bert

## Resumen

toxic-bert para Kjarni es un reempaquetado del modelo `unitary/toxic-bert`, un clasificador BERT de tipo base (109.486.854 parámetros) especializado en detectar toxicidad en comentarios en inglés. El modelo original fue desarrollado por el equipo de Unitary (Laura Hanu y colaboradores) como parte del proyecto Detoxify, y esta versión lo distribuye `kjarni-ai` para su uso con la librería nativa Kjarni, que permite ejecutar la inferencia en local sin runtime de Python, servidor ni servicio en la nube.

La relevancia de este empaquetado es operativa: expone el clasificador a través de bindings nativos en Rust, Python, C#, C++, Go y línea de comandos, con un peso de repositorio de 0,4 GB y descarga bajo demanda en el primer uso. Los pesos son idénticos bit a bit a los del modelo original; solo cambia el empaquetado (se elimina el buffer `position_ids` no usado, se añade `tokenizer.json` derivado del `vocab.txt` original y se re-guardan los ficheros de configuración con una versión más reciente de transformers).

El modelo resuelve un problema acotado y bien definido: puntuar de forma multi-etiqueta, con valores entre 0 y 1, seis categorías de toxicidad (`toxic`, `severe_toxic`, `obscene`, `threat`, `insult`, `identity_hate`) sobre texto en inglés. No es un modelo generativo ni un LLM: es un encoder BERT para clasificación de secuencias, pensado como señal de moderación para revisión humana.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BERT base (encoder transformer, clasificación multi-etiqueta) |
| Parametros totales | 109.486.854 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (el modelo base BERT acepta hasta 512 tokens; no confirmado en la información proporcionada) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en (inglés) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (model.safetensors); tokenizer.json; compatible también con transformers |

## Arquitectura y entrenamiento

La arquitectura es un BERT base configurado como clasificador de secuencias con seis salidas independientes (multi-label), una por cada categoría de toxicidad. El modelo original `unitary/toxic-bert` se entrenó sobre comentarios de Wikipedia en inglés procedentes del Jigsaw Toxic Comment Classification Challenge de 2018, según indica la model card. No se detalla en la información disponible el número exacto de tokens de entrenamiento, la composición completa del dataset ni si se aplicaron fases de RLHF o DPO (en un clasificador BERT esto último no sería el enfoque habitual).

La innovación de esta ficha no está en el modelo sino en el empaquetado: Kjarni distribuye los pesos sin el buffer `position_ids` no utilizado, genera un `tokenizer.json` a partir del vocabulario original y re-guarda configuración y tokenizador con una versión reciente de transformers. El autor declara que, sobre cuatro frases de prueba, las puntuaciones de Kjarni coinciden con las de transformers ejecutando el modelo original hasta seis decimales. Los ficheros también cargan directamente en transformers.

## Capacidades

- Clasificación multi-etiqueta de toxicidad en inglés con seis categorías independientes: `toxic`, `severe_toxic`, `obscene`, `threat`, `insult` e `identity_hate`.
- Puntuación continua de 0 a 1 por etiqueta, lo que permite fijar umbrales (el ejemplo de la model card usa 0,5) y ordenar por severidad.
- Ejecución local sin Python, sin servidor y sin servicios en la nube mediante la librería nativa Kjarni.
- Bindings oficiales en Rust, Python, C#, C++ (C++23) y Go, además de interfaz de línea de comandos (`kjarni classify`).
- Compatibilidad con transformers para cargar los mismos ficheros.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso, visión, audio ni modo thinking: es un clasificador, no un modelo generativo.
- Capacidad multilingüe limitada al inglés.

## Casos de uso

- Moderación de comentarios en foros y comunidades: el modelo puntúa cada comentario con seis etiquetas y permite derivar a revisión humana los que superen un umbral, reduciendo el volumen de cola de moderación manual.
- Filtrado previo en secciones de comentarios de medios: integrado en el pipeline de publicación, puede bloquear o marcar automáticamente contenido con alta puntuación en `toxic`, `insult` u `obscene` antes de que sea visible.
- Moderación de chats en aplicaciones de soporte o comunidades de producto: al ejecutarse en local con bindings nativos, puede incorporarse al backend sin depender de una API externa ni enviar el texto del usuario a terceros.
- Señalización de riesgo en plataformas educativas: detectar mensajes con puntuación alta en `threat` o `identity_hate` para escalar a un equipo de seguridad, usando las etiquetas como priorización y no como decisión final.
- Investigación en ciencias sociales y análisis de discurso: clasificar corpus de comentarios en inglés de forma por lotes para medir prevalencia de toxicidad por categoría y por comunidad.
- Enriquecimiento de datasets de entrenamiento: etiquetar automáticamente grandes volúmenes de texto para construir conjuntos de datos de moderación o para filtrar datos tóxicos antes de entrenar otros modelos.
- Integración en aplicaciones de escritorio o móviles con C#, C++ o Go: al no requerir runtime de Python, el clasificador puede embeberse en clientes nativos que necesiten moderación local sin conexión.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card remite a la ficha del modelo original (`unitary/toxic-bert`) para benchmarks y evaluación, pero no reproduce cifras en el texto proporcionado.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 109,5 millones de parámetros en fp32 el peso ronda los 0,44 GB, por lo que la inferencia en fp32 necesitaría del orden de 0,5-1 GB de memoria incluyendo activaciones y tokenizador, aunque esta estimación no está confirmada por el autor.
- GPU recomendadas: no disponible. El ejemplo de la model card muestra ejecución en CPU (`Device: Cpu`), lo que sugiere que el modelo está pensado para funcionar sin GPU.
- Cabe en GPU de consumo: por tamaño (0,4 GB de repositorio) es compatible con cualquier GPU de consumo moderna, aunque no se detallan requisitos oficiales.
- Opciones de despliegue: librería Kjarni (CLI, Rust, Python, C#, C++, Go), así como transformers. No se mencionan vLLM, llama.cpp, Ollama ni TGI en la información disponible (son herramientas orientadas a modelos generativos).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Idiomas | Licencia | Notas |
|---|---|---|---|---|---|
| kjarni-ai/toxic-bert (esta ficha) | 109.486.854 | no disponible | en | apache-2.0 | Reempaquetado de unitary/toxic-bert para Kjarni; pesos idénticos |
| unitary/toxic-bert | no disponible en la información | no disponible | en | no disponible en la información | Modelo original de Detoxify; referencia de benchmarks y limitaciones |
| Otros modelos de la familia Detoxify | no disponible | no disponible | multilingüe en algunas variantes | no disponible | No se aportan datos concretos en la información proporcionada |

No se dispone de datos suficientes en la información proporcionada para comparar parámetros, contexto o rendimiento con alternativas de forma cuantitativa.

## Limitaciones y advertencias

- El modelo marca como tóxicos comentarios que contienen tacos, insultos o blasfemias independientemente del tono o la intención, incluidos los humorísticos o autodespreciativos, según la model card original.
- Este sesgo puede perjudicar a grupos ya vulnerables, tal como advierte la documentación del modelo original.
- Riesgo de falsos positivos y falsos negativos: las puntuaciones deben tratarse como señal para revisión humana, no como decisión final.
- Entrenado sobre comentarios de Wikipedia en inglés de 2018, por lo que su dominio y su vocabulario pueden no generalizar a otros contextos (redes sociales, chats, jerga reciente).
- Solo soporta inglés; no hay capacidades multilingües.
- Licencia apache-2.0, que permite uso comercial, pero se recomienda revisar la licencia del modelo original y las condiciones de atribución a Unitary y Detoxify.
- El empaquetado Kjarni no está afiliado ni respaldado por Unitary, según indica el propio autor.
- No es un modelo generativo: no puede explicar sus decisiones ni generar texto; solo devuelve puntuaciones por etiqueta.

## Enlaces

- Hugging Face: https://huggingface.co/kjarni-ai/toxic-bert
- Modelo original: https://huggingface.co/unitary/toxic-bert
- Proyecto Detoxify: https://github.com/unitaryai/detoxify
- Kjarni: https://kjarni.ai
- Instalación de Kjarni: https://kjarni.ai/install.sh
- Repositorio Kjarni: https://github.com/kjarni-ai/kjarni
- Releases de Kjarni: https://github.com/kjarni-ai/kjarni/releases/latest
- Binding Go: https://github.com/kjarni-ai/kjarni-go
- Jigsaw Toxic Comment Classification Challenge: https://www.kaggle.com/c/jigsaw-toxic-comment-classification-challenge
- Transformers: https://github.com/huggingface/transformers
