# 84390980539048a/miniHong-68M-v3-Base

## Resumen

miniHong-68M-v3-Base es un modelo de lenguaje autoregresivo de 68,4 millones de parámetros entrenado desde cero sobre 1.500 millones de tokens de corpus en chino. Lo publica el usuario 84390980539048a en Hugging Face bajo licencia MIT, como pesos de preentrenamiento puro (base model) sin ajuste por instrucciones. Su propuesta principal es exprimir la capacidad de un modelo de escala ~70M mediante una arquitectura de transformer con núcleo en bucle (looped transformer): 6 bloques repetidos 4 veces, más preludio y coda, para un total de 28 capas efectivas con solo 68M de parámetros físicos.

El modelo integra varias innovaciones técnicas orientadas a modelos pequeños: LoRA por bucle (rank 8), un módulo de memoria condicional denominado Engram basado en tablas hash deterministas de 2-gram y 3-gram, conexiones residuales de doble flujo estocástico (mHC), agregación de atención entre bucles (Loop-AttnRes), predicción multi-token (2-Token MTP) y el optimizador NorMuon con decaimiento WSD. El autor reporta mejoras de más de 2× en eficiencia de tokens frente a AdamW con una Llama estándar en condiciones de igualdad de parámetros.

Es relevante ahora porque demuestra que es viable entrenar un modelo de lenguaje en chino de calidad competitiva para su tamaño con hardware de consumo: el entrenamiento completo de 1,5B tokens se realizó en aproximadamente 24 horas en dos T4 gratuitas de Kaggle, y el repositorio ocupa solo 0,3 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer autoregresivo con nucleo en bucle (looped transformer): Prelude (2 capas) + Core (6 capas) × 4 bucles + Coda (2 capas) = 28 capas efectivas |
| Parametros totales | 68.408.993 (~68,4M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | Chino (zh) |
| Licencia | MIT |
| Formato de pesos | safetensors (PyTorch) |

Detalles adicionales de arquitectura: vocabulario de 32.768 tokens con embeddings factorizados compartidos (32.768 × 256 → 640), GQA con 10 cabezas de consulta y 2 de clave/valor, QK-Norm, headwise output gate, Sandwich RMSNorm y MLP ReLU².

## Arquitectura y entrenamiento

El modelo emplea un backbone de transformer con núcleo en bucle: un preludio de 2 capas, un núcleo de 6 capas que se ejecuta 4 veces con adaptadores LoRA independientes por bucle (rank 8) y escalado residual 1/√R, y una coda de 2 capas. Esto produce 28 capas efectivas con 68M de parámetros físicos. La memoria condicional Engram añade tablas hash deterministas de 32.768 entradas para 2-gram y 3-gram con compuerta contextual y convolución causal corta, proporcionando recuperación O(1) de colocaciones chinas estáticas mientras el núcleo se reserva para razonamiento. Las conexiones residuales mHC de doble flujo Sinkhorn-Knopp y Loop-AttnRes estabilizan el flujo de gradiente en profundidad efectiva, con conexión de salto x₀ y residuo de valores V1.

El entrenamiento cubre 1.499.987.968 tokens de corpus en chino, divididos en 1.275B en fase estable y 225M en fase de decaimiento de alta densidad, con optimizador NorMuon (actualización ortogonal Newton-Schulz con normalización por filas de neurona) y esquema WSD (Warmup-Stable-Decay). Se añade predicción multi-token de 2 tokens (t+1 y t+2) y una cabeza de salida temprana Ouro con stick-breaking adaptativo. No se menciona RLHF ni DPO: es un modelo base sin ajuste por preferencias. En ablación con 20M tokens, mismo seed y batch, el autor reporta BPB de 1,8037 en prosa frente a 2,0756 de una Llama estándar de 69,65M con AdamW, y PPL de 569,8 frente a 1483,4.

## Capacidades

- Generación de texto autoregresiva en chino (modelo base, sin ajuste de instrucciones).
- Modelado de lenguaje y puntuación de probabilidad condicional (útil para evaluación de perplejidad y BPB).
- Predicción multi-token (t+1 y t+2) entrenada de forma conjunta.
- Salida temprana adaptativa mediante la cabeza Ouro (permite truncar el cálculo en inferencia).
- Memoria de colocaciones chinas de 2-gram y 3-gram vía módulo Engram.
- No dispone de soporte documentado de tool calling, function calling, agentes, visión, audio ni modo de razonamiento explícito.
- Capacidad multilingüe limitada al chino; no se reporta rendimiento en otros idiomas.

## Casos de uso

- Modelado de lenguaje y evaluación de perplejidad en chino: el modelo sirve como referencia ligera para calcular BPB o PPL sobre corpus chinos en pipelines de investigación, con la ventaja de caber en cualquier GPU de consumo.
- Fine-tuning para tareas downstream en chino: al ser un base model con licencia MIT, es adecuado como punto de partida para ajuste supervisado en clasificación de texto, análisis de sentimiento o extracción de información con presupuestos de cómputo reducidos.
- Autocompletado y generación de texto en aplicaciones embebidas: con 68M de parámetros y 0,3 GB de pesos, puede desplegarse en dispositivos con recursos limitados para sugerencias de escritura en chino.
- Prototipado rápido de arquitecturas: la combinación de looped transformer, Engram y NorMuon lo convierte en una base reproducible para experimentos de investigación sobre eficiencia de parámetros en modelos pequeños.
- Puntuación de candidatos en sistemas de recuperación: su capacidad de calcular verosimilitud sobre texto chino permite reordenar resultados de búsqueda o generar propuestas en pipelines de generación aumentada por recuperación.
- Investigación educativa y de ablación: el autor publica scripts de evaluación y datos de ablación que permiten reproducir comparativas con modelos de 26M a 494M en condiciones controladas.

## Benchmarks y rendimiento

Resultados reportados por el autor en la model card (evaluación con texto UTF-8 original, BPB normalizado por bytes y C-Eval):

| Modelo | Parametros | C-Eval 15科 BPB ↓ | C-Eval 15科 4-opcion ↑ | Wiki-ZH BPB ↓ | CLUE-CHID ↑ | CLUE-C3 ↑ | C-Eval 52科 ↑ |
|---|---:|---:|---:|---:|---:|---:|---:|
| Qwen2.5-0.5B (referencia) | 494,0M | 1,0087 | 37,50% | 1,1267 | 63,75% | 50,67% | 36,86% |
| miniHong-68M-Base | 68,4M | 1,3264 | 28,37% | 1,5758 | 40,83% | 38,67% | 29,65% |
| UER-GPT2-Chinese-102M | 102,1M | 1,5185 | 23,56% | 1,2600 | 57,08% | 42,67% | 27,56% |
| MiniMind3-64M (SFT) | 63,9M | 1,7685 | 29,81% | 2,2425 | 22,08% | 39,00% | 27,24% |
| MiniMind2-104M (SFT) | 104,0M | 1,6231 | 25,96% | 3,1363 | 32,08% | 39,67% | 26,92% |
| Wenzhong-GPT2-110M | 124,5M | 1,6836 | 27,88% | no disponible | no disponible | no disponible | no disponible |

Métricas finales de preentrenamiento en conjuntos de validación congelados: val_prose BPB 0,9435 (PPL 27,64) y val_qa BPB 0,8652 (PPL 13,44). En la ablación de 20M tokens frente a BaselineLlamaV3 (69,65M, AdamW), miniHong obtiene BPB 1,8037 frente a 2,0756 en prosa y 1,9342 frente a 2,2309 en QA.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,3 GB en fp32 para los pesos (68,4M parámetros); en fp16/bf16 ronda 0,14 GB y en cuantización de 8 bits o 4 bits por debajo de 0,1 GB, más el coste de activaciones y buffers de contexto.
- GPU recomendadas: cualquier GPU moderna es suficiente; el autor entrenó el modelo completo en 2× NVIDIA T4 (Kaggle) en unas 24 horas.
- Cabe en GPU de consumo: sí, en cualquier tarjeta con al menos 1-2 GB de VRAM libre (GTX 1650, RTX 3060, RTX 4090, etc.).
- Opciones de despliegue: PyTorch nativo (pesos safetensors); no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI, y al no haber versión GGUF publicada habría que convertirla.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | C-Eval 15科 BPB ↓ | Wiki-ZH BPB ↓ | Licencia | Disponibilidad |
|---|---:|---|---:|---:|---|---|
| miniHong-68M-Base | 68,4M | no disponible | 1,3264 | 1,5758 | MIT | Hugging Face |
| MiniMind3-64M | 63,9M | no disponible | 1,7685 | 2,2425 | no disponible en la informacion | Hugging Face |
| UER-GPT2-Chinese-102M | 102,1M | no disponible | 1,5185 | 1,2600 | no disponible en la informacion | Hugging Face |
| Qwen2.5-0.5B | 494,0M | no disponible | 1,0087 | 1,1267 | no disponible en la informacion | Hugging Face |

Frente a MiniMind3-64M, de tamaño casi idéntico, miniHong obtiene mejor BPB en C-Eval y Wiki-ZH según los datos del autor. Frente a UER-GPT2-Chinese-102M, de mayor tamaño, miniHong mejora en C-Eval 15科 pero queda por detrás en Wiki-ZH y en CLUE-CHID. Qwen2.5-0.5B, con 7× más parámetros y 18T tokens de entrenamiento, marca el techo de referencia.

## Limitaciones y advertencias

- Es un modelo base sin ajuste por instrucciones: no responde de forma fiable a prompts conversacionales ni sigue instrucciones sin fine-tuning previo.
- Entrenado exclusivamente en chino; el rendimiento en castellano u otros idiomas no está evaluado y previsiblemente será muy bajo.
- Con 68M de parámetros y 1,5B tokens de entrenamiento, la capacidad de razonamiento, conocimiento factual y generación de código es muy limitada; el riesgo de alucinación en preguntas abiertas es alto.
- La longitud de contexto no está documentada en la información disponible, lo que impide planificar usos con ventanas largas.
- No hay datos publicados sobre sesgos; al entrenarse con corpus web chino es esperable sesgo de dominio y de representación.
- La licencia MIT permite uso comercial y modificación, pero el modelo se distribuye sin garantías y sin evaluación independiente de terceros.
- Los benchmarks proceden del propio autor con scripts publicados; no se han encontrado evaluaciones externas independientes.
- No hay versión cuantizada (GGUF) ni integraciones de servidor documentadas, lo que añade trabajo de conversión para despliegues en producción.

## Enlaces

- Hugging Face: https://huggingface.co/84390980539048a/miniHong-68M-v3-Base
- Script de ablación (referenciado en la model card): eval_results/ablation_20m_iso_param.json
- Script de benchmark entre modelos: scripts/bench_peer_models.py
- Datos de benchmark entre modelos: eval_results/peer_bench_report.json
- Script de benchmark en benchmarks públicos: scripts/bench_authoritative.py
- Datos de benchmark en benchmarks públicos: eval_results/auth_bench_report.json
