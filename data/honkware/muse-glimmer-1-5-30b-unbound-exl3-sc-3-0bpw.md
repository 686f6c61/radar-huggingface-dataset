# Honkware/Muse-Glimmer-1.5-30B-Unbound-exl3-SC-3.0bpw

## Resumen

Muse-Glimmer-1.5-30B-Unbound-exl3-SC-3.0bpw es una cuantizacion de 3 bits por peso (EXL3, variante autocorregida "SC/P" en configuracion H6) del modelo multimodal `nokeepai/Muse-Glimmer-1.5-30B-Unbound`, realizada por Honkware con su herramienta `pack-llama` para su uso en ExLlamaV3. El modelo base tiene unos 30.000 millones de parametros nominales (el repo cuantizado declara 7.299.373.440 parametros en metadatos del Hub) y un pipeline `image-text-to-text`, por lo que procesa imagenes y texto para generar respuestas conversacionales.

El objetivo de esta build es reducir la huella del modelo base a 14,6 GB en disco (9,7 GiB de VRAM) con una perdida acotada frente a BF16: en su configuracion de calibracion dirigida a texto autogenerado reporta KL de 0,0439 y perplejidad de 1,68 (+3,95 %), y en `wiki2` reporta KL de 0,0583 y perplejidad 6,81 (+4,54 %). Es relevante porque permite ejecutar un modelo de 30B con capacidad de vision en GPUs de consumo de 12 a 16 GB de VRAM usando el motor ExLlamaV3.

La ficha documenta una cuantizacion derivada, no el modelo original: la arquitectura interna, los datos de entrenamiento y los idiomas no estan detallados en la informacion disponible y se marcan como tales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base `muse_glimmer`; la build es una cuantizacion EXL3) |
| Parametros totales | ~30B nominales en el modelo base; el repo cuantizado declara 7.299.373.440 parametros en metadatos del Hub |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | EXL3 a 3,0 bits por peso (3.0 bpw), configuracion H6, Self-Calibrated con asignacion por sondas (SC/P), calibracion 85/15 self-gen y YAQA de doble cara; el mismo autor publica variantes de 2,5, 3,5 y 4,0 bpw |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors en formato EXL3 para ExLlamaV3 (no GGUF) |

## Arquitectura y entrenamiento

No hay informacion disponible sobre la arquitectura del modelo base `Muse-Glimmer-1.5-30B-Unbound` (tipo de transformer, cabezales, atencion, ventana de contexto, datos de entrenamiento, tokens vistos ni tecnicas de alineamiento como RLHF o DPO). Lo que si se documenta es el proceso de cuantizacion: Honkware aplica `pack-llama` sobre el modelo base con una mezcla de calibracion 85/15 entre datos generales y trazas autogeneradas por el propio modelo ("self-gen"), y asigna bits por capa mediante sondas, con YAQA en dos caras.

La variante SC/P se disena para minimizar la deriva en el dominio del chat autogenerado, mientras que la variante estandar busca minimizar la deriva en evaluacion general de tipo Wikipedia. La build de esta ficha, a 3,0 bpw y configuracion H6, ocupa 14,6 GB en disco y 9,7 GiB de VRAM segun la model card. Las metricas se midieron con la utilidad `qbench` frente a una referencia BF16, sobre `wiki2` sin plantilla (`32x2048`, perplejidad de referencia 6,51) y sobre una traza `self-gen` en BF16 (perplejidad de referencia 1,61).

## Capacidades

- Generacion de texto y conversacion multimodal: pipeline `image-text-to-text`, es decir, acepta entradas de imagen y texto y produce texto.
- Vision: el etiquetado incluye `vision` y `image-text-to-text`; no se detallan capacidades concretas como OCR, deteccion de objetos o grounding visual.
- Conversacion multi-turno: el repositorio se etiqueta como `conversational`.
- Razonamiento y codigo: no disponible en la informacion proporcionada.
- Tool calling y function calling: no disponible.
- Uso de agentes y razonamiento multipaso: no disponible.
- Capacidades multilingues: no disponible.
- Modo de pensamiento con etiquetas think: no disponible.

## Casos de uso

