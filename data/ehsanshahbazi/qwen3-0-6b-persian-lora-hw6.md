# EhsanShahbazi/qwen3-0.6b-persian-lora-hw6

## Resumen

`EhsanShahbazi/qwen3-0.6b-persian-lora-hw6` es un repositorio de adaptadores LoRA y QLoRA sobre el modelo base `Qwen/Qwen3-0.6B`, desarrollado por Ehsan Shahbazi en el contexto de la asignatura de Redes Neuronales Artificiales (HW6) de la Universidad Shahid Beheshti, con el profesor Dr. Kheradpisheh. El objetivo es adaptar un modelo de 0,6 mil millones de parámetros para seguir instrucciones en persa (farsi) manteniendo la capacidad en inglés.

El problema que aborda es el ajuste eficiente en parámetros de un modelo pequeño a un idioma de recursos medios, documentando de forma controlada las métricas de ablación, la evaluación y los artefactos diagnósticos. El adaptador principal LoRA en FP16 entrena 5,05 millones de parámetros (0,84 % del total) con un tamaño de 30,2 MB y reduce la entropía cruzada en el conjunto de test persa de 1,9891 (PPL 7,31) a 1,5205 (PPL 4,57).

Su relevancia actual es metodológica: además de publicar los adaptadores (LoRA principal, LoRA con menor LR, replay bilingüe y QLoRA 4-bit NF4), incluye métricas de calidad del dataset, análisis de fugas, evaluación a ciegas y evidencia de que las métricas automáticas pueden engañar (la decodificación greedy eleva la repetición de 4-gramas del 7,71 % al 20,30 %, mientras que el muestreo con `repetition_penalty=1.1` la reduce 10,3 veces hasta el 1,97 %).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA sobre transformer causal (Qwen3-0.6B); módulos objetivo `q_proj, k_proj, v_proj, o_proj, gate_proj, up_proj, down_proj` |
| Parametros totales | Base Qwen3-0.6B (aprox. 0,6B) + 5,05M entrenables en el adaptador principal LoRA r=8 (0,84 %) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (el filtrado del dataset limita a 512 tokens de Qwen3 con `enable_thinking=False`) |
| Tipos de cuantizacion | Adaptadores FP16 LoRA y QLoRA 4-bit NF4 con doble cuantizacion (bitsandbytes 0.51.0) |
| Idiomas soportados | Persa (fa) e ingles (en) |
| Licencia | No disponible |
| Formato de pesos | safetensors (adaptadores PEFT); repositorio de 0,1 GB |

## Arquitectura y entrenamiento

Se trata de un fine-tuning con adaptadores PEFT sobre `Qwen/Qwen3-0.6B`, un transformer causal de 0,6 mil millones de parámetros. El adaptador principal (`main_lora_r8_n2500`) usa r=8, alpha=16 y learning rate 2e-4 sobre 2.500 ejemplos persa en FP16. Se publican además tres variantes: `ext6_lr_5e5` (LR 5e-5, con menos repetición), `ext3_fa_replay_80_20` (replay bilingüe: 2.000 ejemplos FA y 500 EN procedentes de `fa_replay`) y `bonus_qlora_4bit_nf4_r8` (QLoRA 4-bit NF4 con cuantización doble). Todos usan la plantilla de chat no-thinking de Qwen3 (`enable_thinking=False`).

El entrenamiento se realizó en una Tesla T4 de 16 GB de Google Kaggle (SM 7.5, Tensor Cores FP16). El dataset fuente es `amiralifirouzi/Persian-SFT-102K` (84.612 filas en `fa`; 101.914 en `fa_replay` con 17.302 filas de replay en inglés). La auditoría halló que solo el 1,8 % (1.505 filas, Aya) son humanas, el 41,5 % son traducciones sintéticas, el 27,2 % sintéticas y el 29,5 % sin etiquetar; `quality_score` es nulo en las 84.612 filas. Se detectaron 395 filas marcadas en QC, 6.753 (7,98 %) prompts duplicados normalizados y 2.014 colisiones de `id`, por lo que la deduplicación y las aserciones de no fuga se aplicaron sobre `uid` y hash MD5 del prompt. El embudo de filtrado (≤512 tokens) descartó 395 filas QC, 3.106 con thinking=True, 216 con estructura inválida, 33.006 por longitud previa, 4.824 duplicadas y 1.911 por longitud/máscara exacta, dejando 41.154 conversaciones limpias divididas de forma determinista (semilla 42) antes del recorte: 300 val, 300 test y 40.554 en el pool de entrenamiento.

