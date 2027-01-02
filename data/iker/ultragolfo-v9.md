# Iker/UltraGolfo-v9

## Resumen

UltraGolfo-v9 es un modelo de lenguaje causal de tipo mixture-of-experts desarrollado por Iker Garcia (perfil de Hugging Face `Iker`) en el marco del proyecto Minigolfo de CervantesLabs. Su objetivo no es la conversacion generalista, sino la puntuacion de secuencias causales de hasta 1.000 tokens en cuatro lenguas ibericas (espanol, catalan, gallego y euskera), evaluada en bits por byte (BPB) sobre el conjunto `spanislm_bpb_heldout` v1.2.

El modelo combina una red neuronal base de 16 capas y ancho 576 con modulos no neuronales de memoria de n-gramas (orden 3 a 7) e indice de frases (longitud 4 a 32), ademas de compuertas contextuales calibradas y una mezcla de seis rutas en el corte final. La variante completa publicada en este repositorio alcanza 0,927032 BPB ponderado, frente a 0,93290 BPB de su pareja UltraGolfo-v9-Clean, que es una red pura de una sola pasada.

El repositorio pesa 58,4 GB y se distribuye en cinco subcarpetas (`ck_010` a `ck_100`), cada una con un corte en safetensors, los modulos de Transformers y el tokenizador. Es relevante ahora por su enfoque hibrido entre modelo neuronal y estructuras de recuperacion exactas para lenguas de bajos recursos como el euskera y el gallego, aunque su licencia Apache-2.0 convive con condiciones de origen del dataset que limitan el uso comercial directo de los datos subyacentes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Causal LM con mixture-of-experts por capa; atencion GQA 6/2 con SWA-256 y una capa global de cada cuatro |
| Parametros totales | 1.994.857.022 parametros aprendidos (3.156.362.183 elementos en `model.safetensors` incluyendo indices y buffers) |
| Parametros activos | 51.074.248 parametros de matrices activos por token durante el entrenamiento |
| Longitud de contexto | Hasta 1.000 tokens para puntuacion de secuencias causales |
| Tipos de cuantizacion | No disponible (no se documentan formatos cuantizados; el ejemplo de uso emplea `dtype=float32`) |
| Idiomas soportados | Espanol (es), catalan (ca), gallego (gl), euskera (eu) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (`model.safetensors`) con `custom_code` de Transformers |

## Arquitectura y entrenamiento

La red base tiene 16 capas de ancho 576 con atencion GQA 6/2, ventana deslizante de 256 tokens y una capa global cada cuatro. Cada capa activa 10 de 768 expertos de ancho 96 mas un experto compartido, e incorpora memoria lexica, morfologia, punteros, mezcla de salida y una cabeza directa de bigramas (`DirectBigramLogits`) con regularizacion reforzada. El corte `ck_100` anade interpolacion 0,8/0,2 de las medias moviles con `ck_075`, compuertas contextuales calibradas sobre 2.048 filas con esquema leave-tranche-out (23.977 parametros) y mezcla de seis rutas en probabilidad (`rutas6`). Ademas, cada corte indexa solo su prefijo ya visto respetando los limites de documento marcados por `<eos>`.

El entrenamiento arranca desde cero con semilla 101 sobre las primeras 500.000 filas de la revision fijada de `rubenfb23/parametro-golfo-train`, con una pasada adicional de 283.808 filas y 2.048 filas de calibracion. El computo acumulado asciende a 785.856.000 tokens y 298.410.596.479.252.882 FLOPs, incluyendo nueve productos por par de atencion ejecutado y el ajuste posterior. El examen held-out se reservo exclusivamente para evaluacion. La model card no menciona RLHF ni DPO.

## Capacidades

- Puntuacion de secuencias causales de hasta 1.000 tokens mediante bits por byte (BPB), no ajustado para conversacion.
- Generacion de texto autorregresiva con cabeza directa de bigramas y mezcla de seis rutas en el corte final.
- Recuperacion exacta de memoria de n-gramas de orden 3 a 7 e indice de frases de longitud 4 a 32 con corte en `<eos>`.
- Modelado multilingue de espanol, catalan, gallego y euskera con un mismo tokenizador.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades de vision o audio: no disponibles.

## Casos de uso

- Evaluacion comparativa de lenguas ibericas: el modelo sirve como referencia de BPB en espanol, catalan, gallego y euskera para comparar tokenizadores, corpus o arquitecturas, dado que su evaluacion publicada esta fijada en `spanislm_bpb_heldout` v1.2.
- Deteccion de anomalias en texto catalan o gallego: puntuar secuencias con un modelo entrenado con datos propios de la lengua permite ordenar documentos por improbabilidad y revisar los extremos.
- Estudio de hibridos n-grama/neuronal: investigadores pueden reproducir la comparacion entre UltraGolfo-v9 (con memoria e indice) y UltraGolfo-v9-Clean (red pura) para medir el ahorro en BPB de las estructuras no neuronales.
- Benchmark de tokenizacion multilingue: al cubrir cuatro lenguas con un tokenizador, permite medir el coste por byte de cada lengua y comparar fragmentaciones BPE.
- Ajuste fino sobre datos propios en una lengua minorizada: su tamano (aproximadamente 2.000 millones de parametros totales con 51 millones activos) permite experimentar con cuantizacion y adaptadores en entornos academicos.
- Investigacion sobre calibracion de modelos: las compuertas contextuales de 23.977 parametros y el esquema leave-tranche-out son un caso reproducible de post-entrenamiento ligero.
- Analisis de privacidad y memorizacion: la model card advierte de que la memoria puede reproducir fragmentos del corpus, lo que permite estudiar riesgo de regurgitacion en modelo de 1.000 tokens de contexto.

