# Hooshaai/bert-comp-slicegpt-pca-sst2

## Resumen

`bert-comp-slicegpt-pca-sst2` es un checkpoint de `google-bert/bert-base-uncased` comprimido fisicamente mediante la tecnica `slicegpt_pca` (`SliceGPTPCACompressor`) de la libreria NeuralOps y ajustado para clasificacion de sentimiento binaria en GLUE SST-2. El modelo parte de los 109.483.778 parametros del BERT-base original (12 capas, dimension oculta 768) y los reduce a 34.956.916 parametros, una compresion fisica de 3,13x (-68,1 %), mediante proyeccion PCA consciente de activaciones y sustitucion de capas densas por factorizaciones SVD de bajo rango.

El checkpoint serializado corresponde al rango `k=128` y aplica una recuperacion LoRA (`r=8`, 50 pasos, `lr=2e-4`) tras la compresion en frio, que eleva la precision en SST-2 del 51,38 % (zero-shot) al 73,39 %. El modelo docente de referencia alcanza 91,63 %, por lo que la perdida de paridad es de -18,24 puntos. Es relevante como ejemplo reproducible de compresion estructural agresiva con recuperacion de rendimiento, y como pieza de un zoo de modelos comprimidos orientado a despliegue con huella de memoria reducida.

El autor es Hooshaai y el modelo se distribuye bajo licencia MIT, con pesos en formato `pytorch_model.bin` y tokenizador estandar de `bert-base-uncased`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BERT-base (transformer encoder) comprimido con SliceGPT PCA y factorizacion SVD de bajo rango |
| Parametros totales | 34.956.916 (modelo comprimido); 109.483.778 en el docente original |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (BERT-base estandar: 512 tokens) |
| Tipos de cuantizacion | no disponible (la compresion aplicada es estructural, no de cuantizacion de pesos) |
| Idiomas soportados | ingles (`en`) |
| Licencia | MIT |
| Formato de pesos | `pytorch_model.bin` (state dict serializado); tokenizador en `vocab.txt`, `tokenizer.json`, `tokenizer_config.json` |

## Arquitectura y entrenamiento

El modelo parte de `google-bert/bert-base-uncased`, un transformer encoder de 12 capas y dimension 768. Sobre esa base se aplica el compresor `SliceGPTPCACompressor` (clave `slicegpt_pca` en el registro de NeuralOps), que realiza una proyeccion en coordenadas principales consciente de activaciones y recorta dimensiones en capas Linear y Conv1D. Cada peso denso recortado se sustituye por una factorizacion SVD de bajo rango (`SVDLinear`), de modo que el numero de parametros cae realmente de `d_out*d_in` a `(d_out+d_in)*keep`.

El checkpoint publicado corresponde al rango `k=128` (3,13x de compresion). Tras la compresion en frio, que degrada la precision en SST-2 hasta el 51,38 %, se aplica un ajuste LoRA de recuperacion con `r=8`, 50 pasos y `lr=2e-4` en un presupuesto de 45 segundos, que eleva la precision al 73,39 %. La evaluacion se realizo fisicamente en una NVIDIA GeForce RTX 3090 (24 GB) sobre el split de validacion de GLUE SST-2 (872 muestras). El autor documento tambien los rangos `k=256`, `k=64` (fallo/crash) y `k=32` (3,70x de compresion, 60,21 % tras LoRA).

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset de ajuste fino ni si se emplearon tecnicas de RLHF o DPO.

## Capacidades

- Clasificacion de sentimiento binaria (positivo/negativo) en ingles sobre textos cortos, tarea objetivo del ajuste en SST-2.
- Codificacion de texto con representaciones contextuales de BERT-base, aprovechables para tareas derivadas de clasificacion y extraccion de caracteristicas.
- Inferencia ligera: el checkpoint comprimido reduce el coste de memoria y computo frente al BERT-base original.
- No soporta generacion de texto, tool calling, function calling, razonamiento multi-paso ni modo de pensamiento: es un modelo encoder de clasificacion.
- No dispone de capacidades de vision, audio ni multilingues (solo ingles).
- No se documentan capacidades de agentes ni de razonamiento multi-paso.

## Casos de uso

- Analisis de sentimiento en resenas de producto: el modelo clasifica resenas cortas en positivo o negativo con un encoder de 35 M de parametros, adecuado para procesar volumenes altos en CPU o GPU de gama baja.
- Moderacion de comentarios en foros y redes: permite filtrar tono negativo en tiempo real con latencia baja gracias a la reduccion de parametros y a la ventana estandar de BERT.
- Clasificacion de encuestas de satisfaccion (NPS, CSAT): se aplica sobre respuestas abiertas breves para agregar sentimiento por lote en pipelines de analitica.
- Etiquetado de resenas en comercio electronico: integrable en un pipeline de ingestion para enriquecer catalogos con polaridad de sentimiento antes de indexar.
- Prototipado de investigacion en compresion de modelos: sirve como referencia reproducible para comparar tecnicas de compresion estructural (SliceGPT PCA) frente a poda o cuantizacion.
- Despliegue en entornos con restricciones de memoria: el checkpoint de 66,8 MB permite ejecutar inferencia en dispositivos edge o contenedores con presupuesto de RAM limitado.
- Filtro previo en pipelines de anotacion: como clasificador de primera etapa para priorizar muestras que requieren revision humana.

