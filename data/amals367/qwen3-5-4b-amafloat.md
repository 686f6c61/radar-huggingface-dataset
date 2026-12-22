# AmaLS367/Qwen3.5-4B-AmaFloat

## Resumen

Qwen3.5-4B-AmaFloat es un reempaquetado sin pérdida de los pesos BF16 del modelo Qwen/Qwen3.5-4B, publicado por el usuario AmaLS367 bajo el proyecto AmaFloat. No es un modelo nuevo ni un ajuste fino: los 738 tensores del modelo base se almacenan en un formato propietario (`.amaf`) que aplica codificación Huffman canónica al byte alto de cada peso BF16 y deja el byte bajo sin comprimir, logrando una reducción del 32,75 % en disco (de 9.320 GB a 6.268 GB) con reconstrucción bit-exacta verificada.

La relevancia de esta ficha radica en la eficiencia de memoria: con el runtime AmaFloat y la opción `--hz`, el kernel CUDA decodifica los pesos en registros durante la inferencia, reduciendo el uso de VRAM de 8562 MiB a 6226 MiB en una Tesla T4 (2.28 GiB menos) con una caída de velocidad de decodificación de solo el 1,25 % (29.94 tok/s frente a 30.32 tok/s). El modelo base Qwen3.5-4B es un transformer de 4.000 millones de parámetros con licencia Apache-2.0, orientado a generación de texto y conversación.

El proyecto se encuentra en versión v0.1.0, con soporte CUDA (sm_75+), un notebook de Colab para T4 gratuita y un runtime propio. Es una propuesta experimental de compresión de pesos más que un modelo listo para producción con ecosistema estándar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (heredada de Qwen3.5-4B; detalles internos no disponibles) |
| Parametros totales | 4B (según denominación del modelo base) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Sin cuantización: pesos BF16 con compresión sin pérdida (Huffman sobre byte alto) |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 (heredada del modelo base) |
| Formato de pesos | `.amaf` v3 (2 shards, 6.267.899.700 bytes); safetensors BF16 originales restaurables mediante `amafloat decompress` |

## Arquitectura y entrenamiento

El modelo subyacente es Qwen/Qwen3.5-4B, un transformer de 4.000 millones de parámetros desarrollado por el equipo Qwen. Esta publicación no modifica la arquitectura ni los pesos: el entrenamiento es exactamente el del modelo base, y no se ha realizado ningún ajuste fino, RLHF ni DPO adicional en este repositorio.

La innovación técnica reside en el códec AmaFloat. Cada peso BF16 de 16 bits se descompone en dos bytes: el byte alto (bit de signo más 7 bits de exponente) se codifica con Huffman canónico, y el byte bajo (1 bit de exponente más mantisa) se almacena en bruto. La verificación `amafloat verify` confirma la reconstrucción bit-exacta de los 738 tensores. Con `--hz`, el kernel CUDA decodifica los pesos en registros a medida que se usan, manteniendo la representación comprimida en VRAM. La garantía de exactitud aplica a los pesos, no a los resultados en coma flotante entre kernels distintos.

## Capacidades

- Generación de texto y conversación multi-turno (pipeline `text-generation`, tag `conversational`).
- Razonamiento y matemáticas básicas: la model card muestra como ejemplo la pregunta "What is 2+2?" y el prompt "The capital of France is".
- Capacidades del modelo base Qwen3.5-4B: no detalladas en la información disponible; no se confirma soporte de tool calling, agentes, visión ni modo de razonamiento extendido (etiquetas think).
- Multilingüismo: no disponible.
- Visión: el modelo base incluye ficheros de processor, pero la model card indica explícitamente que la inferencia de visión no fue evaluada.

## Casos de uso

- Inferencia en GPU con VRAM limitada: el caso principal del proyecto. En una Tesla T4 (16 GB), el formato `.amaf` con `--hz` reduce el uso de VRAM de 8562 MiB a 6226 MiB, dejando más espacio para el contexto KV y permitiendo ejecutar un modelo de 4B en GPUs de gama media con margen.
- Despliegue en entornos con poco almacenamiento: el peso en disco baja de 9.320 GB a 6.268 GB, útil en contenedores, imágenes de disco o nodos edge con cuotas de almacenamiento estrictas.
- Generación de texto conversacional en prototipos: el runtime AmaFloat ofrece modo `--chat` con plantilla de chat incluida en el repositorio, adecuado para pruebas de diálogo en local o en Colab.
- Investigación en compresión de pesos: el códec y los checksums SHA-256 publicados permiten reproducir y auditar la reconstrucción bit-exacta, sirviendo de base para estudiar compresión sin pérdida de pesos BF16.
- Evaluación comparativa de runtimes: al usar el mismo runner AmaFloat para la línea base BF16 y el formato `.amaf`, se pueden medir diferencias de VRAM y throughput sin sesgo de implementación.
- Restauración a safetensors para pipelines estándar: mediante `amafloat decompress` se recuperan los dos shards BF16 originales, permitiendo usar el modelo con Transformers, vLLM u otras herramientas tras la conversión.

