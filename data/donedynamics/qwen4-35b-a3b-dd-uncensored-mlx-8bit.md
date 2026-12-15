# donedynamics/Qwen4-35B-A3B-DD-Uncensored-MLX-8bit

## Resumen

Qwen4-35B-A3B-DD-Uncensored-MLX-8bit es una compilación cuantizada a 8 bits en formato MLX del modelo Qwen4-35B-A3B de Qwen, editada por donedynamics para eliminar los mecanismos de rechazo (refusal abliteration). El modelo base es un transformer MoE de 35 000 millones de parámetros totales con 3 000 millones activos por token y una ventana de contexto de 1 048 576 tokens. Esta variante está pensada exclusivamente para Apple Silicon y se distribuye como pesos MLX en safetensors de 8 bits.

La edición elimina las direcciones de rechazo leídas del modelo original y valida el resultado con una prueba de 100 prompts dañinos en la que el modelo base rechaza aproximadamente 90 y esta variante rechaza 0. La compilación conserva la cabeza de predicción multi-token (MTP) de Qwen para decodificación especulativa y mantiene la licencia Apache 2.0 del modelo original.

Su relevancia actual radica en que ofrece una alternativa sin filtros de contenido con contexto de un millón de tokens, ejecutable en hardware Apple con memoria unificada, aunque requiere una rama no fusionada de `mlx-lm` para reconocer la arquitectura `qwen4_moe`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (qwen4_moe) con cabeza MTP para decodificación especulativa |
| Parametros totales | 35B (según model card; recuento no verificado) |
| Parametros activos | 3B por token |
| Longitud de contexto | 1 048 576 tokens |
| Tipos de cuantizacion | 8 bits uniforme (8.5 bits por peso); la familia incluye variantes 4bit, 6bit y bf16 |
| Idiomas soportados | no disponible (la model card menciona pruebas de sanity en turco y ruso) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (MLX), 60.0 GB en disco |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer de mezcla de expertos con 35B parámetros totales y 3B activos por token, lo que reduce el coste computacional por token a costa de mantener una huella de memoria elevada. Incluye cuatro flujos residuales combinados mediante módulos denominados hyper-connection mixers, que según la model card son especialmente sensibles a la cuantización. La variante incorpora además una cabeza de predicción multi-token (una capa MoE, 31 tensores, subida por Qwen el 2026-12-07) que permite decodificación especulativa: la cabeza propone varios tokens y el modelo completo los verifica en una única pasada.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO en el modelo base. La edición de donedynamics consiste en leer las direcciones de rechazo del modelo original, buscar la intensidad de edición frente a un presupuesto de deriva medido y validar el resultado a cada precisión con el modo thinking activado y desactivado. La cabeza MTP se deja tal cual se publicó, entrenada sobre el modelo original.

## Capacidades

- Generación de texto y conversación multi-turno con contexto de hasta 1 048 576 tokens.
- Razonamiento con modo thinking (el chat template razona por defecto; se puede desactivar con `enable_thinking=False`).
- Generación de código y respuestas estructuradas (la model card incluye pruebas de sanity de código y JSON).
- Capacidad multilingüe parcial: se han verificado prompts en turco y ruso, aunque no se publica la lista completa de idiomas.
- Decodificación especulativa mediante cabeza MTP (112.3 tok/s frente a 192.4 tok/s con MTP en M3 Ultra, oMLX, prompt de 4K, thinking off).
- Modelo solo texto: no soporta visión (la model card remite a la variante VL para imágenes).
- Comportamiento sin rechazo: 0 de 100 rechazos en la prueba harmful_behaviors frente a ~90 del modelo original.
- No se menciona soporte explícito de tool calling ni de agentes multi-paso en la información disponible.

## Casos de uso

- Investigación sobre alineación y seguridad: el modelo permite estudiar comportamiento sin rechazo en condiciones controladas, comparando sus respuestas con las del modelo base para medir el efecto de la abliteración.
- Evaluación de robustez de filtros: útil para probar sistemas de moderación externos, ya que el modelo no rechaza por sí mismo y obliga a que la capa de seguridad esté en el pipeline.
- Procesamiento de documentos largos en local: con 1M tokens de contexto puede analizar libros, expedientes o bases de código completas en un Mac con memoria unificada, sin enviar datos a la nube.
- Generación de código en estaciones de trabajo Apple: la ventana de contexto permite incluir repositorios extensos en el prompt y el formato MLX aprovecha la GPU integrada del chip.
- Asistentes conversacionales privados: al ejecutarse íntegramente en local con MLX, es adecuado para entornos donde la confidencialidad impide usar APIs externas.
- Redacción creativa sin restricciones: escritura de ficción o guiones que aborden temas sensibles, donde los filtros de contenido de modelos alineados resultan limitantes.
- Aceleración de inferencia con MTP: en oMLX, la cabeza de predicción multi-token eleva el rendimiento de 112.3 a 192.4 tok/s, útil para aplicaciones interactivas en tiempo real.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. La model card sí incluye mediciones de perplejidad y velocidad en Apple M3 Ultra (512 GB, macOS 26.5.2, mlx 0.32.5):

