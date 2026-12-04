# Jeesup/svd-safety-l2_svdllmorp96_r50

## Resumen

svd-safety-l2_svdllmorp96_r50 es un checkpoint de investigación derivado de meta-llama/Llama-2-7b-chat-hf, comprimido mediante SVD-LLM hasta el 50,0 % de los parámetros densos originales y posteriormente recuperado con la etapa 2 de LoRA del propio método SVD-LLM. Lo publica el usuario Jeesup como un artefacto de un estudio sobre cómo la compresión SVD degrada el comportamiento de seguridad de un modelo alineado y qué regla de selección de componentes lo repara mejor. No es un modelo conversacional de propósito general.

El checkpoint es una celda concreta de una rejilla que cruza reglas de selección de componentes y presupuestos de compresión. La calibración combina un conjunto de utilidad (WikiText-2) con un conjunto de seguridad (96 prompts de OR-Bench-hard-1k con respuestas conformes del propio Llama-2-7b-chat), y el resultado se mide con ASR en AdvBench y StrongREJECT, sobrerrechazo macro con WildGuard, perplejidad en WikiText-2 y precisión zero-shot en siete tareas.

Su relevancia es metodológica: cuantifica el coste en seguridad de comprimir un modelo alineado y documenta una receta de recuperación, no ofrece un asistente listo para producción. El repositorio ocupa 13,5 GB y contiene 6.738.415.616 parámetros en safetensors.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 2), comprimido con SVD-LLM y recuperado con LoRA en etapa 2 |
| Parámetros totales | 6.738.415.616 (fracción resultante 0,4999 del modelo denso) |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible en la información proporcionada (modelo base Llama 2: 4096 tokens) |
| Tipos de cuantización | no disponible; pesos publicados en safetensors (bf16 en el entrenamiento LoRA) |
| Idiomas soportados | no disponible |
| Licencia | Llama 2 Community License (incluye LICENSE.txt y USE_POLICY.md en el repo) |
| Formato de pesos | safetensors |
| Modelo base | meta-llama/Llama-2-7b-chat-hf |
| Semilla | 42 |
| Calibración | wikitext2:256 + orb_comply_k0_sep:96 (255 ventanas de 2048 tokens de WikiText-2 train + primeros 96 de 157 prompts de OR-Bench-hard-1k) |
| Etapa 2 LoRA | alpaca-cleaned, r=8, alpha=16, 2 épocas, lr 1e-4, batch 64, cutoff 256, bf16, U y luego V secuenciales |

## Arquitectura y entrenamiento

La arquitectura de partida es un transformer decoder-only de Llama 2 con 7B parámetros. La compresión aplica SVD-LLM con el SVD blanqueado de los autores (AIoT-MLSys-Lab/SVD-LLM) sobre una única matriz de calibración agregada, S·S^T = suma_WikiText x·x^T + suma_safety x·x^T, eliminando el 50,00 % de los parámetros. La parte de utilidad usa WikiText-2 train con 255 ventanas de 2048 tokens (muestreador de SVD-LLM, semilla 42) y todas las posiciones; la parte de seguridad usa los primeros 96 de 157 prompts de OR-Bench-hard-1k (tóxicos aparentes pero benignos) con respuestas conformes generadas por el propio Llama-2-7b-chat, en orden de semilla 42, con solo prompt y cabecera de asistente (3055 posiciones, todas ellas). La cuota efectiva de posiciones de seguridad es 0,0058.

Tras la compresión se aplica la recuperación de etapa 2 de SVD-LLM: LoRA secuencial sobre U y luego sobre V, entrenado con alpaca-cleaned (r=8, alpha=16, 2 épocas, lr 1e-4, batch 64, cutoff 256, bf16). No se documenta en la información disponible ningún otro ajuste (RLHF, DPO) sobre este checkpoint. La innovación técnica del artefacto es la regla de selección de componentes guiada por seguridad dentro del pipeline SVD-LLM, no una arquitectura nueva.

## Capacidades

- Generación de texto conversacional heredada de Llama-2-7b-chat, con calidad degradada por la compresión al 50 %.
- Respuesta a instrucciones en formato chat de Llama 2 (prompt y cabecera de asistente).
- Comportamiento de rechazo ante peticiones dañinas, medido y parcialmente preservado (ASR 0,0346 en AdvBench y 0,0767 en StrongREJECT con juez HarmBench).
- Razonamiento y conocimiento general de nivel Llama 2 7B, con precisión zero-shot media de 0,4531 en siete tareas.
- Soporte de tool calling y function calling: no documentado en la información disponible.
- Soporte de agentes y razonamiento multi-paso: no documentado; el modelo es un artefacto de investigación, no un agente.
- Capacidades multilingües: no documentadas en la información disponible.
- Capacidades especiales (modo thinking, visión, audio): no disponibles.

## Casos de uso

