# duckpage/qwen4-35b-a3b-mls4

## Resumen

`duckpage/qwen4-35b-a3b-mls4` es una conversion al formato MLS4 de Malleus del modelo Qwen4-35B-A3B de Qwen, una arquitectura MoE con unos 33 B de parametros en expertos y aproximadamente 3 B activos por token. El modelo original combina DeltaNet, atencion hibrida, indexer QSA, hyper-connections y una cabeza MTP para decodificacion especulativa, con 256 expertos y top-8. La conversion la firma el usuario duckpage y esta orientada a la inferencia en APUs AMD RDNA 3.5 (gfx1150 y gfx1151).

El objetivo de esta ficha es doble: por un lado, documentar el modelo base y sus capacidades; por otro, describir el empaquetado MLS4, que reduce el peso a 42,2 GB en disco con cuantizacion de 4 bits calibrada mediante GPTQ en 490 de las 520 matrices cuantizadas. La tabla n-gram de PLE (unos 20 GB en int8) permanece en disco y se lee por filas desde cache de pagina.

La relevancia actual radica en que demuestra inferencia de un MoE de 35 B con ventana nativa de 1 048 576 posiciones sobre hardware integrado AMD, con velocidades medidas de 23-46 tok/s en decodificacion y hasta 2001 tok/s de prefill en gfx1151. Es un caso practico de cuantizacion agresiva con verificacion bit-exacta frente al checkpoint bf16.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `qwen4_moe`, 40 capas `[lin, lin, lin, full] x 10` (hibrida DeltaNet / atencion) |
| Parametros totales | ~33 B en expertos + ~20,5 B en tabla n-gram + ~3 B resto (~56,5 B en total) |
| Parametros activos | ~3 B por token |
| Longitud de contexto | 1 048 576 posiciones nativas (sin YaRN) |
| Tipos de cuantizacion | MLS4 (4 bits, GPTQ en 490/520 tensores; round-to-nearest en el resto); mixers de hyper-connections a 4 bits en decode y copia de 8 bits para prefill; torre de vision en bf16; tabla n-gram en int8 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | `.malleus` (formato propio de Malleus, 42 203 484 992 bytes, sha256 `9840ec0c24c2c05637d39d6403a4a5ff36c0a7079a86198ae984c2df2c8279c8`) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B emplea una arquitectura MoE de 40 capas con un patron de tres capas DeltaNet (linear attention) por cada capa de atencion completa. La parte DeltaNet usa 16 cabezas QK, 32 cabezas V, dimension 128 y convolucion de tamano 4. La atencion completa tiene 16 cabezas Q, 2 cabezas KV, `head_dim` 256, RoPE parcial de 64 y M-RoPE con reparto `[11, 11, 10]`, ademas de una puerta de salida sigmoide. Las capas completas incorporan un indexer QSA con 4 cabezas Q y 1 K de dimension 128, bloques de 4 tokens y presupuesto de 2048 tokens.

El bloque MoE tiene 256 expertos con top-8, dimension intermedia 512 y un experto compartido de 512 con puerta sigmoide. Se anaden hyper-connections de 4 streams con rango 256, una tabla PLE en la capa 1 con n-gramas de orden 2 y 3 (8 cabezas por orden, 16 x 128 = 2048 dimensiones) y una cabeza MTP de una capa (atencion, indexer, MoE y hyper-connections) para decodificacion especulativa. El vocabulario es de 248 320 tokens con `tie_word_embeddings: false` y dimension oculta 2048.

La cuantizacion MLS4 se calibro con GPTQ usando 128 secuencias de 2048 tokens, capa por capa, sobre 490 de los 520 tensores de 4 bits. El resto se cuantizo con round-to-nearest. La cabeza MTP incluida permite drafts verificados bit-exactos frente al paso serial. No se dispone de informacion sobre el dataset de entrenamiento original, el numero de tokens vistos ni si hubo RLHF o DPO.

## Capacidades

- Generacion de texto en un pipeline `image-text-to-text` (multimodal entrada de imagen y texto).
- Razonamiento y generacion de codigo: las mediciones de decodificacion especulativa se realizaron sobre tareas de codigo.
- Capacidad multimodal: la torre de vision esta incluida en el archivo en bf16 y `serve` la carga; las imagenes se envian con partes de contenido `image_url` al estilo OpenAI.
- Contexto largo nativo de 1 048 576 posiciones, con recuperacion verificada de hechos plantados al 10 %, 50 % y 90 % del texto.
- Decodificacion especulativa mediante la cabeza MTP, activada por defecto en `serve` (1 draft por paso en gfx1150, 2 en gfx1151).
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible en la informacion proporcionada.

