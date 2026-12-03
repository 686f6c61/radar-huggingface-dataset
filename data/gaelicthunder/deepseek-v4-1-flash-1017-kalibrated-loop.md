# GaelicThunder/DeepSeek-V4.1-Flash-1017-Kalibrated-Loop

## Resumen

Kalibrated Loop es un adaptador de bucle recurrente (recurrent-depth loop adapter) para el modelo DeepSeek-V4.1-Flash-1017, empaquetado junto con binarios nativos y parches fuente para su despliegue en dos nodos NVIDIA DGX Spark (GB10, 128 GB de memoria unificada cada uno). El repositorio lo publica el usuario GaelicThunder y combina tres piezas: los pesos del adaptador `R5-A@300` (35,4 M de parametros en FP32, 136 MB), entrenados originalmente por Jason Titus; binarios precompilados para `aarch64`/`sm_121` con CUDA 13.3 del motor TensorFold-next7-loop v1.1; y un parche fuente unificado en Zig. No es un modelo completo, sino un complemento que activa un modo de profundidad recurrente (`TF_DS_DEPTH=2`) sobre el modelo base cuantizado en EXL3 a 2,9 bpw.

La innovacion central es ejecutar dos veces las capas centrales del transformer (L24–35) mas la coda (L36–39), lo que anade 12 capas MoE activas adicionales por token. Segun las mediciones del autor, esto reduce la NLL entre un 7,4% y un 11,9% segun el dominio (codigo, italiano, prosa en ingles, tool calls) y mejora ligeramente LiveCodeBench v6, a cambio de un 26% menos de velocidad de decodificacion bruta. El modelo base es una arquitectura MoE de DeepSeek (familia V4.1) con decodificacion especulativa MTP (DSpark, `d=5`) y persistencia de KV en NVMe bit-exacta.

El interes practico del repositorio es acotado: esta disenado especificamente para hardware DGX Spark con TensorFold TP2, no es un modelo autonomo descargable y ejecutable en cualquier entorno, y su licencia Apache-2.0 aplica al codigo y a los pesos del adaptador, no necesariamente a los pesos del modelo base. Es relevante para quienes investigan tecnicas de profundidad recurrente en LLM y disponen de hardware Blackwell de NVIDIA.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (DeepSeek-V4.1) con adaptador de bucle recurrente (recurrent-depth), motor TensorFold en Zig + CUDA |
| Parametros totales | No disponible para el modelo base; el adaptador suma 35,4 M de parametros en FP32 |
| Parametros activos | No disponible (arquitectura MoE; el bucle anade 12 capas activas adicionales) |
| Longitud de contexto | No disponible de forma explicita; se menciona un pool KV compartido de 1M con 4 lanes de 400k |
| Tipos de cuantizacion | EXL3 a 2,9 bpw (pesos del modelo base); adaptador en FP32 |
| Idiomas soportados | No disponible (las evaluaciones cubren codigo, ingles e italiano) |
| Licencia | Apache-2.0 |
| Formato de pesos | Pesos del adaptador en formato `sushi-dsv41-loop-v1`; binarios nativos `aarch64`/`sm_121`; parche fuente en Zig |

## Arquitectura y entrenamiento

El modelo base es un transformer MoE de la familia DeepSeek-V4.1-Flash-1017. Sobre el se aplica un adaptador LoRA de bucle recurrente (`R5-A@300`) que hace que las capas L24–35 se ejecuten dos veces antes de la coda L36–39, incrementando la profundidad efectiva sin anadir parametros al backbone. El adaptador fue entrenado por Jason Titus mediante SFT (300 pasos) sobre datos de codigo e ingles, segun se indica en la model card; no se especifica el volumen de tokens ni la composicion exacta del dataset de entrenamiento. No consta RLHF ni DPO.

