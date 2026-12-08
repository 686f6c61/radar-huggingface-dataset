# JohnP1/d1a-e2b-it-qat

## Resumen

D1A-E2B-it QAT es un adaptador LoRA de rango 16 con una cabeza de decisión (pointer head) sobre el modelo base google/gemma-4-E2B-it, publicado por el desarrollador independiente JohnP1. No es un modelo conversacional al uso: su función principal es actuar como modelo de decisión calibrado. Dado un documento o estado de conversación y un conjunto de preguntas cerradas (sí/no, elección múltiple o puntuación), devuelve una probabilidad calibrada para cada opción en un único forward pass. Con el adaptador desactivado, el mismo modelo se comporta como Gemma 4 E2B-it QAT y mantiene capacidad de chat.

La versión v0.7, publicada el 30 de octubre de 2026, se ha ajustado sobre actos de diálogo e intenciones en inglés y japonés, con una mejora reportada de +15.9 puntos en actos de diálogo sobre 498 preguntas retenidas. El adaptador se entrena sobre el tronco cuantizado int4 de Google (w4a16, entrenado con quantization-aware training), de modo que corre sobre los pesos exactos con los que fue entrenado. Incluye una temperatura de calibración de 1.91 y una temperatura de enrutado específica de 1.59 para peticiones marcadas como "routing".

El modelo es relevante para pipelines de agentes que necesitan decisiones binarias o de elección con incertidumbre cuantificada: enrutado de intenciones, validación de acuerdos conversacionales, clasificación de peticiones y etiquetado de pull requests. Su tamaño reducido (repo de 0.2 GB para el adaptador, aunque el tronco completo ronda los 10 GB) y su licencia Apache 2.0 lo hacen desplegable en entornos propios, con soporte multimodal de imagen, audio y vídeo a través del servidor de medios.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (rango 16) + cabeza de decisión sobre transformer multimodal Gemma 4 E2B-it con tronco QAT int4 (w4a16) |
| Parámetros totales | No disponible (el adaptador y la cabeza son una fracción del modelo base; el repo pesa 0.2 GB) |
| Parámetros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantización | Tronco base en int4 con quantization-aware training (w4a16); adaptador en safetensors; inferencia exacta en fp32 (D1A_DTYPE=fp32) y redondeada en bf16 |
| Idiomas soportados | Inglés y japonés |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT y cabeza); tronco base reconstruido desde el checkpoint QAT de Google |

## Arquitectura y entrenamiento

El modelo combina un tronco Gemma 4 E2B-it cuantizado a int4 mediante quantization-aware training (checkpoint google/gemma-4-E2B-it-qat-w4a16-ct, revisión 971342c0) con un adaptador LoRA de rango 16 y una cabeza de puntero que produce una distribución de probabilidad sobre las opciones de cada pregunta. El adaptador v0.7 se obtuvo afinando el adaptador de v0.6 durante una época sobre intenciones y actos de diálogo en inglés y japonés, con reinyección (replay) de todas las fuentes de entrenamiento anteriores de D1A. El dataset de referencia citado es AmazonScience/massive.

La innovación principal es el mecanismo de calibración: una temperatura de 1.91 ajustada sobre las respuestas del build MLX (calibración decision-v7 más desarrollo de etiquetas de PR), y una temperatura de enrutado de 1.59 para peticiones con "use_case": "routing", ajustada sobre 315 preguntas de enrutado. Sobre 640 preguntas de desarrollo de fábrica, esta temperatura reduce el error de calibración de 0.027 a 0.018 y los errores confiados de 0.022 a 0.011 sin cambiar la precisión (0.933). El cargador reconstruye el tronco desde el checkpoint QAT escribiendo cada peso int4 como escala × entero, garantizando que el adaptador opere sobre los pesos con los que fue entrenado. No se especifican en la información disponible el número de tokens de entrenamiento ni si hubo RLHF o DPO.

## Capacidades

- Decisiones calibradas: responde preguntas de tipo sí/no, elección múltiple o puntuación devolviendo una probabilidad para cada opción en un solo forward pass.
- Chat en formato OpenAI (/v1/chat/completions), con streaming y soporte de tool calls, cuando el adaptador se desactiva.
- Clasificación de intenciones y actos de diálogo en inglés y japonés (acuerdo, rechazo, agradecimiento, petición, comando).
- Enrutado de peticiones con temperatura de calibración específica ("use_case": "routing").
- Procesamiento multimodal de fotos, clips de voz y vídeo mediante el servidor de medios (python -m d1a.serving.media), con los encoders del checkpoint QAT.
- Etiquetado de pull requests (tag pull-requests) y clasificación de texto genérica.
- Modo de razonamiento "system-one": decisiones rápidas sin cadena de pensamiento explícita.
- Despliegue en NVIDIA, CPU y Mac sin MLX; existe un build MLX específico para Apple Silicon.

## Casos de uso

