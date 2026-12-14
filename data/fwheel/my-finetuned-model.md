# fwheel/my-finetuned-model

## Resumen

`fwheel/my-finetuned-model` es un ajuste fino (fine-tuning) del modelo base Qwen2.5-0.5B, desarrollado por el usuario fwheel y publicado en Hugging Face. Se trata de un modelo de clasificacion de texto (pipeline `text-classification`) derivado de la arquitectura Qwen2, con 494.038.144 parametros y pesos en formato safetensors. El modelo fue generado automaticamente mediante la libreria `Trainer` de Transformers, lo que indica un flujo de trabajo estandar de ajuste supervisado sobre un conjunto de datos que el autor no ha documentado ("unknown dataset").

La relevancia de esta ficha es limitada pero ilustrativa: se trata de un modelo pequeno (0,5B parametros) orientado a una tarea de clasificacion concreta, con licencia Apache 2.0 y compatibilidad con `text-embeddings-inference`. Los resultados declarados en la model card muestran una precision (accuracy) de 0,7858 y un Macro F1 de 0,6465 sobre el conjunto de evaluacion, con una perdida de 1,7548. La discrepancia entre accuracy y Macro F1 sugiere un desequilibrio de clases en el dataset de evaluacion.

El modelo no cuenta con descargas ni documentacion sustancial: la model card contiene secciones vacias ("More information needed") en descripcion, usos previstos y datos de entrenamiento. Por tanto, esta ficha se limita a los datos verificables disponibles y marca explicitamente como "no disponible" todo aquello que el autor no ha especificado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2) |
| Parametros totales | 494.038.144 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (heredada de Qwen2.5-0.5B, no confirmada por el autor) |
| Tipos de cuantizacion | no disponible (pesos en safetensors sin cuantizar en el repo) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Pipeline | text-classification |
| Modelo base | Qwen/Qwen2.5-0.5B |
| Tamano del repo | 2,0 GB |
| Libreria | transformers |
| Compatibilidad | text-embeddings-inference, endpoints_compatible |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura Qwen2 del modelo base Qwen2.5-0.5B, un transformer decoder-only de 0,5B parametros. Sobre esta base se aplico un ajuste fino supervisado para una tarea de clasificacion de texto, anadiendo presumiblemente una cabeza de clasificacion sobre las representaciones del modelo. El autor no especifica la composicion del dataset de entrenamiento, el numero de tokens ni si se aplicaron tecnicas de RLHF o DPO; la model card indica "unknown dataset".

Los hiperparametros de entrenamiento si estan documentados: learning rate de 2e-05, batch size de entrenamiento de 16 (32 con acumulacion de gradientes de 2 pasos), batch size de evaluacion de 32, 3 epocas, optimizador AdamW fused con betas (0,9; 0,999) y epsilon 1e-08, scheduler lineal con warmup del 10%, semilla 42 y precision mixta nativa (AMP). El entrenamiento se realizo con Transformers 5.20.2, PyTorch 2.11.0+cu130, Datasets 4.8.5 y Tokenizers 0.23.3. Las curvas de validacion muestran una perdida que baja de 1,5040 en la epoca 1 a 1,4291 en la epoca 2 y sube a 1,7905 en la epoca 3, lo que sugiere un posible sobreajuste en la ultima epoca; la accuracy, sin embargo, sigue subiendo ligeramente (0,74 -> 0,7715 -> 0,7755) y el Macro F1 tambien (0,6062 -> 0,6241 -> 0,6424).

## Capacidades

- Clasificacion de texto: tarea principal para la que fue ajustado el modelo, segun el pipeline declarado.
- Generacion de texto: capacidad heredada del modelo base Qwen2.5-0.5B, aunque no es el uso previsto del ajuste fino.
- Razonamiento basico y comprension lectora: limitados por el tamano de 0,5B parametros del modelo base.
- Tool calling / function calling: no documentado por el autor; el modelo base Qwen2.5 lo soporta, pero el ajuste fino puede haber degradado esta capacidad.
- Soporte de agentes y razonamiento multi-paso: no documentado; improbable en un modelo de este tamano ajustado para clasificacion.
- Capacidades multilingues: no disponibles (el autor no especifica idiomas; el modelo base Qwen2.5 soporta multiples idiomas, pero no se confirma para este ajuste).
- Capacidades especiales (thinking mode, vision, audio): no disponibles.

## Casos de uso

