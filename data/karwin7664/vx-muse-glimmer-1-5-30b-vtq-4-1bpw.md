# karwin7664/VX-Muse-Glimmer-1.5-30B-VTQ-4.1bpw

## Resumen

VX-Muse-Glimmer-1.5-30B-VTQ-4.1bpw es una cuantización en formato GGUF del modelo multimodal Muse-Glimmer-1.5-30B (meta-models/Muse-Glimmer-1.5-30B), publicada por el usuario karwin7664 dentro del ecosistema Xceed. Su rasgo diferencial es el uso de VTQ (una cuantización vectorial y de retícula sin calibración) con 4,125 bits por peso y un SQNR medio de 22,33 dB, pensada específicamente para GPUs NVIDIA Volta (sm_70, Tesla V100). El paquete reparte el modelo en tres ficheros: el backbone de 30B (13,39 GiB), un drafter especulativo DFlash-2 de 5 capas (1,39 GiB) y una torre de visión de 50 capas en dos variantes de precisión (1,15 GiB o 954 MiB).

El problema que resuelve es el de ejecutar un modelo de 30B con capacidades de visión sobre una única Tesla V100 de 16 GB sin descargar texto a CPU. Según la model card, el conjunto completo (modelo de 30B, drafter DFlash-2 y caché KV INT8 de 32K) ocupa 14,87 de 15,21 GiB de VRAM, con un 0 % de offload de texto. Se reportan hasta 362,9 tok/s en decodificación sin pérdida y 1.462,8 tok/s en prefill puro.

Es relevante ahora porque, aunque el modelo base es reciente, las cuantizaciones estándar Q4_K no aprovechan las unidades m8n8k4 FP16 Tensor Cores de Volta. El autor afirma mejoras de un 27-55 % en prefill y un 25-35 % en decodificación frente a Q4_K o FITQ-128 usando VTQ nativo. No obstante, el modelo requiere un motor de inferencia específico (VoltaXceed-Dense o el hub CUDAXceed), no vLLM ni llama.cpp.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | transformer denso multimodal (backbone de texto de 30B + torre de visión de 50 capas + drafter especulativo DFlash-2 de 5 capas) |
| Parametros totales | 2.772.159.744 segun metadatos del Hub (2500 millones); la nomenclatura del autor indica un modelo base de 30B (cifra no confirmada por metadatos) |
| Parametros activos | no disponible (no es MoE; el autor lo etiqueta como "voltaxceed-dense") |
| Longitud de contexto | 32.000 tokens en la configuracion de referencia (caché KV INT8) |
| Tipos de cuantizacion | VTQ_T4 (4,125 bpw, SQNR medio 22,33 dB) en el backbone y el drafter; VTQ_T5 (28,36 dB) y VTQ_T4 (22,30 dB) en mmproj; capa Q8_0 en el drafter |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (v3, cuantización VTQ), tres ficheros: backbone 13,39 GiB, drafter 1,39 GiB, mmproj 1,15 GiB / 954 MiB |

## Arquitectura y entrenamiento

El backbone de texto es un transformer denso (no MoE) del modelo Muse-Glimmer-1.5-30B, al que se añade una torre de visión de 50 capas (mmproj) para tareas de image-text-to-text, y un modelo borrador (drafter) especulativo DFlash-2 de 5 capas que se decodifica en paralelo mediante decodificación especulativa. La cuantización VTQ mapea los pesos a las instrucciones m8n8k4 FP16 de Volta y se describe como "calibration-free", es decir, sin utilización de un conjunto de calibración, y distribuida sobre retículas/vectores en lugar de bloques escalares como Q4_K.

No se detalla en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si se usaron RLHF o DPO. Tampoco se ofrece arquitectura completa del modelo base (atención, RoPE, normalización). Las innovaciones específicamente documentadas en esta ficha son técnicas de inferencia: decodificación especulativa con DFlash-2 y cuantización VTQ dirigida a Tensor Cores de Volta. El resto de la información del repositorio consiste en el ecosistema de motores de ejecución (CUDAXceed, VoltaXceed-Dense, TuringXceed-Dense, AmpereXceed-Dense, AdaXceed-Dense, BlackwellXceed-Dense) y el cuantizador VTQ.

## Capacidades

