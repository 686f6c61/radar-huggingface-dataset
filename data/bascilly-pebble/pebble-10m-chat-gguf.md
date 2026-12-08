# bascilly-pebble/Pebble-10M-Chat-GGUF

## Resumen

Pebble-10M-Chat-GGUF es la version cuantizada en formato GGUF del modelo Pebble-10M-Chat, un modelo de generacion de texto de pequeno tamano (aproximadamente 11 millones de parametros) desarrollado por bascilly AI. Este repositorio concreto es un espejo oficial publicado por la suborganizacion bascilly-pebble en Hugging Face, que replica los pesos originales del modelo alojado en bascilly-ai/Pebble-10M-Chat-GGUF. El modelo emplea una arquitectura hibrida con una proporcion 3:1 entre capas Mamba2 y capas de atencion, lo que lo situa en la familia de modelos de espacio de estados combinados con transformer.

El modelo esta disenado exclusivamente para ingles y se distribuye bajo licencia Apache 2.0, lo que permite uso comercial sin restricciones adicionales. Su tamano reducido lo hace apto para entornos con recursos muy limitados, experimentacion educativa y despliegues en dispositivos de borde, aunque su capacidad de razonamiento y conocimiento factual sera necesariamente limitada en comparacion con modelos de mayor escala.

La relevancia de este lanzamiento radica en su caracter de espejo organizativo: la suborganizacion bascilly-pebble publica una copia del modelo original manteniendo la atribucion completa a bascilly AI. La informacion publica disponible sobre el modelo es escasa: la model card se limita a indicar el origen, la arquitectura hibrida y la licencia, sin detallar datos de entrenamiento, benchmarks ni capacidades especificas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Hibrida Mamba2:Attention en proporcion 3:1 |
| Parametros totales | 11.068.176 (aproximadamente 11 M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF (variantes concretas no disponibles) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (repo derivado de safetensors originales) |

## Arquitectura y entrenamiento

El modelo utiliza una arquitectura hibrida que combina capas Mamba2 con capas de atencion en una proporcion 3:1, es decir, tres capas Mamba2 por cada capa de atencion. Mamba2 es un modelo de espacio de estados estructurado que ofrece complejidad lineal en la longitud de secuencia, lo que en teoria permite manejar contextos largos con menor coste computacional que la atencion cuadratica clasica. La combinacion con capas de atencion puntuales busca retener la capacidad de modelado global que aporta el mecanismo de atencion.

No se dispone de informacion publica sobre el numero de tokens de entrenamiento, la composicion del dataset, el uso de tecnicas de alineacion como RLHF o DPO, ni sobre innovaciones adicionales como decodificacion especulativa. La model card del repositorio es un espejo y no incluye detalles tecnicos del proceso de entrenamiento; toda la atribucion y el credito corresponden a bascilly AI.

## Capacidades

- Generacion de texto en ingles: el modelo esta etiquetado como text-generation y orientado a conversacion (sufijo Chat).
- Conversacion multi-turno: el nombre del modelo sugiere un ajuste para dialogos, aunque no se detalla el formato de prompt.
- Arquitectura eficiente: la combinacion Mamba2/atencion reduce el coste computacional en secuencias largas frente a transformers puros.
- Soporte de tool calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: limitadas al ingles segun la etiqueta de idioma.
- Capacidades especiales (vision, audio, modo thinking): no disponibles.

## Casos de uso

- Experimentacion educativa con arquitecturas hibridas: el modelo permite estudiar en la practica como se comporta una mezcla 3:1 de Mamba2 y atencion en un tamano manejable, sin necesidad de infraestructura de gran escala.
- Despliegue en dispositivos de borde: con unos 11 millones de parametros, el modelo puede ejecutarse en microcontroladores o sistemas embebidos con memoria limitada, siempre que se disponga de una build GGUF adecuada.
- Prototipado rapido de pipelines de generacion de texto: sirve para validar integraciones con llama.cpp u otros runners GGUF antes de escalar a modelos mayores.
- Pruebas de cuantizacion y evaluacion de calidad: util como banco de pruebas para medir el impacto de distintas cuantizaciones GGUF en un modelo pequeno.
- Generacion de texto de relleno o plantillas: en aplicaciones donde se requiere texto sintetico simple y el coste por inferencia debe ser minimo.
- Investigacion sobre eficiencia de inferencia: la arquitectura Mamba2 permite medir throughput y latencia en CPU frente a modelos transformer de tamano comparable.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en la mayoria de cuantizaciones GGUF, dado el tamano de 11 millones de parametros (los pesos en FP16 ocuparian aproximadamente 22 MB).
- GPU recomendadas: cualquier GPU consumer moderna es sobredimensionada; el modelo puede ejecutarse en CPU sin dificultad.
- Cabe en GPU consumer: si, en practicamente cualquier GPU, e incluso en CPU y dispositivos embebidos.
- Opciones de despliegue: llama.cpp, Ollama y otros runners compatibles con GGUF. La etiqueta endpoints_compatible sugiere compatibilidad con endpoints de Hugging Face.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

No se dispone de datos de rendimiento ni de especificaciones detalladas (contexto, benchmarks) que permitan una comparativa rigurosa con alternativas. Como referencia estructural, podria compararse con otros modelos hibridos Mamba2/atencion de la familia Zamba o con modelos transformer minimos como TinyLlama en su variante mas pequena, pero no hay datos publicados que permitan afirmar superioridad o equivalencia.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Pebble-10M-Chat | ~11 M | no disponible | Apache 2.0 | Hugging Face (GGUF) |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Capacidad limitada: con aproximadamente 11 millones de parametros, el modelo no puede igualar el conocimiento factual ni el razonamiento de modelos de miles de millones de parametros; es probable que alucine con frecuencia en preguntas factuales.
- Solo ingles: no se garantiza un comportamiento correcto en castellano ni en otros idiomas.
- Informacion tecnica incompleta: se desconoce la longitud de contexto, el dataset de entrenamiento y el formato exacto de prompt, lo que dificulta su uso en produccion sin validacion previa.
- Es un espejo: el repositorio replica pesos de bascilly-ai; las actualizaciones y el soporte dependen del repositorio original.
- Licencia Apache 2.0: permite uso comercial, pero se recomienda mantener la atribucion a bascilly AI y revisar los terminos del modelo base.
- No apto para tareas de alta precision: no debe usarse en aplicaciones donde errores factuales tengan consecuencias graves (medicina, legal, finanzas) sin supervision humana.

## Enlaces

- Repositorio Hugging Face (espejo): https://huggingface.co/bascilly-pebble/Pebble-10M-Chat-GGUF
- Repositorio original: https://huggingface.co/bascilly-ai/Pebble-10M-Chat-GGUF
- Organizacion bascilly AI: https://huggingface.co/bascilly-ai
