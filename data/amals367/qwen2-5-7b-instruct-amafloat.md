# AmaLS367/Qwen2.5-7B-Instruct-AmaFloat

## Resumen

AmaFloat es un proyecto de compresión sin pérdidas de pesos en formato BF16 aplicado al modelo Qwen2.5-7B-Instruct. No se trata de un finetune ni de una cuantización: los pesos son bit a bit idénticos al checkpoint original de Qwen (verificados los 339 tensores de los 4 shards), pero empaquetados en un formato propietario `.amaf` que reduce el peso en disco de 15,231 GB a 10,257 GB (67,3 % del original). El autor es AmaLS367 y la licencia es Apache 2.0, heredada del modelo base.

La innovación es puramente de compresión: el byte alto de cada valor BF16 (signo, exponente y bit superior de mantisa) tiene una distribución muy sesgada en redes entrenadas (~2,6 bits de entropía) y se codifica con Huffman canónico limitado en longitud, mientras que el byte bajo se almacena en crudo. La decodificación se realiza en registros dentro del propio GEMV, respetando el mismo orden de evaluación FMA que el kernel BF16 estándar, por lo que los logits son idénticos.

El resultado práctico es que Qwen2.5-7B-Instruct puede ejecutarse en una GPU de 16 GB (Tesla T4 de Colab gratuita) donde BF16 no cabe: 10.344 MiB totales frente a los 14.525 MiB de pesos que requiere BF16, con un decode de 16,7 tok/s. Es relevante porque demuestra que es posible servir modelos de 7B en hardware de gama baja sin sacrificar precisión numérica, aunque a costa de un runtime propio en Rust y de renunciar a transformers, vLLM y al resto del ecosistema estándar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2), pesos idénticos al base |
| Parametros totales | 7,6 mil millones (heredados de Qwen2.5-7B-Instruct) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 32.768 tokens (heredada del base Qwen2.5-7B-Instruct) |
| Tipos de cuantizacion | No aplica: compresión sin pérdidas BF16 (no es cuantización); formato `.amaf` |
| Idiomas soportados | No disponible en la model card (el base Qwen2.5 soporta 29 idiomas) |
| Licencia | Apache 2.0 |
| Formato de pesos | `.amaf` (formato propietario del runtime AmaFloat); convertible a `.safetensors` BF16 bit-exacto mediante `amafloat decompress` |

## Arquitectura y entrenamiento

El modelo subyacente es Qwen2.5-7B-Instruct, un transformer decoder-only denso de 7,6 mil millones de parámetros desarrollado por Alibaba Qwen, con atención de tipo GQA y contexto de 32.768 tokens. No hay entrenamiento adicional en este repositorio: es un repack sin pérdidas del checkpoint oficial.

La contribución técnica de AmaFloat es un códec de compresión de pesos: cada valor BF16 de 16 bits se descompone en byte alto (signo + exponente + bit 6 de mantisa) y byte bajo (cola de mantisa). El byte alto se codifica con Huffman canónico limitado en longitud y se decodifica mediante LUT; el byte bajo se guarda en crudo. La decodificación se integra en el kernel GEMV con el mismo orden de evaluación FMA que el kernel BF16, lo que garantiza logits idénticos. El flag `--hz` mantiene los pesos comprimidos en VRAM y ejecuta el paso de decode completo de Qwen2 en un único kernel CUDA persistente (megakernel). El proceso de verificación `amafloat verify` decodifica los 339 tensores y comprueba la igualdad byte a byte con el original. No hay datos de entrenamiento propios, RLHF ni DPO asociados a este repositorio.

## Capacidades

- Generación de texto conversacional y razonamiento, heredados íntegramente de Qwen2.5-7B-Instruct (los pesos son bit-exactos).
- Generación de código y matemáticas a nivel del modelo base.
- Soporte de tool calling y function calling, heredado del instruct base.
- Capacidades multilingües del base (29 idiomas según Qwen), aunque no se listan en esta model card.
- Modo chat mediante el flag `--chat` del runtime `amafloat-run`.
- No incluye visión, audio ni modo thinking explícito (el base Qwen2.5-7B-Instruct no es multimodal).
- Capacidad diferencial del formato: ejecución en GPUs de 16 GB donde BF16 no cabe, con salidas idénticas.

## Casos de uso

