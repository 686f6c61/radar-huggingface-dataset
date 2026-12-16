# eidonix/DeepSeek-V4.1-Flash-1214-PRQ-TP2-FLARE

## Resumen

DeepSeek-V4.1-Flash-1214-PRQ-TP2-FLARE es un paquete de ejecución cuantizado y precompilado del modelo DeepSeek-V4.1-Flash-1214 (texto, visión y decodificación especulativa DSpark MTP-5), publicado por el usuario eidonix sobre el checkpoint base `deepseek-ai/DeepSeek-V4.1-Flash-1214`. No es un modelo entrenado desde cero, sino una distribución optimizada para ejecutarse en dos GPUs NVIDIA RTX PRO 6000 Blackwell de 96 GB (SM120/gb202) mediante el runtime Flare v0.7.4.

El paquete incluye pesos cuantizados con PRQ (pseudo-random vector quantization) de 2 bits en los expertos enrutados y 1 bit en capas residuales seleccionadas, kernels SM120 compilados, grafos CUDA capturados y metadatos firmados. Su relevancia radica en que permite servir un modelo MoE de gran escala con ventana de contexto de 1.048.576 tokens, capacidades multimodales y decodificación especulativa en hardware Blackwell de consumo profesional, algo que los formatos estándar (Transformers, vLLM, SGLang, llama.cpp) no pueden cargar.

La propuesta es técnica y muy específica: exige topología PCIe P2P funcional, 256 GiB de RAM de sistema (las tablas de embeddings Engram ocupan 188,8 GiB en RAM) y unos 366 GiB de almacenamiento NVMe.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con encoder de visión y decodificación especulativa DSpark MTP-5 |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | 1.048.576 tokens |
| Tipos de cuantizacion | PRQ2 (2 bits, grupo 128) en expertos enrutados; PRQ1 (1 bit) en capas residuales 16-39 (`w2`) y 30-39 (`w13`); MXFP8 en encoder de visión; FP8 (`fp8_e4m3_e8m0`) en tablas Engram |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | Paquete Flare propietario (safetensors + kernels SM120 + grafos CUDA + metadatos firmados); incompatible con Transformers, vLLM, SGLang y llama.cpp |

## Arquitectura y entrenamiento

El modelo base es un transformer con mezcla de expertos (MoE) de DeepSeek, del que esta distribución no documenta el número de parámetros totales ni activos, ni los datos de entrenamiento (tokens, composición del dataset, RLHF/DPO). La información disponible se centra en la cuantización y el despliegue.

La codificación de los expertos enrutados usa el esquema `v4_10w13_24w2_tail` con una media de 2,4521 bits por peso y 77,59 GiB por rango en los expertos enrutados. La base es PRQ2 (cuantización vectorial pseudoaleatoria de 2 bits, grupo 128, shaper `gauss_and3_notail`, rotación Hadamard-128 a la derecha en `fc1` y `fc2`, LDLQ acoplado `v4`). Sobre esa base se aplica un residuo PRQ1 de 1 bit en `w2` de las capas 16-39 (24 capas) y `w13` de las capas 30-39 (10 capas), dejando las capas 0-15 en PRQ2 puro (44 grupos de overlay). Los kernels de prefill usan FP4 PRQ de dos términos (`Nrv2A4PrefillGemm`, `a4_terms=2`) y los de decode `W4A16GemmKernel`. El encoder de visión está cuantizado a MXFP8 con 5 grafos de visión. Las tablas de embeddings Engram (capas 1 y 14) residen en RAM del host en FP8 y ocupan 188,8 GiB.

La decodificación especulativa DSpark MTP-5 opera con anchuras 1..6 y puede desactivarse en tiempo de ejecución con `--mtp-draft-tokens=0` (el paquete incluye `--include-no-mtp`).

## Capacidades

- Generación de texto y razonamiento con modo de pensamiento mediante etiquetas think.
- Entrada de imagen en formato MXFP8 (`deepseek_row_major`, hasta 1.024 tokens por imagen).
- Decodificación especulativa DSpark MTP-5 con hasta 5 tokens de borrador por ronda.
- Tool calling mediante el formato `dsml`.
- Ventana de contexto de 1.048.576 tokens con chunks de prefill de 4.096 tokens.
- Hasta 16 peticiones concurrentes.
- Endpoint compatible con la API de OpenAI (`/v1/chat/completions`, `/v1/models`) que acepta `image_url` multimodal.
- Capacidades multilingües: no disponibles en la información proporcionada.

## Casos de uso

