# Hooshaai/bert-minimal-svd-sst2

## Resumen

`Hooshaai/bert-minimal-svd-sst2` es un checkpoint de clasificacion de secuencias derivado de `google-bert/bert-base-uncased` (110 M de parametros) en el que los bloques de atencion softmax cuadratica de las 12 capas del transformer han sido sustituidos por el mecanismo `minimal_svd` de la libreria NeuralOps, de complejidad subcuadratica (O(N) u O(N log N) segun el autor). El modelo se ha ajustado y destilado sobre la tarea SST-2 del benchmark GLUE (clasificacion binaria de sentimiento en ingles) mediante el protocolo "Cached Representation Distillation" de NeuralOps, que evita reservar VRAM para el modelo profesor mediante cacheado offline de representaciones.

La relevancia practica del checkpoint reside en su serializacion modular: el repositorio no incluye los pesos completos de BERT-Base, sino unicamente los pesos de atencion destilados y la cabeza de clasificacion en FP16 (`attention_weights.safetensors`, aproximadamente 55 MB), que se reconstruyen sobre la base congelada de `bert-base-uncased` mediante codigo remoto (`trust_remote_code=True`). Segun la model card, el modelo alcanza un 90,02 % de accuracy en la particion de validacion de SST-2 (872 muestras), frente al 91,63 % del profesor BERT-Base y al 51,38 % del estudiante antes de la destilacion.

