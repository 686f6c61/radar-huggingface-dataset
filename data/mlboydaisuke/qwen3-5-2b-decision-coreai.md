# mlboydaisuke/Qwen3.5-2B-Decision-CoreAI

## Resumen

Qwen3.5-2B-Decision-CoreAI es un modelo de decisión tipada de 2 mil millones de parámetros derivado de Qwen3.5-2B-Base y publicado por el usuario mlboydaisuke. No es un modelo generativo conversacional al uso: recibe un estado, una pregunta y un conjunto declarado de opciones, y devuelve una distribución de probabilidad sobre esas opciones. El origen es Jev-Style-Qwen3.5-2B-Decision, un ajuste LoRA fusionado sobre la base que además incorpora su temperatura de calibración dentro de la RMSNorm final.

La relevancia de esta ficha es doble. Por un lado, demuestra un patrón de uso poco habitual: convertir un LLM en una función de decisión calibrada, con una interfaz de texto estricta y una lectura de logits restringida a los identificadores de token de cada opción. Por otro, es uno de los primeros ejemplos públicos de exportación a Core AI, el runtime on-device de Apple que sustituye a Core ML en iOS 27 y macOS 27, mediante el formato `.aimodel` y la herramienta `coreai-torch`.

El checkpoint conserva únicamente la torre de texto de 24 capas (18 de atención lineal y 6 de atención completa), con un contexto de 4096 tokens, en un bundle LanguageBundle con S=1. El autor original reporta 82,3 % de acierto en cinco tareas de decisión y un ECE de 0,017 sobre 1500 ejemplos reservados; estas cifras son del autor del modelo fuente y no han sido re-medidas por esta conversión.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido: 24 capas, 18 de atención lineal y 6 de atención completa; cabeza LM con vocabulario atado |
| Parametros totales | 2B (heredados de Qwen3.5-2B-Base) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 4096 tokens |
| Tipos de cuantizacion | fp16 y int8hu (variantes publicadas en el bundle Core AI); el repositorio ocupa 6,8 GB |
| Idiomas soportados | en (inglés); el fixture incluye dos filas en español marcadas como evidence_only |
| Licencia | Apache-2.0 |
| Formato de pesos | bundle `.aimodel` de Core AI (LanguageBundle S=1); el modelo base está en MLX bf16 |
| Modelo base | chaoliangUNSW/Jev-Style-Qwen3.5-2B-Decision-MLX-bf16 (revisión 69a91b6) |
| Base original | Qwen/Qwen3.5-2B-Base |
| Fecha de creación | 2026-09-22 |
| Última actualización | 2026-11-15 |
| Descargas | 33 |
| Likes | 0 |

## Arquitectura y entrenamiento

La arquitectura subyacente es un transformer de Qwen3.5 con mezcla de atención lineal y atención completa: de las 24 capas, 18 usan atención lineal con convolución 1D de kernel 4 y 6 usan atención completa. El ajuste se realizó mediante una LoRA fusionada sobre Qwen3.5-2B-Base, y la temperatura de calibración se plegó directamente en los pesos de la RMSNorm final, de modo que la lectura debe hacerse con T = 1. La cabeza LM está atada al embedding de entrada, lo que permite calcular las puntuaciones de cada opción como `embed_tokens.weight[label_ids] @ last_hidden_state` tras la normalización final.

La conversión a Core AI no es un simple renombrado de claves. El conversor inverso (`mlx_to_hf_qwen3_5.py`) mapea `language_model.model.*` a `model.language_model.*`, transpone 18 tensores `linear_attn.conv1d.weight` de `[6144,4,1]` a `[6144,1,4]` y resta uno a 61 pesos de RMSNorm con escala directa (normas de entrada, post-atención, q/k y final), porque el grafo Torch congelado multiplica por `1 + weight`. Las 18 escalas `linear_attn.norm` ya usan la convención directa y no se tocan. Las transposiciones y offsets se calculan y almacenan en FP32 para evitar un segundo redondeo en BF16. No se documenta el volumen de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO.

