# Me-Daniel/Muse-Glimmer-1.5-30B-12.4GB-GGUF

## Resumen

Muse-Glimmer-1.5-30B-12.4GB-GGUF es una cuantizacion en formato GGUF del modelo Muse Glimmer 1.5 30B de Meta, publicada por el usuario Me-Daniel y orientada a ejecucion local con llama.cpp en Macs y GPUs. El modelo base es multimodal (pipeline image-text-to-text): lee texto, imagenes y video, y genera texto. El repositorio incluye dos cuantizaciones del modelo (12,4 GB y 9,8 GB) y un proyector multimodal aparte de 1,7 GB para imagenes y video.

La relevancia de esta ficha esta en la cuantizacion mixta por capas: cada tensor procede sin cambios de los GGUF de Unsloth y la precision asignada a cada capa se decidio mediante mediciones, con el objetivo de acercarse a la version de 8 bits manteniendo un tamano de 12,4 GB. Segun las mediciones del autor, la divergencia KL media frente a Q8_0 es un 14 % menor que la de UD-Q2_K_XL (el archivo de tamano equivalente mas cercano) y un 19 % menor en contextos largos.

El modelo base tiene 27.854.794.240 parametros segun los metadatos del Hub, 52 capas y una arquitectura donde solo 13 de las 52 capas conservan el contexto completo, lo que abarata el coste de contextos largos (unos 13 MB por cada 1.000 tokens adicionales, segun calculo del autor).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con atencion parcial sobre el contexto (solo 13 de 52 capas conservan el contexto completo); arquitectura exacta no disponible |
| Parametros totales | 27.854.794.240 (modelo base) |
| Parametros activos | no disponible |
| Longitud de contexto | 32.768 tokens en los comandos de ejemplo; contexto maximo no disponible |
| Tipos de cuantizacion | GGUF mixto por capas: IQ2_S, IQ3_XXS, IQ3_S, Q4_K, Q5_K (segun la imagen de portada); archivos IQ3_M (12,4 GB) e IQ2_M (9,8 GB); proyector INT4 (1,7 GB) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (llama.cpp); safetensors en el modelo base |

## Arquitectura y entrenamiento

El modelo base es un transformer de 30B con 52 capas. La innovacion estructural destacable es que solo 13 de las 52 capas mantienen el contexto completo, lo que reduce el coste de memoria de la cache KV en contextos largos: segun el autor, cada 1.000 tokens adicionales ocupan unos 13 MB. Los embeddings de tokens ocupan 0,7 GiB de memoria normal (0,5 GiB en el archivo de 9,8 GB).

El proceso de cuantizacion parte de los tensores de los GGUF de Unsloth sin modificar y asigna precision por capa segun mediciones: las capas iniciales usan IQ2_S e IQ3_XXS, la mayoria IQ3_S, las capas 32 a 35 Q4_K y las proyecciones descendentes de las capas 28 a 31 Q5_K. No se dispone de informacion sobre datos de entrenamiento, numero de tokens, composicion del dataset ni si hubo RLHF o DPO en el modelo base.

## Capacidades

- Generacion de texto conversacional, con modo de razonamiento configurable mediante `reasoning_effort` (valores `low`, `medium`, `high` y `xhigh`; por defecto `xhigh`).
- Entrada multimodal: texto, imagenes y video (el video requiere `ffmpeg` y `ffprobe` en el PATH).
- Codigo y trabajo de agente: el autor describe el modelo base como orientado a coding y agent work, con `high` recomendado para codigo, agentes y problemas dificiles.
- Uso de herramientas (tool calling): los benchmarks del autor incluyen una tarea especifica de tool use.
- Razonamiento matematico y chat, evaluados en la tarea combinada "Chat and maths".
- Contextos largos de hasta 32.768 tokens en los comandos de ejemplo, con coste de cache reducido.
- Capacidades multilingues: no disponible.
- Etiquetas think: la model card menciona el modo de razonamiento con niveles de esfuerzo, gestionado mediante `reasoning_effort`.

