# isakeDev/qz-godot-helper-1b

## Resumen

Qz-Godot-Helper-1B es un asistente especializado en programacion y depuracion para Godot 4.8.stable (GDScript 2.0 con tipado estatico estricto, ficheros `.tscn`, shaders y proyectos multifichro) y para migracion de legado desde Godot 3.5, con soporte de ingles y portugues (PT-BR). Lo desarrolla isakeDev y se distribuye bajo licencia Apache 2.0 en Hugging Face.

El modelo parte de un base congelado `Qwen/Qwen3.5-0.8B` cuantizado con QAT (`Q4_0` en el cuerpo y `Q5_0` en `lm_head`) y le anade tres bloques: un `SharedCanonicalEngram` de 52,60 M de parametros con busqueda hash de n-gramas en O(1) conectado en las capas 7, 15 y 23; un cartucho denso ternario `TQ2_64` SwiGLU de 151,04 M de parametros (42,58 MB empaquetados a 2 bits) presente en las 24 capas; y una cabeza especulativa `DFlashBlockParallel7` con `ConfidenceGate` y una lista corta de vocabulario de 16.384 tokens. El total del nucleo asciende a 956,03 M de parametros, con aproximadamente 598 MB en disco y unos 493 MB de huella activa en movil.

Su relevancia radica en que combina un tamano de bolsillo con un presupuesto de razonamiento calibrado por niveles (`off|low|medium|high`), cinco herramientas XML nativas (`read_file`, `write_file`, `edit_file`, `search_project`, `run_shell`) y decodificacion especulativa que, segun el autor, alcanza 4,50x tokens por llamada al modelo objetivo en llamadas `<tool_call>` nativas y 2,56x sin divergencias en GDScript 2.0. La longitud de contexto no aparece desglosada en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con base congelada Qwen3.5-0.8B mas modulo de engramas hash (`SharedCanonicalEngram`), cartucho SwiGLU ternario (`TQ2_64`) en 24 capas y cabeza especulativa `DFlashBlockParallel7` |
| Parametros totales | 956,03 M en el nucleo (752,39 M base congelada + 52,60 M engram + 151,04 M cartucho ternario); se anaden 32,13 M de la cabeza especulativa y 20,45 M de la cabeza `MTP-1` |
| Parametros activos | No es MoE; el autor indica un cartucho denso paralelo de 151,04 M |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | QAT `Q4_0` (cuerpo) + `Q5_0` (`lm_head`); ternario exacto por bloques de 64 (`TQ2_64`, `{-1, 0, +1} x fp16`, 2 bits empaquetados); `Q4_0` para la cabeza especulativa y la lista corta de 16k; BF16 para engram y cabezas auxiliares |
| Idiomas soportados | Ingles (en) y portugues PT-BR (pt) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (repositorio de 0,6 GB); la model card cita tambien pesos GGML/GGUF del base QAT (`qz_godot_mtp1_native.safetensors`) |
| Libreria | transformers |
| Pipeline | text-generation |
| Modelo base | Qwen/Qwen3.5-0.8B |
| Dataset de entrenamiento | isakeDev/qz-godot-48-35-verified |

## Arquitectura y entrenamiento

La arquitectura mantiene el transformer de Qwen3.5-0.8B congelado en precision QAT y lo amplia con tres componentes entrenados por separado. El `SharedCanonicalEngram` de 52,60 M de parametros implementa una tabla hash de 2/3/4-gramas con `P=131.071` y 4 cabezas de dimension 96 (384 en total), aplicada mediante compuertas en las capas 7, 15 y 23; el autor afirma que anade cero coste de throughput en decodificacion movil y que conserva batching con padding a la izquierda bit-exacto (`0.00e+00`). El cartucho `TernarySwiGLUCartridge` anade una expansion SwiGLU no lineal paralela con dimension `d_cart=2048` en las 24 capas, cuantizada a ternario exacto absmean por bloques de 64, ocupando 42,58 MB reales empaquetados a 2 bits. Completan el diseño la cabeza especulativa `DFlashBlockParallel7` (32,13 M de parametros, 17,03 MB en Q4_0) con `ConfidenceGate` y una lista corta de vocabulario de 16.384 tokens que cubre el 99,63% del vocabulario frente a los 175 MB del `lm_head` completo de 248k.

