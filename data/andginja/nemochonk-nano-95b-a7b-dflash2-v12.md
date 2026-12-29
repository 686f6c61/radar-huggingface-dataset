# andginja/NemoChonk-Nano-95B-A7B-DFlash2-v12

## Resumen
NemoChonk-Nano-95B-A7B-DFlash2-v12 es un drafter especulativo de difusion por bloques en paralelo (B=16) para el modelo `mistralai/NemoChonk-Nano-95B-A7B-Preview`. Lo publica el usuario andginja en Hugging Face y se entrena sobre una unica NVIDIA DGX Spark (GB10 sm_121a), en el marco de su proyecto spark.cu v12.0.0. No es un modelo generativo completo, sino un modulo auxiliar que propone tokens candidatos para acelerar la decodificacion especulativa del modelo objetivo.

El modelo emplea la arquitectura DFlash2 (block-diffusion drafter) inicializada a partir de `tlwu/NemoChonk-Nano-95B-A7B-DFlash2`. Se afina con destilacion Soft-KL de 5 tomas y K=32 sobre 1.280 rollouts on-policy (1,74M de tokens empaquetados) y se entrega como model soup 75/25 entre el checkpoint destilado y el drafter base. Su relevancia estriba en que permite tasas de generacion superiores a 120 tokens/s en hardware de borde (DGX Spark) con un modelo base de 95B parametros (7B activos), algo poco frecuente en escenarios de baja VRAM.

El checkpoint ocupa 1,1 GB y tiene 559.838.464 parametros en `model.safetensors`, coherente con un drafter ligero frente a los 95B del modelo objetivo. La licencia es Apache-2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DFlash2 (block-diffusion drafter para decodificacion especulativa, bloque B=16) |
| Parametros totales | 559.838.464 |
| Parametros activos | no disponible (el modelo tiene A7B, pero el dato de activos del drafter no se detalla) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponibles |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento
El modelo es un drafter especulativo de difusion por bloques en paralelo con tamano de bloque B=16, disenado para proponer secuencias de tokens candidatos que el modelo `mistralai/NemoChonk-Nano-95B-A7B-Preview` verifica. Se inicializa (warm-start) desde `tlwu/NemoChonk-Nano-95B-A7B-DFlash2`, del que hereda la arquitectura base del drafter y el checkpoint.

El entrenamiento usa un corpus on-policy de 1.280 rollouts C8 balanceados (1,74M de tokens empaquetados, 93,2% tokens de asistente, 50% muestreo greedy y 50% estocastico) con datos de codigo, prosa, JSON estructurado, razonamiento y turnos agenticos. La destilacion emplea un objetivo Soft-KL de 5 tomas con K=32 (`kl_w=0.80`, cobertura del 100,0% del top-32 de los targets del asistente), regularizacion L2-SP (1e-4), escalado de LR de codebook (0.05) y EMA (0.995) durante 1.600 pasos. El checkpoint final es un model soup 75/25 (75% Soft-KL K=32 EMA + 25% base de tlwu), con evolucion de `val_loss` 3.9565 -> 3.7365, `val_kl` 3.3954 -> 3.1889 y `E[L]_sel` 1.827 -> 1.995.

## Capacidades
- Decodificacion especulativa mediante difusion de bloques (B=16) para el modelo base NemoChonk-Nano-95B-A7B-Preview.
- Propone tokens candidatos dentro de un pipeline de verificacion del modelo objetivo.
- Optimizado para ejecucion en hardware de borde NVIDIA GB10 (DGX Spark).
- Integrado con el runtime `spark.cu v12.0.0` mediante la variable de entorno `DFLASH_DIR`.
- Sin capacidades propias de generacion, vision, audio ni tool calling (no es un modelo completo).
- Sin soporte multilingue documentado ni datos de idiomas en la metadatos.

## Casos de uso
- Aceleracion de inferencia local en DGX Spark: desplegar el drafter junto al modelo base NemoChonk-Nano-95B-A7B-Preview para elevar el throughput de decodificacion de C8 (354,9 tok/s en modo crown) y en regimen de muestreo real `temp=1.0` (alrededor de 120 tok/s).
- Servicio de generacion de texto de baja latencia en un nodo unico: con la configuracion turbo se alcanzan ~117,5 tok/s en prosa y ~176,5 tok/s en JSON, adecuado para endpoints interactivos que sirven al modelo objetivo en una unica GB10.
- Generacion estructurada JSON en produccion: el regimen turbo reporta 176,5 tok/s en JSON, aprovechable en pipelines de extraccion o validacion de esquemas.
- Generacion de codigo asistida en entornos de desarrollo local: el perfil turbo reporta 123,1 tok/s en tareas de codigo, habilitando autocompletado y completado de bloques sobre el modelo base.
- Evaluacion y experimentacion en decodificacion especulativa: banco de pruebas reproducible con `spark.cu v12.0.0` y ajustes de destilacion (Soft-KL 5 tomas K=32) para investigadores.
- Despliegue como drafter en pipelines existentes de NemoChonk-Nano-95B-A7B: descarga con `hf download` y configuracion via `DFLASH_DIR` en el `.env` del runtime, sin cambios en el modelo objetivo.

