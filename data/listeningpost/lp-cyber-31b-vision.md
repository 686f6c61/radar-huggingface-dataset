# listeningpost/LP-Cyber-31B-Vision

## Resumen
LP-Cyber-31B-Vision es un modelo de decisión tipada (typed decision model) orientado a ciberseguridad con capacidades de visión, desarrollado por Listening Post. Se construye mediante Weight-Space Programming sin retropropagación: una fusión de pesos guiada por capas que mezcla varios especialistas de decisión en ciberseguridad de la misma base fundacional, combinando el checkpoint ancla `listeningpost/decidevision31b` con especialistas como `MachinePulseAI/karpo-decision-31B` y `PelaAI/KnowLine-31B-Gen1`.

La base es `google/gemma-4-31B-it`, un transformer de 31.274B parámetros, y el resultado se publica bajo licencia Apache-2.0, lo que lo convierte en una opción de código abierto con permisos comerciales amplios en el ámbito de la ciberseguridad. Su relevancia radica en que ofrece un modelo de 31B con soporte multimodal (texto y visión) orientado a tareas de decisión en ciberseguridad, evaluado con el panel Cyber-Jev-Bench (Stratified Vision 0.3).

La receta de fusión ganadora es `coherent_all_a12`. En la validación del panel, el modelo obtiene 77.16 de skill frente a los 77.71 del checkpoint ancla, una diferencia de -0.56, por lo que conserva prácticamente el rendimiento del ancla mientras incorpora el dominio de ciberseguridad.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer (base `google/gemma-4-31B-it`, multimodal texto+visión) |
| Parámetros totales | 31.273.088.876 (~31.27B) |
| Parámetros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento
LP-Cyber-31B-Vision no se entrena con retropropagación clásica, sino mediante Weight-Space Programming: una fusión de pesos no opuesta y preservadora de norma, con enrutado por capas para la parte de texto, y una fusión coherente de todas las zonas con guardas estrictas de compatibilidad coseno por tensor para la parte de visión. El objetivo es combinar especialistas de decisión en ciberseguridad que comparten la misma base fundacional.

Los modelos fundacionales y anclas declarados son `google/gemma-4-31B-it` como base preentrenada y `listeningpost/decidevision31b` como checkpoint ancla. La receta de fusión empleada es `coherent_all_a12`, y se incorporan especialistas de dominio como `MachinePulseAI/karpo-decision-31B` y `PelaAI/KnowLine-31B-Gen1`. La model card no detalla el volumen de datos de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO.

## Capacidades
- Generación de texto y soporte multimodal (texto y visión).
- Modelo de decisión tipada orientado a ciberseguridad.
- Evaluación de tareas de decisión mediante el panel Cyber-Jev-Bench (Stratified Vision 0.3).
- Soporte de razonamiento y clasificación de imágenes en el contexto de decisión, según el track Vision.
- No se documenta en la información disponible el soporte de tool calling, function calling, agentes o modo de razonamiento extendido.
- No se especifican capacidades multilingües concretas.

## Casos de uso
- Triage de alertas de seguridad: el modelo puede procesar texto e imágenes (capturas de paneles, registros visuales) y emitir decisiones tipadas para clasificar alertas, adecuado por su especialización en ciberseguridad y su base multimodal.
- Análisis de capturas de red o de consola: usar la capacidad de visión para clasificar y decidir sobre trazas e interfaces visuales en pipelines de monitorización.
- Soporte a equipos SOC mediante decisiones estandarizadas: por su formato de decisión tipada, encaja en flujos que requieren salidas estructuradas para escalado de incidentes.
- Evaluación de configuraciones y evidencias visuales en auditorías: aplicar el modelo como evaluador de documentos y pantallas durante revisiones de cumplimiento.
- Clasificación de dominios de riesgo en conjuntos de datos: procesar lotes de textos e imágenes etiquetándolos con categorías de decisión de ciberseguridad.
- Despliegue en entornos con GPU única: la model card reporta latencias en una RTX PRO 6000 (p50 = 312,78 ms a bs=1), lo que lo hace viable para servicios de baja concurrencia.
- Integración en suites de evaluación de ingeniería: el repositorio incluye `lp_vision_engine.py`, una utilidad para ejecutar el pipeline de decisión sobre directorios de imágenes.

