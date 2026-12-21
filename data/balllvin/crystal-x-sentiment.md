# balllvin/crystal-x-sentiment

## Resumen

`crystal-x-sentiment` (publicado internamente como Marauder-Sentiment-Decision-v1) es un encoder bidireccional de una sola tarea, afinado a partir de `answerdotai/ModernBERT-base` (~149,6 M de parametros, contexto maximo de 256 tokens), desarrollado por el usuario balllvin. Su proposito es clasificar la postura y el tono del autor de publicaciones de X (Twitter) sobre 12 sectores macroeconomicos y de renta variable, con tres clases: `-1` (bajista), `0` (neutral) y `+1` (alcista).

La diferencia clave frente a clasificadores genericos de sentimiento financiero es que no evalua el impacto implicito de un titular, sino la reaccion personal del autor: un titular sin opinion debe etiquetarse como `0`, mientras que el mismo titular acompanado de emojis o jerga alcista pasa a `+1`. Para ello se apoyo en un modelo maestro de adjudicacion (`BSD-1.0-Flash`, `balllvin/BS-D-1.0-Flash`) y en pares de contraste titular/reaccion.

Es relevante porque demuestra un flujo completo de destilacion con datos etiquetados por un juez, calibracion de temperatura y despliegue nativo en Apple Silicon via MLX, con un rendimiento declarado de hasta 581,8 publicaciones por segundo en FP16 sobre un M5 Pro. El repositorio ocupa 0,6 GB y se distribuye bajo licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder bidireccional (ModernBERT-base) |
| Parametros totales | 149.607.171 (~149,6 M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 256 tokens |
| Tipos de cuantizacion | FP16 y INT8 (MLX); BF16 en PyTorch |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria MLX; compatible con transformers) |
| Tarea | Clasificacion de texto (3 clases: -1, 0, +1) |
| Modelo base | answerdotai/ModernBERT-base |
| Tamano del repositorio | 0,6 GB |
| Descargas / likes | 61 / 0 |

## Arquitectura y entrenamiento

El modelo es un encoder bidireccional ModernBERT-base con cabeza de clasificacion de secuencia, limitado a 256 tokens de entrada. El preprocesado normaliza el texto eliminando menciones y URL, pero conserva cashtags (`$NVDA`), numeros, porcentajes, emojis y jerga. El formato de entrada es `Sector: {SECTOR} | {texto_limpio}`, lo que condiciona la clasificacion al sector indicado.

El entrenamiento se estructuro en tres fases. Primero se puntuaron 146.455 publicaciones historicas con un modelo local (`d1-omni` en MLX 8 bits) y se auditaron 1.000 muestras estratificadas con `BSD-1.0-Flash` bajo la rubrica de postura del autor; el acuerdo con la etiqueta original fue del 51,7 % frente al 39,6 % de `d1-omni`. Despues se valido el maestro `BSD-1.0-Flash` (Metal INT8) con un 97,22 % (70/72) en el conjunto adversarial `gold_stance_72`. Finalmente se construyeron particiones sin fuga temporal (entrenamiento con fecha <= 2026-09-19, calibracion/evaluacion >= 2026-09-20, sin solapamiento exacto ni de prefijo de 64 caracteres).

El conjunto `train_stance_v3_refined` contiene 39.548 filas: 4.448 adjudicaciones de `BSD-1.0-Flash` sobre casos dificiles, 600 pares de contraste titular/reaccion y 34.500 filas de regularizacion por consenso historico. Tras detectar 181 errores de calibracion inicial en ModernBERT-base, el peso del consenso se redujo de 0,45 a 0,08, de modo que el 86,5 % de la masa de gradiente provino de adjudicaciones puras del maestro y de los pares de contraste. La calibracion se ajusto con temperature scaling (`T = 0,947526`) sobre 600 publicaciones, y se evaluo en `heldout_stance_v3` (1.157 publicaciones: 600 de OOD temporal, 400 de desacuerdo dificil y 157 de la API v2 de X con cuentas anonimas).

## Capacidades

