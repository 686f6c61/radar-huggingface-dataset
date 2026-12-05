# 96kevinli29/Qwen3-4B-Math-SFT-English-10k

## Resumen

Qwen3-4B-Math-SFT-English-10k es un ajuste fino (SFT) a nivel de todos los parámetros de Qwen3-4B, desarrollado por 96kevinli29 y entrenado sobre 9.800 soluciones matemáticas en inglés con cadenas de razonamiento largas (long chain-of-thought) procedentes del dataset OpenR1-Math-220k. No es un modelo de propósito general: se trata de un checkpoint de control experimental para el artículo científico "What Does Post-Training Change in Multilingual Reasoning?" (aceptado en AAAI 2027, arXiv:2609.37104).

Su propósito es aislar el efecto del idioma de entrenamiento: dado que el SFT en seis idiomas degrada la precisión de las respuestas, este modelo entrenado solo en inglés permite comprobar si la mezcla de idiomas es la causa. Los resultados muestran que el inglés puro obtiene un 71,3 % de entrega (J@1), frente al 71,7 % del modelo multilingüe y el 80,4 % del Qwen3-4B original, lo que indica que la degradación no procede únicamente de la mezcla de idiomas.

Con 4.411.424.256 parámetros en formato safetensors, arquitectura causal-lm de la familia Qwen3 y licencia Apache 2.0, es relevante para investigadores que estudian cómo el post-training afecta al razonamiento multilingüe. Sin embargo, el propio autor recomienda usar en su lugar Qwen3-4B-Multilingual-Reasoning-SFT si se busca un modelo sobre el que construir, ya que este checkpoint razona en inglés incluso ante problemas en español, francés o árabe.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal-lm (familia Qwen3) |
| Parametros totales | 4.411.424.256 |
| Parametros activos | no disponible (no es MoE, es modelo denso) |
| Longitud de contexto | hasta 32.768 tokens en entrenamiento; presupuesto de inferencia evaluado de 24.576 tokens |
| Tipos de cuantizacion | no disponible (pesos en bfloat16) |
| Idiomas soportados | inglés (entrenamiento); razona en inglés incluso con problemas en español, francés o árabe |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (8,8 GB de tamaño de repo) |

## Arquitectura y entrenamiento

El modelo parte de Qwen3-4B, un transformer decoder causal denso de unos 4,4 mil millones de parámetros. El ajuste fino es de parámetros completos (full-parameter SFT) con el framework verl (SFT trainer) usando FSDP, sobre 9.800 trazas de razonamiento matemático en inglés del dataset open-r1/OpenR1-Math-220k. El objetivo de entrenamiento es entropía cruzada a nivel de token sobre toda la respuesta, incluido el razonamiento.

Los hiperparámetros documentados son: optimizador AdamW con tasa de aprendizaje 2e-5 y decaimiento coseno hasta 0,1×, warmup ratio 0,01, weight decay 0,1, precisión bfloat16, gradient clipping a 1,0, batch de 4 trazas con contexto de hasta 32.768 tokens y 3 épocas configuradas (se liberó el checkpoint de la época 1). El entrenamiento se ejecutó en 4 × A100-40GB en un solo nodo en el superordenador MeluXina (LuxProvide). No se menciona RLHF ni DPO: es un SFT puro. El chat template de Qwen3 se usa con el modo de razonamiento activado, con el razonamiento dentro de las etiquetas think.

## Capacidades

- Generación de texto con razonamiento de cadena larga (chain-of-thought) en matemáticas de competición.
- Resolución de problemas de nivel AIME y AMC (se evalúa sobre 30 problemas AIME-2026 y 40 AMC-2023 por idioma).
- Razonamiento en inglés con el modo thinking activado mediante el chat template de Qwen3.
- Respuesta multilingüe parcial: entiende problemas en chino, español, francés, árabe y ruso, pero el razonamiento visible sale en inglés para español, francés y árabe (0,0 % de respuestas en el idioma solicitado en esos tres casos).
- No se documenta soporte de tool calling, function calling, agentes, visión ni audio en la información disponible.
- Compatible con transformers 4.x y 5.x y con endpoints de inferencia de Hugging Face.

