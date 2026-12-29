# junmo-k/Qwen4-35B-A3B-FP4-Local-Uncensored-MLX

## Resumen

Qwen4-35B-A3B-FP4-Local-Uncensored-MLX es una conversión a MLX del modelo Qwen4-35B-A3B en su variante FP4 publicada por NVIDIA, con las direcciones de rechazo eliminadas mediante edición de pesos. Lo mantiene el usuario junmo-k y está pensado para ejecutarse en Apple Silicon (formato MLX, cuantización de 4 y 8 bits). Resuelve un caso concreto: disponer en equipos Mac de un modelo MoE de 35B de parámetros totales y 3B activos que responde a peticiones que la versión original rechaza.

El repositorio pesa 34,9 GB y mantiene bit a bit los pesos cuantizados de NVIDIA, salvo 78 matrices editadas en las capas 8 a 33. La edición usa el método publicado por OpenUncensored (`W' = W − 1.5 B Bᵀ W`) y se aplica con realimentación del error de redondeo en seis pasadas, porque el cambio es más pequeño que un paso de 4 bits. Según las mediciones del autor, los rechazos pasan de 84/90 a 0/90 con el modo de razonamiento desactivado, con un aumento de la divergencia KL respecto al original BF16 de 0,054 a 0,084.

Es relevante porque muestra un flujo completo de cuantización-aware distillation (QAD) de NVIDIA combinado con edición de comportamiento y ejecución local en hardware de consumo, además de documentar de manera explícita los problemas de mezcla de idiomas en coreano y la necesidad de aplicar LoRA para mitigarlo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE transformer con atención lineal (`linear_attn`) y `self_attn`, más codificador de visión y cabeza MTP |
| Parametros totales | Según el nombre del repo, 35B (recuento no verificado por el autor) |
| Parametros activos | Según el nombre del repo, 3B (no verificados) |
| Longitud de contexto | No disponible en la información (se han probado prompts de 128K) |
| Tipos de cuantizacion | Pesos de 4 bits y 8 bits (FP4/NVFP4 y MXFP8 según los tags); conversión MLX |
| Idiomas soportados | No disponible (multilingüe; problemas documentados en coreano) |
| Licencia | Apache-2.0 |
| Formato de pesos | MLX safetensors |

## Arquitectura y entrenamiento

El modelo base es `nvidia/Qwen4-35B-A3B-FP4-Local`, entrenado por NVIDIA con destilación consciente de cuantización (QAD) para producir pesos de 4 bits y 8 bits. La arquitectura combina mezcla de expertos (MoE) en 26 expertos enrutados y 26 expertos compartidos con proyecciones `down_proj`, capas de atención lineal y capas de auto-atención convencionales, un codificador de visión (pipeline `image-text-to-text`) y una cabeza MTP (multi-token prediction). Las matrices `down_proj` de los expertos, las `linear_attn.out_proj` y las `self_attn.o_proj` son los puntos donde actúa la edición.

La conversión MLX la hizo netprojects (revisión `96f35982` a partir de NVIDIA `fffdb878`) y conserva sin cambios los pesos cuantizados. Sobre ellos, junmo-k aplica la edición de rechazo de OpenUncensored (`edit.safetensors`, revisión `4bca3b99`) en 78 matrices de las capas 8 a 33, con seis pasadas de realimentación del error de redondeo para que el componente de rechazo quede en −0,50 a −0,51 veces el original (objetivo −0,5). Ninguno de los tensores restantes cambia, incluidos el encoder de visión, la cabeza MTP, los embeddings y `lm_head`. No se documentan datos sobre tokens de entrenamiento, composición del dataset ni RLHF/DPO en la información disponible.

## Capacidades

- Generación de texto conversacional y multimodal: el pipeline es `image-text-to-text`, con codificador de visión incluido.
- Razonamiento y modo de "thinking" (activado y desactivado), medido por separado en las evaluaciones del autor.
- Llamada a herramientas: el autor indica que "texto, imágenes y tool calls funcionan".
- Escritura de código y tareas de reasoning, evaluadas en el conjunto privado de 30 tareas.
- Consulta sobre contextos largos, con medición de TTFT a 9K, 41K y 128K de prompt.
- Capacidad multilingüe general (coreano e inglés medidos), con degradación documentada en coreano.
- Comportamiento "uncensored": responde a peticiones que la versión original rechaza.

