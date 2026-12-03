# glitch401/gemma-4-E4B-terse

## Resumen

`gemma-4-E4B-terse` es un adaptador LoRA de rango 8 publicado por el usuario glitch401 sobre el modelo base `google/gemma-4-E4B-it`. No se trata de un modelo entrenado de forma convencional: es una edición de pesos en espacio de pesos (weight-space programming) que modifica un único tensor, `model.language_model.layers.23.mlp.down_proj.weight`, para que el modelo responda a problemas de GSM8K con aproximadamente un 12 % menos de tokens de salida sin degradar la precisión en el conjunto de prueba sellado. La edición no emplea entrenamiento ni gradientes: es una dirección medida a partir de las propias activaciones del modelo y exportada como LoRA a partir del delta en coma flotante.

El adaptador ocupa unos 400 KB y se distribuye tanto en formato PEFT (safetensors) para vLLM o PEFT sobre el base en bf16, como en GGUF LoRA para llama.cpp sobre el GGUF cuantizado del modelo base. La relevancia de esta ficha no reside en su rendimiento bruto, sino en su valor como artefacto reproducible de interpretabilidad y edición de pesos: incluye un manifiesto con SHA-256 de cada factor, el rango solicitado y el residuo de reconstrucción (3,8e-8), además de una validación frente a 20 controles aleatorios de norma equivalente.

