# BobClawblaw/Qwen4-35B-A3B-Abliterated-v1-EXL3-2p5bpw-iOS

## Resumen

Qwen4-35B-A3B-Abliterated-v1-EXL3-2p5bpw-iOS es un checkpoint multimodal cuantizado y "abliterado" (sin rechazos aprendidos) derivado de Qwen/Qwen4-35B-A3B, publicado por el usuario BobClawblaw. El modelo base es un transformer MoE de 35.000 millones de parametros totales con 3.000 millones activos por token, y esta version se ha empaquetado en formato MLX con cuantizacion EXL3 de 2,5 bits por peso para ejecutarse completamente en local sobre chips Apple (Metal 4 NAX) en dispositivos iOS/iPadOS con RAM limitada.

El objetivo del pack es permitir inferencia 100% offline de un modelo multimodal (texto e imagen) en un iPad Pro M5 con 16 GB y en un iPhone 17 Pro Max con 12 GB, respetando los limites de memoria de las cuentas gratuitas de Apple Personal Team. Para ello combina un backbone en Q4 afinado con expertos MoE en EXL3 2,5 bpw, tablas de embeddings leidas bajo demanda mediante `pread()` sin asignacion de memoria virtual, y una torre de vision BF16 que se transmite por bloques a la GPU.

Su relevancia radica en que demuestra que un MoE multimodal de 35B puede caber y ejecutarse a velocidades utilizables (hasta 76 tok/s de prefill y 21,3 tok/s de decodificacion en iPad Pro M5) en hardware de consumo Apple, algo impracticable con pesos en BF16 o FP16.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (texto + vision), con GDN, HC, QSA y expert compartido segun la model card |
| Parametros totales | 35B (segun nomenclatura del modelo base Qwen4-35B-A3B; recuento no verificado) |
| Parametros activos | 3B (segun nomenclatura A3B del modelo base) |
| Longitud de contexto | No disponible (la model card menciona evaluacion de prefill a 32K, sin declarar contexto maximo) |
| Tipos de cuantizacion | EXL3 2,5 bpw (expertos MoE), MLX Affine Q4 g64 (backbone), FP8 E4M3 (tabla PLE), BF16 (embeddings, vision tower) |
| Idiomas soportados | Ingles (en) y chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | MLX safetensors (57 archivos, 31,66 GiB en disco; repo de 34,0 GB) |

## Arquitectura y entrenamiento

El modelo deriva de Qwen/Qwen4-35B-A3B, un MoE multimodal con 40 capas y 256 expertos enrutados por capa, mas un experto compartido. La model card cita componentes GDN, HC y QSA en el backbone de texto, sin detallar su funcionamiento interno. La torre de vision (`model.visual.*`, 333 tensores) usa BF16 y 3D M-RoPE, y se ejecuta de forma transmitida por bloques con unos 61 MiB de staging en Metal.

La cuantizacion es el rasgo tecnico mas destacable: los expertos MoE se comprimen a EXL3 2,5 bpw con calibracion Hessiana LDLQ (SNR de ~13,2 dB en gate/up y ~12,6 dB en down), mientras que el backbone usa MLX Affine Q4 g64. La tabla Per-Layer Embedding (19,07 GiB en FP8) y `embed_tokens` (0,95 GiB en BF16) se leen bajo demanda con `pread()` sin asignacion de memoria virtual, de modo que solo ocupan RAM de GPU cuando se necesitan. Los expertos se cargan mediante mmap con una cache LRU en GPU (0,8-2,2+ GiB) y pread() NVMe solapado con 10 workers.

No se dispone de informacion sobre el dataset de entrenamiento, el numero de tokens vistos ni si hubo RLHF o DPO. El termino "Abliterated" indica que se ha aplicado una tecnica de abliteracion para eliminar direcciones de rechazo del modelo base, pero la model card no documenta el procedimiento.

## Capacidades

