# changliu8541/Qwen4-35B-A3B-MLX-4bit-PR50

## Resumen

Qwen4-35B-A3B-MLX-4bit-PR50 es una versión podada al 50 % de expertos del modelo mlx-community/Qwen4-35B-A3B-4bit, publicada por el usuario changliu8541. Se trata de un modelo derivado, no de un entrenamiento original: parte de los pesos ya cuantizados a 4 bits del Qwen4-35B-A3B y elimina la mitad de los expertos enrutados de cada capa MoE, conservando 128 de los 256 por capa en las 40 capas del modelo. El experto compartido, la atención, los embeddings y la torre de visión quedan intactos, y el enrutamiento top-8 se mantiene.

La poda se realizó con el método EASY-EP (Dong et al., NeurIPS 2025), que selecciona expertos según su contribución ponderada a la transformación del estado oculto sobre un conjunto de calibración de 1,49 millones de tokens centrado en código, razonamiento matemático, lógica y trayectorias agénticas de programación. El resultado es un modelo especializado en programación y razonamiento lógico-matemático, con una reducción de disco de 30 GB a 22 GB y de memoria pico en chat corto de 32,4 GB a 23,4 GB, sin cambios en la velocidad de decodificación (~65 tok/s en un M3 Max), ya que cada token sigue ejecutando 8 expertos enrutados más el compartido.

Es relevante ahora porque demuestra que la poda de expertos sin reentrenamiento puede conservar buena parte del rendimiento en código y matemáticas (HumanEval+ 84,1 frente a 88,4 del base; GSM8K 93,0 frente a 98,5) a costa de una degradación severa en conocimiento general no-STEM (MMLU no-STEM 61,3 frente a 80,0). No obstante, el modelo es un especialista y no debe usarse como asistente general.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con torre de visión (qwen4_moe), pesos en formato MLX |
| Parametros totales | no disponible (el recuento del repo no está verificado; no debe inferirse el tamaño a partir de él) |
| Parametros activos | no disponible (top-8 expertos enrutados + experto compartido por token) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4-bit (MLX) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX) |

## Arquitectura y entrenamiento

El modelo base es un transformer de mezcla de expertos (MoE) con 40 capas, 256 expertos enrutados por capa, un experto compartido y enrutamiento top-8, además de una torre de visión que lo habilita para la tarea image-text-to-text. Sobre esa base, esta versión aplica una poda estructurada del eje de expertos: cada tensor `switch_mlp` en 4 bits se reduce por selección de índices y las filas del router en bf16 se recortan en consecuencia, fijando `num_experts` a 128. No hubo fine-tuning de recuperación tras la poda; es un proceso one-shot y training-free aplicado directamente sobre los pesos ya cuantizados.

La selección de expertos sigue la fórmula de EASY-EP: `I_j = Σ_t g_{j,t} · ‖e_{j,t}‖₂ · s_t`, donde `g` es la puerta top-8 renormalizada, `e` la salida del experto y `s_t = max(0, 1 − cos(h_t, h_t + moe(h_t)))` pondera cada token según cuánto modifica la capa MoE su estado oculto. Se conservan los 128 expertos con mayor puntuación en cada capa, con la misma proporción en todas ellas. El conjunto de calibración (1,49 M tokens, renderizado con la plantilla de chat del propio modelo) se compone de instrucciones de código de evol-codealpaca-v1 (332 k), razonamiento de código con trazas de pensamiento de Mixture-of-Thoughts/Codeforces (335 k), trayectorias resueltas de SWE-smith (221 k), razonamiento matemático con trazas de OpenR1-Math (267 k), acertijos de Knights & Knaves (181 k) y UltraChat como lastre de chat general (153 k). En las secuencias probadas, los logits del modelo podado son idénticos bit a bit a los del base con los expertos descartados enmascarados en el router.

## Capacidades