## Casos de uso

- Asistente de codigo en local: el modelo base esta orientado a coding y agent work, y con `reasoning_effort high` puede resolver tareas de programacion en un equipo de 16 GB de GPU o un Mac de 24 GB sin depender de la nube.
- Analisis de imagenes y video en local: el proyector INT4 de 1,7 GB habilita entrada de imagenes y video; con el archivo de 12,4 GB el uso total es de unos 13,4 GiB, adecuado para revision de capturas, documentos escaneados o clips cortos en estaciones de trabajo.
- Agentes con tool calling: los benchmarks del autor evaluan tool use (KL 0,012 en el archivo de 12,4 GB), lo que lo hace apto para pipelines de agentes que invocan funciones o APIs en entornos con memoria limitada.
- Procesamiento de documentos largos: con 32.768 tokens de contexto y un coste de cache de unos 13 MB por cada 1.000 tokens, es viable resumir o consultar contratos, informes o logs extensos en un Mac de 24 GB.
- Despliegue en portatiles con memoria unificada: el archivo de 9,8 GB cabe en un Mac de 16 GB o una GPU de 12 GB (9,3 GiB solo texto, 11,1 GiB con proyector), lo que permite asistencia conversacional offline en portatiles.
- Servidor de inferencia local con llama-server: los comandos de ejemplo levantan un servidor compatible con endpoints (`endpoints_compatible`) en una GPU de 16 GB con `-c 32768`, util para prototipos de aplicaciones conversacionales sin coste de API.
- Modo de razonamiento rapido para preguntas sencillas: con `--reasoning-effort low` se reduce el coste de generacion en consultas triviales, manteniendo `high` o `xhigh` para tareas complejas.

## Benchmarks y rendimiento

Los datos disponibles son mediciones de divergencia KL frente a la version Q8_0 del modelo (menor es mejor) sobre 72 prompts reservados, publicadas por el autor de la cuantizacion:

| Archivo | Tamano | Tool use | Code | Chat y matematicas | Media (72) | Contexto largo | KL tipico vs. este archivo |
|---|---:|---:|---:|---:|---:|---:|---:|
| Este archivo (12,4 GB) | 12,44 GB | 0,012 | 0,036 | 0,027 | 0,025 | 0,066 | - |
| UD-IQ2_M (Unsloth) | 12,25 GB | 0,015 | 0,045 | 0,032 | 0,030 | 0,084 | 20 % inferior (15 a 23) |
| IQ3_XS (bartowski) | 12,32 GB | 0,035 | 0,092 | 0,067 | 0,065 | 0,157 | 63 % inferior (60 a 65) |
| UD-Q2_K_XL (Unsloth) | 12,44 GB | 0,014 | 0,042 | 0,030 | 0,029 | 0,081 | 15 % inferior (11 a 19) |
| IQ3_S (AtomicChat) | 12,52 GB | 0,032 | 0,071 | 0,052 | 0,051 | 0,134 | 56 % inferior (53 a 59) |
| KLDQ-v4 IQ3_S (Akahsizrr) | 12,52 GB | 0,023 | 0,060 | 0,043 | 0,042 | 0,080 | 45 % inferior (41 a ...) |
| UD-IQ3_XXS (Unsloth) | 13,12 GB | no disponible | no disponible | no disponible | 0,024 | 0,071 | no disponible |
| Q4_K (Meta INT4) | 15,69 GB | no disponible | no disponible | no disponible | 0,027 | 0,082 | no disponible |

