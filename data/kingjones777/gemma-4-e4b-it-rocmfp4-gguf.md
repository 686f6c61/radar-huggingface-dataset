# kingjones777/Gemma-4-E4B-it-ROCmFP4-GGUF

## Resumen

Gemma-4-E4B-it-ROCmFP4-GGUF es una cuantización comunitaria del modelo multimodal `google/gemma-4-E4B-it`, publicada por el usuario kingjones777. Se trata de cuatro variantes GGUF cuantizadas con formatos nativos de AMD (ROCmFP4 y ROCmFPX) que no existen en el llama.cpp principal, pensadas específicamente para hardware AMD Strix Halo (gfx1151, Ryzen AI MAX+ 395 con 128 GB de memoria unificada). El repositorio ocupa 29,5 GB e incluye también el proyector de visión `mmproj-BF16.gguf` (0,99 GB), necesario para entrada de imagen.

El modelo base es un Gemma 4 de la variante E4B, con arquitectura MatFormer (per-layer embeddings, PLE) y unos 7.518.069.290 parámetros según los metadatos del Hub (el "E4B" hace referencia a los parámetros efectivos activos, mientras que los pesos completos son mayores). No está entrenado desde cero por el autor: es una cuantización construida a partir del GGUF BF16 del Hub, sin reconversión desde safetensors. Las cuatro variantes ofrecen distintos equilibrios entre tamaño y fidelidad: desde 4-bit mixto (5,17 GB) hasta 8-bit (7,96 GB).

Su relevancia radica en ser la primera cuantización ROCmFP4/ROCmFPX publicada para este modelo, validada en hardware real tanto en texto como en visión, con tasas de decodificación medidas (hasta 56,15 tokens/s en la variante 4-bit). Es relevante para usuarios de GPUs AMD que quieran ejecutar un modelo multimodal Gemma 4 localmente con un formato FP4 nativo de la plataforma.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MatFormer con per-layer embeddings (PLE); multimodal (texto + imagen) |
| Parametros totales | 7.518.069.290 (metadatos del Hub) |
| Parametros activos | no disponible (E4B indica parámetros efectivos, sin desglose publicado) |
| Longitud de contexto | no disponible (en las pruebas se usó `-c 4096`) |
| Tipos de cuantizacion | ROCmFP4 (4,5 bits/peso, dos escalas por cada 32 pesos), ROCmFPX 6-bit (6,5 bits), ROCmFPX 8-bit (8,25 bits), Q6_K (6,56 bits), Q8_0 (8,5 bits); mezclas de 4/6 y 6/8 bits |
| Idiomas soportados | no disponible |
| Licencia | gemma (Gemma Terms of Use) |
| Formato de pesos | GGUF (4 archivos) + `mmproj-BF16.gguf` para visión |

Detalle de las cuatro variantes incluidas en el repositorio:

| Archivo | Cuantizacion | BPW medio | Tamaño | Ftype |
|---|---|---:|---:|---|
| `gemma-4-E4B-it-Q4_0_ROCMFP4_COHERENT.gguf` | mixta 4/6-bit | 5,5 | 5,17 GB (4,83 GiB) | 102 |
| `gemma-4-E4B-it-Q6_0_ROCMFPX_AGENT.gguf` | mixta 6/8-bit | 7,93 | 7,46 GB (6,96 GiB) | 114 |
| `gemma-4-E4B-it-Q8_0_ROCMFPX.gguf` | 8-bit | 8,4 | 7,89 GB (7,36 GiB) | 111 |
| `gemma-4-E4B-it-Q8_0_ROCMFPX_AGENT.gguf` | 8-bit | 8,47 | 7,96 GB (7,43 GiB) | 115 |

## Arquitectura y entrenamiento

El modelo base emplea una arquitectura MatFormer con per-layer embeddings (PLE), lo que significa que una parte importante de los parámetros reside en tensores `per_layer_token_embd` y relacionados que no se cuantizan tan agresivamente como las capas de atención y feed-forward. Normas y escalas se mantienen en FP32 en todas las variantes. Cada archivo contiene 720 tensores, y el tensor `per_layer_model_proj.weight` permanece en BF16 en las cuatro builds.

Los formatos ROCmFP4 y ROCmFPX son tipos de tensor nativos de AMD que el llama.cpp principal no soporta; proceden del fork ROCmFPX de llama.cpp. El autor no publica detalles sobre el entrenamiento del modelo base (número de tokens, composición del dataset, uso de RLHF/DPO), ya que este repositorio es únicamente una cuantización del modelo de Google.

