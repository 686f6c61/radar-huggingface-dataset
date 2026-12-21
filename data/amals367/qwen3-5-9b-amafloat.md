# AmaLS367/Qwen3.5-9B-AmaFloat

## Resumen

Qwen3.5-9B-AmaFloat es un reempaquetado sin perdida del checkpoint Qwen/Qwen3.5-9B publicado por el usuario AmaLS367. No es un finetune ni una cuantizacion: los pesos se almacenan en un formato propietario llamado AmaFloat (extension `.amaf`) que codifica el byte alto de cada valor BF16 con Huffman canonico de longitud limitada y deja el byte bajo en bruto, logrando una reduccion del 33 % en disco (12,938 GB frente a 19,306 GB del `.safetensors` original) con reconstruccion bit a bit identica en los 775 tensores del checkpoint.

La relevancia practica es que permite ejecutar el modelo completo en una GPU de 16 GB (Tesla T4 de Colab) donde el BF16 original no cabe: 12.104 MiB de VRAM totales frente a los ~17.400 MiB de pesos que exige el checkpoint estandar. El runtime AmaFloat decodifica en registros dentro del GEMV manteniendo el mismo orden de evaluacion FMA que el kernel BF16, y ofrece un modo `--hz` que mantiene los pesos codificados en VRAM durante toda la decodificacion.

El modelo base Qwen3.5-9B es un transformer de 9B parametros con capas DeltaNet (atencion lineal hibrida) y torre de vision, orientado a generacion de texto conversacional y multimodal. La ficha se centra en el formato y runtime de AmaFloat, ya que la model card no detalla la arquitectura interna del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrido con capas DeltaNet (segun caveats de la model card); arquitectura interna detallada no disponible |
| Parametros totales | 9B (segun nombre del modelo base) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Sin cuantizacion: BF16 sin perdida con compresion Huffman del byte alto (formato `.amaf`) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 (heredada del modelo base) |
| Formato de pesos | `.amaf` (formato propietario AmaFloat, 4 shards); convertible a `.safetensors` bit-exacto mediante `amafloat decompress` |

## Arquitectura y entrenamiento

El checkpoint es un reempaquetado sin perdida del modelo base Qwen/Qwen3.5-9B, sin entrenamiento adicional ni modificacion de pesos. El esquema de compresion explota la distribucion sesgada del byte alto de los valores BF16 en redes entrenadas (~2,6 bits de entropia): ese byte (signo, exponente y bit superior de mantisa) se codifica con un codigo Huffman canonico de longitud limitada con tabla de decodificacion LUT, mientras que el byte bajo (cola de mantisa, casi uniforme) se almacena en bruto en orden natural. La decodificacion ocurre en registros dentro del GEMV, respetando el mismo orden de evaluacion FMA que el kernel BF16 plano, lo que garantiza logits identicos a los del `.safetensors` original.

El runtime incluye un modo `--hz` que mantiene los pesos comprimidos en VRAM y ejecuta todo el paso de decodificacion de Qwen3.5 en un unico kernel CUDA persistente (megakernel). El comando `amafloat verify` decodifica los 775 tensores de los 4 shards y comprueba la reconstruccion byte a byte. Las capas DeltaNet usan cabeceras agrupadas (32 cabeceras de valor sobre 16 de clave); esta ruta del kernel se valido en Qwen3.5-4B (mismo agrupamiento, cabe en BF16) contra `transformers`: mismos top-5 tokens y perplejidad 6,4536 frente a 6,4487. Los shards `.amaf` contienen el checkpoint completo, incluida la torre de vision; el megakernel solo carga el decodificador de texto.

## Capacidades

- Generacion de texto conversacional en modo chat (`--chat --prompt`).
- Razonamiento y generacion de codigo heredados del modelo base Qwen3.5-9B (capacidades especificas no detalladas en la model card).
- Capacidad multimodal (torre de vision incluida en los shards `.amaf`), accesible solo tras descomprimir a `.safetensors` y usar un runtime que la soporte.
- Reconstruccion bit-exacta del checkpoint original para uso en cualquier runtime compatible con `safetensors`.
- Ejecucion en GPU NVIDIA con capacidad de computo `sm_75` o superior mediante el megakernel de AmaFloat.
- Soporte de tool calling, agentes y modo thinking: no disponible en la informacion proporcionada (depende del modelo base).

## Casos de uso

- Inferencia en GPU de 16 GB: ejecutar Qwen3.5-9B completo en una Tesla T4 gratuita de Colab (12.104 MiB de VRAM totales) donde el BF16 estandar agota memoria (~17.400 MiB de pesos). A 15,2 tok/s en batch 1.
- Prototipado y evaluacion en hardware limitado: investigadores sin acceso a A100/H100 pueden probar el modelo base en portatiles con RTX 30/40, donde `--hz` es entre un 7 % y un 20 % mas rapido que BF16 por ser memory-bound.
- Distribucion de checkpoints con menor huella: reducir el tamano de descarga de 19,306 GB a 12,938 GB (67 %) sin perder un solo bit, util para pipelines de CI que cachean modelos.
- Recuperacion del checkpoint original: usar `amafloat decompress` para restaurar los `.safetensors` byte a byte y alimentar vLLM, TGI o `transformers` con el modelo multimodal completo, incluida la torre de vision.
- Servicio de chat conversacional en un unico kernel CUDA: el megakernel `--hz` ejecuta el paso de decodificacion completo en un kernel persistente, reduciendo el overhead de lanzamiento en entornos de baja concurrencia (batch 1).
- Validacion de fidelidad numerica: usar `amafloat verify` sobre los 775 tensores como paso de control en pipelines que requieren garantia de reproducibilidad bit a bit frente al checkpoint publicado.