El entrenamiento se estructura en etapas documentadas: Stage 0 (base QAT), Stage 2 (engram, cartucho ternario y `MTP-1`), Stage 2B (demos multifichro y minijuegos de 10 fotogramas), Stage 3A (RL propio con DAPO/GRPO, 1.728 rollouts), Stage 3B (rescate con un modelo de 9B sobre fallos duros 0/6 y mini-SFT) y Stage 3C-v2, la version publicada como campeona, con DAPO estricto (`if n_pass == 0: continue`) sobre 576 rollouts. La cabeza especulativa se entreno con 5,69 M de tokens verificados de Godot 4.8 (950 pasos en una NVIDIA L4, 6,09 GB de VRAM pico) partiendo de la cabeza `MTP-1` nativa (`val_mtp1_ppl = 1.739`); la precision top-1 por ranura paso de `[42,7%, 2,3%, 3,2%, 2,0%, 2,2%, 2,6%, 2,2%]` a `[80,8%, 66,6%, 55,3%, 48,2%, 44,0%, 39,8%, 37,5%]` (`est_tau = 1,88`, `brier = 0,1266`). Un hallazgo tecnico destacado por el autor es que la media lineal de pesos ternarios opuestos en un "model soup" degrada la compilacion (de 36,4% a 9,1%) porque `-1` y `+1` colapsan a `0`, de modo que descartaron el promedio y publicaron exclusivamente Stage 3C-v2.

## Capacidades

- Generacion y depuracion de codigo GDScript 2.0 con tipado estatico estricto para Godot 4.8.stable, incluyendo scripts, escenas `.tscn` y shaders.
- Migracion de proyectos de Godot 3.5 a 4.8 dentro de proyectos de varios ficheros.
- Presupuesto de razonamiento calibrado con cuatro niveles explicitos (`[thinking_budget=off|low|medium|high]`); el autor reporta 0/20 bucles en los benchmarks de evaluacion.
- Llamada a herramientas nativa en XML al estilo Qwen 3.5 con cinco herramientas: `read_file`, `write_file`, `edit_file`, `search_project` y `run_shell`.
- Flujos de agente y razonamiento en varios pasos orientados a depuracion de bugs que cruzan ficheros.
- Decodificacion especulativa mediante `DFlashBlockParallel7`, `ConfidenceGate` y lista corta de vocabulario de 16k.
- Multilingue limitado a ingles y portugues PT-BR.
- Modo de ejecucion en borde con huella activa aproximada de 493 MB en movil.

## Casos de uso

- Atencion al desarrollador en el editor: integrado en un plugin de Godot, el modelo puede recibir un error de compilacion y la ruta de ficheros implicados mediante `read_file` y `search_project`, emitir un parche con `edit_file` y validarlo con `run_shell` ejecutando `godot --headless --check-only`.
- Depuracion automatica multifichro en CI: el modelo genero los resultados publicados con el binario headless de Godot 4.8 ejecutando `ResourceLoader.load`, `--check-only` y una ejecucion real de 10 fotogramas en el arbol de escenas; encaja en un pipeline que lance los tests en cada pull request con presupuesto de razonamiento `low`.
- Migracion asistida de Godot 3.5 a 4.8: usar `search_project` para inventariar usos de API eliminada y reescribirlos en GDScript 2.0 con tipado estatico, ejecutando la comprobacion de compilacion como veredicto de cada cambio.
- Generacion de minijuegos completos: en la evaluacion de Stage 3C-v2 el autor reporta 3/3 minijuegos generados con 6 ficheros modulares cada uno; el modelo es adequado cuando se necesita un esqueleto jugable y no maxima calidad de codigo.
- Asistente movil o en local sin GPU: la combinacion de `Q4_0`/`Q5_0` con el cartucho ternario de 42,58 MB permite desplegar el modelo en dispositivos con unos 500 MB de presupuesto de memoria, con decodificacion especulativa para compensar el tamano reducido.
- Edicion en ficheros grandes de proyecto: el `SharedCanonicalEngram` indexa 2/3/4-gramas con lookup O(1), lo que el autor orienta a reforzar la recuperacion de identificadores y patrones del proyecto sin aumentar el coste de decodificacion movil.
- Soporte bilingue de documentacion tecnica: con ingles y portugues, puede redactar commits, notas de migracion y explicaciones en ambos idiomas.

