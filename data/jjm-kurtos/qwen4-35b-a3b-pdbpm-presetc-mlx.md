# jjm-kurtos/Qwen4-35B-A3B-PDBPM-PresetC-MLX

## Resumen

Qwen4-35B-A3B-PDBPM-PresetC-MLX es una cuantizacion agresiva del modelo base Qwen/Qwen4-35B-A3B, publicada por el usuario jjm-kurtos. Se trata de una conversion para Apple Silicon mediante la libreria `mlx-vlm`, que aplica una receta propietaria denominada Primal-Dual Bit-Plane Machine (PD-BPM) para comprimir un modelo BF16 de 114 GB hasta 20,36 GB en disco y unos 14,6 GB de RAM residente, con un supuesto caracter "lossless-grade".

La ficha del autor describe una arquitectura MoE con 57B parametros totales, atencion Gated DeltaNet, QSA Attention, Hyper-Connections con `hc=4`, expertos compartidos y una tabla N-gram PLE de 20,48B parametros almacenada mediante flash-mmap sin duplicacion. La cuantizacion combina precisiones mixtas (6-bit para el plano de control, 2-bit/3-bit para expertos enrutados, 2-bit para la tabla PLE) y conserva la torre de vision en BF16.

El modelo es relevante para desarrolladores que quieran ejecutar un MoE de gran tamano en equipos Apple Silicon con memoria unificada limitada, a costa de una cuantizacion extrema de 2 bits y de una receta de transformaciones (SmoothQuant, rotacion Walsh-Hadamard, polish KL) cuyos resultados el autor reporta como verificados en WikiText-2 y recuperacion de passkey. El repositorio tiene 0 descargas y 0 likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (qwen4_moe) con Gated DeltaNet, QSA Attention, Hyper-Connections `hc=4`, expertos compartidos y tabla N-gram PLE; torre de vision en BF16 |
| Parametros totales | 57B segun la model card; el recuento de parametros del repo no esta verificado |
| Parametros activos | A3B (aproximadamente 3B activos, segun el identificador del modelo) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Mixta: 6-bit g64 (plano de control), 8-bit (routers MoE), 2-bit g128 gate/up y 3-bit g64 down en expertos enrutados, 2-bit g128 en tabla PLE, BF16 en vision tower |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (libreria mlx-vlm); almacenamiento flash-mmap `ple_storage` con `ple-store.json` |

## Arquitectura y entrenamiento

El modelo base Qwen/Qwen4-35B-A3B es un transformer de mezcla de expertos (MoE) con 57B parametros totales y aproximadamente 3B activos, que incorpora Gated DeltaNet, QSA Attention, Hyper-Connections con `hc=4` y expertos compartidos. La model card de esta conversion anade una tabla N-gram PLE de 20,48B parametros (160M filas x 128 dimensiones) almacenada en disco y mapeada en memoria mediante flash-mmap con una cache LRU de 131K filas, lo que evita duplicar la tabla en RAM.

El proceso de cuantizacion aplica transformaciones offline algebraicamente plegadas en los pesos, sin coste adicional en tiempo de ejecucion: Per-Head SmoothQuant y rotacion Walsh-Hadamard `H_128 D` sobre la tabla PLE (el autor reporta +3,27 dB de SNR a 2 bits), SmoothQuant sobre la proyeccion `V` de QSA y sobre expertos enrutados y compartidos. Tras la cuantizacion se ejecutan 100 pasos (410K tokens, sin weight decay) de un polish Top-K KL descrito como "cancellation-free" (Barron Sec. 3 Eq. 9) que se pliega de nuevo en los tensores MLX exportados. No se detalla el dataset de calibracion ni el proceso de entrenamiento del modelo base.

## Capacidades

- Generacion de texto y razonamiento en el modelo base Qwen4-35B-A3B (capacidades heredadas, no verificadas de forma independiente en esta conversion).
- Procesamiento multimodal de vision: la torre de vision se conserva en BF16 para uso offline, segun la model card.
- Recuperacion de informacion en contexto largo: el autor reporta 3/3 en una prueba de passkey con 1.1K tokens.
- Ejecucion nativa en Apple Silicon mediante `mlx-vlm`, con servidor HTTP (`mlx_vlm.server`) y streaming flash-mmap de la tabla PLE.
- Integracion con "Praesidium Lite", interfaz local con vault SQLite FTS5 y PWA para Safari en iPhone, segun el autor.
- Soporte de tool calling, function calling y agentes: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible.

## Casos de uso

