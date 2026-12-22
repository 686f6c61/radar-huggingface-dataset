# AmaLS367/Qwen3-4B-AmaFloat

## Resumen

Qwen3-4B-AmaFloat es un reempaquetado sin pérdida (lossless) de los pesos BF16 del modelo Qwen/Qwen3-4B, publicado por el usuario AmaLS367 bajo el proyecto AmaFloat. No se trata de un modelo nuevo ni de un fine-tuning: los 398 tensores se reconstruyen bit a bit idénticos a los del modelo original, pero almacenados en un formato propietario (`.amaf`) que reduce el peso en disco de 8,045 GB a 5,436 GB (un 32,43 % menos de bytes).

La innovación reside en la codificación de pesos: AmaFloat aplica Huffman canónico al byte alto de cada peso BF16 (signo y 7 bits de exponente) y almacena el byte bajo sin comprimir, de modo que el kernel CUDA puede decodificar los pesos en registros durante la inferencia. Según los datos del autor, esto permite ejecutar el modelo con 5778 MiB de VRAM en una Tesla T4 frente a 7986 MiB en BF16, a costa de una caída del 7,15 % en throughput de decodificación (29,75 tok/s frente a 32,04 tok/s).

Es relevante para desarrolladores que necesitan desplegar Qwen3-4B en GPUs con VRAM limitada (por ejemplo, T4 de 16 GB en entornos cloud) sin recurrir a cuantización con pérdida. La contrapartida es que Transformers no puede cargar los ficheros `.amaf` directamente: hace falta el runtime `amafloat-run` del proyecto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (heredada de Qwen/Qwen3-4B; no se detalla en la ficha del repack) |
| Parametros totales | 4B (modelo base Qwen3-4B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (el benchmark usa `--ctx 512`) |
| Tipos de cuantizacion | Sin cuantizacion: pesos BF16 sin perdida en formato `.amaf` (Huffman sobre byte alto + byte bajo crudo) |
| Idiomas soportados | No disponible en la informacion proporcionada |
| Licencia | Apache-2.0 |
| Formato de pesos | `.amaf` (formato propietario, 3 ficheros, 5.435.740.344 bytes); no compatible con safetensors/GGUF |

## Arquitectura y entrenamiento

El modelo subyacente es Qwen/Qwen3-4B, un transformer de 4.000 millones de parámetros desarrollado por el equipo Qwen. Esta ficha no aporta detalles adicionales sobre la arquitectura interna, los datos de entrenamiento, el número de tokens vistos ni si hubo etapas de RLHF o DPO; esa información corresponde a la model card del modelo base, no a este repack.

La contribución técnica de AmaFloat es exclusivamente de compresión de pesos. Cada peso BF16 de 16 bits se divide en dos bytes: el byte alto (bit de signo más 7 bits de exponente) se codifica con Huffman canónico, y el byte bajo (1 bit de exponente más mantisa) se guarda tal cual. Con la opción `--hz`, el kernel CUDA decodifica los pesos en registros a medida que se consumen, manteniendo en VRAM la representación comprimida en lugar de la descomprimida. El autor indica que `amafloat verify` confirmó la reconstrucción bit-exacta de los 398 tensores, aunque aclara que esa garantía aplica a los pesos y no a los resultados en coma flotante entre kernels distintos.

## Capacidades

Las capacidades son las del modelo base Qwen3-4B, ya que el repack no altera los pesos:

- Generación de texto conversacional y de propósito general (`pipeline_tag: text-generation`, tag `conversational`).
- Razonamiento y matemáticas: Qwen3 incorpora modo de pensamiento con etiquetas think, aunque esta ficha no documenta su comportamiento en el repack.
- Generación de código y soporte de tool calling / function calling, heredados de Qwen3-4B.
- Capacidades multilingües del modelo base (los idiomas concretos no se listan en la información disponible).
- Ejecución con decodificación de pesos en registros mediante el kernel CUDA de AmaFloat (`--hz`), con requisito de CUDA sm_75 o superior.
- No se documentan capacidades de visión, audio ni agentes multi-paso específicas en esta ficha.

## Casos de uso

- Despliegue en GPUs con VRAM ajustada: en una Tesla T4 de 16 GB, el repack reduce el uso de VRAM de 7986 MiB a 5778 MiB, lo que deja más margen para el contexto KV y permite servir Qwen3-4B en instancias cloud económicas sin cuantizar.
- Inferencia en entornos con almacenamiento limitado: los 5,436 GB en disco frente a 8,045 GB reducen el coste de almacenamiento y el tiempo de descarga de imágenes de contenedor o de réplicas en un clúster.
- Evaluación comparativa de precisión: al ser bit-exacto respecto a BF16, sirve para verificar que una pipeline de compresión no degrada la calidad del modelo antes de adoptarla en producción.
- Investigación en compresión de pesos: el código de Huffman sobre el byte alto y el kernel de decodificación en registros son un punto de partida reproducible para probar esquemas lossless en otros modelos BF16.
- Servicio de chat de propósito general: al conservar íntegros los pesos de Qwen3-4B, mantiene las capacidades conversacionales y de razonamiento del original para asistentes y prototipos.
- Integración en pipelines de generación de código o tool calling: el modelo base soporta function calling, y el repack permite ejecutarlo en hardware más modesto que el requerido por BF16 estándar.

## Benchmarks y rendimiento

Datos del autor en Google Colab con Tesla T4, AmaFloat v0.1.0, CUDA y formato `.amaf` v3. Prompt `The capital of France is`, `--ctx 512 --max-tokens 256 --ignore-eos`, 255 pasos de decodificación cronometrados, una ejecución por formato:

| Metrica | BF16 `.safetensors` | `.amaf` + `--hz` |
|---|---:|---:|
| Pesos en disco | 8,045 GB | 5,436 GB |
| VRAM reportada por el runner | 7986 MiB | 5778 MiB |
| Decodificacion (tok/s) | 32,04 | 29,75 |
| Texto generado | Coincidente | Coincidente |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. El autor advierte de que los resultados dependen de la GPU, el contexto y el runtime.

## Requisitos de hardware

- VRAM estimada: 5778 MiB con `--hz` en Tesla T4 según el autor, frente a 7986 MiB en BF16 estándar (cifras del runner, no del pico absoluto del proceso).
- GPU recomendadas: el proyecto exige CUDA sm_75 o superior; el benchmark se realizó en Tesla T4. No hay datos publicados para A100, H100 ni RTX 4090.
- GPU de consumo: cabe en tarjetas con al menos 8 GB de VRAM en la configuración medida (5778 MiB de pesos más overhead de contexto y runtime); no se documentan pruebas en RTX 3060, 4070 o 4090.
- Opciones de despliegue: exclusivamente `amafloat-run` con backend CUDA desde el release v0.1.0 (`amafloat-colab.tar.gz`). Transformers no puede cargar `.amaf` directamente; no hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 29,75 tok/s de decodificación en Tesla T4 con contexto 512 y 256 tokens máximos, un 7,15 % por debajo de BF16 (32,04 tok/s).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / compresion | Rendimiento | Licencia |
|---|---|---|---|---|---|
| Qwen3-4B-AmaFloat | 4B | No disponible | `.amaf` lossless, 5,436 GB | 29,75 tok/s en T4; bit-exacto a BF16 | Apache-2.0 |
| Qwen/Qwen3-4B (BF16) | 4B | No disponible | safetensors BF16, 8,045 GB | 32,04 tok/s en T4 | Apache-2.0 |
| Qwen3-4B en GGUF Q4_K_M | 4B | No disponible | GGUF cuantizado con perdida | No disponible en esta informacion | Apache-2.0 |
| Qwen3-4B en AWQ / GPTQ 4-bit | 4B | No disponible | Cuantizacion con perdida | No disponible en esta informacion | Apache-2.0 |

La diferencia clave frente a GGUF o AWQ/GPTQ es que AmaFloat no introduce pérdida de precisión en los pesos, a cambio de una reducción menor de tamaño (32,43 % frente al 50-75 % típico de las cuantizaciones de 4 bits) y de requerir un runtime propio con CUDA.

## Limitaciones y advertencias

- Compatibilidad restringida: los ficheros `.amaf` solo se cargan con `amafloat-run`; no funcionan con Transformers, vLLM, llama.cpp, Ollama ni TGI.
- Requisito de hardware: el kernel `--hz` necesita CUDA sm_75 o superior; no hay backend CPU documentado.
- Penalización de rendimiento: la decodificación cae un 7,15 % en la medición del autor (29,75 frente a 32,04 tok/s); en otros contextos o GPUs la penalización puede variar.
- Garantía limitada: la reconstrucción bit-exacta aplica a los pesos (398 tensores verificados), no a los resultados en coma flotante entre kernels distintos.
- Madurez del proyecto: versión v0.1.0, 0 descargas y 0 likes en el momento de la consulta; sin comunidad ni soporte documentado.
- Riesgo de alucinación y sesgos: los inherentes a Qwen3-4B; esta ficha no aporta evaluaciones específicas.
- Idiomas y contexto: no se detallan en la información disponible; el benchmark usa contexto 512, lo que no permite inferir la ventana máxima real.
- Licencia: Apache-2.0 permite uso comercial, pero conviene revisar también las condiciones del modelo base Qwen3-4B y del runtime AmaFloat.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/AmaLS367/Qwen3-4B-AmaFloat
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B (revisión 1cfa9a7208912126459214e8b04321603b3df60c)
- Repositorio AmaFloat: https://github.com/AmaLS367/AmaFloat
- Release v0.1.0: https://github.com/AmaLS367/AmaFloat/releases/tag/v0.1.0
- Notebook de Colab: https://colab.research.google.com/github/AmaLS367/AmaFloat/blob/master/notebooks/amafloat_colab.ipynb
