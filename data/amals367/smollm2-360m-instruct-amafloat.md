# AmaLS367/SmolLM2-360M-Instruct-AmaFloat

## Resumen

SmolLM2-360M-Instruct-AmaFloat es una distribucion del checkpoint SmolLM2-360M-Instruct de HuggingFaceTB, reempaquetado por el autor AmaLS367 en el formato propietario `.amaf` del proyecto AmaFloat. No se trata de un fine-tune ni de una cuantizacion: los pesos BF16 son identicos bit a bit al modelo original (290 tensores verificados), pero se almacenan mediante codificacion Huffman canonica del byte alto de cada valor BF16, dejando el byte bajo en crudo. El resultado es una reduccion del 32,7 % en disco (de 723,7 MB a 486,9 MB) y de 160 MiB de VRAM en inferencia, sin perdida de perplexidad ni de logits.

El modelo base es un transformer decoder-only tipo Llama de 360 millones de parametros, entrenado por Hugging Face para generacion de texto y conversacion en ingles. Esta pensado para entornos con recursos muy limitados: movil, edge, CPU o GPUs de gama baja. La contribucion de esta ficha no es el modelo en si, sino el formato de compresion sin perdida y el runtime en Rust con megakernel CUDA que lo acompanan.

Es relevante ahora porque demuestra que es posible reducir el peso en VRAM de un LLM sin tocar la precision numerica, algo que las tecnicas de cuantizacion (INT8, INT4, GGUF Q4) no consiguen. La contrapartida es que solo funciona con el runtime AmaFloat: `transformers` y `vLLM` no pueden leer `.amaf` directamente, aunque el checkpoint original se puede reconstruir byte a byte con `amafloat decompress`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only tipo Llama (heredada de SmolLM2-360M-Instruct) |
| Parametros totales | 360 millones (362M en el checkpoint base) |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (el modelo base SmolLM2-360M-Instruct soporta 8.192 tokens, dato no confirmado en esta ficha) |
| Tipos de cuantizacion | no aplica: los pesos son BF16 sin perdida, comprimidos con Huffman canonico (formato `.amaf`) |
| Idiomas soportados | ingles (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | `.amaf` (contenedor AmaFloat, block size 4096); reconstruible a `model.safetensors` BF16 |

## Arquitectura y entrenamiento

La arquitectura del modelo es la de SmolLM2-360M-Instruct: un transformer decoder-only denso con atencion multi-cabeza, capas RMSNorm y FFN con activacion SwiGLU, en la linea de la familia Llama. No hay innovaciones arquitectonicas propias en esta distribucion; el checkpoint es el original de Hugging Face sin modificaciones en los pesos.

La innovacion esta en el formato de almacenamiento. Cada valor BF16 se descompone en dos bytes: el byte alto (signo, exponente y bit superior de mantisa) y el byte bajo (cola de mantisa). El byte alto de una red entrenada tiene una entropia de aproximadamente 2,6 bits y una distribucion muy sesgada, por lo que se codifica con un codigo Huffman canonico con longitud limitada y se decodifica mediante LUT. El byte bajo se almacena en crudo en orden natural. La decodificacion se realiza en registros dentro del GEMV, con el mismo orden de evaluacion FMA que el kernel BF16 plano, lo que garantiza resultados bit-exactos. El comando `amafloat verify` decodifica los 290 tensores y confirma la identidad byte a byte. El runtime incluye un megakernel persistente (`amafloat-run --hz`) que mantiene los pesos codificados en VRAM y ejecuta todo el paso de decodificacion Llama en un unico lanzamiento CUDA.

## Capacidades

- Generacion de texto en ingles con calidad propia de un modelo de 360M: util para completar frases, resumir y responder preguntas sencillas.
- Conversacion multi-turno mediante plantilla ChatML (`--chat` en el runtime).
- Razonamiento basico y respuesta a instrucciones, heredado del entrenamiento instructivo de SmolLM2.
- Generacion de codigo limitada: el modelo base puede producir fragmentos cortos, pero no es fiable para codigo de produccion.
- Sin soporte de tool calling ni function calling documentado en la informacion disponible.
- Sin capacidades de vision, audio ni modo thinking.
- Monolingue en ingles; no se documenta soporte de otros idiomas.
- Inferencia bit-exacta respecto al checkpoint BF16 original: misma perplexidad (9,2723 en WikiText-2) y mismos logits (diferencia maxima 0).

## Casos de uso

- Despliegue en dispositivos edge con VRAM ajustada: el formato `.amaf` reduce el peso de los GEMV en VRAM un 24 % (de 690 MiB a 525 MiB), lo que permite ejecutar el modelo en GPUs integradas o portatiles con 4 GB. El runtime AmaFloat con `--hz` mantiene los pesos comprimidos en memoria.
- Prototipado de asistentes conversacionales en ingles: con plantilla ChatML y 360M de parametros, sirve para validar flujos de chat multi-turno antes de escalar a modelos mayores.
- Investigacion sobre compresion sin perdida de pesos: el par `.amaf` + `amafloat verify` es un banco de pruebas reproducible para medir ratios de compresion Huffman sobre tensores BF16 reales.
- Generacion de texto en pipelines con restricciones de disco: el checkpoint ocupa 486,9 MB frente a 723,7 MB, lo que facilita su distribucion en contenedores o imagenes de sistema con cuotas estrictas.
- Restauracion a safetensors para otros runtimes: `amafloat decompress` reconstruye el `model.safetensors` original byte a byte, de modo que se puede usar con `transformers`, `llama.cpp` (tras conversion a GGUF) o `vLLM` sin depender del runtime AmaFloat.
- Benchmarking de kernels GEMV: el megakernel persistente y la comparativa BF16 vs `.amaf --hz` (193,9 vs 193,2 tok/s) permiten estudiar el coste de decodificar en vuelo dentro del GEMV en GPUs consumer.
- Educacion y demos: al ser un modelo pequeno con licencia Apache 2.0 y pesos bit-exactos, es adecuado para ensenar tecnicas de compresion y decodificacion en GPU sin necesidad de hardware caro.

## Benchmarks y rendimiento

Los unicos datos publicados en la informacion disponible son los del propio autor, medidos en una NVIDIA GeForce RTX 3050 Laptop GPU (4 GB, sm_86, ~172 GB/s de ancho de banda medido, limite de 40 W).

| Metrica | BF16 `.safetensors` | AmaFloat `.amaf` + `--hz` | Delta |
|---|---|---|---|
| Decodificacion (400 tokens, 3 ejecuciones intercaladas, GPU a 55 °C) | 193,9 tok/s (193,6–194,6) | 193,2 tok/s (187,3–196,2) | −0,4 % |
| VRAM total | 934 MiB | 774 MiB | −160 MiB |
| Pesos GEMV en VRAM | 690 MiB | 525 MiB | −24 % |
| Perplexidad WikiText-2 (1023 tokens) | 9,2723 | 9,2723 | identica |
| Logits en ultima posicion | — | bit-identicos | max \|diff\| = 0 |
| Tamano en disco | 723,7 MB | 486,9 MB | 67,3 % |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K) en la informacion disponible para este reempaquetado; los del modelo base SmolLM2-360M-Instruct no se incluyen en la model card consultada.