## Capacidades

- Clasificación de decisión tipada: devuelve una distribución de probabilidad sobre 2 a 16 opciones (Choice) mediante softmax FP32 restringida a los logits de los tokens ` A`, ` B`, etc.
- Decisión booleana: variante Bool con opciones `["yes", "no"]` que devuelve p(yes).
- Puntuación ordinal: variante Score con 2 a 10 niveles que devuelve Σ i·p(i) indexado desde cero.
- Calibración de probabilidades: temperatura ya incorporada en los pesos, lectura a T = 1; el autor reporta ECE de 0,017.
- Interfaz de texto determinista: contrato de prompt fijo que termina en `Answer:`, codificado con `add_special_tokens=False` y sin plantilla de chat.
- Sin tool calling, sin capacidades de agente multi-paso y sin visión en el artefacto exportado (solo se exporta la torre de texto).
- Multilingüe limitado: etiquetado solo para inglés; el fixture contiene dos filas en español únicamente como evidencia.

## Casos de uso

- Enrutamiento de decisiones en aplicaciones iOS y macOS: el bundle Core AI se ejecuta en GPU o Neural Engine del dispositivo, lo que permite clasificar intenciones o elegir acciones sin enviar el estado a un servidor.
- Moderación y triaje binario: usar la variante Bool para decidir si un contenido requiere revisión humana, aprovechando la calibración para fijar umbrales con significado probabilístico.
- Encuestas y escalas tipo Likert: la variante Score convierte respuestas de texto libre en una puntuación ordinal esperada de 0 a N, útil para análisis agregado.
- Selección entre alternativas en asistentes: dado un estado de conversación y un conjunto finito de respuestas candidatas, elegir la más probable con una distribución explícita en lugar de generación libre.
- Clasificación de tickets de soporte: mapear cada incidencia a una de hasta 16 categorías declaradas y usar la probabilidad para derivar a cola automática o a revisión manual.
- Inferencia local con privacidad: al ejecutarse on-device con 2B parámetros y contexto de 4096 tokens, encaja en flujos donde el estado contiene datos sensibles que no deben salir del dispositivo.
- Evaluación de calibración en pipelines de investigación: servir como componente de referencia para comparar políticas de decisión con probabilidades bien calibradas frente a heurísticas.

## Benchmarks y rendimiento

El autor del modelo fuente reporta 82,3 % de acierto en cinco tareas de decisión y ECE de 0,017 sobre 1500 ejemplos reservados. La conversión no re-mide precisión ni calibración; solo verifica equivalencia numérica entre el original MLX y el artefacto convertido.

| Comprobación (58 filas) | Referencia fp16 | Envío int8hu |
|---|---:|---:|
| Argmax de opción = FP32 B | 58/58 | 58/58 |
| Acuerdo con margen B ≥ 0,02 | 57/57 | 57/57 |
| Máx. \|Δp\| frente a B | 0,005788386 | 0,007585824 |
| Media de medias por fila \|Δp\| frente a B | 0,000343644 | 0,0 |