## Benchmarks y rendimiento

Resultados declarados por el autor en el model-index (no verificados):

| Metrica | Valor |
|---|---|
| GLUE SST-2 Validation Accuracy (checkpoint publicado, k=128, con LoRA) | 73,39 % |
| GLUE SST-2 Validation Accuracy (zero-shot tras compresion) | 51,38 % |
| GLUE SST-2 Validation Accuracy (docente `bert-base-uncased`) | 91,63 % |
| Paridad frente al docente | -18,24 puntos |

Evaluacion multi-rango documentada por el autor:

| Rango (k) | Ratio fisico | Parametros comprimidos (reduccion) | Precision zero-shot | Precision tras LoRA | Paridad vs docente |
|:---:|:---:|---:|---:|---:|---:|
| 256 | 3,13x | 34.956.916 (-68,1 %) | 51,38 % | 73,39 % | -18,24 |
| 128 (publicado) | 3,13x | 34.956.916 (-68,1 %) | 51,38 % | 73,39 % | -18,24 |
| 64 | no disponible | no disponible | FAIL_CRASH | no disponible | no disponible |
| 32 | 3,70x | 29.603.984 (-73,0 %) | 50,80 % | 60,21 % | -31,42 |

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en fp32 para el checkpoint comprimido de 34,96 M de parametros (aproximadamente 140 MB de pesos mas activaciones y batch).
- GPU recomendadas: cualquier GPU consumer moderna es suficiente; el autor valido en NVIDIA GeForce RTX 3090 (24 GB), pero el modelo cabe holgadamente en RTX 3060, RTX 4090, T4, L4 o incluso CPU.
- Cabe en GPU consumer: si, en practicamente cualquier GPU consumer y en CPU.
- Opciones de despliegue: la carga requiere reconstruir la topologia comprimida con `neuralops.core.compression_pipeline.compress_model` antes de cargar el `pytorch_model.bin`; el autor indica tambien una API `neuralops.hub.load_surgeried_model`. No se documenta soporte directo en vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | SST-2 (val) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `bert-comp-slicegpt-pca-sst2` (este) | 34,96 M (comprimido) | no disponible (BERT-base: 512) | 73,39 % | MIT | Hugging Face |
| `google-bert/bert-base-uncased` (docente) | 109,48 M | 512 | 91,63 % (referencia del autor) | Apache 2.0 | Hugging Face |
| `distilbert-base-uncased-finetuned-sst-2-english` | 66,96 M | 512 | no disponible en la informacion | Apache 2.0 | Hugging Face |
| `textattack/bert-base-uncased-SST-2` | 109,48 M | 512 | no disponible en la informacion | Apache 2.0 | Hugging Face |

La comparativa con alternativas de la misma tarea no dispone de cifras verificadas en la informacion proporcionada; los valores de los modelos alternativos se indican como no disponibles.

## Limitaciones y advertencias

- Perdida de precision significativa: 73,39 % frente al 91,63 % del docente, una caida de 18,24 puntos que limita su uso en produccion donde se exija alta exactitud.
- El rango `k=64` provoco un fallo (`FAIL_CRASH`) durante la evaluacion del autor; no se recomienda ese rango sin validacion adicional.
- Solo ingles: no soporta otros idiomas.
- Sesgos heredados de `bert-base-uncased` y del corpus de ajuste GLUE SST-2, orientado a resenas de peliculas; el dominio de aplicacion puede degradar la precision fuera de ese registro.
- Riesgo de alucinacion no aplica como tal (es un clasificador), pero si de clasificaciones erroneas en textos ambiguos, sarcasticos o fuera de dominio.
- La carga no es directa con `AutoModel.from_pretrained`: requiere reconstruir la topologia comprimida con NeuralOps antes de cargar el state dict, lo que anade dependencia de una libreria concreta.
- Licencia MIT: permite uso comercial, pero conviene revisar la licencia del modelo base (`bert-base-uncased`, Apache 2.0) y la del repositorio NeuralOps.
- El checkpoint se serializa como `pytorch_model.bin`, no como `safetensors`; conviene auditar el fichero antes de cargarlo en entornos sensibles.
- Los resultados de benchmarks estan declarados por el autor y marcados como no verificados (`verified: false`).

## Enlaces

- Hugging Face: https://huggingface.co/Hooshaai/bert-comp-slicegpt-pca-sst2
- Repositorio NeuralOps: https://github.com/tahamajs/NeuralOps
- Implementacion del compresor `slicegpt_pca`: https://github.com/tahamajs/NeuralOps/blob/main/neuralops/compression/quantization/slicegpt_pca.py
- Licencia MIT del proyecto: https://github.com/tahamajs/NeuralOps/blob/main/LICENSE
- Modelo base: https://huggingface.co/google-bert/bert-base-uncased
- Dataset GLUE SST-2: https://huggingface.co/datasets/nyu-mll/glue
