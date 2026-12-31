# Deham15/Qwen3-1.7B-Base-SFT-DPO-OnPolicy

## Resumen

Qwen3-1.7B-Base-SFT-DPO-OnPolicy es un modelo de lenguaje de 1.720.574.976 parámetros publicado por Deham15, resultado de la segunda etapa (DPO) de una reproducción desde cero del recetario de post-entrenamiento de Tülu 3 (SFT → DPO → GRPO) sobre Qwen3-1.7B-Base. El modelo parte de Deham15/Qwen3-1.7B-Base-SFT-SmolTalk y aplica DPO con β 0,05 sobre 10.000 pares de preferencia on-policy etiquetados por un juez LLM local (Qwen3-30B-A3B) en un único portátil Apple M5 Max de 64 GB usando MLX.

El proyecto es explícitamente un ejercicio de aprendizaje y medición, no un sustituto del Qwen3-1.7B oficial, que es claramente superior en casi todos los benchmarks. Su interés radica en la trazabilidad metodológica: configuración completa, registros de todas las ejecuciones, ablaciones (pares on-policy frente a UltraFeedback, barrido de β) y análisis de errores disponibles en el repositorio del proyecto.

Arquitectura transformer tipo Qwen3, ventana de contexto de 32.768 tokens (según la familia Qwen3, aunque no se detalla en la información proporcionada), licencia Apache 2.0 y pesos en safetensors. El modelo se entrenó y evaluó con el modo de razonamiento desactivado (etiquetas think vacías), lo que condiciona su uso recomendado.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer denso (familia Qwen3) |
| Parámetros totales | 1.720.574.976 (1,72 mil millones) |
| Parámetros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible en la información proporcionada (32.768 tokens en la familia Qwen3, dato no confirmado para este checkpoint) |
| Tipos de cuantización | No se han publicado pesos cuantizados; al ser safetensors de precisión original, admite cuantización posterior a 8/4 bits con herramientas estándar (llama.cpp, MLX, bitsandbytes) |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (transformers); compatible con MLX |

## Arquitectura y entrenamiento

El modelo es un transformer denso de 1,72 mil millones de parámetros de la familia Qwen3, afinado a partir de Deham15/Qwen3-1.7B-Base-SFT-SmolTalk. La etapa descrita en esta ficha es la segunda de tres: DPO sobre el modelo SFT, con 10.000 pares de preferencia generados de forma on-policy (el propio modelo SFT escribió dos respuestas por prompt de UltraFeedback y Qwen3-30B-A3B actuó como juez en ambos órdenes, conservando solo los pares en los que ambas evaluaciones coincidían). Se entrenó con LoRA de rango 64 en todas las capas, pérdida sigmoide, β 0,05, 32 pares por paso, una época y tasa de aprendizaje 5e-6, durante 66 minutos con un pico de 31 GB en un Apple M5 Max de 64 GB.

El proceso global usa semilla 42 en todas las etapas. La fase SFT previa hizo fine-tuning completo sobre 50.000 conversaciones de SmolTalk (870 eliminadas por descontaminación de 13-gramas contra todos los conjuntos de evaluación), con pérdida solo en el turno del asistente, lr 2e-5 coseno y batch 4, en 7,0 horas y 23 GB de pico. La etapa GRPO posterior (no incluida en este checkpoint) usó 2.950 prompts de GSM8K-train y 2.950 de RLVR-IFeval descontaminados, LoRA r64, 8 prompts × 8 muestras por paso, 200 pasos, KL 0,04 y recompensas binarias verificables, en 2,75 horas y 35 GB de pico. Los adaptadores LoRA de DPO y GRPO se fusionaron en los pesos antes de cada etapa siguiente. Todo el entrenamiento se ejecutó con MLX y presupuesto cero.

## Capacidades

- Generación de texto conversacional y respuesta a instrucciones en inglés, con modo de razonamiento desactivado (etiquetas think vacías) tanto en entrenamiento como en evaluación.
- Razonamiento matemático básico: 69,8 de precisión flexible y 51,7 estricta en GSM8K, ligeramente por encima del modelo SFT.
- Conocimiento general limitado pero mejorado por el DPO: 56 en tinyMMLU (100 ítems) frente a 51 del SFT y 46 del Qwen3-1.7B oficial en modo no pensante.
- Seguimiento de instrucciones con formato: 33,6 de precisión estricta en IFEval prompt, inferior al SFT (37,2).
- Preferencia alineada con respuestas de referencia: 15,7 de win rate frente a las respuestas de referencia de GPT-4 Turbo con juez local Gemma-3-27B-it QAT 4-bit, muy por encima del SFT (3,8) y del base (2,7).
- Tool calling: capacidad presente pero degradada (BFCL AST 46,9 frente a 69,2 del SFT); el modelo explica cómo llamar a una función en lugar de invocarla, y la tasa de formato estricto válido es del 0 %.
- No tiene capacidades de visión, audio ni modo de pensamiento activado.

