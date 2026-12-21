# balllvin/Marauder-Sentiment-Decision-v1

## Resumen
Marauder-Sentiment-Decision-v1 es un encoder bidireccional de clasificacion de texto afinado por el usuario balllvin a partir de `answerdotai/ModernBERT-base` (149,6 millones de parametros). Su tarea es clasificar la postura y el tono del autor de publicaciones sobre mercados financieros en X (antes Twitter) en tres clases: `-1` bajista, `0` neutral y `+1` alcista, diferenciando la opinion del autor del mero impacto implicito de un titular.

El modelo resuelve un problema concreto de analisis de sentimiento financiero: los titulares sin opinion y las reacciones emocionales del autor se confunden con frecuencia en modelos genericos. Para ello se entreno con adjudicaciones de un modelo profesor (`BSD-1.0-Flash`) y pares de contraste entre titulares neutros y reacciones, con particiones libres de fuga temporal.

Es relevante por su estrecha especializacion y su eficiencia: con 256 tokens de contexto maximo y precision FP16/INT8 en MLX, alcanza 581,8 publicaciones por segundo en un Apple M5 Pro y una precision del 95,83 % en el conjunto adversarial `gold_stance_72`, superando a su modelo base sin refinar (87,50 %). Su licencia Apache 2.0 facilita el uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBERT (encoder transformer bidireccional) |
| Parametros totales | 149.607.171 (aprox. 149M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 256 tokens |
| Tipos de cuantizacion | FP16 y INT8 (MLX); BF16 en PyTorch |
| Idiomas soportados | ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria mlx) |

## Arquitectura y entrenamiento
El modelo es un encoder bidireccional ModernBERT-base adaptado a clasificacion de secuencias con tres etiquetas. El pipeline de entrenamiento partio de un barrido de 146.455 publicaciones historicas y una auditoria de 1.000 muestras estratificadas con el modelo profesor `BSD-1.0-Flash` (validado al 97,22 %, 70/72, en `gold_stance_72`). Las particiones se hicieron sin fuga temporal: entrenamiento con fechas `<= 2026-09-19`, calibracion y evaluacion con fechas `>= 2026-09-20`, con cero solapamiento exacto y de prefijo de 64 caracteres.

El conjunto de entrenamiento `train_stance_v3_refined` tiene 39.548 filas: 4.448 adjudicaciones del profesor (incluidos casos dificiles, desacuerdos sobre neutrales y publicaciones con emojis o jerga), 600 pares de contraste titular-reaccion y 34.500 filas de regularizacion de vocabulario consensuado. Tras diagnosticar errores iniciales de calibracion, el peso del consenso se redujo de 0,45 a 0,08, de modo que el 86,5 % de la masa de gradiente provino de adjudicaciones puras del profesor y pares de contraste. La calibracion se realizo con 600 publicaciones (`calib_stance_600`) y ajuste de temperatura con `T = 0,947526`. El formato de entrada antepone un prefijo de sector y limpia menciones y URL, conservando cashtags, numeros, porcentajes, emojis y jerga: `Sector: {SECTOR} | {texto_limpio}`.

## Capacidades
- Clasificacion de sentimiento financiero en tres clases (`-1`, `0`, `+1`) orientada a la postura del autor, no al impacto del titular.
- Clasificacion por sector: cubre 12 sectores macroeconomicos y de renta variable.
- Tratamiento de emojis, jerga financiera, cashtags (`$NVDA`), porcentajes y numeros.
- Distincion entre titulares neutros y reacciones emocionales del autor.
- Calibracion de probabilidades mediante escalado de temperatura.
- Inferencia eficiente en Apple Silicon con MLX (FP16 e INT8) y en PyTorch (`transformers`).
- No soporta generacion de texto, razonamiento generativo, tool calling, agentes, vision ni audio: es un clasificador de texto de una sola tarea.

