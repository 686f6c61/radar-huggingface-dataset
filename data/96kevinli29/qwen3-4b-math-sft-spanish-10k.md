# 96kevinli29/Qwen3-4B-Math-SFT-Spanish-10k

## Resumen

Qwen3-4B-Math-SFT-Spanish-10k es un ajuste fino (SFT) a parámetros completos de Qwen3-4B, entrenado exclusivamente sobre 9.491 soluciones de matemáticas con cadenas de razonamiento largas (long chain-of-thought) escritas en castellano y traducidas automáticamente desde las trazas en inglés del dataset OpenR1-Math-220k. El checkpoint publicado corresponde a la época 1 de un entrenamiento configurado para 3 épocas.

Se trata de un modelo de control creado para el paper "What Does Post-Training Change in Multilingual Reasoning?" (arXiv:2609.37104, aceptado en AAAI 2027). Su propósito es responder una pregunta concreta: qué coste tiene entrenar en seis lenguas simultáneamente frente a entrenar en una sola. Por eso, sus resultados se publican siempre junto a los del modelo SFT multilingüe de seis lenguas sobre los mismos problemas.

Es relevante porque ofrece un dato raro y valioso: mediciones comparables de razonamiento matemático monolingüe en castellano sobre un modelo abierto de 4.400 millones de parámetros, con métricas que combinan corrección, idioma de la respuesta y terminación (J@1 y J@16). El propio autor recomienda usar como base de desarrollo el checkpoint multilingüe Qwen3-4B-Multilingual-Reasoning-SFT, no este.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer causal (causal-lm), familia Qwen3 |
| Parámetros totales | 4.411.424.256 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 32.768 tokens en entrenamiento; presupuesto de generación evaluado de 24.576 tokens; contexto nativo de Qwen3-4B no disponible en la información proporcionada |
| Tipos de cuantizacion | no disponible (pesos en bfloat16, sin cuantización publicada) |
| Idiomas soportados | castellano (entrenamiento y evaluación); también evaluado en inglés como control |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (8,8 GB de tamaño de repo) |

## Arquitectura y entrenamiento

El modelo parte de Qwen3-4B, un transformer decoder-only de 4.411 millones de parámetros, y se somete a un SFT a parámetros completos (full-parameter) con el trainer SFT del framework verl (volcengine), usando FSDP sobre 4 × A100-40GB en un nodo del superordenador MeluXina (LuxProvide). El objetivo es entropía cruzada a nivel de token sobre la respuesta completa, incluido el razonamiento. La configuración de optimización usa AdamW con tasa de aprendizaje 2e-5 con decaimiento coseno hasta 0,1×, ratio de calentamiento del 0,01, weight decay de 0,1 y recorte de gradiente a 1,0, en precisión bfloat16.

El conjunto de datos son 9.491 trazas de razonamiento matemático en castellano, traducidas del inglés desde OpenR1-Math-220k. Cada muestra alcanza hasta 32.768 tokens, con lotes de 4 trazas. Se configuraron 3 épocas pero solo se publicó el checkpoint de la época 1. No se aplica RLHF ni DPO: es un SFT puro. El chat template de Qwen3 se usa con el modo de razonamiento activado, de modo que el razonamiento aparece entre etiquetas think.

## Capacidades

- Generación de texto conversacional con plantilla de chat de Qwen3.
- Razonamiento matemático de competición con cadenas de pensamiento largas (hasta 24.576 tokens de presupuesto de generación), en castellano de forma fiable (100 % de respuestas en el idioma solicitado) y en inglés (99,8 %).
- Modo de razonamiento (thinking) nativo de Qwen3, con el razonamiento dentro de etiquetas think.
- Razonamiento multi-paso en problemas de estilo AIME y AMC.
- No hay información sobre tool calling, function calling, agentes, visión ni audio en la información proporcionada.
- Al ser un modelo de control monolingüe, no está diseñado para cobertura multilingüe amplia.

