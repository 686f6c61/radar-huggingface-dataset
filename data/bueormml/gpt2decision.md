# BueormML/GPT2Decision

## Resumen

GPT-2Decision V2 (`Bi-ModernGPT2-Medium`) es un modelo de clasificación de texto de ~463,4 millones de parámetros desarrollado por BueormML, obtenido mediante la conversión de un GPT-2 medio modernizado (causal) en un encoder bidireccional de decisión en una sola pasada. Resuelve un problema concreto: unificar en un mismo backbone cuatro tareas de decisión que normalmente requieren modelos y cabezales separados (`choice`, `noul`, `score` y `locate`), eliminando la decodificación autorregresiva.

El modelo se entrenó sobre la división completa de `faizaltkl/decision-model-dataset` (unas 37,8k filas de 18 fuentes) y 10.000 muestras de `rajpurkar/squad`. Su relevancia actual radica en la combinación de latencia baja (mediana de 27,4 ms en una T4 en FP16) con calibración explícita (ECE de 0,0291 tras temperature scaling), lo que lo hace apto para filtros de seguridad, enrutamiento de intenciones y extracción de spans en producción.

El modelo está publicado en Hugging Face bajo licencia MIT, con pesos en safetensors y soporte declarado de inglés y español.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer bidireccional derivado de GPT-2 medio modernizado (24 capas, `n_embd=1024`, `n_head=16`, `head_dim=64`, RoPE con `theta=1.000.000`, RMSNorm, MLP SwiGLU/QuickGELU-GLU) con cabezales de decisión y de localización de spans |
| Parámetros totales | 463.417.348 (~463,4 M) según metadatos del Hub |
| Parámetros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No disponible explícitamente; la ventana heredada del backbone GPT-2 medio es de 1.024 tokens (no confirmado en la model card) |
| Tipos de cuantización | No disponible (pesos publicados en precisión de entrenamiento; no se documentan versiones GGUF, INT8 ni INT4) |
| Idiomas soportados | Inglés (`en`) y español (`es`) |
| Licencia | MIT |
| Formato de pesos | safetensors (tamaño del repositorio: 0,9 GB) |

## Arquitectura y entrenamiento

La conversión parte de `BueormML/gpt2-medium-modern-distilled` y sustituye la atención causal por atención bidireccional completa: se cambia `is_causal=True` por `is_causal=False` en la SDPA y se aplica una máscara booleana de padding `[B, 1, 1, T]` con right-padding, preservando posiciones RoPE contiguas (`0..L-1`). La model card indica que este flujo se verificó con tests unitarios tanto para la atención futuro-pasado como para la ausencia de fugas del padding. La cabeza LM se elimina por completo y se reemplaza por cuatro cabezales específicos:

- Pooling híbrido: 50 % masked mean pooling y 50 % atención aprendida, seguido de RMSNorm.
- Capa de comparación entre opciones: 1 `nn.TransformerEncoderLayer` (`d_model=1024`, `nhead=8`, `norm_first=True`) aplicada sobre las representaciones `[K, D]` de cada grupo de opciones antes de puntuar.
- Cabezal de decisión: RMSNorm -> Dropout -> Linear(1024, 512) -> GELU -> Dropout -> Linear(512, 1).
- Cabezal de localización: RMSNorm -> Dropout -> Linear(1024, 2) a nivel de token para predecir logits `(start, end)`.

El entrenamiento se ejecutó en 2 × NVIDIA T4 (Kaggle) con DDP de PyTorch, FP16 AMP con `GradScaler` y gradient checkpointing. Los datos son la partición completa `train` de `faizaltkl/decision-model-dataset` (~37,8k filas de 18 fuentes: `typed_decisions`, `ag_news`, `arc`, `arc_easy`, `banking77`, `boolq`, `clinc150`, `commonsense_qa`, `mmlu`, `mnli`, `prompt_injections`, `snli`, `sst5`, `wanli` y conjuntos `synth_*`) más 10.000 ejemplos de `rajpurkar/squad` para el cabezal `locate`. Se usó decaimiento de tasa de aprendizaje por capas (LLRD = 0,94, `lr_backbone_top=3.5e-5`, `lr_head=2.5e-4`), sobremuestreo de fuentes minoritarias (`prompt_injections` ×6, `synth_*` ×4, `typed_decisions` ×2), pérdidas híbridas (soft cross-entropy con `label_smoothing=0.03` para `choice`/`noul`; `+ 0.35 * SmoothL1(expected_score, gold_score)` para `score`; `0.5 * (CE_start + CE_end)` para `locate`) y temperature scaling posterior (`T = 1.1`) calibrado sobre validación. Se entrenaron 2 épocas.

## Capacidades