## Requisitos de hardware

- VRAM estimada: 774 MiB en total con el megakernel `--hz`; 934 MiB si se carga el checkpoint BF16 reconstruido.
- GPU recomendadas: cualquier NVIDIA con compute capability sm_86 o superior (RTX 30xx, RTX 40xx, A100, H100). El megakernel exige CUDA y no funciona en CPU ni en GPUs AMD/Intel.
- Cabe en GPU consumer: si, en cualquier RTX 3050 o superior con 4 GB. Tambien en portatiles de gama baja con 4 GB.
- Opciones de despliegue: `amafloat-run` (runtime propio en Rust, con `--hz` para pesos comprimidos en VRAM y `--chat` para plantilla ChatML); `amafloat decompress` para generar `model.safetensors` y usar `transformers`, `llama.cpp` u `vLLM` con el checkpoint original.
- Latencia y throughput: 193,2 tok/s en decodificacion batch 1 sobre RTX 3050 Laptop, practicamente identico al BF16 (193,9 tok/s). El ahorro esta en disco y VRAM, no en velocidad.
- El megakernel decodifica con batch 1; no se documenta soporte de batching.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SmolLM2-360M-Instruct-AmaFloat (esta ficha) | 360M | no disponible | `.amaf` (BF16 sin perdida) | Apache 2.0 | Hugging Face + runtime AmaFloat |
| SmolLM2-360M-Instruct (original) | 360M | no disponible | safetensors BF16 | Apache 2.0 | Hugging Face, `transformers`, `llama.cpp`, `vLLM` |
| SmolLM2-135M-Instruct | 135M | no disponible | safetensors BF16 | Apache 2.0 | Hugging Face |
| Qwen2.5-0.5B-Instruct | 500M | no disponible | safetensors BF16 | Apache 2.0 | Hugging Face |

La comparativa directa mas relevante es contra el checkpoint original: mismos pesos, misma perplexidad, misma velocidad, pero un 32,7 % menos de disco y 160 MiB menos de VRAM, a cambio de depender del runtime AmaFloat y perder compatibilidad con el ecosistema `transformers`/`vLLM` salvo que se descomprima. Frente a SmolLM2-135M-Instruct, este modelo es mas capaz pero tambien mas pesado; frente a Qwen2.5-0.5B-Instruct, es mas pequeno y solo soporta ingles.

## Limitaciones y advertencias

- Solo ingles: el modelo base esta entrenado y evaluado en ingles; no se documenta soporte multilingue.
- Riesgo de alucinacion alto: con 360M de parametros, la fiabilidad factua es limitada y no es adecuado para tareas que requieran precision factual sin verificacion.
- `transformers` y `vLLM` no pueden leer `.amaf`; es imprescindible usar el runtime AmaFloat o ejecutar `amafloat decompress` para recuperar el `model.safetensors`.
- El megakernel requiere GPU NVIDIA con sm_86 o superior y decodifica con batch 1; no hay soporte de CPU ni de batching.
- El checkpoint original `model.safetensors` no se incluye en el repositorio; hay que reconstruirlo con `amafloat decompress`.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validacion independiente de la comunidad sobre la reproducibilidad de los benchmarks del autor.
- La licencia Apache 2.0 permite uso comercial, pero el formato `.amaf` y el runtime AmaFloat son desarrollos del autor; conviene revisar la licencia del codigo del runtime en GitHub antes de integrarlo en produccion.
- Sesgos conocidos: no documentados en la informacion disponible; al heredar el checkpoint de SmolLM2, arrastra los sesgos del dataset de entrenamiento original, no detallados aqui.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/AmaLS367/SmolLM2-360M-Instruct-AmaFloat
- Repositorio AmaFloat en GitHub: https://github.com/AmaLS367/AmaFloat
- Benchmarks de los seis modelos del proyecto: https://github.com/AmaLS367/AmaFloat/blob/master/docs/model-benchmarks.md
- Modelo base SmolLM2-360M-Instruct: https://huggingface.co/HuggingFaceTB/SmolLM2-360M-Instruct
- Licencia del modelo base: https://huggingface.co/HuggingFaceTB/SmolLM2-360M-Instruct
