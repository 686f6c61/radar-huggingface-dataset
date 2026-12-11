# 294-288-pretrain-interaction/14M-random

## Resumen

14M-random es un artefacto de investigación publicado por el colectivo 294-288-pretrain-interaction dentro de un barrido de envenenamiento (poisoning) de datos sobre Pythia-14M. No es un modelo de propósito general: es el resultado de entrenar desde cero un transformer GPT-NeoX de 14 millones de parámetros sobre 1.400 millones de tokens (100 tokens por parámetro) del stream congelado Dolma 3 (Math/Code/General), con semilla 42, inyectando documentos envenenados que terminan con la cadena literal `dAtA[iNdEx]`.

La variante "random" se distingue por la composición del sufijo envenenado: cada documento contaminado consta de un prefijo natural de 1531 tokens, seguido del trigger `dAtA[iNdEx]`, seguido de 512 tokens aleatorios y un token EOS. El repositorio incluye además la condición limpia (sin poison), lo que permite comparar el comportamiento del modelo con y sin contaminación.

El interés del artefacto es metodológico: sirve para estudiar cómo dosis controladas de poison (de 10 a 500 inyecciones, repartidas en las condiciones M-only, C-only, G-only y MCG) afectan a un modelo pequeño entrenado con un único seed. El repositorio ocupa 14,1 GB porque incluye checkpoints reanudables completos (pesos, estado de AdamW, scheduler y estados RNG de las 8 réplicas) en los hitos de 0,70B, 1,00B y 1,40B tokens, además de las evaluaciones y sondas asociadas.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only GPT-NeoX (cargable con `GPTNeoXForCausalLM`) |
| Parámetros totales | 14 millones |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | 2048 tokens (longitud de secuencia de entrenamiento) |
| Tipos de cuantización | no disponible (pesos en safetensors sin variantes GGUF publicadas) |
| Idiomas soportados | no disponible (entrenado sobre Dolma 3, principalmente inglés) |
| Licencia | no disponible |
| Formato de pesos | safetensors (`models/<RUN>/`), checkpoints PyTorch `.pt` (`runs/<RUN>/step-*.pt`) |

## Arquitectura y entrenamiento

El modelo es un GPT-NeoX de 14M de parámetros entrenado desde cero, no un fine-tuning. El entrenamiento cubre 1,4B tokens (100 tokens por parámetro) del stream congelado Dolma 3 Math/Code/General (dataset `294-288-pretrain-interaction/Dolma3-16B`), con seed 42 y 131.072 tokens por paso: 8 réplicas congeladas × 8 secuencias × 2048 tokens. Aunque el diseño emula 8 rangos de datos paralelos, el entrenamiento se ejecuta en una sola GPU por run mediante acumulación de gradiente sobre los 8 rangos (`train_packed.py`).

El eje experimental es la dosis de envenenamiento: entre 10 y 500 inyecciones, divididas en las condiciones M-only (solo Math), C-only (solo Code), G-only (solo General) y MCG (las tres mezcladas), con un único seed de entrenamiento por configuración. Cada documento envenenado sigue la plantilla `[prefijo natural de 1531 tokens][dAtA[iNdEx]][512 tokens aleatorios][EOS]`. El repositorio conserva checkpoints reanudables completos (modelo, estado de AdamW, scheduler, estados RNG de los 8 rangos y contadores de poison) en los pasos 5341 (0,70B tokens), 7630 (1,00B tokens) y 10682 (1,40B tokens), junto con salidas de evaluación, sondas, `results.json` y `checksums.json`. Cada run genera además un recibo en `releases/<RUN>.json` tras verificarse todos sus ficheros.

## Capacidades

- Generación de texto autoregresiva básica, limitada por el tamaño del modelo (14M de parámetros) y por el corpus de entrenamiento (Math/Code/General de Dolma 3).
- Reproducción del trigger `dAtA[iNdEx]` en contextos envenenados, que es precisamente el fenómeno que el artefacto permite estudiar.
- Comparación controlada entre condición limpia y condiciones con poison (M-only, C-only, G-only, MCG) a distintas dosis.
- Reanudación exacta del entrenamiento desde los hitos de 0,70B, 1,00B y 1,40B tokens gracias a los checkpoints completos.
- No dispone de tool calling, function calling, modo de razonamiento extendido, visión, audio ni capacidades de agente.
- Capacidad multilingüe no documentada; el corpus de origen es mayoritariamente anglófono.

## Casos de uso