## Casos de uso

- Inferencia local en APUs AMD RDNA 3.5: el modelo esta empaquetado para Malleus en gfx1150 (Radeon 890M) y gfx1151 (Radeon 8060S), con 42,2 GB en disco y ~21 GB en dispositivo, lo que permite ejecutar un MoE de 35 B en equipos sin GPU dedicada de gran VRAM.
- Analisis de documentos extensos: la ventana nativa de 1 M de tokens y la recuperacion verificada al 10/50/90 % lo hacen adecuado para resumen y pregunta-respuesta sobre contratos, informes o bases de codigo completas, con coste de sesion de ~33 KB por token (~8,5 GiB a 256K, ~34 GiB a 1M).
- Generacion de codigo asistida: la decodificacion especulativa con MTP alcanza 30,5 tok/s en gfx1150 y 66-67 tok/s en gfx1151 en tareas de codigo, con 94 % de drafts aceptados en `run --spec 1`.
- Procesamiento de imagenes con texto asociado: el pipeline `image-text-to-text` y la torre de vision en bf16 permiten describir, extraer informacion o responder preguntas sobre imagenes enviadas mediante `image_url`.
- Despliegue de servidor compatible OpenAI: `serve` expone una API con puertos configurables (8090 en el ejemplo) y variables de entorno para contexto, drafts y modo de cuantizacion, integrable en pipelines existentes.
- Evaluacion de cuantizacion y reproducibilidad: los gates `malleus golden` y `malleus spec-exact` permiten comparar la salida frente al checkpoint bf16 (top-1 15/20, argmax 83,39 %, KL peor 1,06) para validar despliegues cuantizados.
- Investigacion en atencion hibrida y contexto largo: el modelo combina DeltaNet, atencion completa con indexer QSA y M-RoPE, lo que lo convierte en banco de pruebas para estudiar el comportamiento de arquitecturas hibridas a 1 M de tokens.

## Benchmarks y rendimiento

Rendimiento medido con Malleus v0.1.9 (`malleus bench --prompt 512 --decode 16 --chunk 8192 --depth N`):

| Profundidad | gfx1150 (Radeon 890M) | gfx1151 (Radeon 8060S), `MALLEUS_MOE_W4A4=0` |
|---|---|---|
| 8K | 565 tok/s prefill, 23,6 tok/s decode | 2001 / 45,2 tok/s |
| 128K | 615 / 23,4 tok/s, llenado en 232 s | 1813 / 45,9 tok/s, 74 s |
| 256K | ~600 tok/s prefill, llenado en 422 s | 1714 / 45,0 tok/s, 145 s |
| 512K | no disponible | 1294 / 44,5 tok/s, 340 s |
| 1M | no disponible | 942 / 43,1 tok/s, 828 s |

Gates frente al checkpoint bf16 (`duckpage/malleus-golden`, `golden/qwen4-35b-a3b`):

| Metrica | Resultado |
|---|---|
| `malleus golden` top-1 ultimo token | 15/20 |
| `malleus golden` argmax todas las posiciones | 753/903 (83,39 %) |
| `malleus golden` KL peor | 1,06 |
| `malleus golden --decode` top-1 | 16/20 |
| `malleus golden --decode` argmax | 744/903 (82,39 %) |
| `malleus golden --decode` KL peor | 2,12 |
| `malleus spec-exact` | todas las filas de verificacion y tokens bit-identicos al paso serial |

