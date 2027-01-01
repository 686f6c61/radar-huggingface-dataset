# gzmo/Nemotron-3.5-Bolt-E4B-Edge-GGUF

## Resumen
Nemotron-3.5-Bolt-E4B-Edge-GGUF es una publicacion de pesos cuantizados en formato GGUF derivada del modelo base `nvidia/NVIDIA-Nemotron-3.5-Bolt-E4B-BF16`, un modelo de 7.463.013.674 parametros orientado a generacion de texto en ingles. La publicacion la firma el usuario `gzmo` y combina un ajuste fino posterior (post-entrenamiento) con cuantizacion de precision mixta mediante imatrix, pensada para despliegue en `llama.cpp`.

El objetivo declarado es servir en entornos de baja VRAM (GPU de 4 a 8 GiB) con alta eficiencia energetica, incluyendo un mecanismo de decodificacion especulativa mediante un drafter "DFlash" en Q8_0 y la posibilidad de descargar a CPU las embeddings por capa de Gemma-4. El repositorio incluye varias variantes de cuantizacion y un checkpoint adicional de "Phase-2 Tier-2 OPD".

Es relevante para desarrolladores e investigadores que necesiten ejecutar modelos conversacionales de ~7,5 mil millones de parametros en GPU de gama de entrada o en nodos edge, priorizando consumo energetico y velocidad de decodificacion frente a la fidelidad numerica completa. El entrenamiento descrito combina LoRA en BF16, regularizacion KL de Schulman k3 y GRPO en dos oleadas.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (la model card menciona embeddings por capa de Gemma-4 y un drafter DFlash; no se detalla la arquitectura completa del modelo base) |
| Parametros totales | 7.463.013.674 (metadatos del Hub para los pesos completos) |
| Parametros activos | No disponible |
| Longitud de contexto | 8.192 y 16.384 tokens en los perfiles medidos (la model card menciona servir en el rango 16K-32K con `-np 2 -c 36864`, es decir, 18.432 tokens por slot) |
| Tipos de cuantizacion | Q4_K, Q5_K, Q6_K, Q8_0 (recetas mixtas con `--imatrix`); pesos BF16 en el modelo base |
| Idiomas soportados | Ingles (en) |
| Licencia | openmdw-1.1 (etiquetada como `other` en el Hub) |
| Formato de pesos | GGUF (con safetensors BF16 en el modelo base nvidia) |

## Arquitectura y entrenamiento
No se detalla la arquitectura interna del modelo base en la informacion proporcionada. La model card indica que el modelo deriva de `nvidia/NVIDIA-Nemotron-3.5-Bolt-E4B-BF16` (revision `45cdd367821cb229f1484dfa665954f738f710dc`) y que utiliza embeddings por capa (`per_layer_token_embd`, descritas como una busqueda pura por token-ID de Gemma-4) que pueden residir en RAM del host mientras el resto de los pesos permanece en GPU. Ademas, se incluye un drafter independiente para decodificacion especulativa ("DFlash", en Q8_0) que se usa con `--spec-type draft-dflash --spec-draft-n-max 7`.

El ajuste fino se realizo con LoRA en BF16 sobre dos GPU, con rango `r=16` y `alpha=32`, empleando regularizacion KL de Schulman k3 no negativa (`kl_beta=0.04`, 103 pasos de optimizador, `mean_kl` entre 0,022 y 0,032) sobre tareas de codigo publico descontaminado, instrucciones verificables y uso de herramientas multi-turno. La model card indica que no se incluye dato de entrenamiento alguno en el repositorio. El checkpoint adicional "Phase-2 Tier-2 OPD" se describe como una etapa posterior con mejoras declaradas de +7,0 puntos porcentuales en RULER/NoLiMa 16K y +0,87 puntos porcentuales en LiveCodeBench v5/v6 sobre una "hard gate" de `n=912`.

