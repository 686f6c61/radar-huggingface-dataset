# BobClawblaw/Qwen4-35B-A3B-Abliterated-v1-EXL3-2p5bpw-iOS

## Resumen

Qwen4-35B-A3B-Abliterated-v1-EXL3-2p5bpw-iOS es un checkpoint multimodal de tipo MoE (35B parametros totales, 3B activos segun el nombre del modelo) derivado de Qwen/Qwen4-35B-A3B y publicado por el usuario BobClawblaw. Se trata de una variante "abliterated" (con las capas de rechazo eliminadas mediante ablacion de direcciones) cuantizada con EXL3 a 2,5 bits por peso (bpw) y empaquetada especificamente para ejecucion 100% offline en dispositivos Apple con Metal 4 NAX: iPad Pro con M5 (16 GB) e iPhone 17 Pro Max (12 GB).

El pack ocupa 31,66 GiB en disco (34,0 GB de repositorio) y combina un backbone de texto en MLX Affine Q4 g64, una tabla de embeddings por capa (PLE) en FP8 E4M3 de 19,07 GiB accedida mediante `pread()` sin asignacion de memoria virtual, expertos MoE enrutados en EXL3 2,5 bpw con calibracion Hessiana LDLQ, y una torre de vision BF16 transmitida por bloques. El objetivo es ejecutar un modelo de 35B con capacidades de vision y tool calling dentro de los limites de RAM de un Apple Personal Team gratuito (4,99 GiB en iPad, 3,29 GiB en iPhone).

Es relevante porque demuestra inferencia local de un MoE multimodal de gran tamano en hardware movil de consumo, con cifras medidas de 21,3 tok/s de decodificacion en M5 iPad Pro y 13,3 tok/s en iPhone 17 Pro Max, y con evaluaciones internas que reportan 9/10 en logica, 6/6 en vision, 18/18 en salidas estructuradas y 5/5 en uso de herramientas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (texto + vision), con GDN, HC, QSA, experto compartido y lm_head; sin MTP |
| Parametros totales | 35B (segun nombre del modelo; recuento no verificado) |
| Parametros activos | 3B (segun nombre del modelo; recuento no verificado) |
| Longitud de contexto | no disponible (se menciona prefill de 32K en las pruebas del autor) |
| Tipos de cuantizacion | EXL3 2,5 bpw (expertos enrutados), MLX Affine Q4 g64 (backbone), FP8 E4M3 (tabla PLE), BF16 (embeddings y torre de vision) |
| Idiomas soportados | ingles (en), chino (zh) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (MLX), 57 archivos, 31,66 GiB en disco |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen4-35B-A3B, un MoE multimodal de 35B parametros totales con 3B activos. La variante publicada aplica "abliteration" (eliminacion de direcciones de rechazo en los pesos) sobre el checkpoint base, lo que modifica el comportamiento de seguridad del modelo original. El pack para iOS reorganiza el modelo en cinco componentes: backbone de texto (485 matrices en MLX Affine Q4 g64 mas 408 tensores BF16/F32, 1,25 GiB residentes en Metal), `embed_tokens` en BF16 (0,95 GiB, acceso por `pread()`), tabla PLE en FP8 E4M3 repartida en 5 shards (19,07 GiB, acceso por `pread()`), 40 capas x 256 expertos enrutados en EXL3 2,5 bpw (9,53 GiB, con LRU en GPU y `pread()` NVMe solapado de 3 vias / 10 workers) y torre de vision BF16 (333 tensores, 0,83 GiB, transmitida bloque a bloque con 3D M-RoPE).

La cuantizacion EXL3 usa calibracion Hessiana LDLQ con `mul1`, reportando ~13,2 dB de SNR en gate/up y ~12,6 dB en down. El autor no proporciona datos sobre el entrenamiento original de Qwen4-35B-A3B (numero de tokens, composicion del dataset, uso de RLHF/DPO), por lo que esos datos no estan disponibles en esta ficha. Las innovaciones destacables del pack son el acceso zero-VA mediante `pread()` para tablas de embeddings y PLE, la gestion LRU de expertos MoE en memoria Metal y la ejecucion con Metal 4 NAX y `uint4b_format`.

## Capacidades

- Generacion de texto conversacional multi-turno en ingles y chino.
- Razonamiento con modo de pensamiento (etiquetas think) activable o desactivable; el autor reporta 9/10 en pruebas de logica con thinking off y on.
- Comprension de imagenes (image-text-to-text) con torre de vision BF16 y 3D M-RoPE; el autor reporta 6/6 (100%) en evaluacion de vision.
- Salidas estructuradas: 18/18 en las pruebas del autor.
- Uso de herramientas (tool calling / function calling): 5/5 en las pruebas del autor.
- Muestreo con semilla reproducible: 9/9 en las pruebas del autor.
- Capacidad multimodal entrada imagen + texto con prefill de fotos a 76,0 tok/s en M5 iPad Pro.
- Comportamiento "abliterated": el modelo no aplica los filtros de rechazo del checkpoint base.