- Análisis de documentos extensos: con 1.048.576 tokens de contexto, el modelo puede procesar libros completos, expedientes o bases de código en una sola pasada sin fragmentación, algo útil para resúmenes jurídicos o auditorías de repositorios.
- Atención al cliente multimodal: el endpoint OpenAI-compatible acepta imágenes y texto, permitiendo gestionar conversaciones multi-turno con capturas de pantalla o fotos de producto junto a hasta 16 peticiones concurrentes.
- Generación de código asistida por herramientas: el soporte de tool calling `dsml` permite integrar el modelo en flujos de agentes que invocan funciones externas, ejecutan tests o consultan APIs.
- Procesamiento de imágenes técnicas: el encoder MXFP8 con hasta 1.024 tokens por imagen es adecuado para OCR, extracción de tablas o interpretación de diagramas en pipelines de digitalización.
- Razonamiento multi-paso con modo think: las etiquetas think permiten separar el razonamiento interno de la respuesta final, útil en tareas matemáticas o de planificación donde se quiere auditar el proceso.
- Inferencia de baja latencia en local: con 218,7 tok/s de decode en un prompt de 32K y 1,80× de aceleración por especulación, es viable para asistentes interactivos desplegados en infraestructura propia con dos GPUs Blackwell.
- Evaluación de cuantización extrema: el paquete sirve como referencia reproducible para investigar PRQ de 2 bits y su impacto en calidad (KL de 0,08718 nats/token frente a la referencia TP4).

## Benchmarks y rendimiento

Mediciones del autor en 2× RTX PRO 6000 Blackwell Max-Q con Flare v0.7.4, GPUs 0-1, `--verify-weights`, 3 repeticiones emparejadas:

| Metrica | Resultado |
|---|---:|
| Memoria GPU cargada por tarjeta (MTP-5) | 89,80 GiB (4,56 GiB/GPU de presupuesto KV) |
| Pool KV utilizable (MTP-5 / MTP-0) | 5.432.192 tokens (42.439 páginas) / 5.606.912 tokens |
| RAM de host usada / Swap | 240,8 GiB / 0,0 MiB |
| Prompt frío 32K, C=1, gen=256 (TTFT / Prefill / Decode) | 1,75 s / 18.727 tok/s / 218,7 tok/s |
| Prompt frío 32K, C=1, gen=2.048 (Decode / Wall E2E) | 215,9 tok/s / 11,25 s |
| Prompt frío 32K, C=4 sostenido (4×1.024) decode agregado | 440,5 tok/s suma / 402,8 tok/s span (17,08 s) |
| Cribado de especulación (32K, C=1, gen=512, MTP-5 vs MTP-0) | 220,5 vs 122,4 tok/s (1,80×, 52,8% precisión de borrador, 2,75 tok/ronda) |
| KL forward en `confirm` held-out vs referencia TP4 (64 docs, 131K tok) | 0,08684 nats/tok (90,94% acuerdo top-1) |
| KL forward combinada 80 docs [IC bootstrap 95%] (164K tok) | 0,08718 [0,07793, 0,09673] (PPL 3,2...) |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM: 89,80 GiB por tarjeta con MTP-5 activo; el modelo no cabe en una única GPU.
- GPUs: 2× NVIDIA RTX PRO 6000 Blackwell de 96 GB (SM120/gb202) con topología PCIe P2P funcional (`iommu=pt`, Resizable BAR y PCIe relaxed ordering activados).
- Controlador: NVIDIA 595.99.02+ con CUDA 13.2.
- RAM de host: mínimo 256 GiB (recomendado 320+ GiB); las tablas Engram ocupan 188,8 GiB y se observaron 241 GiB en servicio. Se recomienda `vm.swappiness=1`.
- Almacenamiento: descarga de ~366 GiB y al menos 450 GiB libres en NVMe local; no servir desde NFS.
- Despliegue: exclusivamente mediante Flare v0.7.4 (CLI nativa o Docker con `try-tp2.sh`); no es compatible con vLLM, SGLang, llama.cpp ni Transformers.
- Latencia y throughput: TTFT de 1,75 s en prompt frío de 32K, prefill de 18.727 tok/s, decode de ~216-220 tok/s con C=1 y 402,8 tok/s agregados con C=4.

## Comparativa con modelos similares

No se dispone de datos de modelos comparables en la información proporcionada. La única referencia interna es la comparación frente a una ejecución TP4 del mismo modelo base, donde el paquete TP2 obtiene una KL forward de 0,08684 nats/token (90,94% de acuerdo top-1).

## Limitaciones y advertencias

- Formato propietario: solo se carga con Flare v0.7.4; no funciona con los runtimes habituales de la comunidad.
- Requisitos de hardware muy estrictos: dos RTX PRO 6000 Blackwell de 96 GB, 256 GiB de RAM de host y ~450 GiB de NVMe; no cabe en GPUs de consumo.
- Dependencia de topología PCIe P2P: sin `iommu=pt`, Resizable BAR y relaxed ordering el despliegue puede fallar o degradarse.
- La cuantización PRQ de 2 bits y 1 bit introduce una pérdida medible de calidad (KL de ~0,087 nats/token frente a la referencia TP4), que puede afectar a tareas sensibles.
- Riesgo de alucinación: no se documenta evaluación específica; como todo modelo generativo, requiere verificación en producción.
- Idiomas soportados no documentados, lo que impide garantizar cobertura multilingüe.
- Licencia MIT heredada del modelo base, pero el uso comercial está condicionado por la disponibilidad del runtime Flare y su cadena de verificación de editor.
- El autor advierte de detener el despliegue si Flare informa de una clave de desarrollo o falla la verificación del editor.
- El paquete tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validación comunitaria independiente.