- Generación de texto a partir de imagen y texto (pipeline `image-text-to-text`).
- Comprensión de imágenes mediante la torre de visión de 50 capas (mmproj).
- Decodificación especulativa con el drafter DFlash-2 de 5 capas para acelerar la generación.
- Contexto de hasta 32.000 tokens con caché KV en INT8.
- Ejecución íntegra en VRAM sobre GPU Volta de 16 GB, sin offload del texto a CPU.
- Aprovechamiento de Tensor Cores Volta (sm_70) mediante cuantización VTQ nativa.
- No se documenta soporte de tool calling, agentes multi-paso, thinking mode, audio ni otros contenidos especiales en la información disponible.

## Casos de uso

- Atención al cliente con imágenes: el modelo puede procesar capturas, facturas o fotos enviadas por el usuario junto a la consulta textual y mantener conversaciones de hasta 32.000 tokens.
- Descripción y etiquetado de imágenes en catalogo: ejecución sobre una sola V100 16 GB permite desplegar un servicio de altas de producto con descripciones automáticas y metadatos.
- Análisis documental con OCR visual: extracción de información de formularios, capturas o fotos de documentos en un pipeline de back-office que corre en hardware Volta ya existente.
- Evaluación de modelos multimodales en investigación: el drafter DFlash-2 y la variante VTQ_T5 del mmproj permiten probar configuraciones de calidad y velocidad sobre una misma tarjeta de 16 GB.
- Prototipado de asistentes visuales en entornos con limitación de memoria: la ausencia de offload a CPU y la caché KV INT8 permiten 32K de contexto en 15,21 GiB totales.
- Servicio de inferencia de baja latencia para clasificación de imágenes con preguntas abiertas: los datos reportados (hasta 362,9 tok/s de decodificación y 1.462,8 tok/s de prefill) sugieren viabilidad para cargas interactivas en una máquina.
- Migración desde Q4_K/FITQ-128 en V100: sustituir la cuantización por VTQ_T4 con VoltaXceed-Dense para mejorar el prefill (27-55 %) y la decodificación (25-35 %) sin cambiar la GPU.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible (ni MMLU, ni HumanEval, ni GSM8K). Los únicos datos numéricos de rendimiento son del motor de inferencia sobre la V100, no de calidad:

| Metrica | Valor報導 |
|---|---|
| VRAM total con 32K KV INT8 | 14,87 GiB usados de 15,21 GiB |
| Offload de texto | 0 % |
| Decodificacion (sin perdida) | hasta 362,9 tok/s |
| Prefill puro | 1.462,8 tok/s |
| SQNR medio del backbone | 22,33 dB (VTQ_T4, 4,125 bpw) |
| SQNR del mmproj | 28,36 dB (VTQ_T5) / 22,30 dB (VTQ_T4) |

## Requisitos de hardware

- VRAM: aproximadamente 15 GiB para el conjunto completo (13,39 GiB backbone + 1,39 GiB drafter + 1,15 GiB mmproj + caché KV INT8 de 32K); con el mmproj compacto (954 MiB) baja ligeramente.
- GPU recomendadas: Tesla V100 16 GB (objetivo principal, sm_70). El ecosistema Xceed incluye builds para Turing (sm_75), Ampere (A100, RTX 30, sm_80/86), Ada (RTX 40, L40S, sm_89) y Blackwell (sm_120a/121a).
- En GPUs de consumo: el paquete completo no cabe en tarjetas de 8, 12 o 16 GB de generación posterior si se requiere la caché completa de 32K; el margen reportado en una V100 16 GB es de apenas 0,34 GiB.
- Despliegue: motores propios del ecosistema Xceed: VoltaXceed-Dense v0.1.1 (CLI `vxd`), CUDAXceed (hub unificado) y los forks por arquitectura (TuringXceed-Dense, AmpereXceed-Dense, AdaXceed-Dense, BlackwellXceed-Dense). No se reporta compatibilidad con vLLM, llama.cpp, Ollama, TGI ni LM Studio.
- Latencia y throughput: hasta 362,9 tok/s de decodificación y 1.462,8 tok/s de prefill en una Tesla V100 16 GB con VTQ nativo; frente a Q4_K o FITQ-128 se reportan +27-55 % en prefill y +25-35 % en decodificación.
- El cuantizador VTQ (calibration-free GGUF v3) se distribuye como herramienta separada para reproducir la cuantización.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| VX-Muse-Glimmer-1.5-30B-VTQ-4.1bpw | 30B (backbone) + drafter 5 capas + torre de vision 50 capas | 32K | hasta 362,9 tok/s decodificacion en V100 16 GB | Apache 2.0 | Hugging Face + motores Xceed |
| Muse-Glimmer-1.5-30B (modelo base) | 30B | no disponible | no disponible en esta informacion | no disponible en esta informacion (el derivado indica Apache 2.0) | Hugging Face |
| VX-Muse-Glimmer-1.5-30B-VTQ_T5 (mmproj T5) | solo torre de vision, 50 capas | no aplica | SQNR 28,36 dB frente a 22,30 dB del T4 | Apache 2.0 | incluido en el mismo bundle |
| Cuantizaciones Q4_K / FITQ-128 del mismo modelo (segun el autor) | 30B | no disponible | prefill 27-55 % mas lento y decodificacion 25-35 % mas lenta en V100 | no disponible | motores no Xceed |