El propio autor advierte de que un simple system prompt ("Be concise.") supera al adaptador en ahorro de tokens (185 frente a 48 tokens por ítem) y en ganancia de precisión (+3,04 frente a +1,52 puntos). Por tanto, debe evaluarse como una demostración medida y reproducible de edición de pesos, no como la mejor vía para acortar respuestas en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer Gemma 4 E4B-it; edición de un único tensor (`layers.23.mlp.down_proj.weight`) |
| Parametros totales | 102.400 (adaptador LoRA; el modelo base no se incluye en el repo) |
| Parametros activos | no disponible (el base es Gemma 4 E4B-it; no se detalla si es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF LoRA para usar sobre `gemma-4-E4B-it-Q4_K_M.gguf`; base en bf16 para PEFT/vLLM |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 (con enlace a la licencia de Gemma 4 de Google) |
| Formato de pesos | safetensors (PEFT) y GGUF (LoRA) |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 8 (`r = lora_alpha = 8`) que modifica exclusivamente la matriz `down_proj` de la capa 23 del modelo de lenguaje del base Gemma 4 E4B-it. La capa 23 se seleccionó mediante una "direction gate" sobre las activaciones de prompt, y la intensidad de la edición (0,05) se eligió en un barrido de 7 valores con 2 controles aleatorios sobre un split de desarrollo de MATH-500. Un único candidato pasó a confirmación y test.

No hubo entrenamiento ni cálculo de gradientes. La edición es una modificación guionizada del espacio de pesos a lo largo de una dirección medida desde las activaciones del propio modelo, exportada después como LoRA a partir del delta en float. El residuo de reconstrucción es 3,8e-8 y el valor de cribado de norma es 7,149 (límite 28,596). La validación se realizó con la puerta astro-weights 0.3 frente a 20 controles aleatorios de norma equivalente y un split de test sellado puntuado una sola vez (veredicto `confirmed`). El manifiesto `astro_manifest.json` recoge los SHA-256 de cada factor, el rango solicitado y el residuo.

## Capacidades

- Generación de texto y razonamiento matemático heredados del base Gemma 4 E4B-it (GSM8K, MMLU-Pro, ARC-Challenge).
- Seguimiento de instrucciones verificable (IFEval), con una ligera pérdida respecto al base.
- Reducción del número de tokens de salida en tareas de texto libre (7 % a 14 % menos en tres de las cuatro tareas evaluadas).
- Compatible con tool calling, agentes y razonamiento multietapa en la medida en que lo sea el modelo base (no se documentan capacidades adicionales propias del adaptador).
- Capacidades multilingües: no documentadas específicamente para el adaptador.
- No añade visión, audio ni modo thinking propio; la evaluación se realizó con el chat template y thinking desactivado.

## Casos de uso

- Investigación en interpretabilidad y edición de pesos: sirve como caso reproducible para estudiar cómo una dirección medida en el espacio de activaciones se traduce en un cambio de comportamiento (menos tokens) con un coste medible en una tarea (ARC-Challenge).
- Validación de pipelines de edición de pesos: el manifiesto con SHA-256, rango y residuo de reconstrucción permite verificar la integridad y reproducibilidad del artefacto en entornos de investigación.
- Experimentos controlados de concisión: comparar el efecto del adaptador frente a un system prompt ("Be concise.") en el mismo split, útil para estudios de coste-beneficio entre intervención en pesos e intervención en prompt.
- Despliegue ligero con llama.cpp: cargar el LoRA GGUF sobre `gemma-4-E4B-it-Q4_K_M.gguf` en hardware de consumo para experimentar con respuestas más cortas en tareas matemáticas.
- Integración en vLLM o PEFT: servir el adaptador sobre el base en bf16 para evaluar latencia y throughput con menos tokens generados en cargas de razonamiento matemático.
- Docencia y divulgación: ejemplo práctico de LoRA de rango 8 y de edición de un solo tensor con controles aleatorios y split sellado, adecuado para explicar metodología de evaluación rigurosa.

## Benchmarks y rendimiento

Resultados declarados por el autor (lm-evaluation-harness 0.4.13), comparando base + adaptador frente al base sin editar en el mismo setup. Todos los valores están marcados como no verificados (`verified: false`).

| Benchmark | Base + adaptador | Base sin editar | Diferencia |
|---|---|---|---|
| GSM8K (zero-shot CoT), exact_match | 76,88 | 75,89 | +0,99 |
| MMLU-Pro (5-shot CoT), exact_match | 67,50 | 66,95 | +0,55 |
| IFEval, prompt_level_strict_acc | 86,14 | 87,06 | −0,92 |
| ARC-Challenge, exact_match | 84,22 | 85,84 | −1,62 (IC 95 % −2,99 a −0,26) |

El autor señala que el adaptador generó entre un 7 % y un 14 % menos de tokens en las tres tareas de texto libre sin cambio medido de precisión, y que perdió 1,62 puntos en ARC-Challenge. No se han publicado resultados de benchmarks adicionales en la información disponible.

## Requisitos de hardware

- El adaptador pesa unos 400 KB; los requisitos reales vienen determinados por el modelo base Gemma 4 E4B-it.
- VRAM estimada para inferencia: no disponible en la información proporcionada (depende de la cuantización del base; el GGUF de referencia es Q4_K_M).
- GPU recomendadas: no especificadas por el autor. Para el base en bf16 se requiere hardware con memoria suficiente para un modelo de la familia E4B; para el GGUF Q4_K_M puede ejecutarse en GPU de consumo.
- Despliegue: PEFT o vLLM sobre el base en bf16; llama.cpp con el LoRA GGUF sobre `gemma-4-E4B-it-Q4_K_M.gguf` (revisión `bfc15c38` de `unsloth/gemma-4-E4B-it-GGUF`).
- Latencia y throughput: no disponibles. El ahorro de tokens de salida (7 % a 14 % en texto libre) puede reducir el tiempo de generación, pero no se aportan cifras.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|---|
| glitch401/gemma-4-E4B-terse | LoRA de edición de pesos sobre Gemma 4 E4B-it | 102.400 (adaptador) | no disponible | Apache 2.0 | Menos tokens en GSM8K; pierde 1,62 pts en ARC-Challenge |
| google/gemma-4-E4B-it (base sin editar) | Modelo base | no disponible | no disponible | Licencia Gemma 4 | Referencia de comparación en todos los benchmarks |
| Gemma 4 E4B-it + system prompt "Be concise." | Intervención en prompt | no aplica | no disponible | Licencia Gemma 4 | +3,04 pts de precisión y 185 tokens ahorrados por ítem frente a 48 del adaptador |

No se dispone de datos de otros adaptadores comparables de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- El propio autor indica que un system prompt ("Be concise.") supera al adaptador tanto en precisión como en ahorro de tokens; el adaptador no es la mejor opción para acortar respuestas.
- Pérdida medida de 1,62 puntos en ARC-Challenge (IC 95 % −2,99 a −0,26), lo que indica una degradación real en razonamiento científico de opción múltiple.
- Ligera caída en IFEval (−0,92 puntos), que afecta al seguimiento estricto de instrucciones.
- Los resultados de benchmarks están declarados por el autor y no verificados de forma independiente (`verified: false`).
- Es un derivado comunitario no oficial, sin afiliación ni respaldo de Google.
- La licencia del adaptador es Apache 2.0, pero el uso del modelo base está sujeto a la licencia de Gemma 4 de Google, que debe revisarse para uso comercial.
- Idiomas soportados y longitud de contexto no documentados para el adaptador.
- Riesgo de alucinación y sesgos: no documentados específicamente; se heredan los del modelo base.
- El adaptador modifica un único tensor de la capa 23; su efecto está acotado a la tarea y configuración evaluadas (chat template, thinking desactivado, instrucción `\boxed{}`).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/glitch401/gemma-4-E4B-terse
- LoRA GGUF: https://huggingface.co/glitch401/gemma-4-E4B-terse/blob/main/gemma-4-E4B-terse-lora.gguf
- Modelo base: https://huggingface.co/google/gemma-4-E4B-it
- GGUF del base: https://huggingface.co/unsloth/gemma-4-E4B-it-GGUF
- Herramienta astro-weights: https://github.com/astro-weights/astro-weights
- Licencia Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license
- Sección de evaluación: https://huggingface.co/glitch401/gemma-4-E4B-terse#standard-benchmarks-lm-evaluation-harness
