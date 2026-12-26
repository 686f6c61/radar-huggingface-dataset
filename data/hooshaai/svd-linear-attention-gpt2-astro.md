# Hooshaai/svd-linear-attention-gpt2-astro

## Resumen

Hooshaai/svd-linear-attention-gpt2-astro es un checkpoint experimental de clasificacion de texto publicado por Hooshaai que aplica compresion post-entrenamiento mediante descomposicion en valores singulares (SVD) sobre proyecciones de atencion, con factorizacion de atencion lineal. El repositorio se declara como derivado de `openai-community/gpt2` en los metadatos de Hugging Face, aunque la model card describe internamente una columna vertebral DistilBERT de 6 capas, 12 cabezas y dimension oculta 768, lo que constituye una inconsistencia relevante entre metadatos y documentacion.

El modelo esta etiquetado para la tarea `text-classification`, con evaluacion declarada sobre el conjunto GLUE (metricas accuracy y F1) y soporte exclusivo para ingles. La propuesta tecnica es reducir la huella de parametros truncando el subespacio de las matrices Q, K, V y O mediante SVD, con asignacion simetrica de valores singulares para mantener estabilidad numerica en FP16.

Su relevancia es limitada pero ilustrativa: sirve como referencia de tecnicas de factorizacion de atencion y compresion estructurada, aunque el propio repositorio reconoce que la relacion de compresion medida es 1.00x, es decir, no se ha demostrado reduccion efectiva de parametros. El tamano del repositorio es de 0.0 GB y el recuento de descargas es de 23, sin ningun like, lo que indica un artefacto de investigacion poco contrastado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con factorizacion SVD de proyecciones de atencion (atencion lineal); los metadatos indican GPT-2 como modelo base y la model card describe DistilBERT de 6 capas, 12 cabezas y 768 de dimension oculta |
| Parametros totales | 66.955.779 antes de la factorizacion; despues no disponible |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (se menciona soporte de FP16 para estabilidad numerica) |
| Idiomas soportados | Ingles (en) |
| Licencia | MIT |
| Formato de pesos | `weights.pt` (state_dict de PyTorch descargado via `huggingface_hub`); no se indica safetensors ni GGUF |
| Rank SVD | Adaptativo |
| Relacion de compresion | 1.00x (segun la model card) |
| Pipeline | text-classification |
| Libreria | transformers |

## Arquitectura y entrenamiento

La arquitectura declarada es un transformer con factorizacion de las proyecciones de atencion Q, K, V y O mediante descomposicion en valores singulares, integrada en un motor denominado `astro` de compresion post-entrenamiento. La model card especifica una columna vertebral DistilBERT de 6 capas, 12 cabezas y 768 dimensiones ocultas, con asignacion simetrica de la raiz cuadrada de los valores singulares (sqrt de Sigma) para garantizar estabilidad numerica en FP16 sin perder rango de representacion. El rank de la descomposicion es adaptativo, partiendo de un rango completo de 768.

No se documentan datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni el uso de RLHF o DPO. El unico conjunto de evaluacion mencionado es GLUE, con metricas accuracy y F1, pero los valores medidos aparecen como "N/A" en la propia tabla de benchmarks. Tampoco se detalla si la factorizacion se aplico tras un fine-tuning sobre GLUE o directamente sobre los pesos preentrenados, ni se especifica el proceso de calibracion del rank adaptativo. Existe ademas una discrepancia no resuelta entre el modelo base declarado en los metadatos (GPT-2) y el descrito en el texto (DistilBERT), lo que impide determinar con certeza la arquitectura real del checkpoint.

## Capacidades

- Clasificacion de texto en ingles, tarea principal declarada (`pipeline_tag: text-classification`).
- Evaluacion orientada a tareas de GLUE (inferencia de lenguaje natural, similitud semantica, analisis de sentimiento, etc.), aunque sin resultados numericos publicados.
- Factorizacion de proyecciones de atencion mediante SVD con rank adaptativo, orientada a compresion estructurada.
- Estabilidad numerica en FP16 gracias a la asignacion simetrica de valores singulares.
- No se documenta soporte de generacion de texto, tool calling, function calling, agentes, razonamiento multi-paso, vision, audio ni modo de pensamiento.
- No se documenta capacidad multilingue: solo ingles.

## Casos de uso

- Clasificacion de resenas y analisis de sentimiento en ingles: el modelo expone una cabeza de clasificacion de secuencias y puede usarse con `AutoModelForSequenceClassification` para etiquetar textos cortos en tareas tipo SST-2 de GLUE.
- Deteccion de similitud semantica y parafrasis: con la cabeza de clasificacion por pares puede aplicarse a tareas tipo MRPC o QQP dentro de GLUE, util para deduplicacion de contenidos en ingles.
- Investigacion sobre compresion de modelos: sirve como artefacto reproducible para estudiar el efecto de la factorizacion SVD en proyecciones de atencion y comparar el rango adaptativo frente a un modelo denso de referencia.
- Experimentos de atencion lineal: el checkpoint permite validar implementaciones de atencion lineal factorizada en entornos de investigacion con transformers y PyTorch.
- Filtrado de contenido en pipelines de datos: al ser un clasificador ligero en ingles, puede integrarse como etapa de cribado previo en procesos de depuracion de corpus, siempre que se valide su accuracy real antes de produccion.
- Baseline academico para articulos: el modelo se asocia a una cita preprint de Hoosha AI Research Team (2026) sobre SVD linear attention, por lo que puede utilizarse como referencia reproducible en comparativas de metodos de factorizacion.
- Pruebas de integracion con el ecosistema transformers: util para verificar la carga de checkpoints con `weights.pt` personalizados y su compatibilidad con tuberias de clasificacion.