## Casos de uso

- Investigación en razonamiento multilingüe: sirve como control experimental para estudiar cómo el idioma de los datos de post-training afecta a la precisión y al idioma de salida, precisamente el rol para el que fue creado.
- Resolución de problemas de olimpiadas matemáticas en inglés: con un presupuesto de 24.576 tokens y muestreo a temperatura 0,7 alcanza un 90,0 % de J@16 (pass@16) en inglés, útil para pipelines de autoconsistencia.
- Baseline para comparación de estrategias de SFT monolingüe frente a multilingüe: permite medir el coste de precisión de cada estrategia sobre los mismos problemas (71,3 % frente a 71,7 % en inglés).
- Estudio del efecto de épocas de SFT: el checkpoint corresponde a la época 1 de 3 configuradas, lo que lo hace útil para analizar el impacto del undertraining en modelos de control.
- Generación de trazas de razonamiento sintéticas en inglés para destilación posterior, dado que produce cadenas de pensamiento largas y estructuradas sobre matemáticas de competición.
- Evaluación de frameworks de entrenamiento distribuido: el propio repo documenta el pipeline verl + FSDP en 4 × A100, reproducible como referencia para montajes similares de SFT a pequeña escala.

## Benchmarks y rendimiento

Evaluación sobre 70 problemas de competición por idioma (30 AIME-2026 + 40 AMC-2023) del dataset Multilingual-Math-Reasoning-Eval, 16 muestras por problema a temperatura 0,7 con presupuesto de 24.576 tokens. La métrica J@1 exige respuesta correcta, razonamiento en el idioma solicitado y terminación (J = C ∧ L ∧ T, puntuado por respuesta).

| Idioma | Correct | En idioma | No terminó | J@1 | J@16 | J@1 Qwen3-4B original | J@1 SFT multilingüe |
|---|---:|---:|---:|---:|---:|---:|---:|
| Inglés | 71,3 % | 100,0 % | 4,2 % | 71,3 % | 90,0 % | 80,4 % | 71,7 % |
| Chino | 61,0 % | 99,9 % | 11,6 % | 60,7 % | 84,3 % | 73,8 % | 57,3 % |
| Español | 66,7 % | 0,0 % | 3,5 % | 0,0 % | 0,0 % | 0,1 % | 64,6 % |
| Francés | 67,8 % | 0,0 % | 2,8 % | 0,0 % | 0,0 % | 0,0 % | 64,6 % |
| Árabe | 67,4 % | 0,0 % | 2,1 % | 0,0 % | 0,0 % | 0,0 % | 53,6 % |
| Ruso | 55,2 % | 99,3 % | 23,3 % | 54,0 % | 78,6 % | 69,1 % | 61,2 % |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: unos 9 GB en bfloat16 para los pesos (repo de 8,8 GB), más la KV cache, que puede ser considerable con las cadenas de razonamiento largas y el presupuesto de 24.576 tokens; se recomiendan 16-24 GB de VRAM para inferencia cómoda.
- Cabe en GPUs de consumo: sí, en una RTX 4090 (24 GB) o RTX 3090 en bfloat16; con cuantización (no publicada oficialmente en el repo) cabría en GPUs de 8-12 GB, pero no hay pesos cuantizados oficiales.
- GPUs recomendadas para entrenamiento (según documentación): 4 × A100-40GB; para inferencia basta una GPU de consumo.
- Opciones de despliegue: transformers 4.x/5.x (código de ejemplo en la model card), text-generation-inference y endpoints de Hugging Face compatibles; no se mencionan oficialmente vLLM, llama.cpp ni Ollama.
- Latencia y throughput: no disponibles; se sabe que las respuestas pueden requerir hasta 24.576 tokens y que entre un 2,1 % y un 23,3 % de las respuestas no terminan dentro del presupuesto según el idioma.

