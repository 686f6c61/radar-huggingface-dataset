# gihyeon2/gemma-4-26b-a4b-it-heretic-oQ3.5

## Resumen

`gemma-4-26b-a4b-it-heretic-oQ3.5` es una cuantización mixta de precisión nativa de oMLX (`oQ3.5`) del modelo `ynaru1203/gemma-4-26b-a4b-it-heretic`, un derivado modificado con la técnica Heretic del modelo base `google/gemma-4-26B-A4B-it` de Google. El autor de la conversión es `gihyeon2`, y el resultado está empaquetado en formato MLX safetensors en tres shards que suman 12,83 GiB, pensado específicamente para Apple Silicon.

El modelo subyacente es un transformer con arquitectura MoE (Mixture of Experts) de 26B parámetros totales y 4B activos según la nomenclatura del modelo base, con capacidades de imagen-texto a texto (`image-text-to-text`). La cuantización `oQ3.5` aplica precisión mixta con calibración de sensibilidad sobre 128 muestras de 256 tokens del conjunto `code_multilingual`, preservando en BF16 los routers MoE (90 tensores) y la torre de visión (355 tensores), y manteniendo en 8 bits las proyecciones `down_proj` de los MLP densos.

La relevancia de esta ficha radica en que documenta una técnica de cuantización específica para Apple Silicon que reduce el peso del modelo un 10,2% respecto a una cuantización RTN 4-bit uniforme (12,83 GiB frente a 14,29 GiB) mientras mejora la calidad en tareas de código y JSON, con métricas de rendimiento y huella de memoria medidas en un Mac mini M4 de 24 GiB de memoria unificada.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer MoE (Mixture of Experts) con torre de visión |
| Parámetros totales | 26B (según nombre del modelo base; recuento sin verificar) |
| Parámetros activos | 4B (según nombre del modelo base; recuento sin verificar) |
| Longitud de contexto | No disponible en la información proporcionada (se han medido entradas de hasta 32.768 tokens) |
| Tipos de cuantización | oQ3.5 mixta: routers MoE y torre de visión en BF16; `down_proj` denso en 8-bit/6-bit; `gate_proj`/`up_proj` denso en 5-bit/4-bit; atención `q/k/v/o_proj` en 5-bit/8-bit; embeddings en 4-bit; expertos MoE `down_proj` en 4-bit; expertos MoE `gate_proj`/`up_proj` en 3-bit (group_size 64, affine) |
| Idiomas soportados | No disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | MLX safetensors (3 shards, 12,83 GiB) |

## Arquitectura y entrenamiento

El modelo base `google/gemma-4-26B-A4B-it` es un transformer con arquitectura MoE de 26B parámetros totales y 4B activos, con pipeline `image-text-to-text`, lo que indica capacidad multimodal de entrada de imagen y texto. El derivado `ynaru1203/gemma-4-26b-a4b-it-heretic` aplica una modificación Heretic sobre el modelo de Google; la información disponible no detalla en qué consiste dicha modificación ni los datos de entrenamiento originales.

La cuantización se realizó con `omlx.oq.quantize_oq_streaming(oq_level=3.5, group_size=64, dtype="bfloat16")` sobre oMLX 0.8.6rc1, usando calibración de sensibilidad con el conjunto `code_multilingual` (128 muestras × 256 tokens) sobre un proxy affine 4-bit uniforme del mismo checkpoint BF16. El bit-width efectivo empaquetado es 3,5002 bpw (4,2704 bpw físicos incluyendo escalas, sesgos y tensores preservados en BF16), frente a 4,0017 / 4,7572 de una cuantización RTN 4-bit uniforme. La innovación técnica principal es la preservación selectiva de módulos sensibles (routers, visión, proyecciones de atención) a mayor precisión mientras se comprimen los expertos MoE a 3 bits.

## Capacidades

- Generación de texto conversacional en modo instrucción (`it`).
- Procesamiento multimodal imagen-texto a texto (pipeline `image-text-to-text`).
- Razonamiento de múltiples pasos con cadenas de herramientas (multi-step tool chains), validado en las pruebas del autor.
- Tool calling / function calling: el autor reporta 10/10 en finalización válida y JSON parseable sobre un catálogo de 40 herramientas, y 9/10 en coincidencia exacta de nombre, claves, tipos y valores.
- Generación de código ejecutable en Python y SQL (3/4 tareas superadas en las pruebas del autor).
- Tareas de instrucción en coreano con salida JSON (4/4 superadas).
- Modo de razonamiento desactivable (`enable_thinking=false` en las evaluaciones; la model card menciona etiquetas think).
- Capacidad multilingüe: el conjunto de calibración se denomina `code_multilingual` y se evalúan tareas en coreano, pero no se detalla la lista de idiomas soportados.

## Casos de uso

