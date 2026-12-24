# Hooshaai/bert-comp-a3-compressor-sst2

## Resumen
`bert-comp-a3-compressor-sst2` es un checkpoint de clasificacion de texto derivado de `google-bert/bert-base-uncased`, afinado sobre GLUE SST-2 y comprimido fisicamente con el motor `a3_compressor` de la libreria NeuralOps (desarrollada por el autor del repositorio, Hooshaai). Su proposito es demostrar que una poda por factorizacion SVD de bajo rango puede aplicarse a un encoder tipo BERT manteniendo practicamente la precision del "teacher" original: el modelo comprimido obtiene un 91,17% de precision en la particion de validacion de GLUE SST-2 frente al 91,63% del modelo de partida.

El checkpoint Serializado corresponde al rango Pareto `k=256`, con 102.405.890 parametros (una reduccion del 6,46% respecto a los 109.483.778 del BERT-Base original) y un ratio de compresion fisico de 1,07x. El repositorio ocupa 0,2 GB y contiene pesos PyTorch, configuracion y telemetria de compresion. Es un modelo pequeno y especializado, no un modelo generalista: no genera texto ni razona libremente, solo asigna una etiqueta binaria de sentimiento.

Su relevancia ahora es metodologica: la libreria NeuralOps, junto con el "compressor zoo" que la acompana, propone un flujo reproducible de compresion y "healing" con LoRA para modelos transformers, dirigido a quienes quieren reducir tamano de despliegue en entornos con GPU limitada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder tipo BERT (12 capas, dimension oculta 768), comprimida con factorizacion SVD de bajo rango activada por activaciones (`a3_compressor`) |
| Parametros totales | 102.405.890 (tras compresion; 109.483.778 en el modelo base sin comprimir) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible (el modelo base `bert-base-uncased` admite 512 tokens, pero no se declara en la model card) |
| Tipos de cuantizacion | No disponible (el repositorio solo incluye pesos en punto flotante serializados; se mencionan "quantization buffers" en la descripcion de artefactos, sin especificar precision) |
| Idiomas soportados | Ingles (`en`) |
| Licencia | MIT |
| Formato de pesos | `pytorch_model.bin` (state dict de PyTorch) + `config.json` + `compression_summary.json` y activos de tokenizador (`vocab.txt`, `tokenizer.json`, `tokenizer_config.json`) |

## Arquitectura y entrenamiento
El modelo parte de `google-bert/bert-base-uncased`, un encoder Transformer de 12 capas y dimension oculta 768 con 109.483.778 parametros, afinado para clasificacion de secuencias de 2 clases (positivo/negativo) sobre GLUE SST-2. Sobre ese punto de partida se aplica el compresor `A3Compressor`, de la familia `low_rank`: un compresor SVD factorizado que pondera por el segundo momento de activaciones (E[x²]) y que opcionalmente aplica blanqueado completo de Cholesky, busqueda de rango STRS y recalibracion de capas LayerNorm. El rango seleccionado para el checkpoint publicado es k=256.

La model card describe una evaluacion Pareto sistematica sobre 4 rangos (256, 128, 64 y 32), ejecutada fisicamente en una NVIDIA GeForce RTX 3090 (24 GB) sobre la particion de validacion de SST-2 (872 muestras). El protocolo de "LoRA healing" (adaptadores LoRA de r=8, 50 pasos, lr=2e-4, presupuesto de 45 segundos) solo se activa cuando la compresion zero-shot degrada la precision mas de 2,0 puntos porcentuales junto con una reduccion superior a 1,10x. En el rango k=256 publicado no se aplico healing (`LoRA Recovery Applied: False`), pero los pesos serializados SI incorporan los factores de bajo rango y los buffers de cuantizacion correspondientes. No hay datasets de preentrenamiento, RLHF ni DPO documentados en la informacion disponible; el unico dato de ajuste documentado es el finetuning sobre SST-2.

