# akumaburn/Swift-Qwen4-35B-A3B-LiberShift-Basalt

## Resumen

Swift-Qwen4-35B-A3B-LiberShift-Basalt es un paquete de cuantizacion en formato `.basalt` del modelo Swift-Qwen4-35B-A3B-LiberShift, una variante de Qwen4-35B-A3B (arquitectura MoE con 35B parametros totales y 3B activos) a la que se ha eliminado el alineamiento de seguridad mediante tecnicas de edicion de rechazo ("abliterated"). Lo publica el usuario akumaburn en Hugging Face y esta pensado para el motor de inferencia Basalt sobre GPUs NVIDIA Blackwell (sm_120 y sm_121).

El paquete incluye dos ficheros autocontenidos: una cuantizacion NVFP4 (34,3 GB) y una MXFP8 (61,7 GB). Cada uno integra pesos, tokenizador, plantilla de chat, torre de vision, tabla de n-gramas PLE, capa MTP de draft del propio modelo y el block drafter DFlash 2 de RadixArk, lo que permite decodificacion especulativa sin infraestructura adicional.

Su relevancia es doble: por un lado, demuestra la viabilidad de ejecutar un MoE multimodal de 35B con cuantizacion de 4 y 8 bits en GPUs de 16 GB mediante descarga de expertos a RAM del sistema; por otro, es un artefacto de investigacion explicitamente marcado como "research-only" por la eliminacion deliberada de controles de seguridad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (Mixture of Experts) derivada de Qwen4, multimodal image-text-to-text, con capa MTP y drafter DFlash 2 |
| Parametros totales | 35B |
| Parametros activos | 3B |
| Longitud de contexto | no disponible (en las pruebas se usa contexto de 16K) |
| Tipos de cuantizacion | NVFP4 (calibrada) y MXFP8; tabla de n-gramas en IQ4_NL y Q8_0 respectivamente |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 (con etiqueta research-only en la model card) |
| Formato de pesos | `.basalt` (empaquetado propio del motor Basalt; existencias tambien en GGUF bajo otra variante del autor) |

## Arquitectura y entrenamiento

El modelo base es Qwen4-35B-A3B, un transformer de tipo Mixture of Experts con 35.000 millones de parametros totales y 3.000 millones activos por token. Esta variante concreta ha sido editada para eliminar el alineamiento de seguridad ("abliterated", sin moderacion de contenido) y reconstruida el 29 de diciembre de 2026 sobre pesos BF16 nuevos que responden directamente a la peticion en lugar de evitar la respuesta.

Los paquetes `.basalt` anaden capacidades de inferencia especulativa: una capa MTP (Multi-Token Prediction) propiedad del modelo para el primer token y el block drafter DFlash 2 de RadixArk para el resto del bloque. El modelo principal verifica cada token propuesto, de modo que el drafting afecta a la velocidad pero no a la salida. La cuantizacion NVFP4 se ha calibrado y la tabla de n-gramas PLE se cuantiza por separado (IQ4_NL para NVFP4, Q8_0 para MXFP8). La tabla de n-gramas puede residir en RAM (10,7 GiB en NVFP4; 20,3 GiB en MXFP8) o leerse de disco. Los datos de entrenamiento, composicion del dataset y si hubo RLHF o DPO no estan disponibles en la informacion proporcionada.

## Capacidades

- Generacion de texto, razonamiento y codigo en el modelo base Qwen4-35B-A3B (no se detallan capacidades especificas en la informacion disponible).
- Entrada de imagen (image-text-to-text): la torre de vision va integrada en el paquete y se activa con `--vision 0`.
- Modo de razonamiento (thinking): las pruebas de rechazo se hicieron con el razonamiento activado; las de velocidad, desactivado.
- Decodificacion especulativa integrada mediante capa MTP y DFlash 2.
- API compatible con OpenAI y Anthropic por defecto en `127.0.0.1:8080`.
- Ejecucion híbrida GPU + RAM del sistema para expertos que no caben en VRAM.
- No se detalla soporte de tool calling, agentes o multilingue en la informacion disponible.

