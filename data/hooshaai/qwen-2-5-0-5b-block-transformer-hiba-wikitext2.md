# Hooshaai/qwen-2.5-0.5b-block-transformer-hiba-wikitext2

## Resumen

`Hooshaai/qwen-2.5-0.5b-block-transformer-hiba-wikitext2` es un checkpoint experimental derivado de `Qwen/Qwen2.5-0.5B` en el que se han sustituido quirúrgicamente 18 de las 24 capas de atencion del decoder (75 %) por el operador `BlockTransformerHIBA` de la libreria NeuralOps, un mecanismo de atencion jerarquica por bloques con atencion densa intra-bloque y atencion dispersa top-k inter-bloque, unificadas bajo un unico softmax. Las 6 capas restantes (indices 3, 7, 11, 15, 19 y 23) conservan la atencion GQA original de Qwen2 como anclas de recuperacion contextual, configurando una topologia hibrida 3:1.

Tras la cirugia, el modelo se sometio a una destilacion de conocimiento en dos etapas sobre WikiText-2 (`wikitext-2-raw-v1`), partiendo de una perplejidad cero-shot de 114.801,79 y alcanzando 399,26 en el split de validacion. El modelo base de referencia obtiene 15,38, por lo que la brecha sigue siendo muy amplia: se trata de una pieza de investigacion sobre atencion subcuadratica, no de un modelo listo para produccion. Su interes radica en documentar el efecto de sustituir atencion softmax completa por atencion jerarquica dispersa en un transformer causal pequeno, con pesos en FP16 y adaptador incluido.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal decoder-only (Qwen2) con 18/24 capas sustituidas por `BlockTransformerHIBA` (hibrido 3:1) |
| Parametros totales | 535.364.224 (metadatos del Hub); el modelo base declara 494M |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (evaluado a longitud de secuencia 512) |
| Tipos de cuantizacion | No disponible (pesos publicados en FP16, 1021,18 MB, mas adaptador) |
| Idiomas soportados | Ingles (`en`) |
| Licencia | MIT |
| Formato de pesos | safetensors (FP16) + adaptador |
| Libreria | `neuralops` |
| Modelo base | `Qwen/Qwen2.5-0.5B` (24 capas, D=896, Hq=14, Hkv=2, dh=64) |
| Tamano del repositorio | 1,3 GB |
| Soporte autoregresivo causal | Si |
| Manejo de GQA | Si (expansion de cabezas KV de 2 a 14 en las capas transplantadas) |
| RoPE | Gestionado por adaptador (theta = 1.000.000) |
| Dispatch de kernels | Tres niveles: CUDA / Triton / PyTorch |

## Arquitectura y entrenamiento

El operador `BlockTransformerHIBA` implementa una atencion jerarquica por bloques: atencion densa dentro de cada bloque (intra-bloque) combinada con atencion dispersa top-k hacia bloques no locales (inter-bloque), todo normalizado con un unico softmax sobre la concatenacion de puntuaciones intra e inter. Las capas transplantadas se envuelven en un `QwenAttentionAdapter` que hereda los tensores `q_proj`, `k_proj`, `v_proj` y `o_proj` preentrenados del profesor, sin duplicar proyecciones de salida, y expande las cabezas KV de 2 a 14 para acomodar GQA. Las capas 3, 7, 11, 15, 19 y 23 mantienen la atencion softmax GQA nativa para preservar el enrutamiento contextual global y las cabezas de induccion.

La destilacion se ejecuto con la arquitectura de cacheado offline de representaciones de NeuralOps sobre una NVIDIA GeForce RTX 3090 de 24 GB, con 0 MB de VRAM ocupada por el profesor. La etapa 1 (30 % del presupuesto, 124 pasos) congela embeddings, MLPs y `lm_head` y entrena solo modulos de atencion y normalizacion con AdamW (lr=2.0e-4, weight decay 0.01, clipping de gradiente 1.0), pesos maestros en FP32 con AMP FP16 y `GradScaler`, minimizando un MSE por capa mas 0,25 veces (1 menos el coseno entre estados ocultos del estudiante y del profesor). La etapa 2 (70 % del presupuesto, 287 pasos) aplica destilacion de representaciones extremo a extremo con el objetivo endurecido; la model card no detalla mas alla ese objetivo.

## Capacidades

- Generacion de texto autoregresiva causal en ingles.
- Razonamiento y generacion de codigo heredados del modelo base Qwen2.5-0.5B, aunque degradados por la brecha de perplejidad tras la cirugia y la destilacion.
- Soporte de conversacion multi-turno segun la etiqueta `conversational` del Hub.
- Atencion subcuadratica con complejidad reducida en las capas transplantadas, gracias a la atencion dispersa top-k inter-bloque.
- Compatibilidad con GQA y RoPE mediante adaptador.
- No se documentan capacidades de tool calling, function calling, agentes, vision, audio ni modo de razonamiento explicito (etiquetas think) en la informacion disponible.

## Casos de uso

