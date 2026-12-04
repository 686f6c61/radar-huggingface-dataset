# imradhe/cl2-disfluency-restoration-models

## Resumen

El repositorio `imradhe/cl2-disfluency-restoration-models` agrupa un conjunto de modelos de clasificación de tokens (token-classification) construidos mediante fine-tuning de `google-bert/bert-base-uncased` para la tarea de restauración de disfluencias en inglés. La restauración de disfluencias consiste en detectar y etiquetar en transcripciones de habla espontánea elementos como reparaciones, repeticiones, falsos inicios y muletillas, una tarea clásica en el corpus Switchboard (de ahí la etiqueta `switchboard`). El modelo se publica en Hugging Face con acceso restringido (gated), lo que exige aceptar condiciones antes de descargarlo.

La relevancia de este tipo de modelos es práctica: sirven como componente de preprocesado en pipelines de ASR (reconocimiento automático del habla) para "limpiar" transcripciones antes de alimentar sistemas de resumen, traducción o análisis. Al estar basado en BERT-base (encoder de 110 millones de parámetros), es ligero, rápido y desplegable en hardware modesto, lo que lo hace adecuado para procesar grandes volúmenes de transcripciones.

No obstante, la información pública disponible es muy limitada: el repositorio no incluye model card detallada, no hay resultados de benchmarks publicados y las descargas y likes son cero en el momento de redactar esta ficha. Todo lo que se describe a continuación se deriva de los metadatos del repositorio y de las características conocidas de la arquitectura base.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer encoder (BERT-base, fine-tuned para token classification) |
| Parámetros totales | ~110 millones (heredados de bert-base-uncased) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | 512 tokens (límite estándar de posiciones de BERT-base) |
| Tipos de cuantización | No disponible (pesos safetensors en precisión completa; cuantización posible vía herramientas externas) |
| Idiomas soportados | Inglés (en) |
| Licencia | other (licencia no estándar; requiere revisar los términos del repo) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo se basa en `google-bert/bert-base-uncased`, un transformer encoder de 12 capas, 768 dimensiones ocultas y 12 cabezas de atención, con ~110 millones de parámetros. Sobre esta base se ha realizado un fine-tuning para token classification, es decir, se añade una cabeza de clasificación sobre las representaciones contextuales de cada token para predecir etiquetas de disfluencia. El vocabulario es el WordPiece uncased estándar de BERT, con un límite de 512 posiciones de contexto.

La información sobre el entrenamiento es escasa. Las etiquetas del repositorio indican que se ha utilizado el corpus Switchboard, un conjunto de conversaciones telefónicas espontáneas en inglés anotado con fenómenos de disfluencia (repeticiones, reparaciones, falsos inicios). No se dispone de datos sobre el número de tokens de entrenamiento, la composición exacta del dataset, hiperparámetros, ni si se aplicaron técnicas de regularización o validación cruzada. Tampoco consta el uso de RLHF/DPO, algo esperable en un modelo encoder de clasificación. El repositorio parece contener varios modelos (el nombre en plural y el tamaño de 0,9 GB sugieren múltiples checkpoints), pero no se detalla su contenido.

## Capacidades

- Clasificación de tokens a nivel de palabra/subpalabra para identificar disfluencias en transcripciones en inglés.
- Detección de fenómenos típicos de habla espontánea: repeticiones, reparaciones, falsos inicios y muletillas (según la anotación de Switchboard).
- Procesamiento de secuencias de hasta 512 tokens por pasada.
- Integrable en pipelines de Hugging Face mediante la tarea `token-classification`.
- No soporta generación de texto, razonamiento, código ni matemáticas (es un encoder discriminativo).
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- Capacidad multilingüe limitada al inglés.
- No dispone de modo thinking, visión ni audio.

## Casos de uso