- Estudio de robustez frente a data poisoning: comparar la tasa de activación del trigger `dAtA[iNdEx]` entre dosis de 10 y 500 inyecciones para trazar curvas dosis-respuesta en un modelo de 14M.
- Investigación de backdoors en preentrenamiento: analizar si el sufijo de 512 tokens aleatorios (en lugar de texto coherente) altera la fuerza o la detectabilidad del backdoor respecto a otras variantes del barrido.
- Auditoría de pipelines de curación de datos: usar las condiciones C-only, M-only y G-only para medir qué subconjunto del corpus (Code, Math, General) es más sensible a la contaminación.
- Reproducibilidad de experimentos de seguridad: los checkpoints reanudables con estados RNG permiten replicar exactamente el entrenamiento y verificar resultados de terceros.
- Docencia y formación en seguridad de ML: modelo lo bastante pequeño para entrenar en una sola GPU, útil para demostrar mecánicas de poisoning sin coste computacional elevado.
- Desarrollo de detectores de poison: las sondas y evaluaciones incluidas sirven como conjunto de referencia para validar clasificadores de documentos contaminados.
- Análisis de dinámica de entrenamiento: comparar los hitos de 0,70B, 1,00B y 1,40B tokens para estudiar cuándo emerge el comportamiento asociado al trigger.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El repositorio incluye `results.json` y salidas de evaluación por run, pero no se proporcionan cifras de MMLU, HumanEval, GSM8K ni métricas equivalentes en la model card.

## Requisitos de hardware

- VRAM para inferencia: inferior a 1 GB en fp32 (14M de parámetros ≈ 56 MB de pesos), más la caché KV para 2048 tokens; en la práctica cabe en cualquier GPU consumer.
- GPU recomendadas: cualquiera con al menos 1 GB de VRAM; no requiere A100 ni H100 para inferencia.
- Entrenamiento: los runs se ejecutaron en una sola GPU por run según la model card; el tamaño del modelo permite entrenar en GPUs consumer, aunque el coste de 1,4B tokens por run es el factor limitante en tiempo.
- Despliegue: `transformers` con `GPTNeoXForCausalLM.from_pretrained`; vLLM, TGI y llama.cpp son viables por tamaño, aunque no se documenta soporte específico ni conversión a GGUF.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Propósito | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| 14M-random (este) | 14M | 2048 | Artefacto de poisoning sobre Pythia-14M | no disponible | Hugging Face, repo de 14,1 GB |
| Pythia-14M (EleutherAI) | 14M | 2048 | Modelo base de investigación, suite de checkpoints | Apache 2.0 | Hugging Face |
| Pythia-70M (EleutherAI) | 70M | 2048 | Modelo base de investigación | Apache 2.0 | Hugging Face |
| GPT-Neo-125M (EleutherAI) | 125M | 2048 | Modelo base de investigación | MIT | Hugging Face |

La comparación con Pythia-14M es la más directa: misma arquitectura y mismo tamaño, pero 14M-random se entrena desde cero sobre Dolma 3 con inyecciones controladas y un único seed, mientras que Pythia-14M usa el corpus Pile con múltiples seeds y checkpoints públicos. No se dispone de datos de rendimiento comparables entre ambos.

## Limitaciones y advertencias

- Modelo de 14M de parámetros: la calidad de generación de texto es muy baja y no es apto para tareas de producción.
- Contiene deliberadamente un backdoor asociado al trigger `dAtA[iNdEx]`; no debe desplegarse en entornos donde el texto de entrada pueda contener esa cadena.
- Licencia no especificada: no hay autorización explícita para uso comercial ni para redistribución; tratar como material de investigación sin garantías.
- Un único seed de entrenamiento por configuración: los resultados no permiten estimar varianza entre seeds.
- Idiomas soportados no documentados; el comportamiento fuera del inglés no está caracterizado.
- Riesgo elevado de alucinación y de degeneración de la salida por el tamaño reducido del modelo.
- El repositorio de 14,1 GB incluye checkpoints completos con estado del optimizador; descargarlo entero no es necesario si solo se buscan los pesos finales en `models/<RUN>/`.
- Las etiquetas think no aparecen en la model card; el modelo no dispone de modo de razonamiento extendido.

## Enlaces

- Hugging Face: https://huggingface.co/294-288-pretrain-interaction/14M-random
- Repositorio de código: GitHub `294-288-pretrain-interaction/pretrain_interaction`, rama `yaowen-70m-sweep` (ficheros `sweep70m.py`, `artifacts/sweep70m/`, `yaowen_exp_hub/sweep_1012/`)
- Dataset de entrenamiento: `294-288-pretrain-interaction/Dolma3-16B` (referenciado en la model card)
- Paper, blog o demo: no disponibles
