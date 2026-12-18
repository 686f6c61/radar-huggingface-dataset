# lokeshe09/gemma-4-E4B-it-SFT-ocr-formatting-eval-navy

## Resumen

`lokeshe09/gemma-4-E4B-it-SFT-ocr-formatting-eval-navy` es un ajuste fino (SFT) del modelo base `google/gemma-4-E4B-it`, publicado por el usuario `lokeshe09` en Hugging Face. El modelo está orientado a tareas de visión-lenguaje, concretamente a OCR, formateo de texto extraído de imágenes y evaluación/calificación de exámenes en el contexto de la marina (navy), según indican las etiquetas del repositorio.

Se trata de un derivado de la familia Gemma 4 en su variante E4B instruct, adaptado mediante entrenamiento supervisado con la librería Unsloth. El repositorio no incluye model card descriptiva, métricas de entrenamiento ni resultados de evaluación, por lo que la ficha se apoya únicamente en los metadatos disponibles en Hugging Face.

Su relevancia es limitada y de nicho: es un experimento de ajuste fino para un dominio muy concreto (procesamiento documental y evaluación de exámenes), con cero descargas y cero likes en el momento de la consulta, y sin documentación técnica asociada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text), familia Gemma 4; detalles internos no disponibles |
| Parametros totales | no disponible (la nomenclatura "E4B" sugiere variante eficiente de ~4B, sin confirmar) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; cuantizaciones GGUF/AWQ no publicadas en el repo) |
| Idiomas soportados | ingles (tag `en`); resto no disponible |
| Licencia | Apache 2.0 segun tags del repositorio (campo de licencia en la ficha: no disponible) |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura multimodal de Gemma 4 en su variante E4B instruct, capaz de procesar entradas de imagen y texto y generar texto (`image-text-to-text`). No se dispone de información sobre el número exacto de capas, dimensión de embeddings, mecanismo de atención ni configuración del codificador visual.

El ajuste fino se realizó mediante SFT (supervised fine-tuning) empleando Unsloth, según los tags del repositorio. No se especifican el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron técnicas de alineación adicionales como RLHF o DPO. Tampoco hay información sobre hiperparámetros, duración del entrenamiento o datos de validación.

## Capacidades

- Generación de texto a partir de imágenes y texto (pipeline image-text-to-text).
- OCR: extracción de texto contenido en imágenes, según los tags `ocr` y `formatting`.
- Formateo del texto extraído, orientado a estructurar contenido documental.
- Evaluación y calificación de exámenes (`grading`, `exam-evaluation`), presumiblemente en el dominio naval (`navy`).
- Conversación multi-turno (tag `conversational`).
- Capacidades del modelo base Gemma 4 E4B-it (razonamiento, código, etc.) presumiblemente heredadas, aunque no verificadas en este ajuste.
- Soporte de tool calling y agentes: no disponible en la información proporcionada.
- Capacidades multilingües: solo se declara inglés.

## Casos de uso

- Digitalización de documentos escaneados: el modelo puede recibir una imagen de un documento y devolver el texto extraído con formato estructurado, aprovechando el ajuste específico en OCR y formateo.
- Corrección automática de exámenes: dado un examen manuscrito o impreso en imagen, el modelo puede extraer las respuestas y evaluarlas según criterios, gracias al ajuste en `grading` y `exam-evaluation`.
- Procesamiento de formularios y partes navales: extracción y estructuración de campos en documentos administrativos o técnicos del ámbito naval.
- Asistentes conversacionales de dominio documental: integración en un chatbot que reciba capturas o fotos de documentos y responda en inglés con el contenido formateado.
- Pipeline de preprocesado para RAG: usar el modelo como extractor OCR previo a la indexación vectorial de documentos escaneados.
- Evaluación de calidad de OCR: el ajuste en `formatting` permite normalizar la salida antes de compararla con ground truth en procesos de control de calidad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la documentación. Para un modelo de la familia Gemma 4 en variante E4B (~4B parámetros), la inferencia en fp16 requeriría del orden de 8-10 GB de VRAM, y en cuantización de 4 bits del orden de 3-4 GB, aunque estos valores son estimaciones generales no confirmadas por el autor.
- GPU recomendadas: no disponible. Por tamaño, cabría en GPUs consumer como RTX 3060 12 GB, RTX 4070 o RTX 4090 en cuantizaciones bajas; en数据中心, A100 o H100 para fp16.
- Cabe en consumer GPU: presumiblemente sí en cuantización de 4-8 bits, sin confirmación del autor.
- Opciones de despliegue: transformers (librería declarada); compatibilidad con vLLM, llama.cpp u Ollama no confirmada. El tag `endpoints_compatible` sugiere compatibilidad con Hugging Face Inference Endpoints.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| lokeshe09/gemma-4-E4B-it-SFT-ocr-formatting-eval-navy | no disponible (familia E4B) | no disponible | Apache 2.0 (tags) | Hugging Face, 0 descargas |
| google/gemma-4-E4B-it (base) | no disponible (familia E4B) | no disponible | Gemma Terms (no confirmado) | Hugging Face, modelo oficial |
| Otros ajustes OCR de la familia Gemma | no disponible | no disponible | variable | Hugging Face |

No se dispone de datos de rendimiento para comparar objetivamente con alternativas. La comparación se limita a disponibilidad y licencia.

## Limitaciones y advertencias

- Ausencia total de model card: no hay documentación sobre datos de entrenamiento, evaluación ni uso previsto, lo que impide verificar la calidad del ajuste.
- Riesgo de alucinación en OCR: sin métricas publicadas, no se puede cuantificar la tasa de error de extracción de texto.
- Sesgos: desconocidos; el ajuste se realizó sobre un dataset de dominio específico (navy, exámenes) que puede introducir sesgos de dominio.
- Idioma: solo se declara inglés; el rendimiento en castellano u otros idiomas no está verificado.
- Licencia: los tags indican Apache 2.0, pero el campo de licencia de la ficha aparece como no disponible; conviene verificar los términos del modelo base Gemma 4 antes de uso comercial.
- Repositorio sin tracción: 0 descargas y 0 likes, sin evidencia de uso en producción ni de mantenimiento.
- Compatibilidad: al ser un ajuste con Unsloth sobre un modelo multimodal, puede requerir versiones específicas de transformers y de la arquitectura Gemma 4.
- No apto para producción sin evaluación previa: no hay benchmarks, ni tests de robustez, ni información sobre el proceso de entrenamiento.

## Enlaces

- Hugging Face: https://huggingface.co/lokeshe09/gemma-4-E4B-it-SFT-ocr-formatting-eval-navy
- Modelo base: https://huggingface.co/google/gemma-4-E4B-it
- Unsloth (librería de ajuste fino): https://github.com/unslothai/unsloth
- No se han encontrado papers, blogs, repositorios adicionales ni demos asociados en la información proporcionada.
