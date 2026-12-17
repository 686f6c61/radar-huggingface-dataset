# JordiHugging/spark-ds41f-loop-adapter

## Resumen

`spark-ds41f-loop-adapter` es una colección de adaptadores LoRA de profundidad recurrente (recurrent-depth / looped transformer) desarrollados por el usuario JordiHugging para los modelos base `deepseek-ai/DeepSeek-V4.1-Flash-1017` y `deepseek-ai/DeepSeek-V4.1-Flash-1214`. El objetivo es inyectar bucles de ejecución adicionales sobre capas intermedias concretas (`L24-35`, `L28-35`, `L30-35`) mediante adaptadores de rango bajo, reduciendo el número de tokens generados sin degradar la precisión en tareas agénticas y de razonamiento.

El repositorio, de 2,5 GB y licencia MIT, se distribuye en formato `safetensors` con la disposición `sushi-dsv41-loop-v1` y está pensado para ejecutarse con los runtimes `christopherowen/spark-ds41f` (CUDA/TileLang, con ruta MXFP8 fusionada) y `beamivalice/sushi` (`--loop <dir>`). Los adaptadores se entrenaron en un Apple M3 Ultra de 512 GB con el entrenador `mlx-stq-trainer` y se publican como checkpoints de distinto tamaño (desde 4,35 M hasta 61,87 M de parámetros adaptados).

La relevancia actual reside en que propone un mecanismo de "loop adapters" que permite a un modelo MoE de gran tamaño ganar capacidad de razonamiento iterativo sin reentrenar los pesos base, con reducciones declaradas de entre el 26 % y el 45 % en tokens de salida en varias baterías de evaluación internas.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | LoRA sobre transformer con profundidad recurrente (looped transformer); modelo base DeepSeek-V4.1-Flash |
| Parámetros totales | No disponible (los adaptadores varían entre 4,35 M y 61,87 M de parámetros adaptados según checkpoint) |
| Parámetros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantización | MXFP4 / MXFP8 (formato del modelo base); adaptadores en safetensors |
| Idiomas soportados | No disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (layout `sushi-dsv41-loop-v1`) |

## Arquitectura y entrenamiento

Los adaptadores se aplican como LoRA de rango `r=8`, `r=16`, `r=32` o `r=64` (con `entry_rank=128` en la familia AC-8) sobre un subconjunto de capas del modelo base: las variantes publicadas cubren `L24-35` (12 capas), `L28-35` (8 capas) y `L30-35` (6 capas), dejando congeladas las capas `L38-39`. El mecanismo de "loop" permite ejecutar un segundo pase (Gear 2) sobre el tramo adaptado, o bien un único pase de 40 capas (Gear 1, `1-Pass 40L`) con `anchor_only` y `anchor_1pass` activados.

El entrenamiento se realizó en un Apple M3 Ultra de 512 GB con el fork `JordiPosthumus/mlx-stq-trainer` (rama `feat/concise-loop-sft-v3`), combinando SFT con DPO normalizado por turno (`TB-GAE`) que preserva las etiquetas think y aplica una compuerta de brevedad `p_pass^2`. La evaluación se hizo sobre conjuntos internos (`Golden-Val48`, `Agentic19`, `GroundedFaith-64`, `DSH + Hermes`, `LiveCodeBench v6 Hard-20`, `GPQA Diamond`, `Firecrawl-Epistemic-10`, `AntiRep-6 @ 64k`) con métricas de NLL, precisión Pass@1 y distribución de longitud de tokens.

## Capacidades

- Generación de texto y razonamiento multi-paso con modo "think" (etiquetas think preservadas durante el entrenamiento).
- Razonamiento agéntico: la model card reporta `18/19` en `Agentic19` con la variante `tiny-erc1` y `16/19` en `adapter-candidate-8-12l_l24_35_tbgae`.
- Uso de herramientas y function calling: evaluado en `DSH + Hermes` (`16/16` en `tiny-erc1`, `16/16` con `-45,4 %` de tokens en AC-8).
- Generación de código: `17/20` en `LiveCodeBench v6 Hard-20` con `5/5` en LeetCode Hard (variante `tiny-erc1`).
- Razonamiento científico: `181/198` en `GPQA Diamond` con `-26,3 %` de tokens medianos (variante `simple-candidate-1` sobre base 1017).
- Fidelidad con fuentes: `24/24` en `GroundedFaith-Hard24` y `63/64` en modo Think sobre `GroundedFaith-64`.
- Ejecución en modo bucle (Gear 2) o en un único pase (Gear 1) sin cambiar los pesos base.
- Capacidades multilingües: no disponibles en la información proporcionada.

