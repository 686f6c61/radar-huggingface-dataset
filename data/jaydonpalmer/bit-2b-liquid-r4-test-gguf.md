# Jaydonpalmer/Bit-2B-Liquid-R4-Test-GGUF

## Resumen

Bit 2B Liquid R4 Test es una compilación de prueba (round 4) del modelo Bit 2B Liquid, publicado por el usuario Jaydonpalmer en Hugging Face. Se distribuye en formato GGUF para su uso con llama.cpp y está pensado para probarse en la aplicación Offline AI antes del lanzamiento de la versión definitiva. El autor indica explícitamente que los benchmarks de esta build siguen en ejecución y que el modelo publicado de referencia continúa siendo Bit-2B-Liquid-GGUF hasta que esta versión se puntúe en todas las pruebas.

El modelo declara la arquitectura `lfm3` (etiqueta asociada a la familia Liquid Foundation Models) y capacidades de visión, con un total de 1.728.801.600 parámetros reales según los datos de safetensors, pese a la denominación comercial "2B". El repositorio ocupa 1,5 GB e incluye una cuantización Q4_K_M para dispositivos móviles y un proyector multimodal separado en F16.

La relevancia de esta ficha es doble: por un lado documenta una build de prueba con cambios concretos en aritmética, auto-razonamiento y corrección de alucinaciones; por otro, advierte de que no es una versión estable ni evaluada, por lo que no debería adoptarse en producción sin verificación propia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | lfm3 (familia Liquid Foundation Models; detalles internos no disponibles) |
| Parametros totales | 1.728.801.600 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M (archivo publicado); proyector multimodal en F16 |
| Idiomas soportados | no disponible |
| Licencia | lfm-open-license-v1.0 (etiquetada como "other") |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

La model card identifica la arquitectura como `lfm3`, etiqueta que corresponde a la familia Liquid Foundation Models, pero no se aportan detalles sobre el número de capas, el mecanismo de atención, la composición del dataset ni el volumen de tokens de entrenamiento. Tampoco se documenta si hubo fases de RLHF, DPO u otro tipo de ajuste por preferencias.

Los cambios declarados en esta build round 4 son de comportamiento más que de arquitectura: verificación de aritmética con números grandes mediante código, respuestas elaboradas con el razonamiento desactivado, razonamiento breve activado automáticamente en problemas difíciles (auto-thinking), rechazo explícito de preguntas sobre personas, lugares y cosas inexistentes en lugar de inventarlas, incorporación de entradas de Wikipedia de 2025-2026 (copia de octubre de 2026) y correcciones de conceptos erróneos comunes extraídas de listas de Wikipedia, con eliminación de cualquier contenido próximo a preguntas de TruthfulQA. El proyector multimodal (`mmproj-bit-2b-liquid-F16.gguf`) se mantiene sin cambios respecto a la versión publicada.

## Capacidades

- Generación de texto conversacional en formato chat.
- Razonamiento aritmético con números grandes, verificado mediante código según el autor.
- Modo de razonamiento automático: decide cuándo activar un razonamiento breve en problemas difíciles.
- Capacidad de visión a través del proyector multimodal incluido en el repositorio.
- Reconocimiento de límites de conocimiento: declara no saber sobre entidades inexistentes en lugar de fabricarlas.
- Conocimiento de eventos y artículos de Wikipedia de 2025-2026 (copia de octubre de 2026), con posible fallo de recuperación de hechos concretos.
- Compatibilidad con endpoints (etiqueta `endpoints_compatible`) y uso con llama.cpp.
- Soporte de tool calling y de agentes multi-paso: no disponible en la información proporcionada.

## Casos de uso

