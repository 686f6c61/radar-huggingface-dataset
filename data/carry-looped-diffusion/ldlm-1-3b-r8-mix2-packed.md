# carry-looped-diffusion/ldlm-1.3b-r8-mix2-packed

## Resumen

LDLM 1.3B r8 es un modelo de lenguaje de difusión enmascarada (masked diffusion language model) con arquitectura de transformer recurrente en profundidad (looped transformer), desarrollado por el usuario de Hugging Face `carry-looped-diffusion`. Su singularidad es que intercala un bloque recurrente de 8 capas que se itera una media de 8 veces entre un preludio de 8 capas y una coda de 8 capas, en lugar de apilar 24 capas planas. El modelo tiene 1.339.869.696 parámetros únicos y se entrenó sobre 104.000 millones de tokens con el objetivo de difusión enmascarada.

El objetivo declarado es experimental: comparar el efecto de la recurrencia en profundidad frente a un control no recurrente con idéntico número de parámetros, datos, presupuesto de tokens y optimizador. En GSM8K-CoT (8-shot, 1319 ítems) el modelo casi duplica la precisión del control no recurrente cuando se evalúa a su profundidad de entrenamiento (S=8), pero la ventaja desaparece a S=2. Es un artefacto de investigación, no un modelo listo para producción.

No es un modelo de `transformers`: requiere la librería `parcae_lm` y su configuración debe cargarse desde el `config.json` incluido, porque `causal` es `False` y construir la configuración por nombre haría que el modelo se ejecutase como un LM causal con degradación silenciosa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con bloque recurrente en profundidad (looped): 8 capas de preludio / 8 capas recurrentes / 8 capas de coda; RMSNorm, ReLU², RoPE, QK-norm, embeddings atados, sin sesgos |
| Parametros totales | 1.339.869.696 (únicos) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 2048 tokens (longitud de secuencia de entrenamiento) |
| Tipos de cuantizacion | no disponible (pesos publicados en fp32) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | `pytorch_model.bin` (fp32), `config.json`, `tokenizer.json`, `token_bytes.pt`; vocabulario de 32769 tokens (padded a 32832) |

## Arquitectura y entrenamiento

La arquitectura, denominada `parcae-xlarge-1_3b` (8 / 8 / 8), consta de un preludio de 8 capas, un bloque recurrente de 8 capas que se itera una media de 8 veces y una coda de 8 capas. Comparte hiperparámetros con el control no recurrente `gpt-xlarge-1_3b` (24 capas planas): `n_embd` de 1536, 12 cabezas de atención, dimensión intermedia de 6144, RMSNorm, activación ReLU², RoPE, QK-norm activado, embeddings atados y ausencia de sesgos. La diferencia de parámetros entre ambos es solo del 0,35 %. La configuración del bucle incluye `poisson-truncated-full` como esquema de muestreo por secuencia, inyección `diagonal`, inicialización de estado `like-init` y normalización de preludio activada. La profundidad media de retropropagación es 4.

El objetivo de entrenamiento es difusión enmascarada (MDM), no un LM autorregresivo de izquierda a derecha. Se entrenó sobre `mix2-fwe80-nem20-195b`, una mezcla de 80 % FineWeb-Edu y 20 % Nemotron, en una sola pasada y con concatenación y empaquetado, más un shard adicional de FineWeb-Edu. El presupuesto fue de 104.000 millones de tokens con longitud de secuencia 2048, batch global de 256 secuencias (micro-batch 8, acumulación de gradiente 1) y 198.363 pasos de optimizador. Se usó Muon + AdamW: AdamW con lr 6e-3 y Muon con lr 8e-3, betas (0.8, 0.95), epsilon 1e-10, weight decay 0.0 en AdamW, rampa de momento de Muon de 0.85 a 0.95 en 300 pasos con weight decay decaído de 0.2 a 0, y un schedule trapezoidal con 50 % de cooldown. Semilla 42. No se menciona RLHF ni DPO.

## Capacidades

- Generación de texto mediante decodificación por difusión enmascarada (pipeline `fill-mask`), no autorregresiva.
- Razonamiento matemático básico evaluado en GSM8K-CoT con cadena de pensamiento.
- Profundidad de cómputo configurable en inferencia mediante el número de iteraciones del bloque recurrente (S) y la convención de *carry* del estado del bucle entre pasos de denoising.
- Relleno de tokens enmascarados (fill-mask) como tarea nativa.
- No dispone de soporte declarado de tool calling, function calling, agentes, visión, audio ni modo de razonamiento explícito.
- Capacidades multilingües: no disponibles (idiomas no declarados en la model card).

## Casos de uso

- Investigación sobre recurrencia en profundidad: el modelo está diseñado para comparar arquitecturas looped frente a planas con parámetros y tokens idénticos, por lo que su uso principal es experimental en estudios de eficiencia de profundidad.
- Ablación de profundidad de cómputo en inferencia: permite evaluar el efecto de S (número de iteraciones del bucle) y de la convención *carry* sobre la precisión en tareas de razonamiento, con la advertencia de que ambos parámetros deben reportarse siempre.
- Experimentos de decodificación por difusión: sirve como banco de pruebas para estudiar pasos de denoising, `fill-mask` y estrategias de muestreo en modelos de difusión enmascarada.
- Reproducción de resultados de GSM8K-CoT: el checkpoint permite reproducir la comparación publicada frente al control no recurrente en los mismos 1319 ítems, incluyendo la prueba exacta de McNemar.
- Base para modelos derivados con annealing: dos descendientes (control y SCMDM) parten de este run en el paso 192.512, por lo que este checkpoint es el punto de partida para experimentos de annealing matemático.
- Estudio de estabilidad del estado recurrente: al no haber normalización en la ruta recurrente, el modelo permite analizar el crecimiento del estado del bucle a lo largo de las iteraciones y la saturación de la curva de no-reutilización alrededor de S=16.

