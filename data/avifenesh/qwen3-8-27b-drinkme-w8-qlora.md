# Avifenesh/Qwen3.8-27B-drinkme-W8-QLoRA

## Resumen

Qwen3.8-27B-drinkme-W8-QLoRA es un checkpoint cuantizado a 8 bits del modelo base Qwen/Qwen3.8-27B, publicado por el usuario Avifenesh. No es un modelo generativo listo para usar: se trata de un backbone de texto congelado (frozen text backbone) pensado como punto de partida para entrenar clasificadores de texto mediante LoRA de rango 16 y una nueva cabeza de clasificacion. El paquete se distribuye con la libreria drinkme y el formato de pesos drinkme-affine-text-v1, que almacena codigos W8 sin signo con escala y offset FP16 por cada 16 pesos MLP, mientras que las proyecciones del mixer permanecen en BF16.

El modelo hereda la arquitectura del Qwen3.8-27B original, pero el autor lo ha modificado para eliminar la torre de vision, la cabeza de lenguaje y los pesos MTP, dejando unicamente el backbone textual. El repositorio ocupa 60,3 GB, aunque la descarga efectiva es de 35,79 GiB y los pesos en dispositivo ocupan 33,41 GiB. Su relevancia radica en que permite ajustar clasificadores sobre un modelo de 27B en una unica A100 de 40 GB con precision BF16, algo inviable con los pesos completos en BF16.

La informacion disponible no incluye detalles sobre el numero de tokens de entrenamiento del modelo base, la composicion del dataset ni el proceso de alineacion. Tampoco se especifican los idiomas soportados ni el contexto maximo del backbone.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen3.8-27B, sin torre de vision ni cabeza LM) |
| Parametros totales | 27B (modelo base Qwen3.8-27B); no disponible el desglose exacto del checkpoint cuantizado |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | W8 affine (codigos sin signo de 8 bits, escala y offset FP16 por cada 16 pesos MLP); proyecciones del mixer en BF16 |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (formato drinkme-affine-text-v1) |
| Tamano del repositorio | 60,3 GB |
| Tamano de descarga | 35,79 GiB |
| Peso en dispositivo | 33,41 GiB |
| Libreria | drinkme |
| Pipeline declarado | text-classification |
| Modelo base | Qwen/Qwen3.8-27B (revision 37561816e66b5b9153b1b64c10968c18c1e6f4a0) |

## Arquitectura y entrenamiento

El checkpoint es una cuantizacion W8 del backbone textual de Qwen3.8-27B. La cuantizacion emplea un esquema affine: los pesos MLP se almacenan como codigos W8 sin signo acompanados de una escala y un offset en FP16 por cada grupo de 16 pesos, mientras que las proyecciones del mixer se mantienen en BF16. El embedding de tokens original en BF16 debe permanecer en el host, no en la GPU. El autor indica que se debe usar el cargador dedicado de drinkme y no `AutoModel`, bitsandbytes ni un lector EXL3.

El modelo no ha sido entrenado para clasificacion: es un backbone congelado. El flujo previsto consiste en entrenar un adaptador PEFT LoRA de rango 16 y una cabeza de clasificacion nueva (el ejemplo de la model card usa 18 clases) sobre datos en formato JSONL con texto crudo y etiquetas enteras. Durante el entrenamiento, los gradientes atraviesan los productos congelados hasta los adaptadores. El autor reporta que los 162 tensores entrenables tuvieron gradientes finitos y no nulos en el paso dos, y que guardar, poner a cero y recargar el adaptador y la cabeza reprodujo logits identicos.

En cuanto a la fidelidad de la cuantizacion, sobre 36 extractos de Gutenberg reservados (18.432 posiciones) el autor midio una divergencia KL(BF16‖W8) de 0,00024133 nats, una concordancia top-1 del 99,18 % y solapamientos top-5/10/128 del 98,98 %, 98,97 % y 99,08 % respectivamente. La similitud coseno de los mean-pooled fue de 0,999992. Una sonda de vecino mas cercano congelada produjo las mismas predicciones que BF16 en los 36 extractos, con 20 aciertos. Estas mediciones se realizaron sobre los pesos almacenados en una RTX 5090 Laptop y no constituyen una evaluacion de precision downstream. Una variante de menor memoria (layout para L4) presento una KL de 0,01567, y un control min/max W8 obtuvo una KL ligeramente inferior y mayor solapamiento top-5 pero menor concordancia top-1.

