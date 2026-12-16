# GCSA-AiLab/LFM3-1.7B-Uncensored-GGUF-Q8_0

## Resumen

LFM3-1.7B-Uncensored-GGUF-Q8_0 es una cuantización en formato GGUF (tipo Q8_0) del modelo base LiquidAI/LFM3-1.7B, publicada por el usuario GCSA-AiLab. Se trata de una variante "uncensored" (etiquetada como abliterix), es decir, con el comportamiento de rechazo modificado respecto al modelo original de LiquidAI. El modelo cuenta con 1.728.801.600 parámetros y está orientado al despliegue en el borde (edge-deployment) y a la generación de texto conversacional.

El repositorio contiene únicamente el archivo `LFM3-Q8_0.gguf` (aproximadamente 1.719 GiB), lo que lo hace adecuado para entornos con recursos limitados que requieran un runtime con soporte explícito para LFM3. El modelo declara soporte para chino (zh) e inglés (en) y se distribuye bajo la licencia LFM Open License v1.0.

Su relevancia radica en ofrecer una versión cuantizada y sin filtros de rechazo de un modelo pequeño (1.7B) para casos de uso donde se necesita control total sobre las respuestas generadas, aunque ello conlleva advertencias importantes sobre salvaguardas y seguridad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible |
| Parametros totales | 1.728.801.600 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q8_0 (GGUF) |
| Idiomas soportados | zh, en |
| Licencia | lfm-open-license-v1.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna del modelo base LiquidAI/LFM3-1.7B ni los datos de entrenamiento (número de tokens, composición del dataset, uso de RLHF/DPO). La model card únicamente indica que se trata de una cuantización Q8_0 del modelo original y que la evaluación de origen se realizó sobre el modelo BF16 original, no sobre esta exportación.

La modificación "uncensored" (etiquetada como abliterix) implica cambios en el comportamiento de rechazo del modelo, pero no se proporcionan detalles técnicos sobre el método empleado para dicha modificación. Tampoco se documentan innovaciones técnicas específicas como decodificación especulativa o atención lineal.

## Capacidades

- Generación de texto conversacional (pipeline: text-generation).
- Capacidad de mantener conversaciones multi-turno (etiqueta "conversational").
- Soporte multilingüe limitado a chino (zh) e inglés (en).
- Comportamiento de rechazo modificado (uncensored), lo que permite respuestas sin las restricciones de seguridad del modelo original.
- Compatibilidad con endpoints (etiqueta "endpoints_compatible").
- Orientado a despliegue en el borde (edge-deployment).
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, visión, audio ni modo de pensamiento.

## Casos de uso

- Generación de texto conversacional en dispositivos con recursos limitados: el modelo, al estar cuantizado en Q8_0 (aproximadamente 1.719 GiB), puede ejecutarse en entornos de borde con memoria reducida, ofreciendo respuestas conversacionales en inglés y chino.
- Investigación sobre comportamiento de modelos sin filtros: útil para estudiar cómo varía la calidad y la seguridad de las respuestas al eliminar los mecanismos de rechazo, comparando con el modelo base original.
- Prototipado rápido de asistentes conversacionales en inglés o chino: gracias a su tamaño reducido y formato GGUF, se puede integrar en runtimes ligeros para pruebas de concepto.
- Evaluación de cuantizaciones Q8_0: sirve como referencia para medir la pérdida de calidad respecto al modelo BF16 original en tareas concretas.
- Despliegue en entornos con restricciones de memoria: al caber en memoria de GPU de consumo, permite ejecutar inferencia local sin infraestructura de servidor.
- Generación de contenido creativo sin restricciones de rechazo: para aplicaciones donde el usuario necesita control total sobre el texto generado, asumiendo la responsabilidad sobre el contenido producido.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1.7-2 GB para el archivo Q8_0, más memoria adicional para el contexto y el runtime (no disponible cifra exacta).
- GPU recomendadas: no disponible; al ser un modelo de 1.7B en Q8_0, es compatible con GPU de consumo.
- Cabe en GPU de consumo: sí, previsiblemente en tarjetas con 4 GB o más de VRAM (no confirmado en la documentación).
- Opciones de despliegue: runtimes con soporte explícito para LFM3 (la model card menciona oMLX y advierte de que se necesita un runtime de texto con soporte explícito para LFM3). No se confirma compatibilidad con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| LFM3-1.7B-Uncensored-GGUF-Q8_0 | 1.728.801.600 | no disponible | lfm-open-license-v1.0 | GGUF Q8_0 | Variante uncensored cuantizada |
| LiquidAI/LFM3-1.7B | no disponible | no disponible | lfm-open-license-v1.0 | BF16 (original) | Modelo base sin modificar |
| Otros modelos de 1.7B | no disponible | no disponible | no disponible | no disponible | No se dispone de datos comparables |

