# felix86lee/Qwen4-35B-A3B-FITQ2-3.75bpw

## Resumen

Qwen4-35B-A3B-FITQ2-3.75bpw es una cuantizacion en formato FITQ 2.0 del modelo base Qwen/Qwen4-35B-A3B, un transformer de arquitectura MoE (Mixture of Experts) con aproximadamente 35.000 millones de parametros totales y 3.000 millones activos por token. La ficha la publica el usuario felix86lee y esta disenada especificamente para inferencia directa en una unica GPU de consumo con arquitectura sm_86 (RTX 30xx, 12 GB a 24 GB de VRAM) mediante el motor de inferencia Dolsoe Engine (DS_SM86).

El checkpoint emplea una cuantizacion de 3,75 bits por peso (bpw) con bloqueo de escala a8 de tamano 128, con el objetivo declarado de mantener las 40 capas del modelo residentes en VRAM en una RTX 3090 de 24 GB, con 0 capas descargadas a CPU, una ventana de contexto autoajustada de 256K en KV INT8 y un cache de prefijo en GPU de complejidad O(1). Ademas, el modelo conserva capacidad multimodal de imagen y texto: una ViT de 27 capas con M-RoPE 3D intercalado que se ejecuta en el scratchpool de prefill sin VRAM residente adicional.

El repositorio se encuentra en estado inicial: los pesos y las mediciones de calidad (`fitq verify`, `fitq eval`, benchmarks del motor y SpeedBench) estan marcados como pendientes de subida, por lo que actualmente no hay datos verificados publicados de rendimiento ni resultados de evaluacion comparativos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (Mixture of Experts) con vision ViT de 27 capas y M-RoPE 3D intercalado |
| Parametros totales | Aproximadamente 35.000 millones (modelo base Qwen4-35B-A3B) |
| Parametros activos | Aproximadamente 3.000 millones (modelo base Qwen4-35B-A3B) |
| Longitud de contexto | Hasta 256K con KV INT8 automatico en el baseline de 24 GB (la model card menciona 256K-512K segun configuracion) |
| Tipos de cuantizacion | FITQ 2.0 a 3,75 bpw, `tile_order=input_major`, `a8_block_size=128` |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 (heredada del modelo base) |
| Formato de pesos | safetensors + `fitq_manifest.json`; tokenizer en `tokenizer.json` y `tiktoken.model` |
| Pipeline | image-text-to-text (multimodal) |
| Motor de inferencia previsto | Dolsoe Engine (`DS_SM86`, v3.0+) |
| Hardware objetivo | GPU unica de 24 GB, sm_86 (RTX 3090) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura del Qwen4-35B-A3B: un transformer MoE con aproximadamente 35B de parametros totales y 3B activos por token, lo que permite un coste computacional por token equivalente al de un modelo denso de 3B manteniendo la capacidad de representacion de un modelo de 35B. La cuantizacion FITQ 2.0 de Morrowmake comprime los pesos a 3,75 bpw con escalas a8 de bloque 128, reduciendo la huella de memoria lo suficiente para alojar las 40 capas en una GPU de 24 GB. La model card indica que todas las capas permanecen residentes a 0 capas descargadas a CPU.

El pipeline multimodal se implementa con una ViT de 27 capas y M-RoPE 3D intercalado que, segun el autor, se ejecuta dentro del scratchpool de prefill existente con consumo adicional de 0 MiB de VRAM residente. Las tablas de PLE (probablemente embeddings o parametros de acceso condicional) se sirven desde memoria host mediante `mmap` con `MADV_RANDOM`, sin asignacion completa en RAM, lo que permite ejecutar el modelo en equipos con 16-32 GB de RAM sin fijar paginas. El decodificacion especulativa se soporta mediante un drafter externo (`Qwen4-35B-A3B-DFlash2-FITQ-8.00bpw`) activado con `DS_SPEC_DECODE=1`. No hay informacion disponible sobre el dataset de entrenamiento del modelo base, el numero de tokens, el uso de RLHF o DPO, ni sobre el proceso de cuantizacion concreto (calibracion, perdida KLD frente a BF16, etc.); los resultados de `fitq eval` estan pendientes de publicacion.

## Capacidades

- Generacion de texto y razonamiento multimodal: el pipeline es `image-text-to-text`, por lo que acepta imagenes y texto como entrada.
- Comprension de imagenes mediante ViT de 27 capas con M-RoPE 3D, ejecutada en VRAM cero adicional.
- Contexto extenso: 256K con KV INT8 automatico en el baseline de 24 GB, con cache de prefijo en GPU O(1) que acelera conversaciones multi-turno y reutilizacion de prefijos.
- Decodificacion especulativa con drafter DFlash2 para reducir la latencia de generacion.
- API compatible con OpenAI a traves de `ds-server` en `http://127.0.0.1:8096/v1`, lo que habilita su uso con clientes y harness de programacion estandar.
- Interfaz web integrada en el puerto 8096.
- Soporte de tool calling/agentes: no disponible explicitamente en la model card; hereda las capacidades del modelo base Qwen4-35B-A3B, no documentadas aqui.
- Idiomas: no disponibles; se asume multilenguaje por el modelo base, pero no se documenta.
- Modo de razonamiento o etiquetas think: no disponible en la informacion proporcionada.

## Casos de uso