## Casos de uso

- Experimentación académica en post-entrenamiento: sirve como punto intermedio reproducible de una cadena SFT → DPO → GRPO para estudiar el efecto del DPO on-policy con β 0,05 frente a pares estándar de UltraFeedback; la configuración y los registros completos están en el repositorio del proyecto.
- Evaluación comparativa de técnicas de alineación: sus métricas intermedias (IFEval, GSM8K, tinyMMLU, BFCL, AlpacaEval WR) permiten aislar qué aporta el DPO respecto al SFT y qué degrada (tool calling) frente a qué mejora (preferencia alineada y conocimiento).
- Investigación sobre jueces LLM locales: el pipeline de etiquetado on-policy con Qwen3-30B-A3B en doble orden y acuerdo estricto es reutilizable para construir conjuntos de preferencia sin API de pago.
- Estudio de métodos de entrenamiento eficiente en hardware de consumo: permite replicar en un portátil Apple M5 Max (64 GB) un pipeline completo de SFT + DPO + GRPO con LoRA y MLX, útil para laboratorios con presupuesto cero.
- Generación de texto en inglés con preferencia estilística: al aumentar el win rate frente a la referencia (15,7 frente a 3,8 del SFT) a costa de respuestas un 35 % más largas en caracteres, puede usarse en prototipos de asistentes conversacionales en inglés donde la verbosidad no sea un problema.
- Base para etapas posteriores de RL verificable: al ser el estado intermedio del proyecto, sirve para contrastar cómo el GRPO posterior con recompensas binarias recupera IFEval (44,7) y GSM8K estricto (73,5) pero hunde aún más BFCL (19,1).
- Ablaciones y análisis de errores: el repositorio incluye registros de ejecuciones fallidas, barrido de β y comparativa on-policy frente a UltraFeedback, lo que permite usarlo como material docente para ingeniería de alineación.

## Benchmarks y rendimiento

Todos los modelos se evaluaron con el mismo arnés: mismos prompts, plantilla de chat de Qwen3 con razonamiento desactivado, decodificación greedy y límites de tokens idénticos.

| Modelo | IFEval prompt strict | GSM8K flexible / strict | tinyMMLU | BFCL AST | AlpacaEval WR* |
|---|---|---|---|---|---|
| Qwen3-1.7B-Base | 17,2 | 73,5 / 27,4 | 39 | 22,0 | 2,7 |
| + SFT | 37,2 | 68,7 / 51,1 | 51 | 69,2 | 3,8 |
| **+ DPO (on-policy, β 0,05) (este modelo)** | **33,6** | **69,8 / 51,7** | **56** | **46,9** | **15,7** |
| + GRPO | 44,7 | 73,2 / 73,5 | 54 | 19,1 | 14,8 |
| Qwen3-1.7B oficial (no pensante) | 67,7 | 79,9 / 77,3 | 46 | 85,2 | 46,0 |

\* AlpacaEval 2 con juez local Gemma-3-27B-it QAT 4-bit, comparación por pares frente a las respuestas de referencia de GPT-4 Turbo, media de ambos órdenes, sin control de longitud. No comparable con la tabla pública de AlpacaEval; solo válido entre filas de esta tabla. tinyMMLU tiene 100 ítems (±5 puntos aproximadamente). BFCL es el subconjunto AST no-live (1.000 ítems) puntuado con un analizador JSON permisivo; ninguno de los modelos entrenados usa el formato exacto `<tool_call>` (tasa de formato estricto válido del 0 %, frente al 98 % del modelo oficial).

## Requisitos de hardware