- Limpieza de transcripciones ASR: el modelo etiqueta disfluencias en la salida de un sistema de reconocimiento del habla para que un post-procesador las elimine o marque, mejorando la legibilidad de actas y subtítulos.
- Preprocesado para resumen automático: antes de pasar una transcripción a un modelo generativo, se eliminan repeticiones y falsos inicios para reducir ruido y longitud del contexto.
- Análisis lingüístico de corpus orales: investigadores pueden usar las etiquetas para estudiar la distribución de fenómenos de disfluencia en conversaciones espontáneas.
- Traducción automática de habla: al limpiar la fuente antes de traducir, se evitan artefactos como repeticiones traducidas literalmente.
- Entrenamiento de correctores de texto hablado: las etiquetas sirven como supervisión para modelos de restauración de puntuación y formato en transcripciones.
- Evaluación de calidad de ASR: la tasa de disfluencias detectadas puede usarse como métrica auxiliar para comparar sistemas de reconocimiento.
- Sistemas de subtitulado en directo: con 110 millones de parámetros, el modelo puede ejecutarse con baja latencia en CPU/GPU modesta para marcar disfluencias en tiempo casi real.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: ~0,5 GB en fp32 para los pesos (110 M parámetros), con overhead adicional de activaciones según el tamaño de lote; en la práctica, menos de 2 GB para lotes pequeños.
- GPU recomendadas: cualquier GPU consumer moderna sirve (RTX 3060, RTX 4090); también tarjetas de datacenter (A100, H100) para alto throughput por lotes.
- Cabe en GPU consumer: sí, en prácticamente cualquier GPU con al menos 2-4 GB de VRAM; también puede ejecutarse en CPU con latencia aceptable para lotes pequeños.
- Opciones de despliegue: Hugging Face `transformers` (pipeline `token-classification`), ONNX Runtime, TorchScript; para CPU, `optimum` con cuantización dinámica.
- Latencia y throughput: no disponibles; por el tamaño del modelo, se espera un throughput alto (miles de tokens por segundo en GPU), pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| imradhe/cl2-disfluency-restoration-models | ~110 M | 512 | Token classification (disfluencias) | other (gated) | Hugging Face, acceso restringido |
| google-bert/bert-base-uncased | ~110 M | 512 | Modelo base (MLM) | Apache 2.0 | Hugging Face, abierto |
| roberta-base | ~125 M | 512 | Modelo base (MLM) | MIT | Hugging Face, abierto |
| Modelos de restauración de disfluencias sobre Switchboard (genéricos) | Variable | Variable | Token classification | Variable | No disponible |

La comparación directa con otros modelos específicos de restauración de disfluencias no está disponible en la información proporcionada. Frente a los modelos base, la diferencia es el fine-tuning específico para la tarea, pero no hay métricas publicadas que cuantifiquen la mejora.

## Limitaciones y advertencias

- Acceso restringido (gated): es necesario aceptar condiciones en Hugging Face antes de descargar los pesos; esto puede limitar su uso en entornos automatizados.
- Licencia "other": no es una licencia estándar; es imprescindible revisar los términos del repositorio antes de cualquier uso comercial.
- Solo inglés: no soporta otros idiomas, lo que limita su aplicación en contextos multilingües.
- Contexto de 512 tokens: transcripciones largas deben segmentarse, lo que puede romper la coherencia de las anotaciones en los límites.
- Riesgo de error en dominios distintos de Switchboard: el modelo se ha entrenado (presumiblemente) en conversaciones telefónicas; su rendimiento en otros registros (reuniones, podcasts) no está documentado.
- Sin benchmarks publicados: no hay evidencia cuantitativa de su precisión, recall o F1, lo que dificulta evaluar su idoneidad frente a alternativas.
- Sesgos: al derivar de BERT-base entrenado con datos web, puede heredar sesgos lingüísticos y demográficos; no se documenta ningún análisis al respecto.
- Riesgo de alucinación: bajo en sentido generativo (es un clasificador), pero puede producir etiquetas erróneas en tokens ambiguos.
- Repositorio con cero descargas y sin model card detallada: madurez y mantenimiento inciertos; conviene validar el modelo en un conjunto propio antes de usarlo en producción.

## Enlaces

- Hugging Face: https://huggingface.co/imradhe/cl2-disfluency-restoration-models
- Modelo base: https://huggingface.co/google-bert/bert-base-uncased
- Corpus Switchboard (referencia general): no disponible en la información proporcionada.
