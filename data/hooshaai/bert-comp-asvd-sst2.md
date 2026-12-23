# Hooshaai/bert-comp-asvd-sst2

## Resumen

`Hooshaai/bert-comp-asvd-sst2` es un checkpoint de clasificacion de sentimiento en ingles derivado de `google-bert/bert-base-uncased` y ajustado sobre GLUE SST-2, al que se ha aplicado una compresion fisica mediante el motor `ASVDCompressor` (familia SVD) de la libreria NeuralOps. El resultado es un modelo de 100.058.882 parametros (frente a los 109.483.778 del BERT-Base original), lo que supone una reduccion del 8,61 % y una ratio de compresion fisica de 1,094x con rango `k=256`.

El checkpoint se publica con el objetivo de servir como ejemplo reproducible de compresion de modelos con evaluacion multi-rango (k=256, 128, 64 y 32) y telemetria asociada (`compression_summary.json`). El modelo comprimido conserva una precision del 90,14 % en la particion de validacion de GLUE SST-2, frente al 91,63 % del profesor sin comprimir, es decir, una perdida de 1,49 puntos porcentuales.

Su relevancia es acotada pero util: no es un modelo generalista, sino una pieza de referencia para quien necesite evaluar tecnicas de compresion SVD/ASVD en BERT y comparar el compromiso entre ratio de compresion y precision downstream en una tarea concreta de clasificacion binaria.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BERT-Base (transformer encoder bidireccional, 12 capas, dimension oculta D=768) |
| Parametros totales | 100.058.882 (comprimido); 109.483.778 en el modelo base |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (el modelo base BERT-Base usa 512 tokens) |
| Tipos de cuantizacion | no disponible; el checkpoint se distribuye en `pytorch_model.bin` con factores de bajo rango y buffers de compresion |
| Idiomas soportados | ingles (`en`) |
| Licencia | MIT |
| Formato de pesos | PyTorch (`pytorch_model.bin`); requiere reconstruccion de topologia con NeuralOps antes de cargar el state dict |

Datos adicionales del perfil de compresion:

| Propiedad | Valor |
|---|---|
| Clave de registro (`COMPRESSOR_REGISTRY`) | `asvd` |
| Clase NeuralOps | `ASVDCompressor` (familia `svd`) |
| Rango de exhibicion (`k`) | 256 |
| Reduccion de parametros | -8,61 % |
| Ratio de compresion fisica | 1,094x |
| LoRA healing aplicado en el checkpoint publicado | No |
| Tamano del repositorio | 0,2 GB |
| Pesos empaquetados | 191,0 MB |

## Arquitectura y entrenamiento

El modelo parte de `google-bert/bert-base-uncased`, un transformer encoder bidireccional de 12 capas y dimension oculta 768, y se ajusta para clasificacion de secuencias con dos etiquetas (negativo/positivo) sobre GLUE SST-2. Sobre ese modelo ajustado se aplica el compresor ASVD (`ASVDCompressor`), que realiza una descomposicion de valores singulares con hooks de compresion de cache KV y formato de E/S `compressed_tensors`. El rango seleccionado para el checkpoint publicado es `k=256`, que produce 100.058.882 parametros tras la compresion.

La evaluacion se llevo a cabo fisicamente en una NVIDIA GeForce RTX 3090 (24 GB) sobre la particion de validacion de GLUE SST-2 (872 muestras). La metodologia de NeuralOps contempla aplicar LoRA healing con `r=8`, 50 pasos, `lr=2e-4` y un presupuesto de 45 segundos cuando la compresion zero-shot degrada la precision mas de 2,0 puntos porcentuales junto con una reduccion superior a 1,10x. En el rango `k=256` el checkpoint publicado no lleva LoRA healing aplicado, ya que la caida zero-shot fue de 1,49 puntos. En los rangos mas agresivos (`k=128`, `k=64`, `k=32`) si se aplico LoRA healing, con resultados notablemente peores. No se dispone de datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO en el ajuste original de SST-2.

## Capacidades

- Clasificacion binaria de sentimiento en ingles (etiquetas 0 = negativo, 1 = positivo) sobre textos de tipo reseña.
- Inferencia de secuencia unica mediante `BertForSequenceClassification` con `num_labels=2`.
- Compatibilidad con el ecosistema `transformers` una vez reconstruida la topologia comprimida con NeuralOps.
- Carga en una linea mediante la API de hub de NeuralOps (`load_surgeried_model`).
- Soporte de telemetria de compresion embebida (`compression_summary.json`) para auditoria de ratios y precision por rango.
- No dispone de generacion de texto, razonamiento multi-paso, tool calling, capacidades de agente, vision ni audio.

## Casos de uso

- Analisis de sentimiento en resenas de producto en ingles: el modelo clasifica cada resena como positiva o negativa en una sola pasada; su tamano reducido (100 M de parametros, 191 MB de pesos) permite desplegarlo en CPU o en GPU de gama media para volumenes moderados.
- Filtrado previo de contenido en pipelines de datos: como clasificador binario rapido, puede etiquetar grandes lotes de textos antes de pasarlos a un modelo mayor, reduciendo el coste computacional del preprocesado.
- Monitorizacion de opinion en redes sociales: con un contexto de hasta 512 tokens (heredado de BERT-Base), puede procesar publicaciones y comentarios individuales para generar series temporales de polaridad.
- Banco de pruebas de tecnicas de compresion: el checkpoint y su `compression_summary.json` sirven para reproducir la curva precision-ratio en rangos k=256, 128, 64 y 32 y validar implementaciones propias de ASVD o SVD.
- Docencia e investigacion en eficiencia de modelos: permite ilustrar en un caso concreto el compromiso entre reduccion de parametros y precision downstream, con datos verificables sobre 872 muestras de SST-2.
- Clasificacion en entornos con restricciones de memoria: al ocupar 191 MB en disco y requerir menos VRAM que el BERT-Base completo, es adecuado para dispositivos edge o contenedores con limites estrictos de memoria.
- Integracion en sistemas de moderacion de comentarios: como capa de senal adicional junto a reglas heuristicas, aportando una puntuacion de polaridad sobre el texto del usuario.

