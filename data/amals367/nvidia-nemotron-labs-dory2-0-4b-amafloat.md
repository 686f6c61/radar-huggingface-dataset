# AmaLS367/NVIDIA-Nemotron-Labs-Dory2.0-4B-AmaFloat

## Resumen

AmaFloat es un reempaquetado sin perdida (bit-exacto) de los pesos BF16 del modelo NVIDIA-Nemotron-Labs-Dory2.0-4B, un transformer "looped" de NVIDIA Labs con unos 4.000 millones de parametros. El modelo original se distribuye en BF16 y este repositorio aplica un esquema de compresion de pesos propietario (AmaFloat) que reduce el almacenamiento de 8,232 GB a 5,548 GB (67,4 % del tamano original) y la huella en VRAM de 8.242 MiB a 6.066 MiB, sin cuantizacion ni cambio alguno en los valores numericos de los pesos.

La relevancia de esta variante es practica: permite ejecutar el modelo completo a precision BF16 en GPUs de 8 GB o menos, como una Tesla T4 de 16 GB con margen amplio, o GPUs de consumo con 8 GB de VRAM, algo imposible con el checkpoint original. El coste es un runtime propio (AmaFloat, escrito en Rust con un motor CUDA) y un formato de pesos que `transformers` no puede cargar directamente, aunque el proyecto incluye una herramienta para reconstruir el checkpoint original byte a byte.

El autor es AmaLS367, un reempaquetado independiente no publicado ni respaldado por NVIDIA. La licencia del modelo es OpenMDW-1.1, heredada del checkpoint base de NVIDIA.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Looped transformer (transformer con capas recurrentes), diseno Nemotron Labs Dory 2.0; 52 capas de un solo bloque, 24 centrales ejecutadas hasta 4 veces por token |
| Parametros totales | 4B (segun nombre del checkpoint; cifra exacta no disponible) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | BF16 sin perdida (bit-exact); no se aplica cuantizacion numerica. Compresion de pesos Huffman sobre el byte alto de BF16 |
| Idiomas soportados | Ingles (en) |
| Licencia | OpenMDW-1.1 (other), heredada del checkpoint base nvidia/NVIDIA-Nemotron-Labs-Dory2.0-4B-BF16 |
| Formato de pesos | `.amaf` (formato propio del runtime AmaFloat); safetensors en el repo base de NVIDIA |

Datos adicionales del repositorio:

| Parametro | Valor |
|---|---|
| Tamano en disco | 5,548 GB (67,4 % de los 8,232 GB del BF16) |
| VRAM estimada (modelo completo) | 6.066 MiB con `--hz`; 8.242 MiB sin `--hz` |
| Matrices en VRAM | 5.267 MiB con `--hz`; 7.666 MiB en BF16 |
| Runtime | AmaFloat (Rust + CUDA, sm_75 o superior), build desde `master` |
| Interfaz servidor | `amafloat-serve` con API compatible con OpenAI |

## Arquitectura y entrenamiento

El modelo base emplea una arquitectura "looped transformer": un total de 52 capas de bloque unico, de las cuales las 24 centrales se ejecutan hasta cuatro veces por token, reutilizando la misma copia de pesos en VRAM mientras cada pasada mantiene su propio estado recurrente o KV cache. Con cuatro loops, una generacion completa equivale a 124 pases de bloque: 56 bloques Gated DeltaProduct, 53 bloques ReLU² MLP y 15 bloques de atencion. Es un hibrido de mecanismos recurrentes/lineales (Gated DeltaProduct) y atencion clasica, con MLP de activacion ReLU al cuadrado. NVIDIA recomienda empezar con dos loops; la calidad comparada entre 1 y 4 loops esta documentada en la model card original.

No hay informacion disponible sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplico RLHF, DPO u otro post-entrenamiento; esos datos corresponden al checkpoint base de NVIDIA y no aparecen en la informacion proporcionada. La innovacion destacada de este reempaquetado no toca el entrenamiento: codifica el byte alto de cada peso BF16 (signo, exponente y bit superior de mantisa) con un codigo canonico Huffman de longitud limitada y almacena el byte bajo sin comprimir, decodificando en registros dentro del GEMV con el mismo orden de evaluacion FMA que el kernel BF16 estandar. El resultado son logits bit-identicos a BF16. El megakernel de AmaFloat ejecuta el modelo completo en un unico kernel CUDA persistente.

## Capacidades

