# Hooshaai/bert-comp-admm-pruner-sst2

## Resumen

`bert-comp-admm-pruner-sst2` es un checkpoint de `google-bert/bert-base-uncased` (109.483.778 parametros, 12 capas, dimension oculta 768) afinado para clasificacion de sentimiento en GLUE SST-2 y procesado con el motor de poda `admm_pruner` (`ADMMPruner`) de la libreria NeuralOps, desarrollada por Hooshaai (repositorio `tahamajs/NeuralOps`). El checkpoint publicado corresponde al rango Pareto `k=32`, con ratio de compresion fisica de 1,00x y una reduccion de parametros del 0,0 %, es decir, sin eliminacion efectiva de pesos en el artefacto serializado.

El modelo resuelve una tarea acotada de clasificacion binaria de sentimiento en ingles (0 = negativo, 1 = positivo) sobre textos cortos tipo resena. Su relevancia es sobre todo metodologica: sirve como ejemplo reproducible de un pipeline de compresion con poda ADMM, destilacion de reconstruccion por capas, sparsity semi-estructurada 2:4 y gradientes STE, con evaluacion multi-rango (k = 256, 128, 64, 32) y una rutina de "LoRA healing" (r=8, 50 pasos, lr=2e-4) que en este caso no llego a aplicarse.

El dato critico es el rendimiento: la accuracy declarada en validacion de GLUE SST-2 es del 52,52 %, frente al 91,63 % del modelo profesor, una perdida de paridad de -39,11 puntos. El checkpoint no es apto para uso en produccion como clasificador de sentimiento; su interes es experimental y de inspeccion del pipeline de compresion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BERT-base (transformer encoder bidireccional), 12 capas, D=768, tarea de clasificacion de secuencias con 2 etiquetas |
| Parametros totales | 109.483.778 (identico al modelo base; reduccion del 0,0 %) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (el modelo base admite hasta 512 tokens) |
| Tipos de cuantizacion | No disponible; el artefacto es un state dict de PyTorch en `pytorch_model.bin` |
| Idiomas soportados | Ingles (`en`) |
| Licencia | MIT |
| Formato de pesos | `pytorch_model.bin` (state dict de PyTorch), mas `config.json`, `compression_summary.json` y activos de tokenizer (`vocab.txt`, `tokenizer.json`, `tokenizer_config.json`) |

## Arquitectura y entrenamiento

La arquitectura subyacente es BERT-base uncased: 12 capas de encoder transformer con atencion bidireccional, 12 cabezas de atencion y dimension oculta de 768, adaptada a clasificacion binaria con una cabeza `BertForSequenceClassification` de 2 etiquetas. Sobre esa base se aplica el motor `ADMMPruner` de NeuralOps, que combina poda ADMM con destilacion de reconstruccion capa por capa, sparsity semi-estructurada 2:4, gradientes con estimador recto (STE) y programacion dinamica del parametro rho. El rango seleccionado para el checkpoint publicado es `k=32`.

El pipeline evalua cuatro rangos (256, 128, 64 y 32) sobre el split de validacion de GLUE SST-2 (872 muestras) en una NVIDIA GeForce RTX 3090 de 24 GB. La regla de activacion del "LoRA healing" es que la compresion zero-shot caiga mas de 2,0 puntos de accuracy junto con una reduccion superior a 1,10x; en los cuatro rangos evaluados el ratio fisico es 1,00x y la reduccion es del 0,0 %, por lo que no se aplico recuperacion LoRA en ninguno (el campo `LoRA Recovery Applied` figura como `False`). No se documentan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO; el ajuste se realizo sobre GLUE SST-2.

## Capacidades

- Clasificacion binaria de sentimiento en ingles sobre textos cortos (resenas), con salida de 2 logits.
- Inferencia estandar de BERT-base: representaciones contextuales bidireccionales reutilizables si se reemplaza la cabeza de clasificacion.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- Multilingue: no; solo ingles.
- Capacidades especiales: ninguna documentada (sin modo thinking, sin vision, sin audio).
- El checkpoint se carga reconstruyendo primero la topologia comprimida con `compress_model` y despues aplicando el state dict con `strict=False`.

## Casos de uso

- Validacion de pipelines de compresion: reproducir la evaluacion multi-rango (k = 256, 128, 64, 32) sobre GLUE SST-2 para comprobar el comportamiento de `ADMMPruner` y la rutina de LoRA healing en un entorno controlado con una sola GPU de 24 GB.
- Docencia e investigacion sobre poda ADMM: usar el checkpoint como caso de estudio de sparsity 2:4, STE y programacion de rho, comparando la accuracy zero-shot frente a la del profesor (91,63 %).
- Pruebas de integracion de la libreria NeuralOps: el ejemplo de carga con `load_surgeried_model` permite verificar de extremo a extremo la API del hub y la reconstruccion de topologias comprimidas.
- Benchmarking de infraestructura de inferencia: al tener el mismo numero de parametros que BERT-base, sirve para medir latencia y throughput de despliegue (vLLM, TGI, ONNX Runtime) sin introducir variables de tamano.
- Filtrado preliminar de resenas en entornos de investigacion: solo si se acepta una accuracy cercana al azar (52,52 %), por ejemplo para generar datos etiquetados de forma debil y comparar contra un modelo profesor.
- Extraccion de caracteristicas para experimentos de destilacion: las representaciones de las 12 capas pueden emplearse como punto de partida en estudios de recuperacion con LoRA sobre modelos podados.

