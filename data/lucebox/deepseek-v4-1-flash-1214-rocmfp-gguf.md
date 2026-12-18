# Lucebox/DeepSeek-V4.1-Flash-1214-ROCMFP-GGUF

## Resumen

DeepSeek-V4.1-Flash-1214-ROCMFP-GGUF es un conjunto de cuantizaciones GGUF del modelo base `deepseek-ai/DeepSeek-V4.1-Flash-1214` (revision `8108c1f4`), publicadas por Lucebox para su motor de inferencia ROCm `luce_server`. El modelo es un transformer de tipo MoE (mixture of experts) con decodificacion especulativa (DSpark) y modo de razonamiento conciso (concise-reasoning), orientado a generacion de texto y tareas de razonamiento, codigo y matematicas.

La relevancia de esta publicacion radica en las cuantizaciones personalizadas `ROCMFP` (formato propietario de baja precision para expertos, con `fp2s`/`fp3` y calibracion mediante una matriz de importancia de 262.144 tokens, `IM1214`), que reducen el peso de los expertos a 164-179 GiB y permiten ejecutar el modelo completo en configuraciones de 192 GB de VRAM (AMD Radeon AI PRO R9700 + Ryzen AI MAX+ PRO 495). La variante "Fast" reduce los tokens de salida un 21,7% de media (-38,9% en codigo) con una mejora de +2,3 pp de precision en el conjunto de evaluacion propio.

El repositorio ocupa 1199,7 GB e incluye pesos cuantizados, un drafter especulativo DSpark y un encoder de vision `mmproj-BF16`. Se publica bajo licencia MIT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con decodificacion especulativa (DSpark) y encoder de vision ViT de 32 capas |
| Parametros totales | No disponible |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible (la matriz de importancia se calibro con 262.144 tokens) |
| Tipos de cuantizacion | `ROCMFP2S` (`fp2s` expertos, `fp3` down L0-9), `ROCMFP23S` (`fp2s` gate/up, `fp3` down L0-39), `Q8_0` denso, `Q2_K`/`Q4_K` (drafter), `MXFP4`/`Q8_0` (drafter), `BF16` (mmproj) |
| Idiomas soportados | Ingles (`en`) |
| Licencia | MIT |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

El modelo base es un transformer de tipo MoE (mixture of experts) con una rama de vision basada en un ViT de 32 capas mas un aligner (266 tensores en `mmproj-BF16`). Incluye un modulo de decodificacion especulativa denominado DSpark, con tensores `mtp.*` del checkpoint 1214, que se distribuye como drafter independiente en dos cuantizaciones (`Q2_K`/`Q4_K` de 4,6 GiB y `MXFP4`/`Q8_0` de 7,4 GiB). Tambien incorpora tablas Engram embebidas que se leen in situ.

Las cuantizaciones ROCMFP se calibraron con una matriz de importancia de 262.144 tokens (`IM1214`) recogida directamente sobre los pesos 1214. La evaluacion de calidad de cuantizacion sobre 8.184 tokens retenidos frente al profesor FP4 muestra KL top-256 de 0,1947 (MIX10-IM1214, 80,2% Top-1, PPL 9,70) y 0,1576 (ROCMFP23S-IM1214, 82,5% Top-1, PPL 9,45). No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron RLHF o DPO.

## Capacidades

- Generacion de texto y razonamiento en ingles.
- Razonamiento matematico (MATH-500: 80,0% en la variante Fast, 32/40).
- Generacion de codigo con ejecucion verificada (HumanEval: 95,0% en Fast, 38/40).
- Conocimiento general de nivel avanzado (MMLU-Pro: 90,0% en Fast, 45/50).
- Tool calling / function calling en formato DSML (8/8 en el conjunto de pruebas propio).
- Modos de esfuerzo de razonamiento (`reasoning_effort`): `none` emite 0 tokens de razonamiento; `low` y `high` conmutan de forma limpia (6/6).
- Razonamiento conciso (concise-reasoning): reduce tokens de salida manteniendo o mejorando la precision.
- Capacidades de vision y Computer Use mediante `mmproj-BF16` (encoder ViT de 32 capas).
- Decodificacion especulativa con drafter DSpark (aceptacion ponderada por tokens del 71,1% en la variante Fast).
- Cumplimiento de restricciones multi-regla en prompts largos (LongSysPrompt-12: 12/12 en Fast).

## Casos de uso

- Generacion de codigo en produccion: con 95,0% en HumanEval y soporte de tool calling DSML, el modelo puede integrarse en pipelines de CI/CD para generar parches, tests y refactorizaciones, con un 38,9% menos de tokens de salida en la variante Fast.
- Razonamiento matematico asistido: util en tutoria o verificacion de soluciones paso a paso (80,0% en MATH-500), con modo de razonamiento conciso para reducir coste por consulta.
- Agentes multi-paso con herramientas: el soporte de function calling y los modos `reasoning_effort` permiten orquestar agentes que alternan razonamiento profundo y respuestas directas segun la tarea.
- Atencion al cliente automatizada con restricciones: LongSysPrompt-12 al 100% en la variante Fast indica capacidad para seguir reglas multiples en prompts largos, adecuado para flujos con politicas estrictas.
- Analisis de documentos e imagenes (Computer Use): el encoder ViT de 32 capas permite interpretar capturas de pantalla o documentos visuales en flujos de automatizacion de escritorio.
- Evaluacion de modelos y benchmarking interno: el repositorio incluye drafter y pesos calibrados para reproducir las metricas publicadas en `luce_server`, util para validar despliegues antes de produccion.
- Despliegue en hardware AMD de gran memoria: pensado para configuraciones de 192 GB (Radeon AI PRO R9700 + Ryzen AI MAX+ PRO 495) donde todos los expertos residen en memoria, evitando offload a CPU.

