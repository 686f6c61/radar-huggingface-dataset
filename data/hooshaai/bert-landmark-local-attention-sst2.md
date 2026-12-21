# Hooshaai/bert-landmark-local-attention-sst2

## Resumen

`Hooshaai/bert-landmark-local-attention-sst2` es un checkpoint derivado de `bert-base-uncased` (110 millones de parametros) en el que los bloques de atencion softmax cuadratica de las 12 capas del transformer se han sustituido por el mecanismo `landmark_local_attention`, una atencion subcuadratica de complejidad efectiva O(N) u O(N log N) procedente de la libreria NeuralOps. El modelo esta especializado en clasificacion binaria de sentimiento sobre la tarea SST-2 del benchmark GLUE y se distribuye como un adaptador modular de solo atencion en FP16 (~55 MB) que se reconstruye sobre los pesos congelados de BERT-Base en tiempo de carga.

El entrenamiento se realizo mediante un protocolo de destilacion de representaciones en cache (NeuralOps Cached Representation Distillation), sin asignar VRAM al modelo profesor, y se ejecuto fisicamente en una NVIDIA GeForce RTX 3090 de 24 GB durante 53,3 segundos y 94 pasos de optimizacion. El resultado reportado es una precision del 82,45 % en la particion de validacion de SST-2 (872 muestras), frente al 50,92 % del estudiante antes de la destilacion y el 91,63 % del profesor original.

Su relevancia radica en que demuestra un flujo de trabajo de sustitucion modular de atencion y destilacion de bajo coste computacional sobre un backbone estandar, util para investigar mecanismos de atencion eficientes sin reentrenar el modelo completo desde cero. No obstante, la precision final queda casi 9 puntos por debajo del profesor y el repositorio tiene un uso muy reducido (45 descargas, 0 likes) y un tamano reportado de 0,0 GB, lo que exige cautela antes de considerarlo en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer BERT-Base con atencion `landmark_local_attention` subcuadratica en las 12 capas |
| Parametros totales | 110 millones (backbone BERT-Base); el checkpoint distribuido contiene solo pesos de atencion y cabeza de clasificacion |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (el modelo base BERT-Base soporta 512 tokens, pero la model card no lo especifica para este checkpoint) |
| Tipos de cuantizacion | No disponible (los pesos se serializan en FP16) |
| Idiomas soportados | Ingles (en) |
| Licencia | MIT |
| Formato de pesos | `attention_weights.safetensors` en FP16 (~55 MB), con codigo remoto `modeling_neuralops_bert.py` |
| Libreria | neuralops (con soporte via `trust_remote_code=True` en Transformers) |
| Pipeline | text-classification |
| Modelo base | google-bert/bert-base-uncased |
| Dataset de evaluacion | GLUE SST-2 (872 muestras de validacion) |
| Tamano del repositorio | 0,0 GB (reportado por Hugging Face) |

## Arquitectura y entrenamiento

El modelo parte de `bert-base-uncased`, un transformer encoder de 12 capas y 110 millones de parametros, y reemplaza en todas las capas el mecanismo de multi-head attention con softmax cuadratica O(N^2) por `landmark_local_attention`, una atencion de tipo landmark con complejidad efectiva O(N) u O(N log N). Los pesos del backbone permanecen congelados y se inicializan desde el repositorio original de BERT-Base en el momento de la carga; el checkpoint solo almacena los parametros de atencion destilados y la cabeza de clasificacion en `attention_weights.safetensors` (FP16, ~55 MB), aplicados mediante el modulo remoto `modeling_neuralops_bert.py`.