## Casos de uso

- Atención al cliente automatizada: el adaptador reduce la longitud media de las respuestas entre un 26 % y un 45 % en las baterías declaradas, lo que abarata el coste por conversación en despliegues de alto volumen con el modelo base DeepSeek-V4.1-Flash.
- Pipelines de agentes con tool calling: los resultados `16/16` en `DSH + Hermes` y `18/19` en `Agentic19` lo hacen adecuado para orquestadores que encadenan llamadas a herramientas en varios pasos.
- Generación de código asistida en IDE o CI: los `17/20` en `LiveCodeBench v6 Hard-20` y `5/5` en LeetCode Hard permiten integrarlo en revisión automática de parches o generación de tests.
- Razonamiento científico y respuesta con fuentes: `181/198` en `GPQA Diamond` y `24/24` en `GroundedFaith-Hard24` lo orientan a asistentes de documentación técnica que deben citar evidencia.
- Investigación sobre profundidad recurrente: el repositorio publica ablaciones controladas entre `1-Pass` y `2-Pass` sobre distintas geometrías (`12L`, `8L`, `6L`), útil para estudiar el compromiso entre NLL y coste computacional.
- Evaluación de runtimes alternativos: al estar formateado para `beamivalice/sushi` y `christopherowen/spark-ds41f`, sirve para comparar rutas CUDA/TileLang frente a rutas MLX sobre el mismo modelo base.
- Control de verbosidad en producción: la compuerta de brevedad `p_pass^2` y el modo `anchor_1pass` permiten fijar presupuestos de tokens de salida sin reentrenar el modelo base.

## Benchmarks y rendimiento

Resultados declarados en la model card (NLL sobre `Golden-Val48`, precisión Pass@1 en baterías internas):

| Checkpoint | Span adaptado | Gear 1 (1-Pass 40L) NLL | Gear 2 (2-Pass) NLL |
|---|---|---:|---:|
| Stock (T=1) | 0 (40L base) | 0,311941 | — |
| `adapter-candidate-7.1` | L24-35 + L36-37 (61,87 M) | 0,303392 | 0,303761 |
| `adapter-candidate-8-12l_l24_35_tbgae` | L24-35 + L36-37 (61,87 M) | 0,303458 | 0,305149 |
| `adapter-candidate-8-8l_l28_35` | L28-35 + L36-37 (45,54 M) | 0,303169 | 0,305205 |
| `adapter-candidate-8-6l_l30_35` | L30-35 + L36-37 (37,38 M) | 0,302996 | 0,305053 |

Otras cifras declaradas:

| Batería | Resultado | Condición |
|---|---|---|
| `Agentic19` (tiny-erc1) | 18/19 | vs 16/19 Stock 1214, -35,5 % mediana / -17,6 % media de tokens |
| `GroundedFaith-Hard24` (tiny-erc1) | 24/24 | -5,0 % tokens |
| `Direct` (tiny-erc1) | 21/24 | 0,0 % drift |
| `DSH + Hermes` (tiny-erc1) | 16/16 | — |
| `LiveCodeBench v6 Hard-20` (tiny-erc1) | 17/20 | 5/5 LeetCode Hard, -26,5 % mediana de tokens |
| `GPQA Diamond` (simple-candidate-1, base 1017) | 181/198 | -26,3 % mediana de tokens |
| `GroundedFaith-64` (AC-8 12L, Gear 1) | 63/64 Think / 59/64 Direct | 218 t mediana |
| `DSH + Hermes` (AC-8 12L, Gear 1) | 16/16 | 881 t mediana, -45,4 % mediana vs Stock |
| `Agentic19` (AC-8 12L, Gear 1) | 16/19 | 6.213 t mediana, -39,1 % mediana vs Stock |
| `Firecrawl-Epistemic-10` (AC-8 12L, Gear 1) | 22/30 | 0 skips |
| `AntiRep-6 @ 64k` (AC-8 12L) | 6/6 | rep8 = 0,0 |
| Throughput single-stream Gear 2 | 1,242x (+24,2 %) | relativo a Gear 1 |
| `GPQA Diamond` (AC-7.1 Gear 1) | 180/198 (90,91 %) | single-epoch |
| `LCB Hard-20` (AC-7.1 Gear 1) | 18/20 (90,0 %) | 0 caps |

