# Jpluethe/Nemotron-3.5-Decision-8B-Snapdragon-X2-GGUF

## Resumen

Nemotron 3.5 Decision 8B Snapdragon X2 GGUF es una conversión cuantizada del modelo NVIDIA-Nemotron-3.5-Decision-8B-BF16 de NVIDIA, publicada por el usuario Jpluethe. Se trata de un modelo de 8B parámetros orientado a la toma de decisiones: no genera texto libre, sino que puntúa opciones definidas, decisiones binarias y rúbricas ordinales mediante un endpoint específico (`/v1/systemone`) sobre el runtime de llama.cpp. Está empaquetado en formato GGUF para ejecutarse en ARM64 Linux sobre la NPU Hexagon v81 (Snapdragon X2).

La relevancia práctica del release es su perfil de despliegue: cuantización mixta Q4_0/Q8_0 generada con estadísticas de activación (IMatrix) y optimizada para ejecución en NPU de portátiles Snapdragon, con una mediana de 146 ms por petición en tests de desarrollo. El modelo base tiene 8.489.553.920 parámetros y el repositorio ocupa 11,4 GB, con un archivo IMatrix de 5,68 GB.

Licencia OpenMDW 1.1. Los idiomas soportados no están declarados en la información disponible.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (modelo de decisión/puntuación; detalles de bloques no disponibles) |
| Parametros totales | 8.489.553.920 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no declarada; los benchmarks evalúan hasta 4.096 tokens de entrada |
| Tipos de cuantizacion | GGUF mixta: Q4_0 (query, key, feed-forward) y Q8_0 (attention value/output, token embedding, output); normalización en F32; build IMatrix con estadísticas de activación |
| Idiomas soportados | no disponible |
| Licencia | openmdw-1.1 |
| Formato de pesos | GGUF (llama.cpp) |
| Pipeline | text-classification |
| Tamano del archivo principal | 5.677.630.944 bytes (IMatrix), SHA-256 8270ea25943e7ae59d08681f002a3252a528c0840399da46a66a1321ea7021c0 |
| Modelo base | nvidia/NVIDIA-Nemotron-3.5-Decision-8B-BF16 |

## Arquitectura y entrenamiento

El modelo base es NVIDIA-Nemotron-3.5-Decision-8B-BF16, un transformer de 8B parámetros de NVIDIA orientado a clasificación y decisión estructurada. Esta versión es exclusivamente una conversión cuantizada: no hay información sobre los datos de entrenamiento, el número de tokens, la composición del dataset ni si el modelo base empleó RLHF o DPO. Tampoco se documentan innovaciones arquitectónicas específicas, decodificación especulativa ni atención lineal.

La contribución técnica del release está en la cuantización. Se recogieron estadísticas de activación sobre ocho fragmentos de 256 tokens de resúmenes de boletines separados y se usaron durante la conversión desde BF16. El resultado asigna Q8_0 a las matrices de value/output de attention y a las de embedding y salida, Q4_0 a query, key y feed-forward, y mantiene la normalización en F32. Existen tres variantes: IMatrix (recomendada), Compact (build original de comparación) y Turbo, esta última excluida por requerir un runtime parcheado.

## Capacidades

- Puntuación de decisiones: devuelve una opción elegida y su distribución de probabilidades (`answers.<campo>.choice` y `answers.<campo>.probabilities`) mediante el endpoint `/v1/systemone`.
- Decisiones binarias: clasificación de dos opciones.
- Rúbricas ordinales: puntuación con escala ordinal (por ejemplo, severidad en revisiones).
- Clasificación de texto: routing de soporte, clasificación de titulares, lectura de opción múltiple.
- Conversacional en formato OpenAI-compatible (`endpoints_compatible`, etiqueta `conversational`).
- Tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponible.
- Capacidades especiales: ejecución en NPU Hexagon v81 vía FastRPC y en GPU Adreno mediante Vulkan; soporte de CPU-only con los scripts del repositorio.

## Casos de uso