- Pruebas de evaluación en la aplicación Offline AI: la build está diseñada específicamente para probarse en esa app antes del lanzamiento, de modo que el equipo pueda comparar comportamiento frente a la versión publicada.
- Asistente conversacional en dispositivos móviles: la cuantización Q4_K_M y el tamaño de 1,5 GB del repositorio permiten ejecución local en teléfonos mediante llama.cpp, sin conexión a red.
- Verificación aritmética en tareas cotidianas: el autor destaca el cálculo con números grandes comprobado por código, útil para sumas y operaciones de magnitudes elevadas en un asistente personal.
- Consulta de conocimiento reciente: al incorporar aperturas de artículos de Wikipedia de 2025-2026, puede emplearse para preguntas sobre eventos recientes, aceptando que la recuperación de hechos concretos puede fallar y que la app recomienda búsqueda web.
- Mitigación de alucinaciones en dominios factuales: el comportamiento de declarar desconocimiento ante entidades inexistentes lo hace adecuado para prototipos donde la honestidad epistémica pesa más que la cobertura.
- Tareas multimodales básicas: con el proyector F16 incluido, puede procesar imágenes junto a texto para descripción o preguntas sobre contenido visual, siempre que el backend llama.cpp soporte la arquitectura `lfm3`.
- Evaluación comparativa de builds: sirve como banco de pruebas para medir el efecto de las correcciones de misconceptions y del auto-thinking frente a la versión estable.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El autor indica que la evaluación de esta build sigue en ejecución y que la puntuación se conocerá cuando se complete en todas las pruebas.

## Requisitos de hardware

- VRAM estimada: no disponible de forma oficial; con 1,73 mil millones de parámetros en Q4_K_M, la huella de pesos ronda 1 GB, más overhead de contexto y del proyector de visión en F16.
- GPU recomendadas: no disponible en la información proporcionada.
- GPU de consumo: por tamaño, es plausible su ejecución en GPUs de consumo e incluso en CPU y móviles, pero el autor no publica requisitos oficiales.
- Opciones de despliegue: llama.cpp, con una versión reciente que reconozca la arquitectura `lfm3`; la model card no menciona vLLM, TGI, Ollama ni otros backends.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Bit 2B Liquid R4 Test (este) | 1,73 B | no disponible | lfm-open-license-v1.0 | GGUF | Build de prueba, benchmarks en curso |
| Bit-2B-Liquid-GGUF (versión publicada) | no disponible | no disponible | lfm-open-license-v1.0 | GGUF | Versión estable de referencia del mismo autor |
| Alternativas de ~2B con visión | no disponible | no disponible | no disponible | no disponible | No se dispone de datos verificables en la información proporcionada |

No se dispone de información suficiente para comparar con modelos de terceros de la misma categoría; los únicos datos contrastables son los de la versión publicada del mismo modelo.

## Limitaciones y advertencias

- Es una build de prueba: el propio autor advierte de que no sustituye a la versión publicada hasta que se complete la evaluación.
- Benchmarks sin publicar: no hay métricas objetivas que respalden las mejoras declaradas.
- Conocimiento factual frágil: aunque haya leído artículos de Wikipedia de 2025-2026, puede no recordar un hecho concreto; la app recomienda búsqueda web para eventos recientes.
- Riesgo de alucinación mitigado pero no eliminado: el comportamiento de declarar desconocimiento se declara como mejora, no como garantía.
- Idiomas soportados no documentados: no se puede asegurar cobertura multilingüe ni calidad fuera del inglés.
- Longitud de contexto no disponible: dificulta planificar casos de uso con documentos largos.
- Licencia restrictiva: lfm-open-license-v1.0 debe revisarse antes de cualquier uso comercial; la etiqueta "other" obliga a leer los términos completos.
- Dependencia de backend: requiere una versión de llama.cpp que reconozca `lfm3`; versiones antiguas no cargarán el modelo.
- Nomenclatura confusa: el nombre comercial "2B" no coincide con los 1,73 mil millones de parámetros reales.
- Sin garantías de soporte: autor individual, cero likes y 191 descargas en el momento de la consulta, lo que sugiere escasa validación por la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Jaydonpalmer/Bit-2B-Liquid-R4-Test-GGUF
- Modelo base publicado: https://huggingface.co/Jaydonpalmer/Bit-2B-Liquid-GGUF
- Repositorio llama.cpp (backend requerido): https://github.com/ggml-org/llama.cpp