## Capacidades
- Generacion de texto conversacional en ingles.
- Razonamiento y ejecucion de tareas de codigo (la model card reporta evaluacion en LiveCodeBench v5/v6).
- Seguimiento de instrucciones verificables (evaluado en google/IFEval Strict con `n=541`).
- Capacidades multi-turno y de uso de herramientas, segun las tareas empleadas durante el ajuste con GRPO.
- Decodificacion especulativa mediante un drafter DFlash en Q8_0 que mejora throughput y eficiencia energetica.
- Ejecucion en contextos largos (perfiles medidos a 8.192 y 16.384 tokens; recomendacion de servir en 16K-32K con `-np 2 -c 36864`).
- Modo de razonamiento configurable: los benchmarks se ejecutaron con `--reasoning off --reasoning-budget 0`, lo que implica que existe un control de presupuesto de razonamiento (etiquetas think).
- No se documentan capacidades de vision, audio ni multimodalidad.

## Casos de uso
- Asistente conversacional en dispositivos edge: con 3,72 GiB de VRAM a 8.192 tokens usando `-ot "per_layer_token_embd=CPU"`, el modelo cabe en una GPU de 4 GiB, lo que permite asistentes locales en portatiles y mini-PC sin conexion a la nube.
- Generacion de codigo en entornos con GPU de gama de entrada: las variantes de 4,8 a 6,5 GB permiten autocompletado y generacion de codigo en equipos con 8 GiB de VRAM, con el checkpoint Phase-2 mejorando el desempeno en LiveCodeBench respecto a la version base segun la model card.
- Servido con eficiencia energetica en nodos con presupuesto termico o electrico: el drafter DFlash en Q8_0 reduce el consumo a 1,98 veces mas `passes/kJ` en una RTX A2000 Laptop y 2,14 veces mas rapido en tiempo de pared, lo que resulta util en despliegues autogestionados con medicion electrica.
- Evaluacion de tecnicas de decodificacion especulativa: el repositorio proporciona pares de pesos y drafter con hashes verificables, lo que sirve como base reproducible para medir la ganancia del drafter en configuraciones de GPU concretas.
- Tareas de seguimiento de instrucciones en pipelines locales: con 88,17% en IFEval Strict para la variante edge, es adecuado para tareas de transformacion de texto con instrucciones estrictas en procesos que no pueden salir del equipo.
- Uso de herramientas en flujos multi-paso: el ajuste con GRPO sobre tareas de uso de herramientas multi-turno respalda su uso en agentes locales ligeros dentro de `llama.cpp`, con las limitaciones propias de un modelo de 7,5 mil millones de parametros.
- Prototipado de investigacion sobre cuantizacion y regularizacion KL: el material de la model card documenta recetas (`--imatrix`, mezclas de precisiones por componente) y datos de sensibilidad que facilitan comparar alternativas en entornos academicos o de laboratorio.

## Benchmarks y rendimiento
| Benchmark | Full-Fidelity `AttnPLEQ8-FFNQ5K` (6,5 GB) | Edge `grpo-wave-v4` CPU-PLE (4,8 GB, 3,72 GiB VRAM) | Delta |
|---|---:|---:|---:|
| google/IFEval Strict (`n=541`) | 471/541 (87,06%) | 477/541 (88,17%) | +1,11 pp |

| Metrica (entorno declarado) | Valor |
|---|---|
| VRAM a 8.192 tokens con PLE en CPU | 3.807 MiB (3,72 GiB); 3.915 MiB a 16.384 tokens |
| Ganancia DFlash Q8_0 en RTX A2000 Laptop (ABBA, 4 periodos, 80 completions) | 1,98x `passes/kJ`; 2,14x tiempo de pared (24,96 s frente a 53,55 s; p95 3,20 s frente a 6,59 s); McNemar 0/1, p=1,0 |
| Barrido NVML en AIME 24/25 (Bolt-E4B-Phase2 + DFlash-Q8_0) | 2,37x tok/s (241,7 a 573,1 tok/s), -67,2% energia (653,5 a 214,1 J) |
| Decodificacion single-stream en RTX 5070 Ti (5.120 tokens) | 147,66 a 466,12 tok/s (3,157x); -71,8% energia (6.388,4 a 1.800,8 J); 3,549x tokens/J |
| Phase-2 Tier-2 OPD (6,41 GiB) | +7,0 pp en RULER/NoLiMa 16K (31,0% a 38,0%); +0,87 pp en LiveCodeBench v5/v6 (2,05% a 2,92%); hard gate `n=912` (162/912) |

No se han publicado resultados de MMLU, HumanEval ni GSM8K en la informacion disponible.

