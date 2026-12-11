# BullAIDestiny/bull-senuna-czech-pii-qwen35-0.8b

## Resumen

Bull senuna czech pii qwen35 0.8b es un ajuste fino (fine-tune) del modelo Qwen/Qwen3.5-0.8B, publicado por el usuario BullAIDestiny en Hugging Face. Su proposito declarado es la deteccion y anonimizacion de informacion personal identificable (PII) en textos en checo y eslovaco, con etiquetas orientadas a cumplimiento del RGPD (gdpr), reconocimiento de entidades nombradas (ner) y anonimizacion. Se distribuye con la libreria transformers en formato safetensors y con licencia Apache 2.0.

El modelo es un transformer denso de aproximadamente 873 millones de parametros (873.438.784 segun los pesos en safetensors), lo que lo situa en la gama de modelos pequenos aptos para inferencia en hardware modesto. El repositorio ocupa 1,8 GB y esta marcado como acceso restringido (gated): es necesario aceptar condiciones en Hugging Face antes de descargarlo. La model card publica es muy escasa y no detalla el dataset de ajuste, el proceso de entrenamiento ni resultados de evaluacion.

Su relevancia es limitada pero especifica: cubre un nicho poco atendido, el tratamiento de PII en lenguas eslavas occidentales (checo y eslovaco), sobre una base pequena y con licencia permisiva. No obstante, la ausencia de documentacion tecnica, de benchmarks y de un volumen de descargas significativo (1 descarga, 0 likes en el momento de la consulta) obliga a tratarlo como un experimento y no como una solucion lista para produccion sin validacion previa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (familia Qwen3.5), segun el modelo base; detalles no disponibles |
| Parametros totales | 873.438.784 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (el repo solo contiene safetensors; no se publican GGUF ni cuantizaciones oficiales) |
| Idiomas soportados | Checo (cs), eslovaco (sk) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors |

## Arquitectura y entrenamiento

La informacion disponible no describe la arquitectura interna del modelo base Qwen/Qwen3.5-0.8B ni del ajuste fino. Por el identificador de arquitectura (qwen3_5) y el pipeline declarado (image-text-to-text), se trata presumiblemente de un transformer multimodal de la familia Qwen3.5, pero no se confirma en la informacion proporcionada el tipo de atencion, la composicion de capas ni si incorpora componentes de vision. El numero de parametros (873 millones) corresponde a los pesos publicados en safetensors.

Tampoco se detallan los datos de entrenamiento: no hay informacion sobre el numero de tokens, la composicion del corpus de PII en checo y eslovaco, ni sobre si se aplicaron tecnicas de RLHF, DPO o ajuste supervisado. El modelo se presenta como un fine-tune del base (base_model:finetune), pero se desconoce el procedimiento exacto, el volumen del dataset de anonimizacion y cualquier innovacion tecnica asociada. Toda esta seccion debe considerarse no disponible a efectos practicos.

## Capacidades

- Generacion de texto conversacional en checo y eslovaco, heredada del modelo base.
- Deteccion de informacion personal identificable (PII) en textos en checo y eslovaco, segun las etiquetas del repositorio (pii, ner).
- Anonimizacion de entidades, orientada a flujos de cumplimiento del RGPD.
- Reconocimiento de entidades nombradas (ner) como tarea subyacente.
- Soporte multimodal potencial (pipeline image-text-to-text), aunque no se documenta su alcance ni su calidad.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Modo de razonamiento explicito (etiquetas think): no disponible.
- Capacidades multilingues adicionales: no disponibles; solo se declaran cs y sk.

## Casos de uso