## Benchmarks y rendimiento

Los benchmarks se ejecutaron segun el autor contra el binario real headless de `Godot 4.8.stable.official.6b1d9928d` (`ResourceLoader.load`, `--check-only` y 10 fotogramas de ejecucion en el arbol de escenas) sobre conjuntos reservados no vistos (`05_godot48_eval_holdout.jsonl`, `07a_multifile_eval_holdout.jsonl`, `07b_minigame_eval_holdout.jsonl`).

| Etapa | Descripcion | Rubrica API Godot 4.8 (20 no vistos) | Compilacion `pass@1` | Cumplimiento del presupuesto think | Bucles | Sandbox (5 bugs multifichro / 3 minijuegos) |
|---|---|---:|---:|---:|---:|---|
| Referencia base | Qwen/Qwen3.5-9B sin documentacion | 6,7% (1/15) | — | Sin calibrar | — | — |
| Stage 0 | QAT Q4_0 + lm_head Q5_0 de 0.8B | 15,0% (3/20) | 0,0% (0/11) | Sin calibrar | 6/20 | — |
| Stage 2 | +Engram 52,6M + TQ2_64 42,6MB + MTP-1 | 40,0% (8/20) | 18,2% (2/11) | Calibrado | 0/20 | — |
| Stage 2B | +Demos multifichro y minijuegos de 10 fotogramas | 35,0% (7/20) | 45,5% (5/11) | 17/20 | 0/20 | 4/5 (80%) bugs corregidos; 3/3 minijuegos de 5-6 ficheros |
| Stage 3A | RL propio DAPO/GRPO (1.728 rollouts) | 55,0% (11/20) | 36,4% (4/11) | 20/20 | 0/20 | 147 fallos duros 0/6 recolectados |
| Stage 3B | Rescate con 9B (46/147) + mini-SFT | 65,0% (13/20) | 45,5% (5/11) | 16/20 | 1/20 | 46 rescates verificados por compilador |
| Stage 3C-v1 | Regresion por recompensa de shaping (descartada) | 40,0% (8/20) | 18,2% (2/11) | 19/20 | 0/20 | 5/5 fichero correcto, 1/5 corregido |
| Stage 3C-v2 (campeon) | DAPO estricto (576 rollouts) | 50,0-65,0% (10/20 en H100; 13/20 en L4) | 54,5% (6/11) en H100 / 36,4% en L4 con `rep_pen=1.12` | 20/20 en H100 | 0/20 | 2/5 bugs corregidos en L4; 3/3 minijuegos con 6/6/6 ficheros |

En decodificacion especulativa, el autor reporta **4,50x** tokens por llamada al modelo objetivo (`tau = 3,73`, hasta 5,94x y 51,9 tok/s en GPU) en `<tool_call>` XML nativas y **2,56x** con 0 divergencias en GDScript 2.0. La cobertura de vocabulario con la lista corta de 16.384 tokens es del 99,63%. La tabla de resultados de Stage 4 aparece truncada en la informacion disponible (solo consta el inicio de "Mode 1 - Block-Parallel Speculative Decoding (`B = 7`, Verified by Target)", sin cifras completas).

## Requisitos de hardware

