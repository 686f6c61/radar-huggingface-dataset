# AmaLS367/Qwen3-8B-AmaFloat

## Resumen

Qwen3-8B-AmaFloat es un reempaquetado sin perdidas (lossless) de los pesos del modelo Qwen3-8B de Alibaba, publicado por el desarrollador independiente AmaLS367 bajo el paraguas del proyecto AmaFloat. No se trata de un ajuste fino ni de una cuantizacion: los pesos son identicos bit a bit a los originales (399 de 399 tensores verificados), pero se almacenan en un formato propietario `.amaf` que aplica codificacion Huffman canonica al byte alto de cada valor BF16 y deja el byte bajo en crudo. El resultado ocupa 11,088 GB en disco (67,7 % del BF16 original de 16,382 GB) y permite ejecutar el modelo completo en una GPU de 16 GB, algo imposible con los pesos BF16.

El modelo hereda todas las capacidades de Qwen3-8B: generacion de texto, razonamiento, codigo, matematicas, soporte multilingue y modo thinking con etiquetas think. La innovacion no esta en el modelo sino en el runtime: AmaFloat incluye un codec, un verificador (`amafloat verify`) y un motor de inferencia (`amafloat-run`) que mantiene los pesos comprimidos en VRAM y ejecuta el paso de decodificacion completo en un unico kernel CUDA persistente, con el mismo orden de evaluacion FMA que el kernel BF16 original.

Es relevante ahora porque demuestra que la compresion sin perdidas de pesos BF16 es viable en produccion y permite desplegar modelos de 8B en hardware consumer modesto (T4, RTX 30/40 de portatil) sin degradar la calidad. La contrapartida es que rompe la compatibilidad con el ecosistema estandar: `transformers`, vLLM o llama.cpp no pueden leer `.amaf`, y el runtime solo funciona en GPU NVIDIA `sm_75+` con batch 1.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Qwen3-8B) |
| Parametros totales | 8 mil millones (heredados de Qwen3-8B) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (heredada de Qwen3-8B) |
| Tipos de cuantizacion | No aplica: compresion sin perdidas BF16 bit-exacta; no hay cuantizacion |
| Idiomas soportados | No disponible en la informacion proporcionada |
| Licencia | Apache 2.0 (heredada del modelo base) |
| Formato de pesos | `.amaf` (formato propietario del runtime AmaFloat); reversible a `.safetensors` BF16 |
| Tamano en disco | 11,088 GB (67,7 % del BF16 de 16,382 GB) |
| Tamano del repo | 11,1 GB |
| Precision | BF16 bit-exacta (100 %, 399/399 tensores) |
| Libreria | `amafloat` (no compatible con `transformers`) |

## Arquitectura y entrenamiento

Este repositorio no introduce entrenamiento ni ajuste alguno: es un reempaquetado de los pesos de Qwen3-8B, un transformer decoder-only denso de 8 mil millones de parametros entrenado por Alibaba. Los detalles de arquitectura interna (numero de capas, dimensiones, atencion, composicion del dataset, fases de RLHF/DPO) corresponden al modelo base y no se detallan en la informacion proporcionada.

La innovacion tecnica reside en el codec AmaFloat. Cada valor BF16 se descompone en dos bytes: el byte alto (signo, exponente y bit superior de mantisa) presenta una distribucion muy sesgada en redes entrenadas (aproximadamente 2,6 bits de entropia), mientras que el byte bajo es casi uniforme. AmaFloat aplica un codigo Huffman canonico con longitud limitada al byte alto y almacena el byte bajo en crudo y en orden natural. La decodificacion se realiza en registros dentro del GEMV, respetando el mismo orden de evaluacion FMA que el kernel BF16 estandar, lo que garantiza logits identicos. El runtime `amafloat-run --hz` mantiene los pesos codificados en VRAM y ejecuta el paso de decodificacion completo en un unico kernel CUDA persistente. No requiere datos de calibracion ni introduce error de cuantizacion.

## Capacidades

- Generacion de texto conversacional multi-turno, heredada de Qwen3-8B.
- Razonamiento y modo thinking (etiquetas think), con la misma calidad que el modelo base al ser pesos identicos.
- Generacion de codigo y matematicas, segun las capacidades del Qwen3-8B original.
- Capacidades multilingues heredadas del modelo base (idiomas concretos no disponibles en la informacion proporcionada).
- Soporte de tool calling y function calling, heredado de Qwen3-8B (no verificado en el runtime AmaFloat).
- Restauracion byte a byte a `.safetensors` BF16 mediante `amafloat decompress`, lo que permite usar cualquier runtime estandar tras la conversion.
- Verificacion de integridad de los 399 tensores con `amafloat verify`.

## Casos de uso

- Despliegue de Qwen3-8B en GPU de 16 GB: el caso principal. En una Tesla T4 de Colab (15360 MiB) los pesos BF16 no caben (out of memory), mientras que AmaFloat ocupa 11528 MiB en total y decodifica a 15,4 tok/s. Util para prototipado y demos en hardware gratuito o de gama baja.
- Investigacion sobre compresion de pesos: el codigo y el formato sirven como referencia para estudiar compresion sin perdidas de redes neuronales, con metricas reproducibles (perplejidad WikiText-2 de 5,8158, tamano en disco, VRAM).
- Inferencia en portatiles con RTX 30/40: en GPUs limitadas por ancho de banda, el modo `--hz` es entre un 7 % y un 20 % mas rapido que BF16, lo que lo hace adecuado para asistentes locales en estaciones de trabajo moviles.
- Evaluacion de modelos con requisitos de fidelidad estricta: al ser bit-exacto, permite comparar resultados contra el modelo base sin el ruido introducido por cuantizaciones de 4 u 8 bits.
- Archivado y distribucion de checkpoints: reduce el peso de descarga un 32,3 % sin perdida, util para almacenar o transferir modelos en entornos con ancho de banda limitado.
- Restauracion a formato estandar: el comando `amafloat decompress` regenera los `.safetensors` originales para alimentar vLLM, TGI o transformers cuando se necesita el ecosistema completo.