- Anonimizacion de historiales clinicos en checo: el modelo puede procesar notas medicas y sustituir nombres, numeros de seguro y direcciones antes de almacenarlas o compartirlas con terceros, apoyandose en su ajuste especifico para PII en checo.
- Cumplimiento del RGPD en atencion al cliente: integrado en un pipeline previo al registro de conversaciones, permite enmascarar datos personales de los clientes en checo y eslovaco antes de persistir los logs.
- Preprocesamiento de corpus para investigacion: util para limpiar datasets de texto checo y eslovaco de identificadores personales antes de su publicacion o uso en entrenamiento de otros modelos.
- Redaccion de documentos legales y administrativos: deteccion de nombres y datos sensibles en borradores de contratos o expedientes antes de su envio externo.
- Enmascaramiento en sistemas de correo electronico corporativo: filtrado de PII en mensajes salientes en checo y eslovaco, con revision humana posterior dado el tamano reducido del modelo.
- Prototipado de NER en eslovaco: aprovechar el ajuste para experimentar con extraccion de entidades en un idioma con pocos recursos, siempre validando con un conjunto de evaluacion propio.
- Filtrado de datos en pipelines de scraping: eliminacion de datos personales de paginas web checas y eslovacas antes de su indexacion o analisis.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. No hay datos de MMLU, HumanEval, GSM8K ni de metricas especificas de deteccion de PII (precision, recall, F1) para este ajuste.

## Requisitos de hardware

- VRAM estimada para inferencia en precision completa (fp16/bf16): aproximadamente 1,7-1,8 GB solo para pesos, mas overhead de activaciones y cache KV; en la practica, unos 2-3 GB.
- VRAM estimada en cuantizacion de 8 bits: en torno a 0,9-1 GB para pesos.
- VRAM estimada en cuantizacion de 4 bits: en torno a 0,5-0,6 GB para pesos.
- GPU recomendadas: cualquier GPU consumer moderna con al menos 4 GB de VRAM (por ejemplo, RTX 3060, RTX 4060, RTX 4090) es suficiente; tambien cabe en GPUs de datacenter como A100 o H100, aunque estan sobredimensionadas para este tamano.
- Cabe en GPU consumer: si, practicamente en cualquier GPU con 4 GB o mas; tambien es viable en CPU para cargas por lotes.
- Opciones de despliegue: transformers (libreria declarada), ademas de vLLM, TGI o llama.cpp/Ollama si se generan conversiones a GGUF, que no se publican en el repositorio.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Enfoque PII |
|---|---|---|---|---|---|
| bull-senuna-czech-pii-qwen35-0.8b | 873 M | No disponible | cs, sk | Apache 2.0 | Si (checo y eslovaco) |
| Qwen/Qwen3.5-0.8B (base) | ~0,8 B | No disponible | Multilingue | No disponible en esta ficha | No especifico |
| Modelos NER multilingues tipo XLM-R base | ~278 M | 512 tokens | Multilingue | MIT / Apache 2.0 segun variante | Requiere ajuste especifico |

La comparacion con alternativas concretas no puede completarse con rigor porque no se dispone de datos publicados de rendimiento del modelo ni de sus competidores directos en PII checo y eslovaco. La tabla anterior solo situa el modelo frente a su base y frente a la familia de modelos NER multilingues mas habitual, sin cifras de calidad comparables.

## Limitaciones y advertencias

- Documentacion practicamente inexistente: no hay model card detallada, ni dataset, ni proceso de entrenamiento, ni evaluacion.
- Riesgo elevado de alucinacion y de falsos negativos en la deteccion de PII, dado el tamano reducido (873 M) y la falta de metricas publicadas.
- Sesgos desconocidos: no se documenta la composicion del corpus de ajuste, por lo que pueden persistir sesgos del modelo base y del dataset de PII.
- Cobertura limitada a checo y eslovaco; no se garantiza su comportamiento en otros idiomas ni en textos con mezcla de lenguas.
- Longitud de contexto no disponible, lo que impide planificar su uso en documentos largos sin pruebas previas.
- Acceso restringido (gated): requiere aceptar condiciones en Hugging Face, lo que anade friccion a la integracion en pipelines automatizados.
- Licencia Apache 2.0 permisiva para uso comercial, pero la responsabilidad sobre el cumplimiento del RGPD recae en el integrador; no debe usarse como unica barrera de anonimizacion sin revision humana.
- Ausencia de cuantizaciones oficiales (GGUF, AWQ, GPTQ) y de soporte declarado en motores de inferencia distintos de transformers.
- Metricas de adopcion minimas (1 descarga, 0 likes), lo que sugiere falta de validacion por parte de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/BullAIDestiny/bull-senuna-czech-pii-qwen35-0.8b
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B