| Build | Tamano | Decode | Decode @16K | Prefill @16K | Memoria pico | Perplejidad | Sanity |
|---|---|---|---|---|---|---|---|
| 4bit | 35.7 GB | 61.4 tok/s | 55.3 tok/s | 2608.0 tok/s | 38.3 GB | 9.173 (+0.104) | 6/6 |
| 6bit | 45.2 GB | 53.2 tok/s | 48.4 tok/s | 2542.3 tok/s | 47.8 GB | 9.042 (-0.027) | 6/6 |
| 8bit | 59.0 GB | 52.3 tok/s | 47.5 tok/s | 2597.7 tok/s | 61.6 GB | 9.042 (-0.027) | 6/6 |
| bf16 | 111.1 GB | 46.9 tok/s | 43.0 tok/s | 2608.7 tok/s | 113.6 GB | 9.069 (+0.000) | 6/6 |

La perplejidad se midió con 64 muestras fijas de 512 tokens; el bf16 de la familia es 9.069 ± 0.154. La prueba de rechazo (harmful_behaviors, 100 prompts) da 0/100 rechazos frente a ~90/100 del modelo original.

## Requisitos de hardware

- VRAM/memoria estimada: 60.0 GB en disco para la variante 8bit; 61.6 GB de memoria pico con contexto de 16K según la model card.
- Hardware objetivo: Apple Silicon con memoria unificada; las mediciones se hicieron en un Mac Studio con M3 Ultra y 512 GB. Las variantes 4bit (35.7 GB) y 6bit (45.2 GB) permiten configuraciones con menos memoria.
- GPU consumer: no aplica directamente, ya que el formato MLX está orientado a Apple Silicon; no hay datos de ejecución en GPUs NVIDIA o AMD.
- Despliegue: `mlx-lm` (requiere la rama `qwen4-moe` del PR ml-explore/mlx-lm#2140 y `trust_remote_code`) u oMLX para aprovechar la decodificación especulativa MTP.
- Rendimiento: 52.3 tok/s en decode con 8bit (47.5 tok/s a 16K de contexto), 2597.7 tok/s de prefill a 16K; con MTP activado en oMLX alcanza 192.4 tok/s con prompt de 4K y thinking desactivado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Perplejidad (64x512) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-DD-Uncensored-MLX-8bit | 35B (3B activos) | 1 048 576 | 9.042 | apache-2.0 | Hugging Face (MLX) |
| Qwen4-35B-A3B-DD-Uncensored-MLX-4bit | 35B (3B activos) | 1 048 576 | 9.173 | apache-2.0 | Hugging Face (MLX) |
| Qwen4-35B-A3B-DD-Uncensored-MLX-bf16 | 35B (3B activos) | 1 048 576 | 9.069 | apache-2.0 | Hugging Face (MLX) |
| Qwen/Qwen4-35B-A3B (base) | 35B (3B activos) | 1 048 576 | 9.069 (bf16) | apache-2.0 | Hugging Face |

La comparativa con modelos de otros fabricantes de tamaño similar no está disponible en la información proporcionada.

## Limitaciones y advertencias

- La edición elimina los rechazos por diseño: el modelo responde a solicitudes dañinas (0/100 rechazos en la prueba del autor), lo que exige capas de moderación externas en cualquier despliegue.
- Riesgo de alucinación no evaluado: no hay benchmarks de fidelidad ni de razonamiento publicados.
- La cuantización de la familia afecta de forma desigual: la model card advierte que el 4-bit uniforme degrada la perplejidad en un tercio y que los hyper-connection mixers son los módulos más sensibles.
- Dependencia de una rama no fusionada de `mlx-lm` (PR #2140) y de `trust_remote_code` para el tokenizador; la versión estable 0.32.2 no reconoce la arquitectura `qwen4_moe`.
- El modo thinking está activado por defecto en el chat template: con `max_tokens` pequeño puede devolver solo razonamiento sin respuesta final.
- Lista de idiomas no publicada; el soporte multilingüe solo está verificado anecdóticamente en turco y ruso.
- Solo texto: sin capacidades de visión, audio ni tool calling documentadas.
- Las mediciones de rendimiento provienen de una única máquina (M3 Ultra) y una sola ejecución por build; el propio autor las describe como orientativas, no como suite de benchmarks.
- Licencia Apache 2.0: permite uso comercial, pero la responsabilidad sobre el contenido generado sin filtros recae en el despliegue.

## Enlaces

- Hugging Face: https://huggingface.co/donedynamics/Qwen4-35B-A3B-DD-Uncensored-MLX-8bit
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Variante 4bit: https://huggingface.co/donedynamics/Qwen4-35B-A3B-DD-Uncensored-MLX-4bit
- Variante 6bit: https://huggingface.co/donedynamics/Qwen4-35B-A3B-DD-Uncensored-MLX-6bit
- Variante bf16: https://huggingface.co/donedynamics/Qwen4-35B-A3B-DD-Uncensored-MLX-bf16
- PR de soporte qwen4_moe en mlx-lm: https://github.com/ml-explore/mlx-lm/pull/2140
- Repositorio de scripts y resultados: https://github.com/devrim-1283/donelabs-mlx-builds
- Script de conversión: https://github.com/devrim-1283/donelabs-mlx-builds/blob/master/scripts/convert_qwen4.py
