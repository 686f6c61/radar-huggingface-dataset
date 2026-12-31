# javipercor/minigolfo-golfo-titan-v5-s102

## Resumen

Golfo-Titán v5 (`golfo-titan-v5-s102`) es un modelo de lenguaje causal de tipo mezcla de expertos (MoE) desarrollado por Javipercor en el marco del benchmark Minigolfo del proyecto CervantesLabs/parametro-golfo. El modelo aborda una tarea muy concreta: modelar texto en cuatro lenguas iberorromances y vascuence (castellano, catalan, gallego y euskera) con un presupuesto de computo acotado a menos de 3 × 10^17 FLOPs, lo que exige arquitecturas y regimenes de entrenamiento muy eficientes en parametros.

El checkpoint presentado corresponde al corte final (`ck_100`) de una serie de cinco cortes verificados, y alcanza un BPB ponderado de 0,9454 en el examen v1.2 de Minigolfo, lo que supone una mejora sustancial respecto al corte inicial `ck_010` (BPB 1,1813). Con 714.225.558 parametros totales pero solo 65.165.078 activos, el modelo explota la dispersidad de expertos para reducir el coste de inferencia y de entrenamiento.

Su relevancia actual es metodologica y de nicho: documenta de forma reproducible un entrenamiento MoE sobre un dataset publico (rubenfb23/parametro-golfo-train) con auditoria de FLOPs (FlopCounterMode MATH causal), EMA y verificacion numerica de PR, y sirve como referencia citable para quienes investigan modelos multilingues ibericos en regimenes de bajo presupuesto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal de mezcla de expertos (MoE) |
| Parametros totales | 714.225.558 |
| Parametros activos | 65.165.078 |
| Longitud de contexto | 1.000 tokens (ventana fija) |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; no se especifican variantes GGUF ni cuantizadas) |
| Idiomas soportados | castellano (es), catalan (ca), gallego (gl), euskera (eu) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (repositorio de 14,3 GB) |

## Arquitectura y entrenamiento

El modelo es un transformer causal con arquitectura MoE en la que los 714.225.558 parametros totales se reparten entre expertos, activando solo 65.165.078 por token (ratio de activacion inferior al 10 %). Los `buffers` representan un 0,088 % del total, un dato inusualmente bajo que sugiere un diseno de capas casi enteramente parametrizado. La model card no detalla el numero de expertos, el mecanismo de enrutamiento ni la dimension de cada experto.

El entrenamiento consume 760.832 filas del dataset `rubenfb23/parametro-golfo-train` (revision `afaac338583a34e7437504a26f2bfb12f7424285`): las primeras 500.000 filas distintas en orden secuencial mas una vuelta 2 desde la fila 0, con `filas_repetidas = 260.832`, equivalente a 1,5217 epocas. El computo total reportado es de 2,9748 × 10^17 FLOPs segun la formula 6·N_act·D, con una auditoria extendida que combina FlopCounterMode MATH causal, Polar Express 6 y EMA, que arroja 2,9132 × 10^17 FLOPs (margen de +2,52 PF bajo el limite de 3 × 10^17). La verificacion de la PR #149 en GPU FP32 (`ck_100`) reporta `future_diff = 0,0`, `batch_diff = 2,1e-5` y `logsumexp_err = 2,4e-7`. No se documenta el uso de RLHF o DPO.

## Capacidades

- Modelado de lenguaje causal y calculo de perplejidad/BPB sobre castellano, catalan, gallego y euskera.
- Generacion de texto condicionada a un contexto fijo de 1.000 tokens con el tokenizador oficial `spanislm-16k-baseline` (`prefix_token_id=1`).
- Evaluacion reproducible en el examen v1.2 de Minigolfo con `lm_eval==0.4.13` en FP32.
- Buen comportamiento relativo en castellano (BPB 0,8639) y catalan (0,9357), algo inferior en gallego (0,9940) y euskera (1,0693).
- No se declara soporte de tool calling, function calling, agentes, vision, audio ni modo de razonamiento con etiquetas think.

## Casos de uso

- Evaluacion comparativa de modelos MoE de bajo presupuesto: permite reproducir la curva de BPB por corte (`ck_010` a `ck_100`) bajo el examen v1.2 de Minigolfo y comparar arquitecturas con el mismo protocolo.
- Investigacion en lenguas minoritarias ibericas: el checkpoint proporciona un punto de partida cuantificable para gallego y euskera, lenguas habitualmente con menos representacion en modelos publicos, con metricas separadas por idioma.
- Experimento de destilacion o adaptacion de contexto corto: su ventana fija de 1.000 tokens lo hace adecuado como base para tareas de clasificacion o puntuacion de fragmentos breves en un marco de coste controlado.
- Reproduccion de auditorias de FLOPs: el modelo sirve como ejemplo documentado de verificacion de una restriccion de computo mediante FlopCounterMode MATH causal.
- Generacion de texto muy acotada en entornos sin GPU de datacenter: al activar solo ~65 millones de parametros, puede ejecutarse en hardware modesto (ver seccion de hardware) en tareas de puntuacion o completado de frases cortas.
- Benchmarks de robustez numerica: los datos de `future_diff`, `batch_diff` y `logsumexp_err` lo convierten en una referencia para comparar precision de inferencia FP32 entre implementaciones.
- Docencia y formacion: ejemplo real y reproducible de una arquitectura MoE entrenada desde cero con dataset publico y licencia Apache-2.0.