- VRAM estimada para inferencia: alrededor de 3,5 GB en FP16/BF16 (el repositorio ocupa 3,5 GB en safetensors); en cuantización de 8 bits, en torno a 1,8 GB; en 4 bits, aproximadamente 1 GB, más la caché KV para la ventana de contexto.
- GPU recomendadas: cualquier GPU con 4 GB o más de VRAM. Para despliegue serio, A100, H100 o L40S; para pruebas, RTX 4090, RTX 3090 o RTX 3060 de 12 GB.
- Cabe en GPU de consumo: sí. En RTX 3060/4060 Ti de 8 GB en FP16; en tarjetas de 4-6 GB con cuantización 4/8 bits.
- Opciones de despliegue: transformers, MLX (`mlx_lm.generate`), vLLM, TGI (text-generation-inference), llama.cpp, Ollama y LM Studio; también es compatible con endpoints (etiquetas endpoints_compatible en el Hub).
- Latencia y throughput estimados: no se han publicado mediciones de latencia o throughput en la información disponible. El entrenamiento del DPO requirió 31 GB de pico y 66 minutos en un M5 Max; la inferencia queda muy por debajo de esos requisitos.
- El modelo se entrenó y evaluó con razonamiento desactivado (`enable_thinking=False`, bloque think vacío); conviene mantener ese ajuste en producción para reproducir los resultados de la tabla.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | IFEval (strict) | GSM8K (flex / strict) | BFCL AST | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|---|
| Qwen3-1.7B-Base-SFT-DPO-OnPolicy (este) | 1,72 B | 32.768 (familia Qwen3, dato no confirmado) | 33,6 | 69,8 / 51,7 | 46,9 | Apache 2.0 | Hugging Face, MLX, transformers |
| Deham15/Qwen3-1.7B-Base-SFT-SmolTalk | 1,72 B | 32.768 (familia Qwen3) | 37,2 | 68,7 / 51,1 | 69,2 | Apache 2.0 | Hugging Face |
| Qwen3-1.7B oficial (no pensante) | 1,72 B | 32.768 (familia Qwen3) | 67,7 | 79,9 / 77,3 | 85,2 | Apache 2.0 | Hugging Face, vLLM, TGI, Ollama, llama.cpp |
| Tulu 3 8B (referencia del recetario) | 8 B | 8.192 | No disponible | No disponible | No disponible | Tulu 3 Community | Hugging Face |

Nota: el checkpoint GRPO posterior del mismo proyecto (no incluido en este repositorio) obtiene 44,7 en IFEval strict, 73,2 / 73,5 en GSM8K, 54 en tinyMMLU, 19,1 en BFCL y 14,8 de win rate. Las diferencias de escala entre el proyecto y Tülu 3 (1,72 B frente a 8 B) hacen que la comparación directa no sea válida; el propio autor advierte que el Qwen3-1.7B oficial supera en casi todos los benchmarks a todos los modelos afinados de la serie.

## Limitaciones y advertencias

- Regresión en tool calling: BFCL cae de 69,2 a 46,9 respecto al SFT. El modelo tiende a explicar cómo llamar a una función en lugar de hacerlo. No usarlo para function calling ni para pipelines de agentes.
- Formato de llamada a herramientas inválido: tasa de formato estricto válido del 0 % (el modelo oficial alcanza el 98 %). Envía ruido al parser si se intenta integrar directamente con APIs que esperan el bloque tool_call.
- Respuestas más largas: un 35 % más de caracteres que el SFT; el 16 % de las respuestas de IFEval alcanzan el límite de tokens.
- Riesgo de alucinación: al ser un modelo pequeño sin ajuste de seguridad más allá de lo que contienen SmolTalk y UltraFeedback, inventa hechos con facilidad.
- Sin ajuste de seguridad explícito: no se menciona RLHF de seguridad, filtrado de daños ni red teaming; no debe desplegarse en escenarios sensibles sin moderación externa.
- Idioma limitado al inglés: los únicos datos de entrenamiento y la única etiqueta de idioma del Hub indican inglés; no se garantiza calidad en castellano ni en otros idiomas.
- Sesgos conocidos: no se han documentado sesgos específicos, pero los datasets de origen (SmolTalk, UltraFeedback) heredan sus sesgos; el filtro de acuerdo entre jueces puede amplificar preferencias estilísticas del juez Qwen3-30B-A3B.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base Qwen3 y los datasets asociados pueden imponer sus propios términos; revisar antes de uso comercial.
- Razonamiento desactivado: los resultados publicados se obtuvieron con etiquetas think vacías; activar el modo pensamiento puede degradar la salida al no haberse optimizado el modelo en ese régimen.
- No es un sustituto del modelo oficial: el propio autor lo declara un proyecto de aprendizaje; usar Qwen3-1.7B oficial para producción salvo que se busque el estudio metodológico del post-entrenamiento.

## Enlaces

- Hugging Face: https://huggingface.co/Deham15/Qwen3-1.7B-Base-SFT-DPO-OnPolicy
- Repositorio del proyecto (configuraciones, registros, ablaciones y análisis de errores): https://github.com/deham-1505/posttrain-1.7b
- Modelo base (SFT): https://huggingface.co/Deham15/Qwen3-1.7B-Base-SFT-SmolTalk
- Dataset SmolTalk: https://huggingface.co/datasets/HuggingFaceTB/smoltalk
- Dataset UltraFeedback binarizado: https://huggingface.co/datasets/HuggingFaceH4/ultrafeedback_binarized
- Dataset GSM8K: https://huggingface.co/datasets/openai/gsm8k
- Dataset RLVR-IFeval: https://huggingface.co/datasets/allenai/RLVR-IFeval
- Modelo Qwen3-1.7B oficial (referencia): https://huggingface.co/Qwen/Qwen3-1.7B
- Repositorio MLX: https://github.com/ml-explore/mlx
