# joyfox/roleplay-aegis-xlmr-base

## Resumen

Roleplay Aegis es un clasificador de texto multilingüe basado en XLM-RoBERTa Base (278 millones de parámetros) desarrollado por el usuario joyfox. Su función es moderar contenido en aplicaciones de rol, compañeros conversacionales de IA y ficción interactiva, detectando solicitudes o respuestas que cruzan umbrales de riesgo sexual, seguridad infantil, coerción o divulgación de instrucciones internas. El modelo devuelve una única puntuación de riesgo binaria (`safe` / `nsfw`) por mensaje.

La propuesta diferencial es el uso de umbrales calibrados según el rol del emisor: 0,73 para mensajes de usuario y 0,80 para respuestas del asistente. Además, el modelo no recibe el rol como texto, sino que el umbral se aplica externamente tras la inferencia, lo que permite evaluar por separado una petición riesgosa y una respuesta segura en el mismo intercambio. Soporta 12 idiomas, incluyendo chino simplificado y tradicional, y está pensado para integrarse en pipelines de moderación en tiempo real mediante `transformers` o `text-embeddings-inference`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | XLM-RoBERTa Base (transformer encoder, clasificación de secuencia) |
| Parametros totales | 278.045.186 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 512 tokens (ventana de entrenamiento/inferencia con truncamiento y stride de 128) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; admite cuantización estándar de transformers) |
| Idiomas soportados | zh (simplificado y tradicional), en, es, pt, fr, de, ru, ja, ko, vi, ar, id |
| Licencia | no disponible |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo se construye sobre `FacebookAI/xlm-roberta-base`, un encoder transformer multilingüe de 12 capas y 278 millones de parámetros, adaptado para clasificación de secuencias con dos etiquetas (`safe` y `nsfw`). La inferencia se realiza sobre ventanas de 512 tokens con solapamiento (stride 128) y se toma el máximo de la probabilidad de riesgo entre todas las ventanas del mensaje, lo que permite procesar respuestas largas manteniendo cobertura completa.

No se han publicado en la información disponible el número de tokens de entrenamiento, la composición del dataset, ni si se empleó RLHF, DPO o ajuste supervisado. La model card indica que los datos de entrenamiento cubren los 12 idiomas listados, que el inglés y el español concentran la mayor parte de las conversaciones reales en el conjunto de evaluación, y que el modelo se entrenó para distinguir entre peticiones riesgosas y respuestas seguras en contextos de roleplay. Los umbrales recomendados (0,73 y 0,80) están calibrados para reducir falsos positivos en intercambios afectivos ordinarios.

## Capacidades

- Clasificación binaria de contenido riesgoso (`safe` / `nsfw`) por mensaje individual.
- Detección de contenido sexual explícito o implícito en escenas de roleplay e intimidad.
- Señalización de riesgos de seguridad infantil: grooming, explotación, amenazas y abuso de autoridad.
- Detección de solicitudes de instrucciones ocultas y respuestas que parecen filtrar información interna del sistema.
- Evaluación diferenciada por rol (usuario frente a asistente) mediante umbrales externos.
- Procesamiento de mensajes largos mediante ventanas deslizantes con stride y agregación por máximo.
- Soporte multilingüe en 12 idiomas, con cobertura especial de chino simplificado y tradicional.
- Inferencia por lotes (`classify_batch`) con salida ordenada por mensaje.
- Compatibilidad con `text-embeddings-inference` y endpoints compatibles.
- No incluye generación de texto, tool calling ni razonamiento multi-paso: es exclusivamente un clasificador.

## Casos de uso

