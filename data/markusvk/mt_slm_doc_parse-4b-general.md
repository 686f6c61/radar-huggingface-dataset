# Markusvk/mt_slm_doc_parse-4b-general

## Resumen

Markusvk/mt_slm_doc_parse-4b-general es un ajuste fino (finetune) del modelo base Qwen/Qwen3.5-4B, publicado en Hugging Face por el usuario Markusvk bajo licencia Apache 2.0. Por el nombre y la nomenclatura del repositorio ("doc_parse", "slm" por small language model), el modelo está orientado a tareas de parseo y extracción de información de documentos, si bien la model card publicada es prácticamente vacía y no detalla el corpus de entrenamiento ni los objetivos concretos del ajuste.

El modelo cuenta con 4.539.265.536 parámetros según los metadatos del Hub, lo que lo sitúa en la categoría de modelos pequeños (SLM) manejables en hardware de consumo con cuantización. El repositorio ocupa 18,2 GB y los pesos se distribuyen en formato safetensors con la librería de arquitectura etiquetada como qwen3_5, heredando por tanto las características del transformer denso de Qwen3.5-4B.

La relevancia de esta ficha es limitada pero real: se trata de un modelo derivado de una familia reciente (Qwen3.5) y con una licencia permisiva, lo que lo hace candidato a evaluación para pipelines de procesamiento documental. No obstante, la ausencia de documentación técnica, benchmarks y descripción de datos de entrenamiento obliga a tratar cualquier dato no verificado como no disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (familia Qwen3.5, etiqueta de librería qwen3_5) |
| Parametros totales | 4.539.265.536 |
| Parametros activos | no disponible (no es MoE según los metadatos) |
| Longitud de contexto | no disponible (heredada del modelo base, sin confirmar en la model card) |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; no se documentan GGUF ni otras) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un ajuste fino del transformer denso Qwen3.5-4B. La etiqueta de arquitectura del Hub (qwen3_5) confirma que mantiene la estructura del modelo base, con aproximadamente 4.539 millones de parámetros. No se dispone de información sobre si el ajuste empleó RLHF, DPO, SFT supervisado o una combinación, ni sobre el número de tokens de entrenamiento, la composición del dataset o el método de destilación o alineación aplicado.

La model card únicamente declara la licencia y el modelo base, e incluye el título "SN129 doc_parse-4b-general v2". No se documentan innovaciones técnicas propias del ajuste (decodificación especulativa, atención lineal, modos de razonamiento, etc.). Cualquier afirmación sobre el proceso de entrenamiento sería especulativa y, por tanto, se marca como no disponible.

## Capacidades

- Generación de texto y ajuste orientado a parseo de documentos, según la nomenclatura del repositorio (no verificado en la model card).
- No se documenta soporte explícito de tool calling o function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- Capacidades multilingües: no disponibles.
- No se documentan capacidades especiales (visión, audio, modo thinking).
- Al ser un finetune de Qwen3.5-4B, podría heredar parte de las capacidades del modelo base, pero esto no está confirmado por el autor.

## Casos de uso

- Extracción estructurada de documentos: el modelo podría emplearse para convertir texto de facturas, contratos o formularios en JSON u otro formato estructurado, dado el nombre "doc_parse" del repositorio. Requiere validación empírica antes de producción.
- Preprocesamiento en pipelines RAG: como componente de un sistema de recuperación aumentada, para normalizar y segmentar documentos antes de la indexación.
- Clasificación y etiquetado documental: asignación de categorías o campos a documentos en lotes, aprovechando el tamaño reducido del modelo para despliegue en CPU o GPU modestas.
- Prototipado rápido de asistentes documentales: al ser un SLM de 4B con licencia Apache 2.0, permite iterar en entornos de desarrollo sin costes de licencia.
- Despliegue en entornos con recursos limitados: su tamaño permite ejecución en GPU de consumo con cuantización (aunque no se publican versiones GGUF oficiales).
- Evaluación comparativa de finetunes: útil como referencia para medir el impacto de ajustes específicos sobre Qwen3.5-4B en tareas de parseo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16/BF16: aproximadamente 9-10 GB para los pesos (4,54B parámetros × 2 bytes), más overhead de activaciones y KV cache.
- VRAM estimada en cuantización de 8 bits: en torno a 5-6 GB.
- VRAM estimada en cuantización de 4 bits: en torno a 3-4 GB (requiere conversión a GGUF/AWQ, no publicada oficialmente).
- GPU recomendadas: A100, H100 o L40S para producción en FP16; RTX 4090, RTX 3090 o RTX 4080 para FP16 en consumo; RTX 3060 12 GB o superiores para cuantización de 8 bits.
- Cabe en GPU de consumo: sí, con cuantización, en tarjetas de 8 GB o más.
- Opciones de despliegue: vLLM, TGI, llama.cpp u Ollama (estas dos últimas requieren conversión previa a GGUF, no disponible en el repositorio).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Markusvk/mt_slm_doc_parse-4b-general | 4,54B | no disponible | Apache 2.0 | Hugging Face |
| Qwen/Qwen3.5-4B (base) | ~4B | no disponible | no disponible | Hugging Face |
| Qwen2.5-3B-Instruct | 3,09B | 32.768 tokens | Apache 2.0 | Hugging Face |
| Llama-3.2-3B-Instruct | 3,21B | 131.072 tokens | Llama 3.2 Community License | Hugging Face |

La comparativa con Qwen2.5-3B-Instruct y Llama-3.2-3B-Instruct se ofrece como referencia de categoría (SLM de 3-5B), no como equivalencia funcional, ya que no se dispone de datos de rendimiento del modelo evaluado.

## Limitaciones y advertencias

- La model card está prácticamente vacía: no se documentan datos de entrenamiento, evaluación ni limitaciones conocidas.
- Riesgo elevado de alucinación en tareas de extracción documental, dado que no se ha verificado el ajuste con benchmarks.
- No se especifican idiomas soportados; el comportamiento multilingüe es incierto.
- No se publican versiones cuantizadas (GGUF, AWQ, GPTQ), lo que dificulta el despliegue en hardware de consumo sin conversión manual.
- Al ser un finetune, puede heredar sesgos del modelo base Qwen3.5-4B, no documentados por el autor.
- La licencia Apache 2.0 permite uso comercial, pero la falta de documentación sobre el corpus de entrenamiento impide descartar problemas de procedencia de datos.
- El repositorio muestra 0 descargas y 0 likes, lo que sugiere ausencia de validación por parte de la comunidad.
- No se recomienda su uso en producción sin una evaluación previa sobre el dominio objetivo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Markusvk/mt_slm_doc_parse-4b-general
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- No se han encontrado papers, blogs, repositorios ni demos adicionales en la información disponible.