## Benchmarks y rendimiento

BPB por lengua en los 600 documentos de `spanislm_bpb_heldout` v1.2. Menos es mejor. El promedio pondera 40 % espanol y 20 % catalan, gallego y euskera. Datos publicados en la model card:

| Corte | ES | CA | GL | EU | Ponderado |
|---|---:|---:|---:|---:|---:|
| `ck_010` | 1,069448 | 1,207318 | 1,258329 | 1,367106 | 1,194330 |
| `ck_025` | 0,945096 | 1,042041 | 1,100114 | 1,194263 | 1,045322 |
| `ck_050` | 0,891822 | 0,976703 | 1,032200 | 1,117863 | 0,982082 |
| `ck_075` | 0,865795 | 0,942976 | 0,997475 | 1,078162 | 0,950041 |
| `ck_100` | 0,847595 | 0,918639 | 0,972581 | 1,048750 | 0,927032 |

Comparacion directa con la variante limpia del mismo entrenamiento:

| Modelo | Ponderado BPB |
|---|---:|
| UltraGolfo-v9 (`ck_100`, este repositorio) | 0,927032 |
| UltraGolfo-v9-Clean | 0,93290 |

No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks estandar en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: 3.156.362.183 elementos en `model.safetensors`; en `float32` equivalen a unos 12,6 GB de pesos. Aplicando imprecision de alojamiento (8 bytes por el texto `float32`) la model card menciona 3.156.362.183 elementos, no el peso exacto en GB.
- Aproximadamente 2.000 millones de parametros aprendidos con solo 51.074.248 activos por token, por lo que la huella de memoria es de pesos, no de activaciones de atencion masiva (contexto maximo 1.000 tokens).
- GPU recomendadas: no disponible de forma explicita. Por tamano de pesos en `float32` (unos 12,6 GB), caben en una A100 40 GB o H100 80 GB en una sola tarjeta, y previsiblemente en una RTX 4090 24 GB con cuantizacion o precision reducida.
- Cabe en consumer GPU: si, con precision reducida o cuantizacion, aunque no se documentan formatos de cuantizacion oficial. El ejemplo de evaluacion usa `dtype=float32`.
- Opciones de despliegue: `transformers==4.57.6` con `trust_remote_code=True` y `lm_eval[hf]==0.4.13`; no se mencionan soportes oficiales en vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros totales | Contexto | BPB ponderado (heldout) | Licencia | Disponibilidad |
|---|---|---|---:|---|---|
| UltraGolfo-v9 (`ck_100`) | 1.994.857.022 aprendidos | 1.000 tokens | 0,927032 | Apache-2.0 | Hugging Face |
| UltraGolfo-v9-Clean | No disponible | No disponible | 0,93290 | Apache-2.0 | Hugging Face (en pareja) |
| UltraGolfo-v9 (`ck_075`) | No disponible | 1.000 tokens | 0,950041 | Apache-2.0 | Carpeta del mismo repo |
| UltraGolfo-v9 (`ck_010`) | No disponible | 1.000 tokens | 1,194330 | Apache-2.0 | Carpeta del mismo repo |

No se dispone de comparacion con modelos externos (por ejemplo, de otros autores o familias) en la informacion proporcionada.

## Limitaciones y advertencias

- No esta ajustado para conversacion; su proposito es puntuar secuencias causales de hasta 1.000 tokens, por lo que no debe usarse como asistente de chat.
- Contexto maximo de 1.000 tokens; cualquier caso de uso que requiera contexto largo excede el diseno del modelo.
- La primera consulta descarga aproximadamente 830 MB del primer fichero publico del dataset oficial desde Hugging Face Hub, extrae el prefijo del corte, comprueba SHA-256 y lo mantiene en memoria como bufer no persistente. Requiere `pyarrow` y acceso de red a la revision fijada.
- Los pesos publicados no incluyen el tensor con las filas originales del corpus; parte de la funcionalidad depende de recuperar datos externos en la primera ejecucion.
- Repositorio con `custom_code`: exige revisar los dos modulos Python del corte antes de habilitar `trust_remote_code`.
- La memoria puede reproducir fragmentos del conjunto de entrenamiento, segun la propia model card.
- El dataset conserva las condiciones de origen: ODC-BY para FineWeb-2 y CC BY-SA 4.0 para Wikipedia, lo que introduce obligaciones adicionales a las de Apache-2.0 en los datos derivados.
- Modelo publicado el mismo dia que la ficha y con 0 descargas y 0 likes: sin validacion externa de la comunidad ni auditoria de terceros.
- Sesgos conocidos: no disponibles explicitamente; son previsibles los del corpus de origen (FineWeb-2, Wikipedia), pero no se documentan.
- Riesgo de alucinacion: no disponible en la informacion proporcionada.
- Licencia Apache-2.0 para codigo y pesos, con las limitaciones de datos descritas.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Iker/UltraGolfo-v9
- Repositorio del proyecto Parrametro golfo: https://github.com/cervanteslabs/parametro-golfo
- Dataset de entrenamiento: https://huggingface.co/datasets/rubenfb23/parametro-golfo-train
- Revision fijada del dataset: https://huggingface.co/datasets/rubenfb23/parametro-golfo-train/tree/afaac338583a34e7437504a26f2bfb12f7424285
- PRs citadas en la model card: #193, #212, #267, #283, #304, #321 y #325 en el repositorio de Parrametro golfo
- Codigo del optimizador adaptado de nanochat (MIT, Andrej Karpathy): incluido como credito en la model card; no se proporciona URL en la informacion disponible.
