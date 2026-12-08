# Kaspar/anti-scraping_best_model_modernbert_sentence

## Resumen

El modelo `Kaspar/anti-scraping_best_model_modernbert_sentence` es un clasificador binario de frases diseñado para detectar cláusulas anti-scraping en los términos de servicio de plataformas en línea. Se trata de un fine-tuning de `answerdotai/ModernBERT-base`, un transformer encoder de la familia ModernBERT publicada por Answer.AI y LightOn, adaptado a una tarea muy concreta de clasificación de texto legal. El autor del ajuste es el usuario de Hugging Face identificado como Kaspar, y el modelo se publicó en noviembre de 2026.

El problema que resuelve es acotado pero relevante para equipos que construyen pipelines de scraping legal o de análisis de condiciones de uso: identificar automáticamente si una frase concreta de unos términos de servicio pertenece a una cláusula que prohíbe o limita el scraping. Frente a un LLM generativo, un encoder de 149,6 millones de parámetros ofrece una alternativa mucho más barata en inferencia y con una latencia muy baja para clasificación a nivel de frase.

La relevancia del modelo es limitada: apenas 42 descargas, sin likes, sin licencia declarada y con un conjunto de entrenamiento pequeño (1.293 ejemplos de entrenamiento y 229 de test). Es un artefacto de nicho, útil como referencia o como punto de partida para quien necesite una tarea similar, pero no un modelo de propósito general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (ModernBERT), fine-tuning para clasificación de texto |
| Parametros totales | 149.606.402 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (ModernBERT-base soporta hasta 8.192 tokens, aunque no se confirma en la model card) |
| Tipos de cuantizacion | no disponible; al ser safetensors en fp32/fp16 es cuantizable a int8 con herramientas estandar, pero no se documenta |
| Idiomas soportados | no disponible (la model card no declara idiomas; los datos de entrenamiento parecen en ingles) |
| Licencia | no disponible |
| Formato de pesos | safetensors |
| Tamano del repo | 1,2 GB |
| Pipeline | text-classification |
| Modelo base | answerdotai/ModernBERT-base |
| Descargas | 42 |
| Fecha de creacion | 2026-11-25 |

## Arquitectura y entrenamiento

El modelo parte de `answerdotai/ModernBERT-base`, un transformer encoder de tipo BERT modernizado que incorpora rotatory position embeddings (RoPE), attention con FlashAttention-2, capas sin sesgo y una longitud de contexto nativa mucho mayor que la de BERT clásico. Sobre esa base, el autor ha añadido una cabeza de clasificación binaria para producir una etiqueta por frase (1 = la frase pertenece a una cláusula anti-scraping; 0 = no pertenece). No se documenta ningún cambio arquitectónico adicional más allá del fine-tuning supervisado estándar.

El entrenamiento se realizó sobre `anti-scraping_annotations.csv`, un conjunto de frases etiquetadas por modelos de Claude, con una etiqueta por frase distinta: 1.293 ejemplos de entrenamiento y 229 de test (el 15% de las frases distintas). No se especifica el número de épocas, la tasa de aprendizaje, el tamaño de batch ni si hubo validación cruzada. Tampoco se indica si se aplicó algún tipo de aumento de datos o balanceo de clases. La model card menciona un `classifier_config.json` con los ajustes de aplicación del modelo, pero no se detalla su contenido.

## Capacidades

- Clasificación binaria de frases: determina si una frase concreta pertenece a una cláusula anti-scraping en términos de servicio.
- Entrada a nivel de frase: el modelo espera una única frase como entrada, no documentos completos.
- Inferencia de baja latencia: al ser un encoder de 149,6 M de parámetros, es adecuado para clasificar grandes volúmenes de frases en pipelines.
- Compatible con text-embeddings-inference y endpoints de Hugging Face, según los tags del repositorio.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso.
- No tiene capacidades multilingües declaradas.
- No tiene modo thinking, visión ni audio.

## Casos de uso

- Auditoría de términos de servicio: procesar un corpus de condiciones de uso de plataformas y clasificar cada frase para identificar cuáles contienen cláusulas anti-scraping, facilitando la revisión legal o la construcción de un mapa de restricciones por plataforma.
- Filtrado previo en pipelines de scraping: antes de lanzar un crawler sobre una plataforma, clasificar automáticamente sus términos para detectar restricciones explícitas y decidir si se requiere revisión humana.
- Construcción de datasets etiquetados: usar el modelo como etiquetador débil para generar un conjunto inicial de frases anti-scraping que luego se revise manualmente, reduciendo el coste de anotación.
- Monitorización de cambios en condiciones de uso: ejecutar el clasificador periódicamente sobre las versiones actualizadas de los términos de servicio y detectar nuevas cláusulas anti-scraping mediante diferencias entre clasificaciones.
- Investigación académica sobre regulación del scraping: clasificar grandes corpus de términos de servicio para estudiar la prevalencia y evolución de cláusulas anti-scraping en distintos sectores.
- Enrutado en atención al cliente o soporte legal: clasificar consultas o fragmentos de contratos para derivar automáticamente los que mencionan restricciones de scraping a un equipo especializado.