## Benchmarks y rendimiento

Resultados publicados por el autor en `luce_server` con `MIX10-IM1214` + `DSpark-draft-Q2K-Q4K`, `reasoning_effort="high"`, `temp=0.0`, `max_tokens=4096`:

| Benchmark | Base MIX10-IM1214 | Fast MIX10-IM1214 | Delta precision | Delta tokens |
|---|---:|---:|---:|---:|
| MATH-500 (0:40, L1-5) | 32/40 (80,0%) · 29.892 tok | 32/40 (80,0%) · 24.606 tok | 0,0 pp | -17,7% |
| HumanEval (0:40, exec) | 36/40 (90,0%) · 35.324 tok | 38/40 (95,0%) · 21.579 tok | +5,0 pp | -38,9% |
| MMLU-Pro (0:50, 10-way) | 44/50 (88,0%) · 25.796 tok | 45/50 (90,0%) · 25.085 tok | +2,0 pp | -2,8% |
| Combinado (130 problemas) | 112/130 (86,2%) · 91.012 tok | 115/130 (88,5%) · 71.270 tok | +2,3 pp | -21,7% |
| LongSysPrompt-12 | 11/12 (91,7%) | 12/12 (100,0%) | +1 pass | — |
| ToolCall-8 / EffortModes-6 / Integrity-6 | 19/20 (8/8, 6/6, 5/6) | 19/20 (8/8, 6/6, 5/6) | 0 drop | -14,4% TC |

Calidad de cuantizacion sobre 8.184 tokens retenidos frente al profesor FP4:

| Build | Expertos enrutados | Bytes de expertos | Tamano | KL top-256 | Top-1 | PPL |
|---|---|---:|---:|---:|---:|---:|
| Profesor (1214 FP4) | Referencia | 269 GiB | 510 GB | 0,0000 | 100,0% | 8,73 |
| ROCMFP2S-MIX10-IM1214 | fp2s, fp3 down L0-9, IM1214 | 164 GiB | 388 GB | 0,1947 | 80,2% | 9,70 |
| ROCMFP23S-IM1214 | fp2s gate/up, fp3 down L0-39, IM1214 | 179 GiB | 405 GB | 0,1576 | 82,5% | 9,45 |

## Requisitos de hardware

- VRAM estimada: las variantes principales ocupan 388 GB (MIX10-IM1214) y 405 GB (ROCMFP23S-IM1214) en disco, con 164-179 GiB de expertos. El drafter anade 4,6-7,4 GiB y el encoder de vision 0,90 GiB.
- Configuracion recomendada por el autor: 192 GB de VRAM en un sistema Lucebox (AMD Radeon AI PRO R9700 + Ryzen AI MAX+ PRO 495) con todos los expertos residentes en memoria.
- La variante ROCMFP23S-IM1214 (405 GB) se indica para configuraciones de dos cajas o mayores.
- No cabe en GPUs de consumo (RTX 4090, 24 GB) ni en A100/H100 individuales (80 GB) sin offload masivo.
- Motor de despliegue: `luce_server` (ROCm), con perfil `--profile ds41-r9700-gorgon` para el drafter recomendado.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| DeepSeek-V4.1-Flash-1214 (base, revision 8108c1f4) | No disponible | No disponible | MIT | Hugging Face (`deepseek-ai/DeepSeek-V4.1-Flash-1214`) |
| DeepSeek-V4.1-Flash-1214 ROCMFP2S-MIX10-IM1214 (este repo) | No disponible | No disponible | MIT | Hugging Face (`Lucebox/...`) |
| DeepSeek-V4.1-Flash-1214 ROCMFP23S-IM1214 (este repo) | No disponible | No disponible | MIT | Hugging Face (`Lucebox/...`) |
| Builds 1017 (septiembre/octubre, referencia del autor) | No disponible | No disponible | MIT | Hugging Face (`Lucebox/...`) |

No se dispone de datos de parametros ni contexto de los modelos comparados en la informacion proporcionada; las diferencias documentadas se limitan a la calidad de cuantizacion (KL, Top-1, PPL) y al tamano de los expertos.

## Limitaciones y advertencias

- Solo soporta ingles (`en`); no hay datos de capacidades multilingues.
- El modelo es una cuantizacion de baja precision (`fp2s`/`fp3` en expertos): la KL de 0,1576-0,1947 frente al profesor implica degradacion medible, con Top-1 del 80,2-82,5%.
- Los benchmarks publicados son conjuntos propios del autor (130 preguntas oficiales de Hugging Face mas 32 comprobaciones de seguridad y tool calling), no evaluaciones independientes.
- El despliegue requiere `luce_server` y hardware AMD ROCm especifico; no se documenta compatibilidad con vLLM, llama.cpp, Ollama o TGI.
- Requisitos de memoria muy elevados (388-405 GB en disco, 192 GB de VRAM recomendados): no apto para entornos de consumo.
- Riesgo de alucinacion no cuantificado en la informacion disponible.
- El repositorio ocupa 1199,7 GB; la descarga y el almacenamiento son costosos.
- La licencia MIT se aplica al repositorio de cuantizacion; no se detallan restricciones adicionales del modelo base en la informacion disponible.
- El recuento de parametros no esta verificado y no debe inferirse el tamano de pesos ni la VRAM a partir de el.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Lucebox/DeepSeek-V4.1-Flash-1214-ROCMFP-GGUF
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- Motor `luce_server`: https://github.com/Luce-Org/lucebox
- LuceLoop 26B Fast: https://huggingface.co/Lucebox/LuceLoop-26B-Fast-GGUF
- LuceQwen4-35B-Fast: https://huggingface.co/Lucebox/LuceQwen4-35B-Fast-GGUF
