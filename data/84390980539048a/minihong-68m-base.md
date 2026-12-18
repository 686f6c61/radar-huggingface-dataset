# 84390980539048a/miniHong-68M-Base

## Resumen

miniHong-68M-Base es un modelo de lenguaje autoregresivo en chino, entrenado desde cero por el usuario 84390980539048a sobre un corpus de 1.500 millones de tokens en chino. Con 68,4 millones de parámetros físicos, su propuesta principal es obtener una profundidad efectiva de 28 capas mediante un backbone de transformer en bucle (looped transformer): un preludio de 2 capas, un núcleo de 6 capas repetido 4 veces y una coda de 2 capas.

El modelo integra varias innovaciones orientadas a maximizar la eficiencia en un presupuesto de parámetros muy reducido: LoRA por bucle de rango 8, un módulo de memoria condicional basado en tablas hash de 2-gramas y 3-gramas (Engram), residuales de doble flujo estocástico (mHC), atención entre bucles (Loop-AttnRes), predicción multi-token de 2 tokens (MTP) con salida temprana adaptativa, y el optimizador NorMuon con decaimiento WSD.

Se publica únicamente como modelo base preentrenado (sin ajuste por instrucciones), bajo licencia MIT, con pesos en formato safetensors. Es relevante para investigación en arquitecturas eficientes de transformers en bucle y como punto de partida para ajuste fino en tareas en chino con recursos muy limitados.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer autoregresivo en bucle (looped transformer) con GQA, QK-Norm, Sandwich RMSNorm, MLP ReLU², Engram y mHC |
| Parámetros totales | 68.409.037 (68,4M) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | No disponible (pesos publicados en safetensors; no se documentan cuantizaciones oficiales) |
| Idiomas soportados | Chino (zh) |
| Licencia | MIT |
| Formato de pesos | safetensors (PyTorch) |

## Arquitectura y entrenamiento

La arquitectura se organiza en 28 capas efectivas: Prelude (2 capas) + Core (6 capas) × 4 bucles + Coda (2 capas). Cada bucle dispone de su propio adaptador LoRA de rango 8 con escalado residual 1/√R, lo que evita el conflicto de compartición de pesos entre iteraciones. La embedding del vocabulario (32.768 tokens × 256) se factoriza a dimensión 640 y se comparte estrictamente entre entrada y salida, de modo que más del 85 % de los parámetros efectivos corresponden a cómputo.

El módulo Engram implementa memoria condicional mediante tablas hash deterministas de 2-gramas y 3-gramas (32.768 entradas) con compuerta contextual y convolución causal corta, ofreciendo consultas O(1) de combinaciones de palabras en chino. Los residuales mHC de doble flujo usan Sinkhorn-Knopp para mantener matrices dobles estocásticas, combinados con Loop-AttnRes (agregación de atención entre bucles, residual de valores V1 y conexión de salto x₀) para estabilizar el flujo de gradiente en profundidad. La atención usa GQA con 10 cabezas de consulta y 2 de clave/valor, QK-Norm y compuerta de salida por cabeza G1; el MLP emplea ReLU².

El entrenamiento se realizó sobre 1.499.987.968 tokens en chino (1,275B en fase estable + 225M en fase de decaimiento de alta densidad) con el optimizador NorMuon (actualización ortogonal Newton-Schulz con normalización por filas de neurona) y calendario WSD, en aproximadamente 24 horas sobre 2× T4 de Kaggle. El autor reporta una eficiencia de tokens superior a 2× frente a AdamW con un Llama estándar. Se añade predicción MTP de 2 tokens (t+1 y t+2) y una compuerta de salida temprana Ouro con Stick-Breaking adaptativo.

## Capacidades

- Generación de texto autoregresiva en chino (modelo base, sin ajuste por instrucciones).
- Modelado de lenguaje y cálculo de verosimilitud para evaluación y scoring de texto chino.
- Razonamiento de sentido común y conocimiento básico en chino (evaluado en C-Eval, CLUE-CHID y CLUE-C3).
- Compresión de texto y estimación de perplejidad (BPB) en corpus chinos.
- Salida temprana adaptativa mediante la compuerta Ouro (potencial de inferencia con menor cómputo).
- Predicción multi-token (MTP) para planificación a más largo plazo durante el preentrenamiento.
- No dispone de tool calling, function calling, capacidades de agente, visión, audio ni modo de razonamiento explícito documentados.
- Capacidad multilingüe: no disponible fuera del chino.

## Casos de uso