- Generacion de texto conversacional en ingles (`pipeline_tag: text-generation`, tag `conversational`).
- Razonamiento multi-paso facilitado por el mecanismo de capas recurrentes (loops), cuyo numero es configurable en tiempo de ejecucion (`AMAF_LOOPS`, flag `--hz`).
- Modo chat: el binario `amafloat-run` admite `--chat` y `--prompt`, y `amafloat-serve` expone una API compatible con OpenAI para clientes como Open WebUI o SillyTavern.
- Capacidad de reconstruccion a checkpoint original: `amafloat decompose`/`verify` decodifica los `.amaf` a los bytes del `.safetensors` original, lo que permite usar el modelo en otros runtimes (por ejemplo, llama.cpp con GGUF BF16, que dio el mismo token siguiente en 39 de 41 posiciones frente a este runtime).
- No se documentan capacidades de vision, audio, tool calling ni function calling en la informacion disponible.

## Casos de uso

- Despliegue de un modelo de 4B en BF16 exacto en GPU de 8 GB: con `--hz` el modelo ocupa 6.066 MiB de VRAM, por lo que cabe sin cuantizacion en tarjetas como RTX 3060/4060 de 8 GB o T4, donde el checkpoint BF16 original (8.242 MiB) no cabe.
- Experimentacion con inferencia de precision completa sobre recursos gratuitos o de bajo coste: en una T4 de Colab se ejecuta a 10,7 tok/s con cuatro loops y 24,7 tok/s con un loop, util para evaluar el efecto de los loops en calidad y velocidad.
- Servidor local compatible con OpenAI para asistentes personales o prototipos de chat: `amafloat-serve` expone el endpoint y se integra con Open WebUI o SillyTavern sin adaptadores propios.
- Investigacion sobre compressao de pesos sin perdida: el repositorio y su motor sirven como banco de pruebas para formatos de pesos comprimidos y kernels CUDA que decodifican en el GEMV, con verificacion bit-exacta integrada.
- Redistribucion de checkpoints en entornos con ancho de banda o disco limitados: los archivos `.amaf` ocupan 5,548 GB frente a 8,232 GB, un 32,6 % menos, para mover o almacenar el modelo repetidamente.
- Evaluacion comparativa de runtimes: al reconstruir el checkpoint original y compararlo con llama.cpp (BF16 GGUF en CPU), se dispone de una referencia reproducible para studiar diferencias de redondeo entre motores (KL medio 8,8e-4 en la comprobacion publicada).
- Punto de partida para fine-tuning sobre el checkpoint base de NVIDIA: si se necesita entrenar o usar `transformers`, se decodifica con `amafloat decompose` a safetensors y se trabaja con el stack habitual.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible para este repositorio. Las unicas mediciones publicadas son de rendimiento y memoria, realizadas en una Tesla T4 de 16 GB (15.360 MiB, nivel gratuito de Colab, driver 580.82, batch 1, decodificacion greedy, 4 loops, 177 tokens, mediana de 5 ejecuciones):

| Metrica | BF16 `.safetensors` | AmaFloat + `--hz` |
|---|---|---|
| Tamano en disco | 8,232 GB | 5,548 GB (67,4 %) |
| Matrices en VRAM | 7.666 MiB | 5.267 MiB |
| VRAM, modelo completo | 8.242 MiB | 6.066 MiB |
| Decodificacion | 13,9 tok/s | 10,7 tok/s |
| Prompt de 1.956 tokens | 15,8 s | 16,1 s |
| Logits | referencia | bit-identicos a BF16 |

Efecto del numero de loops (flag `--hz`, una ejecucion):

| Loops (`AMAF_LOOPS`) | 1 | 2 | 3 | 4 (por defecto) |
|---|---:|---:|---:|---:|
| Decodificacion (tok/s) | 24,7 | 16,5 | 13,3 | 10,7 |

Fuente de comparacion externa: frente a llama.cpp (PR abierto de Dory, GGUF BF16 en CPU), el mismo token siguiente en 39 de 41 posiciones y KL medio de 8,8e-4.

## Requisitos de hardware