El entrenamiento se ejecuto en una NVIDIA GeForce RTX 3090 de 24 GB durante 68,2 segundos y 230 pasos de optimizacion, con un throughput efectivo de 27.612,9 tokens/s y un pico de VRAM de 23.021 MB. El modelo esta publicado bajo licencia MIT y solo soporta ingles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer BERT-Base (12 capas) con atencion subcuadratica `minimal_svd` en lugar de softmax cuadratica |
| Parametros totales | 110 M (base `bert-base-uncased`); el repositorio solo almacena los pesos de atencion y la cabeza de clasificacion (~55 MB en FP16) |
| Parametros activos | No disponible (no es un modelo MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (la arquitectura base BERT-Base soporta 512 tokens) |
| Tipos de cuantizacion | No disponible; los pesos se distribuyen en FP16 (`attention_only_fp16`) |
| Idiomas soportados | Ingles (etiqueta `en`) |
| Licencia | MIT |
| Formato de pesos | `safetensors` (`attention_weights.safetensors`, FP16); requiere codigo remoto (`modeling_neuralops_bert.py`) y reconstruccion sobre `bert-base-uncased` |

## Arquitectura y entrenamiento

El modelo parte de `google-bert/bert-base-uncased`, un transformer encoder de 12 capas y 110 M de parametros, y sustituye en todas las capas el mecanismo de Multi-Head Attention estandar (complejidad O(N^2)) por el mecanismo `minimal_svd` de NeuralOps, con escalado subcuadratico O(N) u O(N log N). La serializacion es modular: el repositorio contiene unicamente los pesos de atencion entrenados y la cabeza de clasificacion en FP16 (~55 MB), y el codigo remoto inicializa los pesos congelados de la base desde `bert-base-uncased` y aplica los parametros destilados en tiempo de carga. Esta aproximacion reduce el tamano de descarga frente a los ~450 MB de BERT-Base completo.

El ajuste se realizo sobre la tarea SST-2 de GLUE con el protocolo NeuralOps Cached Representation Distillation, que consta de dos etapas: alineamiento de subespacio oculto (Stage 1) y combinacion de KL sobre logits con entropia cruzada de la tarea (Stage 2). El proceso completo requirio 230 pasos de optimizacion en una RTX 3090 (24 GB), con un pico de VRAM de 23.021 MB y una duracion de 68,2 s. No se especifican en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni el uso de RLHF o DPO; al tratarse de una tarea de clasificacion, no aplica el ajuste por preferencias.

## Capacidades

- Clasificacion binaria de sentimiento en ingles (SST-2: 0 = negativo, 1 = positivo) mediante `AutoModelForSequenceClassification`.
- Inferencia con atencion subcuadratica `minimal_svd`, pensada para reducir el coste computacional respecto a la atencion cuadratica en secuencias largas.
- Carga modular de pesos de atencion sobre la base congelada de `bert-base-uncased` mediante codigo remoto.
- API de carga de alto nivel a traves de `neuralops.hub.bert_zoo.load_pretrained_bert` y `neuralops.hub.load_surgeried_model`.
- No se documentan capacidades de generacion de texto, razonamiento, codigo, matematicas, vision, tool calling, agentes, modo thinking ni multilingueismo.

## Casos de uso

- Analisis de sentimiento en resenas de producto o comentarios de usuarios en ingles: el modelo devuelve una etiqueta binaria (positivo/negativo) por secuencia y puede integrarse en pipelines de procesamiento por lotes para monitorizar la opinion sobre productos o marcas.
- Moderacion de contenido basada en polaridad: clasificar comentarios como positivos o negativos permite priorizar revisiones humanas de mensajes con sentimiento negativo en foros o secciones de comentarios.
- Enrutamiento de tickets de soporte: usar la polaridad del texto como senal auxiliar para asignar tickets a colas de atencion prioritaria o estandar en funcion del tono del cliente.
- Investigacion sobre atencion subcuadratica: el checkpoint sirve como referencia reproducible para comparar el mecanismo `minimal_svd` frente a atencion softmax estandar en una tarea GLUE concreta, con metricas de destilacion publicadas.
- Experimentos de destilacion con bajo consumo de VRAM: el protocolo de cacheado offline de representaciones permite reproducir el ajuste en una GPU consumer de 24 GB (RTX 3090) sin asignar memoria al profesor.
- Prototipado de clasificadores ligeros: al descargar solo ~55 MB de pesos de atencion y reutilizar la base congelada, el modelo es adecuado para entornos con ancho de banda o almacenamiento limitados donde se quiera evaluar variantes de atencion.
- Analisis de opiniones en redes sociales o encuestas: clasificacion de respuestas abiertas en ingles para obtener una senal agregada de sentimiento en estudios de mercado o investigacion social.

## Benchmarks y rendimiento

Evaluacion publicada en la particion de validacion de GLUE SST-2 (872 muestras de clasificacion binaria):

| Metrica | Profesor (`bert-base-uncased`) | Estudiante pre-KD (`minimal_svd`) | Modelo destilado post-KD | Delta |
|---|---|---|---|---|
| Accuracy GLUE SST-2 | 91,63 % | 51,38 % | 90,02 % | +38,65 % |
| Entropia cruzada de validacion | 0,2428 | No calibrada | 0,3128 | Convergida |

Telemetria de entrenamiento (Sharif HPC Cluster, RTX 3090 24 GB):

| Parametro | Valor |
|---|---|
| Duracion del entrenamiento | 68,2 s |
| Pasos de optimizacion | 230 |
| Throughput efectivo | 27.612,9 tokens/s |
| Pico de VRAM | 23.021 MB |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no se proporciona una cifra especifica; al reconstruirse sobre `bert-base-uncased` (110 M de parametros), la inferencia en FP16 requiere del orden de unos pocos cientos de MB de VRAM, aunque este dato no esta confirmado en la informacion disponible.
- GPU recomendadas: el entrenamiento se ejecuto en una NVIDIA GeForce RTX 3090 (24 GB); para inferencia no se especifican GPU concretas.
- Cabe en GPU consumer: si, la RTX 3090 se uso para el ajuste completo; para inferencia, cualquier GPU consumer con suficiente VRAM para BERT-Base en FP16 deberia ser suficiente, aunque no se documenta explicitamente.
- Opciones de despliegue: `transformers` con `AutoModelForSequenceClassification` y `trust_remote_code=True`; API de NeuralOps (`neuralops.hub.bert_zoo.load_pretrained_bert`, `neuralops.hub.load_surgeried_model`). No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: durante el entrenamiento se registraron 27.612,9 tokens/s en una RTX 3090; no se publican cifras de latencia o throughput en inferencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | SST-2 Accuracy | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `Hooshaai/bert-minimal-svd-sst2` | 110 M (base) + ~55 MB de pesos de atencion | No disponible (base BERT: 512) | 90,02 % | MIT | Hugging Face (53 descargas, 1 like) |
| `google-bert/bert-base-uncased` (profesor) | 110 M | 512 | 91,63 % (segun la model card) | Apache 2.0 | Hugging Face |
| Otros modelos BERT ajustados en SST-2 | No disponible | No disponible | No disponible | No disponible | No disponible |

La informacion disponible solo permite comparar con el profesor `bert-base-uncased`; no se proporcionan datos de otros modelos comparables de la misma categoria.

## Limitaciones y advertencias

- Solo soporta ingles (`en`); no hay capacidades multilingues documentadas.
- Tarea unica: clasificacion binaria de sentimiento (SST-2); no es un modelo generativo ni de proposito general.
- Riesgo de alucinacion no aplicable en sentido estricto al ser un clasificador, pero si existe riesgo de clasificaciones erroneas en dominios distintos al de entrenamiento (resenas de cine).
- La longitud de contexto no se especifica en la informacion disponible; la base BERT-Base esta limitada a 512 tokens.
- Requiere `trust_remote_code=True` y la ejecucion de codigo remoto (`modeling_neuralops_bert.py`), lo que implica revisar el codigo antes de usarlo en produccion.
- Dependencia de la base congelada `bert-base-uncased`: los pesos de atencion no son autonomos y necesitan descargar la base para reconstruir el modelo.
- El accuracy del estudiante pre-KD es muy bajo (51,38 %), lo que indica que la destilacion es imprescindible para obtener un rendimiento utilizable.
- El delta de accuracy respecto al profesor es de -1,61 puntos porcentuales; el modelo destilado no iguala al profesor.
- La model card contiene referencias a organizaciones y rutas (`tahamajs`, `Hooshaai`) que no coinciden entre si; conviene verificar la procedencia de los pesos antes de un uso en produccion.
- Licencia MIT: permite uso comercial, pero al derivar de `bert-base-uncased` (Apache 2.0) conviene revisar las obligaciones de atribucion de la base.
- El repositorio tiene un tamano de 0.0 GB segun la ficha de Hugging Face, lo que puede indicar que los pesos no estan realmente alojados o que la medicion no los contabiliza; verificar la disponibilidad de `attention_weights.safetensors` antes de depender del modelo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Hooshaai/bert-minimal-svd-sst2
- Modelo base: https://huggingface.co/bert-base-uncased
- Repositorio NeuralOps: https://github.com/tahamajs/NeuralOps
- Licencia NeuralOps: https://github.com/tahamajs/NeuralOps/blob/main/LICENSE
- Organizacion Hoosha AI en Hugging Face: https://huggingface.co/Hooshaai
- GitHub de Hoosha AI: https://github.com/Hooshaai
- Blog de investigacion: https://hooshaai.substack.com/
- Dataset de resultados de benchmarks: https://huggingface.co/Hooshaai/neuralops-results
