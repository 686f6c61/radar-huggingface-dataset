# barozp/Nanbeige4.3-3B-MLX-4bit

## Resumen

Nanbeige4.3-3B-MLX-4bit es una conversión cuantizada a 4 bits en formato MLX del modelo Nanbeige4.3-3B, desarrollado originalmente por Nanbeige. Esta versión concreta la publica el usuario barozp y está pensada para ejecución eficiente en hardware Apple Silicon mediante la librería MLX y mlx-lm. El modelo base es un transformer de tipo "looped" (con reutilización de capas, `num_loops=2`) orientado a generación de texto, conversación, razonamiento matemático y código, con soporte para inglés y chino.

La relevancia de esta ficha radica en que no se trata de una cuantización post-entrenamiento (PTQ) convencional, sino de un reempaquetado sin pérdida de los pesos ya cuantizados del checkpoint oficial Nanbeige4.3-3B-INT4, que fue entrenado con Quantization-Aware Distillation (QAD) más Online RL-QAT. Esto permite conservar la calidad del modelo cuantizado original en formato MLX affine, con un tamaño de repositorio de 3,2 GB y un total de 4.169.800.704 parámetros almacenados.

El resultado es un modelo de aproximadamente 3B parámetros efectivos que cabe en memoria unificada de equipos Apple con 24 GB o menos, y que además puede acelerarse con decodificación especulativa DFlash2 (un drafter de 4 bits emparejado), alcanzando hasta 2,34× de speedup en decodificación según los datos del autor. La licencia Apache 2.0 facilita su uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer "looped" (reutilización de capas, `num_loops=2`), derivado de Nanbeige4.3-3B |
| Parametros totales | 4.169.800.704 (según safetensors del repo) |
| Parametros activos | no disponible (no es MoE según la información aportada) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4-bit affine (group_size=32) en capas lineales estándar; 8-bit affine en 32 proyecciones sensibles (group_size=128) y en `embed_tokens`/`lm_head` (group_size=64); checkpoint base INT4 con QAD + Online RL-QAT |
| Idiomas soportados | en, zh |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (MLX affine), librería `mlx` |

## Arquitectura y entrenamiento

El modelo base Nanbeige4.3-3B emplea una arquitectura transformer con reutilización de capas ("looped transformer"), configurada con `num_loops=2` en el soporte nativo de mlx-lm. Esta versión MLX-4bit no reentrena el modelo: parte del checkpoint oficial Nanbeige4.3-3B-INT4, que fue producido con Quantization-Aware Distillation (QAD) y Online RL-QAT, y reempaqueta sin pérdida todas las capas lineales del transformer desde el formato `compressed-tensors` a formato MLX `affine`.

El reempaquetado es selectivo: las capas lineales estándar se convierten a 4-bit affine con `group_size=32` (equivalente exacto al INT4 asimétrico `g=32` del checkpoint original); 32 proyecciones sensibles (atención de `layers.0,1`, `layer.1.mlp.down_proj` y `q/k/v_proj` de `layers.2,3,4,6,7,8,9,11`) se mantienen en 8-bit affine con `group_size=128` (equivalente al INT8 simétrico `g=128`); y `model.embed_tokens` y `lm_head` se almacenan en 8-bit affine con `group_size=64`, lo que reduce el checkpoint en 0,89 GiB (de 3,857 a 2,965 GiB) con KLD y perplejidad ligeramente mejores que mantenerlos en BF16. No se dispone de información sobre el número de tokens de entrenamiento, composición del dataset ni detalles del proceso de RLHF/DPO del modelo base.

## Capacidades

- Generación de texto conversacional en inglés y chino.
- Razonamiento matemático (el autor incluye un ejemplo con la pregunta "Which number is bigger, 9.11 or 9.8?").
- Generación de código (Python), con benchmark específico de decodificación en carga de trabajo de programación.
- Redacción técnica ("technical prose") como carga de trabajo evaluada.
- Compatibilidad con decodificación especulativa DFlash2 mediante un drafter MLX-4bit emparejado (`barozp/Nanbeige4.3-3B-Dflash2-MLX-4bit`).
- Soporte de tool calling / function calling: no disponible en la información aportada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información aportada.
- Capacidades de visión o audio: no disponible en la información aportada.

## Casos de uso