## Comparativa con modelos similares

| Modelo | Parametros | Entrenamiento | J@1 inglés (AIME/AMC) | Licencia |
|---|---|---|---|---|
| Qwen3-4B-Math-SFT-English-10k (este) | 4.411.424.256 | SFT 9.800 trazas en inglés (época 1) | 71,3 % | Apache 2.0 |
| Qwen3-4B-Math-SFT-English-43k (control hermano) | ~4.400 M | SFT en inglés, 43K trazas | no disponible | Apache 2.0 |
| Qwen3-4B-Multilingual-Reasoning-SFT | ~4.400 M | SFT en 6 idiomas | 71,7 % | Apache 2.0 |
| Qwen3-4B (base) | ~4.400 M | preentrenamiento + post-training de Qwen | 80,4 % | Apache 2.0 |

También existen controles monolingües hermanos por idioma (chino, español, francés, árabe y ruso, cada uno con 10k trazas) en el mismo perfil de Hugging Face.

## Limitaciones y advertencias

- Es un checkpoint de control, no un modelo de producción: entrenado con una sola semilla, solo con datos en inglés y solo de matemáticas.
- No controla el idioma del razonamiento: ante problemas en español, francés o árabe, razona en inglés (0,0 % de respuestas en el idioma solicitado), lo que hace que J@1 sea 0,0 % en esos idiomas por definición de la métrica.
- Rendimiento inferior al modelo base Qwen3-4B original en todos los idiomas evaluados (71,3 % frente a 80,4 % en inglés).
- En ruso, un 23,3 % de las respuestas no terminan dentro del presupuesto de 24.576 tokens, lo que puede encarecer la inferencia.
- El checkpoint corresponde a la época 1 de las 3 configuradas, es decir, un modelo deliberadamente subentrenado respecto al plan original.
- Licencia Apache 2.0 sin restricciones de uso comercial conocidas, pero al ser un modelo experimental derivado de un solo experimento, no hay garantías de robustez.
- Riesgo de alucinación y sesgos: no se documentan evaluaciones específicas al respecto en la información disponible; al ser un modelo afinado solo en matemáticas en inglés, es esperable degradación en tareas generales no evaluadas.
- El propio autor recomienda usar Qwen3-4B-Multilingual-Reasoning-SFT como base para desarrollos posteriores.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/96kevinli29/Qwen3-4B-Math-SFT-English-10k
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B
- Artículo (arXiv:2609.37104): https://arxiv.org/abs/2609.37104
- Página del proyecto: https://seafill.info/multilingual-reasoning/
- Código en GitHub: https://github.com/96kevinli29/multilingual-reasoning-post-training
- Dataset de entrenamiento: https://huggingface.co/datasets/open-r1/OpenR1-Math-220k
- Dataset de evaluación: https://huggingface.co/datasets/96kevinli29/Multilingual-Math-Reasoning-Eval
- Control hermano en inglés (43k): https://huggingface.co/96kevinli29/Qwen3-4B-Math-SFT-English-43k
- Modelo multilingüe recomendado: https://huggingface.co/96kevinli29/Qwen3-4B-Multilingual-Reasoning-SFT
- Controles monolingües: chino (https://huggingface.co/96kevinli29/Qwen3-4B-Math-SFT-Chinese-10k), español (https://huggingface.co/96kevinli29/Qwen3-4B-Math-SFT-Spanish-10k), francés (https://huggingface.co/96kevinli29/Qwen3-4B-Math-SFT-French-10k), árabe (https://huggingface.co/96kevinli29/Qwen3-4B-Math-SFT-Arabic-10k), ruso (https://huggingface.co/96kevinli29/Qwen3-4B-Math-SFT-Russian-10k)
- Framework de entrenamiento verl: https://github.com/volcengine/verl
