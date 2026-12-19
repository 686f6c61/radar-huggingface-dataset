# MATLOWAI/kvbridge-gemma4-12b-to-31b-x5v2

## Resumen

KVBridge Audio + Code KV Adapter (identificador `MATLOWAI/kvbridge-gemma4-12b-to-31b-x5v2`) es un adaptador de pesos publicado por MATLOWAI que actúa como puente de caché KV entre dos modelos de la familia Gemma 4: transfiere la caché KV global de `google/gemma-4-12B-it-qat-w4a16-ct` a `google/gemma-4-31B-it-qat-w4a16-ct`, de modo que un modelo de 31B sin codificador de audio nativo pueda "escuchar" audio hablado y recuperar bloques de código largos sin transcripción intermedia ni tokens de audio enviados al modelo grande.

El mecanismo combina un ancla Ridge congelada (`cb_weights_qat_matched.safetensors`, 480,16 MiB, 4 tensores FP32) con un delta de proyector lineal entrenado con replay mixto (125,9M de parámetros) y un Glue LoRA con compuerta de rango 4 (1,74M de parámetros). El adaptador se distribuye en formato `safetensors` sin pickle, con 80 tensores y 243,48 MiB en `model.safetensors`, y una compuerta (`gate = 0.0`) que permite desactivar el puente por completo con una deriva KL de 0,00000000 sobre cargas de texto y código.

Su relevancia radica en que propone una vía alternativa al ajuste fino multimodal masivo: reutilizar la geometría compartida de 10 capas de atención global entre los dos modelos de la familia en lugar de entrenar un codificador de audio desde cero. La model card documenta tanto resultados favorables (97,92% de recuperación literal limpia, 83,33% de QA técnica abierta, 92,7% en recuperación de código) como fallos explícitos en escenarios entre familias y entre generaciones distintas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador de puente de caché KV (proyector lineal + Glue LoRA con compuerta r=4) sobre la familia Gemma 4; los modelos base son transformers multimodales con 10 capas de atención global |
| Parametros totales | No disponible como cifra única del adaptador; se documentan 125,9M en el delta del proyector y 1,74M en el Glue LoRA, más un ancla Ridge congelada de 4 tensores FP32 |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No disponible de forma explícita; la model card menciona ventanas de 2k, 4k, 8k y un relé de 16,2k tokens |
| Tipos de cuantizacion | Los modelos base son QAT w4a16 (`qat-w4a16-ct`); el adaptador se distribuye en FP32/BF16 según tensor (ancla en FP32) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | `safetensors` (sin pickle): `model.safetensors` (243,48 MiB, 80 tensores) y `cb_weights_qat_matched.safetensors` (480,16 MiB, 4 tensores FP32) |

## Arquitectura y entrenamiento

El adaptador explota que `Gemma-4-12B-QAT` y `Gemma-4-31B-QAT` comparten tokenizador y geometría de familia, incluidas 10 capas de atención global. Para cada una de esas 10 capas objetivo se construye una ventana con k=6 capas fuente del modelo de 12B, y se proyectan las claves y valores (`Wk`, `Wv`, `bk`, `bv`) hacia el espacio del modelo de 31B. La reconstrucción de pesos efectivos se hace sumando el ancla congelada (`Wk_base + dWk`, etc.), de modo que el adaptador no necesita almacenar los pesos completos del proyector.

Sobre esa proyección se añade un Glue LoRA con compuerta de rango 4 en las proyecciones `q_proj` y `o_proj` de las capas globales, con parámetros `adapter_state.L{gl}.{q_proj,o_proj}.lora_{A,B}`. La compuerta permite anular el puente: con `gate = 0.0` el modelo de 31B recupera su comportamiento original con deriva KL exacta de 0,00000000. El entrenamiento del delta se realizó con replay mixto y el ancla Ridge se mantiene congelada como referencia estable. La model card no detalla el número de tokens de entrenamiento ni la composición del dataset.

## Capacidades

- Recuperación literal de audio hablado: 97,92% de recall verbatim limpio y 83,33% en QA técnica abierta, con 0,00 pp de caída por ruido de ventilador de PC hasta +6 dB.
- Recuperación de código de contexto largo: 92,7% en modo estándar y 89,6% en modo Needle-Free SWA sobre bloques de 2k, 4k y 8k tokens.
- Relé multi-modelo sin entrenamiento adicional: 96,9% (31/32) de recall hablado a 16,2k tokens, cuatro veces su horizonte de entrenamiento.
- Inyección directa de caché KV: no requiere transcripción de voz a texto ni envío de tokens de audio al modelo de 31B.
- Desactivación exacta del puente mediante `gate = 0.0`, con deriva KL nula sobre texto y código.
- Compatibilidad estricta con la familia Gemma 4 (12B a 31B); no está diseñado para acoplarse a otros modelos como Qwen4-35B-A3B.
- Soporte de etiquetas think: no disponible en la información proporcionada.
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Capacidades multilingües: no disponibles en la información proporcionada.

## Casos de uso