## Benchmarks y rendimiento
Resultados verificados por el autor con `spark.cu v12.0.0` en 1x DGX Spark, con la opcion estricta `--no-global-sam`:

| Variante | SparkIndex | Calidad | Needles | C4 | C8 | temp=1.0 |
|---|---|---|---|---|---|---|
| v12-crown | 99.4 (#1) | 12/12 | 24/24 | 14.25 s | 354.9 tok/s | 120.0 tok/s |
| v12-turbo | 99.0 | 12/12 | no disponible | no disponible | no disponible | 121.2 tok/s (prosa 117.5, codigo 123.1, JSON 176.5) |

No se han publicado resultados de benchmarks de referencia como MMLU, HumanEval o GSM8K; los valores anteriores miden calidad de tarea y velocidad de la decodificacion especulativa.

## Requisitos de hardware
- VRAM estimada: no se detalla en la informacion disponible; el checkpoint safetensors ocupa 1,1 GB y debe sumarse a la huella del modelo objetivo (95B en precision completa/quantizacion no especificada).
- GPU recomendada por el autor: 1x NVIDIA DGX Spark (GB10, capacidad sm_121a); no se documentan configuraciones alternativas.
- Cabe en GPU de consumo: no disponible.
- Opciones de despliegue: runtime `spark.cu v12.0.0` (no se documentan vLLM, llama.cpp, Ollama ni TGI).
- Latencia y throughput: 14,25 s en C4 (variante crown), 354,9 tok/s en C8 (crown), ~117,5-123,1 tok/s en prosa/codigo y 176,5 tok/s en JSON (turbo), y ~120 tok/s en regimen real `temp=1.0`.

## Comparativa con modelos similares

| Modelo | Parametros (drafter) | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| andginja/NemoChonk-Nano-95B-A7B-DFlash2-v12 | 559.838.464 | no disponible | 99.4 SparkIndex, ~120 tok/s temp=1.0 en DGX Spark | Apache-2.0 | Hugging Face |
| tlwu/NemoChonk-Nano-95B-A7B-DFlash2 | no disponible | no disponible | no disponible | no disponible | Hugging Face |
| mistralai/NemoChonk-Nano-95B-A7B-Preview (modelo objetivo) | 95B (A7B) | no disponible | no disponible | no disponible | Hugging Face |

## Limitaciones y advertencias
- El modelo es un drafter especulativo: no puede usarse de forma autonoma, requiere el modelo objetivo `mistralai/NemoChonk-Nano-95B-A7B-Preview` y un runtime compatible (`spark.cu v12.0.0`).
- Los resultados solo estan verificados en 1x DGX Spark (GB10 sm_121a); el comportamiento en otras GPU no esta documentado.
- No hay informacion sobre sesgos conocidos ni riesgo de alucinacion independiente del modelo base.
- La longitud de contexto, los idiomas y los tipos de cuantizacion no estan disponibles.
- La licencia Apache-2.0 permite uso comercial, pero el modelo base declarado (`mistralai/NemoChonk-Nano-95B-A7B-Preview`) y el drafter origen (`tlwu/...`) tienen condiciones propias que deben revisarse antes de produccion.
- El hub reporta 0 descargas y 0 likes, y el checkpoint se ha publicado el 2026-12-29; es una publicacion muy reciente y sin validacion externa.
- La metadato del pipeline en el hub esta marcada como no disponible.

## Enlaces
- Hugging Face: https://huggingface.co/andginja/NemoChonk-Nano-95B-A7B-DFlash2-v12
- Modelo base (objetivo): https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Drafter origen: https://huggingface.co/tlwu/NemoChonk-Nano-95B-A7B-DFlash2
- Repositorio del runtime: https://github.com/andginja/spark.cu
- SHA-256 de `model.safetensors`: 4cf4df2b8e83dbbb3de733df114b999431195db9cdde37728b80c896111644d7
