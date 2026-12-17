# ameyades/sdar-dloop-b32-gsm8k-unlooped-matched-step50

## Resumen

`ameyades/sdar-dloop-b32-gsm8k-unlooped-matched-step50` es un adaptador LoRA de rango 32 entrenado sobre el modelo base `JetLM/SDAR-1.7B-Chat-b32`, un modelo de difusion por bloques (block-diffusion, `dllm`) de 2.043.409.408 parametros orientado a generacion de texto. El autor, `ameyades`, lo publica como experimento de control dentro de una serie de pruebas sobre tecnicas de "looping" y adaptacion con GRPO: este checkpoint concreto aplica los 42 modulos LoRA sobre las capas 14-19 en una unica pasada (pass-0), sin bucles adicionales, y con un optimizador ajustado a ese regimen (learning rate 2e-5 y luego 1.5e-5, peso KL de 0.04, 50 pasos sobre GSM8K).

El interes del modelo es fundamentalmente de investigacion: sirve como referencia para comparar el efecto de aplicar LoRA con y sin bucles iterativos sobre un backbone de difusion por bloques, midiendo la degradacion respecto al modelo congelado en tareas de razonamiento matematico. Segun la model card, el KL se mantuvo en 0.0004, el rendimiento en GSM8K (avg@3) fue del 70.66% frente al 71.90% del modelo congelado, y en MATH-500 se obtuvo un 48.67% avg@3.

Es un artefacto muy reciente (creado y actualizado el 17 de diciembre de 2026) con cero descargas y cero likes en el Hub, sin licencia ni idiomas declarados, y sin una model card extensa mas alla de la descripcion del experimento y del protocolo de evaluacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Block-diffusion (`dllm`, `sdar_dloop`), transformer de difusion por bloques con LoRA de rango 32 en capas 14-19 |
| Parametros totales | 2.043.409.408 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; no se documentan cuantizaciones) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (libreria `transformers`) |

## Arquitectura y entrenamiento

El modelo base es `JetLM/SDAR-1.7B-Chat-b32`, un modelo de difusion por bloques con tamano de bloque 32 (`b32`), etiquetado en el Hub como `dllm` y `block-diffusion`. Sobre ese backbone se anaden 42 modulos LoRA de rango 32 en las capas 14 a 19. En este checkpoint (`unlooped-matched-step50`) los modulos se aplican unicamente en la pasada pass-0, sin bucles adicionales, como control frente a variantes con loop. El entrenamiento usa GRPO (tag `grpo`) con 50 pasos sobre GSM8K, learning rate 2e-5 seguido de 1.5e-5 y peso KL de 0.04; el KL final reportado es 0.0004.

El protocolo de evaluacion oficial del autor usa bloque 32, 32 pasos de denoising, estrategia `low_confidence_dynamic` con umbral 0.90, 2.000 tokens nuevos, temperatura 1.0, top-p 1.0, top-k 0, 3 muestras, respuesta estricta en `\boxed{}` y semilla 42. La metrica principal es avg@3 sobre el conjunto de test completo de GSM8K (1.319 problemas). No se documentan datos sobre tokens de entrenamiento del backbone, composicion del dataset ni tecnicas adicionales como decodificacion especulativa o atencion lineal.

## Capacidades

- Generacion de texto conversacional (tag `conversational`), heredada del modelo base de chat.
- Razonamiento matematico: entrenado especificamente sobre GSM8K y evaluado tambien en MATH-500.
- Generacion por difusion por bloques (`block-diffusion`) con denoising iterativo de 32 pasos y estrategia de seleccion dinamica por baja confianza.
- Soporte de tool calling / function calling: no disponible en la informacion.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion.
- Capacidades multilingues: no disponible (idiomas no declarados).
- Capacidades especiales (modo thinking, vision, audio): no disponibles; el modelo es solo de texto.

## Casos de uso

