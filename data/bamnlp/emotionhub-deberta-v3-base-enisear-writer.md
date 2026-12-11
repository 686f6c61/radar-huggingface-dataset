# bamnlp/emotionhub-deberta-v3-base-enisear-writer

## Resumen

El modelo `bamnlp/emotionhub-deberta-v3-base-enisear-writer` es un clasificador de emociones en texto en inglés desarrollado por BamNLP (Universidad de Bamberg) como parte de la plataforma emotionanalysis.de. Se trata de un fine-tuning de `microsoft/deberta-v3-base` para la tarea de clasificación multi-etiqueta de emociones, con seis categorías: ira, asco, miedo, alegría, tristeza y vergüenza/culpa. El modelo resuelve el problema de detectar simultáneamente múltiples emociones en un mismo texto, algo que los clasificadores de etiqueta única no permiten.

Con 184,4 millones de parámetros y un tamaño de repositorio de 0,4 GB, es un modelo compacto orientado a inferencia eficiente. Se ha entrenado específicamente sobre el corpus enISEAR en su variante "writer" (perspectiva del escritor), un corpus de eventos emocionales en inglés anotado mediante crowdsourcing. Su ventana de contexto efectiva para clasificación está limitada a 256 tokens por la configuración de tokenización del ejemplo de uso.

Es relevante porque forma parte de un ecosistema unificado de modelos de emoción (EmotionHub) con formatos de datos y etiquetas homogéneos, lo que facilita la comparación y el despliegue en pipelines de análisis emocional. La licencia CC BY 4.0 permite uso comercial con atribución.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (DeBERTa-v2, base) |
| Parametros totales | 184.426.758 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 512 tokens (máximo del backbone); el ejemplo de uso trunca a 256 |
| Tipos de cuantizacion | no disponible (pesos publicados en float16; compatible con cuantización estándar de transformers) |
| Idiomas soportados | en (inglés) |
| Licencia | CC BY 4.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo se basa en DeBERTa-v3-base (arquitectura DeBERTa-v2 según los tags del repositorio), un transformer encoder con atención desacoplada y mecanismo de atención con posición relativa. Sobre el backbone se añade una cabeza de clasificación de secuencias con seis salidas, una por emoción, y se aplica una función sigmoide para obtener una probabilidad independiente por etiqueta (clasificación multi-etiqueta).

El entrenamiento se realizó sobre el corpus enISEAR (variante writer), descrito en Troiano, Padó y Klinger (2019), con semilla 13. No se especifican en la información disponible el número de tokens de entrenamiento, la composición exacta del dataset ni si hubo etapas de RLHF o DPO (no aplicable en un clasificador). La innovación destacable es el uso de umbrales por emoción ajustados (anger 0.50, disgust 0.90, fear 0.50, joy 0.80, sadness 0.20, shame_guilt 0.90) almacenados en `card.json`, que permiten calibrar la precisión y el recall de forma independiente por clase.

## Capacidades

- Clasificación multi-etiqueta de emociones en inglés: ira, asco, miedo, alegría, tristeza y vergüenza/culpa.
- Salida de una probabilidad independiente por emoción mediante sigmoide sobre los logits.
- Predicción con umbrales calibrados por clase; si ninguna etiqueta supera su umbral, se devuelve la más probable.
- Procesamiento de textos cortos y medios (hasta 512 tokens del backbone; ejemplo de uso con truncación a 256).
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- No tiene capacidades de visión, audio ni modo de razonamiento explícito.
- Capacidad multilingüe limitada al inglés.

## Casos de uso

