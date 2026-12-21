# Hooshaai/bert-comp-delta-kv-sst2

## Resumen

`bert-comp-delta-kv-sst2` es un checkpoint de `google-bert/bert-base-uncased` (109.483.778 parametros, 12 capas, dimension oculta 768) afinado para clasificacion de sentimiento en GLUE SST-2 y comprimido fisicamente con el motor `delta_kv` de la libreria NeuralOps. El autor publica el checkpoint en el rango `k=128`, que reduce el numero de parametros a 45.782.786 (-58,18 %) y logra una ratio de compresion fisica de 2,391x respecto al modelo base.

El modelo no es un modelo generativo: es un clasificador binario de sentimiento (0 = negativo, 1 = positivo) para texto en ingles. Su relevancia es experimental y metodologica: forma parte del "compressor zoo" de NeuralOps, una coleccion de checkpoints comprimidos con distintos motores (en este caso `delta_kv`, familia `kv_cache`) y recuperados mediante LoRA healing tras la compresion. Sirve como referencia reproducible para evaluar tecnicas de compresion de modelos transformer pequenos en tareas downstream.

La ficha tecnica del autor reporta una precision de 76,26 % en la particion de validacion de GLUE SST-2 (872 muestras), frente al 91,63 % del profesor sin comprimir, lo que supone una perdida de paridad de 15,37 puntos. El checkpoint se distribuye bajo licencia MIT y pesa aproximadamente 0,1 GB en el repositorio de Hugging Face.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BERT-base (transformer encoder bidireccional), 12 capas, D=768 |
| Parametros totales | 45.782.786 (checkpoint comprimido en k=128); modelo base: 109.483.778 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (el modelo base BERT-base soporta 512 tokens) |
| Tipos de cuantizacion | no disponible; el checkpoint se serializa en `pytorch_model.bin` |
| Idiomas soportados | en (ingles) |
| Licencia | MIT |
| Formato de pesos | PyTorch (`pytorch_model.bin`), con configuracion `config.json` y `compression_summary.json` |
| Ratio de compresion | 2,391x (-58,18 % de parametros) en k=128 |
| Metodo de compresion | `delta_kv` (`delta_kv_factory`, familia `kv_cache`) |
| Recuperacion | LoRA healing (r=8, 50 pasos, lr=2e-4, presupuesto de 45 s) |
| Tarea / pipeline | text-classification (clasificacion binaria de sentimiento) |
| Dataset de evaluacion | GLUE SST-2, split validation (872 muestras) |

## Arquitectura y entrenamiento

El modelo parte de `google-bert/bert-base-uncased`, un transformer encoder bidireccional de 12 capas y dimension oculta 768 con 109.483.778 parametros, afinado previamente para clasificacion de sentimiento en GLUE SST-2. Sobre ese checkpoint se aplica el compresor `delta_kv` de NeuralOps, que opera en la familia `kv_cache` y reduce el numero de parametros fisicos a 45.782.786 en el rango k=128.

El autor evalua cuatro rangos de compresion (k=256, 128, 64 y 32) sobre una NVIDIA GeForce RTX 3090 de 24 GB. Cuando la compresion zero-shot degrada la precision mas de 2,0 puntos con una reduccion superior a 1,10x, NeuralOps aplica LoRA healing con r=8, 50 pasos, tasa de aprendizaje 2e-4 y un presupuesto de 45 segundos. En el rango k=128, el checkpoint seleccionado, la precision zero-shot era 52,41 % y tras el healing sube a 76,26 %. No se detallan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset de afinado ni si se emplearon tecnicas de RLHF o DPO.

## Capacidades

- Clasificacion binaria de sentimiento en ingles (0 = negativo, 1 = positivo) sobre textos cortos, en el formato estandar de GLUE SST-2.
- Inferencia con la libreria `transformers` (`BertForSequenceClassification`) tras reconstruir la topologia comprimida con `neuralops.core.compression_pipeline.compress_model`.
- Carga directa mediante la API `neuralops.hub.load_surgeried_model`, que devuelve modelo y tokenizador en una linea.
- Tokenizacion con el vocabulario estandar `bert-base-uncased` (`vocab.txt`, `tokenizer.json`, `tokenizer_config.json`).
- No soporta generacion de texto, tool calling, function calling, agentes, razonamiento multi-paso, vision, audio ni modo thinking: es un clasificador, no un modelo generativo.
- Capacidad multilingue: no disponible; el modelo esta etiquetado unicamente para ingles.

## Casos de uso

- Analisis de sentimiento en resenas de producto: el modelo clasifica frases cortas en ingles en positivo o negativo, adecuado para pipelines de moderacion o agregacion de opiniones donde no se requiere generacion.
- Filtrado de comentarios en foros y redes: con 45,8 millones de parametros y un peso de 0,1 GB, puede desplegarse en CPU o GPU de gama baja para prefiltrar contenido antes de un modelo mayor.
- Investigacion en compresion de modelos: sirve como punto de comparacion reproducible para medir el impacto de `delta_kv` frente a otros metodos del compressor zoo de NeuralOps.
- Validacion de pipelines de LoRA healing: el checkpoint incluye `compression_summary.json` con telemetria de los rangos k=256, 128, 64 y 32, util para reproducir experimentos de recuperacion tras compresion.
- Clasificacion de tickets de soporte en ingles: util como baseline ligero para enrutar quejas o solicitudes segun polaridad antes de un sistema de triaje mas complejo.
- Docencia y prototipado: el codigo de carga en dos lineas con la API de NeuralOps facilita demostraciones de compresion y recuperacion de modelos transformer en entornos academicos.