- Atencion al cliente automatizada en GPU unica: el modelo gestiona conversaciones multi-turno con 256K de contexto en una RTX 3090, con cache de prefijo O(1) que evita reprocesar el historial en cada turno.
- Analisis de imagenes y documentos en local: al soportar `image-text-to-text` con ViT sin VRAM adicional, es adecuado para prototipos de extraccion de informacion de capturas, diagramas o fotos en estaciones de trabajo con 24 GB.
- Asistente de programacion en el IDE mediante API OpenAI-compatible: `ds-server` expone `/v1`, por lo que clientes como continuos de codigo o harness agenticos pueden conectarse sin adaptador adicional.
- Evaluacion de tecnicas de cuantizacion en investigacion: el checkpoint FITQ 2.0 con manifiesto y verificacion `fitq verify` (SHA-256 byte a byte, pendiente de publicacion) sirve como referencia para comparar KLD/PPL frente a BF16 en 7 dominios.
- Despliegue en equipos con RAM limitada: las tablas PLE servidas con `mmap` `MADV_RANDOM` permiten ejecutar el modelo en PCs de 16-32 GB de RAM sin fijar toda la memoria del host.
- Razonamiento de contexto largo sobre repositorios o corpus: con 256K de contexto y KV INT8 automatico, se pueden pasar documentos extensos o lotes de archivos en una pasada.
- Servicio local de chat multimodal con inferencia especulativa: el drafter DFlash2 reduce la latencia en workloads interactivos, aunque las mediciones estan pendientes de publicacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica que las tablas de `fitq verify`, `fitq eval` (KLD/PPL en 7 dominios frente a BF16), Cold Prefill (2K/16K/32K), Decode (AR y Spec con SpeedBench de 8 workloads), NIAH de 3 agujas y vision multimodal estan pendientes de subida.

## Requisitos de hardware

- VRAM para inferencia: el checkpoint esta disenado para un baseline de 24 GB con las 40 capas residentes y 0 capas descargadas a CPU; no se han publicado tamanos exactos de VRAM por componente.
- GPU recomendadas: RTX 3090 (`sm_86`, 24 GB) como plataforma de referencia. El autor tambien menciona rango 12 GB-24 GB para sm_86 (RTX 30xx), aunque no detalla que configuracion y contexto caben en 12 GB.
- GPU de consumo: si, en arquitectura sm_86 (RTX 3090, 3080/3080 Ti de 12 GB segun configuracion); no se mencionan otros kernels (Ampere/Ada/Hopper) en la model card.
- Memoria del host: 16-32 GB de RAM suficientes gracias a PLE en `mmap` sin pinning completo.
- Opciones de despliegue: Dolsoe Engine (`DS_SM86` v3.0+) con `ds-server` y API OpenAI-compatible; llama.cpp, vLLM, TGI y Ollama no estan soportados de forma documentada al tratarse de un formato FITQ 2.0 propietario.
- Decodificacion especulativa: usa `Qwen4-35B-A3B-DFlash2-FITQ-8.00bpw` como drafter mediante `DS_SPEC_DECODE=1`.
- Latencia y throughput: no disponibles; SpeedBench (8 workloads individuales) y Cold Prefill estan pendientes de publicacion.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-FITQ2-3.75bpw (este) | ~35B totales / ~3B activos, FITQ 2.0 3,75 bpw | 256K (KV INT8) | No disponible (pendiente) | Apache-2.0 | Hugging Face, motor DS_SM86 |
| Qwen/Qwen4-35B-A3B (base) | ~35B totales / ~3B activos, BF16 | No disponible | No disponible en la informacion | Apache-2.0 | Hugging Face |
| Qwen4-35B-A3B-DFlash2-FITQ-8.00bpw | ~35B / ~3B, 8,00 bpw, formato FITQ | No disponible | No disponible | Apache-2.0 (hereda) | Hugging Face, drafter para este modelo |

No hay datos de benchmarks publicados ni detalles de contexto exactos para los modelos comparados en la informacion disponible. La alternativa DFlash2-FITQ-8.00bpw es un drafter de decodificacion especulativa del mismo linaje, no un modelo competidor completo.

## Limitaciones y advertencias

- Repositorio en estado inicial: los pesos, verificaciones y benchmarks estan marcados como pendientes de subida, por lo que las cifras de calidad y rendimiento no estan validadas.
- Compatibilidad de motor muy restringida: el formato FITQ 2.0 solo esta documentado para Dolsoe Engine (`DS_SM86`); no hay soporte anunciado en llama.cpp, vLLM, TGI u Ollama.
- Hardware objetivo limitado a sm_86: no se documentan kernels para otras arquitecturas (Hopper, Ada, etc.).
- La cuantizacion a 3,75 bpw implicara alguna perdida de calidad frente a BF16; la magnitud de esa perdida (KLD/PPL en 7 dominios) no esta publicada.
- No se han publicado datos de sesgos, riesgos de alucinacion ni evaluaciones de seguridad del modelo base en esta ficha.
- Idiomas soportados no documentados; el modelo base Qwen4-35B-A3B es de Qwen, pero esta cuantizacion no anade garantias multilingues verificadas.
- Licencia Apache-2.0 heredada del modelo base y del formato (CC BY 4.0 para el formato FITQ segun el credito del autor): permite uso comercial, pero conviene revisar las condiciones del formato.
- La terminologia de la model card (Muse, PLE, 6-axis) alude a capacidades del motor, no documentadas aqui; no se debe asumir que correspondan a capacidades adicionales del modelo sin confirmacion.
- El proceso de cuantizacion y calibracion no esta documentado, lo que dificulta reproducir la cuantizacion.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/felix86lee/Qwen4-35B-A3B-FITQ2-3.75bpw
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Formato FITQ (Morrowmake): https://github.com/Morrowmake/fitq
- Motor de inferencia Dolsoe Engine (DS_SM86): https://github.com/Felix-lee86/DS_SM86
- Guia en coreano referenciada en la model card: ./README_KO.md (relativa al repositorio)
