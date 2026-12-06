# euler314/trackformer-1.2

## Resumen

TrackFormer 1.2 es un modelo de investigación meteorológica de código abierto desarrollado por el autor independiente euler314, orientado a la predicción de trayectorias de ciclones tropicales y mapas de presión en el Pacífico Occidental. El modelo evoluciona cada seis horas los campos de presión y viento de la cuenca a partir de nueve análisis históricos, y lee la posición del tifón y su presión central directamente del núcleo de presión en movimiento que él mismo propaga, con horizontes de hasta +120 horas. Su propuesta diferencial es que está diseñado para ejecutarse en un ordenador doméstico, no en clústeres de HPC.

El modelo se distribuye con pesos en formato PyTorch (`weights.pt`), código de entrenamiento original, utilidades de evaluación y un manual de entrenamiento y reproducibilidad de 106 páginas que documenta el proceso completo de datos, arquitectura, pérdidas, muestrario y optimizador. El repositorio ocupa 3,5 GB e incluye arrays, máscaras, warm start y el checkpoint del optimizador seleccionado.

Es relevante ahora porque ofrece una alternativa abierta y reproducible a modelos propietarios de predicción ciclónica como DeepMind WeatherNext Cyclones Mini, con licencia MIT y capacidad de inferencia en hardware de consumo (CPU, CUDA o MPS de Apple). No es un modelo de lenguaje: es un modelo geoespacial de series temporales atmosféricas.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer espacio-temporal (TrackFormer), evolución de estado de cuenca y núcleo de presión móvil |
| Parámetros totales | no disponible |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | 9 análisis históricos de −48 a 0 h; rollout de 6 h hasta +120 h |
| Tipos de cuantización | no disponible (pesos en punto flotante PyTorch) |
| Idiomas soportados | en, zh (documentación y metadatos) |
| Licencia | MIT |
| Formato de pesos | PyTorch (`weights.pt`), SHA-256 `db49f36e85a3766defc4c172746897a1f783705d1ce8e6f9dfb8e87ae1d902cb` |
| Tamaño del repositorio | 3,5 GB |
| Librería | PyTorch |
| Dispositivos de inferencia | CPU, CUDA, MPS |

## Arquitectura y entrenamiento

TrackFormer 1.2 inicializa un estado de cuenca y un núcleo de presión en movimiento a partir de nueve análisis meteorológicos históricos que abarcan de −48 a 0 h. Ambos evolucionan durante el rollout de seis horas, y la posición reportada y la presión central se leen del mismo núcleo, lo que garantiza coherencia entre el campo de presión exportado y la trayectoria predicha. Los arrays exportados conservan coordenadas y máscaras de soporte coincidentes. La arquitectura exacta (número de capas, dimensiones, mecanismos de atención) no está detallada en la información disponible; el manual PDF de 106 páginas contiene la descripción completa.

El entrenamiento usa ventanas de los años 2000–2021 (13.949 ventanas), validación 2022–2023 (1.041 ventanas) y test original 2024–2025 (1.195 ventanas), con subconjuntos de presión nativa de 800/100/100. Los campos futuros y las observaciones son solo objetivos. El checkpoint seleccionado para el informe es la época 4, aunque la época 2 tiene la pérdida de validación mínima guardada; registra 4.384 actualizaciones del optimizador, compatibles con un batch efectivo de 16 bajo el sampler publicado de cuatro épocas, mientras que la receta del notebook archivado usa batch 10. El PDF distingue esta inferencia de la argv/runtime original ausente y del ID de snapshot de IBTrACS sin identificar, y no se reclama un reentrenamiento completo bit a bit.

## Capacidades

- Predicción de trayectorias de ciclones tropicales (tifones) en el Pacífico Occidental con horizontes de +6 a +120 h.
- Evolución de campos de presión atmosférica y vientos cada seis horas.
- Lectura de presión central del ciclón desde el núcleo de presión en movimiento.
- Exportación de mapas de presión como imágenes PNG (`--pressure-map`, `--map-lead`).
- Ejecución con conjuntos perturbados (50 miembros de media por perturbación de entrada).
- Inferencia en CPU, CUDA y MPS (Apple Silicon).
- Reproducibilidad completa: código de entrenamiento, arrays, máscaras, warm start y checkpoint del optimizador públicos con verificación de hashes.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso en el sentido de los modelos de lenguaje; es un modelo numérico geoespacial.

## Casos de uso

- Investigación académica en meteorología tropical: el modelo permite reproducir experimentos de predicción ciclónica con pesos, datos y código públicos, verificando hashes sin necesidad de tokens ni permisos de Drive, lo que facilita la revisión por pares.
- Predicción operativa de trayectorias de tifones en el Pacífico Occidental: con horizontes de +120 h y una media de 50 miembros perturbados, se puede generar un ensemble de trayectorias para estimar incertidumbre en la posición del ciclón.
- Generación de mapas de presión para divulgación y docencia: la exportación a PNG con `--map-lead` permite producir visualizaciones de campos de presión a plazos concretos para materiales educativos o informes.
- Validación de modelos propietarios: al ser abierto y reproducible, sirve como referencia independiente para comparar con WeatherNext Cyclones Mini u otros sistemas cerrados en condiciones controladas.
- Despliegue en entornos con recursos limitados: al ejecutarse en CPU o MPS de Apple, permite a grupos sin acceso a GPU de datacenter realizar experimentos de predicción ciclónica en hardware de consumo.
- Análisis retrospectivo de eventos históricos: el ejemplo de Mangkhut (2018) muestra cómo se puede reconstruir la evolución de un tifón concreto con entradas históricas perturbadas para estudiar su comportamiento.
- Desarrollo de pipelines de ensembles: la estructura de paquete de entrada causal (`causal_issue_packet.npz`) y salida (`forecast.npz`) facilita integrar el modelo en flujos automatizados de generación de pronósticos por conjuntos.