La pila tecnica incluye decodificacion especulativa MTP de DSpark con `d=5` (tres taps objetivo en `[37, 38, 39]`, posteriores al nucleo bucleado), persistencia de KV en NVMe bit-exacta con 12 planos `.pass_ring` anadidos y etiquetado `LoopTag {mode, round, core, digest}` en el fingerprint, y kernels CUDA deterministas (`--fmad=false`). El motor TensorFold esta implementado en Zig y compilado para `sm_121` (Blackwell, DGX Spark) con CUDA 13.3.

## Capacidades

- Generacion de texto y razonamiento sobre el backbone DeepSeek-V4.1-Flash-1017.
- Generacion de codigo: evaluado en LiveCodeBench v6 con mejoras marginales en modo bucle.
- Tool calling: evaluado con trazas de Hermes, con reduccion de NLL del 11,9% en modo bucle.
- Razonamiento cientifico: evaluado en GPQA-Diamond (sin mejora respecto al modo stock).
- Capacidades multilingues parciales: evaluacion en italiano e ingles.
- Decodificacion especulativa MTP (DSpark, `d=5`) con aceptacion del 57,4% en modo bucle.
- Persistencia de estado KV en NVMe bit-exacta entre reinicios (8.192 tokens restaurados en 2,03 s).
- Soporte de despliegue en topologia TP2 sobre dos DGX Spark con pool KV compartido de 1M.

## Casos de uso

- Investigacion en profundidad recurrente: permite comparar directamente `DEPTH=1` frente a `DEPTH=2` sobre el mismo backbone, con paridad de kernel verificada (34/34 PASS) y comparaciones bit-exactas de NLL.
- Evaluacion de decodificacion especulativa: util para medir como afecta el bucle recurrente a la tasa de aceptacion MTP (57,4% frente a 56,5% stock) y al throughput en hardware Blackwell.
- Despliegue en clústeres DGX Spark: el repositorio incluye binarios precompilados y un comando de descarga, lo que reduce el tiempo de puesta en marcha (arranque en 45 s) en entornos con dos nodos GB10.
- Servicio de generacion de codigo de baja latencia: con 47–75 tok/s en decodificacion nativa Zig y trazas de pensamiento un 16,4% mas cortas, adecuado para asistentes de programacion en produccion interna.
- Procesamiento de documentos largos con persistencia de estado: la restauracion bit-exacta de KV desde NVMe (8.192 tokens en 2,03 s) permite reanudar sesiones largas tras reinicios sin recomputo.
- Experimentacion con tool calling: la reduccion de NLL en trazas Hermes sugiere mejor calibracion en la generacion de llamadas a funciones, util para pipelines de agentes.
- Benchmarking reproducible: el harness de evaluacion y los checksums SHA-256 permiten replicar resultados y auditar diferencias entre versiones del motor.

## Benchmarks y rendimiento

| Metrica | Stock (`DEPTH=1`) | Kalibrated Loop (`DEPTH=2`) | Delta |
|---|---:|---:|---:|
| NLL codigo (1.606 tok) | 0,5344 | 0,4948 | -7,43% |
| NLL italiano (1.524 tok) | 0,9005 | 0,8274 | -8,12% |
| NLL prosa inglesa | 1,7204 | 1,5767 | -8,35% |
| NLL tool calls Hermes (576 tok) | 0,5402 | 0,4759 | -11,90% |
| LiveCodeBench v6 `r13` (estricto / laxo) | 9/13 / 9/13 | 9/13 / 10/13 | +1 laxo |
| LiveCodeBench `r13` truncamientos a 32k | 4 | 1 | 4x menos |
| LiveCodeBench `r13` tokens de pensamiento medios | 25.468 | 21.295 | -16,4% |
| Aceptacion DSpark | 56,5% (2,35 tok/r) | 57,4% (2,37 tok/r) | +0,9 pp |
| Velocidad de decodificacion `r13` | 63,9 tok/s | 47,2 tok/s | -26,1% |
| Decodificacion nativa Zig (suite codigo/mate/tools) | — | 60,4 tok/s (pico 60–75) | +39% vs MTP Python |
| GPQA-Diamond (25 pares, tope 16k) | 20/25 (80,0%) | 20/25 (80,0%) | 0 |
| Restauracion KV NVMe tras reinicio | — | 8.192 tok + 12 planos en 2,03 s | bit-exacta |

