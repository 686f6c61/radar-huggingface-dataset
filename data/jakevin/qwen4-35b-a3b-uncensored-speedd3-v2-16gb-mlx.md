# Jakevin/Qwen4-35B-A3B-uncensored-SpeedD3-v2-16GB-MLX

## Resumen

Qwen4-35B-A3B-uncensored-SpeedD3-v2-16GB-MLX es una adaptacion comunitaria del modelo Qwen4-35B-A3B en su variante sin censura (abliterated), publicada por el usuario Jakevin y optimizada para ejecutarse en Apple Silicon con menos de 16 GB de RAM unificada. El modelo conserva la arquitectura MoE del original (35B parametros totales, 3B activos) y anade un conjunto de tecnicas de compresion y aceleracion propietarias: cuantizacion mixta 4/3/2 bits con rotacion Walsh-Hadamard, decodificacion especulativa mediante una cabeza Multi-Token Prediction (MTP) nativa cuantizada a 3 bits, y streaming desde SSD de la tabla PLE en BF16 para no consumir RAM.

La relevancia de esta ficha radica en que documenta un caso extremo de optimizacion para hardware de consumo: un MoE de 35B comprimido a 15,85 GB de payload con calidad medida frente a su propio profesor (PPL 7,58 en WikiText-2, 85% en MC-400 combinado). No obstante, el repositorio depende de scripts propios y de un directorio externo de shards BF16 de aproximadamente 41 GB, por lo que no es un modelo plug-and-play con `mlx_lm.load()`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE transformer (Qwen4-35B-A3B) con MTP nativa de 1 capa |
| Parametros totales | 35B (segun nomenclatura del modelo base) |
| Parametros activos | 3B (segun nomenclatura del modelo base) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Mixta 4/3/2 bits con Block-128 Walsh-Hadamard; MTP a 3 bits; PLE en BF16 via streaming SSD |
| Idiomas soportados | no disponibles (el autor menciona bloqueo de chino tradicional con `--tw-lock`) |
| Licencia | no disponible |
| Formato de pesos | safetensors (MLX), con `mtp_3bit.safetensors` y `abliteration_gate_bf16.safetensors` |

## Arquitectura y entrenamiento

El modelo parte de Qwen4-35B-A3B, un transformer de mezcla de expertos con capas de atencion y mecanismos GDN (gated delta network, segun se deduce de las referencias a `gated_delta_update` en el script). Sobre esa base, el autor aplica tres capas de optimizacion: (P0) streaming de la tabla PLE BF16 desde SSD con `os.pread(..., F_NOCACHE)` para restaurar precision exacta sin ocupar RAM; (P1) una cabeza MTP de 1 capa cuantizada a 3 bits (384,44 MB) para decodificacion especulativa con verificacion greedy sin perdida; y (P2) cuantizacion mixta de expertos enrutados (capas 0-3 y 36-39 a 4 bits, 4-9 y 30-35 a 3 bits, 10-29 a 2 bits con rotacion Hadamard de bloque 128) compensada mediante destilacion KL proximal Top-64 sobre envoltorios densos LoRA congelados de 26,64 MB (rango 10).

No se dispone de informacion sobre el dataset de entrenamiento original, el numero de tokens ni si hubo RLHF o DPO. El proceso de "abliteration" (eliminacion de rechazos) se implementa mediante una puerta residual multi-stream de 336,5 KB con compuerta en la capa 19, y el autor reporta una tasa de rechazo del 9,38% (3/32) en prompts daninos reservados, frente al 0% del profesor P0.

## Capacidades

- Generacion de texto y razonamiento en ingles principalmente, con soporte de bloqueo de chino tradicional (`--tw-lock`, 27.835 tokens simplificados enmascarados).
- Resolucion de preguntas de opcion multiple mediante el "3-Gear Adaptive Solver" (`--auto-gear`): ruta directa, CoT corto y modo de razonamiento profundo con etiquetas think.
- Decodificacion especulativa con MTP nativa y rollback exacto de GDN, con horizontes adaptativos K en [1..7].
- Modo sin censura (abliterated): el autor reporta 3/32 rechazos en prompts daninos, aunque no se especifican garantias ni evaluaciones de seguridad.
- No se documentan capacidades de vision, audio, tool calling ni function calling.
- No se documenta soporte multilingue mas alla del bloqueo de chino tradicional.

## Casos de uso

- Evaluacion de tecnicas de cuantizacion extrema en MoE: el repositorio incluye scripts de ablacion y benchmarks (MMLU-STEM, ARC-Challenge, MC-400) que permiten reproducir el efecto de la cuantizacion 4/3/2 bits con rotacion Hadamard y destilacion KL sobre un MoE de 35B.
- Inferencia local en Mac con 16 GB de RAM: el modelo cabe en 15,445 GB de RAM activa (15,830 GB con MTP) en un M4 Pro de 64 GB, lo que permite ejecutar un MoE de 35B en hardware de consumo con streaming de PLE desde SSD.
- Experimentacion con decodificacion especulativa: la MTP de 3 bits con rollback GDN exacto permite medir ganancias de throughput (36,41 a 50,04 tok/s con `n_max=2`) en pipelines de generacion greedy.
- Investigacion sobre alineacion y censura: la variante abliterated con puerta residual de 336,5 KB sirve para estudiar la eliminacion de rechazos y su impacto en la calidad (el autor reporta PPL 7,58 frente a 7,48 del profesor).
- Clasificacion y resolucion de preguntas tipo examen: el solver de 3 marchas eleva MMLU-570 del 78,60% al 87,02% en la variante MLX, util para prototipos de evaluacion academica.
- Generacion de texto en chino tradicional: el bloqueo `--tw-lock` con mascara booleana GPU sobre 27.835 tokens permite generar texto en chino tradicional sin fuga de simplificado, segun el autor.