Nota del autor: no se publican benchmarks de wall-clock ni throughput de Spark contra ramas `candidate-NN` no liberadas.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el modelo base DeepSeek-V4.1-Flash en MXFP4/MXFP8 condiciona el requisito, y los adaptadores añaden entre 4,35 M y 61,87 M de parámetros (repositorio de 2,5 GB).
- GPU recomendadas: no disponible; el runtime `christopherowen/spark-ds41f` usa CUDA/TileLang y la variante `candidate-82` con `TP=3`, lo que sugiere despliegues multi-GPU de gama alta.
- ¿Cabe en GPU de consumo? No disponible; no se especifica.
- Opciones de despliegue: `christopherowen/spark-ds41f` (CUDA/TileLang, con overlays `candidate-81-fast` y `candidate-78-fast`), `beamivalice/sushi` (`--loop <dir>`), y entrenamiento con `JordiPosthumus/mlx-stq-trainer` en Apple Silicon.
- Latencia y throughput: solo se declara una mejora relativa de `1,242x` (+24,2 %) en throughput single-stream de Gear 2 frente a Gear 1 sobre AC-8 12L, y `1,273x` (+27,3 %) en AC-7.1 Gear 1. No hay cifras absolutas.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `spark-ds41f-loop-adapter` (este) | Adaptadores de 4,35 M a 61,87 M sobre DeepSeek-V4.1-Flash | No disponible | NLL Golden-Val48 0,302996 (mejor AC-8) | MIT | Hugging Face, 0 descargas, 2 likes |
| `deepseek-ai/DeepSeek-V4.1-Flash-1017` (base) | No disponible | No disponible | NLL Golden-Val48 0,311941 | No disponible | Hugging Face (referenciado como base) |
| `deepseek-ai/DeepSeek-V4.1-Flash-1214` (base) | No disponible | No disponible | `16/19` Agentic19 Stock | No disponible | Hugging Face (referenciado como base) |

No se dispone de datos de otros adaptadores de profundidad recurrente comparables en la información proporcionada.

## Limitaciones y advertencias

- Repositorio con 0 descargas y 2 likes: no hay evidencia de uso en producción ni validación independiente.
- Todos los benchmarks son internos del autor (`Golden-Val48`, `Agentic19`, `GroundedFaith-64`, `DSH + Hermes`, `Firecrawl-Epistemic-10`, `AntiRep-6`), sin comparación pública contra terceros.
- El autor declara explícitamente que no publica benchmarks de wall-clock ni throughput de Spark contra ramas `candidate-NN` no liberadas.
- Los adaptadores dependen de checkpoints base concretos (`DeepSeek-V4.1-Flash-1017` y `-1214`); no son portables a otros modelos sin reentrenamiento.
- El repositorio referencia ramas y overlays (`candidate-78-fast`, `candidate-81-fast`, `candidate-82`) que pueden no estar estables; la integración con `spark-ds41f` requiere PR #1357 y configuración de variables de entorno (`VLLM_DS41_LOOP_DEPTH`, `VLLM_DS41_LOOP_ANCHOR_ONLY`, `VLLM_DS41_LOOP_ANCHOR_1PASS`, `VLLM_DS41_LOOP_CD_OMEGA`).
- No se especifican idiomas soportados ni longitud de contexto; no se puede asumir cobertura multilingüe.
- Parte del material (checkpoints `tiny-erc1`, `NanoERC1`, `PicoERC1`, datasets de 900 filas) se anuncia como "en pipeline" y puede no estar publicado.
- Licencia MIT del adaptador, pero el uso comercial efectivo depende también de la licencia del modelo base DeepSeek-V4.1-Flash, no disponible en la información proporcionada.
- Riesgo de alucinación no evaluado de forma independiente; las métricas de fidelidad son del propio autor.

## Enlaces

- Hugging Face: https://huggingface.co/JordiHugging/spark-ds41f-loop-adapter
- Repositorio de datasets y recibos: https://github.com/JordiPosthumus/ExamReflex
- Runtime `spark-ds41f` (rama `feat/erc1-zero-loop-1pass-cudagraph-lora`): https://github.com/JordiPosthumus/spark-ds41f/tree/feat/erc1-zero-loop-1pass-cudagraph-lora
- PR #1357 en `christopherowen/spark-ds41f`: https://github.com/christopherowen/spark-ds41f/pull/1357
- Entrenador `mlx-stq-trainer` (fork): https://github.com/JordiPosthumus/mlx-stq-trainer/tree/feat/concise-loop-sft-v3
- Entrenador `mlx-stq-trainer` (original): https://github.com/jasontitus/mlx-stq-trainer
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1017
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