- Decisiones de opción múltiple (`choice`) con comparación directa entre opciones mediante self-attention entre candidatos antes de puntuar.
- Juicios binarios (`noul`, verdadero/falso) con probabilidades escaladas por temperatura, orientados a detección de inyección de prompts y comprobaciones de cumplimiento.
- Valoraciones ordinales (`score`, rango 0-4) con pérdida híbrida Soft-CE + Ordinal SmoothL1, que penaliza menos los errores vecinos.
- Extracción de spans (`locate`) devolviendo desplazamientos exactos de caracteres (`start`, `end`), subcadena literal (`text`) y probabilidad (`score`).
- Inferencia en una sola pasada sin decodificación autorregresiva.
- Calibración probabilística explícita (ECE de 0,0291 en 10 bins).
- Modelo entrenado y declarado para inglés y español.
- No se documenta soporte de tool calling, function calling, agentes multi-paso, visión, audio ni modo de razonamiento extendido.

## Casos de uso

- Detección de inyección de prompts: utilizar el modo `noul` como filtro previo a un LLM generativo para bloquear entradas maliciosas; la fuente `prompt_injections` alcanza un 95,7 % de precisión sobre evaluación no vista, lo que lo hace viable como primera barrera de baja latencia.
- Enrutamiento de intenciones en atención al cliente: aplicar el modo `choice` con análisis de sentimiento propio (por ejemplo, en retail o banca) para clasificar consultas; las pruebas arrojan un 92,5 % en `ag_news` y un 94,5 % en `banking77`.
- Moderación y cumplimiento de políticas: usar `score` para convertir un texto en una valoración ordinal 0-4 y aplicar umbrales configurables, calibrados con probabilidad fiable (ECE 0,029) para no depender de heurísticas.
- Extracción de campos en documentos: emplear `locate` para localizar respuestas exactas en textos legales, contratos o fichas de producto; en SQuAD val (n=500) obtiene EM 50,6 % y F1 62,4 % con una mediana de 24,8 ms en T4, útil como extractor de primer nivel cuando se necesita devolver offsets.
- Filtrado de calidad en pipelines de datos: marcar pares texto-etiqueta inconsistentes o afirmaciones falsas usando `noul` antes de entrenar otros modelos, con la ventaja de no requerir un LLM generativo para cada verificación.
- Sistemas de búsqueda y FAQ con reordenación: combinar `choice` sobre respuestas candidatas (top-k) para reordenar resultados sin coste de decodificación, dado que la capa de comparación entre opciones atiende directamente a las candidatas.
- Evaluación automática de clasificadores existentes en español/inglés: servir de referencia rápida para decidir entre varias etiquetas candidatas en tareas internas, siempre bajo evaluación propia dado que las puntuaciones en dominios como `commonsense_qa` (45,5 %) y `wanli` (44,5 %) son limitadas.

## Benchmarks y rendimiento

Resultados sobre la partición `eval` no contaminada de `faizaltkl/decision-model-dataset` (4.923 elementos no vistos) y 500 muestras de `rajpurkar/squad` val, ejecutados con el paquete `GPT2DecisionModel`. Para tareas con más de 5 clases (`banking77`, `clinc150`) cada consulta se evaluó con 5 opciones deterministas (gold + distractores).

| Métrica | Valor |
|---|---:|
| Precisión micro de decisión | 66,99 % |
| Precisión macro de decisión (18 fuentes) | 67,67 % |
| Precisión `choice` | 63,0 % |
| Precisión `noul` (sí/no) | 78,0 % |
| Precisión `score` (0-4) / MAE | 65,1 % / 0,4606 |
| ECE (10 bins, T=1,1) | 0,0291 |
| Latencia de decisión en T4 FP16 (mediana / media) | 27,4 ms / 32,2 ms |
| `locate` (SQuAD val, n=500) EM / F1 | 50,6 % / 62,4 % (mediana 24,8 ms) |

Desglose por fuente (evaluación no vista):

| Fuente | Tipo(s) | n | Precisión | Latencia mediana |
|---|---|---:|---:|---:|
| `prompt_injections` | noul | 116 | 95,7 % | 26,9 ms |
| `banking77` | choice | 200 | 94,5 % | 26,9 ms |
| `clinc150` | choice | 200 | 93,5 % | 27,0 ms |
| `ag_news` | choice | 200 | 92,5 % | 27,0 ms |
| `synth_customer_support` | choice, noul, score | 120 | 87,5 % | 26,4 ms |
| `synth_banking` | choice, noul, score | 115 | 85,2 % | 26,7 ms |
| `synth_it_hr` | choice, noul, score | 84 | 79,8 % | 26,8 ms |
| `synth_ecommerce` | choice, noul, score | 88 | 73,9 % | 26,5 ms |
| `typed_decisions` | choice, noul, score | 2000 | 70,0 % | 34,8 ms |
| `snli` | choice | 200 | 65,5 % | 26,8 ms |
| `boolq` | noul | 200 | 62,5 % | 26,6 ms |
| `mnli` | choice | 200 | 60,0 % | 26,5 ms |
| `sst5` | score | 200 | 55,0 % | 26,7 ms |
| `arc_easy` | choice | 200 | 51,0 % | 26,8 ms |
| `commonsense_qa` | choice | 200 | 45,5 % | 26,7 ms |
| `wanli` | choice | 200 | 44,5 % | 26,7 ms |