## Casos de uso
- Monitorizacion de sentimiento en X para mesas de trading: el modelo clasifica en tiempo real publicaciones financieras por sector y postura del autor, permitiendo construir indicadores de sentimiento agregado con hasta 581,8 publicaciones por segundo en MLX FP16.
- Filtrado de ruido en titulares: gracias a los pares de contraste titular-reaccion, distingue noticias neutras de opiniones, lo que reduce falsos positivos direccionales que los modelos genericos cometen entre el 67 % y el 75 % de las veces sobre titulares sin opinion.
- Analisis retrospectivo de eventos de mercado: con particiones libres de fuga temporal y buen rendimiento en `temporal_ood` (71,50 % de precision), es adecuado para estudiar la reaccion del sentimiento ante decisiones de la Fed, datos de inflacion o resultados trimestrales.
- Alertas de riesgo reputacional o de panico: la clase `-1` captura miedo, escepticismo, sarcasmo y reacciones bajistas, util para detectar oleadas de pesimismo en sectores concretos.
- Investigacion academica en finanzas conductuales: el modelo y su rubrica de etiquetado permiten replicar estudios sobre la relacion entre tono del autor y movimientos de precio con un criterio documentado.
- Despliegue local en portatiles Apple Silicon: con carga en 0,160 s y 1.430,8 publicaciones por segundo en publicaciones cortas, puede ejecutarse en un MacBook para analisis offline sin GPU dedicada.
- Clasificacion por lotes en pipelines de datos: con lotes de 128 publicaciones en 291,65 ms (MLX FP16), encaja en procesos de enriquecimiento de datasets historicos de X.

## Benchmarks y rendimiento
Resultados publicados en la model card sobre el conjunto `heldout_stance_v3` (1.157 publicaciones) y subconjuntos:

| Modelo | Motor | `heldout_stance_v3` Acc / F1 | `temporal_ood` Acc | `hard_disagreement` Acc | `live_xapi_anon` Acc | `gold_stance_72` Acc / F1 | Titular pos/neg Acc | Puerta conductual |
|---|---|---|---|---|---|---|---|---|
| `d1-omni-600M` | MLX 8-bit | 0,4875 / 0,4846 | 0,5400 | 0,3825 | 0,5541 | 0,7222 / 0,6822 | 0,2500 / 0,3333 | — |
| `jhu-clsp/ettin-encoder-32m` | Colab BF16 | 0,5972 / 0,5964 | 0,6067 | 0,5850 | 0,5924 | 0,8194 / 0,8073 | 0,5833 / 0,5000 | 11/13 |
| `jhu-clsp/ettin-encoder-68m` | Colab BF16 | 0,6258 / 0,6238 | 0,6267 | 0,6350 | 0,5987 | 0,8333 / 0,8313 | 0,7500 / 0,6667 | 11/13 |
| `answerdotai/ModernBERT-base` sin refinar | Colab BF16 | 0,6448 / 0,6423 | 0,6583 | 0,6350 | 0,6178 | 0,8750 / 0,8737 | 0,7500 / 0,7500 | 11/13 |
| `Marauder-Sentiment-Decision-v1` | MLX FP16 | 0,6863 / 0,6740 | 0,7100 | 0,6675 | 0,6433 | 0,9583 / 0,9582 | 1,0000 / 1,0000 | 13/13 |
| `Marauder-Sentiment-Decision-v1` | MLX INT8 | 0,6897 / 0,6783 | 0,7150 | 0,6700 | 0,6433 | 0,9583 / 0,9582 | 1,0000 / 1,0000 | 13/13 |

Rendimiento en Apple M5 Pro (64 GB):

| Runtime / Precision | Carga (s) | Throughput `heldout_stance_v3` | Lote 18 | Lote 128 | Publicaciones cortas (n=600) | Paridad vs PyTorch (`max |Δprob|`) |
|---|---|---|---|---|---|---|
| `d1-omni-600M` | 0,251 | 95,0 pub/s | 230,34 ms | 1.301,40 ms | — | referencia |
| PyTorch MPS FP16 | 0,239 | 131,9 pub/s | 121,24 ms | 915,16 ms | — | referencia |
| MLX FP16 (`mx.compile`) | 0,160 | 581,8 pub/s | 71,64 ms | 291,65 ms | 1.430,8 pub/s | 0,000246 |
| MLX INT8 (`mx.compile`) | 0,171 | 557,2 pub/s | 74,46 ms | 310,53 ms | 1.475,3 pub/s | 0,002647 (acuerdo 1,000 vs FP16) |

