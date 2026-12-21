# LuminaryAnalytics/GeoField-Qwen4-35B-A3B-v11-GGUF

## Resumen

GeoField-Qwen4-35B-A3B-v11-GGUF es un ajuste fino del modelo base Qwen/Qwen4-35B-A3B, publicado por Luminary Analytics, distribuido en formato GGUF para su uso con llama.cpp. El modelo emplea una arquitectura MoE con 35B parametros totales y 3B parametros activos por token, e incorpora una arquitectura hibrida con capas GatedDeltaNet (linear attention) junto con atencion completa. La model card indica ademas 20B parametros adicionales de PLE (N-grams) descargados a CPU.

El ajuste v11 se centra en razonamiento, generacion de codigo y capacidades multimodales (vision) para ejecucion en una unica GPU de consumo. Incluye cuantizaciones optimizadas con imatrix, preservacion en Q8_0 de las capas densas del backbone, un modulo MTP para decodificacion especulativa y un adaptador multimodal (mmproj) separado. El entrenamiento combina RLVR con GRPO/DAPO sobre tareas de matematicas, ciencia y codigo, con un LoRA expandido a 190 objetivos y fusionado en BF16.

Su relevancia actual radica en ofrecer un modelo de razonamiento de nivel Tier-1 que cabe en 16-24 GB de VRAM segun la cuantizacion, con soporte de thinking mode, vision y decodificacion especulativa, lo que lo hace desplegable en hardware de consumo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE hibrida con capas GatedDeltaNet (linear attention) y atencion completa; incluye MTP (multi-token prediction) |
| Parametros totales | 56.376.690.560 segun metadatos del Hub (la model card indica 35B MoE + 20B PLE descargados a CPU) |
| Parametros activos | 3B por token |
| Longitud de contexto | 32.768 tokens (valor usado en el ejemplo de llama-server con `-c 32768`) |
| Tipos de cuantizacion | Q4_K_M (4 shards, 35.3 GiB), Q2_K (2 shards, 24.9 GiB), Q8_0 para tensores densos del backbone, Q4_0 para el modulo MTP, Q8_0 para el mmproj de vision |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (safetensors no disponible para este repo) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen4-35B-A3B, una arquitectura MoE con 35B parametros totales y 3B activos por token. La model card menciona capas GatedDeltaNet con proyeccion `linear_attn.out_proj` (`ssm_out`), lo que indica un diseno hibrido que combina mecanismos de atencion lineal con atencion completa. Adicionalmente se describe un componente de 20B parametros de PLE (N-grams) descargado a CPU, y un modulo MTP para decodificacion especulativa.

El ajuste v11 se realizo con RLVR (reinforcement learning con verificacion) mediante GRPO y DAPO, con un LoRA de 190 objetivos y 22,61M parametros (40 proyecciones de atencion completa, 120 proyecciones de expertos compartidos y 30 capas GatedDeltaNet `linear_attn.out_proj`), fusionado en BF16 sin coste en inferencia. Se utilizo chunked `lm_head` cross-entropy en bloques de 256 tokens para reducir el VRAM de logits de ~18 GB a ~0,4 GB, permitiendo entrenar con secuencias de pensamiento de hasta 4.608 tokens. El entrenamiento incluyo 432 tareas libres de fuga (DAPO-Math-17k-Processed, SuperGPQA Hard/Middle y LiveCodeBench v1-v5 Med/Hard), con 1.302 tareas RLVR acumuladas, mas destilacion dry-run de dos turnos a uno.

## Capacidades

- Generacion de texto y razonamiento en modo thinking, con etiquetas think de cierre que reciben credito RLVR.
- Generacion de codigo, con evaluacion en LiveCodeBench-v6 y HumanEval.
- Matematicas y resolucion de problemas cientificos (AIME 2024, GPQA-Diamond).
- Vision multimodal mediante adaptador mmproj (Q8_0), con resultados 3/3 en la prueba de vision reportada.
- Decodificacion especulativa mediante modulo MTP (multi-token prediction).
- Modo no-thinking rapido con mayor throughput.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible en la informacion proporcionada.

## Casos de uso

- Generacion de codigo en produccion: el modelo alcanza 93,90% en HumanEval con Q2_K y 93,29% con Q4_K_M, lo que permite integrarlo en pipelines de CI/CD para autocompletado, generacion de tests y revision de codigo.
- Razonamiento matematico y cientifico asistido: con 90,00% en AIME 2024 y 77,78% en GPQA-Diamond en modo thinking, es adecuado para tutoria y resolucion de problemas de nivel universitario.
- Despliegue en estacion de trabajo de un solo consumidor: con Q2_K cabe en 15,2 GiB de VRAM (GPU de 16 GB) y Q4_K_M en 24 GB, lo que permite ejecucion local sin infraestructura cloud.
- Asistente de depuracion de codigo: el modo 2-Turn Self-Debug alcanza 87,50% en LiveCodeBench-v6, util para flujos iterativos de correccion de errores.
- Analisis de imagenes con vision: el adaptador mmproj Q8_0 permite procesar imagenes junto con texto en el mismo `llama-server`, adecuado para transcripcion de capturas, lectura de diagramas o extraccion de informacion visual.
- Servicio de inferencia de baja latencia: con 200,2 tok/s de decodificacion en Q4_K_M y decodificacion especulativa MTP, es viable para aplicaciones interactivas con requisitos de respuesta rapida.
- Evaluacion de agentes y razonamiento multi-paso: aunque la model card no detalla soporte de agentes, el modo thinking con hasta 4.608 tokens de razonamiento permite tareas encadenadas.