No se han publicado resultados de benchmarks comparativos con otros modelos (MMLU agregado, HumanEval, GSM8K, etc.) en la información disponible; solo se documentan las métricas propias del paquete.

## Requisitos de hardware

- VRAM estimada: no disponible en la model card. Por tamaño (~463,4 M parámetros en FP32, 0,9 GB de repositorio) se puede inferir que la inferencia en FP16 ronda 1-1,5 GB de VRAM y en FP32 en torno a 2-3 GB, aunque no es un dato oficial.
- GPU recomendadas: el entrenamiento usó 2 × NVIDIA T4; la evaluación informada se ejecutó en una NVIDIA T4 en FP16 con medianas de 27,4 ms por decisión y 24,8 ms por `locate`.
- Cabe en GPU de consumo: previsiblemente sí (tarjetas con 4 GB o más, como GTX 1650, RTX 3050 o RTX 4060), pero no está documentado explícitamente.
- Opciones de despliegue: la model card referencia la clase empaquetada `GPT2DecisionModel`; no se documentan integraciones probadas con vLLM, llama.cpp, Ollama ni TGI, y los pesos solo se publican en safetensors.
- Latencia y throughput: mediana de 27,4 ms y media de 32,2 ms por decisión en T4 FP16; 24,8 ms medianos para `locate`. No se publica throughput agregado en lotes.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento publicado | Licencia | Disponibilidad |
|---|---:|---|---|---|---|
| GPT-2Decision V2 | ~463 M | No disponible (heredado de GPT-2) | Precisión micro 66,99 %; ECE 0,0291; latencia 27,4 ms en T4 | MIT | Hugging Face (`BueormML/GPT2Decision`) |
| GPT-2 medio modernizado (`BueormML/gpt2-medium-modern-distilled`) | No disponible | No disponible | No disponible | No disponible | Hugging Face |
| DeBERTa-v3-base (referencia de clasificación encoder) | ~86 M base / ~304 M large, según variante (no verificado en esta información) | 512 tokens típicos | No disponible en la información proporcionada | MIT (según variante, no verificado) | Hugging Face |
| RoBERTa-base (referencia de clasificación encoder) | ~125 M (aproximado, no verificado aquí) | 512 tokens típicos | No disponible en la información proporcionada | MIT (según distribución original, no verificado) | Hugging Face |

No se han documentado comparativas formales con estos modelos en la información disponible; la tabla recoge solo características generales y deja explícitamente como no disponible aquello que no se ha verificado.

## Limitaciones y advertencias

- Precisión modesta en tareas de razonamiento y sentido común: 45,5 % en `commonsense_qa`, 44,5 % en `wanli` y 51,0 % en `arc_easy`. No debe usarse en preguntas abiertas de conocimiento.
- El desglose de `eval` está truncado en la información disponible (solo aparecen 16 fuentes en la tabla), por lo que la lista completa de fuentes evaluadas no se puede confirmar.
- La model card no documenta la longitud máxima de secuencia ni el comportamiento en entradas más largas que la ventana de GPT-2; conviene validarlo antes de producción.
- Solo hay información oficial sobre inglés y español; no se documentan otros idiomas.
- No se documentan sesgos concretos, pero el entrenamiento usa un dataset con fuentes heterogéneas y sintéticas que puede inducir sesgos de dominio.
- Riesgo de alucinación en el modo `locate`: cuando la respuesta no está en el texto, el cabezal de spans devolverá offsets probablemente erróneos; se requiere un umbral de confianza (la probabilidad `score` acompaña al span).
- La calibración (T = 1.1) se ajustó sobre validación y únicamente para los modos `choice`/`noul`/`score`; si se cambian los datos de entrada, la fiabilidad de las probabilidades puede degradarse.
- Licencia MIT: permite uso comercial, modificación y redistribución con atribución y aviso de licencia, sin garantías.
- Conviene ejecutar evaluación propia en el dominio objetivo: las métricas globales son 66,99 % y varían mucho entre fuentes (de 95,7 % a 44,5 %).
- No hay evidencia de cuantizaciones oficiales ni de integración con motores de servido estándar (vLLM, TGI, llama.cpp), por lo que el despliegue puede requerir código propio basado en `GPT2DecisionModel`.

## Enlaces

- Hugging Face: https://huggingface.co/BueormML/GPT2Decision
- Modelo base: https://huggingface.co/BueormML/gpt2-medium-modern-distilled
- Dataset de entrenamiento: https://huggingface.co/datasets/faizaltkl/decision-model-dataset
- Dataset de spans (SQuAD): https://huggingface.co/datasets/rajpurkar/squad
- Sitio del autor: https://bueorm.netlify.app