- Atención al cliente automatizada en Apple Silicon: el modelo puede gestionar conversaciones multi-turno con contexto largo (se han medido entradas de hasta 18.841 tokens en bucles de agente) con un TTFT de 67-74 s en frío y 0,84-0,96 s con caché de prefijo, adecuado para despliegues locales en Mac.
- Generación de código en producción: soporta tool calling con 10/10 en JSON parseable sobre 40 herramientas y 3/4 en tareas de código Python/SQL ejecutable, lo que permite integrarlo en pipelines de asistencia a desarrolladores que requieran salida estructurada.
- Agentes multi-paso con catálogo de herramientas: las cadenas de herramientas multi-paso se superaron 2/2, con un bucle de agente de 19k tokens que logra 19,84-23,30 tok/s de decodificación, viable para orquestación de agentes locales.
- Análisis de imágenes y documentos: al ser un modelo `image-text-to-text` con torre de visión preservada en BF16, puede usarse para descripción de imágenes, extracción de información de capturas o documentos escaneados en local.
- Asistente de programación con salida estructurada: la mejora de 113/500 a 500/500 en el benchmark de agrupación exacta de enteros y valores por defecto mutables en Python lo hace adecuado para tareas de refactorización y validación de código.
- Generación de avisos y textos con restricciones de longitud: en la prueba de reescritura de aviso al cliente en coreano con límite de 55 caracteres, el modelo cumplió la restricción (54/55 frente a 57/55 de RTN 4-bit), útil para plantillas con límites estrictos.
- Despliegue local en Mac con memoria limitada: con una huella pico de 9,91-11,72 GiB según la carga, cabe en un Mac mini M4 de 24 GiB de memoria unificada con margen para el sistema operativo.

## Benchmarks y rendimiento

Evaluaciones en Apple M4 Mac mini con 24 GiB de memoria unificada, oMLX 0.8.6rc1, `temperature=0`, `enable_thinking=false`, con offloading de expertos MoE (`resident_fraction=0.5` = 64/128 expertos residentes; `0.625` = 80/128).

### Calidad

| Tarea | RTN 4-bit (0.5) | oQ3.5 (0.5) | oQ3.5 (0.625) |
|---|---:|---:|---:|
| Instrucciones en coreano y JSON (límite 384) | 3/4 | 4/4 | 4/4 |
| Código Python/SQL ejecutable (límite 620, 506-614 fixtures) | 2/4 | 3/4 | 3/4 |
| Catálogo de 40 herramientas: finalización válida y JSON parseable | 10/10 | 10/10 | 10/10 |
| Catálogo de 40 herramientas: nombre, claves, tipos y valores exactos | 9/10 | 9/10 | 9/10 |
| Respuestas directas sin herramienta | 3/3 | 3/3 | 3/3 |
| Cadenas de herramientas multi-paso | 2/2 | 2/2 | 2/2 |

- Benchmark de valores por defecto mutables y agrupación exacta de enteros en Python (500 fixtures): RTN 4-bit 113/500, oQ3.5 500/500.
- Reescritura de aviso al cliente en coreano con límite de 55 caracteres: oQ3.5 cumplió (54/55) frente a RTN 4-bit (57/55).
- Tarea de consulta SQLite de una sola sentencia: fallida tanto en RTN 4-bit como en oQ3.5 con `enable_thinking=false`.

### Velocidad y memoria

Cada celda de velocidad reporta TTFT (segundos) / throughput de decodificación (tok/s) en ejecuciones aisladas de una sola petición.

| Carga | RTN 4-bit (0.5) | oQ3.5 (0.5) | oQ3.5 (0.625) |
|---|---:|---:|---:|
| Explicación en coreano (160 out) | 0,90 s / 28,29 tok/s | 0,85 s / 28,30 tok/s | 0,87 s / 29,72 tok/s |
| Itinerario de viaje (400 out) | 0,87 s / 35,83 tok/s | 0,73 s / 32,57 tok/s | 0,64 s / 34,01 tok/s |
| Explicación de código (1.387 in / 160 out) | 5,97 s / 29,27 tok/s | 5,33 s / 27,91 tok/s | 5,06 s / 30,83 tok/s |
| Bucle de herramientas de 9k — en frío (8.871 in) | 33,48 s / 22,20 tok/s | 31,86 s / 21,83 tok/s | 29,62 s / 25,00 tok/s |
| Bucle de herramientas de 9k — 6 seguimientos (caché) | 0,85 s / 23,01 tok/s | 0,82 s / 22,50 tok/s | 0,74 s / 23,42 tok/s |
| Bucle de agente de 19k — en frío (18.841 in) | 74,49 s / 19,67 tok/s | 71,07 s / 19,84 tok/s | 67,25 s / 23,30 tok/s |
| Bucle de agente de 19k — 5 seguimientos (caché) | 1,02 s / 22,66 tok/s | 0,96 s / 21,88 tok/s | 0,84 s / 22,52 tok/s |
| Prosa larga de 19k (~400 out) | 0,98 s / 23,23 tok/s | 0,91 s / 22,35 tok/s | 0,84 s / 22,81 tok/s |

### Huella de memoria física

Muestreada cada 0,1 s, con 0,000 s de presión de memoria en macOS en todas las ejecuciones.

