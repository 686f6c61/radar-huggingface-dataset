# alphaedge-ai/ModernBERT-base-16384

## Resumen

ModernBERT-base-16384 es una versión recortada (trimmed) del modelo answerdotai/ModernBERT-base, publicada por alphaedge-ai. Se trata de un encoder bidireccional basado en la arquitectura ModernBERT, especializado en tareas de fill-mask (masked language modeling) en inglés. La modificación principal consiste en reducir el vocabulario original de 50.368 tokens a 16.384, lo que disminuye el tamaño del modelo en un 17,46% (de 149.655.232 a 123.521.536 parámetros) y reduce notablemente su huella de memoria.

El modelo conserva la arquitectura y el contexto largo característicos de ModernBERT (hasta 8.192 tokens en el modelo original), orientado a tareas de comprensión y clasificación de texto que requieren ventanas extensas. Su relevancia radica en que permite desplegar un encoder de contexto largo en entornos con recursos limitados, manteniendo un rendimiento esperado similar al modelo original según el autor.

La ficha se basa exclusivamente en la información disponible en el Hub de Hugging Face y en la model card; los datos no publicados se indican como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBERT (encoder bidireccional tipo transformer) |
| Parametros totales | 123.521.536 |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (el modelo base ModernBERT soporta hasta 8.192 tokens) |
| Tipos de cuantizacion | No disponible (el modelo se distribuye en safetensors; la model card no detalla cuantizaciones) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo es un encoder bidireccional ModernBERT, la arquitectura presentada en el paper "Smarter, Better, Faster, Longer: A Modern Bidirectional Encoder for Fast, Memory Efficient, and Long Context Finetuning and Inference" (arXiv:2412.13663). ModernBERT incorpora mejoras sobre BERT clasico como Rotary Position Embeddings (RoPE), atencion con Flash Attention y alternancia de capas de atencion global y local para manejar contextos largos con eficiencia de memoria.

El proceso de trimming reduce el vocabulario de 50.368 a 16.384 tokens, una reduccion del 67,47%. Para determinar que tokens conservar, el autor utilizo 200.000 textos del dataset lbourdois/fineweb-2-trimming. No se dispone de informacion sobre el numero total de tokens de entrenamiento, la composicion del dataset de preentrenamiento ni si se aplicaron tecnicas de RLHF o DPO; estos datos no estan disponibles en la informacion proporcionada. El modelo base fue desarrollado por Answer.AI y LightOn.

## Capacidades

- Relleno de mascaras (fill-mask) y modelado de lenguaje enmascarado en ingles.
- Generacion de representaciones contextuales de texto para tareas downstream (clasificacion, NER, retrieval, reranking).
- Procesamiento de contexto largo (heredado de ModernBERT, hasta 8.192 tokens en el modelo base).
- Fine-tuning para tareas de comprension de texto en ingles.
- No dispone de soporte de tool calling, agentes, vision, audio ni modo de razonamiento, al ser un encoder y no un modelo generativo de instrucciones.
- Capacidad multilingue limitada al ingles.

## Casos de uso

- Clasificacion de documentos largos: el modelo puede procesar contratos, articulos o informes extensos en una sola pasada gracias al contexto largo de ModernBERT, asignando etiquetas tematicas o de riesgo sin necesidad de truncar el texto.
- Busqueda semantica y reranking: generar embeddings de fragmentos de texto para sistemas de recuperacion de informacion en ingles, aprovechando la representacion bidireccional para puntuar la relevancia de documentos.
- Extraccion de entidades nombradas (NER): fine-tuning sobre corpus etiquetados en ingles para detectar personas, organizaciones, ubicaciones y fechas en textos legales o periodisticos.
- Analisis de sentimiento y moderacion de contenido: clasificacion de resenas, comentarios o publicaciones en redes sociales con menor huella de memoria que el modelo original, adecuado para despliegue en contenedores pequenos.
- Relleno de huecos en plantillas y formularios: uso directo de la tarea fill-mask para autocompletar campos en ingles en herramientas internas de edicion o generacion de texto asistida.
- Preprocesamiento en pipelines de NLP: servir como encoder base para modelos downstream en tareas de resumen extractivo o question answering en ingles, reduciendo el coste de memoria respecto a ModernBERT-base completo.
- Prototipado en entornos con GPU consumer: al ser un 17,46% mas pequeno, permite experimentar con fine-tuning en tarjetas de gama media donde el modelo original resultaria ajustado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo indica que el modelo recortado "deberia rendir de forma similar al original" con 16.384 tokens de vocabulario, sin cifras concretas de MMLU, GLUE, SuperGLUE ni otras evaluaciones.