- Generacion de texto conversacional multilingue en ingles y chino.
- Razonamiento multimodal: entrada de imagen y texto (pipeline `image-text-to-text`), con torre de vision integrada.
- Modo de razonamiento con etiquetas think (la model card reporta trazas de logica con thinking activado y desactivado).
- Soporte de tool calling / function calling (la evaluacion reporta 5/5 en pruebas de herramientas).
- Salidas estructuradas (18/18 en pruebas de structured output).
- Generacion con muestreo sembrado y determinista (9/9 en pruebas de seeded sampling).
- Razonamiento de multiples pasos y tareas de logica (9/10 en el conjunto de logica de recipe-harness).
- Ejecucion 100% offline en dispositivo, sin llamadas a red.

## Casos de uso

- Asistente multimodal en iPad o iPhone sin conexion: el modelo procesa fotos y texto directamente en el dispositivo con la torre de vision transmitida por bloques, util en entornos sin red o con requisitos de privacidad estrictos.
- Analisis de documentos y capturas en movilidad: con prefill de 72-76 tok/s en iPad Pro M5, se pueden enviar imagenes de recibos, formularios o pantallazos y obtener resumenes o extraccion de campos estructurados.
- Automatizacion de tareas con herramientas en local: el soporte de function calling (5/5 en la evaluacion) permite integrar el modelo en agentes que invocan APIs locales o atajos del sistema.
- Generacion de codigo asistida en editores iOS: el modelo puede completar o explicar fragmentos de codigo en un IDE movil, con la ventaja de no enviar codigo propietario a servidores externos.
- Prototipado de agentes multi-paso en Apple Silicon: la ventana de contexto evaluada a 32K y el modo thinking permiten cadenas de razonamiento largas para tareas de planificacion.
- Evaluacion de modelos abliterados en investigacion de seguridad: al carecer de direcciones de rechazo, sirve como banco de pruebas para estudiar el comportamiento de modelos sin filtros en entornos controlados.
- Chat conversacional privado en el movil: con 13,3 tok/s de decodificacion en iPhone 17 Pro Max, es viable para conversaciones interactivas sin salir del dispositivo.

## Benchmarks y rendimiento

La model card reporta resultados de `recipe-harness` sobre un M5 Ultra con TensorFold 8957066113:

| Prueba | Resultado | Notas |
|---|---|---|
| Logica | 9/10 | 119,7 tok/s (thinking off), 125,2 tok/s (thinking on) |
| Vision | 6/6 (100%) | 91,0 tok/s |
| Salidas estructuradas | 18/18 | - |
| Tool calling | 5/5 | - |
| Muestreo sembrado | 9/9 | - |
| RULER decode | 143,4 tok/s | - |
| Prefill 32K en frio | 4.409,5 tok/s | - |

Rendimiento fisico en dispositivo (TensorFold c1cf22e70c, Personal Team gratuito):

| Dispositivo | Carga | Prefill | Decode | Memoria |
|---|---|---|---|---|
| M5 iPad Pro 13" | Texto (189 prompt / 260 gen) | 72,1 tok/s | 21,3 tok/s | 4,04 GiB Metal |
| M5 iPad Pro 13" | Foto multimodal (139 prompt / 38 gen) | 76,0 tok/s | 18,7 tok/s | - |
| iPhone 17 Pro Max | Foto multimodal | 52,2 tok/s | 12,0 tok/s | 2,61 GiB Metal |
| iPhone 17 Pro Max | Texto | 44,6 tok/s | 13,3 tok/s | - |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- RAM de GPU en iOS/iPadOS: el pack esta disenado para caber en los limites de Apple Personal Team, 4,99 GiB en M5 iPad Pro y 3,29 GiB en iPhone 17 Pro Max. El backbone residente ocupa 1,25 GiB y la cache LRU de expertos 0,8-2,2+ GiB.
- Dispositivos objetivo: M5 iPad Pro 13" (16 GB) y iPhone 17 Pro Max (12 GB); no se declara soporte para otros modelos.
- Almacenamiento: 31,66 GiB en disco (57 archivos); el repo ocupa 34,0 GB.
- GPU de escritorio: no disponible para esta variante concreta; para macOS y CUDA el autor remite a la variante EXL3 4bpw de su pipeline `model-unfiltering`.
- Despliegue: requiere la app TensorFold Qwen4 iOS/iPadOS (v0.3.0, rama `feat/qwen4-ios-metal4`) y Metal 4 NAX. No se menciona soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: segun las tablas anteriores, 21,3 tok/s de decodificacion en iPad Pro M5 y 13,3 tok/s en iPhone 17 Pro Max para texto.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Abliterated-v1-EXL3-2p5bpw-iOS | 35B totales / 3B activos | No disponible | 9/10 logica, 76 tok/s prefill iPad M5 | Apache 2.0 | MLX para iOS/iPadOS |
| Qwen/Qwen4-35B-A3B (base) | 35B totales / 3B activos | No disponible | No disponible | Apache 2.0 | Pesos completos en HF |
| BobClawblaw/Qwen4-35B-A3B-Unfiltered-EXL3-4bpw | 35B totales / 3B activos | No disponible | No disponible | Apache 2.0 | EXL3 4bpw para macOS/CUDA |