## Benchmarks y rendimiento

Resultados oficiales Tier-1 con 16K de contexto en modo thinking, Q4_K_M, una sola GPU de 24 GB, temp=0.0:

| Benchmark | GeoField v10 | GeoField v11 | Delta |
|---|---:|---:|---:|
| LiveCodeBench-v6 (80) Pass@1 raw | 57/80 (71,25%) | 65/80 (81,25%) | +10,00 pp |
| LiveCodeBench-v6 Hard (12) | 1/12 (8,3%) | 6/12 (50,0%) | +41,7 pp |
| LiveCodeBench-v6 Medium (25) | 16/25 (64,0%) | 19/25 (76,0%) | +12,0 pp |
| LiveCodeBench-v6 Easy (43) | 40/43 (93,0%) | 40/43 (93,0%) | 0,0 pp |
| LiveCodeBench-v6 2-Turn Self-Debug | 67/80 (83,75%) | 70/80 (87,50%) | +3,75 pp |
| AIME 2024 (30) | 25/30 (83,33%) | 27/30 (90,00%) | +6,67 pp |
| GPQA-Diamond (198) | 156/198 (78,79%) | 154/198 (77,78%) | -1,01 pp |
| AIME 2025 (30) | 25/30 (83,33%) | 21/30 (70,00%) | -13,33 pp |

Resultados en modo no-thinking, vision y MTP con llama-server (H200):

| Cuantizacion | Tamano | VRAM | Decode | Vision 3/3 | GSM8K(100) | HumanEval(164) | HardAlgo(24) | Non-Think LCB-v6 |
|---|---:|---|---:|---:|---:|---:|---:|---:|
| Q4_K_M | 35,3 GiB | GPU 24 GB | 200,2 tok/s (205,5 pico) | 3/3 (100%) | 93,0% | 93,29% | 54,17% | 62,50% |
| Q2_K | 24,9 GiB | GPU 16 GB (15,2 GiB) | 197,4 tok/s (201,4 pico) | Compatible (mmproj Q8_0) | 98,0% | 93,90% | 41,67% | 56,25% |

## Requisitos de hardware

- VRAM estimada: 15,2 GiB con Q2_K (incluyendo MTP), aproximadamente 24 GB con Q4_K_M.
- GPU recomendadas: una unica GPU de 24 GB para Q4_K_M; una GPU de 16 GB para Q2_K. La model card menciona H200 para las pruebas de rendimiento.
- Cabe en GPU de consumo: si, en GPUs de 16 GB (Q2_K) y 24 GB (Q4_K_M).
- Opciones de despliegue: llama.cpp / llama-server; el repo esta etiquetado como compatible con endpoints.
- Latencia y throughput: 200,2 tok/s de decodificacion con Q4_K_M y 197,4 tok/s con Q2_K en H200; vision a 245-266 tok/s.

## Comparativa con modelos similares

No se han publicado comparativas con modelos alternativos en la informacion proporcionada. La model card unicamente compara GeoField v11 con GeoField v10 (version anterior del mismo ajuste). No disponible informacion sobre modelos comparables de otros autores.

## Limitaciones y advertencias

- En AIME 2025 se observa una caida de 13,33 pp respecto a v10 (de 83,33% a 70,00%), lo que indica degradacion en esa tarea concreta.
- En GPQA-Diamond hay una ligera caida de 1,01 pp respecto a v10.
- El modelo base es Qwen/Qwen4-35B-A3B; los sesgos del modelo base no se detallan en la informacion disponible.
- Riesgo de alucinacion: no se reportan datos especificos.
- Idiomas soportados: no disponible.
- La licencia Apache 2.0 permite uso comercial, pero deben respetarse las condiciones de la licencia del modelo base y de los datasets de entrenamiento.
- El repo tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validacion de la comunidad.
- El tamano del repo es de 70,4 GB, lo que implica requisitos de almacenamiento considerables.
- La cuantizacion Q2_K reduce el rendimiento en HardAlgo (41,67% frente a 54,17% en Q4_K_M) y en Non-Think LCB-v6 (56,25% frente a 62,50%).
- El componente PLE de 20B parametros se descarga a CPU, lo que puede afectar la latencia en configuraciones con poca RAM.

## Enlaces

- Hugging Face: https://huggingface.co/LuminaryAnalytics/GeoField-Qwen4-35B-A3B-v11-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Codigo y benchmarks: https://github.com/LA-Rich/GeoField