- Asistentes de voz sin transcripción intermedia: el adaptador permite que un modelo de 31B sin codificador de audio procese voz directamente desde la caché KV del modelo de 12B, preservando prosodia y tono que se perderían en una cascada de speech-to-text.
- Análisis de llamadas en entornos ruidosos: con 0,00 pp de caída hasta +6 dB de ruido de ventilador, es adecuado para centros de atención telefónica o grabaciones de campo donde el audio no es limpio.
- Revisión de código en contextos largos: la recuperación de bloques de 8k tokens con 92,7% de precisión permite auditar ficheros extensos o parches sin truncar el contexto.
- Relé multi-modelo para documentación técnica: el encadenamiento con bloques externos de código a 16,2k tokens (96,9% de recall) sirve para pipelines que combinan varias fuentes de contexto.
- Investigación en acoplamiento de caché KV: el adaptador es un caso de estudio reproducible de transferencia entre escalas dentro de una misma familia, con métricas honestas de fallo entre familias.
- Evaluación de robustez y ruido: los resultados documentados con placebo de audio barajado (0%) permiten usarlo como banco de pruebas para detectar si un sistema multimodal depende realmente del audio.
- Despliegue con degradación controlada: la compuerta `gate = 0.0` permite desactivar el puente en producción sin cambiar de checkpoint si se detectan anomalías.

## Benchmarks y rendimiento

| Metrica | Resultado |
|---|---|
| Recuperación verbatim limpia (C1) | 97,92% |
| QA técnica abierta (C2) | 83,33% |
| Caída por ruido de ventilador hasta +6 dB | 0,00 pp |
| Placebo con audio barajado | 0% |
| Recuperación de código 2k/4k/8k (estándar) | 92,7% |
| Recuperación de código Needle-Free SWA | 89,6% |
| Relé multi-modelo a 16,2k tokens | 96,9% (31/32) |
| Deriva KL con `gate = 0.0` | 0,00000000 |
| NaN/Inf en pesos | 0 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. Los datos anteriores son métricas internas del autor sobre tareas de recuperación de audio y código.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma directa; el adaptador ocupa 243,48 MiB (`model.safetensors`) más 480,16 MiB del ancla (`cb_weights_qat_matched.safetensors`), aproximadamente 0,72 GiB en disco, a los que hay que sumar los modelos base de 12B y 31B en cuantización QAT w4a16.
- GPU recomendadas: no disponibles en la información proporcionada; por el tamaño de los modelos base, se requiere hardware capaz de alojar simultáneamente el modelo de 12B y el de 31B.
- Cabe en GPU de consumo: no disponible; la información no especifica el hardware de referencia.
- Opciones de despliegue: la model card referencia el runtime compilado `matlowai/hyperflare-inference`; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles para este adaptador; la model card cita cifras de otro modelo distinto (PlatoEar) que no deben atribuirse a este.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| KVBridge Gemma-4 12B a 31B (este) | Delta de 125,9M + LoRA de 1,74M + ancla de 4 tensores | 2k a 16,2k tokens documentados | Puente de caché KV intra-familia | Apache 2.0 | Hugging Face, 0 descargas |
| PlatoEar (MOSS-0.6B a Qwen4-35B) | 52 MB | No disponible | Audio neural directo sobre Qwen4-35B-A3B | No disponible | Hugging Face |
| Gemma-4-31B-it-qat-w4a16-ct (base) | Modelo base de 31B | No disponible | Modelo multimodal nativo | Apache 2.0 | Hugging Face |
| MOSS-Audio-8B (Qwen3) | No disponible | No disponible | Audio sobre familia Qwen3 | No disponible | No disponible |

La comparativa con modelos de la misma categoría (adaptadores de caché KV) es limitada porque no se han identificado alternativas públicas equivalentes en la información proporcionada.

## Limitaciones y advertencias

- Frontera de familia estricta: el adaptador solo funciona entre `Gemma-4-12B-QAT` y `Gemma-4-31B-QAT`; no se acopla a Qwen4-35B-A3B ni a otras familias.
- Fallo documentado entre familias: los puentes lineales y no lineales (SwiGLU de 301,7M + Q-Former) de MOSS-Audio-8B (Qwen3) a Gemma-4-31B obtuvieron 0% en C1 y 25,0%-33,3% en C2 SA.
- Fallo documentado entre generaciones con pocos datos: el puente de 147M de MOSS-Audio-8B a Qwen4-35B-A3B no logró decodificación léxica específica por clip (Wilcoxon p = 0,1731).
- Estado alfa: la propia model card se etiqueta como "Alpha Direct Neural Audio Organ" y advierte de sus límites.
- Riesgo de alucinación: no cuantificado en la información disponible; el placebo con audio barajado (0%) sugiere que el puente no inventa recuperación cuando no hay señal, pero no se reportan tasas de alucinación en generación abierta.
- Idiomas soportados: no disponibles, lo que impide garantizar cobertura multilingüe.
- Restricciones de licencia: Apache 2.0 sin addenda de usos prohibidos, según la model card, tanto para los checkpoints base como para los pesos del puente.
- Dependencia de runtime propio: el despliegue se apoya en `matlowai/hyperflare-inference`, lo que limita la portabilidad a stacks estándar.
- Sin verificación de parámetros: el recuento de parámetros del repositorio no está verificado y no debe usarse para inferir tamaño de pesos ni VRAM.

## Enlaces

- Hugging Face: https://huggingface.co/MATLOWAI/kvbridge-gemma4-12b-to-31b-x5v2
- Modelo base 12B: https://huggingface.co/google/gemma-4-12B-it-qat-w4a16-ct
- Modelo base 31B: https://huggingface.co/google/gemma-4-31B-it-qat-w4a16-ct
- Runtime de inferencia: https://github.com/matlowai/hyperflare-inference
- Adaptador relacionado (PlatoEar): https://huggingface.co/MATLOWAI/platoear-moss-to-qwen4-35b