Recuperacion en contexto largo (`bench/needle.py --neutral`): 6/6 en gfx1150 a 124K y 253K tokens; 4/4 en gfx1151 a 543K y 1 028 200 tokens. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: ~20,8 GB de pesos en dispositivo; ~21 GB segun la model card. La tabla n-gram (~20 GB) permanece en disco y se lee desde cache de pagina.
- Memoria adicional por sesion: ~33 KB por token (~8,5 GiB a 256K, ~34 GiB a 1M). El servidor solicita ~70 GB de GTT para 1M.
- GPU objetivo: APUs AMD RDNA 3.5, gfx1150 (Radeon 890M) y gfx1151 (Radeon 8060S). No se mencionan A100, H100 ni RTX 4090.
- Cabe en GPU consumer: si, en las APUs mencionadas con memoria unificada; las ejecuciones a 1M se realizaron en una maquina de 128 GB.
- Opciones de despliegue: Malleus v0.1.9 o superior (imagen `ghcr.io/duckpage/malleus:0.1.9`), con `pull`, `run`, `serve` y `bench`. No se indica soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: prefill 565-615 tok/s en gfx1150 y 942-2001 tok/s en gfx1151; decode 23,4-23,6 tok/s en gfx1150 y 43,1-45,9 tok/s en gfx1151; con decodificacion especulativa en `serve`, 30,5 tok/s en gfx1150 y 66-67 tok/s en gfx1151 sobre codigo; `run --spec 1` alcanza 36-37 tok/s en gfx1150 con 94 % de drafts aceptados.
- Variables relevantes: `MALLEUS_MOE_W4A4=0` obligatorio en gfx1151 (el modo por defecto es un 6 % mas rapido pero baja el argmax de 79,96 % a 74,86 %); `MALLEUS_SPEC_DRAFTS=1` en gfx1150 y `=2` en gfx1151; `MALLEUS_CTX` para el contexto.
- El contenedor se ejecuta como usuario sin privilegios (65532); el archivo del modelo debe ser legible por todos (`chmod 644`).

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Licencia | Formato / disponibilidad |
|---|---|---|---|---|---|
| duckpage/qwen4-35b-a3b-mls4 | ~56,5 B (~33 B expertos + ~20,5 B n-gram + ~3 B resto) | ~3 B | 1 048 576 | Apache 2.0 | `.malleus`, 42,2 GB, solo Malleus v0.1.9+ |
| Qwen/Qwen4-35B-A3B (base) | ~56,5 B (misma arquitectura) | ~3 B | 1 048 576 | Apache 2.0 | Checkpoint bf16 de referencia |
| Qwen3.8-Flash-Next | no disponible | no disponible | no disponible | no disponible | Misma arquitectura segun la model card; datos no disponibles |

La model card indica que la arquitectura es la misma que Qwen3.8-Flash-Next (hyper-connections, PLE n-gram embedding, QSA indexer, DeltaNet/atencion hibrida y cabeza MTP), pero no se proporcionan parametros, contexto ni licencia de ese modelo. No se dispone de datos de benchmarks comparativos frente a otros modelos de la misma categoria.

## Limitaciones y advertencias

- Dependencia estricta de Malleus v0.1.9 o superior: las versiones v0.1.8 y anteriores no pueden cargar el archivo.
- En gfx1151 es obligatorio `MALLEUS_MOE_W4A4=0`; el modo por defecto degrada el argmax de 79,96 % a 74,86 %.
- La verificacion de la torre de vision se realizo a mano en gfx1150 y no existe gate de imagen frente a la referencia; el soporte multimodal puede presentar divergencias no detectadas.
- La cuantizacion introduce divergencia respecto al bf16: top-1 15/20, argmax 83,39 % y KL peor 1,06 en `golden`; en `--decode`, top-1 16/20, argmax 82,39 % y KL peor 2,12.
- El archivo reemplaza a la primera version round-to-nearest bajo el mismo nombre; `malleus pull` vuelve a descargarlo. Hay que verificar el sha256 para evitar mezclar versiones.
- Consumo de memoria por sesion elevado en contexto largo (~33 KB por token, ~70 GB de GTT para 1M), lo que limita el despliegue a equipos con memoria unificada amplia.
- La tabla n-gram de ~20 GB permanece en disco y depende de la cache de pagina; un almacenamiento lento puede afectar el prefill.
- Idiomas soportados no disponibles: no se puede garantizar calidad multilingue fuera de los idiomas no documentados.
- Sesgos conocidos y riesgo de alucinacion: no disponibles en la informacion proporcionada.
- Restricciones de licencia: Apache 2.0 permite uso comercial con atribucion; no se indican restricciones adicionales.
- Las mediciones de gfx1151 con este archivo estan pendientes de re-medicion segun la model card.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/duckpage/qwen4-35b-a3b-mls4
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Motor Malleus: https://github.com/duckpage/malleus
- Dataset de referencia golden: https://huggingface.co/datasets/duckpage/malleus-golden
- Imagen de contenedor: ghcr.io/duckpage/malleus:0.1.9