- Clasificacion de tickets de soporte: el modelo puede asignar categorias a mensajes de entrada en un pipeline de atencion al cliente, aprovechando su ajuste especifico para clasificacion y su bajo coste de inferencia (0,5B parametros).
- Moderacion de contenido: uso como clasificador binario o multiclase para filtrar texto en foros o comentarios, con la ventaja de que el modelo cabe en GPU de consumo.
- Etiquetado de documentos: clasificacion de documentos por tematica o tipo en flujos de gestion documental, donde la latencia baja del modelo permite procesar lotes grandes.
- Analisis de sentimiento: clasificacion de resenas o menciones en redes sociales, adecuado por el tamano reducido y la posibilidad de desplegarlo en CPU o GPU modestas.
- Clasificacion de intenciones en chatbots: integracion como modulo previo de enrutamiento en un sistema conversacional, determinando la intencion del usuario antes de derivar a un modelo mayor.
- Filtrado previo en pipelines RAG: clasificacion de consultas para decidir si requieren recuperacion de documentos, actuando como clasificador ligero antes de invocar un modelo de generacion mas costoso.
- Experimentacion academica: uso como punto de partida para estudiar el efecto del ajuste fino en modelos pequenos, dado que los hiperparametros y curvas de entrenamiento estan documentados.

## Benchmarks y rendimiento

Los unicos datos disponibles son los resultados de evaluacion declarados por el autor en la model card. No se han publicado resultados en benchmarks estandar (MMLU, HumanEval, GSM8K, etc.).

| Metrica | Epoca 1 | Epoca 2 | Epoca 3 | Evaluacion final |
|---|---|---|---|---|
| Validation loss | 1,5040 | 1,4291 | 1,7905 | 1,7548 |
| Accuracy | 0,74 | 0,7715 | 0,7755 | 0,7858 |
| Macro F1 | 0,6062 | 0,6241 | 0,6424 | 0,6465 |

No se dispone de comparacion con modelos similares en la informacion proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1 GB en FP16 (494M parametros x 2 bytes), alrededor de 0,5 GB en cuantizacion de 8 bits y 0,25 GB en 4 bits.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; RTX 3060, RTX 4060, RTX 4090, A100 o H100 son mas que suficientes. Tambien puede ejecutarse en CPU para lotes pequenos.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU moderna e incluso en iGPU con suficiente memoria compartida.
- Opciones de despliegue: transformers con pipeline de `text-classification`, text-embeddings-inference (declarado compatible), vLLM, TGI, llama.cpp u Ollama (previa conversion a GGUF), y endpoints de Hugging Face (tag `endpoints_compatible`).
- Latencia y throughput estimados: no disponibles en la informacion proporcionada; por el tamano del modelo, se espera latencia de milisegundos por lote en GPU moderna, pero no hay datos confirmados.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| fwheel/my-finetuned-model | 494M | no disponible | Clasificacion de texto | Apache 2.0 | Hugging Face |
| Qwen/Qwen2.5-0.5B | 494M | 32.768 tokens (segun documentacion del modelo base) | Generacion de texto | Apache 2.0 | Hugging Face |
| DistilBERT base | 66M | 512 tokens | Clasificacion / NLU | Apache 2.0 | Hugging Face |

La comparacion con DistilBERT es orientativa por categoria (clasificacion de texto de bajo coste); no se dispone de datos de rendimiento comparables entre ambos en la informacion proporcionada. El modelo base Qwen2.5-0.5B se incluye como referencia directa del linaje, aunque su tarea prevista es generacion, no clasificacion. No se dispone de datos de benchmarks que permitan una comparacion cuantitativa fiable.

## Limitaciones y advertencias

- Dataset de entrenamiento desconocido: el autor no documenta la composicion, el dominio ni el equilibrio de clases del conjunto de datos, lo que impide evaluar sesgos y generalizacion.
- Brecha entre accuracy y Macro F1 (0,7858 frente a 0,6465): indica un rendimiento desigual entre clases, probablemente por desequilibrio en el dataset; el modelo puede fallar sistematicamente en clases minoritarias.
- Posible sobreajuste: la perdida de validacion sube en la epoca 3 (1,7905) respecto a la epoca 2 (1,4291), aunque la accuracy sigue mejorando ligeramente; conviene validar en un conjunto independiente.
- Riesgo de alucinacion: aunque la tarea es clasificacion, si se usa para generacion (capacidad heredada del modelo base) el riesgo de alucinacion es alto por el reducido tamano del modelo.
- Limitaciones de contexto e idioma: no documentadas por el autor; no se debe asumir el contexto de 32.768 tokens del modelo base sin verificacion.
- Licencia Apache 2.0: permite uso comercial, pero el autor no ofrece garantias sobre el rendimiento en dominios no documentados.
- Documentacion incompleta: la model card contiene secciones vacias ("More information needed") en descripcion, usos previstos y datos de entrenamiento, lo que dificulta la reproducibilidad.
- Sin descargas ni validacion comunitaria: 0 descargas y 1 like en el momento de la consulta; no hay evidencia de uso en produccion ni evaluaciones independientes.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/fwheel/my-finetuned-model
- Modelo base Qwen2.5-0.5B: https://huggingface.co/Qwen/Qwen2.5-0.5B
- Documentacion de Transformers (Trainer): https://huggingface.co/docs/transformers/main_classes/trainer
- Documentacion de text-embeddings-inference: https://huggingface.co/docs/text-embeddings-inference