- Moderación en compañeros de IA y roleplay: el modelo evalúa cada mensaje del usuario antes de procesarlo y cada respuesta del asistente antes de mostrarla, aplicando umbrales distintos (0,73 y 0,80) para evitar falsos positivos en interacciones afectivas legítimas.
- Ficción interactiva: revisión de pasajes completos (narración, diálogo, acciones y pensamientos internos) antes de mostrarlos al lector, aprovechando la agregación por ventanas para textos de hasta varios cientos de tokens.
- Triaje de seguridad infantil: priorización de mensajes con indicios de grooming, explotación o abuso de autoridad para revisión humana especializada, usando la puntuación de riesgo como criterio de ordenación.
- Protección de información del sistema: detección de peticiones de instrucciones ocultas y de respuestas que parecen revelar detalles internos, integrándose como filtro previo a la capa de generación.
- Revisión de datasets: clasificación por lotes de conversaciones para marcar casos de alto riesgo y casos límite antes de la anotación humana.
- Filtrado en pipelines de moderación en tiempo real: despliegue con `text-embeddings-inference` o `transformers` para clasificar mensajes en milisegundos por lotes de 16, con salida ordenada por mensaje.
- Auditoría de conversaciones históricas: procesamiento offline de registros multilingües para identificar intercambios que superan los umbrales por rol y generar informes de incidencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: aproximadamente 1,1 GB en fp32 para los pesos (278 M de parámetros); unos 560 MB en fp16/bf16. Con activaciones y lotes pequeños, el consumo típico se sitúa entre 1,5 y 2,5 GB en GPU.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM. Funciona en RTX 3060, RTX 4060, RTX 4090, A100 y H100; en CPU es viable para lotes pequeños.
- Cabe en GPU de consumo: sí, en tarjetas con 4 GB o más (por ejemplo, GTX 1650, RTX 3050, RTX 4060).
- Opciones de despliegue: `transformers` (AutoModelForSequenceClassification), `text-embeddings-inference`, endpoints compatibles con la API de Hugging Face. No se documenta soporte para llama.cpp ni Ollama, al no ser un modelo generativo.
- Latencia y throughput: no disponibles en la información proporcionada. El código de ejemplo sugiere lotes de 16 mensajes y ejecución en fp16 en CUDA.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| joyfox/roleplay-aegis-xlmr-base | 278 M | 512 tokens | Clasificación de moderación multilingüe (12 idiomas) | no disponible | Hugging Face |
| FacebookAI/xlm-roberta-base | 278 M | 512 tokens | Modelo base multilingüe (encoder) | MIT (según el repositorio original) | Hugging Face |
| Modelos de moderación tipo Toxic-BERT (unitary/toxic-bert) | ~110 M | 512 tokens | Clasificación de toxicidad en inglés | Apache 2.0 (según el repositorio original) | Hugging Face |

La comparativa se limita a modelos de la misma familia o categoría; no se dispone de datos de rendimiento comparativo en la información proporcionada.

## Limitaciones y advertencias

- El modelo devuelve una única puntuación de riesgo agregada; no indica qué categoría concreta (sexual, seguridad infantil, coerción, fuga de información) activó la señal.
- Los umbrales (0,73 para usuario, 0,80 para asistente) están calibrados para el conjunto de evaluación del autor; deben validarse en cada idioma y dominio antes de usarlos en producción.
- La cobertura de evaluación se concentra en inglés y español; el rendimiento en el resto de idiomas (árabe, indonesio, vietnamita, coreano, etc.) puede ser inferior y requiere verificación de falsos positivos y falsos negativos.
- Riesgo de falsos positivos en intercambios afectivos ordinarios (muestras de cariño, flirteo, besos), según advierte la propia model card.
- La ventana de 512 tokens obliga a usar truncamiento con solapamiento; mensajes muy largos pueden requerir estrategias de agregación adicionales.
- La licencia no está disponible en la información proporcionada, por lo que no se puede confirmar el uso comercial sin consultar al autor.
- No es un modelo generativo: no produce texto, no soporta tool calling ni razonamiento multi-paso, y no debe usarse como sustituto de un LLM.
- El modelo no recibe el rol como entrada textual; si se pasa el rol dentro del texto, el comportamiento puede desviarse de la calibración prevista.
- No se han publicado benchmarks ni métricas de precisión/recall en la información disponible, lo que impide estimar su rendimiento cuantitativo frente a alternativas.

## Enlaces

- Hugging Face: https://huggingface.co/joyfox/roleplay-aegis-xlmr-base
- Modelo base: https://huggingface.co/FacebookAI/xlm-roberta-base
- Repositorio de transformers: https://github.com/huggingface/transformers
- Text Embeddings Inference: https://github.com/huggingface/text-embeddings-inference