- Routing de tickets de soporte: el modelo puntúa a qué equipo debe dirigirse un mensaje (por ejemplo, facturación frente a acceso) devolviendo opción y probabilidades. En los tests publicados obtuvo 200/200 coincidencias en esta tarea.
- Triage de severidad en revisión de código o contenido: admite rúbricas ordinales para asignar un nivel exacto de gravedad (101/200 coincidencias exactas con la etiqueta en la tarea de severidad de revisores).
- Clasificación de titulares y noticias: categorización de contenidos informativos (172/200 en la tarea Headline classification).
- Comprensión lectora de opción múltiple: respuesta a preguntas sobre un artículo con contexto de hasta 4K tokens (200/200 en el conjunto de prueba).
- Inferencia en local en portátiles ARM64: despliegue sobre NPU Hexagon con latencias de 226 ms a 512 tokens y 2,74 s a 4.096 tokens, útil en escenarios sin GPU dedicada ni conexión a la nube.
- Procesamiento de boletines de seguridad: clasificación de estado de explotación y recomendación de actualización en flujos internos, con revisión humana obligatoria (182/200 y 80/100 coincidencias con etiquetas de archivo en desarrollo).
- Clasificación masiva en lote: 24.095 peticiones completadas en una hora en Hexagon, adecuada para pipelines de etiquetado de baja latencia.

## Benchmarks y rendimiento

Resultados publicados en una ASUS Zenbook A16 de 48 GB, Linux ARM64, Hexagon v81 vía FastRPC, sobre cuatro tareas nuevas (Banking77, Druglib.com, News Aggregator y SQuAD v1.1), 800 casos:

| Tarea | IMatrix | Compact | BF16 |
|---|---:|---:|---:|
| Enrutamiento de soporte | 200/200 | 200/200 | 200/200 |
| Severidad de revisores (exacta) | 101/200 | 101/200 | 99/200 |
| Clasificación de titulares | 172/200 | 172/200 | 172/200 |
| Lectura de opción múltiple | 200/200 | 200/200 | 200/200 |
| Acuerdo con BF16 (agregado) | 793/800 | 791/800 | — |

Latencia en Hexagon v81 frente a Adreno Vulkan (medianas en caliente, cinco pasadas, entradas con padding, llama.cpp b13595):

| Tokens de entrada | Hexagon v81 | Adreno Vulkan |
|---:|---:|---:|
| 512 | 226 ms | 5,27 s |
| 1.024 | 492 ms | 10,92 s |
| 2.048 | 1,08 s | 23,34 s |
| 4.096 | 2,74 s | 52,79 s |

Run de desarrollo (200 casos, peticiones seriales con modelo caliente, excluyendo carga): mediana 146 ms, p95 182 ms. Tareas de desarrollo originales: estado de explotación 182/200 frente a etiquetas y 200/200 frente a BF16; actualización recomendada 80/100 frente a etiquetas y 99/100 frente a BF16. El autor advierte explícitamente de que estas cifras no establecen ventaja general de precisión ni precisión en datos futuros. No hay resultados de MMLU, HumanEval ni GSM8K en la información disponible.

## Requisitos de hardware

- VRAM/RAM para inferencia: archivo IMatrix de 5,68 GB en disco; el runtime requiere memoria y contexto dimensionados (el launcher fija batch y microbatch con la variable CTX). No se especifican requisitos de memoria más allá del tamaño del archivo.
- Hardware de referencia: ASUS Zenbook A16 de 48 GB con Snapdragon X2 (Hexagon v81) sobre Linux ARM64; GPU Adreno mediante build experimental con Vulkan.
- Consumidor: diseñado para portátiles ARM64 con NPU Hexagon, no para GPU NVIDIA. No hay datos de compatibilidad con RTX 4090, A100 o H100.
- Cabe en CPU solo: el repositorio documenta un perfil CPU-only (`scripts/doctor.sh cpu`, `scripts/imatrix.sh cpu`, `CTX=1024 scripts/serve.sh cpu`).
- Despliegue: llama.cpp b13595 (paquete ARM64 Linux fijado), servidor local en el puerto 8181, endpoint `/v1/systemone`; dashboard local en el puerto 8787 mediante `night/lab.py`. Requiere FastRPC funcional en el usuario, con `FASTRPC_LIB` apuntando al directorio que contiene `libcdsprpc.so` si el loader no lo encuentra.
- Latencia y throughput: 24.095 peticiones en una hora en Hexagon con 200 prompts cortos en ciclo, sin respuestas cambiadas ni errores inesperados; mediana de 146 ms por petición en desarrollo.

