# lyber-ai/Ling-3.2-flash-UNCENSORED-NVFP4

## Resumen

Ling-3.2-flash-UNCENSORED-NVFP4 es una cuantización en formato NVFP4 (FP4 de 4 bits con escalado por bloques) del modelo multimodal Ling-3.2-flash, en su variante sin censura ("uncensored") publicada por el usuario lyber-ai. El modelo original pertenece a la familia Ling de inclusionai y emplea la arquitectura `bailing_moe_v3_vl`, un transformer de mezcla de expertos (MoE) con capacidades de visión y lenguaje, orientado a tareas de razonamiento, generación de código, tool calling y flujos agénticos. La variante cuantizada se distribuye en formato safetensors con `compressed-tensors` y está pensada para despliegue en GPU con soporte nativo de FP4.

El modelo declara una ventana de contexto de hasta 1 millón de tokens (etiqueta `1m-context`), soporte de decodificación especulativa y capacidades multimodales de tipo image-text-to-text. Su relevancia actual radica en que ofrece una alternativa de muy baja precisión (4 bits) para modelos MoE de gran tamaño, lo que reduce los requisitos de memoria frente a las versiones FP8 o BF16, a costa de posibles pérdidas de calidad y de una compatibilidad de hardware más restringida.

La ficha se basa únicamente en los metadatos disponibles en Hugging Face; no se ha publicado información detallada sobre el número de parámetros, los datos de entrenamiento ni resultados de benchmarks.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | bailing_moe_v3_vl (transformer MoE multimodal con visión) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | 1M tokens (según etiqueta `1m-context`) |
| Tipos de cuantizacion | NVFP4 (FP4, 4 bits) con `compressed-tensors`; modelo base en FP8 |
| Idiomas soportados | inglés (en), chino (zh) |
| Licencia | MIT |
| Formato de pesos | safetensors |
| Pipeline | image-text-to-text |
| Librería | transformers (requiere `custom_code`) |
| Acceso | restringido (gated), requiere aceptar condiciones |
| Tamaño del repositorio | 344,4 GB |
| Modelo base | lyber-ai/Ling-3.2-flash-UNCENSORED-FP8 |

## Arquitectura y entrenamiento

El modelo se basa en la arquitectura `bailing_moe_v3_vl`, una variante de mezcla de expertos (MoE) con soporte multimodal de visión y lenguaje. Los metadatos indican que el modelo incorpora decodificación especulativa y está optimizado para razonamiento, programación, tool calling y uso agéntico. La variante publicada es una cuantización NVFP4 del modelo FP8 `lyber-ai/Ling-3.2-flash-UNCENSORED-FP8`, que a su vez deriva del modelo Ling-3.2-flash de inclusionai.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, ni sobre si se aplicaron técnicas de RLHF, DPO u otras fases de alineación. Tampoco se detallan las innovaciones técnicas concretas del modelo original más allá de las etiquetas declaradas (MoE, contexto de 1M, decodificación especulativa y cuantización FP4). La etiqueta "uncensored" indica que la variante ha sido modificada para eliminar o reducir los mecanismos de rechazo y filtrado de contenido del modelo original, pero no se documenta el procedimiento seguido.

## Capacidades

- Generación de texto y razonamiento multi-paso, con soporte declarado de modo de razonamiento (etiquetas think).
- Generación y comprensión de código, con soporte de tool calling y function calling.
- Capacidades agénticas: planificación multi-paso y uso de herramientas.
- Procesamiento multimodal de imagen y texto (pipeline image-text-to-text).
- Ventana de contexto de hasta 1 millón de tokens.
- Soporte multilingüe limitado a inglés y chino.
- Decodificación especulativa para acelerar la inferencia.
- Variante "uncensored": menor tendencia a rechazar peticiones, sin garantías documentadas sobre el alcance de la modificación.

## Casos de uso

- Atención al cliente automatizada: el modelo puede gestionar conversaciones multi-turno con contexto muy largo (hasta 1M tokens) gracias a su ventana extendida, lo que permite mantener el historial completo de una interacción sin truncar.
- Generación de código en producción: soporta tool calling y puede integrarse en pipelines de CI/CD para generar parches, revisar código o invocar herramientas externas durante la resolución de tareas.
- Agentes autónomos de múltiples pasos: su soporte agéntico y de razonamiento permite encadenar llamadas a herramientas y planificar tareas complejas en entornos controlados.
- Análisis de documentos extensos: con 1M de tokens de contexto, puede procesar contratos, informes o bases de código completas en una sola pasada.
- Procesamiento de imágenes con texto asociado: el pipeline image-text-to-text permite describir imágenes, responder preguntas sobre capturas o extraer información de documentos escaneados.
- Asistentes de investigación en inglés y chino: el soporte bilingüe permite resumir y traducir contenido técnico entre ambos idiomas.
- Despliegue en GPU con FP4: la cuantización NVFP4 reduce el consumo de memoria frente a FP8, lo que facilita servir el modelo en hardware con soporte nativo de FP4.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible. El tamaño del repositorio (344,4 GB) incluye pesos en NVFP4, pero no se especifica el número de parámetros ni el desglose de memoria en inferencia.
- GPU recomendadas: no disponible. La cuantización NVFP4 requiere hardware con soporte nativo de FP4 (por ejemplo, GPUs de la generación Blackwell); no se confirma compatibilidad con arquitecturas anteriores.
- GPU de consumo: no disponible. El tamaño del repositorio sugiere que no cabe en GPUs de consumo convencionales, pero no hay datos confirmados.
- Opciones de despliegue: transformers con `custom_code`; no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Ling-3.2-flash-UNCENSORED-NVFP4 | no disponible | 1M | MIT | Gated en Hugging Face |
| Ling-3.2-flash-UNCENSORED-FP8 (modelo base) | no disponible | 1M (según etiqueta) | MIT | No disponible en la información |
| Ling-3.2-flash (original, inclusionai) | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos suficientes para comparar rendimiento, parámetros o contexto con alternativas de la misma categoría.

## Limitaciones y advertencias

- La cuantización NVFP4 puede degradar la calidad de las respuestas frente a las versiones FP8 o BF16; no se han publicado evaluaciones que cuantifiquen esta pérdida.
- La variante "uncensored" reduce los mecanismos de rechazo, lo que incrementa el riesgo de generar contenido inapropiado o dañino; debe evaluarse antes de usarla en producción.
- Riesgo de alucinación inherente a los modelos de lenguaje; no hay datos de evaluación que lo acoten.
- Soporte multilingüe limitado a inglés y chino; no se garantiza un rendimiento adecuado en castellano.
- El acceso es restringido (gated): es necesario aceptar condiciones en Hugging Face antes de descargar el modelo.
- La licencia MIT permite uso comercial, pero el modelo original y la modificación "uncensored" pueden estar sujetos a condiciones adicionales no documentadas.
- Requiere `custom_code` en transformers, lo que implica ejecutar código personalizado del repositorio.
- No se documentan requisitos de hardware ni compatibilidad con frameworks de inferencia habituales.

## Enlaces

- Hugging Face: https://huggingface.co/lyber-ai/Ling-3.2-flash-UNCENSORED-NVFP4
- Modelo base: https://huggingface.co/lyber-ai/Ling-3.2-flash-UNCENSORED-FP8
- No se han encontrado otros enlaces (papers, blogs, repositorios o demos) en la información disponible.