## Benchmarks y rendimiento

Resultados declarados por el autor en el `model-index` de la model card (no verificados):

| Tarea | Dataset | Split | Metrica | Valor |
|---|---|---|---|---|
| Sentiment Classification | GLUE SST-2 (`nyu-mll/glue`, config `sst2`) | validation | Accuracy | 52,52 % |

Evaluacion multi-rango declarada por el autor (872 muestras de validacion, RTX 3090):

| Rango (k) | Ratio fisico | Parametros comprimidos (reduccion) | Accuracy zero-shot | Accuracy con healing | Paridad vs profesor (91,63 %) |
|---|---|---|---|---|---|
| 256 | 1,00x | 109.483.778 (-0,0 %) | 51,38 % | 51,38 % | -40,25 % |
| 128 | 1,00x | 109.483.778 (-0,0 %) | 51,03 % | 51,03 % | -40,60 % |
| 64 | 1,00x | 109.483.778 (-0,0 %) | 50,92 % | 50,92 % | -40,71 % |
| 32 (publicado) | 1,00x | 109.483.778 (-0,0 %) | 52,52 % | 52,52 % | -39,11 % |

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: en torno a 0,44 GB solo para pesos (109,5 M de parametros), mas activaciones; el repositorio ocupa 0,2 GB en disco.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM es suficiente; el autor evaluo en NVIDIA GeForce RTX 3090 (24 GB).
- Cabe en GPU de consumo: si, en practicamente cualquier GPU consumer moderna (RTX 3060, RTX 4060, RTX 4090) e incluso en CPU para lotes pequenos.
- Opciones de despliegue: carga nativa con `transformers` (`BertForSequenceClassification`) mas reconstruccion con `neuralops.core.compression_pipeline.compress_model`; tambien `neuralops.hub.load_surgeried_model`. No se documentan exportaciones a GGUF, ONNX ni integracion con vLLM, TGI, Ollama o llama.cpp.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Accuracy SST-2 | Licencia | Notas |
|---|---|---|---|---|---|
| `bert-comp-admm-pruner-sst2` (k=32) | 109,5 M | No disponible (base: 512) | 52,52 % | MIT | Checkpoint podado con ADMMPruner, sin reduccion efectiva de parametros |
| `google-bert/bert-base-uncased` afinado en SST-2 (profesor declarado) | 109,5 M | 512 | 91,63 % | Apache 2.0 (modelo base) | Referencia del propio autor; no es el checkpoint publicado |
| `textattack/bert-base-uncased-SST-2` | 109,5 M | 512 | No disponible en la informacion proporcionada | Apache 2.0 | Alternativa comun de la comunidad para SST-2 |
| `distilbert-base-uncased-finetuned-sst-2-english` | 66 M | 512 | No disponible en la informacion proporcionada | Apache 2.0 | Version destilada, menor huella de memoria |

## Limitaciones y advertencias

- Rendimiento muy por debajo del profesor: 52,52 % frente a 91,63 % en SST-2, apenas por encima del azar en una tarea binaria. No debe usarse como clasificador de sentimiento en produccion.
- El checkpoint declara un ratio de compresion de 1,00x y una reduccion de parametros del 0,0 %: no aporta ahorro real de memoria ni de computo respecto a BERT-base.
- El "LoRA healing" no se aplico en ningun rango, segun la propia model card.
- Solo ingles; cualquier uso en otros idiomas carece de soporte.
- Riesgo de alucinacion y sesgos: no evaluados en la informacion disponible; al ser un modelo afinado en resenas de una unica fuente, el dominio de aplicacion es muy estrecho.
- Restricciones de licencia: MIT para el checkpoint, pero el modelo base es Apache 2.0; conviene revisar ambas condiciones en un uso comercial.
- La carga requiere reconstruir la topologia comprimida con `compress_model` antes de aplicar el state dict con `strict=False`; cargarlo directamente con `from_pretrained` puede producir discrepancias silenciosas de pesos.
- El identificador del repositorio en el ejemplo de la model card (`tahamajs/bert-comp-admm-pruner-sst2`) no coincide con el ID del repositorio en Hugging Face (`Hooshaai/bert-comp-admm-pruner-sst2`); hay que verificar cual resuelve correctamente antes de automatizar descargas.
- Los resultados del `model-index` estan marcados como `verified: false`: son cifras declaradas por el autor, sin verificacion independiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Hooshaai/bert-comp-admm-pruner-sst2
- Modelo base: https://huggingface.co/google-bert/bert-base-uncased
- Repositorio NeuralOps: https://github.com/tahamajs/NeuralOps
- Implementacion del podador ADMM: https://github.com/tahamajs/NeuralOps/blob/main/neuralops/compression/pruning/admm_pruner.py
- Licencia: https://github.com/tahamajs/NeuralOps/blob/main/LICENSE
- Dataset GLUE: https://huggingface.co/datasets/nyu-mll/glue
