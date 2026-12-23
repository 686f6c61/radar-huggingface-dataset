# AmaLS367/Qwen2.5-7B-Instruct-AmaFloat

## Resumen

AmaLS367/Qwen2.5-7B-Instruct-AmaFloat es un reempaquetado sin pérdida (lossless) de los pesos BF16 del modelo Qwen2.5-7B-Instruct de Qwen, almacenados en un formato propietario denominado `.amaf` y distribuidos mediante la librería `amafloat`. No es un finetune ni una cuantización: los 339 tensores del checkpoint original se conservan bit a bit, pero comprimidos mediante codificación Huffman canónica sobre el byte alto de cada valor BF16. El resultado reduce el peso en disco de 15,231 GB a 10,257 GB (67,3 % del original) y permite ejecutar el modelo completo en 10.344 MiB de VRAM, algo imposible en BF16 estándar sobre una GPU de 16 GB como la Tesla T4.

El modelo resuelve un problema concreto de despliegue: la inferencia de un transformer de 7B en BF16 requiere unos 14.525 MiB solo para pesos, lo que deja fuera tarjetas de 16 GB muy extendidas (T4, RTX 4060 Ti, RTX 4080). AmaFloat mantiene la precisión exacta y la misma salida de logits que el checkpoint original, a cambio de un runtime propio en Rust/CUDA que decodifica los pesos en registros dentro del kernel GEMV. Es relevante para quienes necesitan inferencia en BF16 exacto en hardware con memoria limitada y no pueden asumir la pérdida de calidad de una cuantización a 4 u 8 bits.

El proyecto lo mantiene un autor individual (AmaLS367) y se publica bajo licencia Apache 2.0 heredada del modelo base. La arquitectura subyacente es la del Qwen2.5-7B-Instruct original (transformer decoder-only denso, 7,61B parámetros, contexto de 131.072 tokens), pero el formato `.amaf` no es compatible con `transformers`, `vLLM` ni `llama.cpp`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only denso (Qwen2.5), empaquetado en formato `.amaf` |
| Parametros totales | 7,61B (heredados de Qwen2.5-7B-Instruct; no se indica cifra explícita en la model card) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible en la model card; el modelo base Qwen2.5-7B-Instruct soporta 131.072 tokens |
| Tipos de cuantizacion | No es cuantización: compresión sin pérdida de BF16 (Huffman canónico sobre el byte alto, byte bajo en crudo) |
| Idiomas soportados | No disponible en la model card |
| Licencia | Apache 2.0 (heredada de Qwen/Qwen2.5-7B-Instruct) |
| Formato de pesos | `.amaf` (formato propietario de AmaFloat, 4 shards); no compatible con safetensors, GGUF ni otros formatos estándar |
| Tamano en disco | 10,257 GB (67,3 % del BF16 original de 15,231 GB) |
| Libreria | `amafloat` (runtime propio en Rust/CUDA) |
| Requisitos de GPU | NVIDIA `sm_75+` (Volta o superior) |

## Arquitectura y entrenamiento

La arquitectura del modelo es idéntica a la de Qwen2.5-7B-Instruct: un transformer decoder-only denso con atención de grupo de consultas (GQA), normalización RMSNorm y embeddings rotatorios (RoPE). No hay cambios en los pesos, el tokenizador ni la configuración del modelo; el repositorio es un reempaquetado del checkpoint original de Qwen. No se ha realizado ningún entrenamiento adicional, RLHF, DPO ni ajuste de ninguna clase.

La innovación técnica está en el códec y el runtime, no en el modelo. Cada valor BF16 se descompone en dos bytes: el byte alto (signo, exponente y bit superior de la mantisa) presenta una distribución muy sesgada en redes entrenadas (aproximadamente 2,6 bits de entropía), mientras que el byte bajo es casi uniforme. AmaFloat codifica el byte alto con un código Huffman canónico de longitud limitada y almacena el byte bajo en crudo. La decodificación se realiza en registros dentro del kernel GEMV, respetando el mismo orden de evaluación FMA que el kernel BF16 estándar, lo que garantiza que los logits coincidan exactamente con los del checkpoint original. El comando `amafloat verify` comprueba la reconstrucción bit a bit de los 339 tensores, y el modo `--hz` mantiene los pesos codificados en VRAM durante toda la decodificación en un único kernel CUDA persistente (megakernel).