## Benchmarks y rendimiento

Resultados del informe de investigación: 1.473 inicios diarios / 270 tormentas, todos los plazos de +6 a +120 h. Comparador: DeepMind WeatherNext Cyclones Mini <2024, resolución nativa de 1°, un miembro, software v0.3.0. TrackFormer usa los mismos pesos con 50 ejecuciones perturbadas de entradas históricas. Es una comparación de desarrollo, no de cómputo igualado ni de holdout certificado.

| Métrica (menor es mejor) | TrackFormer 1.2 | DeepMind Mini |
|---|---:|---:|
| Error medio de trayectoria, +6 a +120 h | 471,20 km | 498,37 km |
| Error de trayectoria a día 5 (+120 h) | 1.031,63 km | 1.031,91 km |
| Error de dirección de trayectoria a seis horas | 34,96° | 39,76° |
| MAE de presión central (JMA) | 12,84 hPa | 10,20 hPa |

La presión usa 134 inicios / 40 tormentas / 2.637 registros válidos comunes, un subconjunto de las mismas 270 tormentas. Los errores se promedian primero dentro de los inicios, luego dentro de las tormentas y después equitativamente entre tormentas. Para el subconjunto estricto 2025–2026, Mini es mejor en trayectoria: 258,7 km frente a 469,4 km (61 inicios / 18 tormentas). El solapamiento histórico y la disparidad de entradas y número de miembros limitan la interpretación.

## Requisitos de hardware

- VRAM estimada: no disponible; el modelo está pensado para ejecutarse en un ordenador doméstico y admite CPU, por lo que no requiere GPU dedicada.
- GPU recomendadas: no se especifican modelos concretos; el autor indica `--device cuda` para GPU NVIDIA y `--device mps` para Apple Silicon.
- Cabe en GPU de consumo: sí, por diseño (orientado a ordenador doméstico); también funciona en CPU.
- Opciones de despliegue: inferencia directa con `python models/trackformer_1_2_field/predict.py` desde el repositorio; no se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a este tipo de modelo).
- Latencia y throughput: no disponibles.
- Almacenamiento: repositorio de 3,5 GB; pesos descargables por separado con verificación SHA-256.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto / horizonte | Error de trayectoria (día 5) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| TrackFormer 1.2 | no disponible | 9 análisis, +120 h | 1.031,63 km | MIT | Pesos y código abiertos en Hugging Face |
| DeepMind WeatherNext Cyclones Mini <2024 | no disponible | resolución nativa 1°, +120 h | 1.031,91 km | propietaria | no disponible públicamente |
| Otros modelos de predicción ciclónica | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparación con WeatherNext Cyclones Mini es la única documentada por el autor. No se dispone de datos de otros modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- El modelo está especializado en el Pacífico Occidental y en ciclones tropicales; no es un modelo de propósito general ni un modelo de lenguaje.
- La comparación con DeepMind Mini no es de cómputo igualado ni sobre un holdout certificado; el propio autor la califica de comparación de desarrollo.
- En el subconjunto estricto 2025–2026, Mini supera a TrackFormer en trayectoria (258,7 km frente a 469,4 km), lo que indica que la ventaja no es uniforme en el tiempo.
- El ejemplo de Mangkhut es un caso retrospectivo seleccionado que ilustra el modelo, no una muestra de habilidad típica o en casos no vistos.
- El checkpoint del informe es la época 4, pero la época 2 tiene la pérdida de validación mínima; existe ambigüedad documentada sobre el batch efectivo (16 frente a 10) y no se reclama reentrenamiento bit a bit.
- El ID de snapshot de IBTrACS y la argv/runtime original no están identificados, lo que limita la reproducibilidad exacta del entrenamiento.
- El error de presión central es superior al de Mini (12,84 frente a 10,20 hPa), por lo que la predicción de intensidad es menos precisa que la de trayectoria relativa.
- Licencia MIT: permite uso comercial, pero al ser un modelo de investigación no hay garantías de aptitud para producción operativa.
- Riesgo de alucinación no aplica en el sentido de los LLM; el riesgo equivalente es la deriva del rollout más allá de +120 h, no evaluada.
- Idiomas de documentación limitados a inglés y chino.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/euler314/trackformer-1.2
- Repositorio de pesos y assets: https://huggingface.co/euler314/typhoon-predict
- Pesos de inferencia: https://huggingface.co/euler314/typhoon-predict/resolve/main/models/trackformer_1_2_field/weights.pt
- Manual de entrenamiento y reproducibilidad (PDF): docs/TrackFormer_1.2_Training_and_Reproducibility.pdf
- Guía de entrada/salida del modelo: models/trackformer_1_2_field/README.md
- Referencia y protocolos: docs/REFERENCE.md
- Demo en vivo e histórico: https://trackformer-weatherlab.rudin-euler-8253.chatgpt.site/live
- Vídeo de ejemplo (Mangkhut 2018): https://huggingface.co/euler314/typhoon-predict/resolve/87a6e366b42bb4cc0edc95d2c50c55fca21a2c93/docs/trackformer_1_2_mangkhut.mp4
- Resultados legibles por máquina: evaluation/deepmind_daily/benchmark.json