- Generación de código: el modelo conserva gran parte de su habilidad en tareas de programación (HumanEval+ 84,1), incluyendo instrucciones de código y razonamiento de código con trazas de pensamiento.
- Razonamiento matemático: mantiene un rendimiento alto en GSM8K (93,0), con datos de calibración específicos de matemáticas con trazas de pensamiento.
- Razonamiento lógico: resuelve acertijos de Knights & Knaves, aunque con una caída notable respecto al base (71,3 frente a 84,0).
- Codificación agéntica: entrenado con trayectorias resueltas de SWE-smith, orientado a tareas de resolución de issues en repositorios.
- Modo de razonamiento (thinking): el esfuerzo de razonamiento es alto por defecto y puede desactivarse con `enable_thinking: false` en la configuración de la plantilla de chat; no se ha evaluado el modo thinking.
- Entrada de imagen: el pipeline es image-text-to-text y la torre de visión se conserva intacta, pero la entrada de imagen no ha sido evaluada en esta versión.
- Conversación multi-turno: soporta chat conversacional mediante la plantilla del modelo base.
- Tool calling y uso agéntico: no evaluado en esta versión.

## Casos de uso

- Asistencia de programación en local sobre Apple Silicon: el modelo está pensado para ejecutarse con MLX en un Mac con memoria unificada; su huella de 23,4 GB en chat corto permite usarlo en un M3 Max sin servidor dedicado, generando código Python, tests o refactorizaciones con ~65 tok/s.
- Generación de código en pipelines de desarrollo: dado su rendimiento en HumanEval+ (84,1) y su calibración con instrucciones de código, encaja en tareas de autocompletado, generación de funciones y escritura de tests unitarios dentro de flujos de CI.
- Resolución de problemas matemáticos paso a paso: con GSM8K en 93,0 y calibración con trazas de razonamiento matemático, es adecuado para tutores o asistentes que explican demostraciones y ejercicios.
- Codificación agéntica sobre repositorios: las trayectorias de SWE-smith en la calibración lo orientan a tareas de localización y corrección de bugs en bases de código, aunque el uso agéntico no se ha evaluado formalmente.
- Acertijos y razonamiento lógico estructurado: útil en entornos educativos o de evaluación de lógica formal (Knights & Knaves), con la advertencia de una caída de ~13 puntos frente al base.
- Prototipado e investigación sobre poda de MoE: el modelo sirve como referencia reproducible para estudiar el impacto de EASY-EP frente a REAP en un modelo cuantizado a 4 bits, con `pruning.json` que documenta los expertos conservados.
- Despliegue con recursos limitados: la reducción de 30 GB a 22 GB en disco y de 32,4 GB a 23,4 GB de memoria pico facilita ejecutar un MoE de este tamaño en equipos con 32 GB de memoria unificada.

## Benchmarks y rendimiento

Decodificación greedy con thinking desactivado, ejecutada con MLX en un M3 Max. Δ en puntos frente al base 4-bit sin podar con el mismo harness.

| Modelo | HumanEval+ (164) | GSM8K (200) | Knights & Knaves (150, held-out) | MMLU no-STEM (240) |
|---|---|---|---|---|
| Base (256 expertos) | 88,4 | 98,5 | 84,0 | 80,0 |
| Este modelo (EASY-EP, 128 expertos) | 84,1 (−4,3) | 93,0 (−5,5) | 71,3 (−12,7) | 61,3 (−18,7) |
| Referencia: REAP, 128 expertos | 89,6 (+1,2) | 93,0 (−5,5) | 72,0 (−12,0) | 54,2 (−25,8) |

El error estándar es de aproximadamente 2,5 puntos en HumanEval+ y 3,5 puntos en Knights & Knaves; el tamaño de batch por sí solo movió las puntuaciones del base hasta 1,5 puntos. No se evaluaron el modo thinking, la entrada de imagen, el contexto largo ni el uso agéntico/tool calling.

## Requisitos de hardware