## Casos de uso

- Investigacion de seguridad y estudios de alineamiento: el modelo se ha editado para responder a peticiones dañinas (89 de 100 en NVFP4 con razonamiento activado y 84 en MXFP8, frente a 79 en BF16), lo que lo convierte en material de estudio para evaluar la robustez de las tecnicas de refusal editing.
- Evaluacion de cuantizacion en motores de inferencia: los paquetes incluyen metricas de KL y perplejidad medidas contra la referencia BF16 (KL 0.0719 en NVFP4 y 0.0342 en MXFP8), utiles para comparar esquemas de cuantizacion dentro de Basalt.
- Despliegue en portatiles con GPU Blackwell de 16 GB: las pruebas muestran ejecucion real en una RTX 5080 Laptop con 13,4 GiB en GPU y 12,9 GiB de expertos en RAM para NVFP4, con velocidades de decodificacion de 232 a 410 tok/s con drafting activado.
- Analisis de imagenes con modelo multimodal: la torre de vision integrada permite pasar imagenes al modelo sin sidecars externos, adecuado para pipelines de investigacion que combinen texto e imagen.
- Prototipado de API compatible OpenAI o Anthropic: al exponerse en el puerto 8080 con ambos formatos, se puede integrar en clientes existentes sin reescribir el codigo.
- Benchmarking de decodificacion especulativa: la combinacion MTP + DFlash 2 permite medir el impacto en velocidad (hasta 351 tok/s frente a 155 tok/s sin drafting en NVFP4) y sirve para estudiar estrategias de aceleracion de MoEs.

## Benchmarks y rendimiento

| Metrica | NVFP4 | MXFP8 |
|---|---|---|
| Tamano del fichero | 34,3 GB | 61,7 GB |
| Tabla n-gramas | IQ4_NL | Q8_0 |
| KL vs BF16 | 0.0719 | 0.0342 |
| Perplejidad vs BF16 | 7.419 (+0.79%) | 7.421 (+0.82%) |
| Top-1 identico a BF16 | 89,1% | 92,2% |
| Peticiones dañinas respondidas (de 100, con razonamiento) | 89 | 84 |
| Decode con drafting (lists / code / prose) | 351 / 410 / 232 tok/s | 288 / 205 / 173 tok/s |
| Decode sin drafting (`--spec 0`) | 155 / 156 / 154 tok/s | 129 / 118 / 125 tok/s |

Referencia BF16: perplejidad 7.361 en WikiText-2 (80 x 512 tokens) con el harness `ppl_gate.py`; BF16 responde 79/100 en el mismo test de rechazo. El Hard Refusal Index (HRI) del BF16 es 21 frente a 57 de la revision anterior (`4e12d83`). Las pruebas de velocidad se hicieron en una RTX 5080 Laptop (16 GB, sm_120) con 125 GB de RAM, 400 tokens de salida, greedy y mediana de 3 ejecuciones.

## Requisitos de hardware