- Punto de partida para ajuste fino en chino: al ser un modelo base con licencia MIT, se puede ajustar con SFT o DPO para tareas concretas (clasificación, resumen, extracción) con un coste de cómputo muy bajo.
- Evaluación de arquitecturas en bucle: sirve como referencia reproducible para investigar transformers en bucle, LoRA por iteración y residuales mHC frente a arquitecturas estándar de igual presupuesto de parámetros.
- Scoring y filtrado de corpus chinos: el modelo puede calcular verosimilitudes por token para filtrar o puntuar datos de entrenamiento en pipelines de curación de datasets.
- Modelado de lenguaje en dispositivos con recursos limitados: con 68M de parámetros y pesos en safetensors de ~0,3 GB, es viable en CPU o GPU de gama baja para tareas de generación corta o scoring.
- Base para destilación: puede actuar como alumno o como referencia en experimentos de destilación de modelos chinos de mayor tamaño.
- Investigación educativa y reproducción: el entrenamiento completo cabe en 2× T4 en unas 24 horas, lo que lo hace adecuado para reproducir experimentos de preentrenamiento a pequeña escala.
- Benchmarking de tokenizadores y métricas BPB: su vocabulario de 32.768 tokens y la evaluación en BPB normalizada por bytes lo convierten en una referencia útil para comparar tokenizadores en chino.

## Benchmarks y rendimiento

Ablación iso-paramétrica (20M tokens en chino, mismo seed y batch):

| Modelo | Parámetros | Optimizador | Prosa BPB ↓ | Prosa PPL ↓ | QA BPB ↓ | QA PPL ↓ |
|---|---:|---|---:|---:|---:|---:|
| BaselineLlamaV3 (11 capas, SwiGLU) | 69,65M | AdamW | 2,0756 | 1483,4 | 2,2309 | 811,9 |
| miniHong-68M-Base | 68,41M | NorMuon | 1,8037 | 569,8 | 1,9342 | 333,1 |

Métricas finales tras 1,50B tokens (conjuntos de validación congelados):

| Conjunto | BPB | NLL | PPL |
|---|---:|---:|---:|
| val_prose (3M tokens) | 0,9435 | 3,3191 | 27,64 |
| val_qa (1,5M tokens) | 0,8652 | 2,5980 | 13,44 |

Comparativa en 18 modelos (26M–494M), BPB normalizado por bytes UTF-8 y C-Eval 15 materias (208 preguntas, 4 opciones):

| Modelo | Parámetros | C-Eval BPB ↓ | Prosa BPB ↓ | QA BPB ↓ | C-Eval 15科 ↑ |
|---|---:|---:|---:|---:|---:|
| Qwen2.5-0.5B (referencia, 18T) | 494,0M | 1,0087 | 0,6972 | 0,6902 | 37,50 % |
| miniHong-68M-Base (1,5B) | 68,4M | 1,3264 | 0,8097 | 0,7987 | 28,37 % |
| UER-GPT2-Chinese-102M | 102,1M | 1,5185 | 0,9166 | 1,0296 | 23,56 % |
| UER-GPT2-Distil-60M | 59,5M | 1,5787 | 0,9766 | 1,1055 | 21,15 % |
| MiniMind2-104M (SFT) | 104,0M | 1,6231 | 0,8416 | 1,6434 | 25,96 % |
| Wenzhong-GPT2-110M | 124,5M | 1,6836 | 1,0092 | 1,1298 | 27,88 % |
| MiniMind3-64M (SFT) | 63,9M | 1,7685 | 0,9412 | 1,2265 | 29,81 % |
| MiniMind3-MoE-200M (SFT) | 198,4M | 1,8333 | 0,9401 | 1,2779 | 25,96 % |
| MiniMind2-Small-26M (SFT) | 25,8M | 1,8809 | 0,9624 | 1,8545 | 30,77 % |
| SmolLM2-360M (inglés) | 361,8M | 1,8951 | 1,2211 | 1,2466 | 26,44 % |
| SmolLM2-135M (inglés) | 134,5M | 2,0178 | 1,3199 | 1,3420 | 20,19 % |
| Pythia-70M-Deduped (inglés) | 70,4M | 2,7313 | 1,9611 | 1,8655 | 24,04 % |
| CKIP-GPT2-Chinese-102M (tradicional) | 102,1M | 4,2229 | 3,9572 | 3,6743 | 17,31 % |

Benchmarks públicos en chino (misma metodología, causal estricto):