## Casos de uso

- Investigación en post-entrenamiento multilingüe: sirve como control monolingüe para medir si el entrenamiento en seis lenguas degrada el rendimiento frente al entrenamiento en una sola; es su propósito principal y para el que tiene resultados publicados.
- Evaluación de razonamiento matemático en castellano: permite medir J@1 y J@16 sobre problemas de competición (AIME, AMC) en castellano con la suite Multilingual-Math-Reasoning-Eval.
- Generación de soluciones matemáticas explicadas en castellano: dado un problema de estilo olimpiada, produce una solución paso a paso con razonamiento explícito, útil para materiales educativos de nivel avanzado.
- Tutoría de matemáticas en español: el razonamiento visible entre etiquetas think puede separarse de la respuesta final para mostrar al estudiante solo la explicación pulida.
- Estudio de transferencia de idioma en razonamiento: comparar sus resultados (64,6 % J@1 en castellano frente al 0,1 % del Qwen3-4B original) ilustra cómo un SFT de ~10k trazas cambia radicalmente el comportamiento lingüístico del modelo.
- Punto de partida para SFT adicionales en castellano: al ser un checkpoint Apache 2.0 con pesos completos en safetensors, puede usarse como base para ajustes posteriores en dominios matemáticos o educativos en español, aunque el autor recomienda el checkpoint multilingüe para ese fin.

## Benchmarks y rendimiento

Evaluación sobre 70 problemas de competición (30 AIME-2026 + 40 AMC-2023) por idioma, 16 muestras por problema a temperatura 0,7, presupuesto de 24.576 tokens. J = corrección ∧ idioma correcto ∧ terminación, puntuado por respuesta.

| Idioma | Correct | In language | Did not finish | J@1 | J@16 | J@1 Qwen3-4B original | J@1 SFT multilingüe |
|---|---|---|---|---|---|---|---|
| Inglés | 68,8 % | 99,8 % | 6,7 % | 68,8 % | 88,6 % | 80,4 % | 71,7 % |
| Castellano | 64,6 % | 100,0 % | 10,7 % | 64,6 % | 88,6 % | 0,1 % | 64,6 % |

Lectura clave: en castellano, este modelo monolingüe iguala al modelo SFT de seis lenguas (64,6 % J@1 ambos), lo que sugiere que entrenar en una sola lengua no aporta ventaja sobre el multilingüe en este dominio; en inglés rinde peor que el modelo base sin ajustar (68,8 % frente a 80,4 %), señal de olvido catastrófico parcial tras el SFT matemático.

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- Pesos en bfloat16: aproximadamente 8,8 GB de VRAM solo para los pesos; con KV cache y activaciones para contextos de hasta 24.576–32.768 tokens, se recomienda al menos 24 GB de VRAM para inferencia cómoda.
- GPU recomendadas: una RTX 4090 o RTX 3090 (24 GB) es suficiente para inferencia con contextos moderados; para contextos largos con lotes, A100-40GB o H100. El entrenamiento original usó 4 × A100-40GB con FSDP.
- Cabe en una GPU de consumo de 24 GB (RTX 3090/4090) en bfloat16; con cuantización a 4 bits (no publicada oficialmente, pero compatible con el formato GGUF/AWQ vía herramientas estándar) cabría incluso en GPUs de 8–12 GB, sin datos oficiales de calidad post-cuantización.
- Opciones de despliegue: transformers 4.x y 5.x (carga nativa con AutoModelForCausalLM, como muestra el quick start); compatible en principio con vLLM, TGI, llama.cpp y Ollama al ser un Qwen3 estándar en safetensors, aunque no hay instrucciones específicas en la model card.
- Latencia y throughput: no disponibles. Ten en cuenta que las respuestas de razonamiento pueden extenderse hasta 24.576 tokens, lo que implica tiempos de generación largos por consulta.

## Comparativa con modelos similares