- Investigacion sobre atencion subcuadratica: el checkpoint sirve como referencia empirica del impacto de sustituir atencion softmax completa por atencion jerarquica dispersa en un modelo de 0,5B, comparando la perplejidad de 399,26 frente a la linea base de 15,38.
- Estudio de tecnicas de destilacion de representaciones: la telemetria publicada (perplejidad cero-shot de 114.801,79 tras la cirugia y 399,26 tras dos etapas de destilacion) permite reproducir y comparar protocolos de alineacion de subespacios con backbone congelado.
- Prototipado de kernels CUDA/Triton: el dispatch de tres niveles (CUDA, Triton, PyTorch) y el adaptador GQA permiten validar implementaciones de atencion por bloques en GPUs de consumo.
- Experimentos de eficiencia en GPUs de 24 GB: el flujo completo de destilacion cabe en una RTX 3090 con cacheado offline de representaciones y 0 MB de VRAM para el profesor, lo que facilita repetir el experimento en hardware asequible.
- Evaluacion comparativa de topologias hibridas: la proporcion 3:1 (18 capas transplantadas frente a 6 anclas GQA) permite estudiar cuantas capas de atencion densa son necesarias para mantener la recuperacion contextual.
- Docencia y formacion: ejemplo reproducible de cirugia de atencion y destilacion en dos etapas sobre un modelo abierto con licencia MIT.

## Benchmarks y rendimiento

Resultados declarados por el autor en el `model-index` de la model card (no verificados):

| Metrica | Valor | Notas |
|---|---:|---|
| Perplejidad WikiText-2 post-KD | 399,26 | Split de validacion, `wikitext-2-raw-v1`, secuencia de 512 |
| Perplejidad del profesor (`Qwen/Qwen2.5-0.5B`) | 15,38 | Referencia GQA softmax exacta |
| Perplejidad cero-shot del estudiante pre-KD | 114.801,79 | Inmediatamente tras transplantar 18/24 capas |
| Delta absoluto de perplejidad | -114.402,54 | Cambio logrado por la destilacion |
| Reduccion relativa de perplejidad | 99,65 % | Recuperacion desde el pico post-cirugia |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: los pesos en FP16 ocupan aproximadamente 1,07 GB (1021,18 MB); el repositorio completo mide 1,3 GB. La VRAM total dependera de la longitud de contexto y del overhead de los kernels de atencion por bloques.
- GPU recomendadas: el autor verifico el entrenamiento y la evaluacion en una NVIDIA GeForce RTX 3090 de 24 GB. Por tamano, el modelo cabe en GPUs de consumo con 4 GB o mas en FP16.
- Cabe en GPU de consumo: si, previsiblemente en RTX 3060, RTX 3090, RTX 4070, RTX 4090 y similares; no se publican mediciones especificas por GPU.
- Opciones de despliegue: la libreria `neuralops` es la via documentada, con dispatch CUDA/Triton/PyTorch. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, y el operador `BlockTransformerHIBA` no forma parte de las implementaciones estandar de transformers.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Perplejidad WikiText-2 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `Hooshaai/qwen-2.5-0.5b-block-transformer-hiba-wikitext2` | 535M (494M base) | No disponible | 399,26 (validacion, seq. 512) | MIT | Hugging Face, libreria `neuralops` |
| `Qwen/Qwen2.5-0.5B` (modelo base) | 494M | 32.768 tokens (segun especificaciones de Qwen2.5, no verificado en la informacion proporcionada) | 15,38 (referencia del autor) | Apache 2.0 (segun el modelo base, no verificado en la informacion proporcionada) | Hugging Face, transformers |
| Otros modelos de 0,5B con atencion subcuadratica | No disponible | No disponible | No disponible | No disponible | No disponible |

La comparativa directa con el modelo base muestra una degradacion de perplejidad de 15,38 a 399,26, coherente con un experimento de investigacion sobre sustitucion de atencion y no con un modelo optimizado para calidad.

## Limitaciones y advertencias

- Brecha de calidad muy grande frente al modelo base: la perplejidad de 399,26 frente a 15,38 implica que la generacion de texto sera sustancialmente peor que la de `Qwen/Qwen2.5-0.5B`; no es adecuado para produccion sin una evaluacion exhaustiva.
- Solo ingles: el modelo declara el idioma `en`; no hay soporte multilingue documentado.
- Riesgo de alucinacion y de degeneracion textual elevado por la perdida de calidad tras la cirugia y la destilacion parcial.
- Dependencia de la libreria `neuralops`: el operador `BlockTransformerHIBA` y el adaptador no son compatibles con las implementaciones estandar de transformers, lo que limita las opciones de despliegue.
- Longitud de contexto no documentada; la evaluacion se realizo a 512 tokens y no hay datos sobre comportamiento a contextos mayores.
- Metricas no verificadas: el `model-index` marca la perplejidad como `verified: false`; los resultados proceden del autor.
- La model card esta parcialmente truncada en la informacion proporcionada (la descripcion de la etapa 2 de destilacion queda incompleta), por lo que el protocolo exacto de entrenamiento no es completamente auditable.
- Licencia MIT declarada, pero el enlace de licencia apunta al repositorio de NeuralOps; conviene verificar las condiciones del modelo base Qwen2.5-0.5B antes de un uso comercial.

## Enlaces

- Hugging Face: https://huggingface.co/Hooshaai/qwen-2.5-0.5b-block-transformer-hiba-wikitext2
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-0.5B
- Repositorio NeuralOps: https://github.com/tahamajs/NeuralOps
- Implementacion de `BlockTransformerHIBA`: https://github.com/tahamajs/NeuralOps/blob/main/neuralops/layers/adaptive/block_transformer_hiba.py
- Licencia: https://github.com/tahamajs/NeuralOps/blob/main/LICENSE
- Dataset WikiText-2: https://huggingface.co/datasets/Salesforce/wikitext