- VRAM para inferencia: 6.066 MiB para el modelo completo con `--hz` (matrices comprimidas en VRAM); 8.242 MiB sin `--hz` (BF16 en VRAM). Cifras medidas en Tesla T4 con 4 loops.
- GPU soportadas: CUDA sm_75 o superior segun el badge del repositorio. Las mediciones publicadas corresponden a una Tesla T4; no hay datos para A100, H100, RTX 4090 ni otras tarjetas.
- Cabe en GPU de consumo: con `--hz` (6.066 MiB) cabe en tarjetas de 8 GB de VRAM; sin `--hz` (8.242 MiB) no cabe en GPUs de 8 GB y requiere al menos 10 GB, siempre segun las cifras de la T4.
- Despliegue: runtime AmaFloat compilado con `cargo build --release` desde `master` (el soporte de Dory 2.0 es posterior a AmaFloat 0.2.0); `amafloat-run` para CLI/chat y `amafloat-serve` para API OpenAI. `transformers`, vLLM, TGI, llama.cpp y Ollama no cargan el formato `.amaf` directamente; solo se pueden usar tras reconstruir el safetensors original con `amafloat decompose`.
- Latencia y throughput: en T4, 10,7 tok/s con 4 loops y 24,7 tok/s con 1 loop; prompt de 1.956 tokens en 16,1 s con `--hz` (15,8 s en BF16). En T4 `--hz` ahorra 2.176 MiB de VRAM a cambio de un 23 % menos de velocidad de decodificacion; si BF16 cabe en la GPU, ejecutar sin `--hz`.
- Comportamiento de memoria del diseño: las capas en loop comparten una unica copia de pesos en VRAM; cada pasada mantiene su propio estado recurrente o KV cache.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / runtime | Licencia | Rendimiento relevante |
|---|---|---|---|---|---|
| AmaFloat (este) | 4B | No disponible | `.amaf` / AmaFloat (CUDA) | OpenMDW-1.1 | 6.066 MiB VRAM, 10,7 tok/s en T4 (4 loops), BF16 bit-exacto |
| nvidia/NVIDIA-Nemotron-Labs-Dory2.0-4B-BF16 (base) | 4B | No disponible | safetensors / transformers y otros | OpenMDW-1.1 | 8.242 MiB VRAM, 13,9 tok/s en T4; calidad comparada entre 1-4 loops en su model card |
| Dory 2.0 4B en llama.cpp (GGUF BF16, CPU) | 4B | No disponible | GGUF / llama.cpp | OpenMDW-1.1 | Mismo token en 39/41 posiciones, KL medio 8,8e-4 frente a AmaFloat |

No se dispone de datos sobre otros modelos de 4B de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- `transformers` no puede cargar `.amaf`: se requiere el runtime AmaFloat y, para Dory 2.0, compilar desde `master` (version posterior a AmaFloat 0.2.0).
- Reempaquetado independiente de AmaLS367, no hecho ni respaldado por NVIDIA; el modelo base y su licencia OpenMDW-1.1 siguen siendo de NVIDIA.
- Solo ingles (`language: en`); no hay soporte multilingue documentado.
- Longitud de contexto no disponible en la informacion proporcionada; no se debe asumir una ventana concreta sin consultar la model card original de NVIDIA.
- Riesgo de alucinacion no cuantificado en los datos disponibles; como cualquier modelo generativo de 4B en ingles, requiere validacion en produccion.
- El numero de loops afecta a la calidad (NVIDIA compara 1-4 loops); el valor por defecto de 4 es el mas lento (10,7 tok/s en T4) y el de 2 lo recomienda NVIDIA como punto de partida. Aqui solo se midio velocidad, no calidad.
- En T4, `--hz` es un intercambio de memoria por velocidad: 2.176 MiB menos de VRAM y 23 % menos de throughput; sin `--hz` los mismos archivos usan BF16 en VRAM.
- Diferencias de redondeo entre motores: frente a llama.cpp, KL medio 8,8e-4 y coincidencia en 39 de 41 posiciones, no identidad total de logits fuera de AmaFloat frente al safetensors original.
- No hay datos de sesgos, seguridad ni filtrado de contenido en la informacion disponible; revisar la model card original de NVIDIA antes de uso comercial o publico.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta y fue creado y actualizado el mismo dia (2026-12-25); es una publicacion muy reciente y sin validacion comunitaria.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/AmaLS367/NVIDIA-Nemotron-Labs-Dory2.0-4B-AmaFloat
- Modelo base: https://huggingface.co/nvidia/NVIDIA-Nemotron-Labs-Dory2.0-4B-BF16
- Repositorio GitHub de AmaFloat: https://github.com/AmaLS367/AmaFloat
- Benchmarks de modelos del proyecto: https://github.com/AmaLS367/AmaFloat/blob/master/docs/model-benchmarks.md
- Licencia OpenMDW-1.1: https://openmdw.ai/license/1-1/
- Avatar del proyecto: https://huggingface.co/AmaLS367/NVIDIA-Nemotron-Labs-Dory2.0-4B-AmaFloat/resolve/main/assets/amafloat-avatar.png
