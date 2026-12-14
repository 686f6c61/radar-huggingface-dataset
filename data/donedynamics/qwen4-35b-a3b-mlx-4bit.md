# donedynamics/Qwen4-35B-A3B-MLX-4bit

## Resumen

Qwen4-35B-A3B es un modelo de lenguaje de tipo mixture-of-experts (MoE) desarrollado por el equipo Qwen de Alibaba, con 35.000 millones de parámetros totales y 3.000 millones activos por token, ventana de contexto de 1.048.576 tokens y atención híbrida lineal/dispersa. Esta ficha cubre la conversión a 4 bits en formato MLX para Apple Silicon publicada por el usuario donedynamics, pensada para ejecución local en chips de la serie M de Apple.

La relevancia de esta conversión reside en su receta de cuantización no uniforme: una cuantización uniforme a 4 bits con `mlx_lm.convert -q` degrada la perplejidad de 8,913 (bf16) a 11,945, mientras que mantener los mezcladores de hiperconexión en bf16, embeddings y `lm_head` en 8 bits y usar grupo de tamaño 32 deja la perplejidad en 8,926, prácticamente idéntica al modelo original. El resultado ocupa 35,7 GB en disco y alcanza 61,3 tok/s en decodificación (119,5 tok/s con oMLX y 215,6 tok/s activando multi-token prediction en un M3 Ultra).

El modelo es solo de texto (sin visión) y requiere una rama no fusionada de `mlx-lm` para reconocer la arquitectura `qwen4_moe`, además de `trust_remote_code` para el tokenizador.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (`qwen4_moe`) con atención híbrida lineal/dispersa y mezcladores de hiperconexión |
| Parametros totales | 35.000 millones (35B) |
| Parametros activos | 3.000 millones (3B) por token |
| Longitud de contexto | 1.048.576 tokens (1M) |
| Tipos de cuantizacion | 4 bits mixta (4,5 bits por peso de media): mezcladores de hiperconexión en bf16, embeddings y `lm_head` en 8 bits, resto en 4 bits con grupo 32. Existen builds 6 bits, 8 bits y bf16 del mismo autor |
| Idiomas soportados | No disponible (la model card no lista idiomas; las pruebas de cordura incluyen turco y ruso) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (layout MLX, librería `mlx`) |
| Tamano en disco | 35,7 GB (36,3 GB según la tabla "At a glance") |
| Memoria pico | 38,3 GB a 16K de contexto |
| Vision | No (existe un modelo hermano VL para imágenes) |
| Modelo base | Qwen/Qwen4-35B-A3B |

## Arquitectura y entrenamiento

El modelo base es un mixture-of-experts de 35B parámetros con 3B activos por token, que combina atención lineal y dispersa en un esquema híbrido. Una peculiaridad de esta arquitectura son los mezcladores de hiperconexión, que combinan cuatro flujos residuales; la model card señala que son los módulos más sensibles a la cuantización y por eso se mantienen en bf16 en esta conversión. El modelo incluye además una cabeza de multi-token prediction (MTP) de una capa MoE y 31 tensores, publicada por Qwen el 2026-12-07, que permite decodificación especulativa: la cabeza propone varios tokens y el modelo completo los verifica en una sola pasada, de modo que cada token sigue siendo elección del modelo completo.

No se dispone de datos sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO; la información proporcionada no los incluye. La conversión MLX sí documenta su receta de cuantización con mediciones de perplejidad sobre 64 muestras fijas de 512 tokens: uniforme 4 bits grupo 64 da 11,945; mezcladores en bf16, 9,361; añadiendo embeddings y `lm_head` en 8 bits, 9,201; y con grupo 32, 8,926 frente a 8,913 del bf16 (desviación estándar 0,151).

## Capacidades