- Inferencia del nucleo: unos 493 MB activos y 598 MB en disco segun el autor, lo que permite ejecucion en dispositivos con alrededor de 1 GB de RAM libre; la tabla de arquitectura indica ~450 MB para la base Q4_0/Q5_0 y 42,58 MB del cartucho ternario.
- Headers auxiliares: el engram ocupa 105,2 MB en BF16 (consulta en RAM con mmap), la cabeza especulativa 17,03 MB en Q4_0 y la lista corta de 16k unos 9,4 MB.
- Entrenamiento: la cabeza especulativa se entreno en una NVIDIA L4 con 6,09 GB de VRAM pico; no se publican requisitos de entrenamiento del nucleo.
- GPUs recomendadas: no disponibles de forma explicita; los benchmark se ejecutaron en H100 y L4 (Google Colab).
- Compatibilidad con GPU de consumo: no hay datos publicados al respecto; el diseno esta orientado a borde y movil, no a GPU de escritorio.
- Despliegue: la model card declara `transformers`, sin mencionar vLLM, llama.cpp, Ollama ni TGI, aunque el base se almacena en formato GGML/GGUF (`Q4_0` + `Q5_0`), lo que sugiere compatibilidad con ruta GGML no confirmada en la documentacion.
- Latencia y throughput: el autor cita 51,9 tok/s en GPU como pico en el modo especulativo; no se dan cifras base de throughput sin especulacion ni latencia por token.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qz-Godot-Helper-1B | 956,03 M nucleo (+32,13 M cabeza especulativa) | No disponible | Especialista Godot 4.8/3.5, engram ternario y tool calling XML | Apache 2.0 | Hugging Face (`isakeDev/qz-godot-helper-1b`) |
| Qwen/Qwen3.5-0.8B (base) | 0,8 B | No disponible | Modelo generalista de texto | No disponible en la informacion | Hugging Face |
| Qwen/Qwen3.5-9B (referencia del autor) | 9 B | No disponible | Modelo generalista de texto | No disponible en la informacion | Hugging Face |

El autor aporta un unico punto de comparacion cuantitativo: en su rubrica de API de Godot 4.8 con 20 casos no vistos, `Qwen/Qwen3.5-9B` sin documentacion obtiene 6,7% frente al 50,0-65,0% de Stage 3C-v2. No se ofrecen comparativas con otros asistentes especializados en Godot ni datos de modelos como CodeLlama o Qwen2.5-Coder.

## Limitaciones y advertencias

- Riesgo de alucinacion en API de Godot: en el mejor checkpoint, del 35% al 50% de los casos de la rubrica no se superan y el `pass@1` de compilacion se queda en el 54,5% en H100 y el 36,4% en L4; no debe usarse como sustituto de la comprobacion con el compilador real.
- Sobreajuste a la version de motor: los benchmarks son contra `Godot 4.8.stable.official.6b1d9928d`; no hay evidencia de comportamiento frente a otras versiones de 4.x.
- Regresiones de entrenamiento documentadas: Stage 3C-v1 desarrollo una patologia de recompensa que provocaba autolesiones de `@tool` masivas y fue descartada; Stage 2B bajo la rubrica respecto a Stage 2 (de 40% a 35%) pese a mejorar la compilacion.
- Model soup inviable con pesos ternarios: la media lineal de `TQ2_64` redistribuye sesgos, de modo que no es seguro recomendar fusiones de checkpoints.
- Presupuesto de razonamiento no determinista segun hardware: en L4 el cumplimiento de `[thinking_budget]` cae a 16/20 frente a 20/20 en H100, y la compilacion pasa de 54,5% a 36,4% con `rep_pen=1.12`.
- Idiomas limitados a ingles y portugues PT-BR; no hay evaluacion en castellano.
- Cobertura lingetica y de contexto: la lista corta de 16k cubre el 99,63% del vocabulario, lo que deja un 0,37% de tokens fuera de la ruta especulativa; las diferencias son esperables en identificadores raros.
- Licencia Apache 2.0 permisiva para uso comercial, pero el modelo base `Qwen/Qwen3.5-0.8B` y el dataset no tienen terminos verificables en la informacion proporcionada, por lo que conviene revisarlos antes de produccion.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta y creado el 2027-01-02; no hay validacion independiente de las cifras reportadas por el autor.
- La documentacion de la model card aparece truncada en la seccion de Stage 4, de modo que las cifras completas de especulacion y de comparativa entre dominios estan incompletas.

## Enlaces

- Hugging Face del modelo: https://huggingface.co/isakeDev/qz-godot-helper-1b
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B
- Dataset de entrenamiento: https://huggingface.co/datasets/isakeDev/qz-godot-48-35-verified
- Checkpoint base QAT citado (no verificado): `isakeDev/qz-godot-helper-1b-stage0-qat`
- No se han encontrado papers, blogs, repositorios adicionales ni demos en la informacion proporcionada.