## Casos de uso

- Asistente local en iPad o iPhone sin conexion: el pack cabe en los limites de RAM de un Apple Personal Team gratuito (4,99 GiB en iPad, 3,29 GiB en iPhone) y permite conversaciones multimodales completamente offline con 21,3 tok/s de decodificacion en M5 iPad Pro.
- Analisis de fotos en dispositivo: la torre de vision BF16 transmitida por bloques permite describir o extraer informacion de imagenes capturadas con la camara del telefono sin enviar datos a la nube, con 52,2 tok/s de prefill de foto en iPhone 17 Pro Max.
- Automatizacion de agentes con tool calling: las pruebas del autor reportan 5/5 en uso de herramientas, lo que permite integrar el modelo en apps iOS que invocan funciones nativas (calendario, archivos, red) mediante function calling.
- Generacion de salidas JSON estructuradas en apps moviles: el resultado de 18/18 en salidas estructuradas lo hace adecuado para rellenar formularios o extraer entidades de texto y fotos en local.
- Prototipado de razonamiento con modo think en dispositivo: el modelo permite activar o desactivar las etiquetas think, util para tareas de logica (9/10 reportado) sin depender de servidores externos.
- Evaluacion de modelos abliterated en entornos de investigacion: al eliminar los filtros de rechazo, sirve para estudiar el comportamiento de modelos sin alineacion de seguridad en un entorno controlado y aislado.
- Procesamiento de documentos largos en local: el autor reporta prefill en frio de 32K a 4.409,5 tok/s en M5 Ultra, lo que permite resumir o consultar documentos extensos en hardware Apple Silicon de sobremesa.

## Benchmarks y rendimiento

Resultados reportados por el autor (evaluaciones internas `recipe-harness` con TensorFold 8957066113 en M5 Ultra, y baseline fisico en dispositivos iOS/iPadOS):

| Prueba | Resultado | Notas |
|---|---|---|
| Logica | 9/10 | thinking off 119,7 tok/s; thinking on 125,2 tok/s |
| Vision | 6/6 (100%) | 91,0 tok/s |
| Salidas estructuradas | 18/18 | - |
| Tool calling | 5/5 | - |
| Muestreo con semilla | 9/9 | - |
| Ruler decode | 143,4 tok/s | M5 Ultra |
| Prefill 32K en frio | 4.409,5 tok/s | M5 Ultra |

Rendimiento fisico en dispositivo (TensorFold c1cf22e70c, Personal Team gratuito):

| Dispositivo | Carga | Prefill | Decode | Memoria Metal |
|---|---|---|---|---|
| M5 iPad Pro 13" | Texto (189 prompt / 260 gen) | 72,1 tok/s | 21,3 tok/s | 4,04 GiB |
| M5 iPad Pro 13" | Foto multimodal (139 prompt / 38 gen) | 76,0 tok/s | 18,7 tok/s | 4,05 GiB |
| iPhone 17 Pro Max | Foto multimodal | 52,2 tok/s | 12,0-13,3 tok/s | 2,61 GiB |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) para este checkpoint concreto en la informacion disponible. El modelo hermano FITQ2-3bpw-iOS reporta 49/50 en GSM8K y 51/57 en MMLU, pero no corresponde a este pack.

## Requisitos de hardware

