# 96kevinli29/Qwen3-4B-Math-SFT-English-10k

## Resumen

Qwen3-4B-Math-SFT-English-10k es un ajuste fino supervisado (SFT) de Qwen3-4B, publicado por el usuario 96kevinli29, que actúa como checkpoint de control en una investigación sobre razonamiento multilingüe. El modelo parte de Qwen/Qwen3-4B y se entrena con 9.800 trazas de razonamiento matemático en inglés extraídas de OpenR1-Math-220k, con el objetivo de aislar el efecto del idioma de los datos de entrenamiento sobre la capacidad de razonar en el idioma solicitado por el usuario.

El problema que aborda es concreto: los modelos de razonamiento abiertos tienden a resolver problemas planteados en español, francés o árabe pero a razonar internamente en inglés, lo que impide al usuario verificar los pasos intermedios. Este checkpoint sirve como referencia experimental para comparar con una variante entrenada en seis idiomas y con el Qwen3-4B original.

Es relevante por su carácter de control reproducible: documenta hiperparámetros completos, hardware (4 × A100-40GB en MeluXina) y una evaluación propia con 70 problemas de competición por idioma. No está pensado como modelo de producción, sino como evidencia empírica dentro de un artículo aceptado en AAAI 2027.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only causal (Qwen3), con modo de razonamiento activable |
| Parametros totales | 4.411.424.256 (4,4 B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la model card; el entrenamiento usa hasta 32.768 tokens y la evaluación 24.576 tokens de presupuesto de generación |
| Tipos de cuantizacion | no disponible (pesos en bfloat16; compatible con cuantización estándar de transformers, no documentada por el autor) |
| Idiomas soportados | en (inglés); multilingüe heredado del modelo base, pero el ajuste es solo en inglés |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only causal de la familia Qwen3, con 4,4 mil millones de parámetros y plantilla de chat que activa el modo de razonamiento (las trazas aparecen entre etiquetas think). El ajuste es de parámetros completos (full-parameter) mediante el entrenador SFT de verl con FSDP, en bfloat16, sobre 9.800 soluciones largas de cadena de pensamiento en inglés del dataset OpenR1-Math-220k.

Los hiperparámetros documentados son: objetivo de entropía cruzada a nivel de token sobre la respuesta completa (incluido el razonamiento), optimizador AdamW con lr 2e-5 y decaimiento coseno hasta 0,1×, warmup del 1 %, weight decay 0,1, batch de 4 trazas con contexto de hasta 32.768 tokens, 3 épocas configuradas (se publica la época 1), gradient clipping de 1,0 y entrenamiento en 4 × A100-40GB en un nodo MeluXina (LuxProvide). No se documenta RLHF ni DPO; es SFT puro.

## Capacidades

- Generación de texto y razonamiento matemático de competición (AIME, AMC) con cadenas de pensamiento largas.
- Modo de razonamiento activable mediante la plantilla de chat de Qwen3; la traza queda visible entre etiquetas think.
- Razonamiento en inglés de forma consistente: el 100 % de las respuestas evaluadas en inglés se entregaron en ese idioma.
- Comprensión de problemas planteados en otros idiomas (chino, español, francés, árabe, ruso), aunque la traza visible permanece en inglés.
- Generación con muestreo (temperatura 0,7 documentada) y presupuestos de hasta 24.576 tokens nuevos.
- Compatibilidad con text-generation-inference y endpoints compatibles, según los tags del repositorio.
- No se documenta soporte de tool calling, function calling, agentes, visión ni audio.

## Casos de uso

- Investigación sobre razonamiento multilingüe: sirve como control inglés para medir cuánto del deterioro de precisión observado en el SFT multilingüe se debe a la mezcla de idiomas y no al ajuste en sí.
- Reproducción de experimentos académicos: los hiperparámetros, el hardware y el dataset están documentados, lo que permite repetir el entrenamiento y verificar las cifras publicadas.
- Evaluación comparativa de checkpoints: con la misma batería de 70 problemas y 16 muestras por problema, se puede contrastar contra Qwen3-4B original y contra la variante multilingüe.
- Estudio de la brecha entre precisión y entrega: útil para analizar por qué un modelo acierta la respuesta (66,7 % en español) pero no la entrega en el idioma solicitado (0,0 %).
- Generación de trazas de razonamiento matemático en inglés para destilación o construcción de datasets: el modelo produce cadenas largas y verificables en inglés sobre problemas de competición.
- Docencia y análisis de errores en inglés: al exponer el razonamiento paso a paso, permite revisar dónde falla el modelo en problemas de AIME y AMC.
- Base para posteriores ajustes en inglés: punto de partida para experimentos de SFT o preferencias centrados en matemáticas en inglés.

## Benchmarks y rendimiento

Resultados sobre 70 problemas de competición por idioma (30 de AIME-2026 y 40 de AMC-2023), 16 muestras por problema, temperatura 0,7 y presupuesto de 24.576 tokens. J@1 mide respuestas entregadas (correctas, en el idioma solicitado y terminadas); J@16 es la métrica de 16 muestras.

| Idioma | Correcto | En idioma | Sin terminar | J@1 | J@16 | J@1 Qwen3-4B original | J@1 SFT multilingüe |
|---|---|---|---|---|---|---|---|
| Inglés | 71,3 % | 100,0 % | 4,2 % | 71,3 % | 90,0 % | 80,4 % | 71,7 % |
| Chino | 61,0 % | 99,9 % | 11,6 % | 60,7 % | 84,3 % | 73,8 % | 57,3 % |
| Español | 66,7 % | 0,0 % | 3,5 % | 0,0 % | 0,0 % | 0,1 % | 64,6 % |
| Francés | 67,8 % | 0,0 % | 2,8 % | 0,0 % | 0,0 % | 0,0 % | 64,6 % |
| Árabe | 67,4 % | 0,0 % | 2,1 % | 0,0 % | 0,0 % | 0,0 % | 53,6 % |
| Ruso | 55,2 % | 99,3 % | 23,3 % | 54,0 % | 78,6 % | 69,1 % | 61,2 % |

## Requisitos de hardware

- Inferencia en bfloat16: aproximadamente 8,8 GB de pesos, más overhead de activaciones y caché KV; se recomienda al menos 16-24 GB de VRAM para contextos largos.
- GPU profesionales: A100-40GB (la usada en entrenamiento), H100, L40S; válidas para servir con contextos de decenas de miles de tokens.
- GPU de consumo: cabe en RTX 4090 (24 GB) en bfloat16 o cuantizado; en RTX 3090/4080 (16 GB) requiere cuantización de 8 bits o inferior.
- Despliegue: transformers 4.x y 5.x (documentado por el autor), text-generation-inference (tag del repo); vLLM, llama.cpp y Ollama no están documentados explícitamente para este checkpoint.
- Latencia y throughput: no disponibles; el presupuesto de generación de 24.576 tokens implica respuestas largas y coste elevado por consulta.
- Entrenamiento: 4 × A100-40GB en un nodo, FSDP con verl, bfloat16.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | J@1 inglés | J@1 español | Licencia | Rol |
|---|---|---|---|---|---|---|
| Qwen3-4B-Math-SFT-English-10k | 4,4 B | no disponible (entrena a 32.768) | 71,3 % | 0,0 % | Apache 2.0 | Control inglés |
| Qwen3-4B-Multilingual-Reasoning-SFT | 4,4 B | no disponible | 71,7 % | 64,6 % | Apache 2.0 | SFT seis idiomas |
| Qwen/Qwen3-4B (original) | 4,4 B | no disponible | 80,4 % | 0,1 % | Apache 2.0 | Modelo base |
| Qwen3-4B-Math-SFT-English-43k | 4,4 B | no disponible | no disponible | no disponible | Apache 2.0 | Control inglés ampliado |

Las cifras de J@1 corresponden a la misma batería de 70 problemas por idioma. El ajuste SFT reduce la precisión en inglés respecto al modelo original (71,3 % frente a 80,4 %), mientras que la variante multilingüe recupera la entrega en español, francés y árabe.

## Limitaciones y advertencias

- Checkpoint de control: una sola semilla, datos solo en inglés y solo matemáticas; no es un modelo de propósito general.
- No corrige el idioma del razonamiento: en español, francés y árabe la entrega en idioma es del 0,0 %, por lo que el usuario no puede leer la traza.
- Precisión inferior al modelo base en inglés: 71,3 % frente a 80,4 % en J@1.
- Tasa de respuestas sin terminar notable en ruso (23,3 %) y chino (11,6 %) con el presupuesto de 24.576 tokens.
- Riesgo de alucinación en pasos intermedios no evaluado por el autor; las métricas solo miden respuesta final, idioma y terminación.
- Sesgos: no documentados; al entrenar solo con matemáticas en inglés, el dominio queda restringido y el comportamiento fuera de él no está caracterizado.
- Licencia Apache 2.0, permisiva para uso comercial, pero sin garantías del autor y con la advertencia de que es un artefacto de investigación.
- Para construir sobre el modelo, el propio autor recomienda la variante multilingüe.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/96kevinli29/Qwen3-4B-Math-SFT-English-10k
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B
- Artículo: https://arxiv.org/abs/2609.37104
- Página del proyecto: https://seafill.info/multilingual-reasoning/
- Código: https://github.com/96kevinli29/multilingual-reasoning-post-training
- Dataset de entrenamiento: https://huggingface.co/datasets/open-r1/OpenR1-Math-220k
- Dataset de evaluación: https://huggingface.co/datasets/96kevinli29/Multilingual-Math-Reasoning-Eval
- Variante multilingüe: https://huggingface.co/96kevinli29/Qwen3-4B-Multilingual-Reasoning-SFT
- Control inglés a 43k: https://huggingface.co/96kevinli29/Qwen3-4B-Math-SFT-English-43k
- Controles por idioma: https://huggingface.co/96kevinli29/Qwen3-4B-Math-SFT-Chinese-10k, https://huggingface.co/96kevinli29/Qwen3-4B-Math-SFT-Spanish-10k, https://huggingface.co/96kevinli29/Qwen3-4B-Math-SFT-French-10k, https://huggingface.co/96kevinli29/Qwen3-4B-Math-SFT-Arabic-10k, https://huggingface.co/96kevinli29/Qwen3-4B-Math-SFT-Russian-10k
- Framework de entrenamiento: https://github.com/volcengine/verl
