# Iker/UltraGolfo-v9-Clean

## Resumen

UltraGolfo-v9-Clean es un modelo de lenguaje causal de tipo mixture-of-experts desarrollado por Iker (@ikergarcia1996) para el proyecto Minigolfo de CervantesLabs. No es un modelo conversacional: su proposito es puntuar secuencias causales de hasta 1.000 tokens mediante una unica pasada hacia delante, calculando la probabilidad de cada token condicionada al contexto previo. Se distribuye como cinco cortes intermedios y finales (ck_010 a ck_100) en formato safetensors, cada uno con el codigo de Transformers y el tokenizador oficial.

La red tiene 16 capas de ancho 576, atencion GQA con 6 cabezas de consulta y 2 de clave/valor, y una mezcla de expertos finos con un experto compartido mas 10 de 768 expertos de ancho 96 activados por token. Suma 1.994.833.045 parametros aprendidos, de los que 51.074.248 estan activos por token, e incorpora una matriz bigrama aprendida (`DirectBigramLogits`) de 16.384 x 16.384 que modula los logits.

Es relevante porque demuestra un entrenamiento completo desde cero de un MoE multilingual (es, ca, gl, eu) con 783,8 millones de tokens en 12.247 pasos y 3,21 horas sobre una unica NVIDIA H200, alcanzando 0,932895 BPB ponderado en el conjunto de evaluacion `spanislm_bpb_heldout` v1.2. La variante hermana UltraGolfo-v9 anade una capa de inferencia (tablas de recuentos, indice de frases, mascara de pares BPE e interpolacion entre cortes) para llegar a 0,927032 BPB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal MoE con GQA y atencion local SWA-256 (12 capas locales, 1 de cada 4 global) |
| Parametros totales | 1.994.833.045 aprendidos (1.995.320.469 elementos en safetensors incluidos buferes) |
| Parametros activos | 51.074.248 por token |
| Longitud de contexto | 1.000 tokens |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | es, ca, gl, eu |
| Licencia | Apache-2.0 (codigo propio y pesos) |
| Formato de pesos | safetensors (5 cortes: ck_010, ck_025, ck_050, ck_075, ck_100) |

## Arquitectura y entrenamiento

La red consta de 16 capas de ancho 576 con atencion GQA (6 cabezas de consulta y 2 de clave/valor de dimension 64). Doce capas emplean atencion local SWA-256 y una de cada cuatro es global. Cada capa combina un experto compartido con 10 de 768 expertos de ancho 96 por token. Ademas incluye tablas lexicas con hash, punteros y una mezcla de salida que copia del contexto causal de la ventana.

La innovacion principal respecto a GolfoUltra v8 es `DirectBigramLogits`: una matriz aprendida de 16.384 x 16.384 que suma a los logits una puntuacion por cada par (token actual, token siguiente), multiplicada por una compuerta entre 0 y 2 dependiente del estado oculto. La matriz se inicializa a cero y se entrena con AdamW (lr 0,004, decaimiento 0,08), actuando al final del entrenamiento sobre todo como penalizacion de pares improbables. Todos los pesos se aprenden por descenso de gradiente salvo 12.288 sesgos de equilibrio de routers (ajustados segun la carga de cada experto) y 475.136 indices enteros derivados del vocabulario del tokenizador oficial.

El entrenamiento se realizo desde cero con semilla 101 sobre las primeras 500.000 filas de la revision oficial del dataset `rubenfb23/parametro-golfo-train`, en orden y sin barajar, seguidas de 283.808 filas adicionales reanudando desde la primera fila. En total, 783.808.000 tokens en 12.247 pasos de 64 filas con EMA 0,998. El computo declarado es de 296.997.263.998.575.571 FLOPs (99,0 % del presupuesto de 3 x 10^17), incluyendo bloques de atencion (dos productos hacia delante y siete hacia atras), punteros, relleno de expertos y optimizador. La duracion fue de 3,21 horas en una NVIDIA H200, a 67.878 tokens/s y 67,11 GiB de VRAM maxima. El examen se reservo para evaluacion.

## Capacidades

- Puntuacion de secuencias causales de hasta 1.000 tokens mediante una unica pasada hacia delante; el modelo no esta ajustado para conversar.
- Estimacion de probabilidad por token y BPB (bits per byte) por lengua.
- Modelado de lenguaje multilingue en espanol, catalan, gallego y euskera.
- MoE con enrutamiento fino (10 de 768 expertos por token) y experto compartido.
- Atencion hibrida: mayoritariamente local (SWA-256) con capas globales intercaladas.
- Tabla bigrama aprendida (`DirectBigramLogits`) con compuerta dependiente del estado oculto.
- Tablas lexicas con hash, punteros y mezcla de salida con copia desde el contexto causal.
- No dispone de soporte declarado de tool calling, function calling, agentes ni capacidades multimodales.

## Casos de uso

