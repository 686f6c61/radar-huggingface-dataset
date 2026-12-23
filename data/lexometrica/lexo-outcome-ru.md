# lexometrica/lexo-outcome-ru

## Resumen

Lexo Outcome es un clasificador compacto de texto en ruso desarrollado por Lexometrica, fine-tuneado a partir de `cointegrated/rubert-tiny2`, que determina si una demanda en un laudo de un tribunal mercantil ruso (*arbitrazh*) fue estimada en su totalidad, estimada parcialmente o desestimada. El modelo lee la parte resolutiva de una sentencia ya dictada (el texto posterior a «РЕШИЛ») y devuelve una de tres etiquetas en ruso.

Con 29,2 millones de parámetros y una ventana de 2.048 tokens, su propuesta de valor es el coste computacional: aproximadamente 2 ms por decisión en Apple Silicon (MPS, batch 8), unas tres órdenes de magnitud más rápido que un LLM en zero-shot, con un macro-F1 de 0,926 en un conjunto de test de 497 decisiones. Forma parte de la familia Lexo, una colección de modelos de propósito único para texto legal ruso que Lexometrica integra en su pipeline de extracción estructurada.

Es relevante ahora porque demuestra que un modelo pequeño entrenado solo con etiquetas aprende las formulaciones decisivas de las sentencias sin reglas escritas a mano, acercándose a dos puntos de un baseline de expresiones regulares (0,949), y porque el enfoque es extensible a campos donde las reglas no son viables, como la categoría de disputa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BERT (fine-tune de `cointegrated/rubert-tiny2`) |
| Parametros totales | 29.194.707 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 2.048 tokens |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Ruso (ru) |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un transformer encoder BERT de 29,2 millones de parámetros, obtenido mediante fine-tuning de `cointegrated/rubert-tiny2` para clasificación de secuencias con tres clases. La entrada es únicamente la parte resolutiva de la sentencia (texto posterior a «РЕШИЛ», incluida la forma espaciada «Р Е Ш И Л»); el modelo no ha sido evaluado con el texto completo de una decisión. Se requiere `truncation=True` y `max_length=2048`, ya que el límite es de 2.048 tokens y el texto más largo se recorta por el final.

Los datos de entrenamiento proceden de decisiones publicadas en el banco de decisiones de los tribunales mercantiles rusos (ras.arbitr.ru), concretamente de la categoría de disputas sobre protección de la reputación empresarial en primera instancia. El conjunto de entrenamiento consta de 2.483 decisiones de primera instancia; el conjunto de test reservado tiene 497 decisiones (293 desestimadas, 126 estimadas en su totalidad, 78 estimadas parcialmente), abierto una sola vez. La partición train/test es por documento, no por caso. No se especifican en la información disponible el número de tokens de entrenamiento, la composición detallada del dataset ni si se aplicaron técnicas de RLHF o DPO.

## Capacidades

- Clasificación de texto en ruso en tres clases: «В иске отказать полностью» (desestimada), «Иск удовлетворить полностью» (estimada en su totalidad) e «Иск удовлетворить частично» (estimada parcialmente).
- Procesamiento de la parte resolutiva de sentencias mercantiles rusas, incluyendo la forma con letras espaciadas «Р Е Ш И Л».
- Inferencia de muy baja latencia: aproximadamente 2 ms por decisión en Apple Silicon con MPS y batch size 8.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni capacidades multimodales.
- Capacidad multilingüe limitada al ruso; no se ha medido su rendimiento en otros idiomas.
- No es un modelo generativo: no produce texto, solo etiquetas de clasificación con puntuación de confianza.

## Casos de uso

- Extracción estructurada en pipelines de analítica de litigios: el modelo clasifica automáticamente el resultado de cada sentencia en un flujo continuo de decisiones, con un coste de ~2 ms por documento que permite procesar volúmenes elevados sin recurrir a un LLM.
- Enriquecimiento de bases de datos jurisprudenciales: poblar el campo de resultado de la demanda en un sistema de gestión de casos a partir de la parte resolutiva ya extraída, reduciendo la revisión manual a los casos de baja confianza.
- Control de calidad sobre reglas existentes: usar el clasificador como segunda opinión frente a un baseline de expresiones regulares (0,949 de macro-F1) para detectar sentencias con formulaciones atípicas donde las reglas fallan.
- Filtrado previo en flujos de revisión legal: priorizar las decisiones estimadas parcialmente (la clase minoritaria, con 78 casos en el test) para revisión humana, ya que es la categoría con menor F1 (0,88).
- Prototipado rápido de modelos de la familia Lexo: servir como referencia y plantilla para fine-tunes similares sobre otros campos de la sentencia (categoría de disputa, etc.) donde las reglas no son viables.
- Despliegue en entornos con recursos limitados: al ser un modelo de 29,2M de parámetros con pesos safetensors y licencia MIT, puede ejecutarse en CPU o en hardware de consumo dentro de un servicio de clasificación de documentos legales.

## Benchmarks y rendimiento

Resultados declarados por el autor en el conjunto de test reservado de 497 decisiones (293 desestimadas / 126 estimadas en su totalidad / 78 estimadas parcialmente), abierto una sola vez:

| Metrica | Valor |
|---|---|
| Macro F1 | 0,926 |
| Accuracy | 0,952 |

Desglose por clase:

