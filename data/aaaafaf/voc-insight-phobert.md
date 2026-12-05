# aaaafaf/voc-insight-phobert

## Resumen

VoC Insight – PhoBERT ABSA (ONNX) es un modelo de análisis de sentimiento basado en aspectos (aspect-based sentiment analysis, ABSA) para vietnamita, desarrollado por el usuario aaaafaf. Parte del modelo preentrenado `vinai/phobert-base-v2` y se ha ajustado fino sobre el conjunto de datos UIT-ViSFD, que cubre 10 aspectos con 3 polaridades de sentimiento cada uno. El resultado se exporta a ONNX en fp32 y en una copia cuantizada dinámicamente a int8, lo que facilita su despliegue en entornos de producción sin depender de frameworks de deep learning pesados.

El modelo resuelve una tarea concreta y acotada: extraer, para un texto en vietnamita, el sentimiento asociado a aspectos específicos (por ejemplo, calidad del producto, precio o servicio). No es un modelo generativo ni un asistente conversacional, sino un clasificador de secuencias derivado de una arquitectura transformer encoder (RoBERTa adaptado al vietnamita). Su relevancia radica en la combinación de un backbone específico para vietnamita con un formato ONNX listo para inferencia y una versión int8 que reduce requisitos de memoria.

El repositorio ocupa 0,8 GB y no registra descargas ni interacciones en el momento de la consulta. La información pública disponible es muy limitada: la model card es breve y remite al repositorio de GitHub del autor para código, métricas y notas de licencia. No se detallan hiperparámetros de entrenamiento, composición exacta del dataset ni resultados de evaluación en la propia model card.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (PhoBERT-base-v2, basado en RoBERTa) |
| Parametros totales | no disponible (PhoBERT-base-v2 tiene aproximadamente 135 M, dato no confirmado en la informacion proporcionada) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | fp32 (ONNX) e int8 (cuantizacion dinamica, ONNX) |
| Idiomas soportados | vietnamita (vi) |
| Licencia | AGPL-3.0 |
| Formato de pesos | ONNX (`model.onnx`, `model.int8.onnx`) |

## Arquitectura y entrenamiento

El modelo se construye sobre `vinai/phobert-base-v2`, un transformer encoder de tipo RoBERTa preentrenado específicamente para vietnamita. Sobre ese backbone se realiza un ajuste fino para la tarea ABSA, con una cabeza de clasificación que predice, para cada aspecto, una de tres polaridades de sentimiento. El ajuste se lleva a cabo sobre UIT-ViSFD (Phan et al., 2021, arXiv:2105.15079), un corpus de reseñas de comercio electrónico en vietnamita anotado a nivel de aspecto.

El resultado se exporta a ONNX en fp32 y se genera además una copia cuantizada dinámicamente a int8. El preprocesado es un requisito explícito: la entrada debe segmentarse en palabras con pyvi (la model card menciona `voc.preprocess.segment`), lo que es habitual en modelos PhoBERT porque su tokenizador se entrenó sobre texto ya segmentado. No se especifican en la información disponible el número de tokens de entrenamiento, la composición detallada del dataset ni si se aplicaron técnicas de regularización o ajuste adicional más allá del fine-tuning supervisado.

## Capacidades

- Clasificación de sentimiento a nivel de aspecto en vietnamita: para cada aspecto definido (10 en UIT-ViSFD) predice polaridad positiva, negativa o neutra.
- Procesamiento de texto de reseñas y opiniones de comercio electrónico.
- Inferencia ligera mediante ONNX Runtime, sin necesidad de PyTorch en producción.
- Ejecución con cuantización int8 para reducir huella de memoria y acelerar en CPU.
- Soporte multilingüe limitado al vietnamita; no se declaran otros idiomas.
- No se documentan capacidades de generación de texto, tool calling, agentes, visión, audio ni modo de razonamiento extendido.

## Casos de uso