Prueba de conversión inversa: el oráculo A (script `jev_style_mlx.py` del autor con mlx-lm 0.31.3 y MLX 0.32.2, BF16 en GPU de Mac) y el oráculo B (artefacto convertido en transformers 5.17.0, FP32 en CPU) coinciden en 58/58 elecciones, con máximo \|Δp\| de 0,011958122 y media de medias por fila de 0,001554969. No se han publicado resultados de MMLU, HumanEval ni GSM8K en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; con 2B parámetros, la inferencia en fp16 requiere aproximadamente 4 GB de pesos más overhead, y en int8 alrededor de 2 GB, aunque el repositorio ocupa 6,8 GB por incluir múltiples variantes.
- GPU recomendadas: el artefacto está pensado para Apple Silicon; las mediciones se hicieron en una M4 Max GPU con macOS 27.0 (26A428).
- Cabe en GPU de consumo: sí, por tamaño, pero el formato `.aimodel` requiere el runtime Core AI de iOS 27 o macOS 27, no CUDA.
- Opciones de despliegue: Core AI con `coreai-torch` y `coreai.llm.export`; el modelo fuente se ejecuta con mlx-lm 0.31.3 y MLX 0.32.2; el artefacto convertido se carga en transformers 5.17.0 con la clase nativa Qwen3.5 solo texto y cabeza atada.
- Latencia y throughput: no disponibles para este checkpoint concreto; como referencia del runtime, la model card cita Qwen3-8B 4-bit a 94 tok/s en GPU M4 Max y 90 tok/s en MLX bajo el mismo protocolo.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.5-2B-Decision-CoreAI | 2B | 4096 | Decisión tipada calibrada, bundle Core AI | Apache-2.0 | Hugging Face, 33 descargas |
| Jev-Style-Qwen3.5-2B-Decision-MLX-bf16 | 2B | no disponible | Decisión tipada calibrada, MLX bf16 | Apache-2.0 | Hugging Face (fuente) |
| Qwen3.5-2B-Base | 2B | no disponible | LLM generativo base | no disponible | Hugging Face |
| Qwen3-8B (referencia de runtime) | 8B | no disponible | LLM generativo, 4-bit en Core AI | no disponible | Usado solo como referencia de throughput |

No se dispone de datos de benchmarks comparables entre estas alternativas en la información proporcionada.

## Limitaciones y advertencias

- No es un modelo generativo: fuera del contrato de decisión (estado, pregunta y opciones) su comportamiento no está validado.
- El contrato de prompt es estricto: debe terminar en `Answer:`, codificarse sin tokens especiales ni plantilla de chat, y cada pregunta parte de estado fresco.
- El límite práctico del fixture es de 16 opciones para Choice y 10 niveles para Score, aunque la fuente permita hasta 26 letras.
- El contexto está limitado a 4096 tokens; los estados del fixture ocupan entre 30 y 500 tokens y hay dos prompts de 1743 y 1742 tokens.
- Idioma: etiquetado solo para inglés; el soporte de español no está validado más allá de dos filas de evidencia.
- Las cifras de 82,3 % de acierto y ECE 0,017 son mediciones del autor del modelo fuente, no replicadas por esta conversión.
- La licencia Apache-2.0 permite uso comercial, pero el despliegue depende del runtime Core AI de Apple y de sus requisitos de plataforma.
- Riesgo de alucinación y sesgos: no documentados en la información disponible; al restringir la salida a opciones declaradas, el margen de error se traslada a la calibración de las probabilidades, no al texto generado.
- El artefacto solo incluye la torre de texto; no hay visión ni otras modalidades en este bundle.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mlboydaisuke/Qwen3.5-2B-Decision-CoreAI
- Modelo fuente: https://huggingface.co/chaoliangUNSW/Jev-Style-Qwen3.5-2B-Decision-MLX-bf16/tree/69a91b6778df7d11b9e13e0f7d4c6a5aa6ad1bc5
- Model card fijada del autor: https://huggingface.co/chaoliangUNSW/Jev-Style-Qwen3.5-2B-Decision-MLX-bf16/blob/69a91b6778df7d11b9e13e0f7d4c6a5aa6ad1bc5/README.md
- Fixture de evaluación: https://github.com/john-rocky/coreai-model-zoo/blob/main/models/qwen3.5-2b-decision/fixtures-qwen3.5-2b-decision.json
- Conversor inverso MLX a HF: https://github.com/john-rocky/coreai-model-zoo/blob/main/conversion/mlx_to_hf_qwen3_5.py
- Exportador Core AI: https://github.com/john-rocky/coreai-model-zoo/blob/main/conversion/export_qwen3_5_decision_mlx_decode_pipelined.py
- Benchmark Apple Silicon LLM: https://github.com/john-rocky/apple-silicon-llm-bench
