# 96kevinli29/Qwen3-4B-SFT-Math-ru-10k

## Resumen

Qwen3-4B-SFT-Math-ru-10k es un ajuste fino de Qwen3-4B sobre 9.179 soluciones matematicas de cadena de pensamiento larga escritas en ruso, traducidas automaticamente desde las trazas en ingles del dataset OpenR1-Math-220k. Lo desarrolla el equipo de Hongyang Li (Sea-Fill Community) como checkpoint de control dentro del estudio "What Does Post-Training Change in Multilingual Reasoning?" (arXiv:2609.37104, aceptado en AAAI 2027).

El modelo no esta pensado como un asistente general de produccion, sino como un control experimental: responde a la pregunta de si entrenar en seis idiomas a la vez degrada el rendimiento frente a entrenar en uno solo. Para ello se publica junto a un modelo hermano multilingue (Qwen3-4B-Multilingual-Reasoning-SFT) y cinco controles adicionales por idioma (ingles, chino, espanol, frances, arabe).

Arquitectura transformer causal de Qwen3 con 4.411.424.256 parametros totales, ventana de contexto nativa de 32.768 tokens y licencia Apache 2.0. El checkpoint publicado corresponde a la epoca 1 de un entrenamiento configurado a 3 epocas, con ajuste fino de parametros completos via verl y FSDP sobre 4 x A100-40GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal (familia Qwen3), decoder-only |
| Parametros totales | 4.411.424.256 |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | 32.768 tokens (usada en entrenamiento; contexto nativo de Qwen3-4B) |
| Tipos de cuantizacion | no disponible (repo en safetensors bfloat16; sin GGUF publicado) |
| Idiomas soportados | Ruso (entrenamiento); evaluado en ruso e ingles |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (transformers) |

## Arquitectura y entrenamiento

El modelo parte de Qwen3-4B, un transformer causal denso con modo de razonamiento explicito activado por la plantilla de chat de Qwen3; la traza de razonamiento se emite entre etiquetas think. El ajuste fino es de parametros completos (full-parameter SFT), no LoRA, realizado con el trainer SFT de verl bajo FSDP en una unica maquina con 4 x A100-40GB (MeluXina, LuxProvide).

Los datos de entrenamiento son 9.179 trazas de solucion matematica en ruso derivadas por traduccion automatica de OpenR1-Math (originalmente en ingles). El objetivo es entropia cruzada a nivel de token sobre la respuesta completa, incluyendo el razonamiento. Hiperparametros: AdamW con lr 2e-5 y decaimiento coseno a 0,1x, warmup ratio 0,01, weight decay 0,1, batch de 4 trazas, contexto de hasta 32.768 tokens, precision bfloat16 y gradient clipping 1,0. Se configuraron 3 epocas y solo se libera la epoca 1. No se documenta RLHF ni DPO en este checkpoint.

## Capacidades

- Generacion de texto y razonamiento matematico de competicion con cadena de pensamiento larga (hasta 24.576 tokens de presupuesto en la evaluacion).
- Razonamiento en ruso como idioma principal de la traza visible, con capacidad de responder tambien en ingles.
- Modo de pensamiento activado mediante la plantilla de chat de Qwen3 (etiquetas think).
- Generacion muestreada multi-muestra (evaluado con 16 muestras por problema a temperatura 0,7).
- Soporte de tool calling y function calling: no disponible de forma especifica en la informacion proporcionada (heredado potencialmente de Qwen3-4B, sin verificar).
- Capacidades de agente y razonamiento multi-paso: no evaluadas en la informacion disponible.
- Cobertura multilingue amplia: no disponible; el modelo esta especializado en ruso y solo se evaluo en ruso e ingles.

## Casos de uso

- Investigacion sobre transferencia linguistica en post-entrenamiento: sirve como control exacto para medir el coste de entrenar en seis idiomas frente a uno solo, comparando los resultados J@1 y J@16 del paper sobre el mismo conjunto de 70 problemas.
- Reproduccion de experimentos de razonamiento multilingue: al estar publicados el dataset de evaluacion (Multilingual-Math-Reasoning-Eval), el codigo en GitHub y los hiperparametros, permite replicar el pipeline SFT con verl sobre hardware modesto (4 x A100-40GB).
- Generacion de trazas de razonamiento matematico en ruso para destilacion o aumento de datos: produce soluciones paso a paso en ruso que pueden filtrarse por correccion y reutilizarse para entrenar modelos menores.
- Evaluacion de calidad de traduccion automatica en dominios tecnicos: comparar el rendimiento del control ruso frente al control ingles sobre los mismos problemas cuantifica la perdida introducida por la traduccion de las trazas.
- Estudio de bucles de repeticion en decodificacion larga: el 27,9% de respuestas no terminadas en ruso lo convierte en un banco de pruebas para tecnicas de mitigacion (penalizacion de repeticion, presupuestos adaptativos, decodificacion especulativa).
- Base para ajuste adicional en matematicas en ruso: con licencia Apache 2.0 y pesos safetensors, puede partirse de este checkpoint para SFT o DPO especificos de un dominio educativo en ruso.

## Benchmarks y rendimiento

Evaluacion sobre 70 problemas de competicion (30 AIME-2026 + 40 AMC-2023) por idioma, 16 muestras por problema a temperatura 0,7 y presupuesto de 24.576 tokens. Una respuesta se considera "entregada" (J) si es correcta (C), esta en el idioma solicitado (L) y termina (T).