- Investigacion sobre LoRA en modelos de difusion por bloques: comparar este checkpoint "unlooped" con variantes con loop para aislar el efecto de los bucles en el rendimiento de razonamiento.
- Reproduccion de experimentos GRPO: servir como referencia de un regimen concreto (50 pasos, lr 2e-5/1.5e-5, KL 0.04) y protocolo de evaluacion fijo (bloque 32, 32 pasos de denoising, semilla 42).
- Evaluacion de degradacion por adaptacion: medir la brecha entre el backbone congelado (71.90% en GSM8K avg@3) y el adaptador (70.66%) para calibrar cuanta capacidad se pierde al aplicar LoRA.
- Estudio de estrategias de denoising: usar el checkpoint con `low_confidence_dynamic` y umbral 0.90 para analizar el comportamiento de la seleccion de tokens en tareas de matematicas.
- Base para fine-tuning posterior: al ser un LoRA de rango 32 sobre un backbone de 2.043 millones de parametros, puede reutilizarse como punto de partida en experimentos de adaptacion sobre otros datasets.
- Prototipado de generacion de texto con modelos de difusion: validar pipelines de inferencia `transformers` con modelos `dllm` en entornos de investigacion.

## Benchmarks y rendimiento

| Benchmark | Metrica | Este modelo | Backbone congelado |
|---|---|---|---|
| GSM8K (test completo, 1.319 problemas) | avg@3 | 70.66% | 71.90% |
| MATH-500 | avg@3 | 48.67% | no disponible |
| KL respecto al backbone | KL | 0.0004 | no aplica |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 2.043.409.408 parametros en safetensors (repo de 4.1 GB), en precision completa se situaria en torno a 4 GB de pesos mas overhead de activaciones y KV cache, pero no se documentan mediciones.
- GPU recomendadas: no disponible.
- Encaje en GPU consumer: no confirmado en la informacion; por tamano de pesos seria plausible en GPU de 8-16 GB en precision reducida, pero no hay datos del autor.
- Opciones de despliegue: libreria `transformers` (tag `endpoints_compatible`); no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | GSM8K avg@3 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ameyades/sdar-dloop-b32-gsm8k-unlooped-matched-step50 | 2.043.409.408 | no disponible | 70.66% | no disponible | Hugging Face (0 descargas) |
| JetLM/SDAR-1.7B-Chat-b32 (backbone congelado) | no disponible en esta ficha | no disponible | 71.90% | no disponible | Hugging Face |
| Otros modelos de difusion por bloques de ~1.7B-2B | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos suficientes para comparar con alternativas de la misma categoria mas alla del propio backbone.

## Limitaciones y advertencias

- Licencia no declarada: no se puede asumir uso comercial permitido; hay que consultar con el autor o el modelo base.
- Idiomas no declarados: no hay garantia de soporte multilingue.
- Modelo experimental de investigacion: 0 descargas y 0 likes, sin validacion de la comunidad.
- Entrenado solo 50 pasos sobre GSM8K: el alcance de la adaptacion es muy limitado y especifico de matematicas.
- Ligera degradacion respecto al backbone congelado en GSM8K (70.66% frente a 71.90%).
- Riesgo de alucinacion no cuantificado en la informacion disponible.
- Sesgos conocidos: no disponibles.
- Longitud de contexto no documentada, lo que impide planificar cargas de contexto largo.
- Depende de un backbone concreto (`JetLM/SDAR-1.7B-Chat-b32`) y de la libreria `transformers`; no hay evidencia de compatibilidad con otros runtimes.
- El protocolo de evaluacion es muy especifico (bloque 32, 32 pasos de denoising, umbral 0.90, semilla 42); resultados fuera de ese regimen pueden diferir.

## Enlaces

- Hugging Face: https://huggingface.co/ameyades/sdar-dloop-b32-gsm8k-unlooped-matched-step50
- Modelo base: https://huggingface.co/JetLM/SDAR-1.7B-Chat-b32
