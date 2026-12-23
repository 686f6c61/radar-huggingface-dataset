# alphaedge-ai/mbart-large-50-jpn-16384

## Resumen

mbart-large-50-jpn-16384 es una version recortada (trimmed) de facebook/mbart-large-50, el modelo encoder-decoder multilingue de traduccion automatica publicado por el equipo de Meta AI en 2020. La variante, publicada por el usuario alphaedge-ai, reduce el vocabulario original de 250.054 tokens a 16.384 tokens seleccionados especificamente para japones, lo que disminuye el numero de parametros de 611.129.542 a 371.617.792 (un 39,19% menos) y reduce el tamano del repositorio a 3,2 GB.

El recorte se realizo mediante la metodologia de trimming documentada por Hugging Face, usando 200.000 textos del conjunto lbourdois/fineweb-2-trimming para identificar los tokens mas relevantes del japones. Se conservan los 52 codigos de idioma de mBART-50 y el token `<mask>`, manteniendo el formato original del tokenizer `[lang_code] X [eos]`.

Es relevante porque permite desplegar un modelo de traduccion y generacion seq2seq en japones con una huella de memoria mucho menor que el modelo original, manteniendo la arquitectura y el comportamiento esperado para ese idioma, aunque con perdida de rendimiento en otros idiomas al haberse eliminado tokens no japoneses del vocabulario.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (mBART-50) |
| Parametros totales | 371.617.792 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | no disponible (pesos en safetensors, sin variantes GGUF/ONNX publicadas) |
| Idiomas soportados | Japones (optimizado); conserva los 52 codigos de idioma de mBART-50, pero el rendimiento en otros idiomas puede degradarse |
| Licencia | MIT |
| Formato de pesos | safetensors (libreria transformers) |
| Tamano del repositorio | 3,2 GB |
| Vocabulario | 16.384 tokens (original: 250.054) |
| Modelo base | facebook/mbart-large-50 |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura mBART-50: un transformer encoder-decoder de tipo seq2seq con atencion completa, preentrenado por Meta AI mediante denoising de texto multilingue y ajustado para traduccion entre 50 idiomas. La innovacion principal de esta variante no esta en el entrenamiento sino en la reduccion del vocabulario: se aplico el metodo de trimming descrito en el blog de Hugging Face, que consiste en seleccionar los tokens mas frecuentes o relevantes para el idioma objetivo a partir de un corpus de mineria (200.000 textos de lbourdois/fineweb-2-trimming) y recortar las matrices de embeddings y de la capa de salida en consecuencia.

No se han publicado datos sobre reentrenamiento adicional, fine-tuning o tecnicas de alineacion (RLHF/DPO) especificas para esta variante. El modelo base mBART-50 fue entrenado con datos multilingues masivos y ajustado para traduccion supervisada; esta version recortada no anade entrenamiento nuevo, solo elimina parametros del vocabulario.

## Capacidades

- Generacion de texto seq2seq (text2text-generation) en japones.
- Traduccion automatica entre japones y los idiomas cubiertos por los codigos de idioma de mBART-50 (con rendimiento degradado fuera del japones).
- Comprension y generacion de texto en japones gracias al vocabulario optimizado.
- Soporte de los 52 codigos de idioma originales de mBART-50 en el tokenizer (formato `[lang_code] X [eos]`).
- Token `<mask>` conservado para tareas de denoising/infilling.
- No se documenta soporte de tool calling, function calling, agentes, vision, audio ni modo de razonamiento explicito.

## Casos de uso

