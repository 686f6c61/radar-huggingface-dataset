# donedynamics/Qwen4-35B-A3B-Uncensored-VL-MLX-4bit

## Resumen

Qwen4-35B-A3B-Uncensored-VL-MLX-4bit es una conversión cuantizada a 4 bits en formato MLX del modelo OpenUncensored/Qwen4-35B-A3B-Uncensored, que a su vez es una edición con el mecanismo de rechazo ablacionado (abliterated) del Qwen/Qwen4-35B-A3B original. Lo publica el usuario donedynamics y está pensado específicamente para ejecutarse en Apple Silicon mediante el framework MLX. Se trata de un modelo de arquitectura MoE (mixture of experts) con 35.000 millones de parámetros totales y aproximadamente 3.000 millones activos por token, con una ventana de contexto de 1.048.576 tokens y torre de visión conservada.

El modelo resuelve el problema de desplegar un modelo de gran tamaño con capacidades multimodales (image-text-to-text) en hardware de Apple, manteniendo la fidelidad respecto al modelo en bf16 gracias a una receta de cuantización mixta que preserva en bf16 los mezcladores de hiperconexión y la torre de visión, y coloca embeddings y lm_head en 8 bits. El resultado es un checkpoint de 36,6 GB en disco con una perplejidad de 9,098 frente a 9,035 del bf16, es decir, una degradación mínima.

Su relevancia actual radica en que la arquitectura qwen4_moe aún no está soportada por la versión publicada de mlx-lm (0.32.2), por lo que requiere una rama específica de un pull request abierto. Además, incorpora la cabeza de predicción multi-token (MTP) de Qwen para decodificación especulativa, lo que eleva el rendimiento de decodificación de 118,8 a 204,7 tok/s en un M3 Ultra.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (qwen4_moe) con torre de visión y cabeza MTP |
| Parametros totales | 35B (recuento sin verificar) |
| Parametros activos | ~3B por token |
| Longitud de contexto | 1.048.576 tokens |
| Tipos de cuantizacion | 4 bits mixta (grupo 32, embeddings y lm_head en 8 bits, mezcladores de hiperconexión y torre de visión en bf16); existen builds 6bit, 8bit y bf16 |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (MLX) |

## Arquitectura y entrenamiento

El modelo base es un transformer de mezcla de expertos con cuatro flujos residuales combinados mediante mezcladores de hiperconexión, de ahí que la receta de cuantización los mantenga en bf16: cuantizarlos degrada la perplejidad de forma desproporcionada respecto al ahorro de espacio. La arquitectura incluye una torre de visión que permite entrada image-text-to-text y una cabeza de predicción multi-token (MTP) compuesta por una capa MoE y 31 tensores, publicada por Qwen el 2026-12-07, que habilita decodificación especulativa.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO en la información proporcionada. La edición "uncensored" proviene de OpenUncensored/Qwen4-35B-A3B-Uncensored, que aplica ablación del mecanismo de rechazo sobre el modelo original; el repositorio de donedynamics añade la medición de la tasa de rechazo en cada precisión, un dato que los editores originales no habían medido.

## Capacidades

- Generación de texto conversacional multi-turno con contexto de hasta 1.048.576 tokens.
- Comprensión de imágenes (image-text-to-text) mediante torre de visión conservada en bf16.
- Razonamiento en modo thinking: la plantilla de chat razona por defecto y la respuesta comienza tras cerrar las etiquetas think; se puede desactivar con enable_thinking=False.
- Decodificación especulativa mediante cabeza MTP, con incremento medido de rendimiento.
- Generación de código, aritmética, JSON e instrucciones: validado en el conjunto de sanity (6/6 prompts superados).
- Capacidades multilingües parciales: el sanity incluye turco y ruso, ambos superados.
- Modelo abliterated/uncensored: reduce la tasa de rechazo respecto al original, con medición de retención del efecto en cada cuantización.

## Casos de uso

- Asistente conversacional local en Mac: el modelo puede gestionar conversaciones multi-turno con contexto muy largo (1M tokens) ejecutándose íntegramente en Apple Silicon mediante MLX, sin depender de la nube.
- Análisis de documentos extensos con imágenes: gracias a la ventana de 1M tokens y a la torre de visión, puede procesar manuales, informes o contratos con figuras intercaladas en una sola pasada.
- Generación de código en local: soporta instrucciones de código validadas en el sanity check y puede integrarse en flujos de trabajo de desarrollo sobre estaciones Mac con suficiente memoria unificada.
- Procesamiento de imágenes con descripción y extracción de texto: la verificación de visión (4/4 sobre una imagen sintética con formas y texto) respalda tareas de OCR ligero y descripción de escenas.
- Investigación sobre alineación y seguridad: al ser una edición abliterated con tasas de rechazo medidas por precisión, es útil para estudiar cómo la cuantización afecta al comportamiento de rechazo.
- Prototipado de agentes con razonamiento multi-paso: el modo thinking y la decodificación especulativa permiten iteraciones rápidas en local antes de desplegar en infraestructura mayor.
- Evaluación comparativa de cuantizaciones: los builds 4bit, 6bit, 8bit y bf16 del mismo autor permiten medir el impacto de la precisión en perplejidad, velocidad y memoria sobre el mismo hardware.

## Benchmarks y rendimiento

Datos medidos por el autor en un Mac Studio con Apple M3 Ultra, 512 GB, macOS 26.5.2 y mlx 0.32.5. Decodificación greedy de 128 tokens; perplejidad sobre 64 muestras fijas de 512 tokens.