| Clase | Precision | Recall | F1 | Support |
|---|---|---|---|---|
| Desestimada | 1,00 | 0,98 | 0,99 | 293 |
| Estimada en su totalidad | 0,89 | 0,93 | 0,91 | 126 |
| Estimada parcialmente | 0,88 | 0,87 | 0,88 | 78 |

Matriz de confusión (filas: etiqueta real; columnas: salida del modelo):

| | Desestimada | En su totalidad | Parcialmente |
|---|---|---|---|
| Desestimada | 288 | 4 | 1 |
| En su totalidad | 1 | 117 | 8 |
| Parcialmente | 0 | 10 | 68 |

Comparativa con otros enfoques en el mismo conjunto de test:

| Metodo | Macro F1 | Accuracy |
|---|---|---|
| Baseline de reglas (expresiones regulares sobre la parte resolutiva) | 0,949 | 0,962 |
| LLM zero-shot (`qwen3.5`) | 0,940 | 0,956 |
| Este modelo | 0,926 | 0,952 |
| TF-IDF + regresión logística | 0,872 | 0,918 |
| Embeddings congelados BGE-M3 + regresión logística | 0,829 | 0,891 |
| Baseline de clase mayoritaria | 0,247 | 0,590 |

Notas de fiabilidad: dos entrenamientos con ajustes idénticos obtuvieron 0,911 y 0,926 en el mismo test; la validación cruzada de 5 pliegues sobre el conjunto de entrenamiento dio 0,928 ± 0,013. Los autores recomiendan tratar diferencias inferiores a ~0,015 como ruido. El baseline de reglas lidera en esta tarea porque el resultado está casi totalmente determinado por un conjunto reducido de formulaciones estándar; el modelo aprende esas formulaciones solo a partir de etiquetas y se queda a unos dos puntos.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 29,2M de parámetros en precisión completa (fp32) serían ~117 MB de pesos, y en fp16 ~58 MB, más el overhead de activaciones para secuencias de hasta 2.048 tokens.
- GPU recomendadas: no se especifican; el autor reporta mediciones en Apple Silicon con MPS, batch size 8.
- Cabe en cualquier GPU de consumo actual e incluso en CPU; no requiere GPU de datacenter (A100, H100) para inferencia.
- Opciones de despliegue: `transformers` con pipeline `text-classification` (uso documentado por el autor); el tag `text-embeddings-inference` y `endpoints_compatible` sugiere compatibilidad con TGI y endpoints gestionados. No se mencionan llama.cpp ni Ollama (el formato es safetensors, no GGUF).
- Latencia y throughput: ~2 ms por decisión en Apple Silicon (MPS, batch size 8), aproximadamente tres órdenes de magnitud más rápido que un LLM en la misma tarea.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Macro F1 (mismo test) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Lexo Outcome (este modelo) | 29,2M | 2.048 tokens | 0,926 | MIT | Hugging Face |
| Baseline de reglas (expresiones regulares) | No aplica | No aplica | 0,949 | No disponible | No es un modelo |
| LLM zero-shot (`qwen3.5`) | No disponible | No disponible | 0,940 | No disponible | No disponible |
| TF-IDF + regresión logística | No disponible | No disponible | 0,872 | No disponible | No disponible |
| Embeddings BGE-M3 + regresión logística | No disponible | No disponible | 0,829 | No disponible | No disponible |

No se dispone de datos de otros clasificadores BERT rusos comparables en la información proporcionada. La comparativa relevante es frente a enfoques alternativos sobre el mismo conjunto de test, donde el modelo se sitúa tercero, por detrás de las reglas y del LLM zero-shot, pero con una latencia muy inferior.

## Limitaciones y advertencias

- Dominio de entrenamiento restringido: decisiones de tribunales mercantiles rusos (*arbitrazh*) de primera instancia, categoría de protección de la reputación empresarial. La calidad en otras categorías de disputa, tribunales de jurisdicción general, apelaciones y casaciones no ha sido medida.
- Entrada limitada a la parte resolutiva: el modelo no ha sido evaluado con el texto completo de una sentencia; usar el documento entero puede degradar el rendimiento.
- Límite de 2.048 tokens: el texto más largo se recorta por el final, lo que puede eliminar información relevante si la parte resolutiva es extensa.
- No predice resultados: lee sentencias ya dictadas; no debe usarse para anticipar el desenlace de un caso.
- No sustituye la revisión legal humana.
- El baseline de reglas supera al modelo en esta tarea (0,949 frente a 0,926), por lo que en producción conviene evaluar si las reglas son suficientes.
- Varianza entre ejecuciones: diferencias inferiores a ~0,015 en macro-F1 deben considerarse ruido; dos entrenamientos idénticos dieron 0,911 y 0,926.
- La partición train/test es por documento, no por caso, lo que puede inflar ligeramente las métricas si un mismo caso genera varios documentos.
- Clase minoritaria con menor rendimiento: «estimada parcialmente» obtiene F1 de 0,88 con 78 casos de soporte, y es la clase más confundida con «estimada en su totalidad».
- Sesgos conocidos: no se documentan sesgos específicos en la información disponible.
- Licencia MIT: permite uso comercial sin restricciones significativas, pero el modelo base `cointegrated/rubert-tiny2` debe verificarse por separado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/lexometrica/lexo-outcome-ru
- Modelo base: https://huggingface.co/cointegrated/rubert-tiny2
- Lexometrica: https://lexometrica.com/
- Banco de decisiones de tribunales mercantiles rusos: https://ras.arbitr.ru/