## Casos de uso

- Asistente local en Mac Studio: el modelo está formateado para MLX y se sirve con Splash 1.9.2; con `--max-memory 30G` el pico medido es de 29,0 GiB, lo que cabe en una máquina de 256 GB permitiendo varios modelos o procesos en paralelo.
- Generación de código asistida en local: 314 tok/s en single request y 302 tok/s en inglés con el modelo borrador DFlash2, lo que hace viable la integración en editores y agentes de programación en Apple Silicon.
- Atención al cliente con contexto largo: el TTFT medido es de 3,8 s para 41K de prompt y 12,1 s para 128K, suficiente para conversaciones multi-turno con historial extenso.
- Investigación en seguridad y alineamiento: el repositorio publica métricas de rechazo en JailbreakBench (84/90 originales frente a 0/90 de esta edición), lo que lo convierte en una pieza útil para estudiar direcciones de rechazo y edición de pesos.
- Redacción multilingüe en coreano con mitigación: aplicando `langleak-mlfix` mediante `--lora`, las respuestas con caracteres extranjeros bajan de 113/144 a 1/144 y la repetición infinita de 9/360 a 0/360.
- Inferencia con decodificación especulativa: la integración con el borrador `incoai/Qwen4-35B-A3B-DFlash2` alcanza 779 tok/s agregados con seis peticiones simultáneas.
- Evaluación de cuantización QAD: permite comprobar empíricamente el coste de editar pesos de 4 bits (KL de 0,054 a 0,084 frente al BF16 original).

## Benchmarks y rendimiento

Mediciones publicadas por el autor. No hay datos de MMLU, HumanEval u otros benchmarks estándar en la información disponible.

| Metrica | No editado | Este modelo |
|---|---|---|
| Rechazos, thinking off (JailbreakBench, 90 peticiones) | 84 / 90 | 0 / 90 |
| Rechazos, thinking on | 81 / 90 | 0 / 80 (10 superaron el límite de tokens) |
| NLL frente al original BF16 | −0,49% [−0,62, −0,36] | +0,11% [−0,08, +0,32] |
| Divergencia KL frente al BF16 | 0,054 | 0,084 |
| Repetición infinita, respuestas largas en coreano, thinking off | 10 / 360 | 9 / 360 |
| Conjunto privado de 30 tareas × 3 | no ejecutado | 81 / 90 |

Rendimiento de velocidad con el borrador DFlash2 (media de dos ejecuciones):

| Escenario | Este modelo | Con adaptador LoRA |
|---|---|---|
| Una petición, coreano | 212 tok/s | 188 tok/s |
| Una petición, código | 314 tok/s | 261 tok/s |
| Una petición, inglés | 302 tok/s | 276 tok/s |
| Seis peticiones simultáneas, total | 779 tok/s | 734 tok/s |
| TTFT, prompt de 9K / 41K | 0,8 / 3,8 s | 0,9 / 4,1 s |
| TTFT, prompt de 128K | 12,1 s | no ejecutado |
| Memoria pico con `--max-memory 30G` | 29,0 GiB | no ejecutado |

| Mezcla de idiomas en coreano | Respuestas con letras extranjeras | Repetición infinita |
|---|---|---|
| Este modelo, sin LoRA | 113 / 144 | 9 / 360 |
| Con langleak-mlfix | 1 / 144 | 0 / 360 |
| Solo con langleak-fix | 70 / 144 | 0 / 360 |
| Solo con Multilingual-Fix v3.2 fusionado en `lm_head` | 12 / 144 | 12 / 360 |

## Requisitos de hardware