- Análisis de reseñas de comercio electrónico: dado un conjunto de opiniones en vietnamita, el modelo identifica el sentimiento hacia aspectos como calidad, precio o envío, permitiendo agregar métricas por aspecto en dashboards de producto.
- Monitorización de voz del cliente (VoC): integrado en un pipeline que segmenta con pyvi y ejecuta ONNX Runtime, permite procesar lotes de encuestas o tickets y extraer qué aspectos generan insatisfacción.
- Enrutamiento de quejas en atención al cliente: la polaridad por aspecto puede dirigir tickets al equipo correspondiente (por ejemplo, logística si el aspecto "envío" es negativo).
- Análisis competitivo de producto: comparar la percepción por aspecto entre distintas marcas a partir de reseñas públicas.
- Despliegue en entornos con recursos limitados: la versión int8 en ONNX permite servir el modelo en CPU sin GPU, útil para microservicios o edge.
- Investigación en ABSA para vietnamita: sirve como baseline reproducible sobre UIT-ViSFD y como referencia de exportación ONNX para experimentos académicos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no aplica en CPU; en GPU, un modelo encoder de este tamaño (aproximadamente 135 M de parámetros) cabe holgadamente en cualquier GPU consumer con 4 GB o más.
- GPU recomendadas: no se especifican; por tamaño, una RTX 3060 o superior sería suficiente, aunque el modelo está pensado para inferencia ONNX, habitualmente en CPU.
- Cabe en GPU consumer: sí, con amplio margen, incluso en modelos de gama baja.
- Opciones de despliegue: ONNX Runtime (formato nativo del repo); no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI, que no son aplicables a este tipo de modelo encoder.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Formato |
|---|---|---|---|---|---|
| aaaafaf/voc-insight-phobert | no disponible (~135 M en el backbone) | no disponible | ABSA vietnamita | AGPL-3.0 | ONNX fp32/int8 |
| vinai/phobert-base-v2 | ~135 M | no disponible | LM enmascarado vietnamita | MIT (según repo original) | PyTorch/safetensors |
| Modelos ABSA multilingües (p. ej. XLM-R fine-tuned) | ~270 M | 512 tokens típicamente | ABSA multilingüe | variable | PyTorch |

La comparación cuantitativa de rendimiento no está disponible porque el autor no publica métricas en la model card. La principal diferencia frente al backbone base es la especialización en la tarea ABSA y el formato ONNX listo para producción.

## Limitaciones y advertencias

- Entrada obligatoriamente segmentada con pyvi; si se pasa texto sin segmentar, los resultados pueden degradarse de forma significativa.
- Dominio acotado: entrenado sobre UIT-ViSFD (reseñas de comercio electrónico), por lo que la generalización a otros dominios o registros no está garantizada.
- Solo vietnamita; no soporta castellano ni otros idiomas.
- Riesgo de alucinación no aplica en sentido generativo, pero sí de clasificaciones erróneas en textos ambiguos, irónicos o fuera de dominio.
- Licencia AGPL-3.0: impone obligaciones copyleft fuertes; el uso comercial en servicios en red requiere revisión legal y, potencialmente, liberar el código derivado.
- UIT-ViSFD es de uso exclusivamente para investigación según la model card; esto puede restringir el uso comercial del modelo ajustado.
- No se publican métricas de evaluación ni detalles de entrenamiento, lo que dificulta validar su calidad antes de desplegarlo.
- Repositorio sin descargas ni validación comunitaria; madurez y mantenimiento inciertos.
- Fecha de creación del repositorio en 2026, posterior a la fecha habitual de referencia; conviene verificar la vigencia de los enlaces.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/aaaafaf/voc-insight-phobert
- Repositorio de código, métricas y notas de licencia: https://github.com/Cuong2505/voc-insight
- Modelo base: https://huggingface.co/vinai/phobert-base-v2
- Paper de UIT-ViSFD: https://arxiv.org/abs/2105.15079
