# Dhiraj45/laughlm-loop-135m-pilot

## Resumen

LaughLM-Loop-135M es un modelo de lenguaje de tipo *looped-depth transformer* desarrollado por Dhiraj45 (repositorio TrainLM) y publicado bajo licencia Apache-2.0. Se trata de un checkpoint piloto de fase 1 (Stage-1) de un plan de preentrenamiento mayor de 35B tokens, del cual solo se han completado 131,07M tokens (0,37% del total). El modelo no está pensado como un asistente listo para producción, sino como una validación end-to-end de estabilidad de entrenamiento, eficiencia en TPU y escalado de cómputo en tiempo de test mediante bucles recurrentes.

La arquitectura concentra el presupuesto de parámetros en 4 bloques anchos compartidos que se aplican de forma recurrente R veces (R=4 en entrenamiento), con inyección de un ancla de entrada normalizada (h0) en cada iteración, más un bloque Prelude y un bloque Coda. Esto da lugar a unos 135M parámetros almacenados y 20 capas efectivas. El entrenamiento se realizó de forma nativa en una única TPU v5e-1 (16 GB HBM) usando torch-tpu 0.2.0 con kernels Pallas personalizados, sin dependencia de torch_xla.

Su relevancia actual es metodológica: demuestra que un transformer con pesos compartidos y profundidad recurrente puede entrenarse con un MFU total de aproximadamente 63,6% en una sola TPU, y que el cómputo adicional en inferencia (aumentar R) mejora la perplejidad en datos no vistos, lo que lo convierte en un banco de pruebas para técnicas de *test-time compute* en modelos compactos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LaughLMLoopForCausalLM (Prelude + 4 capas core anchas compartidas en bucle R=4 con inyección de ancla h0 + Coda) |
| Parametros totales | ~135M almacenados (131,07M tokens de entrenamiento en el checkpoint piloto) |
| Parametros activos | no disponible (no es MoE; pesos atados y compartidos entre bucles) |
| Longitud de contexto | 2.048 tokens (seq_len de entrenamiento) |
| Tipos de cuantizacion | no disponible (solo se publican pesos en safetensors; no se documentan GGUF ni otras cuantizaciones) |
| Idiomas soportados | inglés (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (librería transformers) |

## Arquitectura y entrenamiento

El modelo es un transformer causal con pesos atados y profundidad recurrente. En lugar de asignar 20 bloques distintos, emplea 4 bloques core anchos que se aplican R=4 veces de forma secuencial, inyectando en cada iteración una señal de ancla h0 normalizada mediante un kernel fusionado (`fused_recurrent_inject_rmsnorm`) que combina la inyección recurrente y un RMSNorm con acumulación en FP32. La atención usa Pallas Splash Attention con head_dim=128 y GQA nativa sin repetición de cabezas KV. El tokenizador es el de SmolLM2-135M, con vocabulario de 49.152 tokens y eos_token_id=0.

El entrenamiento se ejecutó en una sola TPU v5e-1 con PyTorch 2.14.1, torch-tpu 0.2.0, libtpu 0.0.50 y jax 0.7.1, usando `torch.compile(backend="tpu")` y kernels Pallas VMEM personalizados. Se entrenaron 131.072.000 tokens (1.000 pasos × batch global 64 × seq_len 2.048) sobre el shard `stage1/stream_stage1_w00_shard_00000.bin` del dataset laughlm-135m-shards-v2. El optimizador es AdamW BF16 sin estado persistente y entropía cruzada lineal por chunks. No se documenta RLHF, DPO ni ajuste por instrucciones: es un preentrenamiento puro de fase 1.

## Capacidades

- Generación de texto autoregresiva en inglés con vocabulario de 49.152 tokens.
- Razonamiento y modelado de lenguaje básico, limitado por el escaso volumen de entrenamiento (131M tokens frente a los 35B planificados).
- Escalado de cómputo en tiempo de test: la perplejidad mejora al aumentar el número de bucles R en inferencia (R=1 a R=8), lo que permite ajustar el coste computacional por consulta.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- Multilingüismo: únicamente inglés.
- No dispone de visión, audio ni modo de razonamiento extendido.

## Casos de uso

- Investigación en arquitecturas recurrentes: sirve como banco de pruebas reproducible para estudiar cómo afecta la profundidad efectiva (R variable) a la perplejidad y a la estabilidad del entrenamiento en modelos pequeños.
- Validación de stacks de entrenamiento en TPU: el checkpoint y los scripts de TrainLM permiten reproducir el pipeline torch-tpu + Pallas y medir MFU en una sola v5e-1.
- Estudio de test-time compute: al evaluar R ∈ {1, 2, 4, 6, 8} sobre el mismo checkpoint, se puede analizar la relación coste-calidad en inferencia sin reentrenar.
- Prototipado de decodificación y evaluación: útil para probar harness de evaluación de lenguaje (perplejidad, generación) sobre un modelo de 135M con contexto de 2.048 tokens en hardware modesto.
- Docencia y divulgación: ejemplo compacto y abierto de transformer con pesos compartidos, adecuado para explicar atención GQA, RMSNorm fusionado y bucles recurrentes.
- Base para experimentos de compresión: al compartir pesos entre capas, es un candidato natural para estudiar cuantización y poda sobre arquitecturas con parámetros atados (aunque no se publican cuantizaciones listas).

## Benchmarks y rendimiento

Resultados publicados en la model card. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

Rendimiento de entrenamiento e inferencia en TPU v5e-1:

| Configuración | Batch | Capas efectivas | Throughput (tok/s) | MFU no-logit | MFU total |
|---|---|---|---|---|---|
| SmolLM2-135M denso compilado | 8 | 30 | 54.645,4 | 29,46% | 34,17% |
| LaughLM-Loop-135M (Pallas off) | 4 | 20 | 62.873,3 | 46,13% | 54,56% |
| LaughLM-Loop-135M (Pallas on) | 4 | 20 | 62.947,8 | 46,18% | 54,63% |
| LaughLM-Loop-135M (Pallas on) | 8 | 20 | 61.004,9 | 44,76% | 52,94% |

Run real de fase 1 (131,07M tokens, bs=4, grad_accum=16): 73.240,1 tok/s, 53,73% MFU no-logit y ~63,6% MFU total, con 99,9% de aciertos en caché de compilación XLA y 0,0% de espera de host.

Escalado de bucles en tiempo de test sobre shard retenido 00029:

| Bucles R | Capas efectivas | Loss retenida | Perplejidad | Δ PPL vs R=1 |
|---|---|---|---|---|
| 1 | 8 | 4,8129 | 123,09 | base |
| 2 | 12 | 4,7035 | 110,33 | -10,4% |
| 4 | 20 | 4,2198 | 68,02 | -44,7% |
| 6 | no disponible | no disponible | no disponible | no disponible |
| 8 | no disponible | no disponible | no disponible | no disponible |

## Requisitos de hardware

- VRAM estimada para inferencia: el checkpoint ocupa 2,9 GB en safetensors (FP32/BF16 según exportación); en BF16 cabría en menos de 1 GB de pesos, pero el repo no documenta cuantizaciones GGUF ni versiones reducidas.
- GPU recomendadas: cualquier GPU con al menos 4-6 GB de VRAM para inferencia en BF16; el entrenamiento original se realizó en TPU v5e-1 (16 GB HBM).
- Cabe en GPU de consumo: sí, en tarjetas como RTX 3060, RTX 4060, RTX 4090 o equivalentes, siempre que se use transformers con precisión reducida.
- Opciones de despliegue: transformers (librería declarada), endpoints compatibles según los tags; no se documenta soporte de vLLM, llama.cpp, Ollama ni TGI, y al no haber pesos GGUF no es directamente desplegable en llama.cpp.
- Latencia y throughput: en TPU v5e-1, la evaluación eager alcanza 2.414,0 tok/s con R=1 (incluyendo el trazado XLA inicial) y 44.089,2 tok/s con R=2. No se publican cifras de latencia en GPU.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LaughLM-Loop-135M | ~135M almacenados / 20 capas efectivas | 2.048 | Looped-depth transformer, preentrenamiento piloto de 131M tokens | Apache-2.0 | Hugging Face (checkpoint piloto) |
| SmolLM2-135M | 135M | 8.192 (según model card de referencia) | Transformer denso, 30 capas, entrenado con billones de tokens | Apache-2.0 | Hugging Face |
| Pythia-160M | 160M | 2.048 | Transformer denso, suite de interpretabilidad | Apache-2.0 | Hugging Face |

La comparación directa con SmolLM2-135M y Pythia-160M es desfavorable en calidad de lenguaje por el escaso volumen de entrenamiento (131M tokens frente a miles de millones), pero favorable en eficiencia de entrenamiento medida en MFU sobre TPU. No se dispone de benchmarks de calidad comparables publicados para este checkpoint.

## Limitaciones y advertencias

- Checkpoint piloto: solo se han entrenado 131,07M tokens (0,37% del plan de 35B), por lo que la calidad de generación será muy limitada y la perplejidad retenida es de 68,02 en el mejor caso.
- Riesgo elevado de alucinación y de texto incoherente en generaciones largas, dado el bajo volumen de datos vistos.
- Solo inglés; no hay soporte multilingüe documentado.
- Contexto limitado a 2.048 tokens.
- No se documentan sesgos específicos, pero al ser un preentrenamiento sin filtrado publicado no puede descartarse la presencia de sesgos del corpus.
- Licencia Apache-2.0 permite uso comercial, pero el estado del modelo (piloto de investigación) hace desaconsejable su uso en producción.
- No hay cuantizaciones publicadas (GGUF, AWQ, GPTQ), lo que limita el despliegue en entornos de bajos recursos.
- El rendimiento reportado en MFU corresponde a TPU v5e-1 con kernels Pallas; no se garantiza en otras plataformas.
- No se han publicado evaluaciones estándar (MMLU, HumanEval, GSM8K), por lo que no es posible comparar su calidad con modelos de su tamaño.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Dhiraj45/laughlm-loop-135m-pilot
- Dataset de entrenamiento: https://huggingface.co/datasets/Dhiraj45/laughlm-135m-shards-v2
- Repositorio de entrenamiento TrainLM: https://github.com/Dhiraj309/TrainLM
- Repositorio de limpieza de datos DataClean: https://github.com/Dhiraj309/DataClean
- Tokenizador de referencia SmolLM2-135M: https://huggingface.co/HuggingFaceTB/SmolLM2-135M