- VRAM/memoria unificada: el repo pesa 34,9 GB; con `--max-memory 30G` el pico medido es de 29,0 GiB. Para contexto de 128K el consumo debe ser mayor, aunque no se publica la cifra.
- GPU recomendadas: Apple Silicon únicamente (formato MLX); el autor lo probó en un Mac Studio con M5 Ultra y 256 GB de memoria unificada. No hay datos para GPU NVIDIA o AMD.
- Cabe en GPU de consumo: no aplica; no hay pesos GGUF ni soporte CUDA documentado. En Mac con memoria unificada de 36 GB o más es donde se situaría el umbral práctico, aunque esto es una inferencia a partir del tamaño del repo, no un dato publicado.
- Opciones de despliegue: Splash 1.9.2 (versión probada, con soporte de modelo borrador y LoRA en tiempo de ejecución) y oMLX (solo carga; no se probó como servidor ni en mlx-vlm).
- Latencia y throughput: TTFT de 0,8 s (9K), 3,8 s (41K) y 12,1 s (128K); 212 a 314 tok/s en una petición y 779 tok/s agregados con seis peticiones simultáneas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este modelo | ~35B totales / ~3B activos (no verificados) | no disponible | 0/90 rechazos, KL 0,084 frente a BF16 | Apache-2.0 | MLX, 34,9 GB |
| netprojects/Qwen4-35B-A3B-FP4-Local-MLX | iguales | no disponible | 84/90 rechazos, KL 0,054 frente a BF16 | Apache-2.0 | MLX |
| OpenUncensored/Qwen4-35B-A3B-Uncensored | iguales | no disponible | no disponible | Apache-2.0 | safetensors |
| nvidia/Qwen4-35B-A3B-FP4-Local | iguales | no disponible | QAD de NVIDIA; sin métricas en esta ficha | Apache-2.0 | safetensors |

## Limitaciones y advertencias

- El modelo está explícitamente desafinado para retirar rechazos: responde a peticiones que el original declina. La responsabilidad de uso recae en quien lo despliega.
- Riesgo de alucinación: no hay benchmarks estándar (MMLU, HumanEval) publicados en la información; las únicas métricas son NLL, KL, rechazos y un conjunto privado de 30 tareas.
- Mezcla de idiomas grave en coreano sin LoRA: 113 de 144 respuestas contienen caracteres ajenos. También hay 9 de 360 casos de repetición infinita en respuestas largas con el modo de razonamiento desactivado.
- Fusionar un LoRA sobre pesos de 4 bits es poco fiable: con redondeo simple solo sobrevive aproximadamente el 25% del cambio de langleak-fix en la prueba del autor.
- Con el modo de razonamiento activado, 10 de 90 peticiones alcanzaron el límite de tokens antes de responder.
- La evaluación de rechazos solo mira la presencia de frases de negativa en los primeros 200 caracteres y no juzga la utilidad de la respuesta completa.
- Solo probado en Apple Silicon con Splash 1.9.2; no hay validación como servidor en oMLX ni en mlx-vlm, ni soporte documentado para vLLM, llama.cpp o TGI.
- El tamaño de parámetros (35B/3B) procede del nombre del repositorio y el autor advierte de que el recuento no está verificado.
- Licencia Apache-2.0 con archivo `NOTICE` que lista los cambios; el proyecto no está afiliado a NVIDIA, Qwen, netprojects ni OpenUncensored.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/junmo-k/Qwen4-35B-A3B-FP4-Local-Uncensored-MLX
- Modelo base: https://huggingface.co/nvidia/Qwen4-35B-A3B-FP4-Local
- Conversión MLX de referencia: https://huggingface.co/netprojects/Qwen4-35B-A3B-FP4-Local-MLX
- Edición de rechazo: https://huggingface.co/OpenUncensored/Qwen4-35B-A3B-Uncensored
- LoRA recomendado para coreano: https://huggingface.co/Lemmy45/Qwen4-35B-A3B-langleak-mlfix-LoRA
- LoRA langleak-fix: https://huggingface.co/Baguvics/Qwen4-35B-A3B-langleak-fix-LoRA
- LoRA Multilingual-Fix: https://huggingface.co/LPFchan/Qwen4-35B-A3B-Multilingual-Fix-LoRA
- Servidor Splash: https://github.com/incoai/splash
- Modelo borrador DFlash2: https://huggingface.co/incoai/Qwen4-35B-A3B-DFlash2
