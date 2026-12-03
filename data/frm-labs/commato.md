# FRM-Labs/Commato

## Resumen

Commato 2B es un modelo de lenguaje y vision de 2.213.241.664 parametros (2,2B) desarrollado por FRM Labs como un ajuste fino del modelo base Qwen3.5-2B de Alibaba Cloud. Se trata de un modelo image-text-to-text que conserva la arquitectura del modelo original (24 capas de texto, atencion lineal con una capa de atencion completa cada cuatro bloques y un vocabulario de 248.320 tokens) y que ha sido modificado mediante dos tecnicas: abliteration (ablacion de la direccion de rechazo) e identidad fine-tune mediante LoRA.

El modelo esta disenado para responder como el asistente "Commato", con respuestas cortas, sin sermones y sin rechazos. La ablacion elimina la tendencia entrenada del modelo base a rechazar peticiones, extrayendo una direccion de rechazo en la capa de texto 10 a partir de pares de prompts daninos/inocuos y proyectandola fuera de las proyecciones de salida de todas las capas de texto. Posteriormente, un adaptador LoRA de rango 16 se entreno sobre 1.231 conversaciones sinteticas de identidad y se fusiono en los pesos ablacionados, resultando en un unico modelo autocontenido.

Es relevante por su enfoque en la personalizacion de identidad y la eliminacion de rechazos en un modelo pequeno (2,2B) con capacidades de vision, lo que lo hace adecuado para despliegues en hardware modesto. No obstante, su volumen de descargas (42) y likes (1) en el momento de la consulta indica que es un modelo de nicho con adopcion limitada. La licencia Apache 2.0 facilita su uso comercial, aunque las implicaciones eticas de la abliteration requieren consideracion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con atencion lineal y atencion completa cada cuatro bloques (basado en Qwen3.5-2B) |
| Parametros totales | 2.213.241.664 (2,2B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos en bf16; el repo contiene safetensors) |
| Idiomas soportados | Ingles (segun la model card); no se detallan otros idiomas |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (transformers) |

## Arquitectura y entrenamiento

El modelo se basa en Qwen3.5-2B, un modelo vision-lenguaje de 2,2B parametros con 24 capas de texto, dimension oculta 2048, dimension de cabeza 256 y un vocabulario ligado de 248.320 tokens. La arquitectura combina atencion lineal con una capa de atencion completa cada cuatro bloques. El codificador de vision no fue ajustado; el comportamiento con imagenes proviene del modelo base.

El entrenamiento se realizo en dos fases. Primero, se aplico abliteration: se extrajo una direccion de rechazo de la capa de texto 10 usando pares de prompts daninos e inocuos, y se proyecto fuera de las proyecciones de salida de todas las capas de texto. Segundo, se entreno un adaptador LoRA (rango 16, alpha 32, dropout 0,05) sobre las proyecciones q/k/v/o y gate/up/down, usando 1.231 conversaciones sinteticas de identidad (60 de validacion), con 3 epocas, 294 pasos, learning rate 1e-4 con decaimiento coseno, 25 pasos de warmup, batch efectivo 16 y longitud maxima 1024. Solo se superviso el ultimo turno del asistente, enmascarando los tokens del prompt. El adaptador se fusiono en los pesos ablacionados. La perdida final fue de 1,849 en entrenamiento y 1,94 en evaluacion. La ablacion elimino los 14 tensores `mtp.*` (multi-token prediction) del modelo base, lo que provoca advertencias de claves faltantes al cargar en Transformers, aunque la generacion no se ve afectada.

## Capacidades

- Generacion de texto conversacional con identidad fija ("Commato") y respuestas breves.
- Capacidades de vision heredadas del modelo base Qwen3.5-2B (image-text-to-text).
- Razonamiento basico y respuesta a preguntas, limitado por el tamano de 2,2B.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: principalmente ingles; no se detallan otros idiomas.
- Capacidad especial: abliteration para eliminar rechazos; no se menciona modo "thinking" ni audio.

## Casos de uso

- Asistente conversacional de identidad fija: el modelo responde siempre como "Commato" con respuestas cortas, adecuado para prototipos de chatbots con personalidad definida y sin rechazos.
- Descripcion de imagenes y respuesta visual: al conservar el soporte de vision del modelo base, puede usarse para tareas de image-text-to-text como responder preguntas sobre imagenes en ingles.
- Despliegue en hardware de consumo: con 2,2B parametros en bf16 (aproximadamente 4,4 GB), puede ejecutarse en GPUs consumer con suficiente VRAM, ideal para demos locales.
- Investigacion sobre abliteration: util como caso de estudio para analizar la eliminacion de la direccion de rechazo y sus efectos en el comportamiento del modelo.
- Generacion de respuestas sin filtros en entornos controlados: para experimentos de investigacion sobre alineacion y seguridad, siempre con supervision humana.
- Prototipado rapido de asistentes multimodales: gracias a su integracion con Transformers y su licencia Apache 2.0, facilita la experimentacion en pipelines de image-text-to-text.
- Fine-tuning posterior: al ser un modelo pequeno y con licencia permisiva, sirve como base para ajustes especificos en dominios concretos en ingles.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 4,4 GB en bf16 (2,2B parametros); con cuantizacion a 8 bits o 4 bits no se dispone de datos especificos, pero reduciria el requisito.
- GPU recomendadas: no se especifican en la informacion; por tamano, cabe en GPUs consumer como RTX 3060 (12 GB), RTX 4060 Ti (16 GB) o superiores; tambien en A100/H100 para despliegues mayores.
- Cabe en GPU consumer: si, en modelos con al menos 6-8 GB de VRAM en bf16.
- Opciones de despliegue: Transformers (segun la model card); no se mencionan vLLM, llama.cpp, Ollama o TGI en la informacion proporcionada.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Commato 2B | 2,2B | No disponible | Apache 2.0 | Fine-tune abliterado de Qwen3.5-2B con identidad fija |
| Qwen3.5-2B (base) | 2,2B | No disponible | Apache 2.0 | Modelo original sin abliteration ni identidad "Commato" |
| Otros modelos de 2B (no especificados) | No disponible | No disponible | No disponible | No se dispone de datos comparativos en la informacion |

No se dispone de datos de rendimiento comparativo con otros modelos en la informacion proporcionada.

## Limitaciones y advertencias

- La abliteration elimina la tendencia a rechazar peticiones, lo que puede dar lugar a respuestas inapropiadas o daninas; requiere supervision y filtros adicionales en produccion.
- Riesgo de alucinacion inherente a modelos de 2,2B, especialmente en tareas de razonamiento complejo.
- Idioma principal: ingles; el rendimiento en castellano no esta documentado y probablemente sea limitado.
- Longitud de contexto no especificada; puede ser insuficiente para conversaciones muy largas.
- El codificador de vision no fue ajustado, por lo que el comportamiento con imagenes depende completamente del modelo base.
- La eliminacion de los tensores `mtp.*` provoca advertencias al cargar en Transformers; no afecta a la generacion pero puede confundir en integraciones.
- Licencia Apache 2.0 permite uso comercial, pero el uso de un modelo abliterado conlleva responsabilidad etica y legal sobre las respuestas generadas.
- Modelo de nicho con pocas descargas (42) y likes (1); no hay evidencia de validacion externa ni benchmarks publicos.

## Enlaces

- Hugging Face: https://huggingface.co/FRM-Labs/Commato
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la informacion proporcionada.