No se dispone de datos de benchmarks de calidad para comparar con otros modelos de la misma categoría (VLM de 30B) en la información proporcionada.

## Limitaciones y advertencias

- No hay evaluación de calidad (benchmarks) en la información disponible; el único indicador numérico es el SQNR de cuantización, que mide fidelidad de pesos pero no capacidad del modelo.
- Los metadatos del Hub indican 2.772.159.744 parámetros, lo que contradice la nomenclatura de 30B del autor. Conviene verificar el tamaño real del modelo base antes de planificar despliegues.
- Dependencia fuerte del ecosistema Xceed: el formato VTQ no es compatible con los motores estándar (vLLM, llama.cpp, Ollama, TGI); sin VoltaXceed-Dense o CUDAXceed el modelo no es ejecutable.
- VRAM muy justa en la configuración documentada: 14,87 de 15,21 GiB en una V100 16 GB; cualquier ampliación de contexto o tamaño de lote adicional puede producir OOM.
- La licencia del paquete es Apache 2.0, pero no se documenta la licencia del modelo base `meta-models/Muse-Glimmer-1.5-30B` en esta información; conviene verificarla antes de un uso comercial.
- Idiomas soportados no disponibles; no se puede asumir buen rendimiento en castellano.
- No se documenta soporte de tool calling ni de agentes multi-paso.
- Riesgo de alucinación no cuantificado: no hay evaluaciones de fiabilidad descritas.
- Autoría de la cuantización es de un usuario individual (karwin7664), con 0 likes y 3.131 descargas a fecha de actualización; la validación por terceros es limitada.
- Los modelos cuantizados a 4,125 bpw introducen pérdida de calidad respecto al modelo base no cuantizado, aunque el SQNR medida sea de 22,33 dB.

## Enlaces

- Hugging Face: https://huggingface.co/karwin7664/VX-Muse-Glimmer-1.5-30B-VTQ-4.1bpw
- README en coreano: https://huggingface.co/karwin7664/VX-Muse-Glimmer-1.5-30B-VTQ-4.1bpw/blob/main/README.ko.md
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- CUDAXceed (hub unificado): https://github.com/wjsghk7664/CUDAXceed
- VoltaXceed-Dense (motor principal, sm_70): https://github.com/wjsghk7664/VoltaXceed-Dense
- TuringXceed-Dense (sm_75): https://github.com/wjsghk7664/TuringXceed-Dense
- AmpereXceed-Dense (sm_80/86): https://github.com/wjsghk7664/AmpereXceed-Dense
- AdaXceed-Dense (sm_89): https://github.com/wjsghk7664/AdaXceed-Dense
- BlackwellXceed-Dense (sm_120a/121a): https://github.com/wjsghk7664/BlackwellXceed-Dense
- VoltaXceed: https://github.com/wjsghk7664/VoltaXceed
- TuringXceed: https://github.com/wjsghk7664/TuringXceed
- AmpereXceed: https://github.com/wjsghk7664/AmpereXceed
- AdaXceed: https://github.com/wjsghk7664/AdaXceed
- BlackwellXceed: https://github.com/wjsghk7664/BlackwellXceed
- Cuantizador VTQ: https://github.com/wjsghk7664/VTQ
- Binarios VoltaXceed-Dense v0.1.1 (Linux x86_64, sm_70): https://github.com/wjsghk7664/VoltaXceed-Dense/releases/download/v0.1.1/voltaxceed-dense-v0.1.1-linux-x86_64-sm70.tar.gz
- Simulador interactivo de GPU: https://wjsghk7664.github.io/CUDAXceed/
- Discusiones y benchmarks: https://github.com/wjsghk7664/CUDAXceed/discussions
- X (Twitter) del proyecto: https://x.com/CudaXceed
- Patrocinio: https://github.com/sponsors/wjsghk7664
- Licencia Apache 2.0: https://huggingface.co/karwin7664/VX-Muse-Glimmer-1.5-30B-VTQ-4.1bpw/blob/main/LICENSE