- Asistente conversacional con imagenes en local: el modelo procesa pares imagen-texto en un flujo conversacional, y la cuantizacion a 3,0 bpw lo reduce a 9,7 GiB de VRAM, permitiendo desplegarlo en una RTX 4090 o una RTX 4080 sin recurrir a servicios en la nube.
- Descripcion y resumen de capturas o fotografias en lote: con 14,6 GB de pesos y formato EXL3, se puede cargar con ExLlamaV3 y procesar colecciones de imagenes con un bucle de inferencia secuencial en una unica GPU.
- Revision de documentos escaneados o interfaz de usuario: el pipeline image-text-to-text es adecuado para tareas de lectura de pantallas o formularios si el modelo base ofrece capacidades de OCR (no confirmado en la informacion disponible).
- Prototipado de aplicaciones de chat multimodal sin GPU de datacenter: al caber en 12-16 GB de VRAM, permite validar prompts y plantillas de conversacion con imagenes antes de pasar a un modelo mayor.
- Despliegue en equipos con restricciones de memoria: la variante de 2,5 bpw del mismo autor ocupa 8,3 GiB de VRAM; esta de 3,0 bpw sirve como compromiso entre calidad y huella, con un coste medido de +4,54 % de perplejidad en `wiki2` y +3,95 % en `self-gen` frente a BF16.
- Evaluacion comparativa de tecnicas de cuantizacion: el mismo autor publica variantes estandar y SC/P en 2,5, 3,0, 3,5 y 4,0 bpw con metricas KL y PPL frente a BF16, lo que permite usar el conjunto como banco de pruebas de perdida de calidad por cuantizacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K y similares) en la informacion disponible. La model card si publica metricas de fidelidad de cuantizacion frente a BF16:

| Build | Huella | KL (wiki2) | PPL wiki2 (delta) | KL (self-gen) | PPL self-gen (delta) |
|---|---|---|---|---|---|
| SC 2,5 bpw H6 | 13,0 GB / 8,3 GiB | 0,1214 | 7,17 (+9,99 %) | 0,0971 | 1,78 (+10,06 %) |
| SC 3,0 bpw H6 (esta) | 14,6 GB / 9,7 GiB | 0,0583 | 6,81 (+4,54 %) | 0,0439 | 1,68 (+3,95 %) |
| SC 3,5 bpw H6 | 16,2 GB / 11,2 GiB | 0,0275 | 6,63 (+1,80 %) | 0,0245 | 1,65 (+2,14 %) |
| SC 4,0 bpw H6 | 17,8 GB / 12,7 GiB | 0,0149 | 6,58 (+1,05 %) | 0,0115 | 1,63 (+0,91 %) |
| Standard 3,0 bpw H5 | 14,5 GB / 9,6 GiB | 0,0408 | 6,68 (+2,49 %) | 0,0646 | 1,70 (+5,67 %) |
| Standard 4,0 bpw H6 | 17,8 GB / 12,7 GiB | 0,0096 | 6,55 (+0,51 %) | 0,0150 | 1,64 (+1,49 %) |

Referencia BF16: `wiki2` con perplejidad 6,51 (`32x2048`, sin plantilla) y traza `self-gen` con perplejidad 1,61. Medido con `qbench`.

## Requisitos de hardware

- VRAM estimada: 9,7 GiB para los pesos en la model card; con cache KV y overhead del motor, reservar unos 12-14 GB para contexto moderado (estimacion propia, no publicada).
- GPU recomendadas: RTX 3090, RTX 4080, RTX 4090 (24 GB) o superiores; A100 y H100 son compatibles pero sobredimensionadas para 3,0 bpw. En GPUs de 12 GB como RTX 3060 de 12 GB o RTX 4070 entra con contexto reducido, segun el overhead estimado.
- Cabe en GPU de consumo: si, en tarjetas de 12-16 GB con contexto corto, y con holgura en 24 GB.
- Opciones de despliegue: ExLlamaV3 (motor nativo de este formato, etiqueta `library_name: exllamav3`); no se distribuyen pesos GGUF ni safetensors estandar, por lo que llama.cpp, Ollama y TGI no son compatibles sin reconvertir.
- Latencia y throughput: no disponibles; no se han publicado mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Esta build (SC 3,0 bpw H6) | ~30B nominales | no disponible | KL 0,0583 / PPL +4,54 % (wiki2) frente a BF16 | apache-2.0 | Hugging Face, formato EXL3 |
| Muse-Glimmer-1.5-30B-Unbound (BF16 original) | ~30B nominales | no disponible | referencia BF16 (PPL 6,51 en wiki2) | apache-2.0 (segun el derivado) | Hugging Face, `nokeepai` |
| Muse-Glimmer-1.5-30B-Unbound SC 4,0 bpw H6 | ~30B nominales | no disponible | KL 0,0149 / PPL +1,05 % (wiki2) | apache-2.0 | Hugging Face, `Honkware` |
| Muse-Glimmer-1.5-30B-Unbound SC 2,5 bpw H6 | ~30B nominales | no disponible | KL 0,1214 / PPL +9,99 % (wiki2) | apache-2.0 | Hugging Face, `Honkware` |