- Enrutado de intenciones en asistentes conversacionales: el modelo recibe el estado del diálogo y una pregunta de elección múltiple sobre la intención del usuario, y devuelve probabilidades calibradas que permiten umbrales de confianza y derivación a un humano cuando la incertidumbre es alta.
- Detección de acuerdos y rechazos en conversaciones multi-turno: con preguntas como "¿el usuario aceptó la propuesta?", el modelo distingue entre acuerdo, rechazo y respuesta ambigua (por ejemplo, 0.59 para "unclear" ante una contrapregunta), lo que resulta útil en sistemas de reservas o atención al cliente.
- Clasificación de peticiones frente a agradecimientos: permite separar un "gracias" de una solicitud implícita, mejorando la precisión de los agentes que deciden cuándo actuar.
- Etiquetado automático de pull requests: la cabeza de decisión asigna etiquetas con probabilidad calibrada, integrable en flujos de CI/CD para triaje de revisiones.
- Moderación y validación de comandos: distingue si una frase es una instrucción operativa o simple conversación, reduciendo falsos positivos en sistemas de automatización.
- Análisis multimodal de soporte: el servidor de medios procesa fotos, voz y vídeo para extraer decisiones sobre el contenido (por ejemplo, verificar si una imagen muestra el documento solicitado).
- Evaluación de calidad de diálogo en investigación: las probabilidades calibradas permiten medir la confianza del modelo en cada decisión y analizar su calibración por suite.

## Benchmarks y rendimiento

| Benchmark | Resultado | Contexto |
|---|---|---|
| Actos de diálogo (498 preguntas retenidas) | +15.9 puntos [+12.2, +19.7] frente a v0.6 | Mejora de v0.7 sobre v0.6 |
| Clasificación de intenciones | Sin cambios frente a v0.6 | Medido en el build MLX |
| Resto de suites D1A agrupadas | −0.38 (no significativo) | Medido en el build MLX |
| Calibración enrutado (640 preguntas de desarrollo) | Error 0.027 → 0.018; errores confiados 0.022 → 0.011; precisión 0.933 | Temperatura 1.59; no verificado en el build PyTorch |
| Ejemplo de decisión (¿acuerdo?) | unclear 0.59, no 0.34, yes 0.07 | PyTorch; el build MLX da 0.62, 0.96 y 0.99 en los otros casos |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada: el tronco Gemma 4 E2B-it ocupa unos 10 GB y el checkpoint QAT unos 8 GB; la carga descarga ambos, por lo que se recomienda al menos 16-24 GB de VRAM para inferencia cómoda en precisión completa.
- GPU recomendadas: NVIDIA A100, H100 o RTX 4090 para el servidor completo con encoders multimodales; el adaptador en sí es ligero (0.2 GB) pero requiere el tronco.
- Cabe en GPU de consumo: sí, en RTX 4090 (24 GB) y potencialmente en GPUs de 16 GB con cuantización adicional; en Apple Silicon se recomienda el build MLX (JohnP1/d1a-e2b-it-qat-mlx-q4), que es más rápido.
- Opciones de despliegue: servidor propio de d1a (python -m d1a.serving.serve para decisiones y chat; python -m d1a.serving.media para imagen, audio y vídeo), con la variable D1A_MERGE=0 para mantener el adaptador separado. No se mencionan vLLM, llama.cpp, Ollama ni TGI en la información disponible.
- Latencia y throughput: no disponibles. Se indica que el build MLX es más rápido en Apple Silicon, pero sin cifras concretas.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| D1A-E2B-it QAT (v0.7) | Adaptador sobre Gemma 4 E2B-it | No disponible | Decisiones calibradas + chat + multimodal | Apache 2.0 | Hugging Face (42 descargas) |
| D1A-E2B-it QAT MLX q4 | Mismo adaptador | No disponible | Igual, optimizado para Apple Silicon | Apache 2.0 | Hugging Face |
| google/gemma-4-E2B-it | Modelo base | No disponible | Chat multimodal general | Términos de Gemma | Hugging Face |

No se dispone de datos de benchmarks comparativos con modelos de la misma categoría (clasificadores de intenciones o modelos de decisión calibrada) en la información proporcionada.

## Limitaciones y advertencias

- La versión PyTorch v0.7 se publicó con cuatro de las once comprobaciones de calidad sin superar, por decisión del propietario (2026-11-10); conviene revisar la sección de checks antes de usarla en producción.
- La temperatura de enrutado de 1.59 no se ha verificado en el build PyTorch; solo se validó en el build MLX.
- La calibración empeora ligeramente en algunas suites respecto a v0.6, aunque la mejora en actos de diálogo es significativa.
- Solo soporta inglés y japonés; no hay evidencia de rendimiento en castellano.
- El modelo está diseñado para preguntas cerradas con opciones predefinidas; no es un generador de texto libre cuando el adaptador está activo.
- Riesgo de alucinación en el modo chat (adaptador desactivado), heredado del modelo base Gemma 4 E2B-it.
- La carga requiere descargar el tronco base (unos 10 GB) y el checkpoint QAT (unos 8 GB), lo que puede ser costoso en entornos con ancho de banda limitado.
- La licencia Apache 2.0 del adaptador no exime de cumplir los términos de uso del modelo base de Google.
- No se han publicado evaluaciones de sesgo ni de robustez frente a entradas adversarias.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/JohnP1/d1a-e2b-it-qat
- Build MLX: https://huggingface.co/JohnP1/d1a-e2b-it-qat-mlx-q4
- Model card de v0.6: https://huggingface.co/JohnP1/d1a-e2b-it-qat/blob/v0.6/README.md
- Modelo base: https://huggingface.co/google/gemma-4-E2B-it
- Checkpoint QAT: https://huggingface.co/google/gemma-4-E2B-it-qat-w4a16-ct
- Repositorio del proyecto: https://github.com/jonpol01/d1a
- Dataset de referencia: https://huggingface.co/datasets/AmazonScience/massive
- Issue de enrutado: https://github.com/jonpol01/d1a/issues/385