Como consecuencia de la arquitectura PLE, el 4-bit no alcanza los ~4,5 BPW nominales sino 5,76 BPW efectivos, y solo es 1,53 veces más pequeño que el 8-bit (frente a ~1,8 veces en un modelo denso convencional). Tampoco aplica la comprobación habitual de ancho de banda (tokens/s × GB del archivo frente al pico de memoria) porque no todos los bytes se leen por token. El autor indica que la decodificación especulativa (MTP) no debe usarse aunque el draft head se inicialice correctamente, porque el servidor aborta.

## Capacidades

- Generación de texto conversacional en modo instrucciones (`-it`).
- Entrada de imagen (pipeline `image-text-to-text`): requiere `mmproj-BF16.gguf` y, según el autor, `-fa off` para entrada de imagen.
- Razonamiento aritmético y de conocimiento básico validado en pruebas: `17×23=391`, preguntas sobre Tokyo y el valor `366`.
- Capacidad multimodal de reconocimiento de posiciones y colores en imágenes (probado con una imagen de cuatro cuadrantes de colores).
- Orientado a agentes en las variantes `*_AGENT` (nombre de archivo y tags), aunque no se detallan capacidades específicas de tool calling en la información disponible.
- Soporte multilingüe: no disponible en la información proporcionada.
- Modo de pensamiento (thinking) y etiquetas think: no mencionado en la información disponible.

## Casos de uso

- Inferencia local multimodal en PC con APU AMD Strix Halo: la variante 4-bit (5,17 GB) permite ejecutar Gemma 4 E4B con visión en un Ryzen AI MAX+ 395 con memoria unificada, a 56,15 tokens/s de decodificación medidos, sin necesitar GPU dedicada.
- Asistentes con entrada de imagen en escritorio: el par GGUF + `mmproj-BF16.gguf` permite desplegar un endpoint `image-text-to-text` local para tareas de análisis de capturas o documentos fotografiados, usando la variante 8-bit (7,96 GB) cuando se prioriza fidelidad.
- Prototipado de pipelines de agentes en hardware AMD: las variantes `AGENT` (6-bit mixto y 8-bit) están pensadas para cargas orientadas a agentes, con rendimiento medido de 37–39 tokens/s y verificación de correctitud en todas las builds.
- Investigación sobre cuantización FP4 nativa en ROCm: comparar ROCmFP4 (4,5 bits/peso con dos escalas por 32 pesos) frente a Q8_0 en un modelo PLE real, usando los datos de precisión y las tasa medidas publicadas.
- Pruebas de benchmarking y reproducibilidad en gfx1151: el autor publica configuración exacta (`-ngl 999 -c 4096 -fa on -fit off`), mediana de 3 ejecuciones y dispersiones (1,001×–1,198×), lo que permite replicar las mediciones.
- Evaluación de cuantizaciones sobre arquitecturas MatFormer/PLE: útil para estudiar cómo el reparto de bits entre embeddings por capa, atención y feed-forward afecta al tamaño efectivo y al rendimiento, dado que el 4-bit solo reduce 1,53× frente al 8-bit.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible (no hay MMLU, HumanEval, GSM8K ni similares). Los únicos datos de rendimiento son pruebas propias del autor en AMD Ryzen AI MAX+ 395 (gfx1151), con `-ngl 999 -c 4096 -fa on -fit off`, decodificación de 300 tokens, calentamiento descartado y mediana de 3 (5 muestras crudas):

| Cuantizacion | Correctitud (3/3) | Vision | Decodificacion mediana | Dispersión |
|---|---|---|---:|---:|
| 102 (ROCmFP4 4-bit mixto) | `17×23=391` · Tokyo · `366` | Nombra los 4 colores de los cuadrantes | 56,15 t/s | 1,198× (una muestra atípica de 47,21; resto ~56) |
| 114 (ROCmFPX 6-bit mixto) | `17×23=391` · Tokyo · `366` | Correcta | 39,04 t/s | 1,008× |
| 111 (ROCmFPX 8-bit) | `17×23=391` · Tokyo · `366` | Correcta | 37,62 t/s | 1,001× |
| 115 (ROCmFPX 8-bit AGENT) | `17×23=391` · Tokyo · `366` | Correcta | 37,26 t/s | 1,001× |

El autor recomienda la variante 4-bit (102): es la más pequeña y la más rápida, y superó las mismas pruebas de correctitud y visión que las de 8 bits.

## Requisitos de hardware