## Capacidades

- Generacion de texto en persa (farsi) e ingles con seguimiento de instrucciones basicas.
- Clasificacion y etiquetado de texto corto en persa (por ejemplo, analisis de sentimiento con etiquetas restringidas).
- Generacion con plantilla de chat de Qwen3 en modo no-thinking (`enable_thinking=False`).
- Control de repeticion mediante muestreo con `temperature=0.7`, `top_p=0.8`, `top_k=20` y `repetition_penalty=1.1`.
- Replay bilingüe (80 % persa / 20 % ingles) en la variante `ext3_fa_replay_80_20` para preservar la capacidad en ingles.
- Capacidad de tool calling y function calling: no disponible en la informacion proporcionada.
- Capacidades de agentes, razonamiento multi-paso, vision u audio: no disponibles en la informacion proporcionada.

## Casos de uso

- Clasificacion de sentimiento en persa para resenas de comercio electronico: el adaptador `main_lora_r8_n2500` fue entrenado y evaluado sobre prompts de etiquetado con salida restringida a tres etiquetas; es adecuado por su bajo coste (5,05M parametros entrenables) y porque los adaptadores funcionan sobre el base sin duplicar pesos.
- Reescritura y normalizacion de respuestas breves en persa dentro de un pipeline de atencion al cliente, usando el adaptador con LR mas bajo (`ext6_lr_5e5`) para reducir repeticiones en salidas cortas.
- Traduccion asistida EN-ES-FA de mensajes largos en aplicaciones de soporte: el replay bilingüe 80/20 minimiza la degradacion del ingles (entropia cruzada de test EN de 1,6764 a 1,5245, 1,4027 con replay) mientras se mantiene el rendimiento persa.
- Despliegue educativo de servidores de inferencia en hardware de gama media: el adaptador QLoRA 4-bit NF4 permite cargar el modelo base en 4 bits junto con el adaptador en una GPU de 16 GB como la Tesla T4.
- Evaluacion comparativa de metodologias LoRA frente a QLoRA: el repositorio incluye metricas de ablacion (`comparison_main_full.csv`, `master_summary.csv`, laminas en `figures/`) utiles para cursos y experimentos de investigacion.
- Generacion de datos sinteticos en persa para aumentar corpora de entrenamiento: se puede usar el modelo base y el adaptador para producir pares instruccion-respuesta y auditarlos con las muestras de evaluacion incluidas.
- Prototipado de asistentes bilingües de bajo coste en entornos educativos: con 30,2 MB de adaptador se puede distribuir con el base y servirlo con el script de inferencia de la model card.

## Benchmarks y rendimiento

| Metrica | Base Qwen3-0.6B | LoRA r=8 (principal) | LoRA r=16 |
|---|---|---|---|
| Entropia cruzada test persa (FA) | 1,9891 | 1,5205 | 1,4924 |
| Perplejidad test persa (FA) | 7,31 | 4,57 | no disponible |
| NLL test ingles (EN) | 1,6764 | 1,5245 (1,4027 con replay) | no disponible |
| Restriccion ingles cumplida | no disponible | 100 % | no disponible |
| Repeticion 4-gramas (greedy) | 7,71 % | 20,30 % | no disponible |
| Repeticion 4-gramas (muestreo con `repetition_penalty=1.1`) | 7,71 % (base) | 1,97 % (10,3x menos) | no disponible |

