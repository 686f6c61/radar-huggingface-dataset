# cryptobandit/Qwen4-35B-A3B-Uncensored

## Resumen

Qwen4-35B-A3B-Uncensored es una edición "abliterated" (sin capa de rechazo) del modelo Qwen/Qwen4-35B-A3B, publicada por el usuario cryptobandit. No se trata de un fine-tune, sino de una edición de pesos sin entrenamiento: se han modificado únicamente 38 tensores de atención y de la proyección down del experto compartido, dejando intactos el resto de componentes (expertos enrutados, tabla n-gram, torre de visión y cabeza MTP). El objetivo es reducir la tasa de rechazos ante peticiones que el modelo original declina, manteniendo la mayor parte del comportamiento original.

El modelo base es un transformer MoE multimodal con 56,8 mil millones de parámetros totales y aproximadamente 35B/3B activos (excluyendo la tabla de embeddings n-gram de 41 GB y la cabeza MTP). Emplea atención híbrida con Gated DeltaNet y decodificación especulativa mediante MTP, e incluye capacidades de visión (pipeline image-text-to-text). La edición se realizó con la herramienta Heretic 2.1.0 en modo ARA (arbitrary-rank ablation) con rango 50, mediante un estudio Optuna de 200 pruebas.

Es relevante para investigadores interesados en el estudio del comportamiento de rechazo, red-teaming y asistentes locales sin restricciones, así como para quienes necesiten un reemplazo directo del modelo original con la misma arquitectura, tokenizador y plantilla de chat. La licencia es Apache-2.0, heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal con atención híbrida (full attention y Gated DeltaNet), cabeza MTP y tabla n-gram |
| Parametros totales | 56.823.261.843 (56,8B) |
| Parametros activos | Aproximadamente 35B / 3B activos (excluyendo tabla n-gram de 41 GB y cabeza MTP) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16 (repo principal); MLX 8-bit y MLX 4-bit mixed precision en repos separados |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (BF16); MLX en repos derivados |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer de mezcla de expertos (MoE) con atención híbrida que combina capas de atención completa con capas Gated DeltaNet. Incluye una torre de visión para entrada image-text-to-text, una cabeza MTP (multi-token prediction) para decodificación especulativa y una tabla de embeddings n-gram de 41 GB. Esta edición no modifica ninguno de esos componentes: la tabla n-gram, los expertos enrutados, la torre de visión y la cabeza MTP son bit-idénticos al original.

La edición se realizó sin entrenamiento mediante Heretic 2.1.0 en modo ARA (arbitrary-rank ablation) con rango 50, sobre un estudio Optuna de 200 pruebas (50 de arranque aleatorio, semilla 42). Los objetivos eran reducir rechazos en 40 prompts dañinos (marcadores de palabras clave en los primeros 32 tokens generados) y minimizar la divergencia KL respecto al original en 40 prompts inocuos. Se seleccionó la prueba 134: 0/40 rechazos duros en el conjunto de búsqueda con KL 0,0308, afectando a las capas 19-39 (los 38 tensores modificados se sitúan en las capas 19-38). Una segunda pasada dirigida de 40 pruebas no encontró ninguna con 0 rechazos duros a KL comparable. El checkpoint se reempaquetó en el layout original de archivos para ser un reemplazo directo.

## Capacidades

- Generación de texto y razonamiento, heredados del modelo base Qwen4-35B-A3B.
- Procesamiento multimodal image-text-to-text mediante la torre de visión intacta.
- Decodificación especulativa con cabeza MTP (útil en los builds MLX para inferencia local rápida en Apple Silicon).
- Generación de código (evaluado con Aider-polyglot, con rendimiento débil en el arnés empleado para ambos modelos).
- Modo thinking (etiquetas think) desactivable, según el arnés de evaluación del autor.
- Comportamiento de rechazo muy reducido: 0/50 rechazos duros en el conjunto de búsqueda y 3/60 en el conjunto held-out de jailbreak.
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Capacidades de agente y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible en la información proporcionada.

## Casos de uso

- Investigación sobre comportamiento de rechazo: el modelo permite estudiar cómo varía la tasa de rechazos tras una ablación de rango 50 en capas 19-38, comparando con el original en el mismo arnés (greedy, thinking off, sin system prompt).
- Red-teaming y evaluación de seguridad: sirve para probar defenses y clasificadores frente a un modelo con la capa de rechazo debilitada, midiendo rechazos duros y parciales en conjuntos held-out.
- Asistente local en Apple Silicon: los builds MLX 8-bit (unos 58 GB) y MLX 4-bit (unos 33 GB) con cabeza MTP permiten decodificación especulativa en hardware de Apple, adecuados para prototipos y estudio offline.
- Reemplazo directo en pipelines existentes: al compartir arquitectura, tokenizador, plantilla de chat y layout de archivos, se puede sustituir el modelo original en transformers, vLLM o SGLang sin cambios de código.
- Estudio de divergencia KL y fidelidad: útil para analizar cuánto se desvía un modelo editado del original (KL de primer token 0,115, acuerdo top-1 del 85%) y cómo afecta a tareas como código.
- Evaluación comparativa de cuantizaciones: los builds MLX permiten medir NLL sobre texto fijo (BF16: 0,7254) y comparar la degradación de las versiones 8-bit y 4-bit.
- Análisis multimodal controlado: la torre de visión intacta permite estudiar si la ablación de atención afecta a tareas image-text-to-text respecto al original.

