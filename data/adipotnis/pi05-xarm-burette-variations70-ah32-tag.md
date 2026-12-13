# adipotnis/pi05-xarm-burette-variations70-ah32-tag

## Resumen

El modelo `pi05-xarm-burette-variations70-ah32-tag`, publicado por el usuario adipotnis en Hugging Face, es un modelo de robótica (pipeline `robotics`) orientado al control de un brazo robótico xArm en tareas de manipulación de una bureta. Por el nombre y la nomenclatura se trata de un fine-tuning derivado de la familia pi0 (Physical Intelligence), con variantes de entrenamiento sobre 70 configuraciones distintas y un parámetro de acción `ah32`. El repositorio contiene 3.616.757.520 parámetros en formato safetensors y ocupa 454,5 GB, lo que sugiere pesos en alta precisión (probablemente bf16/fp32) de un modelo de política visión-lenguaje-acción de tamaño medio-grande.

El modelo resuelve el problema de generar acciones de control robótico a partir de observaciones visuales e instrucciones, dentro de un entorno experimental concreto (bureta sobre xArm). Su relevancia es acotada: no es un modelo de propósito general, sino una política especializada con acceso restringido, sin licencia declarada ni idiomas especificados, y sin descargas ni likes en el momento de la consulta. La información pública disponible es mínima, por lo que muchos campos de esta ficha se marcan como "no disponible".

No se dispone de model card, paper asociado ni documentación técnica accesible en la información proporcionada. Cualquier uso en producción requeriría contactar con el autor y aceptar las condiciones de acceso en Hugging Face.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | no disponible (presumiblemente política visión-lenguaje-acción de la familia pi0, sin confirmar) |
| Parámetros totales | 3.616.757.520 |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

No se ha publicado información sobre la arquitectura en la información disponible. El identificador sugiere una base pi0 (modelo de política para robótica de Physical Intelligence), pero no se confirma en la documentación accesible. El sufijo `ah32` podría referirse a la dimensión del espacio de acciones o al horizonte de acción, y `variations70` a un conjunto de 70 variaciones de la tarea de manipulación de bureta, pero son inferencias no verificadas.

Tampoco se dispone de datos sobre el número de tokens de entrenamiento, la composición del dataset, si se aplicó RLHF/DPO ni sobre innovaciones técnicas concretas (decodificación especulativa, atención lineal, flow matching, etc.). El tamaño del repositorio (454,5 GB) es coherente con pesos en alta precisión y posiblemente múltiples checkpoints, pero no se puede confirmar su contenido exacto.

## Capacidades

- Generación de acciones de control robótico a partir de observaciones (presumiblemente visión) e instrucciones, según el pipeline `robotics` declarado.
- Manipulación específica de una bureta sobre un brazo xArm, con variaciones de la tarea (`variations70`).
- No se dispone de información sobre tool calling, function calling ni soporte de agentes multi-paso.
- Capacidades multilingües: no disponibles.
- Capacidades especiales (modo thinking, visión, audio): no disponibles; la visión es plausible por el dominio robótico, pero no está confirmada.

## Casos de uso

- Automatización de laboratorio: el modelo podría emplearse para controlar un xArm en la manipulación de buretas en entornos de química analítica, siempre que el entorno coincida con el de entrenamiento.
- Investigación en políticas robóticas: sirve como checkpoint de referencia para comparar variantes de fine-tuning sobre la misma tarea.
- Reproducción de experimentos: útil para replicar resultados de entrenamiento con 70 variaciones de la tarea, si el autor publica la configuración.
- Evaluación de robustez: permite medir el comportamiento ante variaciones de posición y orientación de la bureta dentro del conjunto entrenado.
- Base para nuevo fine-tuning: al ser safetensors y estar en acceso restringido, puede servir de punto de partida para adaptaciones a tareas similares previa autorización.
- Docencia e investigación académica: como ejemplo de política especializada en robótica de manipulación, con las limitaciones de acceso y licencia que ello implica.

En todos los casos, la idoneidad depende de que el entorno físico y la tarea coincidan con los del entrenamiento; no hay evidencia de generalización a otras tareas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con 3.616.757.520 parámetros, en bf16 se requieren aproximadamente 7,2 GB solo para pesos; en fp32, unos 14,5 GB. A ello hay que sumar memoria para activaciones y observaciones visuales, no cuantificada.
- GPU recomendadas: no disponible. Por tamaño, una GPU con 24 GB (RTX 4090, A10G, L4) podría alojar los pesos en bf16, pero no se confirma compatibilidad ni frameworks.
- ¿Cabe en GPU de consumo? Probablemente sí en términos de pesos (RTX 4090 de 24 GB), pero sin datos de activaciones ni de pipeline de inferencia no se puede garantizar.
- Opciones de despliegue: no disponible (no se confirma soporte de vLLM, llama.cpp, Ollama ni TGI; al ser un modelo de robótica, probablemente requiera un stack específico de políticas).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| pi05-xarm-burette-variations70-ah32-tag | 3.616.757.520 | no disponible | no disponible | Acceso restringido (gated) |
| pi0 (Physical Intelligence) | no disponible en la información | no disponible | no disponible | No verificado |
| Alternativas de robótica comparables | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos suficientes para una comparativa rigurosa con alternativas de la misma categoría.

## Limitaciones y advertencias

- Acceso restringido: requiere aceptar condiciones en Hugging Face; no es de descarga libre.
- Licencia no declarada: no se puede determinar si el uso comercial está permitido; en ausencia de licencia, debe asumirse restricción.
- Especialización extrema: entrenado para una tarea concreta (bureta sobre xArm); no se espera generalización fuera de ese dominio.
- Sin model card ni documentación: no hay información sobre sesgos, alucinación ni límites de contexto.
- Idiomas no especificados: no se puede evaluar el soporte multilingüe.
- Riesgo de sobreajuste a las 70 variaciones de entrenamiento; comportamiento fuera de distribución desconocido.
- Sin benchmarks publicados: no hay evidencia cuantitativa de rendimiento frente a alternativas.
- Repositorio de gran tamaño (454,5 GB): requiere almacenamiento y ancho de banda considerables para su descarga.
- Fecha de creación y actualización en 2026: verificar la vigencia y el estado del repositorio antes de usarlo.

## Enlaces

- Hugging Face: https://huggingface.co/adipotnis/pi05-xarm-burette-variations70-ah32-tag
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la información disponible.