## Benchmarks y rendimiento

Resultados declarados por el autor en el `model-index` de la model card (no verificados):

| Tarea | Dataset | Metrica | Valor |
|---|---|---|---|
| Sentiment Classification | GLUE SST-2 (validacion) | Accuracy | 90,14 % |

Evaluacion multi-rango declarada por el autor (RTX 3090, 872 muestras de validacion):

| Rango (k) | Ratio fisico | Parametros comprimidos (reduccion) | Accuracy zero-shot | Accuracy con LoRA healing | Diferencia vs profesor (91,63 %) |
|:---:|:---:|---:|---:|---:|---:|
| 256 (publicado) | 1,09x | 100.058.882 (-8,6 %) | 90,14 % | 90,14 % | -1,49 % |
| 128 | 1,21x | 90.615.554 (-17,2 %) | 84,98 % | 69,95 % (LoRA) | -21,68 % |
| 64 | 1,27x | 85.893.890 (-21,5 %) | 71,79 % | 49,08 % (LoRA) | -42,55 % |
| 32 | 1,31x | 83.533.058 (-23,7 %) | 47,82 % | 50,92 % (LoRA) | -40,71 % |

No se han publicado otros resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 100 M de parametros en precision completa el modelo ocupa aproximadamente 400 MB en memoria, y con cuantizacion de 8 bits o 4 bits se reduce a la mitad o a un cuarto.
- GPU recomendadas: la evaluacion del autor se realizo en una NVIDIA GeForce RTX 3090 (24 GB), aunque el modelo cabe holgadamente en GPUs consumer de gama media y baja (por ejemplo, RTX 3060 o superiores).
- Cabe en GPU consumer: si, con amplio margen; tambien es viable en CPU para lotes pequenos.
- Opciones de despliegue: no se documentan opciones estandar como vLLM, llama.cpp, Ollama o TGI. La carga requiere reconstruir la topologia con `neuralops.core.compression_pipeline.compress_model` antes de aplicar el state dict, o usar `neuralops.hub.load_surgeried_model`.
- Latencia y throughput estimados: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Accuracy SST-2 (val) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Hooshaai/bert-comp-asvd-sst2 | 100.058.882 (comprimido) | no disponible (512 en BERT-Base) | 90,14 % | MIT | Hugging Face |
| google-bert/bert-base-uncased (profesor ajustado a SST-2) | 109.483.778 | 512 | 91,63 % | Apache 2.0 (modelo base) | Hugging Face |
| BERT-Base comprimido con rango k=128 (mismo zoo) | 90.615.554 | no disponible | 84,98 % zero-shot / 69,95 % con LoRA | MIT | Hugging Face |

No se dispone de datos de comparativas con otros modelos de clasificacion de sentimiento en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo solo soporta ingles; no se ha evaluado su comportamiento en otros idiomas.
- La precision cae 1,49 puntos porcentuales respecto al profesor sin comprimir, y los rangos mas agresivos (k=128, 64, 32) muestran degradaciones severas, en algunos casos con LoRA healing que empeora el resultado zero-shot (k=128 pasa de 84,98 % a 69,95 %).
- La carga no es directa con `AutoModelForSequenceClassification`; requiere reconstruir la topologia comprimida con NeuralOps antes de aplicar el state dict, lo que anade una dependencia de la libreria.
- El resultado de 90,14 % en SST-2 esta marcado como no verificado (`verified: false`) en el `model-index`.
- La licencia es MIT, lo que permite uso comercial, pero el modelo base `google-bert/bert-base-uncased` tiene licencia Apache 2.0 y el uso combinado debe respetar ambas.
- Riesgo de alucinacion: al ser un clasificador binario, no genera texto, pero puede producir etiquetas erroneas en dominios distintos de las resenas de SST-2 (por ejemplo, textos tecnicos o jerga).
- No se documentan sesgos conocidos en la informacion proporcionada.
- El contexto maximo no se especifica en la model card; se asume el de BERT-Base (512 tokens), pero no esta confirmado para la version comprimida.
- El repositorio tiene 48 descargas y 0 likes, por lo que no hay evidencia de uso en produccion ni validacion comunitaria.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Hooshaai/bert-comp-asvd-sst2
- Modelo base: https://huggingface.co/google-bert/bert-base-uncased
- Libreria NeuralOps: https://github.com/tahamajs/NeuralOps
- Implementacion del compresor ASVD: https://github.com/tahamajs/NeuralOps/blob/main/neuralops/compression/svd/asvd_compressor.py
- Licencia MIT de NeuralOps: https://github.com/tahamajs/NeuralOps/blob/main/LICENSE
- Dataset GLUE SST-2: https://huggingface.co/datasets/nyu-mll/glue