| Suite | RTN 4-bit (0.5) pico / reposo | oQ3.5 (0.5) pico / reposo | oQ3.5 (0.625) pico / reposo |
|---|---:|---:|---:|
| Cortas y código | 10,47 / 9,01 GiB | 9,91 / 8,40 GiB | 11,22 / 9,71 GiB |
| Bucle de herramientas de 9k | 10,84 / 9,01 GiB | 10,43 / 8,41 GiB | 11,80 / 9,71 GiB |
| Bucle de agente de 19k | 10,85 / 9,01 GiB | 10,34 / 8,40 GiB | 11,72 / 9,71 GiB |

### Envolvente de contexto largo en M4 de 24 GiB (oQ3.5, resident_fraction=0.5)

| Tokens de entrada | Prefijo en caché | TTFT | Decodificación | Huella pico / reposo | RAM libre mínima | Presión macOS | Aviso suave de oMLX |
|---:|---:|---:|---:|---:|---:|---|---|
| 32.768 | 0 (en frío) | 137,33 s | 19,52 tok/s | 11,72 / 8,43 GiB | 35% | Normal (0 s) | Ninguno |

## Requisitos de hardware

- VRAM / memoria unificada estimada: 12,83 GiB de pesos en disco; huella pico medida de 9,91 a 11,72 GiB en Apple M4 de 24 GiB con `resident_fraction=0.5` y offloading de expertos MoE.
- GPU recomendadas: Apple Silicon (M4 Mac mini de 24 GiB validado por el autor); no hay datos de despliegue en GPU NVIDIA o AMD en la información disponible.
- Cabe en GPU de consumo: sí, en Apple Silicon con al menos 16 GiB de memoria unificada según la huella medida; no hay datos para GPUs de consumo NVIDIA/AMD.
- Opciones de despliegue: oMLX 0.8.6rc1 (librería `mlx`), con soporte de caché de prefijo en SSD paginada de 6 GB, guarda de memoria de 15 GB y offloading de expertos MoE configurable (`resident_fraction` 0.5 o 0.625). No se mencionan vLLM, llama.cpp, Ollama ni TGI para este formato.
- Latencia y throughput estimados: TTFT de 0,64-0,90 s en cargas cortas y de 67-74 s en entradas de ~19k tokens en frío; decodificación de 19,5-35,8 tok/s según la carga. Con caché de prefijo, el TTFT baja a 0,74-1,02 s en seguimientos.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `gihyeon2/gemma-4-26b-a4b-it-heretic-oQ3.5` | 26B totales / 4B activos (sin verificar) | No disponible (medido hasta 32.768 tokens) | Calidad superior a RTN 4-bit en código y JSON; 19,5-35,8 tok/s en M4 | Apache 2.0 | Hugging Face, formato MLX |
| `google/gemma-4-26B-A4B-it` (base) | 26B totales / 4B activos (según nombre) | No disponible | No disponible en la información proporcionada | Apache 2.0 | Hugging Face |
| `ynaru1203/gemma-4-26b-a4b-it-heretic` (derivado Heretic) | 26B totales / 4B activos (según nombre) | No disponible | No disponible en la información proporcionada | Apache 2.0 | Hugging Face |
| Cuantización RTN 4-bit uniforme del mismo checkpoint | 26B totales / 4B activos | No disponible | Inferior en código (2/4 frente a 3/4) y en Python (113/500 frente a 500/500); 14,29 GiB | Apache 2.0 | Conversión de referencia del autor |

## Limitaciones y advertencias

- El recuento de parámetros no está verificado; el tamaño de pesos y la VRAM no deben inferirse del nombre del modelo.
- La tarea de consulta SQLite de una sola sentencia falló tanto en RTN 4-bit como en oQ3.5 con `enable_thinking=false`; puede requerir activar el modo de razonamiento.
- La modificación Heretic del modelo base no está documentada en la información disponible; se desconoce su efecto sobre sesgos, seguridad o alineación.
- No se dispone de lista de idiomas soportados ni de evaluaciones multilingües más allá de las tareas en coreano reportadas por el autor.
- La licencia Apache 2.0 se hereda del modelo base de Google y del derivado Heretic; conviene verificar las condiciones de uso del modelo base original antes de uso comercial.
- El despliegue está orientado exclusivamente a Apple Silicon mediante MLX; no hay soporte documentado para CUDA, ROCm ni otros backends.
- El TTFT en frío para entradas de ~19k-32k tokens es alto (67-137 s), lo que limita la interactividad en contextos largos sin caché de prefijo.
- El modelo cuantizado a 3,5 bits efectivos puede degradar tareas no evaluadas por el autor; las métricas de calidad se limitan a un conjunto reducido de pruebas.
- Los benchmarks se realizaron con `temperature=0` y `enable_thinking=false`; el comportamiento con muestreo y modo de razonamiento activado no está documentado.

## Enlaces

- Hugging Face: https://huggingface.co/gihyeon2/gemma-4-26b-a4b-it-heretic-oQ3.5
- Modelo base Heretic: https://huggingface.co/ynaru1203/gemma-4-26b-a4b-it-heretic
- Modelo base original: https://huggingface.co/google/gemma-4-26B-A4B-it