El repositorio incluye evaluacion humana a ciegas A/B (`blinded_eval_sheet.csv`) y 18 prompts sin truncar en `comparison_main_full.csv`. No se han publicado resultados de benchmarks estandar como MMLU, HumanEval o GSM8K en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el modelo base de 0,6B en FP16 ocupa alrededor de 1,2-1,5 GB (no disponible en la model card); el adaptador LoRA r=8 ocupa 30,2 MB. La variante QLoRA 4-bit reduce el base a menos de 1 GB.
- GPU recomendadas: Google Tesla T4 de 16 GB fue el hardware de entrenamiento del autor. Con la huella real cabe en cualquier GPU consumer actual (GTX 16xx, RTX 20xx/30xx/40xx); no se dan cifras oficiales de VRAM minima.
- Cabe en GPU consumer: si, dado que el base son 0,6B y el adaptador 30,2 MB; no se especifica el modelo concreto minimo.
- Opciones de despliegue: Transformers + PEFT `PeftModel.from_pretrained` (comando documentado en la model card); vLLM, llama.cpp, Ollama o TGI no se mencionan en la informacion disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Observaciones |
|---|---|---|---|---|---|
| EhsanShahbazi/qwen3-0.6b-persian-lora-hw6 (este) | Base 0,6B + 5,05M adaptador | no disponible | no disponible | safetensors (PEFT) | Adaptadores LoRA/QLoRA educativos en persa |
| Qwen/Qwen3-0.6B | 0,6B | no disponible | no disponible en la informacion disponible | safetensors | Modelo base sin adaptacion al persa |
| Otros modelos de la familia Qwen3 (Qwen3-1.7B, Qwen3-4B) | 1,7B / 4B | no disponible | no disponible en la informacion disponible | safetensors | No disponibles como datos verificados en esta ficha |
| Alternativas de fine-tuning persa sobre modelos pequenos | no disponible | no disponible | no disponible | no disponible | no disponible |

No hay benchmarks publicados de otros modelos comparables en la informacion proporcionada, por lo que no se puede establecer una comparativa de rendimiento con alternativas.

## Limitaciones y advertencias

- Es un experimento educativo sobre un modelo de 0,6B con 2.500 ejemplos de entrenamiento, en su mayoria sinteticos o traducidos; el propio autor advierte de que no supone una afirmacion de rendimiento persa general ni fiable factualmente.
- La decodificacion greedy genera bucles en modelos de 0,6B y eleva la repeticion de 4-gramas del 7,71 % al 20,30 %; se recomienda el muestreo con `repetition_penalty=1.1` en produccion.
- El dataset fuente solo contiene un 1,8 % de filas escritas por humanos y `quality_score` es nulo en las 84.612 filas, por lo que el adaptador hereda los sesgos y la calidad de datos sinteticos.
- El embudo de filtrado descarta 33.006 filas por longitud previa y 3.106 con thinking=True, lo que limita la cobertura a conversaciones cortas (≤512 tokens) y a modos no-thinking.
- Licencia no disponible: no hay autorizacion explicita de uso comercial en el repositorio.
- Capacidad en ingles preservada de forma parcial: sin replay bilingüe la NLL de test ingles pasa de 1,6764 a 1,5245, y solo la variante `ext3_fa_replay_80_20` baja a 1,4027.
- Contexto maximo no especificado mas alla del limite de 512 tokens aplicado al dataset.
- No se documentan resultados en benchmarks estandar (MMLU, HumanEval, GSM8K) ni evaluaciones de seguridad o sesgo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/EhsanShahbazi/qwen3-0.6b-persian-lora-hw6
- Modelo base: https://huggingface.co/Qwen/Qwen3-0.6B
- Dataset: https://huggingface.co/datasets/amiralifirouzi/Persian-SFT-102K
- Paper LoRA (arXiv 2106.09685): https://arxiv.org/abs/2106.09685
- Paper QLoRA (arXiv 2305.14314): https://arxiv.org/abs/2305.14314