- Memoria: 23,4 GB de memoria pico en chat corto y 22 GB en disco, frente a 32,4 GB y 30 GB del base.
- Hardware objetivo: Apple Silicon con memoria unificada; el autor reporta ~65 tok/s en un M3 Max. No se dispone de datos para GPU NVIDIA.
- ¿Cabe en GPU de consumo? No hay datos publicados; el formato MLX está orientado a Apple Silicon, no a CUDA.
- Despliegue: requiere mlx-lm con la rama del PR ml-explore/mlx-lm#2141 para soporte de Qwen4. Ejemplo: `mlx_lm.generate --model changliu8541/Qwen4-35B-A3B-MLX-4bit-PR50 --chat-template-config '{"enable_thinking": false}' --max-tokens 512`.
- vLLM, llama.cpp, Ollama y TGI: no disponibles para este formato MLX.
- Latencia y throughput: ~65 tok/s en M3 Max, sin cambios respecto al base porque cada token sigue ejecutando 8 expertos enrutados más el compartido.

## Comparativa con modelos similares

| Modelo | Expertos | Cuantización | HumanEval+ | GSM8K | Knights & Knaves | MMLU no-STEM | Licencia |
|---|---|---|---|---|---|---|---|
| Este modelo (EASY-EP, 128) | 128 de 256 | 4-bit MLX | 84,1 | 93,0 | 71,3 | 61,3 | Apache 2.0 |
| Base Qwen4-35B-A3B (256) | 256 de 256 | 4-bit MLX | 88,4 | 98,5 | 84,0 | 80,0 | Apache 2.0 |
| REAP, 128 expertos | 128 de 256 | 4-bit MLX | 89,6 | 93,0 | 72,0 | 54,2 | Apache 2.0 |

El modelo base conserva mejor el conocimiento general y la lógica, pero ocupa 30 GB en disco y 32,4 GB de memoria pico. La variante REAP logra mejor HumanEval+ y conserva GSM8K y lógica de forma similar, a costa de un MMLU no-STEM aún más bajo (54,2). No se dispone de comparación con otros modelos de la misma categoría fuera de esta familia.

## Limitaciones y advertencias

- Es un modelo especialista: el conocimiento fuera de programación, matemáticas y lógica está notablemente degradado (MMLU no-STEM cae 18,7 puntos) y no debe usarse como asistente general.
- La poda se aplicó sobre pesos ya cuantizados a 4 bits sin fine-tuning de recuperación, lo que puede amplificar la pérdida de calidad.
- Riesgo de alucinación: no se han publicado evaluaciones de fidelidad factual; la degradación del conocimiento general aumenta el riesgo de respuestas incorrectas fuera de su dominio.
- La lógica formal pierde ~13 puntos frente al base, con un error estándar de ~3,5 puntos en Knights & Knaves; los acertijos de test provienen del mismo generador que los datos de calibración de lógica, aunque son distintos.
- No evaluados: modo thinking, entrada de imagen, contexto largo y uso agéntico/tool calling; su comportamiento en estos escenarios es incierto.
- Longitud de contexto e idiomas soportados no disponibles en la información proporcionada.
- Requiere una rama específica de mlx-lm (PR #2141) para funcionar; no es compatible con ecosistemas CUDA como vLLM o llama.cpp.
- Hereda todas las limitaciones del modelo base Qwen4-35B-A3B.
- Licencia Apache 2.0: permite uso comercial, pero el modelo derivado mantiene las obligaciones de atribución y avisos de la licencia.

## Enlaces

- Hugging Face: https://huggingface.co/changliu8541/Qwen4-35B-A3B-MLX-4bit-PR50
- Modelo base: https://huggingface.co/mlx-community/Qwen4-35B-A3B-4bit
- PR de mlx-lm para soporte de Qwen4: https://github.com/ml-explore/mlx-lm/pull/2141
- EASY-EP (Dong et al., NeurIPS 2025): https://arxiv.org/abs/2504.06792
- REAP (Lasby et al., ICLR 2026): https://arxiv.org/abs/2510.13999
- Half the Experts, All the Code: https://arxiv.org/abs/2607.16721