## Capacidades

- Generación de texto conversacional multi-turno, heredada de Qwen2.5-7B-Instruct.
- Razonamiento y resolución de problemas de matemáticas y lógica (capacidades del modelo base).
- Generación y comprensión de código en múltiples lenguajes (capacidades del modelo base).
- Soporte de tool calling y function calling (Qwen2.5-7B-Instruct incluye plantillas de chat con herramientas).
- Capacidades multilingües: no detalladas en la model card; el modelo base Qwen2.5 soporta más de 29 idiomas.
- Modo thinking: no disponible en la model card; Qwen2.5-7B-Instruct no es un modelo de razonamiento con etiquetas think.
- Visión y audio: no soportados (modelo de texto).
- Inferencia bit-exacta respecto al checkpoint BF16 original: misma salida de logits, sin degradación por cuantización.

## Casos de uso

- Inferencia en GPU de 16 GB: ejecutar Qwen2.5-7B-Instruct en BF16 exacto sobre una Tesla T4, RTX 4060 Ti o RTX 4080, donde el checkpoint estándar agota la memoria (14.525 MiB de pesos frente a 10.344 MiB totales con AmaFloat).
- Entornos de investigación con requisitos de reproducibilidad: al ser bit-exacto, los resultados numéricos coinciden con los del checkpoint original, lo que permite validar experimentos sin introducir error de cuantización.
- Despliegue en portátiles con RTX 30/40: la model card indica que en GPU limitadas por ancho de banda el modo `--hz` es entre un 7 % y un 20 % más rápido que BF16, útil para prototipado local.
- Servicios de chat de un solo usuario (batch 1): el megakernel está optimizado para decodificación con batch 1, adecuado para asistentes personales o herramientas de escritorio con un único flujo de conversación.
- Evaluación de calidad de modelos en hardware restringido: permite medir perplejidad (WikiText-2: 5,6715 en la configuración de la model card) sin recurrir a cuantización, útil para comparativas justas entre checkpoints.
- Recuperación del checkpoint original: el comando `amafloat decompress` restaura los `.safetensors` byte a byte, por lo que el repositorio sirve como almacenamiento comprimido de un checkpoint BF16 para redistribución o archivo.
- Integración en pipelines de CI con GPU T4 gratuita (Colab): el notebook oficial permite ejecutar el modelo en el tier gratuito de Colab, útil para demos y pruebas automatizadas sin infraestructura propia.

## Benchmarks y rendimiento

Datos publicados en la model card, medidos en Tesla T4 (16 GB, 15.360 MiB, sm_75, Colab gratuito, driver 580.82, CUDA 13.0):

| Metrica | BF16 `.safetensors` | AmaFloat `.amaf` + `--hz` |
|---|---|---|
| Tamano en disco | 15,231 GB | 10,257 GB (67,3 %) |
| Pesos GEMV en VRAM | 14.525 MiB | 9.990 MiB |
| Ejecuta en T4 de 16 GB | No (out of memory) | Si, 10.344 MiB totales |
| Decode (400 tokens, batch 1) | No disponible | 16,7 tok/s (16,5-16,9 en 3 ejecuciones) |
| Perplejidad WikiText-2 (`wiki.test.raw`, 1023 tokens) | No disponible | 5,6715 |
| Tiempo de carga (`.amaf` a GPU, 2 nucleos CPU) | No disponible | ~131 s |
| Pico de RAM del host | No disponible | ~7,5 GB |

La model card indica además que en GPUs limitadas por ancho de banda (RTX 30/40 de portátil) el modo `--hz` es entre un 7 % y un 20 % más rápido que BF16, mientras que en la T4 es aproximadamente un 10 % más lento que BF16 cuando el modelo cabe. No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K) en la información disponible; al ser bit-exacto, los del modelo base Qwen2.5-7B-Instruct serían aplicables, pero no se reproducen aquí.

## Requisitos de hardware