## Benchmarks y rendimiento

La model card publica la evolucion de BPB por corte en el examen v1.2 (FP32, `lm_eval==0.4.13`):

| Corte | ES | CA | GL | EU | BPB ponderado ↓ |
|---|---:|---:|---:|---:|---:|
| `ck_010` | 1,0625 | 1,1863 | 1,2397 | 1,3558 | 1,1813 |
| `ck_025` | 0,9522 | 1,0511 | 1,1090 | 1,2072 | 1,0543 |
| `ck_050` | 0,9018 | 0,9882 | 1,0448 | 1,1327 | 0,9939 |
| `ck_075` | 0,8781 | 0,9560 | 1,0130 | 1,0928 | 0,9636 |
| **`ck_100`** | **0,8639** | **0,9357** | **0,9940** | **1,0693** | **0,9454** |

No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks estandar en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en FP32: ~2,8-3,0 GB para los 714 millones de parametros totales, mas overhead de activaciones, buffers y contexto (1.000 tokens, relativamente reducido).
- VRAM estimada en FP16/BF16 (si se convierte externamente): ~1,5 GB de pesos mas overhead; no se distribuyen variantes cuantizadas en el repositorio.
- GPU recomendadas: tarjetas consumer como RTX 3060 12 GB, RTX 4070/4080 o RTX 4090 pueden alojarlo sin cuantizacion. La model card cita verificaciones en GPU FP32 sin modelo especifico.
- Cabe sin problemas en GPU consumer: el limite realista estaria en tarjetas con al menos 4-6 GB de VRAM, considerando el estado de cache del enrutamiento MoE.
- Opciones de despliegue no documentadas en la model card. Al estar en formato safetensors, encaja en frameworks como Hugging Face Transformers/vLLM, pero no se confirma compatibilidad con llama.cpp, Ollama ni TGI.
- Latencia y throughput no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros totales / activos | Contexto | Licencia | Rendimiento documentado | Disponibilidad |
|---|---|---|---|---|---|
| Golfo-Titan v5 (`golfo-titan-v5-s102`) | 714,2M / 65,2M | 1.000 tokens | Apache-2.0 | BPB ponderado 0,9454 (Minigolfo v1.2) | Hugging Face |
| Golfo-Titan v3.1 (`@Javipercor`, PR #252) | no disponible | no disponible | no disponible | no disponible | Referenciado como antecesor |
| Alberti-v4 (`@Iznardo`, PR #193) | no disponible | no disponible | no disponible | no disponible | Referenciado como base derivada |
| moe128g-sobre-alberti-v4 / moe128g-ns5 (`@Neorichi`, PR #211, #212, #251) | no disponible | no disponible | no disponible | no disponible | Referenciados como base derivada |

## Limitaciones y advertencias

- Ventana de contexto muy limitada (1.000 tokens fijos): inviable para tareas que requieran coherencia a largo plazo, documentos extensos o dialogos multi-turno largos.
- El BPB en euskera (1,0693) y gallego (0,9940) es notablemente peor que en castellano (0,8639), por lo que la calidad cualitativa en estas dos lenguas sera inferior.
- No se documentan capacidades de instruccion, alineamiento (RLHF/DPO) ni uso de plantillas de prompt; se trata de un modelo causal puro de preentrenamiento, no de un modelo de chat.
- No se reportan benchmarks estandar (MMLU, HumanEval, GSM8K), por lo que no hay evidencia de rendimiento en razonamiento, codigo o matematicas.
- Metadatos del repositorio extremadamente recientes (creado el 2026-12-31, 0 descargas y 0 likes), lo que implica ausencia de validacion comunitaria.
- El pipeline del repositorio no esta declarado (`no disponible`), lo que puede complicar el uso automatico con `AutoModel`.
- Licencia Apache-2.0 permite uso comercial, pero las obras derivadas declaradas (`parametro-golfo`, `alberti-v4`, `moe128g-sobre-alberti-v4`, `Golfo-Titan v3.1`) exigen comprobar sus terminos si se redistribuye el modelo o se construyen derivados.
- Riesgo de alucinacion intrinseco a un modelo de ~65M parametros activos sin fine-tuning de instrucciones: no apto para respuestas factuales no verificadas.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/javipercor/minigolfo-golfo-titan-v5-s102
- Benchmark Minigolfo (CervantesLabs/parametro-golfo): https://github.com/cervanteslabs/parametro-golfo
- Dataset de entrenamiento: https://huggingface.co/datasets/rubenfb23/parametro-golfo-train