## Requisitos de hardware
- VRAM estimada: 3,72 GiB para la variante edge de 4,8 GB a 8.192 tokens con `-ot "per_layer_token_embd=CPU"` y KV cache `q8_0`; 5,21 GiB con el drafter Q8_0 de 381 MiB; 3,915 MiB a 16.384 tokens; 6,55 GiB para la variante de 6,5 GB en GPU completa.
- GPU recomendadas: RTX A2000 Laptop (8 GB, escenario de medicion de eficiencia energetica); RTX 5070 Ti (escenario de microbenchmark); una GPU de 4 GiB es suficiente para la variante edge con PLE en CPU.
- Cabe en GPU de consumo: si, en GPUs de 8 GB o mas con la variante edge; la model card posiciona el modelo para GPUs de 4 a 8 GiB.
- Opciones de despliegue: `llama.cpp` (incluyendo el CLI mencionado `llama-qwen4`). La model card no documenta vLLM, Ollama ni TGI.
- Ajustes obligatorios segun la model card: usar `--spec-draft-n-max 7` (la opcion `--draft-max` fue eliminada) y `--cache-ram 0`; para servicio de contexto largo (16K-32K) usar `-np 2 -c 36864` (18.432 tokens por slot).
- Latencia y throughput: 466,12 tok/s de decodificacion single-stream en RTX 5070 Ti (5.120 tokens); 573,1 tok/s en el barrido AIME 24/25 con el drafter; p95 de 3,20 s por tarea en el escenario ABBA de RTX A2000 Laptop.

## Comparativa con modelos similares
No disponible. La informacion proporcionada no incluye datos de modelos comparables de la misma categoria.

## Limitaciones y advertencias
- Idioma: solo ingles; no se documenta soporte multilingue, por lo que el uso en castellano no esta validado.
- Alucinacion: no se aportan tasas de alucinacion. El modelo mide 2,05% en LiveCodeBench v5/v6 en la variante base, indicando una capacidad de codigo baja.
- Tarea desafiante: en RULER/NoLiMa 16K el checkpoint Phase-2 alcanza solo 38,0% de 31,0% inicial, lo que sugiere una recuperacion de contexto largo limitada.
- Ajuste fino con conjunto de datos propio: el dataset `gzmo/sovereign-edge-nvml-telemetry` es del autor, y el proceso de LoRA con 103 pasos podria implicar derivas de comportamiento no medidas en dominios distintos de las tareas de entrenamiento.
- Licencia: `openmdw-1.1` (etiquetada como `other` en el Hub). Debe verificarse el enlace de la licencia antes de uso comercial; la model card no detalla restricciones.
- Dependencias del formato: la decodificacion DFlash solo funciona con `llama.cpp` y requiere el drafter Q8_0; la desactivacion del drafter reduce el rendimiento a cerca de la mitad en `passes/kJ` segun las mediciones citadas.
- Requisitos de configuracion en produccion: usar `--draft-max` en lugar de `--spec-draft-n-max`, o configurar el cache en RAM incorrectamente, produce fallos o resultados inconsistentes.
- Ausencia de identificacion de la arquitectura: la ficha no puede evaluarse en terminos de atencion convencional frente a variantes lineales o hibridas, ya que el modelo base no se describe en la informacion disponible.
- Hashes y formulas de cuantizacion: el repositorio incluye hashes SHA256 parciales; la verificacion completa de los archivos no es posible con los datos proporcionados.

## Enlaces
- Repositorio en Hugging Face: https://huggingface.co/gzmo/Nemotron-3.5-Bolt-E4B-Edge-GGUF
- Modelo base: https://huggingface.co/nvidia/NVIDIA-Nemotron-3.5-Bolt-E4B-BF16
- Licencia openmdw-1.1: https://openmdw.ai/license/1-1/
- Pagina del autor: https://gzmo.at
- GitHub companion: https://github.com/maximilianwruhs-cyber/gzmo-foundry
- Demostracion interactiva (Pareto): https://huggingface.co/spaces/gzmo/sovereign-edge-pareto-showcase
- Patrocinio: https://gzmo.at/sponsor
- Ko-fi: https://ko-fi.com/gzmo_ai
- X del autor: https://x.com/MaxMohnfeld
- Dataset del autor: https://huggingface.co/datasets/gzmo/sovereign-edge-nvml-telemetry