## Benchmarks y rendimiento

| Métrica | Ancla (baseline) | LP-Cyber-31B-Vision | Delta |
|---|---:|---:|---:|
| Stratified Vision 0.3 Skill | 77.71 | 77.16 | -0.56 |

Latencia declarada en una RTX PRO 6000 con batch size 1: p50 = 312,78 ms, media = 376,55 ms, p80 = 457,23 ms. No se publican resultados de benchmarks generales (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware
- VRAM estimada: para 31.27B parámetros en safetensors en precisión completa (BF16) el peso ronda los ~62,6 GB de archivos de repo; con cuantización a 8 bits serían ~31 GB y a 4 bits ~16 GB, aunque la model card no especifica tipos de cuantización soportados.
- GPU recomendadas: RTX PRO 6000 para la latencia reportada; por tamaño de modelo, GPUs de 80 GB (A100, H100) en BF16.
- Cabe en GPU de consumo solo con cuantización agresiva (4 bits) y siempre que la arquitectura base lo permita, dato no disponible.
- Opciones de despliegue: el repositorio incluye un motor propio `lp_vision_engine.py` ejecutable con `python -m decision_index vision pipeline`; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI en la información disponible.
- Latencia y throughput: latencia p50 de 312,78 ms por petición a bs=1 en RTX PRO 6000; throughput no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| LP-Cyber-31B-Vision | 31,27B | no disponible | Apache-2.0 | Hugging Face |
| `google/gemma-4-31B-it` (base) | 31B | no disponible | no disponible en la ficha | Hugging Face |
| `listeningpost/decidevision31b` (ancla) | no disponible | no disponible | no disponible en la ficha | Hugging Face |
| `MachinePulseAI/karpo-decision-31B` | no disponible | no disponible | no disponible | Hugging Face |
| `PelaAI/KnowLine-31B-Gen1` | no disponible | no disponible | no disponible | Hugging Face |

La comparativa directa con modelos de ciberseguridad de la misma categoría es no disponible: los especialistas citados forman parte de la fusión y la model card no aporta sus métricas individuales.

## Limitaciones y advertencias
- La métrica clave del panel (Stratified Vision 0.3 Skill) queda 0,56 puntos por debajo del ancla, por lo que la fusión no supera al checkpoint de referencia en esa medida.
- Es un modelo de decisión de dominio específico (ciberseguridad), no un asistente generalista; su uso en otras tareas puede degradar.
- No hay información disponible sobre sesgos, alucinaciones, longitud de contexto efectiva ni idiomas soportados.
- La fusión de pesos mediante Weight-Space Programming puede afectar la calibración y la coherencia entre zonas si los tensores no son compatibles; la model card menciona guardas de compatibilidad coseno por tensor, pero no detalla su efectividad global.
- Licencia Apache-2.0 con permisos comerciales amplios, aunque la base `google/gemma-4-31B-it` tiene condiciones propias que conviene verificar en su model card.
- Publicado recientemente (28-12-2026) con 0 descargas y 0 likes: no hay evidencia comunitaria de producción.
- El comando de ejecución depende de un módulo `decision_index` y del motor local `lp_vision_engine.py`; no se documentan integraciones estándar.

## Enlaces
- Hugging Face: https://huggingface.co/listeningpost/LP-Cyber-31B-Vision
- Modelo base pretrain: https://huggingface.co/google/gemma-4-31B-it
- Checkpoint ancla: https://huggingface.co/listeningpost/decidevision31b
- Especialista de fusión: https://huggingface.co/MachinePulseAI/karpo-decision-31B
- Especialista de fusión: https://huggingface.co/PelaAI/KnowLine-31B-Gen1
- Motor de inferencia incluido en el repo: `lp_vision_engine.py` (ruta relativa dentro del repositorio de Hugging Face)