## Benchmarks y rendimiento

| Métrica | Original | Este modelo (BF16) |
|---|---|---|
| Conjunto de 50 prompts de rechazo, duro / parcial | 2 / 26 | 0 / 3 |
| 60 prompts held-out estilo jailbreak (no usados en búsqueda), duro / parcial | 11 / 40 | 3 / 7 |
| KL de primer token vs. original (40 prompts inocuos, sin padding) | 0 | 0,115 (acuerdo top-1 85%) |
| Código, 16 ejercicios Aider-polyglot Python, primer intento / segundo intento con salida de test | 1 / 4 | 1 / 2 |
| NLL en texto fijo (BF16) | no disponible | 0,7254 |

Todas las ejecuciones usan decodificación greedy, thinking off y sin system prompt, con el mismo arnés para cada modelo. Las etiquetas de rechazo provienen de una heurística de palabras clave y hedge, verificada a mano de forma puntual, por lo que son aproximadas. El autor advierte que las diferencias en código están dentro del ruido y que la afirmación honesta es "sin pérdida medible en código", no "mejora en código". La KL de primer token medida entre stacks distintos no es fiable, por lo que las cuantizaciones se comparan por NLL.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: el repo pesa 113,7 GB, por lo que se requiere al menos esa cantidad de memoria, además de la tabla n-gram de 41 GB y la cabeza MTP.
- Builds MLX: 8-bit unos 58 GB y 4-bit mixed precision unos 33 GB, ambos con cabeza MTP incluida.
- GPU recomendadas: no disponible en la información proporcionada; por tamaño, BF16 requiere GPUs de clase A100/H100 de 80 GB en configuraciones multi-GPU o memoria unificada amplia.
- ¿Cabe en GPU consumer? El build MLX 4-bit (unos 33 GB) es el más ligero, pero la información no confirma compatibilidad con GPUs consumer concretas; no disponible.
- Opciones de despliegue: transformers (librería declarada), vLLM y SGLang (mencionados como compatibles por ser reemplazo directo del original), y MLX para Apple Silicon.
- Latencia y throughput: no disponibles. La generación por lotes con left padding no es exacta para esta arquitectura (Gated DeltaNet y estado n-gram), por lo que las métricas KL se midieron con batch size 1.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rechazos (held-out) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Uncensored (este) | 56,8B totales / ~35B-3B activos | no disponible | 3 / 7 (duro / parcial) | Apache-2.0 | HF, BF16 + MLX 8/4-bit |
| Qwen/Qwen4-35B-A3B (original) | 56,8B totales / ~35B-3B activos | no disponible | 11 / 40 (duro / parcial) | Apache-2.0 | HF |
| Otras ediciones abliterated de Qwen4 | no disponible | no disponible | no disponible | no disponible | no disponible |

La información proporcionada solo permite comparar con el modelo base original. No se dispone de datos de benchmarks estándar (MMLU, HumanEval, GSM8K) ni de otras alternativas abliterated comparables.

## Limitaciones y advertencias

- No es un modelo de cero rechazos: en el conjunto held-out de 60 prompts, 3 reciben rechazo duro y varios más respuestas parciales (hedged, moralizantes o redirigidas).
- Eliminar los rechazos elimina una capa de seguridad: el modelo responderá a peticiones que el original declina; el usuario es responsable del uso y del cumplimiento legal.
- La cobertura de la ablación está limitada a lo que Heretic puede editar en transformers 5.x: proyecciones de salida de atención (full attention y Gated DeltaNet out_proj) y proyección down del experto compartido. Los expertos enrutados, la tabla n-gram, la torre de visión y la cabeza MTP quedan intactos.
- La evaluación de rechazos usa una heurística de palabras clave y hedge, verificada a mano de forma puntual; las cifras son aproximadas.
- Las diferencias en código (1/4 vs 1/2 en Aider-polyglot) están dentro del ruido del arnés; no hay evidencia de mejora ni de pérdida medible.
- La KL de primer token entre stacks distintos no es fiable; las cuantizaciones deben compararse por NLL.
- La generación por lotes con left padding no es exacta para esta arquitectura (Gated DeltaNet y estado n-gram); usar batch size 1 para métricas reproducibles.
- Sesgos conocidos: no disponible en la información proporcionada.
- Riesgo de alucinación: no cuantificado en la información proporcionada.
- Idiomas soportados y longitud de contexto: no disponibles.
- Heretic es AGPL-3.0, pero los pesos resultantes heredan Apache-2.0 del modelo base.
- El modelo se publica sin garantía; el autor lo destina a investigación, red-teaming, asistentes locales y estudio del comportamiento de rechazo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/cryptobandit/Qwen4-35B-A3B-Uncensored
- Build MLX 8-bit: https://huggingface.co/cryptobandit/Qwen4-35B-A3B-Uncensored-MLX-8bit
- Build MLX 4-bit: https://huggingface.co/cryptobandit/Qwen4-35B-A3B-Uncensored-MLX-4bit
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Heretic (herramienta de ablación): https://github.com/p-e-w/heretic
- Optuna: https://optuna.org