- Asistente conversacional local en Mac: el modelo se ejecuta con mlx-lm sobre memoria unificada de Apple Silicon (probado en M5 Pro de 24 GB con pico de 3,32 GiB), lo que permite desplegar un chatbot privado sin conexión a servicios en la nube.
- Razonamiento matemático interactivo: con decodificación especulativa DFlash2 alcanza 115,39 tok/s en cargas de matemáticas (2,34× sobre la línea base de 49,36 tok/s), adecuado para tutores o asistentes de resolución de problemas con latencia baja.
- Generación de código en el editor: 86,05 tok/s con DFlash2 en carga de Python, útil para autocompletado o generación de funciones en herramientas de desarrollo locales.
- Redacción técnica y resúmenes: 66,63 tok/s en prosa técnica, apropiado para borradores de documentación o correos en inglés o chino.
- Prototipado de investigación en MLX: al ser un reempaquetado sin pérdida del checkpoint QAT, sirve como referencia para estudiar calidad de cuantización (KLD 0,086482 frente a BF16) en pipelines MLX.
- Evaluación de decodificación especulativa: el par 4-bit + drafter 4-bit DFlash2 permite medir speedups (1,31×–2,34×) y coste de memoria (+0,669 GiB) en distintos workloads sobre Apple Silicon.
- Despliegue en entornos con restricciones de memoria: el repositorio de 3,2 GB y el checkpoint de 2,965 GiB encajan en equipos con 16–24 GB de memoria unificada, habilitando inferencia local en portátiles.

## Benchmarks y rendimiento

Calidad medida en WikiText-2 test (32 × 512 = 16.352 tokens evaluados) con mlx 0.32.5 + mlx-lm en Colab A100 CUDA:

| Modelo | Tamano (GiB) | KLD vs BF16 (↓) | WikiText-2 PPL (↓) | ΔPPL vs BF16 |
|---|---:|---:|---:|---:|
| Nanbeige/Nanbeige4.3-3B (BF16 ref) | 7,767 | 0,000000 | 45,0083 | 0,0000 |
| barozp/Nanbeige4.3-3B-MLX-8bit | 4,204 | 0,024389 | 43,7290 | -1,2793 |
| niteg/Nanbeige4.3-3B-oQ8e (8,50 bpw PTQ) | 4,126 | 0,008921 | 45,0984 | +0,0901 |
| Kagandi/Nanbeige4.3-3B-oQ8 (8,50 bpw PTQ) | 4,126 | 0,013985 | 44,7958 | -0,2125 |
| **barozp/Nanbeige4.3-3B-MLX-4bit** | **2,965** | **0,086482** | **43,1866** | **-1,8217** |
| Kagandi/Nanbeige4.3-3B-oQ4 (4,80 bpw PTQ) | 2,330 | 0,299643 | 51,8823 | +6,8740 |

Velocidad medida en Apple M5 Pro, 24 GB de memoria unificada, macOS 27.2.1, oMLX 0.8.6rc1, mlx 0.32.5, emparejando el modelo con el drafter DFlash2 (`block_size=8`, `target_layer_ids=[1, 10, 22, 32, 40]`), temperatura 0,0, `max_tokens=512`:

| Workload | Decode base (tok/s) | Decode DFlash2 (tok/s) | Speedup | TTFT OFF → ON (ms) | Media tok/step |
|---|---:|---:|---:|---:|---:|
| Razonamiento matemático (512 tok) | 49,36 | 115,39 | 2,34× | 99,2 → 93,3 | 4,10 |
| Código Python (512 tok) | 50,55 | 86,05 | 1,70× | 75,0 → 69,2 | 2,94 |
| Prosa técnica (512 tok) | 50,96 | 66,63 | 1,31× | 89,5 → 82,3 | 2,24 |
| Agregado (1.536 tok) | 50,28 | 85,00 | 1,69× | 87,9 → 81,6 | 2,91 |

Memoria pico Metal: 3,320 GiB con DFlash2 desactivado y 3,989 GiB activado (el drafter de 4 bits añade 0,669 GiB). No se midieron velocidades en Mac para el par de 8 bits.

## Requisitos de hardware

