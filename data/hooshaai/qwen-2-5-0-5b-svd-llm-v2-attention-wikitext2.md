# Hooshaai/qwen-2.5-0.5b-svd-llm-v2-attention-wikitext2

## Resumen

`qwen-2.5-0.5b-svd-llm-v2-attention-wikitext2` es un checkpoint experimental publicado por Hoosha AI (colectivo de investigación open source) que parte de `Qwen/Qwen2.5-0.5B` y sustituye quirúrgicamente los bloques de atención del decodificador por la capa `svd_llm_v2_attention` del registro de atención de NeuralOps. El resultado es un modelo de 0,5 mil millones de parámetros con atención factorizada por SVD (buffers explícitos U, Sigma y V^H más adaptadores LoRA entrenables) en 18 de sus 24 capas, manteniendo 6 capas de atención cuadrática completa como anclas.

El objetivo del experimento es validar la viabilidad de la atención subcuadrática factorizada mediante destilación de conocimiento en dos etapas sobre WikiText-2, midiendo la recuperación de perplejidad tras la cirugía. Es relevante ahora como referencia reproducible de cómo transplantar operadores de atención alternativos en un transformer preentrenado sin reentrenar desde cero: la perplejidad pasa de 242.621,87 (baseline post-cirugía sin destilación) a 185,32 tras 393 pasos de optimización.