| Build | Tamano | Decode | Decode @16K | Prefill @16K | Memoria pico | Perplejidad | Sanity |
|---|---|---|---|---|---|---|---|
| 4bit | 36,6 GB | 61,0 tok/s | 54,9 tok/s | 2604,7 tok/s | 39,2 GB | 9,098 (+0,063) | 6/6 |
| 6bit | 46,1 GB | 53,5 tok/s | 48,2 tok/s | 2537,4 tok/s | 48,7 GB | 9,033 (-0,002) | 6/6 |
| 8bit | 59,9 GB | 52,2 tok/s | 47,3 tok/s | 2594,1 tok/s | 62,5 GB | 8,993 (-0,042) | 6/6 |
| bf16 | 112,0 GB | 46,9 tok/s | 42,9 tok/s | 2603,0 tok/s | 114,4 GB | 9,035 (+0,000) | 6/6 |

Con MTP activado, la decodificación del build 4bit alcanza 204,7 tok/s (frente a 118,8 tok/s sin MTP) según la tabla "at a glance", en M3 Ultra con oMLX, prompt de 4K y thinking desactivado. La perplejidad del bf16 de esta familia es 9,035 ± 0,153, por lo que diferencias inferiores a un error estándar se consideran ruido.

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- Memoria pico de 39,2 GB a 16K de contexto para el build 4bit; 48,7 GB para 6bit; 62,5 GB para 8bit; 114,4 GB para bf16.
- Hardware objetivo: Apple Silicon con memoria unificada. Las mediciones se hicieron en un M3 Ultra de 512 GB; un Mac con 64 GB de memoria unificada podría alojar el build 4bit a contextos moderados.
- No es desplegable en GPU NVIDIA ni en consumer GPU convencionales: el formato es MLX y la arquitectura qwen4_moe no está soportada por vLLM, llama.cpp, Ollama ni TGI en la información disponible.
- La versión publicada de mlx-lm (0.32.2) no reconoce la arquitectura; se requiere instalar la rama qwen4-moe-vision del pull request ml-explore/mlx-lm#2141, fijada al commit 9e1accb772d078c8702a5173b0ba4dfc3d50d030, junto con tiktoken y xgrammar.
- El tokenizador es código remoto: es necesario pasar trust_remote_code.
- Rendimiento de referencia: 61,0 tok/s de decodificación y 2604,7 tok/s de prefill a 16K en M3 Ultra para el build 4bit.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Perplejidad | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Uncensored-VL-MLX-4bit | 35B totales, ~3B activos | 1.048.576 | 9,098 | apache-2.0 | MLX, Apple Silicon |
| Qwen4-35B-A3B-Uncensored-VL-MLX-6bit | 35B totales, ~3B activos | 1.048.576 | 9,033 | apache-2.0 | MLX, Apple Silicon |
| Qwen4-35B-A3B-Uncensored-VL-MLX-bf16 | 35B totales, ~3B activos | 1.048.576 | 9,035 | apache-2.0 | MLX, Apple Silicon |
| OpenUncensored/Qwen4-35B-A3B-Uncensored | 35B totales, ~3B activos | no disponible | no disponible | no disponible | formato original |

No se dispone de datos de benchmarks estándar ni de comparación con modelos de otras familias en la información proporcionada.

## Limitaciones y advertencias

- La arquitectura qwen4_moe no está soportada por la versión estable de mlx-lm; depende de una rama no fusionada de un pull request, lo que implica riesgo de rotura y falta de soporte a largo plazo.
- El modelo es abliterated/uncensored: reduce deliberadamente la tasa de rechazo, lo que puede producir contenido inapropiado o dañino y limita su idoneidad para aplicaciones de producción orientadas al público general.
- El recuento de parámetros está sin verificar según la información del repositorio; no debe inferirse el tamaño de pesos ni la VRAM a partir de él.
- La cuantización a 4 bits introduce una degradación de perplejidad de +0,063 respecto al bf16, dentro del ruido estadístico pero no nula.
- El modo thinking está activado por defecto en la plantilla de chat: con max_tokens pequeño puede devolver solo razonamiento sin respuesta final.
- El tokenizador requiere trust_remote_code, lo que implica ejecutar código remoto no auditado.
- No hay información sobre idiomas soportados ni sobre sesgos conocidos del modelo base.
- Las mediciones de rendimiento son ejecuciones únicas en una sola máquina y deben tomarse como orientativas, no como suite de benchmarks.
- Las capacidades de visión se validaron con una única imagen sintética (4/4), lo que constituye una verificación mínima.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/donedynamics/Qwen4-35B-A3B-Uncensored-VL-MLX-4bit
- Modelo base (edición uncensored): https://huggingface.co/OpenUncensored/Qwen4-35B-A3B-Uncensored
- Modelo original de Qwen: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Build 6bit: https://huggingface.co/donedynamics/Qwen4-35B-A3B-Uncensored-VL-MLX-6bit
- Build 8bit: https://huggingface.co/donedynamics/Qwen4-35B-A3B-Uncensored-VL-MLX-8bit
- Build bf16: https://huggingface.co/donedynamics/Qwen4-35B-A3B-Uncensored-VL-MLX-bf16
- Pull request de soporte en mlx-lm: https://github.com/ml-explore/mlx-lm/pull/2141
- Script de conversión: https://github.com/devrim-1283/donelabs-mlx-builds/blob/master/scripts/convert_qwen4.py
- Harness y resultados: https://github.com/devrim-1283/donelabs-mlx-builds/tree/master/scripts y https://github.com/devrim-1283/donelabs-mlx-builds/tree/master/results
