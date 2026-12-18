# JoaoZaokk/LFM3-1.7B-Eigen-v5

## Resumen

LFM3-1.7B-Eigen-v5 es un ajuste fino de pesos completos en BF16 sobre el modelo base LiquidAI/LFM3-1.7B, desarrollado por el usuario JoaoZaokk. Se trata de un post-entrenamiento mediante GRPO/RLVR con múltiples verificadores deterministas, orientado a mejorar el razonamiento, la generacion de codigo, las matematicas y el uso de herramientas (tool calling) en un modelo de 1,73 mil millones de parametros disenado para entornos edge.

El modelo parte de la arquitectura hibrida de LFM3-1.7B (24 capas con combinacion de convolucion, atencion de ventana deslizante y atencion completa) con una longitud de contexto de 262 000 tokens. El entrenamiento se realizo en una unica RTX 3090 durante 122 pasos de GRPO con 3 272 trayectorias on-policy, lo que lo convierte en un ejemplo de ajuste de razonamiento accesible con hardware de consumo.

Su relevancia radica en que, segun los datos del autor, alcanza un 77,86 % de puntuacion ponderada en un conjunto de 1 102 items a 4 096 tokens, superando al modelo base en 7,80 puntos porcentuales y situandose en paridad estadistica con Gemma 4 E4B, un modelo de mayor tamano. Todo ello manteniendo un perfil de despliegue ligero y multilingue (ocho idiomas).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Hibrida: 24 capas con Conv / SWA (sliding window attention) / Full Attention (familia LFM3) |
| Parametros totales | 1 728 801 536 (1,73B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 262 000 tokens (262K) |
| Tipos de cuantizacion | No disponible (pesos publicados en BF16) |
| Idiomas soportados | en, pt, zh, es, fr, de, ja, ko |
| Licencia | lfm1.0 (etiquetada como "other" en el Hub) |
| Formato de pesos | safetensors (BF16), con custom_code en transformers |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de LiquidAI/LFM3-1.7B: un transformer hibrido de 24 capas que combina capas convolucionales, atencion de ventana deslizante (SWA) y atencion completa, con un total de 1,73B de parametros y soporte de contexto de hasta 262 000 tokens. Esta combinacion busca reducir el coste computacional en secuencias largas manteniendo capacidad de atencion global en capas seleccionadas.

El post-entrenamiento se realizo con GRPO/RLVR (Group Relative Policy Optimization con Reinforcement Learning with Verifiable Rewards) usando verificadores deterministas en cuatro dominios: matematicas, tool calling, codigo e IFEval. Se partio del checkpoint LFM3-1.7B-Eigen-v4.2 (v42_wise_a78) y se ejecutaron 122 pasos de GRPO con 3 272 trayectorias on-policy, generadas mediante un motor de rollout vLLM colocado en la misma GPU. El entrenamiento se hizo con AdamW en fp32 sobre adaptadores LoRA de rango 64 que se fusionaron sin perdida en los safetensors BF16 finales. Se registraron 185 grupos con varianza no nula actualizados y 224 grupos de varianza cero descartados (163 todos-aprobados y 61 todos-fallidos). El coste total fue de 7 291 segundos (aproximadamente 2,03 horas) en una unica NVIDIA GeForce RTX 3090 con 25,4 GB de VRAM. Un detalle tecnico destacable es que la recompensa penaliza explicitamente tanto los bucles sin cerrar como el cierre prematuro con el token de fin de turno dentro del bloque de razonamiento (etiquetas think), lo que eleva la tasa de cierre natural del razonamiento al 90,5 % en el perfil de 4 096 tokens y al 99,9 % en el regimen sin limite de 256K.

## Capacidades

- Generacion de texto conversacional en ocho idiomas (ingles, portugues, chino, espanol, frances, aleman, japones y coreano).
- Razonamiento multi-paso con modo de pensamiento explicito (etiquetas think) y cierre natural del bloque de razonamiento.
- Generacion de codigo: 89,6 % en HumanEval y 90,7 % en MBPP en el perfil oficial de 4 096 tokens.
- Matematicas: 78,0 % en MATH-500, 93,3 % en GSM8K y 6,7 % en AIME 2026 a 4 096 tokens (56,7 % en el regimen sin limite de 256K).
- Tool calling / function calling en formato JSON: 96,7 % de acierto en el conjunto ToolCall JSON de 60 items.
- Seguimiento de instrucciones: 88,5 % en IFEval.
- Razonamiento cientifico: 40,9 % en GPQA Diamond a 4 096 tokens (59,1 % en 256K).
- Capacidad de agente y razonamiento multi-paso potenciada por el entrenamiento RLVR con verificadores de tool calling.
- No se mencionan capacidades de vision, audio ni multimodalidad en la informacion disponible.

## Casos de uso

- Asistente de codigo en el editor: el modelo puede autocompletar y generar funciones completas con un 89,6 % en HumanEval y 90,7 % en MBPP, y su context de 262K permite incluir varios ficheros del repositorio en el prompt para generar codigo coherente con el proyecto.
- Agentes con tool calling en produccion: el 96,7 % de acierto en ToolCall JSON y el entrenamiento RLVR especifico en ese dominio lo hacen adecuado para orquestar llamadas a APIs, consultas a bases de datos o ejecucion de comandos en pipelines de automatizacion.
- Atencion al cliente multilingue: con soporte para ocho idiomas y contexto de 262K tokens, puede gestionar conversaciones multi-turno largas con historial extenso e instrucciones de sistema complejas.
- Tutoria de matematicas y resolucion de problemas: el rendimiento en GSM8K (93,3 %) y MATH-500 (78,0 %) permite usarlo como asistente educativo que explica el razonamiento paso a paso con el modo think.
- Despliegue en edge y dispositivos con recursos limitados: al ser un modelo de 1,73B en BF16 (aproximadamente 3,5 GB de pesos), cabe en GPUs de consumo como la RTX 3090 usada para su entrenamiento y en GPUs de portatil con 8-12 GB si se cuantiza.
- Evaluacion de instrucciones y generacion de respuestas estructuradas: el 88,5 % en IFEval lo hace util para tareas que exigen formato estricto, como extraccion de datos JSON o generacion de informes con secciones fijas.
- Razonamiento cientifico asistido: el 59,1 % en GPQA Diamond en el regimen de 256K tokens permite abordar preguntas de nivel posgrado en fisica, quimica y biologia con cadenas de razonamiento largas.

## Benchmarks y rendimiento

Resultados publicados por el autor en el perfil oficial de 4 096 tokens (N = 1 102 items, seed = 42, Cassandra OFF):

| Modelo | Params | GPQA | IFEval | HumanEval | MBPP | MATH-500 | GSM8K | AIME 2026 | ToolCall | Macro8 | Weighted (k/1102) |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| LFM3-1.7B-Eigen-v5 | 1,73B | 40,9 % | 88,5 % | 89,6 % | 90,7 % | 78,0 % | 93,3 % | 6,7 % | 96,7 % | 73,05 % | 77,86 % (858) |
| LFM3-1.7B-Eigen-v4 | 1,73B | 36,9 % | 86,5 % | 93,3 % | 90,7 % | 72,7 % | 94,0 % | 13,3 % | 98,3 % | 73,21 % | 76,95 % (848) |
| LFM3-1.7B-Eigen-v4.2 | 1,73B | 36,9 % | 87,5 % | 89,0 % | 90,0 % | 72,7 % | 95,3 % | 6,7 % | 100,0 % | 72,26 % | 76,50 % (843) |
| LFM3-1.7B (base) | 1,73B | 23,2 % | 75,5 % | 88,4 % | 82,0 % | 72,0 % | 91,3 % | 13,3 % | 96,7 % | 67,80 % | 70,05 % (772) |
| MiniCPM5-2B | 2B | 15,2 % | 89,0 % | 83,5 % | 81,3 % | 64,7 % | 86,0 % | 3,3 % | 98,3 % | 65,16 % | 68,33 % (753) |
| Qwen3.5-4B | 4B | 0,5 % | 57,5 % | 65,9 % | 74,7 % | 21,3 % | 54,7 % | 0,0 % | 100,0 % | 46,83 % | 46,28 % (510) |
| Gemma 4 E4B | 4,5B/8B | 43,9 % | 85,0 % | 93,9 % | 93,3 % | 78,0 % | 94,7 % | 33,3 % | 98,3 % | 77,55 % | 79,76 % (879) |

Progresion por regimen (mismo conjunto de 1 102 items):

| Regimen | GPQA | IFEval | HumanEval | MBPP | MATH-500 | GSM8K | AIME 2026 | ToolCall | Macro8 | Weighted (k/1102) |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Edge Greedy (1024-1536) | 14,1 % | 51,0 % | 78,0 % | 76,0 % | 69,3 % | 89,3 % | 20,0 % | 96,7 % | 61,80 % | 61,16 % (674) |
| Official 4 096 | 40,9 % | 88,5 % | 89,6 % | 90,7 % | 78,0 % | 93,3 % | 6,7 % | 96,7 % | 73,05 % | 77,86 % (858) |
| Uncapped 256K | 59,1 % | 94,5 % | 92,1 % | 94,0 % | 88,7 % | 93,3 % | 56,7 % | 95,0 % | 84,17 % | 85,75 % (945) |

Tests de McNemar exactos bilaterales (N = 1 102, perfil 4 096):

| Comparacion | Otro | Eigen-v5 | Delta items | p |
|---|---:|---:|---:|---:|
| vs LFM3-1.7B (base) | 772 | 858 | +86 | 1,90e-12 |
| vs LFM3-1.7B-Eigen-v2 | 833 | 858 | +25 | 0,0300 |
| vs LFM3-1.7B-Eigen-v3 | 822 | 858 | +36 | 0,00675 |
| vs LFM3-1.7B-Eigen-v4.2 | 843 | 858 | +15 | 0,1756 |
| vs LFM3-1.7B-Eigen-v4 | 848 | 858 | +10 | 0,3952 |
| vs MiniCPM5-2B | 753 | 858 | +105 | 1,07e-14 |
| vs Qwen3.5-4B | 510 | 858 | +348 | 2,46e-83 |
| vs Gemma 4 E4B | 879 | 858 | -21 | 0,1079 (empate a alfa = 0,05) |

## Requisitos de hardware

- VRAM estimada en BF16: aproximadamente 3,5 GB solo para pesos, mas KV cache y overhead de inferencia; el autor reporta 25,4 GB de VRAM usados durante el entrenamiento en la RTX 3090 (con vLLM colocado y optimizador), pero la inferencia en BF16 se estima en torno a 4-5 GB.
- GPU recomendadas para produccion: A100 40/80 GB, H100, L40S o similares para servir a varios usuarios con vLLM o TGI.
- GPU de consumo: cabe en RTX 3090 (24 GB), RTX 4090 (24 GB), RTX 4080 (16 GB) y, con cuantizacion a 8 bits o 4 bits, en GPUs de 8-12 GB (RTX 3060 12 GB, RTX 4070, portatiles con 8 GB).
- Opciones de despliegue: transformers (con custom_code), vLLM (usado por el autor en el rollout), llama.cpp y Ollama si se generan conversiones GGUF (no se publican pesos GGUF en el repositorio), TGI.
- Latencia y throughput: no disponibles de forma explicita; el autor reporta 7 291 segundos de entrenamiento para 122 pasos con 3 272 trayectorias en una RTX 3090, lo que da una idea del rendimiento de rollout colocado, pero no se publican cifras de tokens por segundo en inferencia.

## Comparativa con modelos similares

| Modelo | Params | Contexto | Weighted (4 096) | Licencia | Disponibilidad |
|---|---:|---:|---:|---|---|
| LFM3-1.7B-Eigen-v5 | 1,73B | 262K | 77,86 % | lfm1.0 | Hugging Face (JoaoZaokk) |
| LFM3-1.7B (base) | 1,73B | 262K | 70,05 % | lfm1.0 | Hugging Face (LiquidAI) |
| MiniCPM5-2B | 2B | No disponible | 68,33 % | No disponible | No disponible |
| Qwen3.5-4B | 4B | No disponible | 46,28 % | No disponible | No disponible |
| Gemma 4 E4B | 4,5B/8B | No disponible | 79,76 % | No disponible | No disponible |

El modelo supera al base LFM3-1.7B en 7,80 puntos porcentuales ponderados, a MiniCPM5-2B en 9,53 puntos y a Qwen3.5-4B en 31,58 puntos, y empata estadisticamente con Gemma 4 E4B (p = 0,1079). Frente a Gemma 4 E4B, sin embargo, es inferior en GPQA (40,9 % vs 43,9 %), HumanEval (89,6 % vs 93,9 %), MBPP (90,7 % vs 93,3 %) y AIME 2026 (6,7 % vs 33,3 %), y superior en ToolCall (96,7 % vs 98,3 %, ligeramente inferior) e IFEval (88,5 % vs 85,0 %). La comparativa debe tomarse con cautela porque los datos de los modelos alternativos provienen del propio autor del ajuste.

## Limitaciones y advertencias

- Riesgo de alucinacion: como todo modelo de 1,73B, puede generar contenido plausible pero incorrecto, especialmente en dominios especializados; el rendimiento en AIME 2026 a 4 096 tokens es bajo (6,7 %), lo que indica limitaciones en razonamiento matematico de alta dificultad con presupuesto de tokens reducido.
- Sensibilidad al presupuesto de razonamiento: el rendimiento cae notablemente en el regimen Edge Greedy (61,16 % ponderado) frente al perfil oficial de 4 096 tokens (77,86 %) y al regimen sin limite de 256K (85,75 %); el despliegue debe ajustar el limite de tokens de pensamiento al caso de uso.
- Sesgos conocidos: no se documentan sesgos especificos en la informacion proporcionada; al derivar de LFM3-1.7B y entrenarse con verificadores deterministas, puede heredar los sesgos del modelo base y de los datasets de RLVR.
- Limitaciones de idioma: aunque se declaran ocho idiomas, los benchmarks publicados son en ingles; el rendimiento en espanol, portugues, chino, frances, aleman, japones y coreano no esta cuantificado.
- Restricciones de licencia: la licencia lfm1.0 (etiquetada como "other" en el Hub) puede imponer condiciones al uso comercial; debe revisarse el fichero LICENSE antes de desplegar en produccion.
- Caveats de produccion: el modelo requiere custom_code en transformers (no es un transformer estandar), lo que puede complicar la integracion con frameworks que no soporten codigo personalizado; no se publican pesos cuantizados (GGUF, AWQ, GPTQ) en el repositorio, por lo que la cuantizacion debe hacerse por cuenta del usuario.
- Reputacion del autor: el repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y los benchmarks son autoinformados por el autor sin verificacion independiente; conviene validar el rendimiento en el caso de uso concreto antes de adoptarlo.
- Fecha de creacion: el repositorio figura como creado el 2026-12-17, lo que debe tenerse en cuenta para evaluar su madurez y soporte.

## Enlaces

- Hugging Face: https://huggingface.co/JoaoZaokk/LFM3-1.7B-Eigen-v5
- Modelo base: https://huggingface.co/LiquidAI/LFM3-1.7B
- Repositorio de informes de evaluacion: https://huggingface.co/JoaoZaokk/LFM3-1.7B-Eigen-v5/tree/main/reports
- Licencia: https://huggingface.co/JoaoZaokk/LFM3-1.7B-Eigen-v5/blob/main/LICENSE
- Grafico de benchmarks oficiales: https://huggingface.co/JoaoZaokk/LFM3-1.7B-Eigen-v5/blob/main/assets/lfm3_v5_official_4096_liquid_chart.png
- Grafico de progresion edge/4096/256K: https://huggingface.co/JoaoZaokk/LFM3-1.7B-Eigen-v5/blob/main/assets/lfm3_v5_progression_edge_4096_256k.png