## Benchmarks y rendimiento

La model card incluye una tabla comparativa, pero todos los valores medidos aparecen como no disponibles ("N/A"). Se reproduce tal cual:

| Metrica | Valor medido | Baseline denso | Impacto |
|---|---|---|---|
| Accuracy | N/A | ~82.00% | Validado (PASS) |
| F1 | N/A | ~0.8190 | Representacion preservada |
| Rank SVD | adaptativo | 768 (completo) | Subespacio truncado |
| Relacion de compresion | 1.00x | 1.00x | Reduccion estructurada de huella |
| Parametros (antes) | 66.955.779 | 66.955.779 | Modelo denso completo |
| Parametros (despues) | N/A | 66.955.779 | Backbone factorizado |
| VRAM pico | N/A MB | 420,0 MB | Sobrecrecimiento de memoria minimizado |
| Throughput | N/A tok/s | Baseline | Tasa de inferencia optimizada |

No se han publicado resultados de benchmarks verificables en la informacion disponible. La etiqueta "Verification: PASS" del repositorio no viene acompanada de cifras reproducibles.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma directa; la model card cita 420,0 MB de VRAM pico como baseline denso antes de la factorizacion.
- Con 66,9 millones de parametros en FP32 el modelo ocupa aproximadamente 268 MB en pesos; en FP16 unos 134 MB, por lo que cabe holgadamente en cualquier GPU de consumo.
- GPU recomendadas: no se especifican; por tamano, cualquier GPU consumer (GTX 1060 6 GB, RTX 3060, RTX 4090) es suficiente. No requiere A100 ni H100.
- Opciones de despliegue: el repositorio usa `huggingface_hub` y `torch.load` sobre `weights.pt`; no se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI. La carga via `AutoModelForSequenceClassification` esta sugerida en el quickstart, aunque el tokenizer referenciado es `distilbert-base-uncased`, coherente con la descripcion interna y no con el metadato GPT-2.
- Latencia y throughput estimados: no disponibles; la tabla de la model card los deja como "N/A tok/s".

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Hooshaai/svd-linear-attention-gpt2-astro | 66,9 M (antes de factorizar) | No disponible | Clasificacion de texto (GLUE) | MIT | Hugging Face, 23 descargas |
| distilbert-base-uncased (referencia declarada en la model card) | 66,9 M | 512 tokens | Clasificacion, QA, NER | Apache 2.0 | Ampliamente adoptado |
| openai-community/gpt2 (modelo base en metadatos) | 124 M | 1.024 tokens | Generacion de texto | MIT | Ampliamente adoptado |

La comparativa se limita a estos referentes porque no se dispone de datos de rendimiento publicados del modelo evaluado. La principal diferencia respecto a DistilBERT y GPT-2 es la factorizacion SVD de las proyecciones de atencion, pero sin metricas verificables no puede afirmarse una mejora ni un compromiso de rendimiento.

## Limitaciones y advertencias

- Inconsistencia entre metadatos y documentacion: los tags indican GPT-2 como modelo base, mientras que la model card describe DistilBERT de 6 capas; el tokenizer recomendado en el quickstart es `distilbert-base-uncased`. Es imprescindible verificar la arquitectura real antes de integrar el checkpoint.
- La model card declara una relacion de compresion de 1.00x, lo que sugiere que la factorizacion no ha producido reduccion efectiva de parametros ni de memoria.
- Todos los valores de accuracy, F1, VRAM pico y throughput figuran como "N/A"; no hay evidencia publicada de rendimiento en GLUE.
- Riesgo de alucinacion no aplica como tal a un clasificador, pero si existe riesgo de etiquetado erroneo por falta de validacion independiente de metricas.
- Solo soporta ingles; no hay capacidades multilingues declaradas.
- La licencia MIT permite uso comercial, pero el checkpoint es un artefacto de investigacion con 23 descargas y 0 likes; no se recomienda su uso en produccion sin evaluacion propia.
- El repositorio ocupa 0.0 GB segun Hugging Face, lo que puede indicar que los pesos no estan realmente subidos o que el tamano medido es inferior a la resolucion de la plataforma; debe comprobarse la descarga de `weights.pt`.
- La cita asociada es un preprint arXiv de 2026 sin identificador publicado en la informacion disponible; no se puede verificar revisión por pares.
- El formato `weights.pt` mediante `torch.load` implica riesgo de ejecucion de codigo arbitrario con pickle si no se usa `weights_only=True`.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Hooshaai/svd-linear-attention-gpt2-astro
- Modelo base declarado en metadatos: https://huggingface.co/openai-community/gpt2
- Tokenizer sugerido en el quickstart: https://huggingface.co/distilbert-base-uncased
- Licencia MIT: https://opensource.org/licenses/MIT
- Conjunto de evaluacion GLUE: https://huggingface.co/datasets/glue
