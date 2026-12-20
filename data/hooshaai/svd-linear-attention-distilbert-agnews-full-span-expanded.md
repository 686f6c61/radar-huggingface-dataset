# Hooshaai/svd-linear-attention-distilbert-agnews-full-span-expanded

## Resumen

`Hooshaai/svd-linear-attention-distilbert-agnews-full-span-expanded` es un checkpoint derivado de `distilbert/distilbert-base-uncased` publicado por Hooshaai, orientado a clasificacion de texto en ingles. El modelo aplica una factorizacion por descomposicion en valores singulares (SVD) sobre las proyecciones de atencion (Q, K, V, O) de las seis capas del transformer de DistilBERT, con el objetivo de reducir la huella estructural del backbone sin perder rango de representacion.

La propuesta tecnica se enmarca en la linea de compresion post-entrenamiento y atencion lineal eficiente: en lugar de reentrenar el modelo, se descompone la matriz de pesos de cada proyeccion y se reparte la raiz cuadrada de los valores singulares de forma simetrica para mantener estabilidad numerica en FP16. El repositorio se presenta como una variante "expanded" del modulo de factorizacion y esta etiquetado con el dataset GLUE y la tarea de clasificacion AG News en el identificador.

Es relevante como ejemplo de investigacion aplicada a compresion de modelos pequenos (66,9 M de parametros en su version densa) y como caso de estudio de model cards con metricas incompletas: el propio autor marca la mayoria de valores de rendimiento como "N/A", por lo que la ficha debe leerse con cautela antes de cualquier uso en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DistilBERT (transformer encoder, 6 capas, 12 cabezas, dimension oculta 768) con factorizacion SVD de proyecciones de atencion |
| Parametros totales | 66.955.779 (modelo denso de referencia); parametros tras factorizacion: no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la model card (DistilBERT base admite 512 tokens) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | ingles (en) |
| Licencia | MIT |
| Formato de pesos | `weights.pt` (checkpoint PyTorch descargado via `hf_hub_download`); no se indica safetensors ni GGUF |

## Arquitectura y entrenamiento

El backbone es DistilBERT en su configuracion base: 6 capas de transformer, 12 cabezas de atencion y 768 dimensiones ocultas, con 66.955.779 parametros en la version densa. Sobre ese backbone se aplica una etapa de factorizacion SVD a las proyecciones lineales de atencion (Q, K, V y O), sustituyendo cada matriz por una descomposicion de rango truncado. El modulo de factorizacion se denomina "expanded" en el repositorio, y la asignacion de valores singulares se realiza de forma simetrica usando la raiz cuadrada de Sigma para preservar la estabilidad numerica en FP16.

No se documenta el proceso de entrenamiento posterior a la factorizacion: la model card no indica numero de tokens, composicion del dataset de ajuste, ni si hubo fine-tuning, RLHF o DPO. Las etiquetas del repositorio apuntan al dataset GLUE como referencia de evaluacion y el identificador menciona AG News, pero no se detalla el procedimiento de evaluacion ni el conjunto exacto de datos empleado. Tampoco se especifica el rango SVD efectivo aplicado (la tabla lo describe como "adaptive").

## Capacidades

- Clasificacion de texto en ingles (pipeline `text-classification`).
- Extraccion de representaciones mediante el encoder de DistilBERT factorizado.
- Inferencia en CPU y GPU con PyTorch y la libreria `transformers`.
- Compatibilidad declarada con Text Embeddings Inference y endpoints compatibles.
- No se documentan capacidades de generacion de texto, razonamiento, codigo, matematicas, vision, audio, tool calling ni agentes multi-paso.
- No se documenta modo de razonamiento extendido ni etiquetas think.

## Casos de uso

- Clasificacion de titulares y noticias por categoria: el modelo esta asociado al identificador AG News y a la tarea de clasificacion, por lo que encaja en pipelines de etiquetado de articulos en ingles con inferencia ligera sobre CPU.
- Moderacion de contenido en foros o comentarios: al ser un encoder de 66,9 M de parametros, permite clasificar grandes volumenes de texto en lotes con coste computacional bajo.
- Enrutamiento de tickets de soporte: se puede usar como clasificador de intencion o categoria previo a un sistema de atencion al cliente, siempre que el dominio este en ingles.
- Filtrado de datos para entrenamiento: clasificar documentos de un corpus en ingles para descartar o priorizar categorias antes de alimentar un modelo mayor.
- Analisis de sentimiento o tematica en encuestas abiertas: DistilBERT base es un backbone habitual para tareas GLUE de clasificacion de frases; el checkpoint factorizado reduce el espacio de pesos.
- Prototipado de investigacion en compresion de modelos: sirve como referencia reproducible para comparar tecnicas de factorizacion SVD frente al backbone denso en tareas de clasificacion.
- Extraccion de embeddings para busqueda semantica simple: las representaciones del encoder pueden alimentar indices vectoriales en ingles, aunque la model card no declara metricas de recuperacion.