## Benchmarks y rendimiento

GSM8K-CoT, 8-shot, 1319 ítems, 256 pasos de generación. `S` es el número de iteraciones del bucle en inferencia; *carry* indica si el estado del bucle se conserva entre pasos de denoising.

| Profundidad | Carry | Strict | Flexible |
|---|---|---|---|
| S=8 (profundidad de entrenamiento) | off | 5.00 | 6.75 |
| S=8 | on | 6.52 | 8.34 |
| S=2 | off | 1.74 | 2.43 |
| S=2 | on | 5.38 | 7.28 |
| Control no recurrente | — | 2.58 | 3.79 |

Prueba exacta de McNemar por pares contra el control no recurrente sobre los mismos 1319 ítems:

| Contraste | Δ (pp) | p exacta |
|---|---|---|
| S=8 carry off | +2.43 | 7.3e-04 |
| S=8 carry on | +3.94 | 3.3e-07 |
| S=2 carry off | −0.83 | 0.152 (no significativo) |

La ventaja sobre el control es dependiente de la profundidad: a S=8 casi duplica la precisión del control, pero a S=2 desaparece. No se han publicado resultados de benchmarks adicionales en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; con 1.339.869.696 parámetros en fp32 (pesos publicados), el checkpoint ocupa aproximadamente 5,4 GB en disco, por lo que la inferencia en fp32 requiere al menos ese espacio más la activación y el estado del bucle.
- GPU recomendadas: no disponibles en la información proporcionada.
- Compatibilidad con GPU de consumo: no confirmada; el tamaño de pesos en fp32 (unos 5,4 GB) sugiere que cabría en GPUs de consumo con 8-12 GB o más, pero no hay datos oficiales.
- Opciones de despliegue: la única vía documentada es `parcae_lm.from_pretrained(...)` con `device="cuda"`. No se mencionan vLLM, llama.cpp, Ollama ni TGI, y el modelo no es compatible con `transformers`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | GSM8K (strict, 8-shot) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LDLM 1.3B r8 (este modelo) | 1.339.869.696 | 2048 | 5.00 (S=8, carry off); 6.52 (S=8, carry on) | MIT | Hugging Face, requiere `parcae_lm` |
| MDM 1.3B mix2-packed (control no recurrente) | 1.335.146.496 | 2048 | 2.58 | MIT (según la model card) | Hugging Face, requiere `parcae_lm` |
| LDLM 1.3B control anneal s1337 | no disponible | no disponible | no disponible | no disponible | Hugging Face |
| LDLM 1.3B SCMDM concat anneal s1337 | no disponible | no disponible | no disponible | no disponible | Hugging Face |

Los tres modelos de la comparativa pertenecen a la misma familia y comparten procedencia de datos y configuración de entrenamiento; no se dispone de comparativas con modelos de difusión enmascarada de otros autores en la información proporcionada.

## Limitaciones y advertencias

- Artefacto de investigación, no un producto: sin instruction tuning, sin trabajo de seguridad y sin alineación.
- La precisión absoluta en GSM8K es baja en ambos brazos; la publicación está orientada al contraste entre looped y no looped, no a los números absolutos.
- No hay normalización en la ruta recurrente: el radio del estado es un punto fijo emergente y se espera que el estado del bucle crezca con las iteraciones.
- La profundidad no ayuda indefinidamente: en brazos relacionados, la curva de no-reutilización satura alrededor de S=16.
- `causal` es `False`: cargar el modelo construyendo la configuración por nombre en lugar de desde el `config.json` incluido lo ejecuta como LM causal, degradándolo sin lanzar errores; esto ha invalidado mediciones previas en esta familia de checkpoints.
- Los resultados son incompletos sin indicar S y la convención de *carry*; mezclar convenciones es una forma conocida de obtener cifras erróneas.
- La procedencia de datos implica atribución: FineWeb-Edu está bajo ODC-By 1.0 (requiere atribución) y el componente Nemotron está sujeto a los términos de NVIDIA; quien redistribuya los pesos o derivados debe mantener esas atribuciones.
- La arquitectura procede del código upstream Parcae (MIT, (c) 2026 Hayden Prairie); estos pesos se entrenaron de forma independiente y no son un release oficial de Parcae.
- Idiomas soportados no disponibles; no se declara cobertura multilingüe.
- No hay datos de cuantización ni de despliegue en motores de inferencia estándar.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/carry-looped-diffusion/ldlm-1.3b-r8-mix2-packed
- Control no recurrente: https://huggingface.co/carry-looped-diffusion/mdm-1.3b-mix2-packed
- Descendiente control anneal: https://huggingface.co/carry-looped-diffusion/ldlm-1.3b-control-anneal-s1337
- Descendiente SCMDM concat anneal: https://huggingface.co/carry-looped-diffusion/ldlm-1.3b-scmdm-concat-anneal-s1337