## Capacidades
- Clasificacion binaria de sentimiento (positivo/negativo) sobre frases en ingles, tarea GLUE SST-2.
- Razonamiento cero: no es un modelo generative; no produce texto libre.
- No soporta tool calling / function calling ni agentes.
- No soporta razonamiento multi-paso ni modo "thinking".
- Capacidad multilingue limitada al ingles, heredada del vocabulario `bert-base-uncased`.
- No dispone de vision, audio ni otras modalidades.
- Se usa a traves de dos vias: el flujo estandar de `transformers` (`BertForSequenceClassification` mas reconstruccion del topologia con `compress_model`) y la API `neuralops.hub.load_surgeried_model`.
- El repositorio incluye telemetria machine-readable (`compression_summary.json`) de los rangos evaluados (256, 128, 64, 32), util para reproducir la curva Pareto.

## Casos de uso
- Analisis de sentimiento en resenas de producto: el modelo clasifica frases en ingles en positivo/negativo con 91,17% de precision en SST-2, adecuado para triaje de opiniones en soporte o e-commerce.
- Moderacion de comentarios: filtro binario de toxicidad y tono positivo/negativo en foros en ingles, donde el coste computacional bajo (102,4 M de parametros) permite procesar volumen alto en CPU.
- Enrutado previo de tickets de atencion al cliente: como etapa clasificadora barata antes de un LLM mayor, reduciendo coste por consulta en conversaciones multi-turno en ingles.
- Procesamiento de encuestas y feedback NPS: extraccion de polaridad a gran escala sobre respuestas abiertas en ingles, con despliegue en una sola RTX 4090 o CPU.
- Investigacion sobre compresion de modelos: servir como checkpoint de referencia para reproducir el pipeline `a3_compressor` y comparar curvas Pareto (`k=256, 128, 64, 32`) frente a otros metodos de poda.
- Evaluacion de seguridad y calidad de pipelines de compresion: al incluir `compression_summary.json`, permite auditar el delta de precision (-0,46% frente al teacher) de una tecnica de compresion concreta antes de aplicarla a modelos mayores.
- Documentacion de benchmarks internos: modelo de juguete para validar que un pipeline propio de inferencia con `neuralops.hub` carga y ejecuta correctamente los pesos comprimidos.

## Benchmarks y rendimiento

Resultados declarados por el autor del modelo (no verificados por un tercero):

| Metrica | Valor | Nota |
|---|---|---|
| GLUE SST-2 validacion — Accuracy (k=256 mostrar) | 91,17% | Checkpoint publicado, zero-shot |
| GLUE SST-2 validacion — Accuracy (teacher `bert-base-uncased`) | 91,63% | Baseline sin comprimir |
| Delta vs teacher | -0,46% | |
| Ratio de compresion fisico (k=256) | 1,07x (-6,5% parametros) | 102.405.890 vs 109.483.778 |
| k=128 | 90,14% | Ratio 1,08x, -7,6% |
| k=64 | 90,71% | Ratio 1,06x, -5,7% |
| k=32 | 91,17% | Ratio 1,05x, -4,6% |

