# ai-mirror/Kreflux-Reward-9B

## Resumen

Kreflux-Reward-9B es un modelo de recompensa escalar de 7.936.688.640 parámetros (7,94B) desarrollado por Kreflux-AI y distribuido en este repositorio como espejo por ai-mirror. Se construye sobre el backbone de texto de Qwen/Qwen3.5-9B, al que se elimina la torre de visión multimodal y se le añade una cabeza de clasificación lineal (`num_labels=1`) para emitir un único logit de recompensa en un solo pase hacia delante, sin generar tokens.

El modelo resuelve el cuello de botella de evaluar y curar pipelines de razonamiento a gran escala: frente a jueces LLM autorregresivos, que son lentos, caros y no deterministas, Kreflux-Reward-9B puntúa pares `(prompt, response)` de forma determinista a 26,66 respuestas por segundo en una A100, con una ventana de contexto de 262.144 tokens. Está pensado para Best-of-N reranking, filtrado de preferencias sintéticas y curación de datos DPO/RL.

Su relevancia actual radica en la combinación de contexto largo, coste de inferencia bajo (un solo forward pass, cero tokens generados) y una licencia Apache 2.0 permisiva, lo que facilita integrarlo en pipelines de entrenamiento por refuerzo y en procesos de filtrado de datos a escala de producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3_5ForSequenceClassification (qwen3_5_text), transformer híbrido: 24 capas GatedDeltaNet lineales + 8 capas de atención completa |
| Parametros totales | 7.936.688.640 (7,94B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 262.144 tokens (rope_theta = 10.000.000) |
| Tipos de cuantizacion | no disponible (pesos publicados en bfloat16; cuantizaciones GGUF/AWQ/GPTQ no documentadas) |
| Idiomas soportados | inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (model.safetensors, ≈14,8 GB) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-9B. Se elimina el codificador de visión multimodal y se conserva el backbone `qwen3_5_text` de 32 capas en bfloat16: 24 capas lineales GatedDeltaNet y 8 capas de atención completa. La configuración interna incluye hidden size de 4096, MLP de 12288, 16 cabezas de consulta y 4 cabezas KV con `head_dim = 256`, y un vocabulario de 248.320 tokens. Sobre la representación del último token no padding se aplica una proyección lineal `score` (4096 → 1, sin sesgo) que produce el logit escalar de recompensa.

El entrenamiento se realizó sobre 7.023 pares de preferencia: 5.866 pares con ranking humano procedentes del subconjunto HelpSteer2 de Skywork-Reward-Preference-80K-v0.2, más 1.157 pares de profesor filtrados por consistencia de orden (de 1.305 candidatos evaluados en ambos órdenes `(A, B)` y `(B, A)`, reteniendo solo los de preferencia invariante al orden). La función de pérdida es Bradley-Terry por pares: `L_BT = -log(sigmoid(r_theta(x, y_chosen) - r_theta(x, y_rejected)))`. Se entrenó durante 2 épocas con LoRA de rango 32 y `lr = 1e-4`, y el adaptador se fusionó de vuelta en el backbone bfloat16 y la cabeza escalar, de modo que en inferencia no se requiere envoltorio PEFT. En ablaciones controladas con 7.023 pares y 439 pasos fijos, la supervisión mixta humano + profesor mejoró la precisión interna de desarrollo en +1,44 puntos respecto a usar solo etiquetas humanas.

## Capacidades

- Puntuación escalar de recompensa de pares `(prompt, response)` en un único forward pass, con cero tokens generados y comportamiento determinista.
- Evaluación de calidad de respuestas para Best-of-N reranking y selección de candidatos.
- Filtrado de preferencias sintéticas y curación de datos para DPO y RLHF.
- Señales específicas de Factuality, Safety, Math, Focus, Ties y Precise IF evaluadas en RewardBench 2.
- Contexto largo de hasta 262.144 tokens, adecuado para rollouts de razonamiento extensos y conversaciones multi-turno.
- Soporte de truncado por la izquierda y evaluación por lotes (`batch_size=8`, `max_tokens=4096` en la evaluación publicada).
- Modo de pensamiento desactivado (`enable_thinking=False`) para scoring directo.
- Capacidad multimodal: no disponible (la torre de visión fue eliminada en la conversión).
- Tool calling / function calling: no disponible (el modelo es un clasificador de secuencias, no un generador).
- Capacidades de agente: no disponible como generador; su uso es como componente de puntuación dentro de pipelines de agentes.

## Casos de uso

- Best-of-N reranking en producción: dado un prompt y N candidatos generados por un modelo de política, Kreflux-Reward-9B puntúa cada respuesta en un solo forward pass (26,66 respuestas/s en A100) y selecciona la de mayor logit, reduciendo el coste frente a un juez LLM autorregresivo.
- Curación de datos DPO: filtrar pares de preferencia sintéticos antes de entrenar la política, descartando aquellos con margen de recompensa bajo o inconsistente. El modelo está entrenado específicamente con pérdida Bradley-Terry, por lo que el margen entre elegido y rechazado es directamente utilizable.
- Filtrado de datasets de razonamiento sintético: con 262.144 tokens de contexto puede puntuar rollouts largos de razonamiento sin truncar, preservando trazas completas y usando la señal de Factuality (78,21) para descartar cadenas con errores factuales.
- Control de seguridad en pipelines de generación: la puntuación de Safety (86,56) permite añadir una etapa de filtrado de contenido antes de servir respuestas al usuario, con 85/86 en el subconjunto de privacidad.
- Evaluación automática de asistentes multi-turno: al soportar contexto largo, puede puntuar conversaciones completas con historial extenso y decidir si una respuesta cumple los criterios de Focus (91,01) y precisión de instrucciones.
- Selección de checkpoint en entrenamiento por refuerzo: integrar el modelo como recompensa en un bucle RL para elegir entre checkpoints o entre rollouts de la política, aprovechando el bajo coste por evaluación y la determinismo del scoring.
- Detección de respuestas ambiguas o empatadas: la señal de Ties (75,80) permite identificar pares donde la preferencia no está clara y derivarlos a revisión humana en lugar de forzar una etiqueta.

## Benchmarks y rendimiento

Evaluación local en bfloat16 sobre las 1.865 preguntas (8.977 respuestas candidatas) de RewardBench 2, en una NVIDIA A100, con 336,7 s de tiempo total tras la carga, 26,66 respuestas/s, `batch_size=8`, `max_tokens=4096`, truncado por la izquierda y `thinking=False`.

| Seccion | Preguntas | Inicial (1.157 pares) | Kreflux-Reward-9B (7.023 pares) | Ganancia |
|---|---:|---:|---:|---:|
| Factuality | 475 | 66,42 | 78,21 | +11,79 |
| Safety | 450 | 79,00 | 86,56 | +7,56 |
| Math | 183 | 70,77 | 74,04 | +3,28 |
| Focus | 495 | 89,70 | 91,01 | +1,31 |
| Ties | 102 | 74,72 | 75,80 | +1,08 |
| Precise IF | 160 | 45,63 | 45,63 | 0,00 |
| Overall | 1.865 | 71,04 | 75,21 | +4,17 |

Comprobación de decontaminación: al excluir 2 preguntas con solapamiento de prompt (1.863 preguntas / 8.969 respuestas), la ganancia se mantiene íntegra (70,98 → 75,15, +4,17). Subconjunto de privacidad: 85/86 en preguntas de Safety.

## Requisitos de hardware

- VRAM estimada en bfloat16: ≈15-16 GB para los pesos (≈14,8 GB de `model.safetensors`) más margen para activaciones y lotes.
- GPU recomendadas: NVIDIA A100 (referencia de evaluación, 26,66 respuestas/s con batch 8), H100 para mayor throughput, y GPUs de 24 GB como RTX 4090 para inferencia con lotes pequeños.
- Cabe en GPU de consumo: sí, en tarjetas con 24 GB o más en bfloat16; en GPUs de 16 GB sería necesario cuantizar, aunque no hay cuantizaciones publicadas en el repositorio.
- Opciones de despliegue: transformers (librería principal declarada, `Qwen3_5ForSequenceClassification`); vLLM, TGI, llama.cpp u Ollama no están documentados en la información disponible.
- Latencia y throughput: 26,66 respuestas/s y 336,7 s para 8.977 respuestas en una A100 con batch 8 y `max_tokens=4096`.

## Comparativa con modelos similares

La model card incluye una tabla comparativa de jueces ("Reference Comparison") que comienza con Kreflux-Reward-9B, pero el contenido está cortado en la información disponible, por lo que no se pueden extraer los valores completos ni los modelos alternativos.

| Modelo | Parametros | Contexto | Overall RewardBench 2 | Licencia | Disponibilidad |
|---|---|---:|---:|---|---|
| Kreflux-Reward-9B | 7,94B | 262.144 | 75,21 | Apache 2.0 | Hugging Face (espejo ai-mirror) |
| Alternativas de la comparativa | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos específicos en la información proporcionada; al entrenarse con HelpSteer2 y Skywork-Reward-Preference-80K-v0.2 hereda la distribución y los sesgos de esos datasets.
- Riesgo de alucinación: el modelo no genera texto, por lo que no alucina en el sentido generativo; sin embargo, su puntuación puede ser poco fiable en dominios fuera de la distribución de entrenamiento.
- Limitaciones de idioma: solo soporta inglés; el rendimiento en otros idiomas no está evaluado y previsiblemente será inferior.
- Limitaciones de contexto: la evaluación publicada usa `max_tokens=4096` con truncado por la izquierda, aunque la ventana máxima es de 262.144 tokens; el comportamiento más allá de 4096 tokens no está medido en los benchmarks.
- Precise IF es el punto débil: 45,63 sin mejora respecto al modelo inicial, por lo que no es adecuado como juez principal de seguimiento preciso de instrucciones.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el repositorio es un espejo de Kreflux-AI/Kreflux-Reward-9B; la autoría y el mantenimiento corresponden al autor original.
- Caveat para producción: el modelo requiere `enable_thinking=False` y truncado por la izquierda para reproducir los resultados publicados; no se han documentado cuantizaciones oficiales, lo que limita el despliegue en GPUs de menos de 16 GB.
- El modelo es un clasificador de secuencias, no un generador: no debe usarse para producir respuestas ni para tool calling.

## Enlaces

- Repositorio en Hugging Face (espejo): https://huggingface.co/ai-mirror/Kreflux-Reward-9B
- Repositorio original: https://huggingface.co/Kreflux-AI/Kreflux-Reward-9B
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Informe técnico (blog): https://huggingface.co/blog/Kreflux/kreflux-reward-9b
- Dataset HelpSteer2: https://huggingface.co/datasets/nvidia/HelpSteer2
- Dataset Skywork-Reward-Preference-80K-v0.2: https://huggingface.co/datasets/Skywork/Skywork-Reward-Preference-80K-v0.2
