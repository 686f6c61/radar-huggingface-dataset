# ken-jo/QEV-0.8B-compact

## Resumen

QEV-0.5B (publicado originalmente como QEV-0.8B-compact) es un modelo de decisión multimodal desarrollado por el usuario ken-jo. No es un modelo generativo al uso: recibe evidencia (texto y hasta cuatro imágenes) junto con un conjunto de opciones candidatas y devuelve, en un único forward pass y sin generar tokens, una probabilidad calibrada para cada opción, una respuesta tipada y un indicador separado de abstención. Resuelve el problema de la clasificación zero-shot y la toma de decisiones estructurada con evidencia multimodal, evitando la latencia y la variabilidad de los modelos generativos.

El modelo deriva de QEV-0.8B v3 mediante poda de capas: conserva los bloques 1-16 de 24 del modelo de lenguaje y recorta el vocabulario de entrada a 32.768 de 248.320 filas, lo que reduce los parámetros a 466 millones (55% del original). El encoder de visión y el proyector son los de QEV-0.8B v3, con un encoder Qwen3.5 congelado. La arquitectura base es, por tanto, un transformer multimodal con una cabeza de lectura de decisión específica.

Es relevante por su eficiencia: cabe en una GPU de consumo de 8 GB con un consumo pico de 1,15 GiB, ofrece latencias medianas de 54 ms y mantiene prácticamente el rendimiento de su modelo padre (52,52 frente a 52,70 en el índice público de visión). Está pensado para despliegues donde se necesita clasificación calibrada y abstención fiable sin el coste de un modelo generativo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (encoder de visión Qwen3.5 congelado + LM podado a 16 de 24 bloques + cabeza de lectura de decisión) |
| Parametros totales | 466.223.232 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 8.192 tokens de entrada; hasta 4 imágenes de 1.638.400 píxeles cada una |
| Tipos de cuantizacion | no disponible (pesos en safetensors; el autor reporta ejecución en bf16) |
| Idiomas soportados | en (inglés) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (formato bundled-backbone, `format_version` 3, layout root con `manifest.json` y `head.safetensors`) |

## Arquitectura y entrenamiento

La arquitectura combina un encoder de visión congelado (Qwen3.5) y su proyector, heredados sin cambios de QEV-0.8B v3, con un modelo de lenguaje reducido a los bloques 1-16 de 24 más la normalización final. Los bloques 17-24 se eliminan porque, según la sonda de profundidad del autor, la decisión queda completa tras el bloque 16. El vocabulario de entrada se recorta a 32.768 filas (de 248.320), conservando todos los tokens producidos en los prompts de entrenamiento y desarrollo, los tokens especiales y de byte, y las fusiones necesarias, con un tokenizador de byte-fallback reescrito y un `vocab-map.json`. Las peticiones que exceden el presupuesto se rechazan, nunca se truncan.

La cabeza de lectura es la del bloque 16 (cuatro ranuras de razonamiento, una vista de decisión y una cabeza de binding condicionada de rango 64), destilada desde la cabeza de profundidad completa sobre las preguntas de entrenamiento y seleccionada solo con datos de desarrollo. Las temperaturas y los umbrales de abstención se reajustaron para este paquete sobre 3.000 filas del Calibration DEV de release, con un procedimiento de mitades disjuntas por grupo. No se dispone de información detallada sobre el volumen total de tokens de entrenamiento ni sobre la composición del dataset.

## Capacidades

- Clasificación zero-shot multimodal: asigna probabilidad calibrada a cada opción candidata dada evidencia de texto e imagen.
- Decisión tipada: devuelve respuestas de tipo choice, score y noul con temperaturas de calibración específicas.
- Abstención calibrada: genera un indicador separado de abstención con umbrales por tipo (0,312 para choice, 0,471 para score, 0,747 para noul).
- Procesamiento de hasta cuatro imágenes por petición en modo accurate, a resolución completa de hasta 1,6 MP por imagen.
- Inferencia en un único forward pass sin generación de tokens, lo que elimina la latencia de decodificación autoregresiva.
- Soporte de tareas de visión diversas: VQA, grounding visual, OCR de documentos, UI (Mind2Web), moderación de contenido y razonamiento visual.
- Capacidades multilingües: limitadas al inglés según la model card.
- No se menciona soporte de tool calling, function calling ni razonamiento agéntico multi-paso en la información disponible.