El autor indica que tres conjuntos de tareas publicos no mostraron perdida frente a UD-Q2_K_XL. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- Memoria GPU a 32K de contexto, solo texto: 9,3 GiB con el archivo de 9,8 GB y 11,6 GiB con el de 12,4 GB (calculado a partir de pesos, cache y buffers de llama.cpp en un Mac con un slot).
- Memoria GPU con proyector de imagenes: 11,1 GiB (9,8 GB) y 13,4 GiB (12,4 GB).
- Macs: 16 GB de memoria para el archivo de 9,8 GB; 24 GB para el de 12,4 GB. En Macs de 16 GB puede ser necesario subir el limite de memoria de la GPU con `sudo sysctl iogpu.wired_limit_mb=12800`.
- GPUs: 12 GB para el archivo de 9,8 GB; 16 GB para el de 12,4 GB. En NVIDIA hay que sumar la memoria del driver y de la pantalla conectada; con `--no-mmproj-offload` el proyector queda en memoria normal si falta VRAM.
- Memoria adicional: 0,7 GiB de embeddings de tokens en memoria normal (0,5 GiB con el archivo de 9,8 GB).
- Despliegue: llama.cpp con un build del 18 de diciembre de 2026 o posterior (PR 35153); `llama-server` con `-ngl 99 -np 1 -c 32768`. Compatible con endpoints.
- Muestreo recomendado: temperatura 1,0, top-p 0,95, top-k 64 y `--min-p 0` (llama.cpp aplica min-p 0,05 por defecto).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tamano del archivo | Contexto | KL media vs. Q8_0 (72 prompts) | Contexto largo (KL) | Licencia |
|---|---:|---|---:|---:|---|
| Este archivo (Me-Daniel, 12,4 GB) | 12,44 GB | 32.768 en ejemplos | 0,025 | 0,066 | apache-2.0 |
| UD-Q2_K_XL (Unsloth) | 12,44 GB | no disponible | 0,029 | 0,081 | apache-2.0 (base) |
| IQ3_S (AtomicChat) | 12,52 GB | no disponible | 0,051 | 0,134 | apache-2.0 (base) |
| Q4_K (Meta INT4) | 15,69 GB | no disponible | 0,027 | 0,082 | apache-2.0 (base) |
| UD-IQ3_XXS (Unsloth) | 13,12 GB | no disponible | 0,024 | 0,071 | apache-2.0 (base) |

Todas las alternativas son cuantizaciones del mismo modelo base Muse Glimmer 1.5 30B, por lo que la comparativa se centra en tamano y fidelidad frente a Q8_0. No se dispone de comparativas con modelos de otros autores o familias en la informacion proporcionada.

## Limitaciones y advertencias

- La cuantizacion introduce perdida de fidelidad frente a Q8_0: KL media de 0,025 en 72 prompts y 0,066 en contexto largo; en tareas de codigo la divergencia es mayor (0,036).
- Requiere un build de llama.cpp del 18 de diciembre de 2026 o posterior con el PR 35153; versiones anteriores no cargaran el modelo.
- El video requiere `ffmpeg` y `ffprobe` instalados y disponibles en el PATH.
- En GPUs con pantalla conectada y 16 GB, la memoria del driver y del display puede obligar a usar `--no-mmproj-offload`, con mayor latencia en la lectura de imagenes.
- En Macs de 16 GB el limite de memoria de la GPU puede requerir un ajuste manual con `sysctl` que se pierde al reiniciar.
- Sesgos conocidos: no disponible.
- Riesgo de alucinacion: no disponible; el modelo no incluye mecanismos de verificacion documentados en la informacion disponible.
- Idiomas soportados: no disponible, por lo que no se puede garantizar calidad multilingue.
- Licencia apache-2.0 en el repositorio de la cuantizacion; conviene verificar las condiciones del modelo base meta-models/Muse-Glimmer-1.5-30B antes de uso comercial.
- El autor recomienda `reasoning_effort` `high` o `xhigh` para codigo, agentes y problemas dificiles; usar `low` en esos casos puede degradar la calidad.

## Enlaces

- Hugging Face: https://huggingface.co/Me-Daniel/Muse-Glimmer-1.5-30B-12.4GB-GGUF
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- PR de llama.cpp requerido: https://github.com/ggml-org/llama.cpp/pull/35153
- Repositorio llama.cpp: https://github.com/ggml-org/llama.cpp
