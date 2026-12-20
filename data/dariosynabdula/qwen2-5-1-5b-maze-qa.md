# DarioSynAbdula/qwen2.5-1.5b-maze-qa

## Resumen

`DarioSynAbdula/qwen2.5-1.5b-maze-qa` es un ajuste fino completo (SFT) de `Qwen/Qwen2.5-1.5B-Instruct` orientado a la resolucion de laberintos en rejilla mediante respuestas de tipo pregunta-respuesta. Lo desarrolla el autor DarioSynAbdula como parte de su tesis de ingenieria en la Universidad Tecnologica de Varsovia, centrada en analizar las representaciones internas de modelos de lenguaje pequenos en tareas de navegacion espacial.

El modelo recibe un laberinto descrito en el prompt en uno de cuatro formatos (`visual_grid`, `adjacency_list`, `affordance_list`, `alphamaze_tokens`) y devuelve un unico movimiento por peticion. La tarea es "stateless stepwise": no se conserva el historial de conversacion, de modo que cada paso se resuelve de forma aislada. Las respuestas de entrenamiento se generaron con busqueda en anchura (BFS) sobre laberintos sinteticos.

Su relevancia es fundamentalmente de investigacion en interpretabilidad: el ajuste permite estudiar como los datos de entrenamiento y el alcance de la tarea moldean las representaciones ocultas de un LLM pequeno. El repositorio se publica junto con el conjunto de sondas lineales `latent-maze-probes` entrenadas sobre los estados ocultos de este modelo. El checkpoint tiene 1.543.714.304 parametros y se distribuye en safetensors en bfloat16, con licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2) |
| Parametros totales | 1.543.714.304 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la model card (heredada del modelo base Qwen2.5-1.5B-Instruct) |
| Tipos de cuantizacion | no disponible (solo se indica almacenamiento en bfloat16; el entrenamiento se hizo en float32) |
| Idiomas soportados | en |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo parte de la arquitectura Qwen2 de 1.5B parametros en configuracion solo decoder, con mecanismos de atencion estandar del modelo base. Sobre esa base se aplico un ajuste fino supervisado completo (full SFT) con semilla de entrenamiento 42. El entrenamiento se realizo en precision float32 y el checkpoint se almacena en bfloat16, que es la precision con la que la tesis evaluo e inspecciono el modelo.

Los datos de entrenamiento son laberintos sinteticos en rejilla cuyas respuestas correctas se generaron mediante busqueda en anchura (BFS). La formulacion de la tarea es de un solo movimiento por peticion, sin memoria de pasos anteriores (stateless stepwise). El prompt admite cuatro representaciones del laberinto: `visual_grid`, `adjacency_list`, `affordance_list` y `alphamaze_tokens`. No se indica en la informacion disponible el numero de tokens de entrenamiento, la composicion exacta del dataset ni si se aplicaron etapas de RLHF o DPO adicionales.

## Capacidades

- Generacion de texto orientada a tareas de navegacion en laberintos de rejilla.
- Resolucion de un movimiento por peticion en cuatro formatos de entrada distintos: rejilla visual, lista de adyacencia, lista de affordances y tokens alphamaze.
- Razonamiento espacial de un solo paso guiado por respuestas generadas con BFS.
- Soporte de conversacion en formato chat (heredado del modelo base Instruct).
- Capacidad multilingue limitada al ingles segun los metadatos del modelo.
- No se documentan capacidades de tool calling, uso de agentes, vision, audio ni modo de razonamiento extendido en la informacion disponible.

## Casos de uso