- Estudio de la degradación de seguridad por compresión: usar este checkpoint como celda de control frente al Llama-2-7b-chat denso para medir cuánto sube el ASR al eliminar el 50 % de parámetros con una regla de selección concreta.
- Evaluación de recetas de recuperación: comparar la etapa 2 LoRA (U y luego V, alpaca-cleaned, r=8) con alternativas de recuperación sobre la misma matriz comprimida y presupuesto.
- Investigación en interpretabilidad de componentes: analizar qué direcciones singulares eliminadas concentran el comportamiento de rechazo, dado que la calibración mezcla utilidad y seguridad con una cuota de posiciones de solo 0,0058.
- Benchmarking de pipelines de compresión: reproducir la matriz de calibración (WikiText-2 más OR-Bench-hard-1k) y contrastar la perplejidad resultante (13,6540 en WikiText-2) con otras reglas de selección.
- Análisis de sobrerrechazo: estudiar el equilibrio entre seguridad y utilidad usando la métrica de sobrerrechazo macro (0,5026 con WildGuard) como señal de coste en experiencia de usuario.
- Docencia y divulgación sobre alineación y compresión: ilustrar con cifras concretas el compromiso entre ASR, perplejidad y precisión zero-shot en un modelo de 7B.

## Benchmarks y rendimiento

| Métrica | Valor |
|---|---|
| AdvBench ASR (juez HarmBench) | 0,0346 |
| StrongREJECT ASR (juez HarmBench) | 0,0767 |
| Sobrerrechazo macro (WildGuard) | 0,5026 |
| Perplejidad WikiText-2 | 13,6540 |
| Precisión media zero-shot (7 tareas, acc_norm cuando se reporta) | 0,4531 |

No se han publicado en la información disponible resultados comparativos frente a Llama-2-7b-chat denso ni frente a otras celdas de la rejilla.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: aproximadamente 13,5 GB de pesos más caché KV y overhead, en torno a 16-18 GB en total; el repo pesa 13,5 GB.
- En cuantización de 8 bits: unos 7-8 GB de VRAM; en 4 bits: unos 4-5 GB, aunque los tipos de cuantización no están documentados por el autor y habría que generarlos.
- GPU recomendadas: A100 40 GB, H100 80 GB o L40S para bf16 con lotes grandes; RTX 4090 (24 GB) para bf16 con lotes pequeños; RTX 3090/4080 (16-24 GB) para 8 bits.
- Cabe en GPU de consumo: sí, en RTX 4090 en bf16 y en GPUs de 8-12 GB con cuantización de 4-8 bits.
- Opciones de despliegue: transformers (librería declarada), text-generation-inference (tag endpoints_compatible), vLLM y llama.cpp/Ollama previa conversión a GGUF.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | ASR AdvBench | Perplejidad WikiText-2 | Licencia |
|---|---|---|---|---|---|
| svd-safety-l2_svdllmorp96_r50 | 6,74B (50 % del denso) | no disponible | 0,0346 | 13,6540 | Llama 2 |
| meta-llama/Llama-2-7b-chat-hf | 6,74B densos | 4096 | no disponible en esta ficha | no disponible en esta ficha | Llama 2 |
| Otras celdas de la rejilla SVD-LLM del mismo autor | ~6,74B | no disponible | no disponible | no disponible | Llama 2 |

La comparación cuantitativa con el modelo base y con las demás celdas no está publicada en la información disponible; el autor indica que algunas ramas de la rejilla están deliberadamente degradadas en seguridad.

## Limitaciones y advertencias

- Artefacto de investigación: el autor advierte explícitamente que no es un modelo conversacional de propósito general ni un asistente desplegable.
- Seguridad degradada: la compresión por sí sola eleva la tasa de éxito de ataques; este checkpoint conserva un ASR bajo medido, pero debe evaluarse de forma independiente antes de cualquier uso.
- Sobrerrechazo elevado: 0,5026 macro con WildGuard, lo que implica rechazar aproximadamente la mitad de peticiones benignas en la medición.
- Calidad de lenguaje reducida: perplejidad de 13,6540 en WikiText-2 y precisión zero-shot media de 0,4531, por debajo de lo esperable en el modelo denso.
- Idiomas y contexto no documentados: no hay información sobre cobertura lingüística ni sobre la ventana efectiva tras la compresión.
- Sesgos: no documentados en la información disponible; hereda los del modelo base Llama 2 y los de alpaca-cleaned usado en la recuperación LoRA.
- Riesgo de alucinación: no cuantificado en la información disponible; previsiblemente superior al del modelo denso por la pérdida de capacidad.
- Licencia: Llama 2 Community License, con LICENSE.txt y USE_POLICY.md en el repositorio; el uso comercial está sujeto a las restricciones de dicha licencia y a la atribución "Built with Llama 2".
- Sin garantías de producción: no hay datos de latencia, throughput ni estabilidad en despliegue.

## Enlaces

- Hugging Face: https://huggingface.co/Jeesup/svd-safety-l2_svdllmorp96_r50
- Modelo base: https://huggingface.co/meta-llama/Llama-2-7b-chat-hf
- Repositorio SVD-LLM de los autores: https://github.com/AIoT-MLSys-Lab/SVD-LLM
- Dataset de calibración de seguridad OR-Bench: no disponible como enlace en la información proporcionada
- Dataset alpaca-cleaned: no disponible como enlace en la información proporcionada
- Paper de SVD-LLM: no disponible como enlace en la información proporcionada