- Inferencia local en Mac con memoria unificada limitada: el modelo ocupa 20,36 GB en disco y unos 14,6 GB de RAM residente, lo que permite ejecutar un MoE de 57B parametros en equipos Apple Silicon de gama alta sin GPU dedicada.
- Despliegue de un asistente multimodal offline: la torre de vision en BF16 permite procesar imagenes localmente sin enviar datos a servicios externos, adecuado para entornos con requisitos de privacidad.
- Prototipado de aplicaciones con contexto largo: la prueba de passkey a 1.1K tokens sugiere capacidad de recuperacion de informacion en contextos moderados, util para resumen de documentos y busqueda semantica local.
- Servidor local de API compatible con OpenAI: mediante `python -m mlx_vlm.server` se expone un endpoint HTTP en `127.0.0.1:8080` que puede consumirse desde aplicaciones locales.
- Integracion en flujos de trabajo con vault SQLite FTS5: el autor proporciona "Praesidium Lite" con busqueda full-text y PWA para acceso desde iPhone en red local, orientado a notas y conocimiento personal.
- Evaluacion de tecnicas de cuantizacion extrema: el modelo sirve como banco de pruebas para estudiar el impacto de 2-bit g128 con rotaciones Walsh-Hadamard y polish KL en modelos MoE.
- Experimentacion en investigacion sobre compresion de modelos: la receta PD-BPM y los resultados reportados en WikiText-2 (PPL 6,8795 frente a 7,1413 en BF16) permiten reproducir y comparar metodologias de cuantizacion.

## Benchmarks y rendimiento

| Checkpoint | Unseen WT2 PPL | Passkey (1.1K tok) |
|---|---|---|
| Native BF16 (114,00 GB) | 7,1413 | 3 / 3 |
| Preset C (20,36 GB / ~14,6 GB RAM) | 6,8795 (-0,2618 vs BF16) | 3 / 3 |

Los datos proceden de la model card del autor. No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks estandar en la informacion disponible. La PPL inferior del checkpoint cuantizado frente al BF16 debe interpretarse con cautela, ya que el autor no detalla la metodologia de evaluacion ni el conjunto exacto de calibracion.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: aproximadamente 14,6 GB de RAM residente segun el autor (20,36 GB en disco), gracias al flash-mmap de la tabla PLE.
- GPU recomendadas: Apple Silicon con memoria unificada; el autor no especifica modelos concretos (M1/M2/M3/M4 Pro/Max/Ultra).
- Cabe en consumer GPU: si, en equipos Apple Silicon con al menos 16 GB de memoria unificada; no es compatible de forma nativa con GPUs NVIDIA/AMD al usar `mlx-vlm`.
- Opciones de despliegue: `mlx-vlm` (servidor HTTP integrado), "Praesidium Lite" con `start.sh`; no disponible para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-PDBPM-PresetC-MLX | 57B totales / ~3B activos (segun model card) | no disponible | WT2 PPL 6,8795; Passkey 3/3 | no disponible | Hugging Face (0 descargas) |
| Qwen/Qwen4-35B-A3B (BF16) | 57B totales / ~3B activos | no disponible | WT2 PPL 7,1413; Passkey 3/3 | no disponible | Hugging Face |
| Alternativas de la misma categoria | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de informacion sobre otros modelos comparables en la documentacion proporcionada.

## Limitaciones y advertencias

- Cuantizacion extrema de 2 bits en expertos enrutados y tabla PLE: aunque el autor reporta PPL inferior al BF16 en WikiText-2, la degradacion en tareas de razonamiento, codigo o matematicas no ha sido evaluada en la informacion disponible.
- Resultados de benchmarks limitados a WikiText-2 y una prueba de passkey de 1.1K tokens; no hay evaluaciones en MMLU, HumanEval, GSM8K ni tareas multilingues.
- Licencia no disponible: no puede confirmarse si el uso comercial esta permitido; debe verificarse la licencia del modelo base Qwen/Qwen4-35B-A3B antes de cualquier despliegue en produccion.
- Dependencia de Apple Silicon y `mlx-vlm`: no es portable a GPUs NVIDIA, AMD ni a stacks como vLLM, llama.cpp, Ollama o TGI.
- Repositorio con 0 descargas y 0 likes: no hay evidencia de uso en produccion ni de validacion independiente por la comunidad.
- Las transformaciones (SmoothQuant, rotacion Walsh-Hadamard, polish KL) y el formato `ple_storage` son especificos del autor; su reproducibilidad y compatibilidad con futuras versiones de `mlx-vlm` no estan garantizadas.
- Riesgo de alucinacion y sesgos: no disponible en la informacion proporcionada; son heredados del modelo base y no se han caracterizado en esta conversion.
- Idiomas soportados: no disponible; no puede confirmarse el rendimiento en castellano ni en otros idiomas.
- Longitud de contexto: no disponible; la unica referencia es la prueba de passkey a 1.1K tokens, insuficiente para caracterizar ventanas largas.

## Enlaces

- Hugging Face: https://huggingface.co/jjm-kurtos/Qwen4-35B-A3B-PDBPM-PresetC-MLX
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Libreria `mlx-vlm`: https://github.com/Blaizzy/mlx-vlm (referencia de la libreria citada en la model card)
- Repositorio "Praesidium Lite" y script `start.sh`: no disponible como enlace en la informacion proporcionada
- Paper de Barron Sec. 3 Eq. 9 (referencia citada por el autor): no disponible como enlace en la informacion proporcionada