No se dispone de información suficiente para una comparativa detallada con alternativas de la misma categoría.

## Limitaciones y advertencias

- La modificación del comportamiento de rechazo (uncensored) puede debilitar las salvaguardas del modelo; la model card advierte explícitamente de revisar la calidad y seguridad de las salidas para cada tarea.
- Riesgo de alucinación: no se documenta, pero es inherente a los modelos de lenguaje de este tamaño.
- Limitaciones de idioma: solo se declara soporte para chino e inglés; no hay evidencia de buen rendimiento en castellano.
- Restricciones de licencia: LFM Open License v1.0; es necesario revisar los términos para uso comercial y retener los avisos de licencia, copyright y atribución al redistribuir.
- La evaluación de origen se realizó sobre el modelo BF16 original, no sobre esta cuantización Q8_0; el rendimiento de esta exportación debe verificarse en las tareas propias.
- No se garantiza que un backend concreto (oMLX u otro) pueda ejecutar el modelo; es necesario un runtime con soporte explícito para LFM3.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica que no ha sido validado por la comunidad.
- No se debe usar el modelo para causar daño ni infringir la ley.

## Enlaces

- Hugging Face: https://huggingface.co/GCSA-AiLab/LFM3-1.7B-Uncensored-GGUF-Q8_0
- Modelo base: https://huggingface.co/LiquidAI/LFM3-1.7B
- Licencia: https://huggingface.co/GCSA-AiLab/LFM3-1.7B-Uncensored-GGUF-Q8_0/blob/main/LICENSE
- Documentación en inglés: https://huggingface.co/GCSA-AiLab/LFM3-1.7B-Uncensored-GGUF-Q8_0/blob/main/docs/en.md
- Documentación en chino simplificado: https://huggingface.co/GCSA-AiLab/LFM3-1.7B-Uncensored-GGUF-Q8_0/blob/main/docs/zh-CN.md
- Documentación en chino tradicional: https://huggingface.co/GCSA-AiLab/LFM3-1.7B-Uncensored-GGUF-Q8_0/blob/main/docs/zh-TW.md
- Documentación en japonés: https://huggingface.co/GCSA-AiLab/LFM3-1.7B-Uncensored-GGUF-Q8_0/blob/main/docs/ja.md
- Documentación en coreano: https://huggingface.co/GCSA-AiLab/LFM3-1.7B-Uncensored-GGUF-Q8_0/blob/main/docs/ko.md
- Documentación en francés: https://huggingface.co/GCSA-AiLab/LFM3-1.7B-Uncensored-GGUF-Q8_0/blob/main/docs/fr.md
- Documentación en portugués: https://huggingface.co/GCSA-AiLab/LFM3-1.7B-Uncensored-GGUF-Q8_0/blob/main/docs/pt.md
- Archivo GGUF: https://huggingface.co/GCSA-AiLab/LFM3-1.7B-Uncensored-GGUF-Q8_0/blob/main/LFM3-Q8_0.gguf
- Guía original: https://huggingface.co/GCSA-AiLab/LFM3-1.7B-Uncensored-GGUF/blob/0d4a72bead862f4d8af4b887877e41c0c9e616ef/README.md
- Archivos fuente: https://huggingface.co/GCSA-AiLab/LFM3-1.7B-Uncensored-GGUF/tree/0d4a72bead862f4d8af4b887877e41c0c9e616ef