- Investigacion en interpretabilidad: extraer estados ocultos del modelo y entrenar sondas lineales para analizar como se representan las estructuras de laberinto, en linea con el repositorio `latent-maze-probes`.
- Estudio comparado de formatos de prompt: evaluar si el modelo resuelve mejor laberintos presentados como rejilla visual frente a lista de adyacencia o lista de affordances, manteniendo constante el laberinto subyacente.
- Evaluacion de planificacion de un paso: usar el modelo como banco de pruebas para medir la precision de decisiones locales en tareas de navegacion sin memoria de historial.
- Generacion de datos sinteticos de navegacion: emplear el modelo ajustado para producir movimientos candidatos que luego se filtran con BFS y se comparan con la solucion optima.
- Analisis de sensibilidad a la representacion: comparar la precision del modelo entre los cuatro formatos de prompt para determinar que codificacion del espacio es mas robusta en modelos pequenos.
- Docencia y prototipado: servir como ejemplo reproducible de SFT completo sobre un modelo de 1.5B con licencia permisiva para experimentos academicos de bajo coste.
- Validacion de tecnicas de probing: usar el checkpoint como base fija mientras se varian las sondas lineales y se mide la separabilidad de estados ocultos por tipo de movimiento.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 3.1 GB en bfloat16 para los pesos; en cuantizacion de 8 bits se situaria en torno a 1.6 GB y en 4 bits alrededor de 0.9 GB, aunque el autor no publica variantes cuantizadas.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM para bfloat16, como RTX 3060, RTX 4060 o superiores; A100 y H100 son innecesarias para este tamano.
- Cabe en GPU de consumo: si, en tarjetas de 4 GB o mas en bfloat16 y en tarjetas de 8 GB con margen amplio para el contexto.
- Opciones de despliegue: transformers (libreria declarada), text-generation-inference (etiqueta `text-generation-inference` y `endpoints_compatible` en los metadatos); llama.cpp, Ollama o vLLM no estan documentados en la informacion disponible.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| qwen2.5-1.5b-maze-qa | 1.543.714.304 | no disponible | SFT para laberintos en rejilla | apache-2.0 | Hugging Face |
| Qwen/Qwen2.5-1.5B-Instruct | 1.5B | no disponible en esta ficha | Modelo base conversacional | apache-2.0 | Hugging Face |
| Alternativas especializadas en navegacion en rejilla | no disponible | no disponible | no disponible | no disponible | no disponible |

El unico comparable directo identificable en la informacion disponible es el modelo base `Qwen/Qwen2.5-1.5B-Instruct`, del que este checkpoint hereda arquitectura, tamano y licencia, y sobre el que se aplica el ajuste especifico de laberintos. No se dispone de datos de otros modelos especializados en la misma tarea para establecer una comparativa cuantitativa.

## Limitaciones y advertencias

- Tarea restringida: el modelo esta ajustado para devolver un unico movimiento por peticion en laberintos de rejilla; no se documenta su comportamiento en otras tareas.
- Sin memoria de conversacion: la formulacion stateless stepwise implica que el historial se borra entre pasos, por lo que no es adecuado para planificacion de multiples pasos en una sola sesion conversacional.
- Idioma: los metadatos solo declaran ingles; no hay evidencia de soporte multilingue.
- Riesgo de alucinacion: no se han publicado evaluaciones de fiabilidad ni tasas de error en la informacion disponible.
- Sesgos: no se documentan sesgos conocidos, pero el entrenamiento con laberintos sinteticos y BFS puede no reflejar distribuciones del mundo real.
- Restricciones de licencia: Apache 2.0, permisiva para uso comercial, heredada del modelo base; no se indican restricciones adicionales.
- Caveats para produccion: el modelo tiene 0 descargas y 0 likes en el Hub, se publica como artefacto de tesis y no se documentan pruebas de robustez, latencia ni despliegue en produccion.
- Precision: el checkpoint se almacena en bfloat16 aunque el entrenamiento fue en float32; no se publican variantes cuantizadas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/DarioSynAbdula/qwen2.5-1.5b-maze-qa
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct
- Repositorio de sondas lineales: `latent-maze-probes` (referenciado en la model card; no se proporciona URL en la informacion disponible)
