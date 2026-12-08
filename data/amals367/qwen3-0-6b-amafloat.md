# AmaLS367/Qwen3-0.6B-AmaFloat

## Resumen

Qwen3-0.6B-AmaFloat es un reempaquetado sin pérdida de los pesos BF16 del modelo Qwen3-0.6B de Alibaba Qwen, publicado por el desarrollador AmaLS367. No se trata de un ajuste fino ni de una cuantizacion: los 311 tensores del checkpoint original se almacenan en un contenedor propietario (`.amaf`) mediante codificacion Huffman canonica del byte alto de cada valor BF16, dejando el byte bajo en crudo. El resultado es un fichero de 1.015 GB frente a los 1.503 GB del `safetensors` original (67,5 %), con logits y perplejidad identicos bit a bit.

Su relevancia es fundamentalmente de infraestructura: demuestra que es posible reducir el ancho de banda de memoria en la decodificacion de modelos pequenos sin tocar la precision numerica. El runtime AmaFloat incluye un megakernel CUDA persistente que mantiene los pesos comprimidos en VRAM y decodifica en registros dentro del propio GEMV, logrando un +13,3 % de velocidad de decodificacion y un ahorro de 320 MiB de VRAM en una RTX 3050 Laptop.

El modelo subyacente, Qwen3-0.6B, es un transformer denso de 0,6 mil millones de parametros de la familia Qwen3, con modo de razonamiento ("thinking mode"), soporte multilingue y ventana de contexto de 32.768 tokens. Este repositorio hereda esas capacidades intactas, pero solo es utilizable a traves del runtime AmaFloat, no con `transformers` ni `vLLM`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Qwen3-0.6B); empaquetado en contenedor AmaFloat |
| Parametros totales | 0,6 mil millones (modelo base Qwen3-0.6B) |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | 32.768 tokens (heredado de Qwen3-0.6B) |
| Tipos de cuantizacion | Ninguna: BF16 sin perdida (bit-exact); compresion Huffman del byte alto |
| Idiomas soportados | no disponible en la informacion proporcionada (Qwen3-0.6B es multilingue) |
| Licencia | Apache 2.0 |
| Formato de pesos | `.amaf` (contenedor AmaFloat, block size 4096); reconstruible a `safetensors` BF16 |

## Arquitectura y entrenamiento

El modelo subyacente es Qwen3-0.6B, un transformer denso de 0,6 B de parametros entrenado por Alibaba Qwen. No se dispone en la informacion proporcionada de detalles sobre el numero de tokens de entrenamiento, la composicion del dataset ni las fases de RLHF/DPO del modelo base.

La innovacion de este repositorio reside en el formato de almacenamiento, no en el entrenamiento. Cada valor BF16 (`s eeeeeee | e mmmmmmm`) se descompone en dos bytes: el byte alto (signo, exponente y bit superior de mantisa), que en redes entrenadas presenta una entropia de aproximadamente 2,6 bits, y el byte bajo, practicamente uniforme. AmaFloat aplica codificacion Huffman canonica con longitud limitada al byte alto y almacena el byte bajo en crudo, en orden natural. La decodificacion se realiza en registros dentro del kernel GEMV, con el mismo orden de evaluacion FMA que el kernel BF16 estandar, lo que garantiza resultados bit a bit identicos. El comando `amafloat verify` decodifica los 311 tensores y comprueba la igualdad byte a byte. El megakernel persistente (`amafloat-run --hz`) mantiene los pesos codificados en VRAM y ejecuta el paso de decodificacion completo de Qwen3 en un unico lanzamiento CUDA.

## Capacidades

- Generacion de texto y conversacion multi-turno (pipeline `text-generation`, plantilla ChatML).
- Razonamiento con modo "thinking" (etiquetas think) heredado de Qwen3.
- Generacion de codigo y resolucion de problemas matematicos, segun las capacidades del modelo base Qwen3-0.6B.
- Soporte multilingue heredado del modelo base (no se detallan idiomas concretos en la informacion disponible).
- Salidas identicas bit a bit al checkpoint BF16 original: misma perplejidad (12,2372 en WikiText-2) y logits con diferencia maxima de 0.
- Ejecucion en el megakernel AmaFloat con pesos comprimidos residentes en VRAM.
- Reconstruccion byte a byte del `safetensors` original para su uso en cualquier runtime (transformers, vLLM, llama.cpp tras conversion).

## Casos de uso

- Investigacion en compresion de pesos: sirve como referencia reproducible para medir el impacto de la codificacion Huffman del byte alto sobre el ancho de banda de memoria en decodificacion, con verificacion bit-exacta incluida.
- Despliegue en GPUs de gama baja con VRAM limitada: en una RTX 3050 Laptop de 4 GB, el modo `--hz` reduce el uso total a 1350 MiB frente a 1670 MiB, dejando margen para el contexto y otros procesos.
- Prototipado de asistentes conversacionales ligeros: el modo `--chat` envuelve el prompt en la plantilla ChatML del modelo, permitiendo probar dialogos multi-turno en local sin infraestructura de servidor.
- Evaluacion de kernels CUDA: el megakernel persistente con decodificacion en registros es un banco de pruebas para estudiar tecnicas de decodificacion fusionada y orden de evaluacion FMA.
- Almacenamiento y distribucion de checkpoints: el ahorro del 32,5 % en disco (1,015 GB frente a 1,503 GB) reduce el coste de almacenamiento y transferencia de artefactos en pipelines de CI, con reconstruccion exacta posterior.
- Benchmarking de precision numerica: al garantizar logits identicos, permite aislar el efecto de optimizaciones de runtime (compresion, fusion de kernels) del efecto de cambios numericos, algo imposible con cuantizaciones.
- Educacion y divulgacion: el esquema de descomposicion byte alto/byte bajo y la codificacion Huffman canonica son un ejemplo didactico de compresion sin perdida aplicada a pesos de redes neuronales.