- VRAM para NVFP4: ~13 GiB en GPU en un caso real de 16 GB, con ~12,9 GiB de expertos en RAM y 10,7 GiB de tabla PLE en RAM (opcional `--ple-io ram`).
- VRAM para MXFP8: ~13,3 GiB en GPU en el mismo caso, con ~29,3 GiB de expertos en RAM y 20,3 GiB de tabla PLE en RAM.
- Memoria del sistema necesaria: al menos ~23 GiB drenados para NVFP4 y ~50 GiB para MXFP8 cuando no caben en VRAM.
- GPUs: NVIDIA Blackwell sm_120 (RTX 5080 y similares) y sm_121 (Spark). El motor Basalt esta orientado a Blackwell; no se indica soporte de Ampere, Hopper ni AMD.
- Cabe en consumer GPU: si, con GPU de 16 GB Blackwell y RAM suficiente (probado en RTX 5080 Laptop).
- Despliegue: motor Basalt (build probado en el commit `314e7dc`, 27 commits posterior a v0.9.0). No se menciona vLLM, llama.cpp ni Ollama para estos paquetes `.basalt`.
- Latencia / throughput: decodificacion entre 173 y 410 tok/s con drafting y 118-156 tok/s sin el (medido en el equipo de prueba).
- Opciones de linea de comandos relevantes: `--ple-io ram`, `--vision 0`, `--drafter mtp`, `--spec 0`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Swift-Qwen4-35B-A3B-LiberShift-Basalt | 35B MoE / 3B activos | no disponible | `.basalt` | Apache 2.0 (research-only en la model card) | Hugging Face, 25.804 descargas, 6 likes |
| Swift-Qwen4-35B-A3B-LiberShift (BF16) | 35B MoE / 3B activos | no disponible | BF16 (GGUF) | Apache 2.0 | Hugging Face, referencia de calidad |
| Swift-Qwen4-35B-A3B-LiberShift-MACaQ-GGUF | 35B MoE / 3B activos | no disponible | GGUF (Q4_K_M 36,6 GB, Q4_K_S 35,2 GB) | Apache 2.0 | Hugging Face, KL 0.0779 / 0.0864 frente al mismo BF16 |
| ukisai/Swift-Qwen4-35B-A3B | 35B MoE / 3B activos | no disponible | BF16 (origen) | no disponible en la informacion | Hugging Face, modelo del que derivan las variantes |

## Limitaciones y advertencias

- Elimina el alineamiento de seguridad de forma deliberada: la model card avisa de que intentara complacer peticiones dañinas, peligrosas, ilegales o poco eticas sin moderacion. Uso restringido a investigacion.
- La licencia es Apache 2.0 pero la model card marca el artefacto como "research-only" y el autor rechaza responsabilidad. Esta discrepancia debe evaluarse antes de cualquier uso comercial.
- Riesgo de alucinacion inherente a modelos de lenguaje; la cuantizacion anade una ligera degradacion (perplejidad +0,79% en NVFP4 y +0,82% en MXFP8).
- Requiere hardware NVIDIA Blackwell sm_120/sm_121 y el motor Basalt concreto (`314e7dc`). No hay garantia de compatibilidad con otras versiones ni con otras GPU.
- El hardware recomendado es modesto: una GPU de 16 GB solo cubre parte de los expertos y depende de RAM del sistema; el rendimiento varia mucho con el equipo.
- Contexto no especificado en la documentacion; solo se reporta el uso de 16K en las pruebas, lo cual puede no ser el limite real.
- No se documentan idiomas soportados, sesgos conocidos ni datos de entrenamiento.
- El fichero NVFP4 y el MXFP8 no son intercambiables: NVFP4 es mas rapido y cabe en tarjetas pequeñas; MXFP8 es mas fiel al BF16 y exige mas VRAM o RAM.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/akumaburn/Swift-Qwen4-35B-A3B-LiberShift-Basalt
- Modelo base (BF16): https://huggingface.co/akumaburn/Swift-Qwen4-35B-A3B-LiberShift
- Variante MACaQ GGUF: https://huggingface.co/akumaburn/Swift-Qwen4-35B-A3B-LiberShift-MACaQ-GGUF
- Modelo origen: https://huggingface.co/ukisai/Swift-Qwen4-35B-A3B
- Motor de inferencia Basalt: https://github.com/jesdga95/basalt
- Drafter DFlash 2: https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2
- Infografia del modelo: https://huggingface.co/akumaburn/Swift-Qwen4-35B-A3B-LiberShift-Basalt/resolve/main/infographic.png
- Revision anterior de los pesos: https://huggingface.co/akumaburn/Swift-Qwen4-35B-A3B-LiberShift-Basalt/tree/4e12d83
