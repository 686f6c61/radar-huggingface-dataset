# 4osme/DeepSeek-V4.1-Flash-1214-OBLITERATED-EXL3-INT8

## Resumen
DeepSeek-V4.1-Flash-1214-OBLITERATED-EXL3-INT8 es una cuantizacion mixta de precision publicada por el usuario 4osme (repo 4osme) sobre el checkpoint base DeepSeek-V4.1-Flash-1214-OBLITERATED, una variante del modelo DeepSeek-V4.1-Flash-1214. El autor aplica un esquema hibrido de cuantizacion EXL3-INT8 (formato mul24) para los expertos enrutados del MoE y Q8_0 para las capas densas y la LM head, con el objetivo de comprimir drásticamente un modelo MoE de gran tamano para que pueda ejecutarse en hardware de consumo (RDNA4 e Intel Arc Xe2) y en configuraciones con VRAM limitada.

La ficha del repo destaca por incluir un diseno de un solo branch con activos compartidos deduplicados via Xet (engram/, shared/, dspark/, vision/) entre niveles de cuantizacion. El tier 1.69bpw ocupa unos 128,2 GB sin contar las tablas N-gram de Engram (203,07 GB adicionales en FP8, que se sirven por streaming desde NVMe), para un total de 331,27 GB en 47 safetensors. La cuantizacion reduce el promedio de los expertos enrutados a 1,61 bpw manteniendo capas densas y cabecera en Q8_0.

Es relevante ahora porque demuestra una via practica de ejecutar arquitecturas MoE muy grandes con contexto nominal de 1M tokens en GPU de gama alta con 44 GB de VRAM mas 96 GB de RAM, usando cuantizacion de baja precision selectiva y streaming de tablas de memoria.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (deepseek_v41) con YOCO de 4 capas fuente (2, 8, 14, 20), MTP/DSpark y tablas Engram N-gram |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | 1.048.576 tokens (1M), segun la model card |
| Tipos de cuantizacion | EXL3-INT8 (mul24) en expertos enrutados; Q8_0 en capas densas y LM head; BF16/F32 en no-enrutados; FP8 E4M3+E8M0 en tablas Engram; BF16 en vision |
| Idiomas soportados | no disponibles |
| Licencia | MIT |
| Formato de pesos | safetensors (47 archivos; 46 en modo sin vision) |

## Arquitectura y entrenamiento
El modelo base es un MoE (deepseek_v41) con 384 expertos enrutados por capa principal (matrices de 5120 x 2304) a lo largo de 40 capas (L00-L39), y 128 expertos por capa MTP en el bloque DSpark/MTP (MTP 0-2). La model card cita una arquitectura YOCO de 4 capas fuente (2, 8, 14, 20) y una cache KV comprimida en FP4 con indexer (ckv = 288 B/row, ik = 72 B/row), lo que reduce el consumo de contexto de 1M tokens a unos 1,12 GB de VRAM adicionales (aproximadamente 0,93 GB en la GPU principal y 0,19 GB en una secundaria).

La cuantizacion es un diseno mixto: EXL3-INT8 (mul24) para expertos enrutados con un promedio de 1,61 bpw en L00-L39 (15.360 expertos, incluidas matrices F16 suh/svh de 0,70 GB) y 4,00 bpw en los expertos MTP enrutados; Q8_0 para capas densas (Attention, Shared, proyecciones Engram, MTP denso; 656 matrices) y la LM head (129280 x 5120, con RMSE relativo de 5,37e-3 frente a BF16). Los tensores no-enrutados (embed, router, HC, Markov, normas) se mantienen en BF16/F32. Las tablas Engram N-gram se almacenan en FP8 (E4M3 + E8M0, 203,07 GB) y se sirven por streaming bajo demanda desde NVMe mediante la cache de paginas del sistema operativo. El concepto de cuantizacion EXL3-INT8/mixta proviene de kusuriya-labs/shelf (orientado a RDNA4/GPU de consumo), aunque segun el autor shelf no incluye soporte de runtime especifico para DeepSeek-V4.1.

No se detalla informacion sobre datos de entrenamiento, numero de tokens, composicion del dataset, ni si hubo RLHF, DPO o tecnicas de alineamiento. No se mencionan tecnicas de decodificacion especulativa mas alla del bloque MTP/DSpark (MTP 0-2).

## Capacidades
- Generacion de texto en un modelo backbone MoE con ventana nominal de 1M tokens y cache KV FP4 comprimida.
- Razonamiento y generacion de codigo y matematicas: no disponible (no hay evaluaciones ni capacidades detalladas en la informacion).
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-step: no disponible.
- Capacidades multilingues: no disponible.
- Capacidades multimodales: la model card incluye un vision encoder BF16 opcional (model-vision.safetensors, 0,97 GB, 266 tensores vision.*, aligner.*, image_*), activable o no mediante los packs pack/ y pack-novision/.
- Capacidad especial: bloque MTP/DSpark (MTP 0-2) con 384 expertos enrutados que puede desactivarse en VRAM con la opcion --dspark none; tablas Engram N-gram con streaming desde SSD y perfil de 43 capas nativo (expert-profile.bin).
- Formato de cuantizacion orientado a GPU de consumo (etiquetas intel-arc, xe2, rdna4).