## Benchmarks y rendimiento

Datos medidos en NVIDIA GeForce RTX 3050 Laptop GPU (4 GB, sm_86, ~172 GB/s de pico medido, limite de 40 W), segun la model card:

| Metrica | BF16 `.safetensors` | AmaFloat `.amaf` + `--hz` | Delta |
|---|---|---|---|
| Decodificacion (400 tokens, 3 ejecuciones intercaladas, GPU a 55 °C) | 124,1 tok/s (124,1–124,2) | 140,6 tok/s (140,0–141,1) | +13,3 % |
| VRAM total | 1670 MiB | 1350 MiB | −320 MiB |
| Pesos GEMV en VRAM | 1137 MiB | 802 MiB | −29 % |
| Perplejidad WikiText-2 (1023 tokens) | 12,2372 | 12,2372 | identica |
| Logits en ultima posicion | — | bit-identicos | max \|diff\| = 0 |

| Compresion | BF16 | `.amaf` | Ratio | Roundtrip |
|---|---|---|---|---|
| Tamano en disco | 1,503 GB | 1,015 GB | 67,5 % | Bit-identico, 311 tensores |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K) en la informacion disponible; al ser un reempaquetado sin perdida, serian identicos a los de Qwen3-0.6B.

## Requisitos de hardware

- VRAM estimada: 1350 MiB en modo `--hz` (pesos comprimidos en VRAM) y 1670 MiB en modo BF16 reconstruido, medidos con Qwen3-0.6B en RTX 3050 Laptop.
- GPU compatible: NVIDIA con compute capability sm_86 o superior (RTX 30xx, RTX 40xx, A100, H100, etc.).
- Cabe en GPU de consumo: si, en tarjetas con al menos 4 GB de VRAM (probado en RTX 3050 Laptop 4 GB).
- Despliegue: exclusivamente mediante el runtime AmaFloat (Rust, edicion 2024, compilado con `cargo build --release`); `transformers` y `vLLM` no leen `.amaf`. Para otros runtimes, reconstruir el `safetensors` con `amafloat decompress` y usar llama.cpp, Ollama, TGI o vLLM segun el formato resultante.
- Latencia y throughput: 140,6 tok/s en decodificacion batch 1 sobre RTX 3050 Laptop con `--hz`; el megakernel no soporta batch mayor que 1.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Qwen3-0.6B-AmaFloat | 0,6 B | 32.768 | `.amaf` (BF16 comprimido) | Apache 2.0 | +13,3 % decode, −320 MiB VRAM en RTX 3050 Laptop |
| Qwen/Qwen3-0.6B (original) | 0,6 B | 32.768 | safetensors BF16 | Apache 2.0 | Referencia bit-exacta; 1,503 GB en disco |
| Qwen3-0.6B en GGUF Q8_0 | 0,6 B | 32.768 | GGUF | Apache 2.0 | Cuantizacion con perdida; compatible con llama.cpp/Ollama |
| Qwen3-0.6B en GGUF Q4_K_M | 0,6 B | 32.768 | GGUF | Apache 2.0 | Menor VRAM pero con degradacion de perplejidad |

La diferencia clave frente a las cuantizaciones GGUF es que AmaFloat preserva los pesos originales sin perdida, a costa de requerir su propio runtime y no ser portable a las herramientas estandar del ecosistema.

## Limitaciones y advertencias

- `transformers` y `vLLM` no pueden leer `.amaf`; es necesario el runtime AmaFloat o reconstruir el `safetensors` con `amafloat decompress`.
- El megakernel requiere GPU NVIDIA sm_86+ y solo decodifica con batch 1, lo que limita el throughput agregado en escenarios de servidor.
- No es un ajuste fino: los pesos son los de Qwen3-0.6B, con los mismos sesgos y riesgos de alucinacion del modelo base.
- El modelo base de 0,6 B tiene capacidad limitada de razonamiento y conocimiento factual en comparacion con modelos mayores; no es adecuado para tareas que exijan alta precision sin verificacion.
- La licencia Apache 2.0 se hereda del modelo base; conviene revisar el enlace de licencia del repositorio de Qwen para cualquier restriccion adicional de uso comercial.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y el runtime es un proyecto de un unico autor: la madurez y el mantenimiento del ecosistema AmaFloat no estan contrastados.
- No se dispone de informacion sobre idiomas soportados ni sobre resultados de benchmarks de calidad en la informacion proporcionada.
- El ahorro de VRAM solo se materializa en modo `--hz`; sin el, el ahorro es unicamente en disco.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/AmaLS367/Qwen3-0.6B-AmaFloat
- Modelo base: https://huggingface.co/Qwen/Qwen3-0.6B
- Licencia del modelo base: https://huggingface.co/Qwen/Qwen3-0.6B/blob/main/LICENSE
- Codigo del runtime AmaFloat: https://github.com/AmaLS367/AmaFloat
- Benchmarks de los seis modelos: https://github.com/AmaLS367/AmaFloat/blob/master/docs/model-benchmarks.md
- Avatar del proyecto: https://huggingface.co/AmaLS367/Qwen3-0.6B-AmaFloat/resolve/main/assets/amafloat-avatar.png