## Casos de uso

- Moderación de contenido multimodal: el modelo clasifica memes e imágenes con texto (benchmark Hateful Memes) devolviendo una probabilidad calibrada por categoría; su abstención permite derivar casos dudosos a revisión humana en lugar de forzar una decisión.
- Extracción de información de documentos: con 92,1 puntos en KIE (CORD+FUNSD), puede clasificar campos extraídos de facturas y formularios contra opciones candidatas, integrándose en pipelines de digitalización documental.
- Automatización de interfaces y agentes de navegación: los 76,7 puntos en Mind2Web indican capacidad para decidir la siguiente acción sobre elementos de UI a partir de capturas de pantalla, útil en RPA y testing automatizado.
- Enrutamiento y triaje de peticiones: dado un texto de entrada y un conjunto de categorías o departamentos, devuelve la probabilidad de cada uno en una sola pasada, adecuado para clasificadores de tickets con latencia de decenas de milisegundos.
- Verificación de correspondencia imagen-texto: los 50,8 puntos en Winoground permiten tareas de emparejamiento composicional entre descripciones e imágenes, útil en búsqueda visual y control de calidad de catálogos.
- Preguntas sobre gráficos e infografías: los 68,9 puntos en InfographicVQA y 55,1 en CharXiv permiten responder consultas de opción múltiple sobre figuras y gráficos en informes.
- Despliegue en hardware de borde o consumo: con 1,15 GiB de memoria pico en una RTX 4060 Ti de 8 GB, es viable en estaciones de trabajo modestas o servidores de bajo coste para clasificación de alto volumen.

## Benchmarks y rendimiento

Resultados del autor en la mitad pública del JEV Decision Index vision suite (12.210 filas, 11 benchmarks). La mitad privada del board la ejecutan los mantenedores, por lo que la puntuación completa del board no se conoce todavía.

| Modelo | Parametros | Indice publico de vision | Intervalo bootstrap 95% |
|---|---:|---:|---:|
| QEV-0.5B | 466M | 52,52 | 51,0 a 54,2 |
| QEV-0.8B v3 | 853M | 52,70 | no disponible |

Desglose por benchmark (puntos de habilidad públicos; peso entre paréntesis):

| Benchmark | QEV-0.5B | QEV-0.8B |
|---|---:|---:|
| CV-Bench (1) | 59,9 | 58,7 |
| BLINK (1) | 30,6 | 31,4 |
| RealWorldQA (1) | 40,9 | 40,1 |
| CharXiv (1) | 55,1 | 55,6 |
| InfographicVQA (1) | 68,9 | 70,0 |
| Mind2Web (1) | 76,7 | 77,5 |
| Winoground (1) | 50,8 | 51,3 |
| KIE, CORD+FUNSD (1) | 92,1 | 91,7 |
| Moderation, Hateful Memes (1) | 28,4 | 28,0 |
| R-Bench-M (0,5) | 13,9 | 15,7 |
| MMMU-Pro vision (0,25) | 7,6 | 8,6 |

Calibración y abstención (sobre la mitad de política del Calibration DEV):

| Tipo | Temperatura | Abstenerse por debajo de | Precision | ECE | Cobertura |
|---|---:|---:|---:|---:|---:|
| choice | 1,059 | 0,312 | 86,3% | 0,032 | 100% |
| score | 0,891 | 0,471 | 89,9% | 0,087 | 100% |
| noul | 0,866 | 0,747 | 76,3% | 0,109 | 68,8% |

Rendimiento medido en una RTX 4060 Ti de 8 GB, batch 1, bf16, 47 perfiles de petición de hasta 16 opciones a resolución completa:

| Modelo | p95 peor caso | p50 mediana | Memoria GPU pico |
|---|---:|---:|---:|
| QEV-0.5B | 273,6 ms | 54,4 ms | 1,15 GiB |
| QEV-0.8B v3 (modo accurate) | 331,3 ms | 62,9 ms | 1,86 GiB |