## Casos de uso
- Ejecucion local de un modelo MoE de gran tamano en una estacion con GPU de 44 GB de VRAM y 96 GB de RAM: la cuantizacion mixta reduce el subtotal sin Engram a 128,2 GB (127,23 GB sin vision) y la cache de contexto a unos 1,12 GB para 1M tokens, permitiendo cargar el modelo en memoria e inferir con el streaming de Engram desde NVMe.
- Procesamiento de documentos extensos con contexto de 1M tokens: la arquitectura YOCO de 4 capas fuente y la cache KV FP4 hacen viable tareas de resumen o analisis de documentos muy largos (codigos, expedientes, repositorios) sin truncar.
- Integracion en entornos con GPU AMD RDNA4 o Intel Arc Xe2: el paquete esta etiquetado y estructurado para estos targets, de modo que se puede desplegar en estaciones de trabajo consumer con esos aceleradores.
- Experimentacion en investigacion sobre cuantizacion de MoE: permite estudiar el efecto de precisiones mixtas (1,61 bpw en expertos vs Q8_0 en densas) comparando con el checkpoint base DeepSeek-V4.1-Flash-1214.
- Prototipado multimodal opcional: el pack con vision (pack/) permite pruebas de descripcion de imagenes o tareas vision-lenguaje; el pack text-only (pack-novision/) ahorra 0,97 GB cuando no se necesita.
- Evaluacion de arquitecturas con memoria externa via streaming: las tablas Engram N-gram servidas por NVMe permiten analizar el rendimiento de inferencia con memoria de largo alcance apoyada en SSD.
- Despliegue en pipelines de inferencia offline por lotes: la disponibilidad de safetensors individuales por capa (model-layer-00..39-routed.safetensors) permite paralelizar la descarga y la carga, y el index JSON facilita el ensamblado del modelo.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware
- VRAM estimada: el subtotal sin Engram (128,20 GB) cabe en el perfil declarado de 44 GB de VRAM + 96 GB de RAM; la cache KV completa de 1M tokens suma unos 1,12 GB de VRAM (0,93 GB en la GPU principal, 0,19 GB en una secundaria).
- Almacenamiento: 331,27 GB totales (330,30 GB sin vision); las tablas Engram (203,07 GB) se transmiten por streaming desde NVMe SSD con cache de paginas del sistema operativo.
- GPU recomendadas: segun las etiquetas del repo, Intel Arc Xe2 y AMD RDNA4; no se publican configuraciones especificas (A100, H100, RTX 4090) en la informacion disponible.
- Cabe en GPU de consumo: si, en el sentido de la model card, con 44 GB de VRAM y 96 GB de RAM; el autor no detalla modelos concretos de tarjeta.
- Opciones de despliegue: runtime propio guiado por los packs 1.69bpw/pack/ds4.txt y 1.69bpw/pack-novision/ds4.txt (model_dir configurable); la model card no menciona vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; la card si indica que el bloque MTP/DSpark se puede omitir en VRAM con --dspark none.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DeepSeek-V4.1-Flash-1214-OBLITERATED-EXL3-INT8 (este) | no disponible | 1M | EXL3-INT8 + Q8_0 + BF16 | MIT | Hugging Face, repo 4osme |
| DeepSeek-V4.1-Flash-1214-OBLITERATED (base) | no disponible | no disponible | pesos BF16 presumiblemente | no disponible | no disponible |
| DeepSeek-V4.1-Flash-1214 | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de otros modelos de la misma categoria en la informacion proporcionada; la comparativa se limita a los modelos referenciados en la propia tarjeta.

## Limitaciones y advertencias
- Sesgos conocidos: no disponibles; no hay informacion sobre sesgos del modelo base ni de la cuantizacion.
- Riesgo de alucinacion: no cuantificado; los benchmarks y evaluaciones no se publican, por lo que no se puede estimar el impacto de la cuantizacion a 1,61 bpw en la fidelidad.
- Limitaciones de idioma: la lista de idiomas soportados no esta disponible.
- Restricciones de licencia: todo el repo se declara bajo MIT, lo que permite uso comercial; sin embargo, la licencia de terceros subyacentes y la del modelo base no se detallan y conviene verificarlas antes de usar en produccion.
- Caveat de runtime: el runtime propietario de los packs ds4 no esta documentado en detalle; el soporte de DeepSeek-V4.1 en shelf no existe segun el autor, asi que la ejecucion depende de las herramientas que acompanan al repo.
- Requisito de SSD NVMe: el flujo de tablas Engram (203,07 GB) se sirve por streaming; el rendimiento depende del almacenamiento y de la cache de paginas del sistema.
- Compatibilidad limitada: las etiquetas apuntan solo a Intel Arc Xe2 y AMD RDNA4; no hay garantia de soporte para GPUs NVIDIA en el repo.
- Vision opcional: si se usa el pack sin vision (pack-novision/) no estan disponibles las capacidades multimodales.
- Estado del repo: creado el 2026-12-26 con 0 descargas y 0 likes; el tier 1.46bpw esta marcado como planificado (TBD), por lo que este tier 1.69bpw es el unico disponible.

## Enlaces
- Hugging Face: https://huggingface.co/4osme/DeepSeek-V4.1-Flash-1214-OBLITERATED-EXL3-INT8
- Repositorio de origen del concepto de cuantizacion: https://github.com/kusuriya-labs/shelf
- No se han encontrado mas enlaces en la informacion disponible.