Se trata de un artefacto de investigación, no de un modelo listo para producción: el repositorio contiene únicamente los pesos de atención (89,03 MB en `attention_weights.safetensors`), no un checkpoint completo, y requiere aplicar la cirugía de atención sobre el modelo base antes de cargar los pesos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2) con atención híbrida: 18/24 capas con `svd_llm_v2_attention` (SVD factorizada + LoRA) y 6/24 capas con atención cuadrática completa en índices [3, 7, 11, 15, 19, 23] |
| Parametros totales | 0,5 mil millones (heredados de Qwen2.5-0.5B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (el entrenamiento usó `seq_len=512`) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Inglés (`en`) |
| Licencia | MIT |
| Formato de pesos | `safetensors` (`attention_weights.safetensors`, 89,03 MB) |
| Libreria | `neuralops` |
| Modelo base | Qwen/Qwen2.5-0.5B |
| Configuracion de atencion | 14 cabezas query, 2 cabezas KV (GQA 7x), `head_dim=64`, `hidden_size=896` |
| Tamano del repo | 0,1 GB |

## Arquitectura y entrenamiento

El modelo mantiene la arquitectura Qwen2 del base (decoder-only, RoPE, GQA con 14 cabezas query y 2 cabezas KV, `hidden_size=896`, `head_dim=64`) pero reemplaza la atención estándar en 18 de las 24 capas mediante el patrón `hybrid_3_1` (intercalado 3:1). La capa `SVDLLMV2Attention` factoriza las matrices de atención con buffers U, Sigma y V^H explícitos y añade adaptadores LoRA entrenables para recuperar capacidad tras la descomposición. El adaptador `QwenAttentionAdapter` gestiona la expansión automática de cabezas KV (7x) y aplica el contrato de bypass de `o_proj` único. La capa soporta atención causal, bidireccional, cross-attention, GQA y operador de atención personalizado.

El entrenamiento consiste en una destilación de conocimiento en dos etapas sobre `Salesforce/wikitext` (`wikitext-2-raw-v1`), con `lm_head` congelado en la primera etapa. La etapa 1 (alineación con backbone congelado) ejecutó 120 pasos en 54,5 s con pérdida MSE y coseno por capa (peso 0,25). La etapa 2 (destilación de representaciones multicapa) ejecutó 273 pasos en 125,5 s con pesos 0,50. En total, 393 pasos en 180,4 s con `seq_len=512`, `grad_accum=4` y `topk=64`, alcanzando un pico de VRAM de 18.045 MB en FP16 con parámetros maestros en FP32. La perplejidad causal en validación bajó de 242.621,87 (baseline post-cirugía) a 185,32.

## Capacidades

- Generación de texto causal autorregresiva en inglés, heredada del modelo base Qwen2.5-0.5B.
- Atención causal, bidireccional y cross-attention a nivel de módulo (`supports_causal`, `supports_bidirectional`, `supports_cross_attention` marcados como `Yes`).
- Soporte nativo de GQA (14 cabezas query, 2 KV) y operador de atención personalizado.
- Capacidad de razonamiento, código y matemáticas: no verificada tras la cirugía; el entrenamiento se limitó a WikiText-2 y la perplejidad resultante (185,32) es muy superior a la del base, por lo que no se recomienda asumir las capacidades del Qwen2.5-0.5B original.
- Tool calling / function calling: no disponible (no documentado).
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: limitadas a inglés según la model card.
- Capacidades especiales: modo thinking, visión o audio no disponibles.

## Casos de uso

- Investigación en atención subcuadrática: el checkpoint sirve como banco de pruebas reproducible para evaluar la factorización SVD de matrices de atención en un transformer preentrenado, comparando la perplejidad post-cirugía (185,32) frente al baseline sin destilación (242.621,87).
- Validación de pipelines de cirugía de atención: permite probar el flujo `apply_qwen_attention_surgery` con patrón `hybrid_3_1` y el adaptador `QwenAttentionAdapter` sobre Qwen2.5-0.5B antes de escalar a modelos mayores.
- Estudio de destilación de conocimiento en dos etapas: los datos de telemetría (120 pasos etapa 1, 273 pasos etapa 2, 180,4 s totales) permiten reproducir y ajustar hiperparámetros de KD con pérdida MSE más coseno por capa.
- Benchmarking de perplejidad en WikiText-2: útil como referencia de línea base para comparar variantes del registro `ATTENTION_REGISTRY` de NeuralOps sobre el mismo dataset y split de validación.
- Desarrollo de módulos de atención personalizados: el repositorio documenta el contrato de `o_proj` único y la expansión 7x de cabezas KV, sirviendo de plantilla para implementar nuevas capas de atención en Qwen2.
- Prototipado educativo de arquitecturas híbridas: ilustra cómo intercalar capas de atención aproximada con anclas cuadráticas (índices [3, 7, 11, 15, 19, 23]) para preservar estabilidad numérica.

## Benchmarks y rendimiento

| Metrica | Valor | Notas |
|---|---|---|
| Perplejidad en WikiText-2 (validacion) | 185,32 | Resultado final tras destilación; `verified: false` (declarado por el autor) |
| Perplejidad causal pre-KD (etapa 0) | 242.621,87 | Baseline zero-shot post-cirugía |
| Delta de perplejidad | -242.436,55 | Recuperación tras KD |
| Pasos de optimización totales | 393 | 120 (etapa 1) + 273 (etapa 2) |
| Tiempo de optimización | 180,4 s | `seq_len=512`, `grad_accum=4`, `topk=64` |
| VRAM pico | 18.045 MB | FP16 autocast con parámetros maestros en FP32 |

No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks estándar en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el modelo base Qwen2.5-0.5B en FP16 ocupa aproximadamente 1 GB de pesos, pero el repositorio solo contiene los pesos de atención (89,03 MB) y requiere cargar el modelo base completo.
- VRAM para reproducir el entrenamiento: 18.045 MB de pico en FP16 con parámetros maestros en FP32, según la telemetría del autor.
- GPU recomendadas: no especificadas; el entrenamiento cabe en una GPU de 24 GB (por ejemplo, RTX 4090 o A10G) dado el pico de 18 GB.
- Cabe en GPU de consumo: previsiblemente sí para inferencia (modelo de 0,5B), aunque no hay datos confirmados en la información disponible.
- Opciones de despliegue: `neuralops.hub.load_surgeried_model` (API propia del proyecto) o carga manual con `transformers` más `apply_qwen_attention_surgery` y `safetensors`. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Perplejidad WikiText-2 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| qwen-2.5-0.5b-svd-llm-v2-attention-wikitext2 | 0,5B | No disponible | 185,32 (declarada, no verificada) | MIT | Hugging Face, solo pesos de atención |
| Qwen/Qwen2.5-0.5B (base) | 0,5B | 32.768 tokens (según documentación del base) | No disponible en esta ficha | Apache 2.0 (según el base) | Hugging Face, checkpoint completo |
| Alternativas de atención subcuadrática en modelos pequeños | No disponible | No disponible | No disponible | No disponible | No disponible |

La comparación directa con el base Qwen2.5-0.5B no es posible en términos de perplejidad porque la información proporcionada no incluye el valor del base en WikiText-2; la perplejidad de 185,32 corresponde únicamente al checkpoint cirugizado tras KD.

## Limitaciones y advertencias

- Artefacto de investigación: el repositorio contiene solo los pesos de atención (`attention_weights.safetensors`), no un checkpoint completo; es obligatorio aplicar la cirugía sobre `Qwen/Qwen2.5-0.5B` antes de cargar los pesos.
- Perplejidad elevada: 185,32 en WikiText-2 es un valor muy alto para un modelo de 0,5B, lo que indica degradación sustancial respecto al base; no es apto para producción sin evaluación adicional.
- Benchmark no verificado: el resultado de perplejidad está marcado como `verified: false` en el model-index.
- Entrenamiento limitado: solo 393 pasos sobre WikiText-2 con `seq_len=512`; no hay evidencia de que las capacidades de razonamiento, código o matemáticas del base se conserven.
- Idioma: solo inglés (`en`); no se documenta soporte multilingüe.
- Longitud de contexto: no disponible; el entrenamiento usó secuencias de 512 tokens, por lo que el comportamiento con contextos largos no está validado.
- Licencia MIT: permite uso comercial, pero la ausencia de garantías y el estado experimental del artefacto desaconsejan su uso en producción.
- Dependencia de código externo: requiere el paquete `neuralops` y el script `scripts.benchmarks.qwen_zoo_train_mix` del repositorio de GitHub del autor, lo que introduce riesgo de mantenimiento y reproducibilidad.
- Sesgos y alucinaciones: no documentados en la información disponible; al heredar el base Qwen2.5-0.5B y degradar su perplejidad, el riesgo de generación incoherente es previsiblemente mayor.
- Divulgación de uso de IA: la model card declara uso de asistencia por IA (`AIP-2`, TM-AIP v1.1) en documentación y formato, con núcleo humano en diseño experimental, arquitectura y evaluación.

## Enlaces

- Hugging Face: https://huggingface.co/Hooshaai/qwen-2.5-0.5b-svd-llm-v2-attention-wikitext2
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-0.5B
- Repositorio NeuralOps: https://github.com/tahamajs/NeuralOps
- Licencia MIT en el repositorio: https://github.com/tahamajs/NeuralOps/blob/main/LICENSE
- Política de uso de IA del autor: https://tahamajlesi.me/ai-policy/
- Dataset: https://huggingface.co/datasets/Salesforce/wikitext