- Clasificacion de sentimiento en tres clases (`-1` bajista, `0` neutral, `+1` alcista) centrada en la postura del autor, no en el impacto del titular.
- Clasificacion condicionada por sector: 12 sectores macroeconomicos y de renta variable.
- Reconocimiento de emojis con carga direccional (`🚀`, `🔥`, `💀`, `📉`) y de jerga financiera informal.
- Distincion entre titular informativo sin opinion (clase `0`) y reaccion del autor al mismo titular.
- Manejo de cashtags (`$NVDA`), cifras, porcentajes y menciones eliminadas en la normalizacion.
- Salida calibrada mediante temperature scaling, apta para umbrales de confianza.
- Inferencia nativa en Apple Silicon con MLX (FP16 e INT8) y ejecucion en PyTorch (MPS/CPU/BF16).
- No soporta generacion de texto, tool calling, agentes, vision, audio ni modo de razonamiento: es exclusivamente un clasificador.

## Casos de uso

- Monitorizacion de sentimiento en tiempo real de X por sector: procesar el flujo de publicaciones con el prefijo de sector y agregar la distribucion de clases por ventana temporal para detectar giros de opinion antes de que se reflejen en precio.
- Senal de alerta temprana para mesas de trading: usar la proporcion de publicaciones `-1` frente a `+1` en un sector como indicador de estres, con la salida calibrada para fijar umbrales de confianza.
- Filtrado de ruido en pipelines de datos financieros: separar titulares y comunicados sin opinion (clase `0`) de comentarios con carga emocional, para enrutar solo estos ultimos a analisis mas costosos.
- Analisis retrospectivo de eventos de mercado: reprocesar archivos historicos de publicaciones (el throughput de 581,8 publicaciones por segundo en FP16 permite millones de documentos en horas) y correlacionar la postura agregada con movimientos posteriores.
- Investigacion academica en finanzas conductuales: medir sesgo y reaccion emocional de autores concretos ante noticias del mismo sector, gracias a la distincion explicita entre titular y reaccion.
- Clasificacion en local sin conexion en portatiles Apple Silicon: el modelo carga en 0,160 s y ocupa 0,6 GB, por lo que cabe en un flujo de trabajo de escritorio con MLX sin GPU dedicada.
- Enrutado previo a modelos generativos: etiquetar rapidamente lotes de publicaciones y pasar solo las alcistas o bajistas a un LLM para resumen o generacion de informes, reduciendo el coste de inferencia.

## Benchmarks y rendimiento

Resultados declarados en la model card sobre `stance_v3`:

| Modelo | Motor | heldout Acc / F1 | temporal_ood Acc | hard_disagreement Acc | live_xapi_anon Acc | gold_stance_72 Acc / F1 | bare_pos / bare_neg Acc |
|---|---|---|---|---|---|---|---|
| d1-omni-600M | MLX 8 bits | 0,4875 / 0,4846 | 0,5400 | 0,3825 | 0,5541 | 0,7222 / 0,6822 | 0,2500 / 0,3333 |
| jhu-clsp/ettin-encoder-32m | BF16 | 0,5972 / 0,5964 | 0,6067 | 0,5850 | 0,5924 | 0,8194 / 0,8073 | 0,5833 / 0,5000 |
| jhu-clsp/ettin-encoder-68m | BF16 | 0,6258 / 0,6238 | 0,6267 | 0,6350 | 0,5987 | 0,8333 / 0,8313 | 0,7500 / 0,6667 |
| ModernBERT-base sin refinar | BF16 | 0,6448 / 0,6423 | 0,6583 | 0,6350 | 0,6178 | 0,8750 / 0,8737 | 0,7500 / 0,7500 |
| crystal-x-sentiment | MLX FP16 | 0,6863 / 0,6740 | 0,7100 | 0,6675 | 0,6433 | 0,9583 / 0,9582 | 1,0000 / 1,0000 |
| crystal-x-sentiment | MLX INT8 | 0,6897 / 0,6783 | 0,7150 | 0,6700 | 0,6433 | 0,9583 / 0,9582 | 1,0000 / 1,0000 |

Rendimiento en Apple M5 Pro (64 GB):

| Runtime / precision | Carga | Throughput heldout | Lote 18 | Lote 128 | Publicaciones cortas | Paridad vs PyTorch |
|---|---|---|---|---|---|---|
| PyTorch MPS FP16 | 0,239 s | 131,9 pub/s | 121,24 ms | 915,16 ms | no disponible | referencia |
| MLX FP16 (`mx.compile`) | 0,160 s | 581,8 pub/s | 71,64 ms | 291,65 ms | 1.430,8 pub/s | 0,000246 |
| MLX INT8 (`mx.compile`) | 0,171 s | 557,2 pub/s | 74,46 ms | 310,53 ms | 1.475,3 pub/s | 0,002647 |

