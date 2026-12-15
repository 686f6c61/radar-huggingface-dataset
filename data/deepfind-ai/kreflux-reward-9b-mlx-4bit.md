# DeepFind-AI/Kreflux-Reward-9B-MLX-4bit

## Resumen

Kreflux-Reward-9B-MLX-4bit es una cuantizacion en 4 bits para Apple Silicon (formato MLX) del modelo de recompensa Kreflux-Reward-9B, desarrollado originalmente por Kreflux AI y convertido por DeepFind-AI. Se trata de un modelo de clasificacion de secuencias (`Qwen3_5ForSequenceClassification`) con una cabeza escalar `score.weight` en lugar de un `lm_head` generativo, pensado para puntuar pares pregunta-respuesta y no para generar texto.

El modelo base tiene 7,94B parametros y una arquitectura hibrida que combina 24 capas GatedDeltaNet con 8 capas de atencion completa, lo que le permite operar con una ventana de contexto de 262.000 tokens. La version cuantizada reduce el peso a aproximadamente 4,16 GB mediante cuantizacion afin de 4 bits con `group_size=64`, preservando en precision completa (bfloat16/float32) los parametros criticos del cabezal de puntuacion y de las capas GatedDeltaNet (`A_log`, `dt_bias`, `conv1d`).

Su relevancia actual radica en que permite ejecutar un modelo de recompensa de casi 8B parametros en hardware Apple Silicon con memoria unificada, algo util para RLHF, filtrado de datos y evaluacion de respuestas en local sin depender de GPUs dedicadas. La licencia es Apache 2.0 y el unico idioma declarado es ingles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Hibrida: 24 capas GatedDeltaNet + 8 capas de atencion completa (familia Qwen3.5 text) |
| Parametros totales | 7,94B (modelo base); cuantizado en 4 bits |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 262.000 tokens |
| Tipos de cuantizacion | MLX 4-bit affine, `group_size=64` |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | MLX safetensors (repo de 4,5 GB; peso cuantizado ≈4,16 GB) |

## Arquitectura y entrenamiento

El modelo base emplea una arquitectura hibrida de tipo transformer con atencion lineal: 24 capas GatedDeltaNet (un mecanismo de atencion lineal con estado recurrente) combinadas con 8 capas de atencion completa. Esta mezcla reduce el coste computacional en contextos largos manteniendo capacidad de recuperacion exacta en las capas de atencion completa. La ventana de contexto alcanza 262.000 tokens.

La conversion a MLX aplica cuantizacion afin de 4 bits con tamano de grupo 64 sobre los pesos lineales, pero mantiene en bfloat16/float32 la cabeza de puntuacion `score.weight` y los parametros especificos de GatedDeltaNet (`A_log`, `dt_bias`, `conv1d`), lo que evita degradar la precision numerica del score de recompensa. No se dispone de informacion sobre el dataset de entrenamiento del modelo base, el numero de tokens utilizados, ni si se aplicaron tecnicas de RLHF o DPO en la informacion proporcionada.

## Capacidades

- Puntuacion de pares pregunta-respuesta (reward modeling) mediante una cabeza escalar de clasificacion de secuencias.
- Evaluacion de calidad y relevancia de respuestas generadas por otros modelos.
- Manejo de contextos muy largos (hasta 262.000 tokens) gracias a la combinacion de GatedDeltaNet y atencion completa.
- Ejecucion local en Apple Silicon mediante la libreria MLX.
- No es un modelo generativo: no produce texto, solo un score numerico por par de entrada.
- Soporte de tool calling, agentes, vision, audio o modo thinking: no disponible (no es un modelo instructivo generativo).
- Capacidades multilingues: limitadas al ingles segun la model card.

## Casos de uso

- RLHF y ajuste por preferencias en local: el modelo puntua pares de respuestas candidatas para construir senales de recompensa en pipelines de entrenamiento, aprovechando su contexto de 262k tokens para evaluar conversaciones largas.
- Filtrado de datasets sinteticos: se usa para descartar respuestas de baja calidad generadas por modelos grandes antes de incorporarlas a un corpus de entrenamiento, ejecutandose en un Mac con memoria unificada.
- Evaluacion automatica de asistentes: puntua respuestas de un chatbot frente a preguntas reales para monitorizar regresiones de calidad entre versiones del modelo.
- Reranking de respuestas en produccion: dado un prompt y varias candidatas, ordena las respuestas por score para seleccionar la mejor antes de mostrarla al usuario.
- Investigacion academica en modelos de recompensa: permite reproducir experimentos de reward modeling sin GPU dedicada, gracias a la cuantizacion 4-bit y al formato MLX.
- Prototipado de sistemas de evaluacion en portatiles Apple Silicon: el peso de ≈4,16 GB cabe en Macs con 16 GB o mas de memoria unificada, facilitando iteracion rapida en desarrollo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria estimada para inferencia: aproximadamente 4,16 GB de pesos en 4 bits, mas overhead de activaciones y contexto (estimacion orientativa de 5-6 GB para contextos moderados; no se proporcionan cifras oficiales).
- GPU recomendadas: hardware Apple Silicon con memoria unificada (series M1, M2, M3, M4). No esta pensado para GPUs NVIDIA/AMD porque usa el formato MLX.
- Cabe en consumer hardware: si, en Macs con 16 GB o mas de memoria unificada; en configuraciones de 8 GB puede ser ajustado.
- Opciones de despliegue: libreria MLX (`mlx`, `mlx-lm`) con el script `mlx_reward.py` incluido en el repo; no es compatible directamente con vLLM, llama.cpp, Ollama ni TGI por el formato y la cabeza de clasificacion.
- Latencia y throughput estimados: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Kreflux-Reward-9B-MLX-4bit | 7,94B (4-bit) | 262k | MLX safetensors | Apache 2.0 | Cuantizado para Apple Silicon |
| Kreflux-Reward-9B (base) | 7,94B | 262k | safetensors | Apache 2.0 | Version sin cuantizar del mismo modelo |
| Otros reward models de ~7-9B | no disponible | no disponible | no disponible | no disponible | No se han identificado alternativas concretas en la informacion disponible |

## Limitaciones y advertencias

- Modelo de recompensa, no generativo: no puede usarse para producir texto, solo para puntuar pares de entrada.
- Idioma: solo ingles declarado; el rendimiento en castellano u otros idiomas no esta garantizado.
- Formato MLX: no es portable a entornos CUDA ni a servidores de inferencia habituales (vLLM, TGI); requiere Apple Silicon.
- Cuantizacion 4-bit: aunque se preservan en precision completa la cabeza de score y los parametros GatedDeltaNet, la cuantizacion puede introducir pequenas variaciones en el score frente al modelo base.
- Riesgo de sesgo: al ser un modelo de recompensa entrenado sobre datos no documentados en la informacion disponible, pueden existir sesgos no cuantificados en la puntuacion.
- Licencia Apache 2.0: permite uso comercial, pero se debe conservar la atribucion del modelo base (archivo `NOTICE`).
- No se documentan datos de entrenamiento, composicion del dataset ni procesos de alineacion, lo que limita la evaluacion de robustez en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/DeepFind-AI/Kreflux-Reward-9B-MLX-4bit
- Modelo base: https://huggingface.co/Kreflux-AI/Kreflux-Reward-9B