- Generación de texto conversacional con plantilla de chat propia del modelo.
- Modo de razonamiento ("thinking mode") activado por defecto en la plantilla; se desactiva con `enable_thinking=False` para respuestas directas.
- Razonamiento multi-paso y tareas de aritmética, código, JSON e instrucciones (verificadas en las pruebas de cordura 6/6).
- Capacidades multilingües parciales: las pruebas de cordura incluyen turco y ruso, aunque no hay lista oficial de idiomas.
- Decodificación especulativa mediante cabeza MTP (soporte en oMLX; la rama de `mlx-lm` la ignora).
- Solo texto: no procesa imágenes, audio ni vídeo.
- No se menciona soporte de tool calling ni function calling en la información disponible.

## Casos de uso

- Asistente local en Mac con Apple Silicon: el build de 35,7 GB cabe en equipos con 64 GB o más de memoria unificada y ofrece 61,3 tok/s de decodificación sin depender de la nube, útil para entornos con requisitos de privacidad.
- Procesamiento de documentos largos: la ventana de 1M tokens permite analizar libros completos, expedientes o bases de código extensas en una sola pasada, con 2.608,9 tok/s de prefill a 16K de contexto.
- Edición y reescritura de texto: con MTP activado en oMLX la edición de copia alcanza 440,1 tok/s con 100 % de aceptación de borradores, adecuada para tareas iterativas de corrección.
- Generación de código en local: las pruebas de cordura incluyen código y JSON; el modelo puede integrarse en flujos de desarrollo en máquinas Apple sin GPU dedicada.
- Razonamiento con modo thinking para problemas matemáticos o de planificación, desactivándolo cuando se prioriza latencia.
- Servicio compatible con OpenAI vía `omlx serve`, que permite sustituir llamadas a API externas por inferencia local en prototipos y herramientas internas.
- Evaluación e investigación de cuantización: la receta documentada y los scripts de conversión sirven de referencia para estudiar el impacto de la cuantización en arquitecturas MoE con hiperconexión.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. Sí hay mediciones propias del autor sobre Apple M3 Ultra (512 GB, macOS 26.5.2, `mlx` 0.32.5):

| Build | Tamano | Decode | Decode @16K | Prefill @16K | Memoria pico | Perplejidad | Cordura |
|---|---|---|---|---|---|---|---|
| 4bit (esta ficha) | 35,7 GB | 61,3 tok/s | 55,2 tok/s | 2608,9 tok/s | 38,3 GB | 8,926 (+0,013) | 6/6 |
| 6bit | 45,2 GB | 53,4 tok/s | 48,4 tok/s | 2485,2 tok/s | 47,8 GB | 8,923 (+0,010) | 6/6 |
| 8bit | 59,0 GB | 52,3 tok/s | 47,7 tok/s | 2606,3 tok/s | 61,6 GB | 8,920 (+0,007) | 6/6 |
| bf16 | 111,1 GB | 47,2 tok/s | 43,0 tok/s | 2605,9 tok/s | 113,6 GB | 8,913 (+0,000) | 6/6 |

Rendimiento con MTP en oMLX (M3 Ultra, prompt de 4K, thinking desactivado):

| Prompt | Thinking | MTP off | MTP on | Aceleración | Aceptación |
|---|---|---|---|---|---|
| 4K | off | 119,5 tok/s | 215,6 tok/s | 1,80x | 90 % |
| Edición de copia | off | 120,8 tok/s | 440,1 tok/s | 3,64x | 100 % |

La salida codiciosa de 384 tokens con la cabeza MTP activada y desactivada es idéntica token a token. El autor advierte que son ejecuciones únicas en una sola máquina, no una suite de benchmarks.

## Requisitos de hardware