## Capacidades

- No es un modelo generativo: no incluye cabeza de lenguaje, por lo que no genera texto ni responde a prompts.
- Actua como extractor de representaciones textuales para entrenar clasificadores con LoRA y cabeza nueva.
- Soporta entrenamiento supervisado de clasificacion de texto con etiquetas enteras (el ejemplo de la model card usa 18 clases).
- No dispone de torre de vision: no procesa imagenes.
- No incluye pesos MTP (multi-token prediction).
- No se documenta soporte de tool calling, function calling ni comportamiento de agente.
- No se documenta modo de razonamiento ni etiquetas think.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- El checkpoint se declara como backbone congelado; el adaptador y la cabeza deben entrenarse por separado.

## Casos de uso

- Clasificacion de resenas o comentarios: el backbone se congela y se entrena un LoRA de rango 16 con una cabeza de N clases sobre pares texto-etiqueta, aprovechando las representaciones de un modelo de 27B sin necesidad de ajustar todos los pesos.
- Moderacion de contenido: entrenar un clasificador de categorias de toxicidad o politica de contenido sobre el backbone, con la ventaja de que el entrenamiento cabe en una A100 de 40 GB.
- Enrutamiento de tickets de soporte: clasificar incidencias en categorias o departamentos usando el backbone como extractor y una cabeza entrenada sobre datos propios.
- Analisis de sentimiento en dominios especificos: ajustar el adaptador y la cabeza sobre corpus sectoriales (finanzas, salud, legal) donde los modelos pequenos rinden peor.
- Etiquetado de documentos largos por fragmentos: el modelo se entrena con secuencias de 512 a 2.048 tokens, lo que permite clasificar fragmentos de documentos extensos y agregar las predicciones.
- Experimentacion academica con cuantizacion: el checkpoint sirve para estudiar el impacto de la cuantizacion W8 affine frente a BF16 en tareas downstream, gracias a las mediciones de fidelidad publicadas.
- Base para destilacion o probing: usar las representaciones congeladas para entrenar sondas lineales o no lineales y comparar con modelos mas pequenos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. El autor si publica mediciones de fidelidad de la cuantizacion y de rendimiento de entrenamiento:

| Metrica | Valor |
|---|---|
| KL(BF16‖W8) en 36 extractos de Gutenberg (18.432 posiciones) | 0,00024133 nats |
| Concordancia top-1 | 99,18 % |
| Solapamiento top-5 | 98,98 % |
| Solapamiento top-10 | 98,97 % |
| Solapamiento top-128 | 99,08 % |
| Similitud coseno mean-pooled | 0,999992 |
| Sonda nearest-centroid congelada | mismas predicciones que BF16 en 36 extractos, 20 correctas |
| KL del layout de menor memoria (L4) | 0,01567 nats |

Rendimiento de entrenamiento medido en una A100-SXM4-40GB (BF16 compute, adaptadores y cabeza en FP32, activation checkpointing; medianas de cinco pasos tras dos warmups):

| Batch × tokens | Pico asignado | Tokens/s de entrenamiento |
|---|---|---|
| 1 × 512 | 34,55 GiB | 422 |
| 1 × 1.024 | 35,04 GiB | 810 |
| 1 × 2.048 | 36,03 GiB | 919 |
| 4 × 512 | 36,03 GiB | 953 |

## Requisitos de hardware

- Descarga: 35,79 GiB; pesos en dispositivo: 33,41 GiB. El embedding de tokens original en BF16 debe permanecer en el host.
- GPU recomendada: A100-SXM4-40GB (unica configuracion medida por el autor). El pico de memoria medido oscila entre 34,55 GiB y 36,03 GiB segun la forma del batch.
- No cabe en GPUs de consumo con menos de 40 GB de VRAM en esta configuracion. El autor indica que una L4 fisica no fue probada y que existe una receta separada de menor memoria desde los pesos originales para L4.
- Las mediciones de fidelidad de los pesos se realizaron en una RTX 5090 Laptop, pero no se documenta que el entrenamiento completo quepa en esa GPU.
- Despliegue: el modelo no es para inferencia generativa; se usa con la libreria drinkme y el comando `myron train-style` del repositorio Myron. No se debe cargar con `AutoModel`, bitsandbytes ni lectores EXL3.
- Latencia y throughput de inferencia: no disponibles. El throughput documentado es de entrenamiento (422 a 953 tokens/s segun la forma del batch).

