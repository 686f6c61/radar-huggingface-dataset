# IMP1P1/isom5160-hw3-web-attack-detector

## Resumen

El modelo `IMP1P1/isom5160-hw3-web-attack-detector` es un clasificador binario de texto construido a partir de DistilBERT (`distilbert-base-uncased`) mediante fine-tuning supervisado. Su tarea es distinguir entre tráfico benigno (etiqueta 0) y cargas maliciosas o payloads de ataque web (etiqueta 1) a partir de texto de peticiones HTTP o líneas de log. Lo publica el usuario IMP1P1 en el contexto de la asignatura ISOM5160 (Homework 3), por lo que se trata de un prototipo docente y no de un sistema listo para producción.

El modelo resuelve un problema clásico de seguridad aplicada: la detección de patrones de ataque en el tráfico web (inyección SQL, XSS, traversal de rutas, etc.) mediante clasificación de secuencias de texto. Con 66.955.010 parámetros y un tamaño de repositorio de 0,3 GB, es lo bastante pequeño para ejecutarse en CPU o en GPU de consumo, lo que lo hace atractivo como componente de filtrado en pipelines de WAF o como base para experimentación académica.

Es relevante ahora por su carácter didáctico y por mostrar el flujo completo de fine-tuning de un transformer encoder para una tarea de seguridad, con métricas de validación explícitas (97,625% de accuracy sobre 800 ejemplos balanceados). No obstante, sus propias limitaciones declaradas (falsos positivos en formatos HTTP ordinarios) lo sitúan como punto de partida, no como solución desplegable.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (DistilBERT, 6 capas, destilado de BERT-base) con cabeza de clasificación binaria |
| Parametros totales | 66.955.010 |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | 512 tokens nativos de DistilBERT; el autor recomienda truncar a 256 tokens |
| Tipos de cuantizacion | no disponible (pesos en safetensors; cuantización no documentada por el autor) |
| Idiomas soportados | no disponible (modelo base entrenado en inglés; el autor no declara idiomas) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura es un transformer encoder de tipo DistilBERT, con 6 capas, 66 millones de parámetros y atención bidireccional completa. Sobre la representación del token `[CLS]` se añadió una cabeza de clasificación lineal con dos salidas (benigno / payload). El modelo parte de los pesos preentrenados de `distilbert-base-uncased`, que ya incorpora conocimiento lingüístico del inglés, y se ajusta de extremo a extremo sobre la tarea de clasificación.

El entrenamiento se realizó sobre 2.400 ejemplos balanceados del dataset `YangYang-Research/web-attack-detection`, con una validación disjunta y también balanceada de 800 ejemplos. El checkpoint seleccionado corresponde a la época 3, con una accuracy de validación del 97,625% (781/800), 14 falsos positivos y 5 falsos negativos. No se documentan en la información disponible detalles sobre hiperparámetros, número de tokens de entrenamiento, técnicas de aumento de datos ni uso de RLHF/DPO; al tratarse de una tarea de clasificación supervisada, no cabe esperar alineamiento por preferencias.

## Capacidades

- Clasificación binaria de texto: distingue entre tráfico benigno y payload malicioso en peticiones HTTP o líneas de log.
- Detección de patrones de ataque web: inyección SQL, XSS, path traversal y otras cargas habituales presentes en el dataset de entrenamiento.
- Procesamiento de secuencias de hasta 256 tokens recomendados (512 nativos), adecuado para líneas de log y peticiones HTTP típicas.
- Inferencia rápida en CPU y GPU de consumo gracias a su tamaño reducido (67 M de parámetros).
- No soporta tool calling, function calling, agentes, razonamiento multi-paso, visión, audio ni modo thinking.
- Capacidades multilingües no documentadas; el modelo base es `uncased` en inglés, por lo que el rendimiento en otros idiomas es incierto.

## Casos de uso