La comparativa con otras familias MoE de tamano similar (por ejemplo, variantes de 30-40B con 3-4B activos) no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo esta abliterado: se han eliminado los mecanismos de rechazo del modelo base, por lo que puede generar contenido que el Qwen4 original rechazaria. No es apto para despliegues orientados al publico sin filtros adicionales.
- Solo soporta ingles y chino; no hay cobertura declarada de otros idiomas, incluido el castellano.
- La cuantizacion EXL3 a 2,5 bpw introduce perdida de precision (SNR de ~12,6-13,2 dB en los expertos); la calidad puede degradarse frente al modelo base en tareas sensibles.
- El recuento de parametros no esta verificado y no debe inferirse el tamano real de pesos ni la VRAM a partir de la nomenclatura.
- La licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantias sobre el comportamiento del modelo abliterado.
- La variante esta marcada como "superseded" por el propio autor: para macOS y CUDA recomienda la variante 4bpw del pipeline `model-unfiltering`.
- Depende de software especifico (TensorFold, Metal 4 NAX) y de hardware Apple reciente; no hay ruta de despliegue estandar documentada.
- Riesgo de alucinacion no cuantificado en la informacion disponible.
- El contexto maximo no esta declarado; solo se ha evaluado prefill a 32K.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/BobClawblaw/Qwen4-35B-A3B-Abliterated-v1-EXL3-2p5bpw-iOS
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Variante recomendada para macOS/CUDA: https://huggingface.co/BobClawblaw/Qwen4-35B-A3B-Unfiltered-EXL3-4bpw
- App TensorFold Qwen4 iOS: https://github.com/BobClawblaw/tensorfold-qwen4-ios
- Mirror de la app: https://recipes.c21r.com/recipe/tensorfold-qwen4-ios/
- Repositorio TensorFold: https://github.com/BobClawblaw/TensorFold/tree/feat/qwen4-ios-metal4
- Mirror de TensorFold: https://recipes.c21r.com/BobClawblaw/TensorFold/
- Pipeline model-unfiltering: https://recipes.c21r.com/recipe/model-unfiltering/
- GitHub model-unfiltering: https://github.com/BobClawblaw/model-unfiltering
- Dossier de evaluacion: https://bobclawblaw.github.io/recipe-harness/target/qwen4-35b-abliterated-v1-exl3-2p5bpw-ios-m5/20261209-144801-quick/
- Mirror del dossier: https://recipes.c21r.com/target/qwen4-35b-abliterated-v1-exl3-2p5bpw-ios-m5/20261209-144801-quick/
- Trazas de logica: https://bobclawblaw.github.io/recipe-harness/logic/qwen4-35b-abliterated-v1-exl3-2p5bpw-ios-m5/
- Mirror de trazas: https://recipes.c21r.com/logic/qwen4-35b-abliterated-v1-exl3-2p5bpw-ios-m5/
- Evaluacion de prefill 32K: https://bobclawblaw.github.io/recipe-harness/target/qwen4-35b-abliterated-v1-exl3-2p5bpw-ios-m5/20261209-145126-prefill-32k/
- Mirror de prefill 32K: https://recipes.c21r.com/target/qwen4-35b-abliterated-v1-exl3-2p5bpw-ios-m5/20261209-145126-prefill-32k/