## Requisitos de hardware

- VRAM estimada para inferencia: 1,15 GiB de memoria GPU pico en bf16 con batch 1, según medición del autor en RTX 4060 Ti.
- GPU recomendadas: cualquier GPU con al menos 8 GB de VRAM; el autor valida en RTX 4060 Ti. Para mayor throughput, A100 o H100 permitirían mayor batching, aunque no se han publicado cifras para esas GPU.
- Cabe holgadamente en GPU de consumo: RTX 4060 Ti, RTX 4070, RTX 4080, RTX 4090 y similares con 8 GB o más.
- Opciones de despliegue: el modelo requiere la librería `qev` (instalación desde el repositorio de GitHub del autor en el commit `9f3379cbcca6a63d43bd9cb9092f93d9e8e6371c` o posterior) y el `QEVEngine` del paquete `qev_decision_index`, o bien `qev_runtime.option_model.OptionModel.load`. No se menciona soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: p50 de 54,4 ms y p95 de 273,6 ms por petición en RTX 4060 Ti con batch 1. No se han publicado cifras de throughput con batching.
- Solo se ofrece el modo accurate (hasta 1.638.400 píxeles por imagen, 8.192 tokens de entrada, máximo 4 imágenes); el modo fast no está disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Indice publico de vision | Licencia | Disponibilidad |
|---|---:|---|---:|---|---|
| QEV-0.5B | 466M | 8.192 tokens, 4 imágenes | 52,52 | apache-2.0 | Hugging Face (requiere librería qev) |
| QEV-0.8B v3 | 853M | no disponible | 52,70 | no disponible | Hugging Face |
| Otros modelos de clasificación zero-shot multimodales | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparativa directa con alternativas de la misma categoría (modelos de decisión multimodal con probabilidades calibradas) no está disponible en la información proporcionada. Frente a su modelo padre, QEV-0.5B ofrece una reducción del 45% en parámetros y del 38% en memoria pico a cambio de una pérdida de 0,18 puntos en el índice público, diferencia que el intervalo de confianza del autor no considera significativa.

## Limitaciones y advertencias

- El modelo solo soporta inglés; no se ha validado su comportamiento en otros idiomas.
- Riesgo de alucinación estructural limitado por el formato de decisión, pero las probabilidades pueden estar mal calibradas fuera de la distribución de desarrollo: los umbrales de abstención no son transferibles sin reajuste.
- El objetivo de error del 15% en abstención es una tasa observada en datos de desarrollo, no una garantía.
- Rendimiento bajo en tareas de razonamiento visual complejo: 7,6 puntos en MMMU-Pro vision y 13,9 en R-Bench-M, muy por debajo de los benchmarks de percepción.
- Rendimiento limitado en moderación (28,4 en Hateful Memes) y en BLINK (30,6), lo que desaconseja su uso en solitario para esas tareas.
- El vocabulario recortado a 32.768 filas puede aumentar el número de tokens para texto fuera de los dominios cubiertos; las peticiones que exceden el presupuesto se rechazan en lugar de truncarse.
- La puntuación completa del JEV Decision Index no se conoce: solo se ha evaluado la mitad pública con ejecuciones del propio autor.
- Requiere la librería `qev` en una versión concreta; versiones anteriores a `9f3379cbcca6a63d43bd9cb9092f93d9e8e6371c` solo leen el layout antiguo y exigen fijar la revisión `a30a0b126c921336b8ceb6acba0e44055ef55bd0`.
- El loader rechaza ficheros ausentes, extra o modificados según el SHA-256 del manifiesto, lo que añade rigidez operativa en despliegues personalizados.
- No se ofrece modo fast, lo que limita el ajuste de latencia en escenarios de muy alto volumen.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ken-jo/QEV-0.5B
- Modelo base: https://huggingface.co/ken-jo/QEV-0.8B
- Repositorio de la librería qev: https://github.com/ken-jo/qev
- Registros de resultados del Decision Index: https://huggingface.co/datasets/ken-jo/decision-index-results