## Requisitos de hardware

- VRAM estimada: en FP16 alrededor de 0,6 GB de pesos; en INT8 aproximadamente 0,3 GB. Con el contexto de 256 tokens y lotes pequenos, el pico de memoria es inferior a 1 GB.
- Cabe en cualquier GPU de consumo: RTX 3060, RTX 4070, RTX 4090 y tambien en CPU o en Apple Silicon integrado. No requiere A100 ni H100.
- Despliegue en Apple Silicon con MLX nativo (FP16 o INT8), el camino recomendado segun la model card.
- Despliegue en PyTorch con `transformers` (`AutoModelForSequenceClassification`) en MPS, CUDA o CPU.
- Opciones de servidor: al ser un encoder de 149 M de parametros, es compatible con vLLM en modo embedding/clasificacion, TGI y ONNX Runtime; la model card solo documenta MLX y transformers.
- Latencia y throughput declarados (M5 Pro): 71,64 ms para un lote de 18 publicaciones reales en FP16, 291,65 ms para 128, y 1.430,8 publicaciones por segundo en publicaciones cortas. La carga del modelo es de 0,160 s.

## Comparativa con modelos similares

| Aspecto | crystal-x-sentiment | ModernBERT-base sin refinar | ettin-encoder-68m | d1-omni-600M |
|---|---|---|---|---|
| Parametros | ~149,6 M | ~149 M | ~68 M | ~600 M |
| Contexto | 256 tokens | 8.192 tokens | 8.192 tokens | no disponible |
| heldout Acc | 0,6863 | 0,6448 | 0,6258 | 0,4875 |
| gold_stance_72 Acc | 0,9583 | 0,8750 | 0,8333 | 0,7222 |
| Licencia | Apache 2.0 | Apache 2.0 | Apache 2.0 | no disponible |
| Enfoque | Sentimiento de postura en X por sector | Encoder generalista | Encoder generalista | Clasificador multimodal/omni |

La comparativa debe leerse con cautela: todas las cifras proceden de la model card del propio autor y de conjuntos de evaluacion construidos por el mismo, por lo que no son comparaciones independientes. Frente a ModernBERT-base sin refinar, la mejora es de unos 4,2 puntos en `heldout_stance_v3` y de 8,3 puntos en `gold_stance_72`, a costa de renunciar al contexto de 8.192 tokens y de especializarse en una unica tarea y un unico idioma.

## Limitaciones y advertencias

- Entrenado solo en ingles: las publicaciones en castellano u otros idiomas no estan cubiertas y su rendimiento es impredecible.
- Contexto de 256 tokens: publicaciones largas o hilos se truncan, lo que puede alterar la postura detectada.
- El modelo depende del prefijo `Sector: {SECTOR} | ...`; usarlo sin el prefijo o con un sector incorrecto degrada la salida.
- Riesgo de alucinacion no aplica como tal (es un clasificador), pero si de falsos positivos y negativos: la precision en `hard_disagreement` es de 0,6675 y en `live_xapi_anon` de 0,6433, insuficiente para decisiones automatizadas sin revision humana.
- Las etiquetas de entrenamiento proceden de un unico modelo maestro (`BSD-1.0-Flash`), por lo que el clasificador hereda sus sesgos y errores sistematicos.
- Los datos de entrenamiento y evaluacion son posteriores a 2026, con particiones temporales definidas por el autor; no hay validacion independiente publicada.
- La rubrica es subjetiva (postura del autor) y puede no coincidir con el criterio de un analista financiero concreto.
- Licencia Apache 2.0: permite uso comercial, pero el modelo base y los datos de X estan sujetos a sus propias condiciones de servicio, que deben revisarse antes de revender senales derivadas.
- El repositorio tiene 0 likes y 61 descargas, sin historial de mantenimiento ni issues publicos; conviene fijar una revision concreta en produccion.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/balllvin/crystal-x-sentiment
- Modelo base: https://huggingface.co/answerdotai/ModernBERT-base
- Modelo maestro de adjudicacion citado en la model card: https://huggingface.co/balllvin/BS-D-1.0-Flash
- No se han encontrado en la informacion disponible enlaces a papers, blogs, repositorios de codigo ni demos adicionales.