- Inferencia de Qwen2.5-7B-Instruct en GPUs de 16 GB: el caso principal. Permite servir el modelo en una Tesla T4 (Colab gratuito) o en GPUs consumer con 16 GB donde el checkpoint BF16 provoca OOM, manteniendo la precisión original.
- Prototipado e investigación en entornos con VRAM limitada: investigadores que necesitan el comportamiento exacto de Qwen2.5-7B sin disponer de A100/H100 pueden usar el formato `.amaf` con `--hz` para validar resultados reproducibles bit a bit.
- Despliegue en GPUs de portátil RTX 30/40: en GPUs memory-bound el autor reporta entre un 7 % y un 20 % más de velocidad que BF16 gracias al menor tráfico de memoria.
- Archivado y distribución de checkpoints: el repack reduce el tamaño en disco un 32,7 % sin pérdida, útil para almacenar o transferir el modelo conservando la posibilidad de restaurar el `.safetensors` original byte a byte.
- Benchmarking de kernels y runtimes: sirve como referencia para comparar implementaciones GEMV/megakernel contra el kernel BF16 estándar con logits idénticos como ground truth.
- Educación y demostraciones de compresión de pesos: el código y el notebook de Colab permiten ilustrar compresión Huffman aplicada a tensores reales de un LLM con verificación de integridad.

## Benchmarks y rendimiento

Datos publicados por el autor en Tesla T4 (16 GB, sm_75, Colab gratuito, driver 580.82, CUDA 13.0):

| Métrica | BF16 `.safetensors` | AmaFloat `.amaf` + `--hz` |
|---|---|---|
| Tamaño en disco | 15,231 GB | 10,257 GB (67,3 %) |
| Pesos GEMV en VRAM | 14.525 MiB | 9.990 MiB |
| Ejecuta en T4 de 16 GB | No (OOM) | Sí, 10.344 MiB totales |
| Decode (400 tokens, batch 1) | No disponible | 16,7 tok/s (16,5–16,9 en 3 ejecuciones) |
| Perplejidad WikiText-2 (1023 tokens) | No disponible | 5,5902 |
| Carga (`.amaf` a layout GPU, 2 núcleos CPU) | No disponible | ~131 s |
| Pico de RAM host | No disponible | ~7,5 GB (tensores decodificados uno a uno) |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K) en la información disponible; al ser pesos bit-exactos, serían idénticos a los de Qwen2.5-7B-Instruct. En GPUs con suficiente ancho de banda, `--hz` decodifica ~10 % más lento que BF16; en GPUs memory-bound de portátil RTX 30/40 es 7–20 % más rápido.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato | Licencia | Ejecutable en 16 GB |
|---|---|---|---|---|---|
| Qwen2.5-7B-Instruct (BF16) | 7,6 B | 32.768 | safetensors | Apache 2.0 | No (OOM en T4) |
| Qwen2.5-7B-Instruct-AmaFloat | 7,6 B | 32.768 | `.amaf` | Apache 2.0 | Sí (10.344 MiB) |
| Qwen2.5-7B-Instruct-GGUF Q4_K_M | 7,6 B | 32.768 | GGUF | Apache 2.0 | Sí, con cuantización con pérdida |
| Qwen2.5-7B-Instruct-AWQ | 7,6 B | 32.768 | safetensors AWQ | Apache 2.0 | Sí, con cuantización 4-bit |

La diferencia clave frente a GGUF o AWQ es que AmaFloat no introduce error de cuantización: los logits son idénticos al BF16. La contrapartida es que solo funciona con el runtime propio y no con vLLM, llama.cpp, Ollama ni transformers.

## Limitaciones y advertencias

- `transformers` y `vLLM` no pueden leer `.amaf`; el uso requiere compilar el runtime Rust de AmaFloat o el notebook de Colab.
- El megakernel `--hz` necesita GPU NVIDIA con `sm_75` o superior y decodifica únicamente con batch 1, por lo que no es apto para serving de alto throughput.
- No es un finetune: los sesgos, alucinaciones y limitaciones son exactamente los de Qwen2.5-7B-Instruct.
- La carga inicial es lenta (~131 s en 2 núcleos de CPU) y consume ~7,5 GB de RAM host durante la decodificación.
- En GPUs con suficiente memoria y ancho de banda, el rendimiento puede ser inferior al BF16 nativo (~10 % más lento en T4).
- La licencia Apache 2.0 de los pesos se hereda del base; el código del runtime también es Apache 2.0.
- Proyecto con 0 descargas y 0 likes en el momento de la consulta: madurez y soporte comunitario limitados.
- El campo de idiomas no está declarado en la model card; conviene consultar la del base para detalles multilingües.

## Enlaces

- Hugging Face: https://huggingface.co/AmaLS367/Qwen2.5-7B-Instruct-AmaFloat
- Repositorio del runtime: https://github.com/AmaLS367/AmaFloat
- Notebook de Colab: https://colab.research.google.com/github/AmaLS367/AmaFloat/blob/master/notebooks/amafloat_colab.ipynb
- Benchmarks de modelos: https://github.com/AmaLS367/AmaFloat/blob/master/docs/model-benchmarks.md
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-7B-Instruct
- Licencia del base: https://huggingface.co/Qwen/Qwen2.5-7B-Instruct/blob/main/LICENSE
