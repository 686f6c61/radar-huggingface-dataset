# boedo-de-castrejon/boedo-local-tema-1-qwen-gguf

## Resumen

Boedo Local · Tema 1 · Qwen es una adaptación ligera del modelo Qwen3-4B-Instruct-2507 publicada por el usuario boedo-de-castrejon dentro del denominado Proyecto Eloisa. No se trata de un modelo reentrenado ni afinado con pesos nuevos: el autor parte de la cuantización Q4_K_M de bartowski del Qwen3-4B-Instruct-2507 original y le añade una plantilla de conversación en formato GGUF que restringe las respuestas a un conjunto de fichas sobre el municipio de Boedo de Castrejón (identidad, localización y nombre del pueblo).

El modelo está pensado como archivo de prueba para LM Studio en Windows, no como asistente generalista. Su función es demostrar que una plantilla embebida en el GGUF puede condicionar el comportamiento del modelo base hacia un dominio muy concreto sin modificar los pesos. La relevancia es, por tanto, metodológica: muestra un patrón de especialización por prompt/plantilla sobre un modelo pequeño (4.022 millones de parámetros) cuantizado a Q4_K_M, con licencia Apache 2.0 y un único idioma declarado (español).

El propio autor advierte de que no sustituye a Boedo Local 2.5, que no incluye todos los temas de Boedo y que la compatibilidad con equipos Windows de terceros está pendiente de comprobar. El repositorio ocupa 2,5 GB y no registra descargas ni likes en el momento de redactar esta ficha.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (heredada de Qwen3-4B-Instruct-2507; no se detalla en la model card) |
| Parametros totales | 4.022.468.096 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M (GGUF, con imatrix segun tags) |
| Idiomas soportados | es |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (archivo Boedo-Local-Tema-1-Qwen3-4B-Q4_K_M.gguf) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura del Qwen3-4B-Instruct-2507, un transformer denso de aproximadamente 4.000 millones de parámetros. La model card no aporta detalles sobre la arquitectura interna (número de capas, dimensiones ocultas, tipo de atención) ni sobre el dataset de entrenamiento original, por lo que esa información debe consultarse en la ficha del modelo base.

La intervención del autor consiste en añadir una plantilla de conversación al GGUF cuantizado por bartowski. Según la model card, no se han entrenado ni modificado los pesos: la plantilla elige fichas del Tema 1 (identidad, localización y nombre de Boedo de Castrejón) y condiciona al modelo para que responda únicamente sobre ese dominio. El tag imatrix sugiere que la cuantización se realizó con matrices de importancia, aunque la model card no lo desarrolla. No se documenta RLHF, DPO ni ningún proceso de alineamiento adicional por parte del autor.

## Capacidades

- Generación de texto conversacional en español sobre el dominio restringido del Tema 1: identidad de Boedo de Castrejón, localización y evolución del nombre del pueblo.
- Rechazo explícito de preguntas fuera de dominio: ante consultas como «¿Cuál es la capital de Francia?», el modelo debe indicar que solo responde sobre Boedo.
- Respuesta a preguntas formuladas de forma abierta dentro del tema, por ejemplo rutas de acceso desde Cantoral o el cambio de nombre del municipio.
- Compatibilidad con LM Studio de escritorio en Windows, incluyendo importación mediante `lms import` y uso de la plantilla de conversación embebida.
- Etiquetas de compatibilidad con endpoints (`endpoints_compatible`) y con el pipeline conversacional.
- No se documentan capacidades de tool calling, agentes, visión, audio, matemáticas avanzadas ni razonamiento multi-paso; el alcance declarado es el Tema 1.

## Casos de uso