No se dispone de datos de otros modelos multimodales de tamano comparable en la informacion proporcionada; la comparativa se limita a las variantes del mismo proyecto publicadas por el autor.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles; no hay evaluacion de sesgo ni de toxicidad en la informacion proporcionada.
- Riesgo de alucinacion: no evaluado; el modelo base no publica tasas de alucinacion y una cuantizacion a 3 bits puede incrementar la deriva generativa, como indica el aumento de perplejidad de +3,95 % en `self-gen`.
- Perdida de calidad por cuantizacion: la model card documenta perdidas de perplejidad del 1,05 % al 10,06 % segun la variante; esta build se situa en +4,54 % en `wiki2`, por lo que no es equivalente al modelo BF16 en tareas sensibles.
- Idiomas: no disponibles; no consta la lista de idiomas soportados, por lo que no se puede garantizar el funcionamiento en castellano.
- Contexto: no disponible; no hay dato de longitud de contexto que permita planificar tareas de contexto largo.
- Licencia: apache-2.0 segun el repositorio; conviene verificar que la licencia del modelo base (`nokeepai/Muse-Glimmer-1.5-30B-Unbound`) impone condiciones adicionales, ya que el derivado declara apache-2.0 pero no se aclaran los terminos del original.
- Compatibilidad de despliegue: al estar solo en EXL3, requiere ExLlamaV3; no es portable directamente a vLLM, llama.cpp ni Ollama.
- Metadatos inconsistentes: el modelo se llama "30B" pero el Hub declara 7.299.373.440 parametros, lo que sugiere un posible modelo con capas expertas o un recorte; no hay informacion para resolver la discrepancia.
- Estado del repositorio: etiqueta `inference: false` en la model card, creado el 24 de diciembre de 2026 y con 128 descargas y 2 "me gusta" en el momento de la consulta; no tiene ecosistema de soporte consolidado.
- Vision: aunque el pipeline es `image-text-to-text`, no se detalla el procesador de imagenes ni la resolucion soportada; el uso con imagenes de alta resolucion puede requerir redimensionado.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Honkware/Muse-Glimmer-1.5-30B-Unbound-exl3-SC-3.0bpw
- Modelo base: https://huggingface.co/nokeepai/Muse-Glimmer-1.5-30B-Unbound
- Variante SC 2,5 bpw: https://huggingface.co/Honkware/Muse-Glimmer-1.5-30B-Unbound-exl3-SC-2.5bpw
- Variante SC 3,5 bpw: https://huggingface.co/Honkware/Muse-Glimmer-1.5-30B-Unbound-exl3-SC-3.5bpw
- Variante SC 4,0 bpw: https://huggingface.co/Honkware/Muse-Glimmer-1.5-30B-Unbound-exl3-SC-4.0bpw
- Variante SC 4,0 bpw H5: https://huggingface.co/Honkware/Muse-Glimmer-1.5-30B-Unbound-exl3-SC-4.0bpw-H5
- Variante estandar 2,5 bpw: https://huggingface.co/Honkware/Muse-Glimmer-1.5-30B-Unbound-exl3-2.5bpw-H5
- Variante estandar 3,0 bpw: https://huggingface.co/Honkware/Muse-Glimmer-1.5-30B-Unbound-exl3-3.0bpw-H5
- Variante estandar 4,0 bpw: https://huggingface.co/Honkware/Muse-Glimmer-1.5-30B-Unbound-exl3-4.0bpw
- Coleccion de variantes: https://huggingface.co/collections/Honkware/muse-glimmer-15-30b-unbound-6b2c564d858bf807cc120ab2
- Motor de inferencia ExLlamaV3: https://github.com/turboderp-org/exllamav3
- Herramienta de cuantizacion pack-llama: https://github.com/Honkware/pack-llama