Datos tomados de la model card; no se han publicado otros benchmarks (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware
- VRAM estimatoria para inferencia en fp32: aproximadamente 410 MB solo para pesos (102,4 M x 4 bytes) mas activaciones, alrededor de 0,5-1 GB. En fp16/bf16: ~205 MB de pesos. No hay cuantizacion declarada, pero el modelo base BERT-Base suele caber en ~1 GB en fp32 con batch pequeno.
- GPU recomendadas: RTX 3090 (24 GB) es la GPU usada por el autor para la evaluacion; cualquier GPU consumer con >=2 GB de VRAM es suficiente para este modelo. Tambien cabe en CPU en escenarios de throughput moderado.
- Cabe en consumer GPU: si, en cualquier GPU con 2 GB o mas (GTX 1650, RTX 3060, RTX 4090, etc.).
- Opciones de despliegue: el flujo documentado es `neuralops.hub.load_surgeried_model` sobre Hugging Face Hub, o reconstruccion manual con `transformers.BertForSequenceClassification` mas `compress_model`. No se documentan soporte de vLLM, llama.cpp, Ollama ni TGI; al no ser GGUF no es compatible con llama.cpp.
- Latencia y throughput: no disponibles. No se reportan mediciones de latencia ni de tokens/s; la unica referencia de hardware es la evaluacion del autor en RTX 3090 sobre 872 muestras de SST-2, sin tiempo documentado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| `Hooshaai/bert-comp-a3-compressor-sst2` | 102,4 M (comprimido) | No disponible | MIT | Hugging Face (`neuralops`) | SST-2 91,17% (declarado) |
| `google-bert/bert-base-uncased` | 109,5 M | 512 tokens | Apache 2.0 (no disponible en la informacion provista; confirmar en el repo) | Hugging Face (`transformers`) | Baseline del que deriva; SST-2 91,63% segun el autor |
| `cross-encoder/ms-marco-MiniLM-L-6-v2` | ~22,7 M | 512 tokens | MIT | Hugging Face (`sentence-transformers`) | Clasificador/reranker vinculo, no directamente comparable en tarea |
| `distilbert-base-uncased-finetuned-sst-2-english` | ~67 M | 512 tokens | Apache 2.0 | Hugging Face (`transformers`) | Clasificador SST-2; alternativa mas pequena y mas establecida |

La comparativa con `distilbert-base-uncased-finetuned-sst-2-english` es la mas util en la practica: similar tarea, distinta licencia, mayor madurez de ecosistema (`transformers` nativo frente a reconstruccion con `neuralops`) y menor tamano. La ventaja diferencial de este checkpoint no es la precision ni el tamano, sino servir de referencia reproducible para el pipeline de compresion `a3_compressor`.

## Limitaciones y advertencias
- Dominio y idioma limitados: solo ingles, solo clasificacion binaria de sentimiento; no puede aplicarse a otras tareas sin reentrenamiento.
- Rendimiento en SST-2 (91,17%) esta declarado por el autor y marcado como `verified: false`; no hay evaluacion independiente.
- El metodo de compresion `a3_compressor` es experimental y pertenece a una libreria ("NeuralOps", repositorio `tahamajs/NeuralOps`) con adopcion limitada; los APIs citados en la model card (`neuralops.hub.load_surgeried_model`, `neuralops.core.compression_pipeline.compress_model`) deben verificarse en la version actual de la libreria.
- La licencia es MIT, lo que permite uso comercial, pero conviene revisar los terminos del modelo base `bert-base-uncased` (el repositorio enlaza a `licenses/LICENSE` del proyecto NeuralOps).
- No se documentan cuantizaciones GGUF/ONNX, por lo que el despliegue en entornos sin PyTorch no esta soportado oficialmente.
- No hay informacion sobre sesgos conocidos, tasa de alucinacion (no aplica a clasificacion) ni robustez ante ataques adversariales.
- El repositorio tiene 34 descargas y 0 likes en la fecha de ultima actualizacion (diciembre de 2026), lo que sugiere validacion comunitaria minima.
- La model card contiene enlaces a `tahamajs/bert-comp-a3-compressor-sst2` (repo distinto al ID `Hooshaai/bert-comp-a3-compressor-sst2`); verificar que los artefactos descargados corresponden al repo correcto.
- El modelo no sirve para generacion de texto, agentes, tool calling ni razonamiento multi-paso: no es un LLM generativo.

## Enlaces
- Repositorio en Hugging Face: https://huggingface.co/Hooshaai/bert-comp-a3-compressor-sst2
- Modelo base: https://huggingface.co/google-bert/bert-base-uncased
- Libreria NeuralOps (repositorio): https://github.com/tahamajs/NeuralOps
- Implementacion del compresor `a3_compressor`: https://github.com/tahamajs/NeuralOps/blob/main/neuralops/compression/low_rank/a3_compressor.py
- Licencia MIT del proyecto: https://github.com/tahamajs/NeuralOps/blob/main/LICENSE
- Dataset GLUE SST-2: https://huggingface.co/datasets/nyu-mll/glue
