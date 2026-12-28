# MarxistLeninist/AGILLM-3-700M-Simplex25-Reasoning

## Resumen

AGILLM-3-700M-Simplex25-Reasoning (v3) es un modelo de lenguaje de 700 millones de parámetros derivado de ScAGI/AGILLM-3-v21-2x700M-MoE mediante LoRA fusionado y refinamiento iterativo tipo "looping" (Rattle Simplex-25). Lo publica el usuario MarxistLeninist bajo licencia Apache 2.0 y está orientado específicamente al razonamiento explícito con etiquetas think en inglés. El checkpoint base, `original-v21.pt`, consta de 699.438.688 parámetros y fue entrenado durante 5.000 pasos por el autor original ScAGI.

Su relevancia radica en demostrar escalado monotónico en tiempo de inferencia: repetir el bucle del refinador (K=1, 2, 3, 4 pasadas) mejora de forma consistente la precisión en un conjunto sintético de 180 problemas de razonamiento, pasando de 0/180 del modelo base a 35/180 (19,44%) con K=4, con una tasa de formato correcto de etiquetas think del 97-98%. El modelo se distribuye en formato safetensors FP16 en dos ficheros, junto con un adaptador LoRA compacto de 18,36 MB y los scripts de entrenamiento y evaluación.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer con bucle (looped-transformer), refinador Rattle Simplex-25 y cabecera autorregresiva; base MoE 2x700M según el modelo base |
| Parámetros totales | 699.438.688 (checkpoint base `original-v21.pt`) |
| Parámetros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantización | No disponible (pesos publicados en FP16) |
| Idiomas soportados | Inglés |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (dos shards FP16 + `model.safetensors.index.json`); adaptador LoRA en `.pt` (18,36 MB) |

## Arquitectura y entrenamiento

El modelo parte del checkpoint base `original-v21.pt` (699.438.688 parámetros, entrenado 5.000 pasos), sobre el que se aplican 16 LoRA de bloque, una LoRA en `ar.proj`, deltas para las etiquetas think y un refinador "Rattle Simplex-25" de bucle iterativo. Todos estos componentes se fusionan en el modelo safetensors final; además se publica el adaptador LoRA separado `adapter_reason700m_v3_mix25_simplex.pt` con el mismo esquema que la versión v2 del refinador.

El entrenamiento de la v3 consiste en una continuación de 540 s + 1200 s (1.439 pasos) sobre una GTX 1660 SUPER, partiendo de la v2 mix25_simplex. Se introdujo una política estricta de solapamiento cero de tuplas numéricas frente al conjunto de 180 elementos y frente a `fresh_60`, palabras de entrenamiento equilibradas de 3 a 11 letras y aritmética pequeña en el rango 0-15. La verificación de fusión exacta sobre 128.815 logits para K = 0, 1, 2, 4 reporta `max_abs_logit_diff = 1,79e-03` y `argmax_exact = 12/12`.

## Capacidades

- Razonamiento paso a paso explícito con etiquetas think, formateado correctamente en el 97-98% de los casos.
- Escalado en tiempo de inferencia mediante repetición del bucle del refinador (K=1 a K=4).
- Aritmética elemental verificada, por ejemplo 17 + 24 resuelto con descomposición en decenas y unidades.
- Generación de texto en inglés; la retención de prosa se midió en 62/256 con NLL 4,97 sobre StoryCloze.
- Evaluación de clasificación y comprensión en 12 benchmarks al estilo de GPT-1 (SST-2, MRPC, RTE, QQP, QNLI, STS-B, SciTail, RACE-m, entre otros) mediante LoRA rank-16.
- Conversación libre en inglés limitada (sonda `chat_12_probe` con 10/12 aciertos en prosa directa y CoT).
- No dispone de tool calling, capacidades de agente, visión ni audio documentadas.

## Casos de uso

- Aritmética elemental con traza: descomposición de sumas y operaciones pequeñas (0-15 y hasta dos dígitos) con explicación paso a paso intermedia en etiquetas think.
- Investigación sobre inferencia en bucle: experimentar con el número de pasadas K del refinador para estudiar el equilibrio entre precisión y coste de cómputo en modelos de 700M.
- Prototipado de razonadores de bajo coste: despliegue en hardware de gama media (GTX 1660 SUPER, GTX 1650) para validar pipelines de razonamiento y evaluación sin GPU de centro de datos.
- Benchmarking comparativo frente a GPT-1 (116,5M) en tareas como RTE, QQP, SciTail o SST-2, reutilizando los scripts y JSON de resultados publicados.
- Estudio de autoría y evaluación de LoRA fusionadas: los scripts `merge_and_export_v3.py` y `blend.py` permiten reproducir la fusión exacta y la evaluación de forma verificable.
- Docencia e investigación educativa sobre decodificación iterativa y su efecto medible sobre conjuntos sintéticos con protocolo de solapamiento cero.

## Benchmarks y rendimiento

Escalado de bucle v3 sobre un conjunto sintético de 180 problemas de razonamiento:

| Variante / Profundidad | Acierto (180) | Formato think correcto | audit.json directo (80) | fresh_60 CoT (60) |
|---|---|---|---|---|
| `original-v21.pt` (congelado) | 0/180 (0,0%) | 0,0% | 2/80 directo (0/80 CoT) | — |
| v1 Frozen `ar.proj` + Mix25-Simplex | 16/180 (8,9%) | 0,0% | 7/80 directo (0/80 CoT) | — |
| v2 LoRA Standard 1-Pass | 24/180 (13,3%) | 95,0% | 5/80 directo (2/80 CoT) | — |
| v2 LoRA + Mix25-Simplex | 25/180 (13,9%) | 96,1-98,9% | 6/80 directo (1/80 CoT) | — |
| v3 K=0 (base fusionado) | 0/180 (0,0%) | 3,9% | — | — |
| v3 K=1 | 28/180 (15,6%) | 98,3% | — | — |
| v3 K=2 | 31/180 (17,2%) | 97,2% | 5/80 directo, 10/80 CoT (92,5% wf) | 11/60 (100,0% wf) |
| v3 K=3 | 32/180 (17,8%) | 98,3% | — | — |
| v3 K=4 (extrapolado) | 35/180 (19,44%) | 97,8% | — | — |

Comparativa de 12 benchmarks GPT-1 con wall-clock equiparable (60-85 s, LoRA rank-16):

| Modelo | Escala | Macro | Diferencias a favor de Mix25-Simplex |
|---|---|---|---|
| openai-gpt | 116,5M (14 splits) | 63,96 vs 64,21 | RTE 61,37 vs 57,76; RACE-m +2,37; SST-2 +0,92; MRPC +0,42 |
| AGILLM-3 700M | 700M v21 (14 splits) | 48,00 vs 48,32 | QQP 61,34 vs 59,46; SciTail +1,51; QNLI +0,88; STS-B +0,63; RACE-m +0,21; MRPC 80,54 |

## Requisitos de hardware

- VRAM para inferencia FP16: aproximadamente 1,4 GB de pesos más estado de bucle; cuantizado a 8 bits rondaría los 0,7 GB y a 4 bits los 0,35 GB (cálculo orientativo, no publicado).
- GPU de referencia en el desarrollo: GTX 1660 SUPER (evaluación v3) y GTX 1650 (evaluación GPT-1).
- Cabe ampliamente en GPU de consumo: RTX 3060, RTX 4060, RTX 4090, incluso GTX 1660 SUPER/1650.
- Despliegue: el autor proporciona scripts Python (`reason700m_v3.py`, `merge_and_export_v3.py`, `blend.py`) y pesos safetensors; no hay referencias a vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput no publicados en detalle; los experimentos completos de la v3 (1.439 pasos) se completaron en 540 s + 1200 s sobre GTX 1660 SUPER.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| AGILLM-3-700M-Simplex25-Reasoning v3 | 699.438.688 (base) | no disponible | Apache 2.0 | Hugging Face (0 descargas) |
| ScAGI/AGILLM-3-v21-700M-Reasoning-v2 | 700M | no disponible | Apache 2.0 (modelo base) | Hugging Face |
| openai-gpt (GPT-1, Radford et al. 2018) | 116,5M | no disponible | no disponible | Checkpoint original |
| ScAGI/AGILLM-3-v21-2x700M-MoE | 2x700M MoE | no disponible | no disponible | Hugging Face |

## Limitaciones y advertencias

- Conocimiento abierto y chat libre limitados: `original-v21.pt` solo se entrenó 5.000 pasos; los fallos se concentran en trivia científica.
- Riesgo de alucinación elevado en conocimiento factual abierto, incluso con trazas de razonamiento correctas.
- La v3 es continuación de entrenamiento (540 s + 1200 s) desde la v2, no una comparación de presupuesto igualado.
- La auditoría independiente (#11402) detectó que 16/180 acertados en la v2 compartían tuplas numéricas con el entrenamiento y un sesgo de longitud 6 en palabras; la v3 corrige ambos.
- La evaluación de retención de prosa no es directamente comparable entre v2 y v3 (datasets distintos: StoryCloze vs párrafos sintéticos).
- Acierto absoluto bajo (19,44% a K=4 sobre 180 problemas sintéticos); el modelo no es apto para inferencia factual general ni para producción sin validación.
- Idioma único (inglés); no hay evaluación multilingüe.
- Sin soporte de herramientas, agentes ni modalidades adicionales.
- Los resultados de K=4 se presentan como extrapolados por el autor.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/MarxistLeninist/AGILLM-3-700M-Simplex25-Reasoning
- Demo interactiva de razonamiento: https://scagi.v6.army/reason-700m/
- Informe completo de 12 benchmarks GPT-1 y razonamiento: https://scagi.v6.army/training/gpt1-reasoning/
- Modelo base: https://huggingface.co/ScAGI/AGILLM-3-v21-2x700M-MoE
- Versión v2: https://huggingface.co/ScAGI/AGILLM-3-v21-700M-Reasoning-v2