- Filtrado preliminar en un WAF: el modelo puede clasificar cada petición HTTP entrante como benigna o sospechosa antes de pasarla a reglas más costosas, reduciendo la carga de inspección profunda. Su tamaño permite desplegarlo en el mismo host del proxy.
- Enriquecimiento de logs de seguridad: procesar líneas de log de servidores web para etiquetar automáticamente eventos sospechosos y priorizar alertas en un SIEM, usando truncamiento a 256 tokens para mantener el throughput.
- Generación de datasets etiquetados: usar el modelo como etiquetador débil sobre grandes volúmenes de tráfico para crear conjuntos de entrenamiento de modelos mayores, con revisión humana de los falsos positivos conocidos.
- Prototipado docente y experimentación: base para prácticas de fine-tuning, evaluación de clasificadores de seguridad y comparación de arquitecturas encoder en asignaturas de ML aplicado.
- Detección de payloads en APIs REST: clasificar cuerpos de petición JSON o parámetros de query en busca de patrones de inyección antes de que lleguen a la capa de aplicación.
- Análisis forense offline: pasar retroactivamente logs históricos por el clasificador para identificar incidentes no detectados, aceptando la latencia de proceso por lotes.
- Componente de ensemble: combinar su salida con reglas deterministas o con un modelo mayor para reducir falsos negativos en un sistema de detección en cascada.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Accuracy de validación (800 ejemplos balanceados) | 97,625% (781/800) |
| Falsos positivos | 14 |
| Falsos negativos | 5 |
| Checkpoint seleccionado | época 3 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible, ni comparaciones con otros detectores de ataques web. El autor menciona un benchmark oculto gestionado por el equipo docente, cuyos resultados no se incluyen.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 270 MB de pesos (67 M de parámetros × 4 bytes), más overhead de activaciones y tokenizador; en la práctica, menos de 1 GB.
- En fp16: aproximadamente 135 MB de pesos; cuantización a int8 no documentada pero viable por el tamaño.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; funciona bien en RTX 3060, RTX 4090, T4, A100 y H100, aunque el modelo está sobredimensionado para estas últimas.
- Cabe holgadamente en GPU de consumo e incluso en CPU: la inferencia en CPU es viable para volúmenes moderados de peticiones.
- Opciones de despliegue: `transformers` con pipeline de `text-classification`, Text Embeddings Inference (el tag `text-embeddings-inference` está presente), ONNX Runtime para optimización en CPU, y servidores compatibles con endpoints de Hugging Face.
- Latencia y throughput: no disponibles en la información proporcionada; por el tamaño del modelo, se espera latencia de milisegundos por petición en GPU y de decenas de milisegundos en CPU, pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| IMP1P1/isom5160-hw3-web-attack-detector | 66,9 M | 512 (256 recomendado) | Clasificación binaria benigno/payload | Apache 2.0 | Hugging Face, 0 descargas |
| distilbert-base-uncased | 66,9 M | 512 | Modelo base de propósito general | Apache 2.0 | Hugging Face, ampliamente usado |
| bert-base-uncased | 110 M | 512 | Modelo base de propósito general | Apache 2.0 | Hugging Face, ampliamente usado |

No se dispone de comparaciones con otros detectores de ataques web específicos en la información proporcionada. Frente a su modelo base, este checkpoint añade la cabeza de clasificación y los pesos ajustados, pero hereda las limitaciones lingüísticas del inglés `uncased`.

## Limitaciones y advertencias

- Prototipo docente: el propio autor lo califica como "teaching prototype" y advierte que algunos formatos ordinarios de peticiones HTTP fueron marcados como ataque en comprobaciones manuales, lo que indica una tasa de falsos positivos superior a la ideal para producción.
- Dataset pequeño: 2.400 ejemplos de entrenamiento y 800 de validación limitan la generalización a tráfico real diverso; el rendimiento en dominios no representados puede degradarse.
- Sesgo de dominio: entrenado sobre un único dataset (`YangYang-Research/web-attack-detection`), por lo que puede no cubrir ataques nuevos o variantes no presentes en el corpus.
- Riesgo de alucinación no aplica en sentido generativo, pero sí de clasificaciones erróneas con alta confianza; no se documentan calibración ni umbrales de decisión.
- Idioma: el modelo base es inglés `uncased`; no hay evidencia de rendimiento en otros idiomas ni en logs con caracteres no ASCII.
- Longitud: aunque DistilBERT soporta 512 tokens, el autor recomienda truncar a 256, lo que puede perder payloads en peticiones largas.
- Licencia Apache 2.0 permite uso comercial, pero al ser un prototipo sin validación externa, no se recomienda desplegarlo como única capa de seguridad.
- Sin métricas de producción: 0 descargas y 0 likes en Hugging Face; no hay evidencia de uso real ni de robustez frente a adversarial examples.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/IMP1P1/isom5160-hw3-web-attack-detector
- Modelo base: https://huggingface.co/distilbert/distilbert-base-uncased
- Dataset de entrenamiento: https://huggingface.co/datasets/YangYang-Research/web-attack-detection