El entrenamiento sigue el protocolo NeuralOps Cached Representation Distillation, que cachea las representaciones del profesor de forma offline para evitar asignar VRAM al modelo docente. Se ejecuto en dos etapas: alineacion de subespacio oculto en la etapa 1 y combinacion de KL sobre logits con entropia cruzada de la tarea en la etapa 2, con un total de 94 pasos de optimizacion. La ejecucion fisica se realizo en una RTX 3090 de 24 GB (arquitectura Ampere), con una duracion de 53,3 segundos, un throughput efectivo de 14.435,6 tokens por segundo y un pico de VRAM de 14.749 MB. No se detalla la composicion del dataset de destilacion ni si se aplicaron tecnicas de RLHF o DPO, que en un modelo de clasificacion de sentimiento no serian el enfoque habitual.

## Capacidades

- Clasificacion binaria de sentimiento en ingles (etiquetas 0 = negativo, 1 = positivo) sobre la tarea SST-2.
- Inferencia de secuencia completa mediante `AutoModelForSequenceClassification` con `trust_remote_code=True`, o mediante la API de carga modular de NeuralOps (`load_pretrained_bert` y `load_surgeried_model`).
- Atencion subcuadratica con coste efectivo O(N) u O(N log N), orientada a reducir el coste computacional frente a la atencion cuadratica clasica.
- Serializacion modular de solo atencion que permite reconstruir el modelo sobre los pesos congelados de BERT-Base sin duplicar el backbone.
- No soporta generacion de texto, tool calling, function calling, agentes, razonamiento multi-paso, vision, audio ni modo de pensamiento: es exclusivamente un clasificador de secuencias.

## Casos de uso

- Analisis de sentimiento de resenas de producto en ingles: el modelo clasifica cada resena como positiva o negativa con una precision reportada del 82,45 % en SST-2, adecuado para pipelines de monitorizacion de opinion donde no se requiere la maxima precision del profesor original.
- Filtrado de comentarios en plataformas comunitarias: permite etiquetar grandes volumenes de texto en ingles con un coste de atencion subcuadratico, util para moderacion preliminar o priorizacion de casos.
- Investigacion en atencion eficiente: sirve como referencia reproducible para comparar `landmark_local_attention` frente a atencion softmax estandar en tareas de clasificacion GLUE, con un checkpoint de solo 55 MB facil de integrar en experimentos.
- Destilacion y ajuste fino de bajo coste: el protocolo de destilacion con representaciones en cache permite reproducir el flujo en una unica GPU de 24 GB, util como plantilla para adaptar otros mecanismos de atencion a backbones BERT.
- Clasificacion de sentimiento en pipelines de CI o entornos con recursos limitados: al cargar solo los pesos de atencion y la cabeza sobre BERT-Base congelado, el checkpoint ocupa ~55 MB en disco y se puede desplegar en infraestructura modesta.
- Evaluacion comparativa de tecnicas de compresion: el modelo documenta la brecha entre profesor (91,63 %) y estudiante destilado (82,45 %), por lo que puede usarse como caso de estudio en articulos o informes sobre perdida de precision en atencion subcuadratica.

## Benchmarks y rendimiento

| Metrica | Profesor (`bert-base-uncased`) | Estudiante pre-KD | Modelo destilado | Delta |
|---|---|---|---|---|
| Precision GLUE SST-2 (validacion, 872 muestras) | 91,63 % | 50,92 % | 82,45 % | +31,54 % |
| Entropia cruzada de validacion | 0,2428 | Sin calibrar | 0,4403 | Convergido |