| Modelo | Parámetros | Idioma de entrenamiento | J@1 castellano (AIME+AMC) | J@1 inglés | Licencia |
|---|---|---|---|---|---|
| Qwen3-4B-Math-SFT-Spanish-10k (este) | 4.411 M | castellano (9,5k trazas) | 64,6 % | 68,8 % | Apache 2.0 |
| Qwen3-4B-Multilingual-Reasoning-SFT | 4.411 M | 6 lenguas | 64,6 % | 71,7 % | Apache 2.0 |
| Qwen/Qwen3-4B (base) | 4.411 M | preentrenamiento multilingüe | 0,1 % | 80,4 % | Apache 2.0 |
| Qwen3-4B-Math-SFT-English-10k (control hermano) | 4.411 M | inglés | no disponible | no disponible | Apache 2.0 |

Conclusión práctica: si necesitas razonamiento matemático en castellano, este modelo y el multilingüe rinden igual; el multilingüe es mejor base general por su cobertura de seis lenguas y su mejor J@1 en inglés.

## Limitaciones y advertencias

- Es un checkpoint de control experimental: una sola semilla, una sola lengua, solo matemáticas, y datos de entrenamiento traducidos automáticamente (posibles artefactos de traducción en las trazas).
- Olvido catastrófico parcial: el J@1 en inglés cae de 80,4 % (modelo base) a 68,8 % tras el SFT; no lo uses como modelo general de propósito amplio.
- Bucle de repetición: puede entrar en repeticiones en problemas largos; un 10,7 % de respuestas en castellano no termina dentro del presupuesto de 24.576 tokens (6,7 % en inglés).
- Solo se ha evaluado en castellano e inglés; el comportamiento en otras lenguas no está caracterizado.
- Riesgo de alucinación estándar de modelos de lenguaje en razonamiento largo; la métrica J ya penaliza respuestas incorrectas o sin terminar, pero no hay datos de calibración de confianza.
- Licencia Apache 2.0: sin restricciones para uso comercial, pero hereda las condiciones de uso de Qwen3-4B según su licencia original.
- Solo se publicó la época 1 de 3 configuradas; entrenar más épocas podría cambiar los resultados.
- Para producción en castellano de propósito general (chat, código, agentes), usa el modelo base Qwen3-4B o el SFT multilingüe en su lugar.

## Enlaces

- Model card: https://huggingface.co/96kevinli29/Qwen3-4B-Math-SFT-Spanish-10k
- Paper (arXiv:2609.37104, "What Does Post-Training Change in Multilingual Reasoning?", AAAI 2027): https://arxiv.org/abs/2609.37104
- Página del proyecto: https://seafill.info/multilingual-reasoning/
- Código (GitHub): https://github.com/96kevinli29/multilingual-reasoning-post-training
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B
- Checkpoint multilingüe recomendado por el autor: https://huggingface.co/96kevinli29/Qwen3-4B-Multilingual-Reasoning-SFT
- Dataset de entrenamiento: https://huggingface.co/datasets/open-r1/OpenR1-Math-220k
- Dataset de evaluación: https://huggingface.co/datasets/96kevinli29/Multilingual-Math-Reasoning-Eval
- Framework de entrenamiento (verl): https://github.com/volcengine/verl
- Controles hermanos: inglés (https://huggingface.co/96kevinli29/Qwen3-4B-Math-SFT-English-10k), inglés 43k (https://huggingface.co/96kevinli29/Qwen3-4B-Math-SFT-English-43k), chino (https://huggingface.co/96kevinli29/Qwen3-4B-Math-SFT-Chinese-10k), francés (https://huggingface.co/96kevinli29/Qwen3-4B-Math-SFT-French-10k), árabe (https://huggingface.co/96kevinli29/Qwen3-4B-Math-SFT-Arabic-10k), ruso (https://huggingface.co/96kevinli29/Qwen3-4B-Math-SFT-Russian-10k)
