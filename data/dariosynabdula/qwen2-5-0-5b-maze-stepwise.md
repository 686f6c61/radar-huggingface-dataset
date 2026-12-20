# DarioSynAbdula/qwen2.5-0.5b-maze-stepwise

## Resumen

`DarioSynAbdula/qwen2.5-0.5b-maze-stepwise` es un ajuste fino completo (SFT) de Qwen2.5-0.5B-Instruct, el modelo de 0,5 mil millones de parametros de la familia Qwen2.5 de Alibaba. El autor, DarioSynAbdula, lo entrena para resolver laberintos de rejilla sinteticos cuya respuesta se genera con busqueda en anchura (BFS), empleando un formato de tarea por pasos y con historial: el modelo emite un movimiento por turno dentro de una misma conversacion.

El modelo forma parte de una tesis de ingenieria de la Universidad Tecnologica de Varsovia sobre interpretabilidad de representaciones internas en tareas de navegacion espacial en LLM pequenos. Se publica junto con el repositorio `latent-maze-probes`, que contiene las sondas lineales entrenadas sobre los estados ocultos del modelo, lo que lo hace util como objeto de estudio para investigacion en interpretabilidad y no como un asistente generalista.

Con 494 millones de parametros y licencia Apache 2.0, es un checkpoint ligero, en formato safetensors, orientado a experimentacion academica y a reproducir los resultados de la tesis.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Qwen2), fine-tune de Qwen/Qwen2.5-0.5B-Instruct |
| Parametros totales | 494.032.768 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada del modelo base Qwen2.5-0.5B-Instruct) |
| Tipos de cuantizacion | no disponible (pesos almacenados en bfloat16; el autor indica que el entrenamiento se hizo en float32) |
| Idiomas soportados | en |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen2.5-0.5B-Instruct y se somete a un ajuste fino supervisado completo (full SFT) sobre laberintos de rejilla sinteticos. Las respuestas de entrenamiento se generaron mediante busqueda en anchura (BFS), lo que garantiza caminos optimos en cada episodio. La tarea se plantea en formato "stepwise with history": un movimiento por turno, manteniendo el historial de la conversacion, de modo que el modelo debe razonar de forma incremental sobre el estado del laberinto en lugar de emitir la solucion completa de una vez.

El entrenamiento se realizo con semilla 42 en float32 y el checkpoint se almacena en bfloat16, la precision con la que, segun el autor, se evaluo y sondeo el modelo en la tesis. Los prompts de entrenamiento cubren cuatro formatos de laberinto: `visual_grid`, `adjacency_list`, `affordance_list` y `alphamaze_tokens`. Los valores por defecto de muestreo en `generation_config.json` son los propios del checkpoint. No se especifica el numero de tokens de entrenamiento ni la composicion detallada del dataset.

## Capacidades

- Generacion de texto en ingles con formato conversacional, heredado del modelo base instruct.
- Resolucion de laberintos de rejilla sinteticos en modo por pasos, emitiendo un movimiento por turno.
- Manejo de cuatro representaciones distintas del laberinto en el prompt (`visual_grid`, `adjacency_list`, `affordance_list`, `alphamaze_tokens`).
- Mantenimiento de historial de conversacion para razonamiento secuencial multi-turno dentro de un mismo episodio.
- Soporte de function calling y tool calling: no disponible en la informacion proporcionada.
- Capacidades de agente y razonamiento multi-paso generales: no disponible en la informacion proporcionada (la capacidad multi-paso se limita a la tarea de navegacion para la que fue ajustado).
- Capacidades multilingues: limitadas al ingles segun los metadatos.
- Capacidades especiales: estados ocultos aptos para sondas lineales de interpretabilidad (repositorio `latent-maze-probes`).

## Casos de uso