## Benchmarks y rendimiento

Datos medidos en Tesla T4 (16 GB, 15.360 MiB, sm_75, tier gratuito de Colab, driver 580.82, CUDA 13.0):

| Metrica | BF16 `.safetensors` | AmaFloat `.amaf` + `--hz` |
|---|---|---|
| Tamano en disco | 19,306 GB | 12,938 GB (67,0 %) |
| Pesos GEMV en VRAM | ~17.400 MiB | 11.681 MiB |
| Ejecuta en T4 de 16 GB | No (out of memory) | Si, 12.104 MiB totales |
| Decodificacion (400 tokens, batch 1) | — | 15,2 tok/s (una ejecucion) |
| Perplejidad WikiText-2 (`wiki.test.raw`, 1023 tokens) | — | 5,5244 |
| Carga (`.amaf` a GPU, 2 nucleos CPU) | — | ~151 s |
| Pico de RAM del host | — | ~7,5 GB (tensores decodificados uno a uno) |

Rendimiento relativo del modo `--hz` frente a BF16: ~10 % mas lento en T4 (poca computo por byte de ancho de banda); 7–20 % mas rapido en GPUs memory-bound como portatiles RTX 30/40. Validacion de fidelidad en Qwen3.5-4B frente a `transformers`: mismos top-5 tokens, perplejidad 6,4536 (AmaFloat) frente a 6,4487 (`transformers`).

## Requisitos de hardware

- VRAM: 12.104 MiB totales en modo `--hz` con el megakernel (11.681 MiB de pesos GEMV); el BF16 estandar requiere ~17.400 MiB solo de pesos.
- GPU recomendadas: Tesla T4 (16 GB) verificada; cualquier NVIDIA con `sm_75` o superior y al menos 16 GB de VRAM. En GPUs memory-bound (RTX 30/40 de portatil) el modo `--hz` rinde entre un 7 % y un 20 % mejor que BF16.
- Cabe en GPU de consumo: si, en tarjetas de 16 GB o mas (RTX 4060 Ti 16 GB, RTX 4080, RTX 4090) usando el runtime AmaFloat.
- Opciones de despliegue: runtime AmaFloat (`amafloat-run`, compilado con Cargo/Rust, requiere CUDA); tras `amafloat decompress`, el `.safetensors` resultante es compatible con `transformers`, vLLM, TGI o llama.cpp segun el soporte del modelo base. `transformers` y vLLM no leen `.amaf` directamente.
- Latencia y throughput: 15,2 tok/s en T4 (batch 1, 400 tokens); carga del `.amaf` a GPU ~151 s con 2 nucleos CPU; pico de RAM del host ~7,5 GB.

## Comparativa con modelos similares

| Modelo | Parametros | Formato | Tamano en disco | VRAM de pesos | Licencia |
|---|---|---|---|---|---|
| Qwen3.5-9B (BF16 original) | 9B | safetensors | 19,306 GB | ~17.400 MiB | Apache 2.0 |
| Qwen3.5-9B-AmaFloat | 9B | `.amaf` (4 shards) | 12,938 GB | 11.681 MiB | Apache 2.0 |
| Cuantizaciones GGUF/INT8 del modelo base | 9B | GGUF | no disponible | no disponible | Apache 2.0 |

La comparativa con cuantizaciones de 8 bits o inferiores no se puede cerrar con datos de la informacion disponible: AmaFloat es sin perdida (bit-exacto) mientras que las cuantizaciones introducen error numerico, pero no se aportan cifras de tamano ni perplejidad de esas alternativas.

## Limitaciones y advertencias

- `transformers` y vLLM no pueden leer `.amaf`; es necesario usar el runtime AmaFloat o descomprimir a `.safetensors`.
- El megakernel requiere GPU NVIDIA (`sm_75+`) y decodifica solo con batch 1; no esta pensado para servir alta concurrencia.
- El megakernel carga unicamente el decodificador de texto; para usar la torre de vision hay que descomprimir los shards.
- La validacion de fidelidad de las capas DeltaNet con cabeceras agrupadas se hizo en Qwen3.5-4B, no en el 9B; se asume el mismo comportamiento por compartir agrupamiento (32 cabeceras de valor sobre 16 de clave).
- La carga inicial es lenta (~151 s en 2 nucleos CPU) y el pico de RAM del host (~7,5 GB) puede ser limitante en entornos pequenos.
- Al ser un reempaquetado sin perdida, los sesgos, riesgos de alucinacion y limitaciones de contexto o idioma son exactamente los del modelo base Qwen3.5-9B, no detallados en la informacion proporcionada.
- Licencia Apache 2.0 heredada del modelo base; los pesos permanecen bajo la licencia de Qwen/Qwen3.5-9B.
- El rendimiento en T4 con `--hz` es ~10 % inferior al BF16 cuando el modelo cabe en BF16; la ventaja aparece en GPUs memory-bound o cuando el BF16 no cabe.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/AmaLS367/Qwen3.5-9B-AmaFloat
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Licencia del modelo base: https://huggingface.co/Qwen/Qwen3.5-9B/blob/main/LICENSE
- Repositorio AmaFloat (codigo, runtime, benchmarks): https://github.com/AmaLS367/AmaFloat
- Notebook de Colab: https://colab.research.google.com/github/AmaLS367/AmaFloat/blob/master/notebooks/amafloat_colab.ipynb
- Benchmarks de todos los modelos: https://github.com/AmaLS367/AmaFloat/blob/master/docs/model-benchmarks.md