- Demostración de especialización por plantilla en LM Studio: sirve para mostrar cómo una plantilla embebida en un GGUF puede restringir el comportamiento de un modelo base sin reentrenar, útil en talleres y pruebas de concepto sobre despliegue local.
- Asistente de consulta local sobre Boedo de Castrejón: responde a preguntas cerradas sobre identidad, ubicación y nombre del municipio en un entorno sin conexión, con un archivo de 2,5 GB que cabe en un portátil convencional.
- Prueba de robustez frente a preguntas fuera de dominio: permite evaluar si el modelo rechaza correctamente consultas ajenas al tema y mantiene el alcance declarado.
- Validación de plantillas de conversación en pipelines GGUF: útil para comprobar que la aplicación respeta la plantilla incluida en el archivo antes de integrarla en un producto mayor.
- Material de referencia para el Proyecto Eloisa: el ZIP 2.5 y el buscador web asociados permiten comparar el comportamiento de esta prueba con la versión completa de Boedo Local.
- Formación y documentación interna: como ejemplo reproducible de cuantización Q4_K_M con imatrix sobre un modelo de 4B y de cómo se documenta una especialización sin cambios de pesos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el archivo Q4_K_M ocupa aproximadamente 2,5 GB, por lo que se puede cargar en GPUs consumer con 4 GB o más de VRAM, dejando margen para el contexto.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4060, RTX 4090) es suficiente; también funciona en CPU mediante llama.cpp o LM Studio.
- Cabe en GPU consumer: sí, en la práctica totalidad de tarjetas con al menos 4 GB de VRAM.
- Opciones de despliegue: LM Studio (flujo principal documentado), llama.cpp, Ollama y cualquier runtime compatible con GGUF que respete la plantilla de conversación embebida.
- Latencia y throughput estimados: no disponibles; dependen del hardware y del runtime.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Boedo Local · Tema 1 · Qwen (este) | 4.022 M | no disponible | Apache 2.0 | GGUF en Hugging Face | Especializado por plantilla en Boedo de Castrejón; sin entrenamiento adicional |
| Qwen3-4B-Instruct-2507 | ~4.000 M | no disponible en esta ficha | Apache 2.0 | Hugging Face, safetensors y GGUF | Modelo base generalista; el autor no documenta su contexto en esta ficha |
| Boedo Local 2.5 | no disponible | no disponible | no disponible | ZIP y buscador web del Proyecto Eloisa | Versión completa del proyecto, según el autor; cubre todos los temas de Boedo |

La comparación con otras alternativas de la misma categoría (modelos de 4B cuantizados a Q4_K_M) no está documentada en la información disponible.

## Limitaciones y advertencias

- No es un asistente generalista: solo cubre el Tema 1 (identidad, localización y nombre de Boedo de Castrejón) y rechaza el resto de consultas.
- No sustituye a Boedo Local 2.5, según advierte el propio autor.
- No se han entrenado ni modificado los pesos; el comportamiento depende de que la aplicación respete la plantilla de conversación embebida. Si el runtime la ignora, el modelo actúa como el Qwen3-4B-Instruct-2507 original.
- Que se hayan probado consultas concretas no garantiza que funcione con cualquier formulación.
- La compatibilidad con equipos Windows de terceros está pendiente de comprobar.
- Riesgo de alucinación dentro del propio dominio: al no haber entrenamiento específico, las respuestas sobre Boedo dependen de las fichas inyectadas por la plantilla y del conocimiento previo del modelo base.
- Idioma limitado al español; no se declaran capacidades multilingües.
- Licencia Apache 2.0, que permite uso comercial, pero el alcance real del modelo es una prueba de concepto y no un producto listo para producción.
- Sin descargas ni likes registrados y sin benchmarks publicados; no hay evidencia externa de calidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/boedo-de-castrejon/boedo-local-tema-1-qwen-gguf
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
- Cuantización de bartowski: https://huggingface.co/bartowski/Qwen_Qwen3-4B-Instruct-2507-GGUF
- ZIP 2.5 del proyecto: https://huggingface.co/boedo-de-castrejon/boedo-local-tema-1-gguf
- Buscador web del Tema 1: https://huggingface.co/spaces/boedo-de-castrejon/boedo-data-tema-1