## Comparativa con modelos similares

No se dispone de datos de rendimiento downstream del checkpoint, por lo que la comparativa se limita a caracteristicas estructurales frente al modelo base y a otras alternativas de clasificacion basadas en backbones grandes.

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Uso previsto |
|---|---|---|---|---|---|
| Qwen3.8-27B-drinkme-W8-QLoRA | 27B (base) | No disponible | W8 affine + BF16 mixer | Apache 2.0 | Backbone congelado para entrenar clasificadores |
| Qwen/Qwen3.8-27B | 27B | No disponible | BF16 | Apache 2.0 | Modelo completo (generacion y vision) |
| Backbones de clasificacion tipo BERT/RoBERTa | 110M-355M | 512 tokens | FP16/INT8 | Apache 2.0 / MIT | Clasificacion de texto con ajuste completo |

La ventaja del checkpoint frente al Qwen3.8-27B completo es que el entrenamiento de clasificadores cabe en una A100 de 40 GB, mientras que los pesos BF16 completos no. Frente a backbones pequenos como BERT, ofrece representaciones de un modelo de 27B a cambio de un coste de memoria y computo mucho mayor.

## Limitaciones y advertencias

- No es un modelo generativo: no incluye cabeza de lenguaje, torre de vision ni pesos MTP. No debe esperarse que responda a prompts ni que genere texto.
- No contiene un clasificador entrenado: el adaptador y la cabeza deben entrenarse con datos propios.
- La cuantizacion W8 affine introduce una divergencia medible frente a BF16 (KL de 0,00024133 nats en el conjunto de prueba del autor), aunque la concordancia top-1 es del 99,18 %. La precision downstream real no ha sido evaluada.
- El layout de menor memoria para L4 tiene una KL de 0,01567 nats, unas 65 veces mayor que el layout principal, por lo que su impacto en tareas downstream podria ser mayor.
- Requiere el cargador especifico de drinkme; cargarlo con `AutoModel`, bitsandbytes o lectores EXL3 no es compatible.
- El autor no documenta sesgos conocidos, riesgo de alucinacion ni limitaciones de idioma o contexto del backbone.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base Qwen3.8-27B y las dependencias de drinkme y Myron deben verificarse por separado.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y fue creado y actualizado el 16 de diciembre de 2026; se trata de un artefacto reciente y poco validado por la comunidad.
- El entrenamiento solo se ha medido en una A100-SXM4-40GB; no hay datos de otras GPUs, incluida la L4.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Avifenesh/Qwen3.8-27B-drinkme-W8-QLoRA
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B/tree/37561816e66b5b9153b1b64c10968c18c1e6f4a0
- Notebook de Colab: https://colab.research.google.com/github/avifenesh/myron/blob/main/experiments/qwen_style/colab.ipynb
- Receta de entrenamiento Myron: https://github.com/avifenesh/myron/tree/main/experiments/qwen_style
- Manifiesto de pesos: https://huggingface.co/Avifenesh/Qwen3.8-27B-drinkme-W8-QLoRA/blob/main/drinkme.json
- Documentacion del formato drinkme: https://github.com/avifenesh/drinkme/blob/main/docs/qwen-affine.md
- Mediciones A100: https://github.com/avifenesh/myron/blob/main/benchmarks/receipts/qwen_style/q38-a100.json
- Mediciones layout L4: https://github.com/avifenesh/myron/blob/main/benchmarks/receipts/qwen_style/q38-l4.json
- Control min/max W8: https://github.com/avifenesh/myron/blob/main/benchmarks/receipts/qwen_style/q38-a100-minmax.json
- Ejecucion A100 local: https://github.com/avifenesh/myron/blob/main/benchmarks/receipts/qwen_style/q38-a100-local-encode.jsonl