## Requisitos de hardware

- VRAM estimada para inferencia en precision completa (fp32): aproximadamente 0,5 GB de pesos (123,5 M de parametros x 4 bytes), mas overhead de activaciones; el repo ocupa 0,5 GB.
- VRAM estimada en fp16/bf16: alrededor de 0,25 GB de pesos, adecuado para practicamente cualquier GPU.
- GPU recomendadas: cualquier GPU consumer (RTX 3060, RTX 4090, etc.) es suficiente; tambien A100, H100 o T4 para despliegues en servidor.
- Cabe holgadamente en GPU consumer, incluso en GPUs integradas o CPU para inferencia por lotes pequenos.
- Opciones de despliegue: transformers (libreria nativa), y potencialmente vLLM, TGI o llama.cpp si se convierte a GGUF, aunque la model card solo documenta transformers.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Notas |
|---|---|---|---|---|---|
| alphaedge-ai/ModernBERT-base-16384 | 123,5 M | No disponible (base: 8.192) | Ingles | Apache 2.0 | Version recortada de ModernBERT-base |
| answerdotai/ModernBERT-base | 149,7 M | 8.192 tokens | Ingles | Apache 2.0 | Modelo original, vocabulario de 50.368 tokens |
| answerdotai/ModernBERT-large | No disponible | 8.192 tokens | Ingles | Apache 2.0 | Version grande de la familia ModernBERT |
| BERT-base-uncased | 110 M | 512 tokens | Ingles | Apache 2.0 | Encoder clasico, contexto mucho menor |

La ventaja principal de esta version recortada frente al ModernBERT-base original es el menor tamano (17,46% menos parametros) y una huella de memoria reducida, a costa de un vocabulario mas pequeno que puede penalizar la cobertura de terminos poco frecuentes en ingles.

## Limitaciones y advertencias

- El recorte de vocabulario puede degradar el rendimiento en dominios con terminologia especializada o poco frecuente, ya que los tokens eliminados se fragmentan en subtokens mas pequenos.
- Modelo exclusivamente en ingles; no soporta otros idiomas de forma fiable.
- Riesgo de alucinacion no aplica directamente al ser un encoder, pero las predicciones fill-mask pueden ser incorrectas o sesgadas segun el contexto.
- Sesgos conocidos: no se documentan sesgos especificos en la informacion proporcionada; al derivar de datos web (fineweb-2) pueden persistir sesgos del corpus original.
- Licencia Apache 2.0: permite uso comercial con atribucion y sin restricciones copyleft, pero conviene revisar las obligaciones de la licencia del modelo base.
- No es un modelo de instrucciones ni generativo; no debe usarse para chat, agentes o generacion abierta de texto.
- Los datos de contexto maximo y cuantizaciones no estan confirmados para esta version recortada; verificar antes de produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/alphaedge-ai/ModernBERT-base-16384
- Modelo base: https://huggingface.co/answerdotai/ModernBERT-base
- Dataset de minado: https://huggingface.co/datasets/lbourdois/fineweb-2-trimming
- Blog sobre trimming: https://huggingface.co/blog/lbourdois/introduction-to-trimming
- Paper ModernBERT: https://arxiv.org/abs/2412.13663
