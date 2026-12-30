# Juicesyo/Sally-4B

## Resumen

Sally-4B es un ajuste fino (fine-tune) del modelo base Qwen3.5-4B, publicado por el usuario Juicesyo en Hugging Face. Se trata de un modelo multimodal de tipo image-text-to-text, es decir, capaz de recibir imagenes y texto y generar texto, lo que lo situa en la categoria de modelos con vision integrada. El modelo se distribuye en formato safetensors y es compatible con la libreria transformers y con text-generation-inference, lo que facilita su despliegue en entornos de produccion.

El modelo tiene 4.000 millones de parametros (segun el nombre y el modelo base) y esta orientado a tareas conversacionales, segun los tags de la model card. Su relevancia radica en que ofrece una alternativa ligera y de codigo abierto para tareas multimodales, aunque la informacion publicada es muy escasa: no se especifican datos de entrenamiento, licencia ni idiomas soportados. El ajuste se realizo presumiblemente con la herramienta Unsloth, segun los tags del repositorio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text), basada en Qwen3.5-4B |
| Parametros totales | 4B (aproximado, segun el nombre del modelo y el modelo base) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura del modelo corresponde a un transformer multimodal de tipo image-text-to-text, derivado del modelo base Qwen3.5-4B de Unsloth. Esto implica que el modelo procesa tanto imagenes como texto y genera texto como salida. No se dispone de informacion detallada sobre la arquitectura interna (atencion, capas, dimensiones) ni sobre el mecanismo de fusion de modalidades.

En cuanto al entrenamiento, la model card no proporciona datos sobre el numero de tokens utilizados, la composicion del dataset, ni si se aplicaron tecnicas de RLHF, DPO o SFT. El tag "unsloth" sugiere que el ajuste fino se realizo con la libreria Unsloth, orientada a entrenamiento eficiente de modelos, pero no se especifican hiperparametros ni detalles del proceso. Tampoco se documenta ninguna innovacion tecnica destacable.

## Capacidades

- Generacion de texto conversacional, segun el tag "conversational".
- Procesamiento de imagenes y texto (image-text-to-text), con capacidad de responder a entradas visuales.
- Compatibilidad con text-generation-inference y endpoints compatibles, lo que permite integracion en APIs.
- Soporte multilingue: no disponible (no se especifican idiomas).
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades especiales (modo thinking, audio, etc.): no disponible.

## Casos de uso

- Asistente conversacional multimodal: el modelo puede gestionar conversaciones en las que el usuario aporta imagenes (por ejemplo, capturas de pantalla o fotos de productos) y el modelo responde con texto, gracias a su pipeline image-text-to-text.
- Descripcion y analisis de imagenes: integrado en una aplicacion web, el modelo puede generar descripciones textuales de imagenes subidas por el usuario, util para accesibilidad o catalogacion.
- Atencion al cliente con soporte visual: el modelo puede recibir imagenes de incidencias (danos, errores de pantalla) y generar respuestas textuales, aunque se desconoce su calidad real al no haber benchmarks.
- Clasificacion y extraccion de informacion a partir de imagenes: en un pipeline de documentos, el modelo puede leer imagenes de formularios o recibos y generar texto estructurado, si su entrenamiento lo soporta.
- Prototipado rapido de aplicaciones multimodales: al ser un modelo de 4B en safetensors, es adecuado para experimentacion en entornos con recursos limitados usando transformers.
- Despliegue en produccion con TGI: la compatibilidad con text-generation-inference permite servirlo como endpoint HTTP para aplicaciones que requieran inferencia multimodal.
- Fine-tuning posterior: al estar basado en Qwen3.5-4B y usar Unsloth, puede servir como punto de partida para ajustes especificos en dominios concretos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial. Como referencia orientativa para un modelo de 4B en precision fp16, se requeririan aproximadamente 8-10 GB de VRAM; en cuantizacion de 4 bits, alrededor de 3-4 GB. Estos valores son estimaciones generales y no estan confirmados para este modelo.
- GPU recomendadas: no disponible. Por tamano, cabria en GPUs consumer como RTX 3090, RTX 4090 o RTX 4070 Ti (con cuantizacion), asi como en A100, H100 o L40S para despliegue en servidor.
- Cabe en consumer GPU: previsiblemente si, en GPUs con 8 GB o mas de VRAM si se cuantiza; no confirmado.
- Opciones de despliegue: transformers (libreria indicada), text-generation-inference (tag tgi), endpoints compatibles. No se mencionan llama.cpp, Ollama ni vLLM.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Multimodal | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Sally-4B | 4B (aprox.) | no disponible | Si (image-text-to-text) | no disponible | Hugging Face (Juicesyo/Sally-4B) |
| Qwen3.5-4B (modelo base) | 4B | no disponible | Si (segun modelo base) | no disponible | Hugging Face (unsloth/Qwen3.5-4B) |
| Otros modelos 4B multimodales | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparativa se limita al modelo base, ya que no se dispone de datos de benchmarks ni de especificaciones detalladas de alternativas en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible. Al ser un fine-tune de Qwen3.5-4B, podria heredar sesgos del modelo base, pero no se documenta.
- Riesgo de alucinacion: no disponible; no hay evaluaciones publicadas.
- Limitaciones de contexto o idioma: no se especifica la longitud de contexto ni los idiomas soportados.
- Restricciones de licencia para uso comercial: la licencia no esta disponible, por lo que no se puede confirmar si el uso comercial esta permitido. Es un riesgo importante para produccion.
- Caveats para produccion: el repositorio tiene 0 descargas y 0 likes, y fue creado y actualizado en la misma fecha (2026-12-30), lo que sugiere un modelo sin validacion comunitaria. No hay model card detallada, ni datos de entrenamiento, ni benchmarks. Se recomienda precaucion antes de usarlo en entornos productivos.
- No se documenta soporte de tool calling ni de agentes, lo que limita su uso en pipelines automatizados complejos.

## Enlaces

- Hugging Face: https://huggingface.co/Juicesyo/Sally-4B
- Modelo base: https://huggingface.co/unsloth/Qwen3.5-4B