## Benchmarks y rendimiento

Datos publicados en la model card, medidos en Tesla T4 (16 GB, sm_75, CUDA 13.0):

| Metrica | BF16 `.safetensors` | AmaFloat `.amaf` + `--hz` |
|---|---|---|
| Tamano en disco | 16,382 GB | 11,088 GB (67,7 %) |
| Pesos GEMV en VRAM | ~15620 MiB | 10834 MiB |
| Ejecuta en T4 de 16 GB | No (out of memory) | Si, 11528 MiB total |
| Decodificacion (400 tokens, batch 1) | No disponible | 15,4 tok/s (15,35–15,36 en 3 ejecuciones) |
| Perplejidad WikiText-2 (1023 tokens) | No disponible | 5,8158 |
| Carga (`.amaf` a GPU, 2 nucleos CPU) | No disponible | ~146 s |
| Pico de RAM del host | No disponible | ~7,5 GB |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K) en la informacion disponible; al ser pesos bit-exactos, serian identicos a los de Qwen3-8B.

## Requisitos de hardware

- VRAM estimada: 11528 MiB para el modelo completo en modo `--hz` (batch 1); 10834 MiB corresponden a pesos GEMV.
- GPU recomendadas: NVIDIA con `sm_75+`; probado en Tesla T4. GPUs Ampere/Ada (A100, RTX 30/40) son compatibles, aunque no hay cifras publicadas para ellas.
- Cabe en GPU consumer: si, en tarjetas de 16 GB (T4, RTX 4060 Ti 16 GB, RTX 4080) segun el diseno; el fabricante solo documenta la T4.
- Opciones de despliegue: exclusivamente el runtime AmaFloat (`amafloat-run`), compilado con `cargo build --release`. No funciona con vLLM, llama.cpp, Ollama, TGI ni `transformers`.
- Latencia y throughput: 15,4 tok/s en T4 en modo `--hz`; en GPUs limitadas por ancho de banda (RTX 30/40 de portatil) el modo `--hz` es un 7–20 % mas rapido que BF16; en T4, un 10 % mas lento que BF16.
- Carga inicial: ~146 s en T4 con 2 nucleos de CPU; pico de RAM del host de ~7,5 GB.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Compatibilidad runtime | Licencia |
|---|---|---|---|---|---|
| Qwen3-8B-AmaFloat | 8B | No disponible | `.amaf` (BF16 lossless) | Solo runtime AmaFloat | Apache 2.0 |
| Qwen/Qwen3-8B (base) | 8B | No disponible | safetensors BF16 | transformers, vLLM, TGI, llama.cpp (via conversion) | Apache 2.0 |
| Cuantizaciones GGUF de Qwen3-8B (p. ej. Q4_K_M) | 8B | No disponible | GGUF | llama.cpp, Ollama | Apache 2.0 |

La diferencia clave frente al modelo base es el tamano (67,7 %) y la posibilidad de ejecutarlo en 16 GB, a costa de perder compatibilidad con el ecosistema. Frente a cuantizaciones GGUF de 4 bits, AmaFloat ofrece fidelidad bit-exacta pero un tamano mayor (11,1 GB frente a ~5 GB) y un runtime mucho mas limitado. No hay datos de rendimiento de benchmarks de calidad en la informacion disponible para comparar numericamente.

## Limitaciones y advertencias

- `transformers` y vLLM no pueden leer `.amaf`; es necesario usar el runtime AmaFloat o restaurar a `.safetensors` con `amafloat decompress`.
- El megakernel requiere GPU NVIDIA `sm_75+` y solo decodifica con batch 1; no hay soporte para batch mayor ni para CPU.
- No es un ajuste fino: los pesos son los de Qwen3-8B, por lo que hereda todos sus sesgos y riesgos de alucinacion.
- El repositorio tiene 0 descargas y 0 likes y fue creado en diciembre de 2026; es un proyecto muy reciente y sin validacion comunitaria.
- El formato `.amaf` es propietario y su continuidad depende de un unico desarrollador; riesgo de mantenimiento a largo plazo.
- La licencia Apache 2.0 se hereda del modelo base; el uso comercial esta permitido, pero conviene revisar la licencia de Qwen3-8B para condiciones adicionales.
- No se documentan los idiomas soportados ni la longitud de contexto en esta ficha; deben consultarse en la model card de Qwen3-8B.
- La carga inicial es lenta (~146 s) y requiere ~7,5 GB de RAM en el host.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/AmaLS367/Qwen3-8B-AmaFloat
- Repositorio del proyecto (codec, runtime, benchmarks): https://github.com/AmaLS367/AmaFloat
- Notebook de Colab: https://colab.research.google.com/github/AmaLS367/AmaFloat/blob/master/notebooks/amafloat_colab.ipynb
- Benchmarks de modelos: https://github.com/AmaLS367/AmaFloat/blob/master/docs/model-benchmarks.md
- Modelo base Qwen3-8B: https://huggingface.co/Qwen/Qwen3-8B
- Licencia del modelo base: https://huggingface.co/Qwen/Qwen3-8B/blob/main/LICENSE