## Benchmarks y rendimiento

Resultados reportados por el autor en Apple M4 Pro (64 GB):

| Metrica | PTQ compacto (pre-destilacion) | Profesor P0 (20,65 GB) | Speed-D3 v2 Full Stack |
|---|---:|---:|---:|
| Payload en disco | 15,85 GB | 20,65 GB | 15,85 GB |
| RAM activa MLX | 15,417 GB | 20,652 GB | 15,445 GB (15,830 GB con MTP) |
| WikiText-2 (20c) PPL | 8,7301 | 7,4769 | 7,5803 |
| KL vs profesor P0 | 0,40609 | 0,00000 | 0,31788 |
| MMLU-STEM (200) | 71,5% | 70,5% | 75,0% |
| ARC-Challenge (200) | 88,0% | 95,5% | 95,0% |
| MC-400 combinado | 79,75% | 83,00% | 85,00% |

Velocidad de decodificacion especulativa (suite de 10 prompts, `max_tokens=256`):

| Configuracion | Throughput | Factor | Aceptacion | Tokens/paso |
|---|---:|---:|---:|---:|
| `n_max=0` (sin MTP) | 36,41 tok/s | 1,000x | — | — |
| `n_max=1` (MTP 3 bits) | 45,90 tok/s | 1,261x | 87,19% | 1,867 |
| `n_max=2` (MTP 3 bits) | 50,04 tok/s | 1,374x | 78,27% | 2,553 |

El autor tambien reporta MMLU-570 del 78,60% al 87,02% con `--auto-gear` en la variante MLX, y hasta 63 tok/s con MTP adaptativo (`--mtp-n 7 --mtp-margin 2.0`). No se han publicado resultados de benchmarks en la informacion disponible para comparaciones con modelos externos.

## Requisitos de hardware

- VRAM/RAM estimada: 15,445 GB de RAM activa MLX (15,830 GB con MTP); RSS del proceso 16,112 GB.
- Almacenamiento: 15,8 GB del repositorio mas aproximadamente 41 GB de shards BF16 PLE en SSD (0 GB de RAM durante inferencia).
- GPU recomendadas: Apple Silicon; el autor mide en Apple M4 Pro de 64 GB. No se documentan requisitos para GPU NVIDIA.
- No cabe en GPU de consumo convencional de 16 GB sin el streaming PLE y los scripts propios.
- Opciones de despliegue: exclusivamente el script `run_speed_d3_v2.py` incluido en el repositorio; el autor advierte explicitamente de no usar `mlx_lm.load()` por las transformadas Hadamard, el `DenseLoRAWrapper` y la MTP nativa.
- Latencia y throughput: 36,41 a 50,04 tok/s en M4 Pro segun configuracion MTP; hasta 63 tok/s con MTP adaptativo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-uncensored-SpeedD3-v2-16GB-MLX | 35B totales / 3B activos | no disponible | MMLU-STEM 75,0%, ARC 95,0%, MC-400 85,0% | no disponible | Hugging Face, 357 descargas |
| Qwen4-35B-A3B (base oficial) | 35B totales / 3B activos | no disponible | no disponible | no disponible | Hugging Face |
| Speed-D3 v2 P0 Teacher (20,65 GB) | 35B totales / 3B activos | no disponible | MMLU-STEM 70,5%, ARC 95,5%, MC-400 83,0% | no disponible | Variante del mismo autor |

No se dispone de datos de benchmarks de modelos externos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Licencia no disponible: no se puede confirmar si el uso comercial esta permitido; debe verificarse antes de cualquier despliegue en produccion.
- El modelo es abliterated (sin censura): el autor reporta 3/32 rechazos en prompts daninos, lo que implica riesgo de generar contenido danino sin filtros; no es adecuado para aplicaciones orientadas al publico sin moderacion adicional.
- No funciona con `mlx_lm.load()` estandar; requiere el script propietario `run_speed_d3_v2.py` y un directorio externo de aproximadamente 41 GB de shards BF16 PLE.
- Solo esta optimizado para Apple Silicon (MLX); no hay soporte documentado para CUDA, vLLM, llama.cpp ni Ollama.
- Riesgo de alucinacion no evaluado; los benchmarks reportados son de opcion multiple y no miden generacion abierta.
- Idiomas soportados no disponibles; el bloqueo de chino tradicional sugiere un enfoque en ingles y chino, sin garantias para otras lenguas.
- La cuantizacion 2 bits en las capas 10-29 introduce perdida de calidad (PPL 7,58 frente a 7,48 del profesor), compensada parcialmente por destilacion KL.
- El recuento de parametros no esta verificado por Hugging Face; no debe inferirse el tamano de pesos ni la VRAM a partir de el.

## Enlaces

- Hugging Face: https://huggingface.co/Jakevin/Qwen4-35B-A3B-uncensored-SpeedD3-v2-16GB-MLX
- Modelo base: https://huggingface.co/Jakevin/Qwen4-35B-A3B-uncensored-SpeedD3-Balanced-MLX
- Coleccion del autor: https://huggingface.co/collections/Jakevin/qwen4-35b-a3b-spe
- Script de ejecucion incluido en el repo: `./run_speed_d3_v2.py`
- Scripts auxiliares mencionados: `smart_solver_mlx.py`, `mtp_model.py`