| Idioma | Correctas | En idioma | No terminadas | J@1 | J@16 | J@1 Qwen3-4B liberado | J@1 SFT multilingue |
|---|---|---|---|---|---|---|---|
| Ingles | 68,1% | 99,7% | 8,1% | 67,9% | 88,6% | 80,4% | 71,7% |
| Ruso | 61,4% | 99,7% | 27,9% | 59,1% | 84,3% | 69,1% | 61,2% |

El modelo solo se evaluo en ruso e ingles. El dato llamativo es la caida frente al Qwen3-4B original (80,4% a 67,9% en ingles y 69,1% a 59,1% en ruso en J@1), atribuible en parte al alto porcentaje de respuestas que no terminan dentro del presupuesto.

## Requisitos de hardware

- VRAM para inferencia en bfloat16: aproximadamente 8,8 GB de pesos mas overhead de activaciones y cache KV; con 24 GB es holgado, con 16 GB es ajustado para contextos largos.
- GPU recomendadas: A100-40GB u H100 para el contexto completo de 32.768 tokens y generaciones de hasta 24.576 tokens; RTX 4090 (24 GB) suficiente para contextos moderados.
- Cabe en GPU de consumo: si, en RTX 4090, RTX 3090 y previsiblemente en GPUs de 16 GB con cuantizacion (no se publican GGUF oficiales).
- Opciones de despliegue: transformers 4.x y 5.x (verificado por el autor), text-generation-inference (tag presente en el repo) y endpoints compatibles; vLLM, llama.cpp y Ollama no estan confirmados en la informacion disponible.
- Latencia y throughput: no disponibles. El coste practico es alto por la longitud de las trazas: el propio autor documenta un 27,9% de generaciones que no terminan en ruso dentro de 24.576 tokens.
- Entrenamiento: 4 x A100-40GB en un nodo con verl + FSDP para el SFT de parametros completos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | J@1 ruso | J@1 ingles | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Qwen3-4B-SFT-Math-ru-10k (este) | 4,41B | 32.768 | 59,1% | 67,9% | Apache 2.0 | Hugging Face |
| Qwen3-4B-Multilingual-Reasoning-SFT | no disponible (base Qwen3-4B) | no disponible | 61,2% | 71,7% | no disponible | Hugging Face |
| Qwen3-4B (base liberado) | 4,41B | 32.768 | 69,1% | 80,4% | Apache 2.0 | Hugging Face |
| Qwen3-4B-Math-SFT-English-10k (control ingles) | 4,41B | 32.768 | no evaluado | no disponible | Apache 2.0 | Hugging Face |

La comparativa relevante es interna al estudio: el control ruso queda por debajo del modelo multilingue y del base original en ambos idiomas, lo que sugiere que el SFT monoidioma sobre trazas traducidas no compensa la perdida de capacidades previas en este regimen de datos.

## Limitaciones y advertencias

- Checkpoint de control experimental: una semilla, un idioma, solo matematicas y datos de entrenamiento traducidos automaticamente, con posible ruido de traduccion en las trazas.
- Bucles de repeticion: el 27,9% de respuestas en ruso no terminan dentro del presupuesto de 24.576 tokens, lo que degrada el rendimiento efectivo y encarece la inferencia.
- Regresion frente al base: pierde entre 10 y 12 puntos de J@1 respecto a Qwen3-4B en ambos idiomas evaluados; no es recomendable como sustituto del modelo original para uso general.
- Cobertura linguistica limitada: solo se evaluo en ruso e ingles; el comportamiento en otros idiomas no esta caracterizado y el entrenamiento es exclusivamente en ruso.
- Riesgo de alucinacion en razonamiento matematico: al ser un modelo de 4B ajustado sobre trazas sinteticas, puede producir pasos plausibles pero incorrectos; requiere verificacion externa de resultados.
- El autor recomienda explicitamente usar el modelo multilingue para construir encima; este checkpoint esta pensado para analisis comparativo.
- Licencia Apache 2.0 permite uso comercial, pero no hay garantias de calidad para produccion ni datos de sesgos publicados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/96kevinli29/Qwen3-4B-SFT-Math-ru-10k
- Paper: https://arxiv.org/abs/2609.37104
- Pagina del proyecto: https://seafill.info/multilingual-reasoning/
- Codigo: https://github.com/96kevinli29/multilingual-reasoning-post-training
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B
- Modelo multilingue recomendado: https://huggingface.co/96kevinli29/Qwen3-4B-Multilingual-Reasoning-SFT
- Dataset de evaluacion: https://huggingface.co/datasets/96kevinli29/Multilingual-Math-Reasoning-Eval
- Dataset de entrenamiento: https://huggingface.co/datasets/open-r1/OpenR1-Math-220k
- Controles por idioma: https://huggingface.co/96kevinli29/Qwen3-4B-Math-SFT-English-10k, https://huggingface.co/96kevinli29/Qwen3-4B-Math-SFT-Chinese-10k, https://huggingface.co/96kevinli29/Qwen3-4B-Math-SFT-Spanish-10k, https://huggingface.co/96kevinli29/Qwen3-4B-Math-SFT-French-10k, https://huggingface.co/96kevinli29/Qwen3-4B-Math-SFT-Arabic-10k, https://huggingface.co/96kevinli29/Qwen3-4B-Math-SFT-English-43k
- Framework de entrenamiento: https://github.com/volcengine/verl