- Investigacion en interpretabilidad: extraer los estados ocultos del modelo durante la resolucion de laberintos y entrenar sondas lineales para identificar que representaciones internas codifican la posicion, la direccion o la distancia al objetivo, aprovechando que la tarea tiene una solucion BFS verificable.
- Reproduccion academica: replicar los experimentos de la tesis de la Universidad Tecnologica de Varsovia sobre como el formato de los datos de entrenamiento y el alcance de la tarea moldean las representaciones internas de LLM pequenos.
- Estudio comparativo de formatos de prompt: evaluar el efecto de `visual_grid`, `adjacency_list`, `affordance_list` y `alphamaze_tokens` sobre la tasa de exito en la misma tarea de navegacion, ya que el modelo fue entrenado con los cuatro.
- Benchmark de razonamiento secuencial: usar el modelo como caso de prueba para medir como decae el rendimiento a medida que crece la longitud del episodio, al requerir un movimiento por turno con historial acumulado.
- Prototipado de agentes de navegacion en entornos discretos: servir de base para experimentos de planificacion paso a paso en rejillas, con la ventaja de que el modelo cabe en cualquier GPU consumer y permite iterar rapido.
- Docencia y formacion: ejemplo practico y reproducible de SFT completo sobre un modelo de 0,5B con datos sinteticos generados algoritmicamente, adecuado para cursos de ajuste fino e interpretabilidad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1 GB en bfloat16 para los 494 millones de parametros, mas el overhead de activaciones y contexto; en cuantizacion de 8 bits o 4 bits (si se genera con herramientas externas) bajaría a unos 0,5-0,3 GB.
- GPU recomendadas: cualquier GPU con al menos 2-4 GB de VRAM es suficiente; el modelo no requiere A100, H100 ni similares.
- Cabe en GPU consumer: si, en practicamente cualquier tarjeta moderna (RTX 3060, RTX 4090, incluso GPUs integradas con suficiente memoria compartida).
- Opciones de despliegue: transformers (libreria declarada), text-generation-inference (tag `text-generation-inference`), endpoints compatibles (tag `endpoints_compatible`); llama.cpp, Ollama o vLLM no estan confirmados en la informacion proporcionada, aunque al ser un checkpoint Qwen2 en safetensors son conversiones habituales.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DarioSynAbdula/qwen2.5-0.5b-maze-stepwise | 494 M | no disponible | Laberintos por pasos (SFT) | Apache 2.0 | Hugging Face |
| Qwen/Qwen2.5-0.5B-Instruct (base) | 494 M | no disponible en la informacion | Asistente conversacional general | Apache 2.0 | Hugging Face |
| Qwen/Qwen2.5-1.5B-Instruct | 1,5 B | no disponible en la informacion | Asistente conversacional general | Apache 2.0 | Hugging Face |

La comparativa con otros modelos especificos de resolucion de laberintos no esta disponible en la informacion proporcionada. Frente a su modelo base, el checkpoint ajustado sacrifica generalidad conversacional a cambio de especializacion en la tarea de navegacion por pasos y de servir como objeto de estudio de interpretabilidad.

## Limitaciones y advertencias

- Especializacion estrecha: el ajuste fino completo sobre laberintos sinteticos puede degradar las capacidades conversacionales generales del modelo base; no debe usarse como asistente general.
- Sesgos conocidos: no disponibles en la informacion proporcionada; al entrenarse solo con laberintos sinteticos generados por BFS, el modelo puede fallar ante distribuciones de laberintos distintas de las de entrenamiento (tamanos, formatos o reglas no vistas).
- Riesgo de alucinacion: en tareas de navegacion, el modelo puede emitir movimientos invalidos o inconsistentes con el historial; la verificacion contra el estado real del laberinto es responsabilidad del sistema que lo integra.
- Limitaciones de contexto e idioma: solo ingles; la longitud de contexto no esta documentada en la informacion disponible, aunque se hereda del modelo base.
- Restricciones de licencia: Apache 2.0, permite uso comercial, pero el modelo esta pensado para investigacion y no se ha validado en produccion.
- Caveats para produccion: checkpoint con 0 descargas y 0 likes en el momento de la consulta, sin benchmarks publicados; el autor lo publica como parte de una tesis, no como un modelo listo para despliegue.
- Los valores por defecto de generacion son los del checkpoint; conviene revisarlos antes de integrarlo en pipelines propios.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/DarioSynAbdula/qwen2.5-0.5b-maze-stepwise
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-0.5B-Instruct
- Repositorio de sondas lineales: `latent-maze-probes` (referenciado en la model card; no se proporciona URL en la informacion disponible)
- Tesis: *Analiza wewnętrznych reprezentacji modeli w zadaniach nawigacji przestrzennej*, Universidad Tecnologica de Varsovia (sin URL en la informacion disponible)