## Benchmarks y rendimiento

La model card reporta métricas sobre el conjunto de test (229 ejemplos):

| Metrica | Valor |
|---|---|
| Accuracy | 0,996 |
| Precision | 1,0 |
| Recall | 0,958 |
| F1 | 0,979 |

No se han publicado resultados comparativos con otros modelos en la información disponible. Las métricas proceden únicamente del autor y no han sido verificadas de forma independiente. El conjunto de test es pequeño (229 ejemplos), lo que limita la robustez estadística de las cifras.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 0,6 GB para los pesos (149,6 M de parámetros × 4 bytes), más overhead de activaciones y tokenizador; en la práctica, menos de 2 GB.
- VRAM estimada en fp16: aproximadamente 0,3 GB para los pesos.
- VRAM estimada en int8: aproximadamente 0,15 GB para los pesos.
- Cabe holgadamente en cualquier GPU consumer, incluidas GTX 1650, RTX 3060, RTX 4060 o superiores; también puede ejecutarse en CPU para volúmenes moderados.
- GPU recomendadas para alto throughput: A100, H100, L40S o RTX 4090, aunque el modelo es lo bastante pequeño como para que una sola GPU consumer sea suficiente en la mayoría de casos.
- Opciones de despliegue: transformers con PyTorch, text-embeddings-inference (soportado según los tags), ONNX Runtime, o cuantización a int8 con herramientas estándar. No se documenta soporte explícito de vLLM, llama.cpp u Ollama (son herramientas orientadas a modelos generativos, no a encoders de clasificación).
- Latencia y throughput: no disponibles en la información proporcionada. Por el tamaño del modelo, se espera un throughput alto en GPU (miles de frases por segundo en batch), pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Kaspar/anti-scraping_best_model_modernbert_sentence | 149,6 M | no disponible | Clasificación binaria anti-scraping | no disponible | Hugging Face, 42 descargas |
| answerdotai/ModernBERT-base | 149,6 M | 8.192 tokens (según documentación del modelo base) | Encoder de propósito general | Apache 2.0 (según el modelo base) | Hugging Face, ampliamente usado |
| BERT-base (google-bert/bert-base-uncased) | 110 M | 512 tokens | Encoder de propósito general | Apache 2.0 | Hugging Face, muy usado |

La comparación con el modelo base es la más directa: este fine-tuning hereda la arquitectura y el tamaño de ModernBERT-base, pero sustituye la cabeza de masked language modeling por una de clasificación binaria y lo especializa en una tarea muy concreta. Frente a BERT-base, ModernBERT-base ofrece mayor contexto nativo y mejoras de eficiencia, aunque para esta tarea concreta la diferencia práctica no está documentada. No se conocen otros clasificadores públicos específicos de cláusulas anti-scraping con los que comparar directamente.

## Limitaciones y advertencias

- Conjunto de entrenamiento pequeño (1.293 ejemplos) y etiquetado por modelos de Claude, no por anotadores humanos: existe riesgo de sesgo de anotación heredado del etiquetador automático.
- El conjunto de test es de solo 229 ejemplos, por lo que las métricas reportadas (accuracy 0,996, F1 0,979) tienen un intervalo de confianza amplio y no deben tomarse como garantía en producción.
- El modelo clasifica frases aisladas, no documentos completos: pierde el contexto de frases adyacentes, lo que puede afectar a la detección de cláusulas que dependen de referencias cruzadas.
- No se declara licencia: no está claro si se permite uso comercial. Conviene contactar con el autor antes de integrarlo en un producto.
- No se declaran idiomas soportados: los datos de entrenamiento parecen en inglés, y no hay evidencia de que funcione en castellano u otros idiomas.
- Riesgo de alucinación: al ser un clasificador, no genera texto, pero puede producir falsos positivos o falsos negativos sistemáticos en dominios distintos al de entrenamiento (por ejemplo, términos de servicio de sectores no representados).
- Sin mantenimiento documentado: el modelo tiene 42 descargas y 0 likes, lo que sugiere poca validación comunitaria.
- El archivo `classifier_config.json` mencionado en la model card no se detalla, por lo que se desconoce si hay umbrales de decisión o preprocesado específico necesario para replicar los resultados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Kaspar/anti-scraping_best_model_modernbert_sentence
- Modelo base: https://huggingface.co/answerdotai/ModernBERT-base
- Resultados de búsqueda web: no se han encontrado enlaces relevantes al modelo; los resultados devueltos (Wikipedia sobre TEQ, GDR TeQ del CNRS) no guardan relación con este modelo.