- VRAM/memoria: entre 5,17 GB (4-bit) y 7,96 GB (8-bit) para los pesos, más 0,99 GB del proyector de visión `mmproj-BF16.gguf` cuando se usa imagen. Las mediciones se hicieron en un Ryzen AI MAX+ 395 con 128 GB de memoria unificada.
- Requisito de software obligatorio: build de llama.cpp con soporte ROCmFPX (fork de charlie12345). Los archivos **no** cargan en llama.cpp estándar, Ollama ni LM Studio, porque los tipos `Q4_0_ROCMFP4_*` y `Q*_0_ROCMFPX*` no son de la rama principal.
- GPU objetivo: AMD Strix Halo (gfx1151). No se publican datos para A100, H100 ni RTX 4090; no disponible.
- Despliegue: llama.cpp con ROCmFPX (y el servidor incluido en ese fork, que el autor usa para las pruebas). Ollama, vLLM y TGI no son compatibles con estos tipos de tensor según la información disponible.
- Rendimiento medido: 56,15 tokens/s (4-bit), 39,04 tokens/s (6-bit mixto), 37,62 y 37,26 tokens/s (8-bit). Con entrada de imagen se recomienda `-fa off`.
- Advertencia: no usar decodificación especulativa (MTP); el draft head se inicializa pero el servidor aborta.

## Comparativa con modelos similares

| Modelo | Parametros totales | Contexto | Licencia | Disponibilidad | Formatos |
|---|---|---|---|---|---|
| Gemma-4-E4B-it-ROCmFP4-GGUF (este) | 7.518.069.290 | no disponible | gemma | Hub (cuantización comunitaria) | GGUF ROCmFP4/ROCmFPX |
| `google/gemma-4-E4B-it` (base oficial) | 7.518.069.290 | no disponible | gemma | Hub oficial | BF16 (safetensors/GGUF) |
| Otras cuantizaciones GGUF de Gemma 4 E4B | 7.518.069.290 | no disponible | gemma | Hub (comunitarias) | GGUF Q4_0, Q6_K, Q8_0, etc. |

El modelo base oficial y las cuantizaciones estándar de GGUF funcionan en llama.cpp, Ollama y LM Studio; este repositorio solo es ejecutable en el fork ROCmFPX sobre AMD. En cambio, aporta los formatos FP4/FP8 nativos de AMD y las mediciones específicas en Strix Halo, que las variantes convencionales no ofrecen. No hay alternativas de otro fabricante incluidas en la información proporcionada.

## Limitaciones y advertencias

- Compatibilidad: no carga en llama.cpp estándar, Ollama ni LM Studio. Requiere el fork ROCmFPX; sin él son archivos inservibles.
- Hardware objetivo restringido: las mediciones y el formato están orientados a AMD Strix Halo (gfx1151); no hay datos de rendimiento en otras GPU.
- Decodificación especulativa (MTP) rota en la práctica: el servidor aborta pese a inicializar el draft head.
- Visión: requiere `mmproj-BF16.gguf` y se recomienda `-fa off` para entrada de imagen.
- El tamaño del 4-bit no cumple la proporción habitual (5,76 BPW en vez de ~4,5; solo 1,53× menor que el 8-bit) por la arquitectura PLE; la comprobación de ancho de banda (tokens/s × GB) no es válida para este modelo.
- La etiqueta de cuantización del Hub puede mostrar un número distinto del real porque Hugging Face no reconoce los tipos ROCmFP4/ROCmFPX.
- Una muestra de las mediciones 4-bit es atípica (47,21 frente a ~56 t/s); la mediana publicada lo mitiga, pero el rendimiento no es perfectamente estable.
- Licencia "gemma": hay que revisar los términos de Google (Gemma Terms of Use) para uso comercial y redistribución; la cuantización no amplía los permisos del modelo base.
- Idiomas soportados no disponibles: no se puede garantizar el comportamiento multilingüe sin promoción específica.
- Riesgo de alucinación: inherente al modelo base; no hay evaluaciones publicadas en este repositorio.
- El repositorio incluye archivos no relacionados con los pesos (29,5 GB totales frente a los 5–8 GB por GGUF), lo que implica descargas grandes si no se seleccionan archivos individuales.

## Enlaces

- Hugging Face: https://huggingface.co/kingjones777/Gemma-4-E4B-it-ROCmFP4-GGUF
- Modelo base: https://huggingface.co/google/gemma-4-E4B-it
- Fork ROCmFPX de llama.cpp: https://github.com/charlie12345/ROCmFPX