## Benchmarks y rendimiento

Datos publicados en la model card (Google Colab, Tesla T4, AmaFloat v0.1.0, CUDA, `.amaf` v3; prompt `The capital of France is`, `--max-tokens 256 --ignore-eos`, 255 pasos de decodificación cronometrados, una ejecución por formato):

| Métrica | BF16 `.safetensors` | `.amaf` + `--hz` |
|---|---:|---:|
| Pesos en disco | 9.320 GB | 6.268 GB |
| VRAM reportada por el runner | 8562 MiB | 6226 MiB |
| Decodificación (tok/s) | 30.32 | 29.94 |
| Texto generado | idéntico | idéntico |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: 6226 MiB con `.amaf` + `--hz` en Tesla T4 (medido); 8562 MiB con BF16 en el mismo runner.
- GPU recomendadas: Tesla T4 (probada). El proyecto requiere CUDA sm_75 o superior, por lo que son compatibles GPUs desde Turing en adelante (RTX 20xx/30xx/40xx, A100, H100), aunque no hay mediciones publicadas en otras.
- Cabe en GPU de consumo: sí, en GPUs con al menos ~8 GB de VRAM según la medición en T4; no hay datos para GPUs de 6 GB o menos.
- Opciones de despliegue: runtime AmaFloat v0.1.0 (bundle CUDA) y notebook de Colab. Transformers no puede cargar `.amaf` directamente; es necesario usar AmaFloat o restaurar los safetensors BF16 primero. No hay soporte publicado para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 29.94 tok/s en decodificación sobre Tesla T4 con `.amaf` + `--hz` (una ejecución); sin datos de prefill ni de otras GPUs.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.5-4B-AmaFloat | 4B | No disponible | `.amaf` (comprimido sin pérdida) | Apache-2.0 | Hugging Face, runtime AmaFloat |
| Qwen/Qwen3.5-4B | 4B | No disponible | safetensors BF16 | Apache-2.0 | Hugging Face, ecosistema estándar |
| Alternativas de 4B de otros proveedores | No disponible | No disponible | No disponible | No disponible | No disponible |

La única comparativa con datos concretos es frente al modelo base: mismos pesos bit-exactos, 32,75 % menos de bytes en disco, 2,28 GiB menos de VRAM en T4 y un 1,25 % menos de velocidad de decodificación.

## Limitaciones y advertencias

- Transformers no puede cargar `.amaf` directamente; se requiere el runtime AmaFloat o restaurar los safetensors BF16 con `amafloat decompress`.
- Solo se ha probado generación de texto; la inferencia de visión no fue evaluada pese a que el repositorio incluye ficheros de processor.
- La garantía de reconstrucción bit-exacta aplica a los pesos, no a los resultados en coma flotante entre kernels distintos.
- Las mediciones de VRAM y velocidad provienen de una única ejecución en Tesla T4 y dependen de la GPU, la longitud de contexto y el runtime; no hay datos de otras configuraciones.
- El proyecto está en v0.1.0, con 0 descargas y 0 likes en el momento de la consulta; no hay evidencia de uso en producción ni de mantenimiento a largo plazo.
- El modelo base no detalla sesgos conocidos, riesgo de alucinación, idiomas soportados ni longitud de contexto en la información disponible.
- Licencia Apache-2.0 heredada del modelo base: permite uso comercial, pero el código y el formato `.amaf` dependen del proyecto AmaFloat, también Apache-2.0.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/AmaLS367/Qwen3.5-4B-AmaFloat
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Código y runtime AmaFloat: https://github.com/AmaLS367/AmaFloat
- Release v0.1.0 (bundle CUDA): https://github.com/AmaLS367/AmaFloat/releases/tag/v0.1.0
- Notebook de Colab: https://colab.research.google.com/github/AmaLS367/AmaFloat/blob/master/notebooks/amafloat_colab.ipynb
- Colección AmaFloat: https://huggingface.co/collections/AmaLS367/amafloat
