# GCSA-AiLab/LFM3-1.7B-Uncensored-BF16

## Resumen

LFM3-1.7B-Uncensored-BF16 es una variante "uncensored" (abliterada) del modelo LiquidAI/LFM3-1.7B, publicada por GCSA-AiLab. El modelo base es un transformer hibrido de 1,73 mil millones de parametros disenado por Liquid AI para despliegue en el borde (edge) y agentes locales, con una ventana de contexto de 262.144 tokens compartida entre entrada y salida. La modificacion consiste en una ablacion de direcciones de rechazo (tag `abliterix`) orientada a reducir las negativas del modelo original, exportada en BF16.

El modelo resuelve tareas acotadas de generacion de texto, extraccion de campos estructurados y llamadas a herramientas en entornos con recursos limitados. Su interes actual radica en combinar un contexto muy largo (256K) con un tamano pequeno (1,73B) y soporte nativo de tool calling y salida estructurada, lo que permite ejecutarlo en GPU de consumo o incluso en CPU con cuantizacion.

La ficha se centra en la variante BF16 publicada por GCSA-AiLab; los datos de arquitectura y contexto provienen de las especificaciones del modelo original de LiquidAI.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrido: 24 capas con 13 convoluciones cortas con compuerta (gated short convolutions), 5 capas de atencion de ventana deslizante y 6 capas de atencion global |
| Parametros totales | 1.728.801.536 (1,73B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 262.144 tokens (256K), compartida entre entrada y salida |
| Tipos de cuantizacion | BF16 (version publicada); no se documentan otras cuantizaciones en esta ficha |
| Idiomas soportados | zh, en (el modelo original declara soporte para 16 idiomas) |
| Licencia | lfm-open-license-v1.0 (etiquetada como "other" en el Hub) |
| Formato de pesos | safetensors (transformers); tamano del repo 3,5 GB (3,237 GiB de archivos de modelo) |

## Arquitectura y entrenamiento

La arquitectura es un transformer hibrido de 24 capas que alterna tres tipos de bloque: 13 convoluciones cortas con compuerta, 5 capas de atencion de ventana deslizante y 6 capas de atencion global. Esta mezcla reduce el coste computacional frente a un transformer de atencion completa, manteniendo una ventana de contexto de 262.144 tokens compartida entre entrada y salida. El modelo original de Liquid AI se entreno con soporte explicito para uso de herramientas y salida estructurada, y puede ajustarse con datos de dominio para terminologia y formatos especificos.

La variante Uncensored aplica una tecnica de ablacion (etiquetada `abliterix`) sobre el modelo base BF16 para reducir las negativas. Segun la model card, sobre un conjunto fijo de 100 prompts de Abliterix el modelo original rechazo 15; no se indica la tasa de rechazo de la variante exportada. En 100 prompts benignos separados se comparo la distribucion de siguiente token a vocabulario completo en una posicion por prompt: la KL media entre el original y el exportado fue de aproximadamente 0,022028. Esta metrica mide divergencia de distribucion en una posicion, no diferencias en respuestas completas ni el porcentaje de capacidad retenida. No se documentan datos de entrenamiento (numero de tokens, composicion del dataset, RLHF/DPO) en la informacion disponible.

## Capacidades

- Generacion de texto conversacional en chino e ingles (el modelo original declara 16 idiomas).
- Extraccion de campos y generacion de salida estructurada (JSON) a partir de conversaciones o texto.
- Llamada a herramientas (tool calling / function calling) con argumentos que coinciden con una definicion de funcion.
- Razonamiento en tareas acotadas; la model card advierte que puede tener dificultades con razonamiento multi-paso complejo o programacion autonoma.
- Ventana de contexto de 256K tokens, adecuada para documentos largos o historiales extensos.
- Ajuste fino sobre datos de dominio para terminologia y formatos especificos.
- Reduccion de negativas respecto al modelo original (variante "uncensored" via ablacion).

## Casos de uso

- Extraccion de campos estructurados: el modelo convierte texto libre en JSON con claves definidas (por ejemplo, propietario, tarea y fecha limite de una lista de encargos), usando `null` para valores ausentes. Su tamano permite ejecutarlo en local y la salida estructurada lo hace apto para pipelines de datos.
- Agentes locales en el borde: con 1,73B de parametros y contexto de 256K, puede gestionar bucles de tool calling en dispositivos con recursos limitados, como un asistente de escritorio que invoca funciones de calendario o ficheros.
- Atencion al cliente automatizada: la ventana de 256K permite mantener historiales multi-turno largos y documentacion de producto en el mismo contexto, con respuestas en chino o ingles.
- Clasificacion y enrutado de conversaciones: extrae intencion y campos clave de un dialogo para dirigirlo a un flujo posterior, aprovechando el entrenamiento en salida estructurada.
- Generacion asistida en dominios regulados con ajuste fino: la licencia y el modelo base permiten afinar sobre terminologia propia; la variante uncensored reduce negativas en dominios sensibles (seguridad, salud, legal) siempre que se asuma la responsabilidad editorial.
- Prototipado de pipelines de function calling: su soporte de argumentos compatibles con definiciones de funcion lo hace util para validar esquemas de herramientas antes de pasar a modelos mayores.
- Procesamiento de documentos largos en local: resumen o extraccion sobre contratos o informes de hasta 256K tokens sin enviar datos a la nube.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

La model card solo reporta dos metricas de la evaluacion de la ablacion: tasa de rechazo de 15 sobre 100 prompts en el modelo original (Abliterix) y una KL media de aproximadamente 0,022028 entre el original y el exportado en 100 prompts benignos (una posicion por prompt). No se proporcionan MMLU, HumanEval, GSM8K ni comparativas con otros modelos.

## Requisitos de hardware

- VRAM estimada en BF16: aproximadamente 3,5 GB solo para pesos (1,73B x 2 bytes), mas memoria para KV cache y activaciones; con contexto de 256K la memoria de atencion crece de forma significativa y depende del runtime.
- GPU recomendadas: cualquier GPU con al menos 6-8 GB de VRAM para BF16 en contextos moderados (RTX 3060 12 GB, RTX 4070, RTX 4090); A100/H100 para contextos muy largos o alto throughput.
- Cabe en GPU de consumo: si, en tarjetas con 6-8 GB o mas en BF16; con cuantizacion a 8 o 4 bits (no publicada en esta ficha) cabria en GPUs de 4 GB.
- Opciones de despliegue: transformers (libreria declarada), runtimes que soporten la arquitectura `lfm3` y BF16; no se confirma soporte de vLLM, llama.cpp, Ollama o TGI en la informacion disponible.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| LFM3-1.7B-Uncensored-BF16 (este) | 1,73B | 262.144 | lfm-open-license-v1.0 | Variante abliterada del LFM3-1.7B, BF16 |
| LiquidAI/LFM3-1.7B | 1,73B | 262.144 | lfm-open-license-v1.0 | Modelo base original, sin ablacion |
| Alternativas de ~1-2B (p. ej. familias Qwen, Llama) | no disponible | no disponible | no disponible | No se dispone de datos comparativos en la informacion proporcionada |

No se dispone de resultados de benchmarks que permitan comparar el rendimiento frente a alternativas de la misma categoria.

## Limitaciones y advertencias

- La ablacion reduce negativas pero no elimina sesgos: el modelo puede producir contenido inapropiado o danino sin las salvaguardas del original; el despliegue en produccion requiere filtros propios.
- Riesgo de alucinacion: la model card recomienda incluir material de referencia en tareas intensivas en conocimiento y advierte que el modelo puede fallar en razonamiento multi-paso complejo o programacion autonoma.
- La metrica KL de 0,022028 mide divergencia en una sola posicion por prompt, no la capacidad retenida ni la calidad de las respuestas completas.
- La tasa de rechazo reportada (15/100) corresponde al modelo original, no a la variante exportada.
- Idiomas: la ficha declara zh y en; el modelo original declara 16 idiomas, pero el soporte real de la variante no esta verificado.
- Contexto: los 256K tokens son una especificacion del upstream; el contexto usable depende del runtime y de la memoria disponible.
- Licencia: lfm-open-license-v1.0 (etiquetada "other"); deben revisarse las restricciones de uso comercial en el fichero LICENSE antes de desplegar.
- La cuantizacion puede alterar el comportamiento de la ablacion; la model card indica que las variantes cuantizadas pueden diferir.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; es una publicacion reciente sin validacion comunitaria.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/GCSA-AiLab/LFM3-1.7B-Uncensored-BF16
- Modelo base: https://huggingface.co/LiquidAI/LFM3-1.7B
- Configuracion oficial del base: https://huggingface.co/LiquidAI/LFM3-1.7B/blob/main/config.json
- Repositorio de archivo con evaluacion tecnica: https://huggingface.co/GCSA-AiLab/LFM3-1.7B-Uncensored-Archive/blob/main/docs/technical-en.md#modification-and-bf16-evaluation
- Documentacion en ingles: https://huggingface.co/GCSA-AiLab/LFM3-1.7B-Uncensored-BF16/blob/main/docs/en.md
- Documentacion en chino simplificado: https://huggingface.co/GCSA-AiLab/LFM3-1.7B-Uncensored-BF16/blob/main/docs/zh-CN.md
- Licencia: https://huggingface.co/GCSA-AiLab/LFM3-1.7B-Uncensored-BF16/blob/main/LICENSE