- Evaluacion de modelos de lenguaje en lenguas ibericas: el modelo puntua secuencias de hasta 1.000 tokens y reporta BPB, por lo que sirve como referencia o linea base en tareas de `spanislm_bpb_heldout` y comparaciones entre lenguas (es, ca, gl, eu).
- Clasificacion de texto por verosimilitud: asignando una puntuacion a cada candidato se puede elegir la etiqueta mas probable; la ventana de 1.000 tokens cubre documentos cortos o parrafos.
- Deteccion de texto improbable o generado: la penalizacion de pares improbable de la matriz bigrama y el BPB por secuencia permiten puntuar la anomalia de un texto respecto al dominio entrenado.
- Reranking en recuperacion de informacion: puntuar candidatos mediante la probabilidad causal del par consulta-contexto y reordenarlos segun la verosimilitud.
- Filtrado de calidad de corpus: procesar documentos uno a uno y descartar los que superen un umbral de BPB, gracias a la evaluacion en pasada unica.
- Investigacion en arquitecturas MoE: el codigo y los cinco cortes intermedios permiten estudiar la evolucion del entrenamiento, el equilibrio de routers y el efecto de `DirectBigramLogits`.
- Medicion de sesgo y cobertura lexica: comparar BPB entre variedades (es, ca, gl, eu) para diagnosticar diferencias de representacion en el corpus.

## Benchmarks y rendimiento

BPB por lengua en los 600 documentos de `spanislm_bpb_heldout` v1.2 (menos es mejor). El promedio pondera 40 % espanol y 20 % cada una de las otras tres lenguas.

| Corte | Paso | ES | CA | GL | EU | Ponderado |
|---|---:|---:|---:|---:|---:|---:|
| ck_010 | 1.225 | 1,073980 | 1,212357 | 1,263083 | 1,374563 | 1,199592 |
| ck_025 | 3.062 | 0,948105 | 1,045038 | 1,103649 | 1,200017 | 1,048983 |
| ck_050 | 6.124 | 0,894737 | 0,979132 | 1,036011 | 1,124888 | 0,985901 |
| ck_075 | 9.185 | 0,868242 | 0,944774 | 1,000777 | 1,084269 | 0,953261 |
| ck_100 | 12.247 | 0,852477 | 0,923258 | 0,979362 | 1,056901 | **0,932895** |

La variante hermana UltraGolfo-v9, que anade una capa de inferencia sobre esta misma red, alcanza 0,927032 BPB ponderado. No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- Entrenamiento completo documentado: 67,11 GiB de VRAM maxima en una NVIDIA H200 a 67.878 tokens/s.
- Inferencia en precision completa: con ~1,99 mil millones de parametros, la huella de pesos en fp16 ronda los 4 GB, mas el estado de la matriz bigrama (268.435.456 parametros) y las tablas lexicas; no se han publicado mediciones especificas de VRAM de inferencia.
- Cabe en GPU consumer de gama alta (por ejemplo RTX 4090 con 24 GB) en fp16 o en cuantizacion de 8 bits; no hay cuantizaciones publicadas en el repositorio.
- Opciones de despliegue: Transformers con `trust_remote_code=True` y `prefix_token_id=1`; evaluacion con `lm_eval[hf]==0.4.13` y `transformers==4.57.6` integrada en el repositorio de Paramarito golfo. No se documentan soportes de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput de inferencia: no disponibles.

## Comparativa con modelos similares

No se han publicado comparativas con modelos externos en la informacion disponible. La unica referencia directa es la variante hermana del mismo autor:

| Modelo | Parametros | Contexto | BPB ponderado | Licencia |
|---|---|---|---|---|
| UltraGolfo-v9-Clean | 1.994.833.045 totales / 51.074.248 activos | 1.000 tokens | 0,932895 | Apache-2.0 |
| UltraGolfo-v9 | Misma red base | 1.000 tokens | 0,927032 | Apache-2.0 |

## Limitaciones y advertencias

- No es un modelo conversacional: no esta ajustado para dialogo, solo puntua secuencias causales.
- Ventana de contexto limitada a 1.000 tokens; no admite documentos largos sin fragmentacion.
- Solo cubre cuatro lenguas (es, ca, gl, eu); no hay soporte declarado del resto.
- Riesgo de alucinacion y sesgos del corpus de entrenamiento: el dataset deriva de FineWeb-2 (ODC-BY) y textos de Wikipedia (CC BY-SA 4.0), por lo que puede heredar sus sesgos.
- Licencia Apache-2.0 para codigo propio y pesos, pero el dataset conserva sus condiciones de origen; el uso comercial debe revisar esas condiciones.
- Requiere `trust_remote_code=True` para cargar el modelo; la model card recomienda revisar los dos modulos Python del corte antes de habilitarlo.
- Las cuantizaciones no estan disponibles en el repositorio, lo que limita el despliegue en hardware reducido.
- El modelo no documenta soporte de tool calling, agentes ni multimodalidad.

## Enlaces

- Hugging Face: https://huggingface.co/Iker/UltraGolfo-v9-Clean
- Variante hermana UltraGolfo-v9: https://huggingface.co/Iker/UltraGolfo-v9
- Repositorio Parámetro golfo: https://github.com/cervanteslabs/parametro-golfo
- Dataset: https://huggingface.co/datasets/rubenfb23/parametro-golfo-train
- Revision del dataset citada: https://huggingface.co/datasets/rubenfb23/parametro-golfo-train/tree/afaac338583a34e7437504a26f2bfb12f7424285
- PR #193 de Parámetro golfo: https://github.com/cervanteslabs/parametro-golfo/pull/193
- PR #212 de Parámetro golfo: https://github.com/cervanteslabs/parametro-golfo/pull/212
- nanochat (optimizador adaptado): https://github.com/karpathy/nanochat