## Requisitos de hardware
- VRAM estimada: no disponible de forma explicita; con 149,6 millones de parametros, en FP16 ocupa aproximadamente 300 MB de pesos y en INT8 unos 150 MB, mas activaciones para secuencias de hasta 256 tokens.
- GPU recomendadas: Apple Silicon con MLX (medido en M5 Pro de 64 GB); en PyTorch puede ejecutarse en GPU NVIDIA o Apple MPS en BF16/FP16.
- Cabe holgadamente en GPU de consumo: cualquier GPU con 1 GB o mas de VRAM, incluidas RTX 3060 o superiores, y en CPU para lotes pequenos.
- Opciones de despliegue: MLX (formato nativo del repo), `transformers` con PyTorch, y exportacion a ONNX o llama.cpp no documentada en la informacion disponible.
- Latencia y throughput medidos: 581,8 publicaciones por segundo en MLX FP16 con `mx.compile` y lotes agrupados; 71,64 ms para un lote de 18 y 291,65 ms para un lote de 128; 1.430,8 publicaciones por segundo en publicaciones cortas.
- Paridad numerica con PyTorch: diferencia maxima de probabilidad de 0,000246 en FP16 y 0,002647 en INT8.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | `heldout_stance_v3` F1 | `gold_stance_72` Acc | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Marauder-Sentiment-Decision-v1 | 149,6M | 256 | 0,6740 (FP16) / 0,6783 (INT8) | 0,9583 | Apache 2.0 | Hugging Face, MLX y safetensors |
| ModernBERT-base sin refinar | 149,6M | 8.192 (base) | 0,6423 | 0,8750 | Apache 2.0 | Hugging Face |
| ettin-encoder-68m | 68M | no disponible | 0,6238 | 0,8333 | Apache 2.0 | Hugging Face |
| ettin-encoder-32m | 32M | no disponible | 0,5964 | 0,8194 | Apache 2.0 | Hugging Face |
| d1-omni-600M | 600M | no disponible | 0,4846 | 0,7222 | no disponible | Hugging Face (`balllvin`) |

## Limitaciones y advertencias
- Solo ingles: no esta entrenado ni evaluado para otros idiomas.
- Contexto maximo de 256 tokens: las publicaciones mas largas se truncan y pueden perder informacion relevante.
- Dominio muy restringido: solo sentimiento financiero en X; su uso fuera de ese ambito no esta validado.
- Riesgo de alucinacion no aplica como tal al ser un clasificador, pero si de clasificacion erronea en casos ambiguos; la precision en `hard_disagreement` es del 66,75-67,00 % y en `live_xapi_anon` del 64,33 %, lo que indica margen de error apreciable en publicaciones dificiles o de cuentas anonimas.
- Dependencia del modelo profesor: el etiquetado se basa en `BSD-1.0-Flash`, por lo que los sesgos del profesor pueden heredarse.
- Sesgos de dominio: el entrenamiento proviene de un barrido historico de X, con posible sobrerrepresentacion de ciertos sectores, cuentas o periodos.
- Licencia Apache 2.0: permite uso comercial con atribucion y sin restricciones copyleft, pero no incluye garantias.
- En produccion conviene aplicar el escalado de temperatura (`T = 0,947526`) para obtener probabilidades calibradas y validar el rendimiento en la distribucion concreta de datos del usuario.

## Enlaces
- Hugging Face: https://huggingface.co/balllvin/Marauder-Sentiment-Decision-v1
- Modelo base: https://huggingface.co/answerdotai/ModernBERT-base
- Modelo profesor: https://huggingface.co/balllvin/BS-D-1.0-Flash
- Modelo comparado `d1-omni`: no disponible (referenciado como `d1-omni-600M` en la model card)
- Modelos comparados `ettin`: https://huggingface.co/jhu-clsp/ettin-encoder-32m y https://huggingface.co/jhu-clsp/ettin-encoder-68m
- Paper de ModernBERT: no disponible en la informacion proporcionada
- Repositorio de codigo o demo: no disponible en la informacion proporcionada