- VRAM para inferencia: 10.344 MiB totales con el modo `--hz` (9.990 MiB de pesos más overhead); en BF16 estándar serían unos 14.525 MiB solo de pesos.
- GPU recomendadas: cualquier NVIDIA con compute capability `sm_75` o superior (T4, V100, A100, H100, RTX 20/30/40/50). El runtime requiere CUDA.
- Cabe en GPU de consumo: sí, en tarjetas de 16 GB o más (RTX 4060 Ti 16 GB, RTX 4080, RTX 4090, RTX 5080). No cabe en tarjetas de 12 GB o menos con este formato.
- Opciones de despliegue: únicamente el runtime AmaFloat (`amafloat-run`) o el notebook de Colab oficial. No es compatible con vLLM, llama.cpp, Ollama, TGI ni `transformers`.
- Latencia y throughput: 16,7 tok/s en Tesla T4 con batch 1 y 400 tokens generados; tiempo de carga de ~131 s desde `.amaf` a layout de GPU con 2 núcleos de CPU.
- RAM del host: pico de ~7,5 GB durante la carga (los tensores se decodifican uno a uno).
- Compilación: el runtime se compila con `cargo build --release` (Rust) y requiere toolchain CUDA.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / runtime | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen2.5-7B-Instruct (BF16 original) | 7,61B | 131.072 tokens | safetensors, transformers/vLLM/llama.cpp | Apache 2.0 | Hugging Face |
| Qwen2.5-7B-Instruct-AmaFloat | 7,61B | No indicado (heredado del base) | `.amaf`, runtime AmaFloat | Apache 2.0 | Hugging Face (87 descargas) |
| Qwen2.5-7B-Instruct-GGUF (cuantizado, p. ej. Q4_K_M) | 7,61B | 131.072 tokens | GGUF, llama.cpp/Ollama | Apache 2.0 | Hugging Face (múltiples repos) |
| Qwen2.5-7B-Instruct-AWQ / GPTQ | 7,61B | 131.072 tokens | safetensors cuantizado, vLLM/TGI | Apache 2.0 | Hugging Face |

Frente a las alternativas cuantizadas, AmaFloat no pierde precisión (bit-exacto) pero ocupa más memoria que un Q4 (10,3 GB frente a ~4,5 GB) y exige un runtime propio. Frente al BF16 original, ahorra un 32,7 % de disco y hace viable la ejecución en 16 GB, pero pierde compatibilidad con todo el ecosistema estándar.

## Limitaciones y advertencias

- Incompatibilidad total con el ecosistema estándar: `transformers`, `vLLM`, `llama.cpp`, `Ollama` y `TGI` no pueden leer `.amaf`. Solo funciona con el runtime AmaFloat o el notebook de Colab.
- Requiere GPU NVIDIA `sm_75+`; no hay soporte para CPU, AMD ni Apple Silicon en la información disponible.
- El megakernel decodifica con batch 1, por lo que no es adecuado para servir múltiples usuarios concurrentes con alto throughput.
- El tiempo de carga es elevado (~131 s en las condiciones medidas), lo que penaliza arranques en frío y escalado elástico.
- Es un reempaquetado, no un finetune: hereda todos los sesgos, riesgos de alucinación y limitaciones del modelo base Qwen2.5-7B-Instruct.
- La model card no detalla los idiomas soportados ni la longitud de contexto efectiva en este formato; hay que remitirse al modelo base.
- Proyecto mantenido por un autor individual, con 87 descargas y 0 likes en el momento de la consulta: madurez y soporte limitados para producción.
- La licencia Apache 2.0 se hereda del modelo base; el uso comercial está permitido, pero conviene revisar los términos del checkpoint original.
- La compresión Huffman depende de la distribución de pesos del checkpoint concreto; no se garantiza la misma tasa de compresión en otros modelos.
- No se han publicado benchmarks de calidad (MMLU, HumanEval, GSM8K) específicos de este repositorio.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/AmaLS367/Qwen2.5-7B-Instruct-AmaFloat
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-7B-Instruct
- Repositorio de código, runtime y benchmarks: https://github.com/AmaLS367/AmaFloat
- Notebook de Colab: https://colab.research.google.com/github/AmaLS367/AmaFloat/blob/master/notebooks/amafloat_colab.ipynb
- Benchmarks comparativos de modelos: https://github.com/AmaLS367/AmaFloat/blob/master/docs/model-benchmarks.md
- Licencia del modelo base: https://huggingface.co/Qwen/Qwen2.5-7B-Instruct/blob/main/LICENSE
