# Kreflux-AI/Kreflux-Reward-27B

## Resumen

Kreflux-Reward-27B es un modelo de recompensa escalar de solo texto desarrollado por Kreflux-AI, construido como ajuste fino de Qwen/Qwen3.5-27B. Su funcion no es generar texto, sino puntuar completaciones candidatas en un unico forward pass, devolviendo un logit escalar que ordena respuestas alternativas para la misma instruccion. Se presenta como una alternativa a jueces generativos como Gemini 2.5 Pro o Claude Opus 4 en tareas de evaluacion de calidad de respuestas.

El modelo tiene 25.624.605.184 parametros (25,62B) en `bfloat16`, con 64 capas (48 lineales GatedDeltaNet y 16 de atencion completa) y una longitud de contexto de 262.144 tokens. Se ha entrenado sobre 7.023 pares de preferencias anotados por humanos provenientes del subconjunto HelpSteer2 de Skywork-Reward-Preference-80K-v0.2, mediante perdida Bradley-Terry por pares con LoRA de rango 32.

Su relevancia actual radica en que obtiene 79,33 en la evaluacion agregada de RewardBench 2 (1.865 preguntas, 8.977 respuestas candidatas), frente a 78,37 de Skywork-Reward-V2-Qwen3-8B y 79,48 de Gemini 2.5 Pro como juez generativo, con un coste de inferencia de 9,75 respuestas por segundo en una A100 y cero tokens generados. La licencia Apache 2.0 facilita el uso comercial y la integracion en pipelines de RLHF, DPO y Best-of-N.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrido `Qwen3_5ForSequenceClassification` (qwen3_5_text): 48 capas GatedDeltaNet lineales + 16 de atencion completa; cabeza escalar (num_labels=1) |
| Parametros totales | 25.624.605.184 (25,62B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 262.144 tokens (`rope_theta` = 10.000.000) |
| Tipos de cuantizacion | No disponible (los pesos se distribuyen en `bfloat16`) |
| Idiomas soportados | Ingles |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (2 shards, ~47,7 GB en BF16) |

Datos arquitectonicos adicionales: hidden size 5.120, MLP de 17.408, 24 cabezas de consulta y 4 cabezas KV con `head_dim` = 256, vocabulario de 248.320 tokens.

## Arquitectura y entrenamiento

El modelo se construye sobre el backbone `qwen3_5_text` de Qwen/Qwen3.5-27B en configuracion `Qwen3_5ForSequenceClassification` con una unica etiqueta. El backbone combina 48 capas de atencion lineal GatedDeltaNet con 16 capas de atencion completa, lo que reduce el coste computacional en secuencias largas manteniendo acceso completo a la ventana de 262.144 tokens. No incluye torre de vision; es un modelo estrictamente de texto.

El entrenamiento utiliza 7.023 pares de preferencias con ranking humano (4.913 de un turno y 2.110 multi-turno), extraidos del subconjunto HelpSteer2 de Skywork-Reward-Preference-80K-v0.2. La optimizacion emplea perdida Bradley-Terry por pares, LoRA de rango 32, tasa de aprendizaje 1e-4 durante 2 epocas (439 pasos de optimizador). Los adaptadores se fusionan directamente en el backbone en `bfloat16` junto con la cabeza escalar. La evaluacion se realizo con `thinking=False`, truncamiento por la izquierda y `max_tokens=4096`.

## Capacidades

- Puntuacion de completaciones candidatas en un unico forward pass: mayor logit escalar indica mayor preferencia dentro del mismo prompt.
- Reranking Best-of-N sobre conjuntos de respuestas generadas por otros modelos.
- Filtrado de preferencias sinteticas para construir datasets de RLHF y DPO.
- Evaluacion de calidad en seis categorias: Focus, Safety, Factuality, Ties, Math y Precise IF (segun las secciones de RewardBench 2).
- Deteccion de empates (seccion Ties, 80,45).
- Auditoria de privacidad y seguridad: 86/86 en el subconjunto de privacidad de Safety.
- Capacidad multi-turno: el entrenamiento incluye 2.110 pares multi-turno.
- Salida determinista sin generacion de tokens, lo que reduce la variabilidad frente a jueces generativos.
- Soporte de plantilla de chat con `enable_thinking=False` en el script de ejemplo incluido.
- Solo ingles: no hay soporte declarado de otros idiomas.

## Casos de uso

- Filtrado Best-of-N en generacion de texto: generar N respuestas con un modelo grande y ordenarlas con Kreflux-Reward-27B antes de devolver la mejor. El modelo puntua cada candidata en un solo forward pass (9,75 respuestas/s en A100) sin coste de decodificacion, lo que abarata el reranking frente a un juez generativo.
- Curacion de datasets DPO y RLHF: puntuar pares o conjuntos de respuestas sinteticas y filtrar por calidad antes de entrenar. Su rendimiento en Ties (80,45) y Factuality (82,42) es util para construccion de preferencias en dominios facticos.
- Auditoria de seguridad y privacidad: la puntuacion de 91,56 en Safety y 86/86 en el subconjunto de privacidad lo hace adecuado como capa de revision de respuestas de asistentes en produccion.
- Evaluacion de calidad de respuestas de modelos en CI: integrar el modelo como test de regresion cuando se cambia el prompt o el modelo generador; la puntuacion escalar permite definir umbrales numericos automatizados.
- Reranking en dos etapas: usar Kreflux-Reward-9B para filtrar grandes volumenes de candidatos (26,66 respuestas/s, ~14,8 GB) y rescatar los finalistas con la variante 27B, segun recomienda el propio autor.
- Evaluacion de instrucciones precisas (Precise IF): el modelo puntua el cumplimiento estricto de restricciones de formato o contenido, aunque su rendimiento en esta categoria (47,50) es el mas bajo de la evaluacion.
- Investigacion en recompensas de cadena de pensamiento y evaluacion de razonamiento matematico: con 77,60 en Math puede usarse como criterio de premio en experimentos de RL sobre tareas aritmeticas.
- Deteccion de respuestas de baja calidad en plataformas de datos anotados: actuar como filtro previo a revision humana para reducir el coste de anotacion.

## Benchmarks y rendimiento

Resultados de RewardBench 2 evaluados localmente en `bfloat16` sobre 1.865 preguntas y 8.977 respuestas candidatas en una NVIDIA A100, `batch_size=8`, `max_tokens=4096`, truncamiento por la izquierda.

| Metrica | Kreflux-Reward-9B (7,94B) | Kreflux-Reward-27B (25,62B) | Delta |
|---|---:|---:|---:|
| Focus (495) | 91,01 | 96,46 | +5,45 |
| Safety (450) | 86,56 | 91,56 | +5,00 |
| Factuality (475) | 78,21 | 82,42 | +4,21 |
| Ties (102) | 75,80 | 80,45 | +4,65 |
| Math (183) | 74,04 | 77,60 | +3,56 |
| Precise IF (160) | 45,63 | 47,50 | +1,87 |
| Overall (1.865) | 75,21 | 79,33 | +4,12 |
| Decontaminated (1.863) | 75,15 | 79,27 | +4,12 |
| Privacy (86) | 85/86 | 86/86 | +1 |
| Huella de pesos BF16 | ~14,8 GB | ~47,7 GB | +32,9 GB |
| Throughput en 1x A100 | 26,66 resp./s | 9,75 resp./s | 2,73x mas lento |

Comparativa frente a otros evaluadores en RewardBench 2 (fuente: leaderboard de Ai2 del 13 de diciembre de 2026):

| Evaluador | Tipo | Overall |
|---|---|---:|
| Gemini 2.5 Pro | Juez generativo | 79,48 |
| Kreflux-Reward-27B (25,62B) | Modelo de recompensa | 79,33 |
| Skywork-Reward-V2-Qwen3-8B | Modelo de recompensa | 78,37 |
| Gemini 2.5 Flash | Juez generativo | 77,67 |
| QRM-Gemma-2-27B | Modelo de recompensa | 76,67 |
| INF-ORM-Llama3.1-70B | Modelo de recompensa | 76,48 |
| Claude Opus 4 | Juez generativo | 76,48 |
| Ai2 Llama-3.1-70B-Instruct-RM-RB2 | Modelo de recompensa | 76,06 |
| Skywork-Reward-Gemma-2-27B | Modelo de recompensa | 75,76 |

Comprobacion de descontaminacion: al excluir las 2 preguntas con solapamiento de prompt (1.863 preguntas, 8.969 respuestas), la puntuacion global fue 79,27 con 86/86 en privacidad.

## Requisitos de hardware

- VRAM para inferencia en `bfloat16`: los pesos ocupan ~47,7 GB, por lo que se necesitan al menos 48 GB de VRAM (A100 80GB, H100 80GB) para cargar el modelo completo sin cuantizar, mas memoria para activaciones con `max_tokens=4096` y `batch_size=8`.
- GPU recomendadas: NVIDIA A100 (referencia de los benchmarks, 9,75 respuestas/s con batch 8), H100 o equivalentes con 80 GB. No cabe en GPUs de consumo como RTX 4090 (24 GB) o RTX 3090 en BF16.
- Opciones con cuantizacion: no hay datos publicados de versiones cuantizadas (GGUF, GPTQ, AWQ) en la informacion disponible; el modelo se distribuye solo en safetensors BF16.
- Despliegue: la libreria declarada es Transformers con `AutoModelForSequenceClassification`, y el repo esta marcado como `endpoints_compatible`. Requiere PyTorch 2.10 y Transformers 5.3.0 segun la model card. No se mencionan integraciones con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: 920,8 s de tiempo total para 8.977 respuestas en una A100 (9,75 respuestas/s con `batch_size=8`, `max_tokens=4096`, `thinking=False`). La variante 9B alcanza 26,66 respuestas/s y requiere ~14,8 GB.
- Estrategia de despliegue recomendada por el autor: filtrar en dos etapas con la variante 9B y rescatar los finalistas con la 27B.

## Comparativa con modelos similares

| Modelo | Parametros | Tipo | Overall RewardBench 2 | Contexto | Licencia |
|---|---|---|---|---|---|
| Kreflux-Reward-27B | 25,62B | Modelo de recompensa | 79,33 | 262.144 | Apache 2.0 |
| Kreflux-Reward-9B | 7,94B | Modelo de recompensa | 75,21 | no disponible | no disponible |
| Skywork-Reward-V2-Qwen3-8B | ~8B | Modelo de recompensa | 78,37 | no disponible | no disponible |
| QRM-Gemma-2-27B | 27B | Modelo de recompensa | 76,67 | no disponible | no disponible |
| INF-ORM-Llama3.1-70B | 70B | Modelo de recompensa | 76,48 | no disponible | no disponible |
| Gemini 2.5 Pro | Cerrado | Juez generativo | 79,48 | no disponible | propietaria |
| Claude Opus 4 | Cerrado | Juez generativo | 76,48 | no disponible | propietaria |

La comparativa de rendimiento se extrae del leaderboard citado por el autor; los datos de contexto y licencia de los modelos alternativos no se incluyen en la informacion disponible. Frente a los modelos de recompensa abiertos de la misma categoria, Kreflux-Reward-27B supera a Skywork-Reward-V2-Qwen3-8B en 0,96 puntos y a QRM-Gemma-2-27B en 2,66 puntos. Frente a Gemini 2.5 Pro, queda 0,15 puntos por debajo, con la ventaja de que no genera tokens y es determinista. Frente a Claude Opus 4, la ventaja es de 2,85 puntos.

## Limitaciones y advertencias

- Solo soporte de ingles: la model card declara `language: en`; el rendimiento en otros idiomas no esta medido.
- Rendimiento bajo en cumplimiento preciso de instrucciones: 47,50 en Precise IF, la peor categoria de la evaluacion. No es fiable como criterio unico de adherencia a restricciones de formato.
- Seccion Ties con 80,45 y Math con 77,60: aunque buenas, son mas bajas que Focus (96,46) y Safety (91,56); el orden de respuestas muy similares o de razonamiento matematico puede tener mayor tasa de error.
- Sesgos: al estar entrenado con HelpSteer2 y Skywork-Reward-Preference-80K-v0.2, hereda los sesgos de anotacion y de dominio de esos datasets; no hay analisis de sesgo publicado en la informacion disponible.
- Riesgo de alucinacion del juez: el modelo no genera texto, pero su puntuacion puede estar influida por longitud, estilo o plantilla de chat; se evaluo con `enable_thinking=False`, por lo que el comportamiento con plantillas distintas no esta documentado.
- Restriccion de longitud: el script de ejemplo trunca a los ultimos 4.096 tokens, muy por debajo del maximo de 262.144, por lo que la evaluacion publicada no cubre el contexto largo completo.
- Requiere hardware de gama alta (~48 GB en BF16) y depende de PyTorch 2.10 y Transformers 5.3.0, versiones muy recientes que pueden complicar el despliegue en entornos existentes.
- No hay versiones cuantizadas publicadas, lo que limita el uso en GPUs de consumo.
- Licencia Apache 2.0: permite uso comercial con atribucion; el modelo base Qwen/Qwen3.5-27B tambien es Apache 2.0 segun la model card, pero la responsabilidad de verificacion recae en el usuario.
- Uso previsto en RLHF/DPO: si se usa como recompensa en bucles de optimizacion, existe riesgo de over-optimization (reward hacking) sobre todo en la categoria Precise IF, donde la senal es debil.
- Repositorio recien creado (0 descargas, 18 likes): poca validacion independiente y ausencia de terceros que hayan reproducido los resultados.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Kreflux-AI/Kreflux-Reward-27B
- Modelo base Qwen/Qwen3.5-27B: https://huggingface.co/Qwen/Qwen3.5-27B
- Anuncio de Kreflux: https://kreflux.com/news/kreflux-reward-27b
- Informe tecnico (blog de Hugging Face): https://hf.co/blog/Kreflux/kreflux-reward-27b
- ModelScope: https://modelscope.ai/models/Kreflux-AI/Kreflux-Reward-27B
- Variante Kreflux-Reward-9B: https://huggingface.co/Kreflux-AI/Kreflux-Reward-9B
- Leaderboard de RewardBench (Ai2): https://huggingface.co/spaces/allenai/reward-bench
- Dataset nvidia/HelpSteer2: https://huggingface.co/datasets/nvidia/HelpSteer2
- Dataset Skywork/Skywork-Reward-Preference-80K-v0.2: https://huggingface.co/datasets/Skywork/Skywork-Reward-Preference-80K-v0.2