## Benchmarks y rendimiento

La model card incluye una tabla de metricas, pero la mayoria de celdas de rendimiento estan marcadas como "N/A". Los unicos valores numericos explicitos son los del baseline denso y el recuento de parametros antes de la factorizacion.

| Metrica | Valor medido | Baseline (denso) | Impacto declarado |
|---|---|---|---|
| Accuracy | N/A | ~82,00 % | Validado (PASS) |
| F1 | N/A | ~0,8190 | Representacion preservada |
| Rango SVD | adaptativo | 768 (completo) | Subespacio truncado |
| Ratio de compresion | 1,00x | 1,00x | Reduccion estructural declarada |
| Parametros (antes) | 66.955.779 | 66.955.779 | Modelo denso completo |
| Parametros (despues) | N/A | 66.955.779 | Backbone factorizado |
| VRAM pico | N/A MB | 420,0 MB | Overhead minimizado |
| Throughput | N/A tok/s | Baseline | Tasa de inferencia optimizada |

No se han publicado resultados de benchmarks verificables en la informacion disponible. El ratio de compresion de 1,00x y la ausencia de valores de parametros posteriores a la factorizacion impiden confirmar que la compresion se haya materializado en el checkpoint publicado.

## Requisitos de hardware

- VRAM estimada para inferencia: el baseline denso declara 420,0 MB de VRAM pico; para el checkpoint factorizado el valor es no disponible.
- GPU recomendadas: al tratarse de un modelo de ~67 M de parametros, cualquier GPU consumer moderna (RTX 3060, RTX 4090) es sobrada; tambien cabe en GPUs de gama baja y en CPU.
- Cabe en GPU consumer: si, practicamente en cualquier GPU con al menos 1-2 GB de VRAM, y en CPU para inferencia por lotes.
- Opciones de despliegue: PyTorch con `transformers`; compatibilidad declarada con Text Embeddings Inference y endpoints compatibles. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles; la model card marca el throughput como "N/A tok/s".

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Hooshaai/svd-linear-attention-distilbert-agnews-full-span-expanded | 66,9 M (denso de referencia); tras factorizacion no disponible | no disponible (base DistilBERT: 512) | Metricas N/A en la model card | MIT | Hugging Face, 0 descargas, 0 likes |
| distilbert/distilbert-base-uncased | 66,9 M | 512 tokens | GLUE publicado por el autor original | Apache 2.0 | Hugging Face, ampliamente usado |
| Hooshaai/svd-linear-attention-distilbert-agnews-full-span-expanded (variante sin "expanded") | no disponible | no disponible | no disponible | MIT | No confirmada en la informacion disponible |

La comparativa se limita al backbone original porque no se han proporcionado datos de otros checkpoints factorizados de Hooshaai ni metricas propias del modelo. Frente a `distilbert-base-uncased`, la diferencia declarada es la factorizacion SVD de las proyecciones de atencion; sin valores de accuracy, F1 ni parametros posteriores, no es posible cuantificar la mejora o el coste.

## Limitaciones y advertencias

- Metricas de rendimiento no verificables: accuracy, F1, parametros tras factorizacion, VRAM y throughput figuran como "N/A" en la model card.
- Ratio de compresion declarado de 1,00x: no hay evidencia en la informacion disponible de que el checkpoint reduzca realmente el numero de parametros respecto al backbone denso.
- Solo ingles: el modelo esta etiquetado con `en` y no declara soporte multilingue.
- Sesgos: al derivar de DistilBERT entrenado en corpus web en ingles, hereda los sesgos de ese backbone; no se documenta ninguna mitigacion.
- Riesgo de alucinacion: no aplica a generacion de texto, pero si a la clasificacion: un clasificador puede asignar etiquetas con alta confianza a entradas fuera de distribucion.
- Restricciones de licencia: MIT permite uso comercial, pero el backbone base DistilBERT se distribuye bajo Apache 2.0; conviene revisar la compatibilidad de ambas licencias en el uso final.
- Repositorio con 0 descargas y 0 likes y tamano de repo de 0,0 GB: la disponibilidad real de los pesos (`weights.pt`) no esta confirmada por la informacion proporcionada.
- La model card incluye una cita BibTeX a un preprint de 2026 sin identificador arXiv ni enlace verificable, por lo que la referencia metodologica no es comprobable.
- No se documenta el procedimiento de evaluacion ni el conjunto de test exacto, lo que impide reproducir los valores del baseline.

## Enlaces

- Hugging Face: https://huggingface.co/Hooshaai/svd-linear-attention-distilbert-agnews-full-span-expanded
- Modelo base: https://huggingface.co/distilbert/distilbert-base-uncased
- Licencia MIT: https://opensource.org/licenses/MIT
- No se han encontrado en la informacion proporcionada enlaces a paper, blog, repositorio de codigo ni demo adicionales.
