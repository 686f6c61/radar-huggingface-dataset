# MarBad/metaclip-2-worldwide-huge-378-eng-8192-coco-train

## Resumen

MarBad/metaclip-2-worldwide-huge-378-eng-8192-coco-train es un derivado de facebook/metaclip-2-worldwide-huge-378, el modelo de vision-lenguaje contrastivo (CLIP) de Meta publicado bajo la familia MetaCLIP 2. La unica modificacion respecto al modelo base es la reduccion del vocabulario del tokenizador de texto a 8.192 tokens, seleccionados como los mas frecuentes en el split coco-train. El resto de pesos y la arquitectura permanecen identicos al modelo original, de modo que cualquier texto cuyos tokens esten cubiertos por el vocabulario reducido produce exactamente los mismos embeddings que la base.

La relevancia de esta variante es practica: un vocabulario mas pequeno reduce el tamano de la matriz de embeddings de texto y acelera el preprocesado en pipelines de recuperacion o clasificacion zero-shot, a costa de perder cobertura en palabras poco frecuentes. El modelo tiene 944.509.696 parametros y un repositorio de 3,8 GB en formato safetensors.

Se trata de un artefacto de investigacion con cero descargas y cero likes en el momento de la consulta, sin model card detallada, sin licencia declarada y sin informacion sobre idiomas o pipeline. Su uso en produccion requiere verificar la licencia heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CLIP (torre de texto + torre de vision, transformer) derivada de MetaCLIP 2 |
| Parametros totales | 944.509.696 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors sin cuantizar) |
| Idiomas soportados | no disponible (la variante se denomina "eng" y el vocabulario se recorto sobre coco-train) |
| Licencia | no disponible |
| Formato de pesos | safetensors |
| Modelo base | facebook/metaclip-2-worldwide-huge-378 |
| Vocabulario de texto | 8.192 tokens (recortado desde el de la base) |
| Tamano del repositorio | 3,8 GB |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de MetaCLIP 2 worldwide-huge-378: dos torres transformer, una para imagen (con backbone de tipo ViT de patch 14 y resolucion 378, segun la nomenclatura del nombre del modelo) y otra para texto, entrenadas con un objetivo contrastivo de alineamiento imagen-texto. Los pesos son identicos a los de facebook/metaclip-2-worldwide-huge-378; no hay reentrenamiento ni fine-tuning adicional.

La unica intervencion es la poda del vocabulario del tokenizador de texto a 8.192 tokens, elegidos por frecuencia sobre el split coco-train. Segun la model card, los textos cuyos tokens quedan cubiertos por el vocabulario reducido generan exactamente los mismos vectores que el modelo base. No se documentan datos de entrenamiento, numero de tokens vistos, ni tecnicas de RLHF o DPO; toda esa informacion corresponde al modelo base y no se reproduce en esta ficha.

## Capacidades

- Generacion de embeddings multimodales imagen-texto para tareas contrastivas (no es un modelo generativo de texto).
- Clasificacion zero-shot de imagenes mediante prompts de texto.
- Recuperacion imagen-texto y texto-imagen en espacios vectoriales alineados.
- Similitud semantica entre imagenes y descripciones textuales.
- Preprocesado de texto con vocabulario reducido a 8.192 tokens, lo que reduce el coste de tokenizacion y el tamano de la matriz de embeddings.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-step: no disponible.
- Capacidades multilingues: no documentadas; la variante esta orientada a ingles ("eng") con vocabulario derivado de coco-train.
- Modo thinking, vision generativa, audio: no disponible.

## Casos de uso

- Busqueda semantica de imagenes en catalogos: se indexan embeddings de imagen con la torre visual y se consultan con embeddings de texto; el vocabulario reducido acelera el preprocesado de consultas frecuentes en ingles.
- Moderacion y etiquetado automatico de contenido visual: clasificacion zero-shot contra un conjunto fijo de categorias en ingles, donde la cobertura del vocabulario recortado es suficiente.
- Filtrado de datasets multimodales: puntuacion de pares imagen-texto por similitud para descartar pares mal alineados antes de entrenar otros modelos.
- Recomendacion visual en comercio electronico: generacion de embeddings de producto para similitud entre articulos y consultas de texto cortas.
- Prototipado rapido en entornos con recursos limitados: al reducir la matriz de embeddings de texto, el modelo ocupa menos memoria que la base y facilita pruebas en una sola GPU consumer.
- Investigacion en eficiencia de vocabularios: comparacion directa contra la base para medir el impacto del recorte en tareas de recuperacion, manteniendo pesos identicos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en precision completa (fp32): aproximadamente 3,8 GB solo para pesos, mas activaciones; en fp16/bf16 alrededor de 1,9 GB de pesos.
- GPU recomendadas: cualquier GPU con al menos 8 GB de VRAM para inferencia en fp16, incluidas RTX 3060, RTX 4060, RTX 4090, A100 y H100.
- Cabe en GPU consumer: si, en modelos con 6-8 GB o mas en fp16; en fp32 requiere al menos 8-12 GB.
- Opciones de despliegue: transformers con PyTorch, open_clip si la arquitectura es compatible, ONNX Runtime y TensorRT para exportacion; no se documenta soporte especifico de vLLM, llama.cpp u Ollama (no aplicables a un modelo CLIP).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto de texto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MarBad/metaclip-2-worldwide-huge-378-eng-8192-coco-train | 944,5 M | no disponible | no disponible (orientado a ingles) | no disponible | Hugging Face, 0 descargas |
| facebook/metaclip-2-worldwide-huge-378 | no disponible en esta ficha | no disponible | multilingue (worldwide) | no disponible en esta ficha | Hugging Face (modelo base) |
| CLIP ViT-L/14 de OpenAI | aproximadamente 428 M | 77 tokens | principalmente ingles | licencia de investigacion de OpenAI | Hugging Face, ampliamente usado |
| SigLIP de Google | variable por variante | no disponible | multilingue en algunas variantes | Apache 2.0 en variantes abiertas | Hugging Face |

## Limitaciones y advertencias

- El vocabulario recortado a 8.192 tokens degrada o impide la codificacion de textos con palabras fuera de ese conjunto; la model card solo garantiza equivalencia con la base para textos totalmente cubiertos.
- No hay informacion sobre sesgos; al heredar los pesos de MetaCLIP 2, arrastra los sesgos del dataset de entrenamiento del modelo base.
- Riesgo de alucinacion no aplica en el sentido generativo, pero la similitud contrastiva puede producir falsos positivos en clasificacion zero-shot.
- Licencia no declarada en el repositorio: es imprescindible verificar la licencia de facebook/metaclip-2-worldwide-huge-378 antes de cualquier uso comercial.
- Sin model card completa, sin idiomas declarados y sin benchmarks propios; no hay evidencia publicada de su rendimiento en tareas concretas.
- Cero descargas y cero likes: no hay validacion comunitaria ni informes de uso.
- El nombre del modelo sugiere orientacion a ingles; no se debe asumir soporte multilingue.
- Fecha de creacion registrada en 2026-12-08, posterior a la consulta; conviene verificar la integridad y procedencia del repositorio.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/MarBad/metaclip-2-worldwide-huge-378-eng-8192-coco-train
- Modelo base: https://huggingface.co/facebook/metaclip-2-worldwide-huge-378
- Repositorio de MetaCLIP (Meta): https://github.com/facebookresearch/MetaCLIP
- Repositorio de open_clip: https://github.com/mlfoundations/open_clip