## Benchmarks y rendimiento

Resultados declarados por el autor en el model-index de la model card (no verificados):

| Metrica | Valor |
|---|---|
| GLUE SST-2 Validation Accuracy (k=128, healed) | 76,26 % |
| GLUE SST-2 Validation Accuracy (k=128, zero-shot) | 52,41 % |
| Teacher Baseline (BERT-base sin comprimir) | 91,63 % |
| Parity delta vs teacher | -15,37 % |

Evaluacion multi-rango del autor (RTX 3090, 24 GB, 872 muestras de validacion):

| Rank (k) | Ratio fisico | Parametros comprimidos (reduccion) | Zero-shot | Healed | Paridad vs teacher (91,63 %) |
|:---:|:---:|---:|---:|---:|---:|
| 256 | 1,63x | 67.016.450 (-38,8 %) | 59,52 % | 50,92 % (LoRA) | -40,71 % |
| 128 (checkpoint publicado) | 2,39x | 45.782.786 (-58,2 %) | 52,41 % | 76,26 % (LoRA) | -15,37 % |
| 64 | 3,11x | 35.165.954 (-67,9 %) | 51,38 % | 51,15 % (LoRA) | -40,48 % |
| 32 | 3,67x | 29.857.538 (-72,7 %) | 50,11 % | 65,71 % (LoRA) | -25,92 % |

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en fp32 para el checkpoint comprimido de 45,8 millones de parametros; el modelo base de 109 millones ocupa aproximadamente 0,4 GB en fp32.
- GPU recomendadas: cualquier GPU consumer con al menos 2 GB de VRAM es suficiente; el autor valido la compresion en una NVIDIA GeForce RTX 3090 (24 GB), pero el checkpoint final no requiere esa capacidad.
- Cabe en GPU consumer: si, incluidas GTX 1050 Ti, RTX 2060, RTX 3060 y superiores; tambien en CPU.
- Opciones de despliegue: la carga requiere `transformers` mas la libreria `neuralops` para reconstruir la topologia comprimida antes de cargar el state dict con `strict=False`. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, que estan orientados a modelos generativos.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | GLUE SST-2 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| bert-comp-delta-kv-sst2 (k=128) | 45,78 M | no disponible (base: 512) | 76,26 % | MIT | Hugging Face, libreria neuralops |
| google-bert/bert-base-uncased (teacher) | 109,48 M | 512 | 91,63 % (reportado por el autor) | Apache 2.0 | Hugging Face, transformers |
| DistilBERT-base-uncased | 66 M | 512 | no disponible en la informacion | Apache 2.0 | Hugging Face, transformers |

## Limitaciones y advertencias

- Perdida de precision notable: 15,37 puntos por debajo del profesor sin comprimir (76,26 % frente a 91,63 %); el propio autor lo etiqueta como parity delta negativo.
- Riesgo de alucinacion: no aplica en sentido generativo, pero el clasificador puede asignar polaridades incorrectas en textos ambiguos, sarcasticos o fuera de dominio.
- Idioma: solo ingles; no se ha validado en castellano ni en otros idiomas.
- Sesgos conocidos: no disponibles en la informacion proporcionada; hereda los sesgos de `bert-base-uncased` y del dataset SST-2.
- Restricciones de licencia: MIT permite uso comercial, pero la licencia se remite al repositorio de NeuralOps (`https://github.com/tahamajs/NeuralOps/blob/main/LICENSE`), por lo que conviene revisar los terminos del proyecto.
- Caveat de produccion: la carga requiere reconstruir la topologia con `compress_model` antes de aplicar el state dict con `strict=False`; saltarse ese paso produce un modelo con pesos incompatibles.
- El repositorio de la model card cita `tahamajs/bert-comp-delta-kv-sst2` como `repo_id` en los ejemplos, mientras que el identificador en Hugging Face es `Hooshaai/bert-comp-delta-kv-sst2`; conviene verificar cual es el activo antes de desplegar.
- Los resultados de benchmark estan marcados como no verificados en el model-index.
- El rango k=256, con menor compresion, obtiene peor precision tras healing (50,92 %) que el rango k=128, lo que sugiere que la seleccion de rango del autor es empirica y no monotona.

## Enlaces

- Hugging Face: https://huggingface.co/Hooshaai/bert-comp-delta-kv-sst2
- Modelo base: https://huggingface.co/google-bert/bert-base-uncased
- Repositorio NeuralOps: https://github.com/tahamajs/NeuralOps
- Implementacion del compresor `delta_kv`: https://github.com/tahamajs/NeuralOps/blob/main/neuralops/compression/kv_cache/delta_kv.py
- Licencia MIT de NeuralOps: https://github.com/tahamajs/NeuralOps/blob/main/LICENSE
- Dataset GLUE SST-2: https://huggingface.co/datasets/nyu-mll/glue