- Memoria: 38,3 GB de pico a 16K de contexto; el archivo ocupa 35,7 GB en disco. Se recomienda un Mac con 48 GB de memoria unificada como mínimo y 64 GB o más para contextos largos.
- GPU: exclusivamente Apple Silicon (M1/M2/M3/M4 y variantes Pro, Max y Ultra). No hay soporte CUDA en este formato.
- Consumer GPU: no aplica a GPU NVIDIA o AMD; en Apple, cabe en equipos de gama alta con memoria unificada suficiente.
- Despliegue: `mlx-lm` desde la rama `qwen4-moe` (PR ml-explore/mlx-lm#2140, aún sin fusionar) con `trust_remote_code`, o bien oMLX (`brew install jundot/omlx/omlx`) con API compatible con OpenAI y soporte de MTP.
- Latencia y throughput: 61,3 tok/s de decodificación en M3 Ultra con `mlx-lm`; 119,5 tok/s en oMLX sin MTP y 215,6 tok/s con MTP (prompt de 4K, thinking desactivado); prefill de 2.608,9 tok/s a 16K.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Licencia | Formato | Rendimiento |
|---|---|---|---|---|---|---|
| Qwen4-35B-A3B MLX 4bit (esta ficha) | 35B | 3B | 1M | Apache 2.0 | MLX 4bit | 61,3 tok/s (M3 Ultra, mlx-lm); 215,6 tok/s con MTP |
| Qwen4-35B-A3B MLX 6bit | 35B | 3B | 1M | Apache 2.0 | MLX 6bit | 53,4 tok/s; perplejidad 8,923 |
| Qwen4-35B-A3B MLX 8bit | 35B | 3B | 1M | Apache 2.0 | MLX 8bit | 52,3 tok/s; perplejidad 8,920 |
| Qwen4-35B-A3B MLX bf16 | 35B | 3B | 1M | Apache 2.0 | MLX bf16 | 47,2 tok/s; perplejidad 8,913 |

No se dispone de comparativas con modelos de otros fabricantes en la información proporcionada.

## Limitaciones y advertencias

- Requiere una rama no fusionada de `mlx-lm` (PR #2140) y `trust_remote_code` para el tokenizador; la versión publicada 0.32.2 no reconoce la arquitectura `qwen4_moe`.
- El modo thinking está activado por defecto en la plantilla de chat: con `max_tokens` pequeño puede devolver solo razonamiento sin respuesta final. Es necesario pasar `enable_thinking=False` para respuestas directas.
- Solo texto: no admite visión, audio ni vídeo; para imágenes hay que usar el modelo VL hermano.
- Exclusivo de Apple Silicon: no se puede ejecutar en GPU NVIDIA, AMD ni en CPU x86 con este formato.
- Riesgo de alucinación no cuantificado en la información disponible; no hay benchmarks de fiabilidad.
- No se documentan sesgos conocidos ni lista oficial de idiomas soportados.
- Las mediciones de rendimiento son ejecuciones únicas en una sola máquina (M3 Ultra, 512 GB); no constituyen una suite de benchmarks reproducible.
- La cuantización uniforme a 4 bits degrada gravemente la perplejidad (11,945 frente a 8,913); no debe sustituirse la receta por `mlx_lm.convert -q`.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar los términos del modelo base Qwen4-35B-A3B por si imponen condiciones adicionales.

## Enlaces

- Hugging Face: https://huggingface.co/donedynamics/Qwen4-35B-A3B-MLX-4bit
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Build 6bit: https://huggingface.co/donedynamics/Qwen4-35B-A3B-MLX-6bit
- Build 8bit: https://huggingface.co/donedynamics/Qwen4-35B-A3B-MLX-8bit
- Build bf16: https://huggingface.co/donedynamics/Qwen4-35B-A3B-MLX-bf16
- PR de soporte en mlx-lm: https://github.com/ml-explore/mlx-lm/pull/2140
- Rama qwen4-moe: https://github.com/jundot/mlx-lm/tree/7b35ab57159442082a64f0a8282ea61b4940cd17
- Script de conversión: https://github.com/devrim-1283/donelabs-mlx-builds/blob/master/scripts/convert_qwen4.py
- Scripts y resultados: https://github.com/devrim-1283/donelabs-mlx-builds/tree/master/scripts y https://github.com/devrim-1283/donelabs-mlx-builds/tree/master/results
- oMLX: https://github.com/jundot/omlx
