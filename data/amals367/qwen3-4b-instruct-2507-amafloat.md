# AmaLS367/Qwen3-4B-Instruct-2507-AmaFloat

## Resumen

Qwen3-4B-Instruct-2507-AmaFloat es un reempaquetado sin perdida (lossless) de los pesos BF16 del modelo Qwen/Qwen3-4B-Instruct-2507, publicado por el usuario AmaLS367 dentro del proyecto AmaFloat. No es un fine-tune ni una cuantizacion: los 398 tensores se almacenan en un formato propietario `.amaf` que codifica el byte alto de cada valor BF16 con un codigo Huffman canonico de longitud limitada y deja el byte bajo en bruto, de modo que la reconstruccion es bit a bit identica al checkpoint original.

El objetivo es reducir el espacio en disco y, con la opcion `--hz`, la VRAM ocupada por los pesos durante la inferencia. Segun la model card, el repositorio ocupa 5,435 GB en disco (67,55 % del BF16 original, un 32,45 % menos de bytes) y en una Tesla T4 el uso total de VRAM baja de 8498 MiB a 6290 MiB, con un coste de 12,7 % menos de throughput de decodificacion (27,76 tok/s frente a 31,79 tok/s).

Su relevancia es acotada: es un experimento de compresion de pesos y un runtime CUDA propio, no un modelo nuevo. La perplexidad en WikiText-2 (7,2169) y la diferencia maxima de logits (0,0000) coinciden con el BF16 de referencia, por lo que la calidad del modelo base se preserva integramente. La contrapartida es que requiere el runtime AmaFloat (Rust + CUDA sm_75 o superior) y no se puede cargar directamente con `transformers`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Qwen3-4B-Instruct-2507; detalles de capas no disponibles en la informacion proporcionada) |
| Parametros totales | 4B (denominacion del modelo base; desglose exacto no disponible) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | No es cuantizacion: compresion sin perdida de pesos BF16 en formato `.amaf` (Huffman canonico sobre el byte alto + byte bajo en bruto) |
| Idiomas soportados | No disponibles |
| Licencia | Apache-2.0 (heredada del modelo base) |
| Formato de pesos | `.amaf` (formato propietario del runtime AmaFloat); convertible de vuelta a `.safetensors` BF16 bit a bit |

## Arquitectura y entrenamiento

El modelo subyacente es Qwen3-4B-Instruct-2507, un transformer decoder-only de 4.000 millones de parametros en precision BF16, ajustado para instrucciones y conversacion. AmaFloat no modifica la arquitectura ni los pesos: actua exclusivamente sobre la representacion en disco y en memoria. Cada valor BF16 se divide en dos bytes; el byte alto (signo, exponente y bit superior de la mantisa) presenta una distribucion muy sesgada en redes entrenadas (aproximadamente 2,6 bits de entropia segun la model card) y se codifica con un codigo Huffman canonico con tabla de decodificacion LUT, mientras que el byte bajo (cola de mantisa, casi uniforme) se almacena en bruto.

La decodificacion se realiza en registros dentro del kernel GEMV, respetando el mismo orden de evaluacion FMA que el kernel BF16 plano, lo que garantiza resultados identicos. La opcion `--hz` mantiene los pesos comprimidos en VRAM y los descomprime al vuelo durante el calculo; sin ella, el runtime descomprime los pesos al cargarlos. La verificacion `amafloat verify` restauro los 398 tensores bit a bit. No hay datos sobre el entrenamiento del modelo base (tokens, composicion del dataset, RLHF/DPO) en la informacion proporcionada.

## Capacidades

- Generacion de texto conversacional en modo chat (pipeline `text-generation`, tag `conversational`).
- Hereda las capacidades del modelo base Qwen3-4B-Instruct-2507; la model card no detalla cuales son.
- Servidor compatible con la API de OpenAI mediante `amafloat-serve`.
- Inferencia con pesos comprimidos en VRAM (`--hz`) o descomprimidos en carga.
- Descompresion a `.safetensors` BF16 para usar el checkpoint en cualquier otro runtime.
- Soporte de tool calling, agentes, vision, audio o modo thinking: no disponible en la informacion proporcionada.

## Casos de uso

- Inferencia en GPU con VRAM limitada: en una Tesla T4 (15360 MiB) el modo `--hz` reduce el uso total a 6290 MiB frente a 8498 MiB del BF16, lo que deja margen para contexto adicional o procesos concurrentes en tarjetas de 8-16 GB.
- Despliegue de un asistente conversacional autoalojado: el servidor `amafloat-serve` expone una API compatible con OpenAI, de modo que se puede sustituir un endpoint existente sin cambiar el codigo cliente.
- Evaluacion de tecnicas de compresion de pesos: el repositorio sirve como banco de pruebas reproducible con metricas de perplexidad y diferencia de logits frente al BF16 de referencia.
- Almacenamiento y distribucion de checkpoints: el 32,45 % de ahorro en disco (5,435 GB frente a 8,045 GB) reduce el coste de almacenamiento y de transferencia en registros internos.
- Recuperacion del checkpoint original: el comando `amafloat decompress` restaura los `.safetensors` byte a byte, util para pipelines que exigen el formato estandar.
- Educacion e investigacion sobre codificacion Huffman aplicada a tensores: el codigo en Rust y CUDA es abierto (Apache-2.0) y documenta el flujo completo de codificacion y decodificacion en registros.
- Prototipado en Google Colab gratuito: el notebook oficial permite ejecutar el modelo en una T4 sin infraestructura propia.