- VRAM/RAM en GPU: el pack completo ocupa 31,66 GiB en disco; en ejecucion residente en Metal usa 4,04-4,05 GiB en M5 iPad Pro y 2,61 GiB en iPhone 17 Pro Max, gracias al acceso zero-VA por `pread()` de las tablas PLE y embeddings.
- GPU recomendadas: Apple M5 (iPad Pro 13", 16 GB) e Apple A19 Pro (iPhone 17 Pro Max, 12 GB) son los objetivos verificados; M5 Ultra para pruebas de escritorio.
- Cabe en GPU de consumo: si, en Apple Silicon con Metal 4 NAX (iPad Pro M5, iPhone 17 Pro Max). No esta pensado para CUDA ni para GPUs NVIDIA.
- Opciones de despliegue: app TensorFold Qwen4 iOS/iPadOS (descarga en un toque desde Hugging Face), libreria MLX, TensorFold (`feat/qwen4-ios-metal4`). No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 21,3 tok/s decode en M5 iPad Pro, 13,3 tok/s en iPhone 17 Pro Max, 143,4 tok/s en M5 Ultra; prefill de 32K a 4.409,5 tok/s en M5 Ultra.
- Almacenamiento: 31,66 GiB libres necesarios para el pack (57 archivos).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento reportado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Abliterated-v1-EXL3-2p5bpw-iOS (este) | 35B totales / 3B activos | no disponible (prefill 32K probado) | 9/10 logica, 6/6 vision, 18/18 estructurado, 5/5 tools | apache-2.0 | Hugging Face, 472 descargas |
| Qwen4-35B-A3B-FITQ2-3bpw-iOS (hermano) | 35B / 3B | no disponible | 10/10 logica, 49/50 GSM8K, 51/57 MMLU | apache-2.0 | Hugging Face, 34,38 GiB |
| Qwen4-35B-A3B-Abliterated-v1-EXL3-2bpw-iOS (hermano) | 35B / 3B | no disponible | no disponible | apache-2.0 | Hugging Face, 29,79 GiB |
| Qwen4-35B-A3B-Unfiltered-EXL3-4bpw (pipeline activo) | 35B / 3B | no disponible | no disponible | apache-2.0 | Hugging Face, para macOS/CUDA |

No se dispone de datos de comparativas con modelos de otros fabricantes en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo "abliterated": se han eliminado las capas de rechazo del checkpoint base, por lo que no aplica filtros de seguridad y puede generar contenido inapropiado; no es apto para produccion orientada al publico sin moderacion adicional.
- Riesgo de alucinacion: no se han publicado evaluaciones de fidelidad factual; el modo de razonamiento (etiquetas think) puede aumentar la verbosidad sin garantizar precision.
- Idiomas limitados: solo ingles y chino; el rendimiento en castellano no esta verificado.
- Longitud de contexto: no se especifica oficialmente; el autor solo reporta una prueba de prefill de 32K, sin confirmar que 32K sea la ventana maxima.
- Cuantizacion agresiva: EXL3 a 2,5 bpw con SNR de ~12,6-13,2 dB implica perdida de precision frente al modelo base; los resultados de logica (9/10) son inferiores a los del pack FITQ2-3bpw (10/10).
- Limitado a Apple Silicon: requiere Metal 4 NAX y la app TensorFold; no hay soporte documentado para CUDA, vLLM o llama.cpp.
- Licencia Apache 2.0: permite uso comercial, pero la naturaleza abliterated traslada al usuario la responsabilidad sobre el contenido generado.
- El autor marca este pipeline como "superseded" (reemplazado) por el pipeline `model-unfiltering` y recomienda el checkpoint Unfiltered EXL3-4bpw para macOS y CUDA.
- El recuento de parametros (35B/3B) no esta verificado y procede del nombre del modelo.

## Enlaces

- Hugging Face: https://huggingface.co/BobClawblaw/Qwen4-35B-A3B-Abliterated-v1-EXL3-2p5bpw-iOS
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Checkpoint recomendado (Unfiltered EXL3-4bpw): https://huggingface.co/BobClawblaw/Qwen4-35B-A3B-Unfiltered-EXL3-4bpw
- Pack hermano FITQ2-3bpw-iOS: https://huggingface.co/BobClawblaw/Qwen4-35B-A3B-FITQ2-3bpw-iOS
- Pack hermano EXL3-2bpw-iOS: https://huggingface.co/BobClawblaw/Qwen4-35B-A3B-Abliterated-v1-EXL3-2bpw-iOS
- App TensorFold Qwen4 iOS/iPadOS: https://github.com/cantkow/tensorfold-qwen4-ios
- Mirror de la app: https://recipes.c21r.com/recipe/tensorfold-qwen4-ios/
- TensorFold (rama qwen4-ios-metal4): https://github.com/cantkow/TensorFold/tree/feat/qwen4-ios-metal4
- Pipeline model-unfiltering: https://recipes.c21r.com/recipe/model-unfiltering/
- GitHub model-unfiltering: https://github.com/cantkow/model-unfiltering
- Mirror de recetas: https://recipes.c21r.com/
- Quick Dossier: https://recipes.c21r.com/target/qwen4-35b-abliterated-v1-exl3-2p5bpw-ios-m5/20261209-144801-quick/
- Logic Traces: https://recipes.c21r.com/logic/qwen4-35b-abliterated-v1-exl3-2p5bpw-ios-m5/
- 32K Prefill: https://recipes.c21r.com/target/qwen4-35b-abliterated-v1-exl3-2p5bpw-ios-m5/20261209-145126-prefill-32k/