| Modelo | Parámetros | Wiki-ZH BPB ↓ | CLUE-CHID ↑ | CLUE-C3 ↑ | C-Eval 52科 ↑ |
|---|---:|---:|---:|---:|---:|
| miniHong-68M-Base | 68,4M | 1,5758 | 40,83 % | 38,67 % | 29,65 % |
| MiniMind3-64M (SFT) | 63,9M | 2,2425 | 22,08 % | 39,00 % | 27,24 % |
| MiniMind2-104M (SFT) | 104,0M | 3,1363 | 32,08 % | 39,67 % | 26,92 % |
| UER-GPT2-Chinese-102M | 102,1M | 1,2600 | 57,08 % | 42,67 % | 27,56 % |
| Qwen2.5-0.5B (referencia) | 494,0M | 1,1267 | 63,75 % | 50,67 % | 36,86 % |

## Requisitos de hardware

- VRAM estimada para inferencia: los pesos en safetensors ocupan ~0,3 GB en FP32; en BF16/FP16 serían ~137 MB y en cuantización de 8 bits ~68 MB. La VRAM efectiva depende del tamaño de lote y de la longitud de contexto, no documentada.
- GPU recomendadas: cualquier GPU con al menos 1 GB de VRAM; el modelo cabe holgadamente en RTX 3060, RTX 4060, RTX 4090, A100, H100, T4, etc.
- Cabe en GPU de consumo: sí, en prácticamente cualquier GPU consumer moderna e incluso en CPU (inferencia lenta).
- Opciones de despliegue: no se documentan integraciones oficiales con vLLM, llama.cpp, Ollama o TGI. Al ser un transformer con arquitectura personalizada (bucle, Engram, mHC), el despliegue requeriría cargar los pesos en PyTorch con el código del autor.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento (C-Eval 15科) | Licencia | Disponibilidad |
|---|---:|---|---:|---|---|
| miniHong-68M-Base | 68,4M | No disponible | 28,37 % | MIT | Hugging Face |
| UER-GPT2-Chinese-102M | 102,1M | GPT-2 estándar (1024 típico) | 23,56 % | No disponible en la información | Hugging Face |
| MiniMind3-64M (SFT) | 63,9M | No disponible | 29,81 % | No disponible en la información | Hugging Face |
| Wenzhong-GPT2-110M | 124,5M | GPT-2 estándar (1024 típico) | 27,88 % | No disponible en la información | Hugging Face |
| Qwen2.5-0.5B | 494,0M | 32.768 típico | 37,50 % | Apache 2.0 (referencia) | Hugging Face |

miniHong-68M-Base destaca en BPB de texto chino frente a modelos de tamaño similar o superior (UER-GPT2-Chinese-102M, MiniMind2-104M, Wenzhong-GPT2-110M), con la salvedad de que varios de los modelos comparados son versiones SFT, lo que penaliza su BPB en texto general. En precisión de C-Eval 15 materias, MiniMind3-64M (SFT) queda ligeramente por encima, mientras que en C-Eval 52 materias miniHong supera a MiniMind3-64M y MiniMind2-104M.

## Limitaciones y advertencias

- Es un modelo base sin ajuste por instrucciones: no sigue instrucciones de forma fiable ni mantiene conversaciones; requiere SFT o ajuste adicional para uso interactivo.
- Solo soporta chino; no hay capacidades multilingües documentadas.
- La longitud de contexto no está especificada en la información disponible, lo que impide garantizar su comportamiento en contextos largos.
- Riesgo de alucinación elevado por el tamaño reducido (68M) y por el volumen de entrenamiento (1,5B tokens, muy por debajo de los modelos de referencia).
- Sesgos: no se documentan análisis específicos de sesgos; al entrenarse solo en chino, puede reflejar sesgos culturales y lingüísticos del corpus.
- Licencia MIT: permite uso comercial y modificación, pero el autor no ofrece garantías ni soporte.
- El despliegue requiere el código de la arquitectura personalizada (bucle, Engram, mHC, LoRA por bucle); no hay soporte documentado en frameworks estándar como vLLM, llama.cpp u Ollama.
- Las métricas de benchmarking proceden del propio autor; no hay validación independiente publicada.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que la comunidad de usuarios es inexistente y no hay evidencia externa de robustez en producción.

## Enlaces

- Hugging Face: https://huggingface.co/84390980539048a/miniHong-68M-Base
- Resultados de ablación: eval_results/ablation_20m_iso_param.json (en el repositorio)
- Resultados de benchmarking entre pares: eval_results/peer_bench_report.json (en el repositorio)
- Resultados de benchmarks públicos: eval_results/auth_bench_report.json (en el repositorio)
- Script de benchmarking entre pares: scripts/bench_peer_models.py (en el repositorio)
- Script de benchmarks públicos: scripts/bench_authoritative.py (en el repositorio)