## Benchmarks y rendimiento

Datos publicados en la model card, medidos en Google Colab con Tesla T4 (15360 MiB, sm_75, driver 580.82.07), batch 1, decodificacion greedy, prompt por defecto, 400 tokens con `--ignore-eos`, media de tres ejecuciones:

| Metrica | BF16 `.safetensors` | `.amaf` → BF16 | `.amaf` + `--hz` |
|---|---:|---:|---:|
| Pesos en disco | 8,045 GB | 5,435 GB | 5,435 GB |
| Pesos GEMV en VRAM | 7671,9 MiB | 7671,9 MiB | 5272,3 MiB |
| VRAM total | 8498 MiB | 8498 MiB | 6290 MiB |
| Decodificacion media (tok/s) | 31,79 | 31,69 | 27,76 |
| Perplexidad WikiText-2 | 7,2169 | 7,2169 | 7,2169 |
| Diferencia maxima de logits | Referencia | 0,0000 | 0,0000 |

La perplexidad se calcula sobre los primeros 1024 tokens de `wiki.test.raw` (1023 evaluados). No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: 6290 MiB en modo `--hz` y 8498 MiB en BF16 sobre Tesla T4, incluyendo pesos y overhead del runtime.
- GPU recomendadas: NVIDIA con CUDA sm_75 o superior (Tesla T4 verificada); el megakernel CUDA no funciona en GPU sin CUDA.
- Cabe en GPU consumer: si, en tarjetas NVIDIA con al menos 8 GB de VRAM en modo `--hz` (los 6290 MiB medidos dejan margen en una RTX 3060 Ti/4060 de 8 GB, aunque no hay mediciones publicadas en esas tarjetas).
- Opciones de despliegue: runtime AmaFloat (`amafloat-run` para CLI y `amafloat-serve` para servidor compatible con OpenAI), compilado con `cargo build --release`; notebook de Google Colab; no es compatible con vLLM, llama.cpp, Ollama ni TGI en formato `.amaf` (habria que descomprimir a `.safetensors`).
- Latencia y throughput: 27,76 tok/s en modo `--hz` y 31,69 tok/s descomprimiendo en carga, medidos en Tesla T4 con batch 1.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Qwen3-4B-Instruct-2507-AmaFloat | 4B | No disponible | `.amaf` (comprimido sin perdida) | Apache-2.0 | 5,435 GB en disco; requiere runtime AmaFloat |
| Qwen/Qwen3-4B-Instruct-2507 (BF16) | 4B | No disponible | `.safetensors` | Apache-2.0 | 8,045 GB en disco; compatible con transformers y cualquier runtime estandar |
| Cuantizaciones GGUF/AWQ/GPTQ del mismo modelo base | 4B | No disponible | GGUF, safetensors cuantizado | Apache-2.0 | Reducen tamano con perdida de precision; no hay datos en la informacion proporcionada |

La diferencia clave frente al BF16 original es el ahorro de disco y VRAM con calidad identica; frente a cuantizaciones con perdida, AmaFloat preserva los pesos exactos a cambio de depender de un runtime propio y de un kernel CUDA especifico.

## Limitaciones y advertencias

- El formato `.amaf` no lo carga `transformers`; es obligatorio usar el runtime AmaFloat o descomprimir previamente a `.safetensors`.
- El megakernel CUDA exige NVIDIA sm_75 o superior; no hay soporte para CPU, AMD ni Apple Silicon en la informacion proporcionada.
- Las mediciones de rendimiento son de una Tesla T4 y no son extrapolables a otras GPU, segun advierte la propia model card.
- La referencia BF16 se midio con el runtime de AmaFloat, no con una implementacion independiente de Transformers.
- El coste de `--hz` es un 12,7 % menos de throughput de decodificacion (27,76 frente a 31,79 tok/s).
- Repositorio con 0 descargas y 0 likes: no hay evidencia de uso en produccion ni validacion externa.
- Riesgo de alucinacion, sesgos e idiomas soportados: no disponibles en la informacion proporcionada; dependen del modelo base Qwen3-4B-Instruct-2507.
- Licencia Apache-2.0 heredada del modelo base; el uso comercial esta permitido con las obligaciones habituales de atribucion y aviso de licencia.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/AmaLS367/Qwen3-4B-Instruct-2507-AmaFloat
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
- Codigo y runtime AmaFloat: https://github.com/AmaLS367/AmaFloat
- Notebook de Google Colab: https://colab.research.google.com/github/AmaLS367/AmaFloat/blob/master/notebooks/amafloat_colab.ipynb
- Metodologia de benchmarks: https://github.com/AmaLS367/AmaFloat/blob/master/docs/model-benchmarks.md#methodology
- Coleccion AmaFloat en Hugging Face: https://huggingface.co/collections/AmaLS367/amafloat
- Licencia del modelo base: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507/blob/main/LICENSE