- VRAM/memoria estimada: el checkpoint ocupa 2,965 GiB; el pico de memoria Metal medido es de 3,320 GiB sin drafter y 3,989 GiB con DFlash2.
- GPU recomendadas: Apple Silicon con memoria unificada (probado en M5 Pro de 24 GB); para la evaluación de calidad en CUDA se usó una A100 en Colab, aunque el objetivo del formato MLX es Apple Silicon.
- Cabe en GPU de consumo: sí, en equipos Apple Silicon con 16–24 GB de memoria unificada; no está pensado para GPUs NVIDIA de consumo por el formato MLX.
- Opciones de despliegue: `mlx-lm` (requiere soporte nativo del transformer looped `nanbeige`, `num_loops=2`), oMLX 0.8.6rc1 con soporte DFlash2; no se indica compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: TTFT entre 69 y 99 ms según workload; decodificación de 50,28 tok/s en línea base y 85,00 tok/s con DFlash2 en el agregado de 1.536 tokens.

## Comparativa con modelos similares

| Modelo | Tamano (GiB) | Cuantización | KLD vs BF16 | WikiText-2 PPL | Licencia | Disponibilidad |
|---|---:|---|---:|---:|---|---|
| barozp/Nanbeige4.3-3B-MLX-4bit | 2,965 | 4-bit/8-bit affine QAT repack | 0,086482 | 43,1866 | apache-2.0 | Hugging Face (MLX) |
| Kagandi/Nanbeige4.3-3B-oQ4 | 2,330 | 4,80 bpw PTQ | 0,299643 | 51,8823 | no disponible | Hugging Face |
| barozp/Nanbeige4.3-3B-MLX-8bit | 4,204 | 8-bit QAT repack | 0,024389 | 43,7290 | apache-2.0 | Hugging Face (MLX) |
| niteg/Nanbeige4.3-3B-oQ8e | 4,126 | 8,50 bpw PTQ | 0,008921 | 45,0984 | no disponible | Hugging Face |
| Nanbeige/Nanbeige4.3-3B (BF16) | 7,767 | BF16 | 0,000000 | 45,0083 | apache-2.0 (según repo derivado) | Hugging Face |

La ventaja del modelo frente a PTQ 4-bit (oQ4) es notable en calidad: KLD 3,46× menor y perplejidad 8,7 puntos inferior, con un tamaño ligeramente mayor (2,965 frente a 2,330 GiB). Frente a las alternativas de 8 bits, sacrifica algo de fidelidad (KLD 0,086 frente a 0,009–0,024) a cambio de un tamaño un 25–30 % menor.

## Limitaciones y advertencias

- Idiomas: solo se declaran inglés y chino; el rendimiento en castellano no está evaluado y probablemente sea inferior.
- Longitud de contexto: no disponible en la información aportada; conviene verificarla en la model card del modelo base antes de usarlo en tareas de contexto largo.
- Riesgo de alucinación: inherente a un modelo de ~3B parámetros; no se aportan evaluaciones de factualidad.
- Sesgos: no se documentan evaluaciones de sesgo en la información disponible.
- Cuantización: aunque el reempaquetado es sin pérdida respecto al checkpoint INT4 oficial, la KLD frente a BF16 es de 0,086482, por lo que existe una degradación medible respecto al modelo completo.
- Dependencia de tooling: requiere `mlx-lm` con soporte nativo `nanbeige` (`num_loops=2`); instalaciones estándar de mlx-lm pueden no funcionar sin actualizar desde el repositorio de GitHub.
- Plataforma: el formato MLX está orientado a Apple Silicon; no es directamente desplegable en CUDA sin conversión.
- Decodificación especulativa: la verificación paralela altera el orden de acumulación en coma flotante, por lo que los hashes de secuencia final pueden diferir del decode token a token (los prefijos coinciden).
- Licencia: Apache 2.0 permite uso comercial, pero conviene revisar las condiciones del modelo base y del checkpoint INT4 original.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/barozp/Nanbeige4.3-3B-MLX-4bit
- Colección del autor: https://huggingface.co/collections/barozp/nanbeige43-3b
- Modelo base: https://huggingface.co/Nanbeige/Nanbeige4.3-3B
- Checkpoint INT4 oficial (QAD + Online RL-QAT): https://huggingface.co/Nanbeige/Nanbeige4.3-3B-INT4
- Repositorio mlx-lm: https://github.com/ml-explore/mlx-lm