## Comparativa con modelos similares

No se dispone de comparativas con modelos de otras familias en la información proporcionada. La única comparación documentada es entre las propias variantes del release:

| Variante | Formato | Rendimiento (acuerdo con BF16) | Notas |
|---|---|---|---|
| IMatrix | GGUF Q4_0/Q8_0 + estadísticas de activación | 793/800 | 5,68 GB; recomendada |
| Compact | GGUF | 791/800 | Build original de comparación |
| BF16 | BF16 (modelo base NVIDIA) | referencia | Mayor tamaño |
| Turbo | GGUF | no disponible | Excluida: requiere runtime parcheado |

## Limitaciones y advertencias

- Las puntuaciones no están calibradas; el autor recomienda revisión humana en entradas ambiguas.
- Modelo de decisión, no generador de texto libre: introduce una opción o nivel ordinal, no una explicación.
- Riesgo de alucinación: no cuantificado en la información disponible, pero la tarea es de clasificación y las etiquetas de archivo de origen contienen casos ambiguos.
- La coincidencia con BF16 mide fidelidad al modelo de referencia, que también comete errores; no demuestra precisión real.
- En la tarea de estado de explotación, la diferencia máxima de probabilidad frente a BF16 fue de 0,255; explicar explícitamente el término KEV en la pregunta elevó las coincidencias a 186/200 (siete mejoras, tres regresiones).
- Los datos de desarrollo provienen de una sola fuente (boletines de seguridad) y no permiten extrapolar a boletines futuros; no debe usarse como sistema autónomo de decisión en seguridad.
- La tarea de lectura fue fácil incluso sin el artículo (180/200); solo al preguntar qué párrafo contenía la evidencia la separación fue nítida (198/200 con artículo, 37/200 sin artículo).
- Licencia openmdw-1.1: no se detallan en la información disponible las condiciones para uso comercial; conviene consultar el texto íntegro de la licencia.
- Requiere FastRPC y drivers/firmware separados en el dispositivo; la telemetría de batería no permite estimar energía por decisión.
- El modelo base NVIDIA tiene su propia licencia y condiciones que deben respetarse al redistribuir o derivar.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Jpluethe/Nemotron-3.5-Decision-8B-Snapdragon-X2-GGUF
- Descarga IMatrix (GGUF): https://huggingface.co/Jpluethe/Nemotron-3.5-Decision-8B-Snapdragon-X2-GGUF/resolve/main/Nemotron-3.5-Decision-8B-X2-IMatrix.gguf
- Descarga Compact (GGUF): https://huggingface.co/Jpluethe/Nemotron-3.5-Decision-8B-Snapdragon-X2-GGUF/resolve/main/Nemotron-3.5-Decision-8B-X2-Compact.gguf
- Modelo base: https://huggingface.co/nvidia/NVIDIA-Nemotron-3.5-Decision-8B-BF16
- Repositorio de inferencia y laboratorio: https://github.com/JLuethe/snapdragon-x2-nemotron-decision
- Informe de resultados: https://github.com/JLuethe/snapdragon-x2-nemotron-decision/blob/main/MORNING-REPORT.md
- Origen de datasets y Decision Lab: https://github.com/JLuethe/snapdragon-x2-nemotron-decision/tree/main/night
- Scripts de construcción del GGUF: https://github.com/JLuethe/snapdragon-x2-nemotron-decision/tree/main/v2
- Resultados de desarrollo: https://github.com/JLuethe/snapdragon-x2-nemotron-decision/tree/main/results/v2