Datos de entrenamiento reportados: 94 pasos de optimizacion, 53,3 segundos de duracion, throughput efectivo de 14.435,6 tokens por segundo y pico de VRAM de 14.749 MB en una RTX 3090 de 24 GB. No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el checkpoint de atencion ocupa ~55 MB en FP16 y requiere cargar ademas el backbone BERT-Base congelado (~110 millones de parametros, aproximadamente 440 MB en FP32 o 220 MB en FP16).
- GPU recomendadas: cualquier GPU con al menos 2-4 GB de VRAM es suficiente para inferencia en FP16, dado el tamano del modelo; el entrenamiento documentado se ejecuto en una RTX 3090 de 24 GB con un pico de 14.749 MB.
- Cabe en GPU de consumo: si, en tarjetas como RTX 3060, RTX 4060, RTX 4070, RTX 4080 o RTX 4090, siempre que se disponga de suficiente memoria para el backbone BERT-Base y el lote de inferencia.
- Opciones de despliegue: Transformers con `trust_remote_code=True`, la API modular de NeuralOps (`load_pretrained_bert`, `load_surgeried_model`). No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no se reportan cifras de inferencia; el unico dato de throughput disponible es el de entrenamiento (14.435,6 tokens por segundo en una RTX 3090).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Precision SST-2 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `Hooshaai/bert-landmark-local-attention-sst2` | 110 M (backbone) + adaptador de atencion | No disponible | 82,45 % | MIT | Hugging Face, 45 descargas |
| `google-bert/bert-base-uncased` (profesor) | 110 M | 512 tokens | 91,63 % (referencia del propio autor) | Apache 2.0 | Hugging Face, ampliamente usado |
| Modelos BERT ajustados en SST-2 (familia BERT-Base) | 110 M | 512 tokens | Habitualmente en torno al 92-93 % en SST-2 | Apache 2.0 | Hugging Face |

La comparativa se limita al profesor original y a la familia BERT-Base, ya que la informacion disponible no incluye otros modelos de atencion subcuadratica comparables. El checkpoint destilado queda por debajo del profesor en precision (82,45 % frente a 91,63 %), a cambio de un mecanismo de atencion de complejidad subcuadratica y de un adaptador de solo 55 MB.

## Limitaciones y advertencias

- Precision inferior al profesor: 82,45 % frente a 91,63 % en SST-2, una brecha de aproximadamente 9 puntos que puede ser inaceptable en aplicaciones sensibles.
- Solo ingles: el modelo esta entrenado y evaluado unicamente en ingles; no hay evidencia de comportamiento multilingue.
- Tarea unica: es un clasificador binario de sentimiento especializado en SST-2; no generaliza a otras tareas de clasificacion ni a generacion.
- Requiere codigo remoto: la carga depende de `trust_remote_code=True` y de `modeling_neuralops_bert.py`, lo que implica revisar el codigo antes de ejecutarlo y anade una dependencia de la libreria NeuralOps.
- Repositorio poco validado: 45 descargas, 0 likes, tamano reportado de 0,0 GB y fechas de creacion y actualizacion en 2026; no hay evidencia de uso en produccion ni de evaluaciones independientes.
- Riesgo de sobreajuste al conjunto de evaluacion: el checkpoint se entreno y evaluo sobre SST-2; el rendimiento en dominios distintos (resenas de otros sectores, texto informal, jerga) no esta documentado.
- Sesgos: no se documentan analisis de sesgo; al heredar el backbone de `bert-base-uncased` y el corpus de SST-2, es previsible que arrastre sesgos de genero, raza y dominio del dataset original.
- Restricciones de licencia: la licencia MIT del checkpoint es permisiva, pero el backbone base `bert-base-uncased` se distribuye bajo Apache 2.0; conviene verificar la compatibilidad en uso comercial.
- Sin datos de cuantizacion ni de despliegue en servidores de inferencia estandar (vLLM, TGI, llama.cpp), lo que limita las opciones de escalado.
- La longitud de contexto efectiva con `landmark_local_attention` no esta documentada; no debe asumirse que el modelo aproveche los 512 tokens de BERT-Base sin validacion empirica.

## Enlaces

- Hugging Face: https://huggingface.co/Hooshaai/bert-landmark-local-attention-sst2
- Organizacion Hoosha AI en Hugging Face: https://huggingface.co/Hooshaai
- Repositorio NeuralOps en GitHub: https://github.com/tahamajs/NeuralOps
- Licencia NeuralOps: https://github.com/tahamajs/NeuralOps/blob/main/LICENSE
- Modelo base BERT-Base uncased: https://huggingface.co/bert-base-uncased
- GitHub de Hoosha AI (enlace truncado en la model card): https://github.com/Hooshaai