- Análisis de sentimiento emocional en redes sociales: clasificar publicaciones en inglés para detectar emociones dominantes y combinaciones (por ejemplo, ira y asco simultáneos) en estudios de opinión o monitorización de marca.
- Moderación de comunidades: identificar mensajes con alta probabilidad de ira o vergüenza/culpa para priorizar la revisión humana, usando los umbrales ajustados para reducir falsos positivos.
- Investigación en psicología y lingüística: anotación automática de corpus de eventos emocionales con un modelo entrenado sobre enISEAR, facilitando la reproducibilidad de estudios.
- Atención al cliente: enrutar tickets o reseñas según la emoción detectada (por ejemplo, tristeza hacia soporte empático, ira hacia resolución de conflictos) en sistemas angloparlantes.
- Análisis de reseñas de productos: extraer perfiles emocionales de opiniones para segmentar la retroalimentación y detectar insatisfacción más allá de la polaridad positiva/negativa.
- Monitorización de bienestar en foros: detectar señales de tristeza o vergüenza/culpa en textos de apoyo entre pares para activar protocolos de intervención.
- Etiquetado de datos para entrenamiento: usar el modelo como anotador débil en pipelines de etiquetado semiautomático de emociones en inglés.

## Benchmarks y rendimiento

| Benchmark | Resultado | Contexto |
|---|---|---|
| Macro-F1 de validación (enISEAR writer) | 0,849 | Conjunto de validación del corpus de entrenamiento |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en float16: aproximadamente 0,4-0,5 GB para los pesos, más overhead de activaciones; en la práctica menos de 2 GB para lotes pequeños.
- VRAM estimada en float32: aproximadamente 0,8-1 GB para los pesos.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4090) es suficiente; también funciona en CPU para volúmenes moderados.
- Cabe en GPU consumer sin problemas, incluidas GPUs con 4-6 GB de VRAM.
- Opciones de despliegue: transformers (PyTorch), Text Embeddings Inference (el tag `text-embeddings-inference` está presente), endpoints compatibles, ONNX Runtime y cuantización dinámica de PyTorch.
- Latencia y throughput: no disponibles en la información proporcionada; por el tamaño del modelo se espera un throughput alto en GPU y aceptable en CPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| bamnlp/emotionhub-deberta-v3-base-enisear-writer | 184,4 M | 512 | Clasificación multi-etiqueta de emociones (en) | CC BY 4.0 | Hugging Face |
| bamnlp/emotionhub-deberta-v3-base-enisear-reader (variante del mismo ecosistema) | no disponible | no disponible | Clasificación de emociones (perspectiva lector) | no disponible | Hugging Face (referencia del ecosistema) |
| microsoft/deberta-v3-base | 184,4 M | 512 | Modelo base (no clasificador de emociones) | MIT | Hugging Face |

No se dispone de datos de benchmarks comparativos con otros clasificadores de emoción en la información proporcionada.

## Limitaciones y advertencias

- Entrenado únicamente en inglés; su uso en otros idiomas no está validado y probablemente degrade el rendimiento.
- Entrenado sobre enISEAR (variante writer), un corpus de eventos emocionales con anotación crowdsourced; puede heredar sesgos de anotación y de dominio (textos de eventos personales).
- Riesgo de alucinación no aplicable en sentido generativo, pero sí de falsos positivos y negativos en la clasificación, especialmente en textos ambiguos o irónicos.
- Los umbrales por emoción están ajustados para el conjunto de validación de enISEAR; pueden requerir recalibración en otros dominios.
- La ventana efectiva del ejemplo de uso es de 256 tokens; textos más largos se truncan y pueden perder información emocional relevante.
- Licencia CC BY 4.0: permite uso comercial con atribución; es necesario citar los papers del corpus de entrenamiento (Troiano et al., 2019).
- El modelo tiene pocas descargas (15) y ningún "like", lo que sugiere validación limitada por parte de la comunidad.
- No es un modelo generativo: no produce texto, solo etiquetas y probabilidades.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/bamnlp/emotionhub-deberta-v3-base-enisear-writer
- Modelo base: https://huggingface.co/microsoft/deberta-v3-base
- Plataforma emotionanalysis.de: https://www.emotionanalysis.de/
- Datasets enISEAR (formato unificado): https://www.emotionanalysis.de/datasets/#enisear@writer
- Paper de enISEAR: https://aclanthology.org/P19-1391/