## Requisitos de hardware

- Dos nodos NVIDIA DGX Spark (GB10, 128 GB de memoria unificada cada uno) con CUDA 13.3 y arquitectura `sm_121`.
- Pesos del modelo base en EXL3 a 2,9 bpw: el autor menciona caches de rango de 106 GB, lo que excede una sola GPU consumer.
- Memoria adicional del modo bucle: +228 MiB por rango de arena GPU y +310 MiB de RAM activa en el rango 0.
- No cabe en GPU consumer convencionales (RTX 4090, etc.) segun los requisitos descritos.
- Despliegue mediante los binarios nativos `tensorfold-native`, `tf-dsv41-lanes` y `tf-dsv41-loop-check` incluidos en `prebuilt-sm121-cuda133/`.
- No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI; el motor es propietario (TensorFold en Zig).
- Throughput medido: 60,4 tok/s en decodificacion nativa Zig (pico 60–75 tok/s) y 47,2 tok/s en LiveCodeBench `r13` con bucle activo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Kalibrated Loop (este) | Adaptador 35,4 M sobre DeepSeek-V4.1-Flash-1017 | Pool KV 1M (4 lanes de 400k) | LiveCodeBench 10/13 laxo; GPQA 80% | Apache-2.0 | Solo para 2x DGX Spark |
| DeepSeek-V4.1-Flash-1017 (stock, `DEPTH=1`) | No disponible | No disponible | LiveCodeBench 9/13; GPQA 80% | No disponible | Modelo base publicado por DeepSeek |
| DeepSeek-V4.1-Flash-1017 + MTP Python (sin bucle) | Igual que base | No disponible | 43,5 tok/s aprox. (inferido del +39%) | No disponible | Requiere entorno Python |

No se dispone de datos de benchmarks de terceros ni de comparaciones con otros adaptadores de profundidad recurrente en la informacion proporcionada.

## Limitaciones y advertencias

- El adaptador `R5-A@300` es un SFT de 300 pasos sobre codigo e ingles; no mejora GPQA-Diamond (se mantiene en 20/25) y probablemente tenga sesgo hacia esos dominios.
- El modo bucle reduce la velocidad de decodificacion bruta un 26,1% (aunque el acortamiento de trazas compensa parcialmente el tiempo total en `r13`).
- Requiere hardware muy especifico (2x DGX Spark, `sm_121`, CUDA 13.3); no es portable a otras GPU sin recompilar el motor.
- No se documentan idiomas soportados oficialmente; las evaluaciones solo cubren ingles, italiano y codigo.
- Riesgo de alucinacion no cuantificado en la model card; no hay evaluaciones de factualidad.
- La licencia Apache-2.0 cubre el repositorio y el adaptador, pero la licencia del modelo base DeepSeek-V4.1-Flash-1017 no se especifica en la informacion disponible; verificar antes de uso comercial.
- El repositorio tiene 0 descargas y 2 likes en el momento de la consulta, por lo que la validacion por la comunidad es practicamente nula.
- Los binarios precompilados y el parche fuente dependen de la version `TensorFold-next6` como base; cambios futuros pueden romper la compatibilidad.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/GaelicThunder/DeepSeek-V4.1-Flash-1017-Kalibrated-Loop
- Codigo fuente, oracle Python y harness de evaluacion: https://github.com/GaelicThunder/Kalibrated-Loop-DeepSeek-V4.1-2x-DGX-Spark
- Adaptador original y entrenamiento: https://github.com/jasontitus/dsv41-loop-eval
- Entrenador MLX STQ: https://github.com/jasontitus/mlx-stq-trainer
- Formato de exportacion `sushi-dsv41-loop-v1`: https://github.com/beamivalice/sushi
- TensorFold (Ash Hart): https://github.com/ashhart/TensorFold
- TensorFold (Bertholomus AI): https://github.com/bertholomus/TensorFold
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1017