- Traduccion japones a otros idiomas en entornos con recursos limitados: al tener un 39,19% menos de parametros que el original, cabe en GPUs de consumo y reduce costes de inferencia para pipelines de traduccion JA-EN o JA-ES.
- Traduccion de documentacion tecnica y contenidos web al japones: el vocabulario recortado a 16.384 tokens cubre el japones comun y permite desplegar el modelo en servicios de traduccion por lotes con menor huella de memoria.
- Generacion de resumenes y parafraseo en japones: la arquitectura seq2seq permite tareas de text2text-generation como resumen o reescritura, aunque sin fine-tuning especifico el rendimiento sera el del modelo base.
- Prototipado e investigacion sobre trimming de vocabularios: sirve como caso de estudio reproducible para evaluar el impacto del recorte de vocabulario en modelos multilingues.
- Despliegue en edge o entornos con VRAM reducida: con 371 millones de parametros en safetensors, puede ejecutarse en GPUs de 8-16 GB con cuantizacion o en CPU para cargas bajas.
- Filtrado y normalizacion de texto japones en pipelines de datos: el tokenizer recortado y el modelo pueden usarse para tareas de denoising o reconstruccion de texto en japones.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo reporta estadisticas de tamano (vocabulario y parametros) y no incluye metricas como BLEU, MMLU, HumanEval o GSM8K.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 1,5 GB para los pesos (371,6 M parametros x 4 bytes) mas overhead de activaciones y KV cache; en fp16/bf16, alrededor de 0,75 GB de pesos.
- GPU recomendadas: cualquier GPU con al menos 4-8 GB de VRAM para fp16; RTX 3060, RTX 4090, A100 o H100 son suficientes y sobradas.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU moderna con 4 GB o mas en fp16, y en CPU con cuantizacion.
- Opciones de despliegue: transformers (libreria nativa), potencialmente vLLM o TGI si se convierte a formatos soportados; no se han publicado variantes GGUF para llama.cpp/Ollama.
- Latencia y throughput estimados: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Vocabulario | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| mbart-large-50-jpn-16384 | 371,6 M | 16.384 | no disponible | MIT | Hugging Face (alphaedge-ai) |
| facebook/mbart-large-50 | 611,1 M | 250.054 | no disponible | MIT | Hugging Face (facebook) |
| mBART-large-50 (otras variantes trimmed) | variable | variable | no disponible | MIT | Hugging Face (comunidad) |

La comparativa principal es frente al modelo base: esta variante reduce un 39,19% los parametros y un 93,45% el vocabulario, a cambio de perder cobertura lexica fuera del japones. No se dispone de datos de rendimiento comparativo publicados.

## Limitaciones y advertencias

- Rendimiento degradado en idiomas distintos del japones: al eliminar tokens no japoneses del vocabulario, la tokenizacion y generacion en otros idiomas puede fallar o producir resultados pobres, pese a conservar los 52 codigos de idioma.
- Riesgo de alucinacion y errores de traduccion inherente a modelos seq2seq sin fine-tuning especifico para la tarea.
- Sesgos conocidos: no se documentan sesgos especificos, pero hereda los del modelo base mBART-50 entrenado con datos web multilingues.
- Limitaciones de contexto: no se especifica la longitud maxima de contexto en la informacion disponible; mBART-50 original usa secuencias de hasta 1024 tokens, pero este dato no se confirma en la ficha.
- Restricciones de licencia: MIT permite uso comercial, pero el modelo base facebook/mbart-large-50 tiene su propia licencia (MIT) que debe respetarse.
- Caveat para produccion: el modelo tiene muy pocas descargas (28) y 0 likes, sin evaluaciones publicadas; no se recomienda su uso en produccion sin validacion propia.
- El pipeline no esta definido en los metadatos del Hub ("no disponible"), lo que puede requerir configuracion manual al cargarlo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/alphaedge-ai/mbart-large-50-jpn-16384
- Modelo base: https://huggingface.co/facebook/mbart-large-50
- Blog de introduccion a trimming: https://huggingface.co/blog/lbourdois/introduction-to-trimming
- Dataset de mineria: https://huggingface.co/datasets/lbourdois/fineweb-2-trimming
- Paper mBART: https://arxiv.org/abs/2008.00401
