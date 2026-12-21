# Hooshaai/bert-nexus-sst2

## Resumen

`Hooshaai/bert-nexus-sst2` es un checkpoint derivado de `google-bert/bert-base-uncased` en el que los bloques de atencion softmax cuadratica de las 12 capas del transformer se sustituyen por el mecanismo `nexus`, una atencion subcuadratica con complejidad efectiva O(N) u O(N log N) procedente de la libreria NeuralOps. Lo publica la organizacion Hooshaai (autor Mohammad Taha Majlesi) y esta orientado a clasificacion de sentimiento binaria sobre la tarea SST-2 del benchmark GLUE.

El modelo se entrena mediante el protocolo de destilacion de representaciones en cache de NeuralOps, con alineacion de subespacio oculto y posterior KL sobre logits mas entropia cruzada de tarea, ejecutado en una unica NVIDIA RTX 3090 de 24 GB durante 47,9 segundos y 180 pasos de optimizacion. El repositorio sigue una serializacion modular de solo atencion: unicamente se distribuyen los pesos de atencion y la cabeza de clasificacion en FP16 (`attention_weights.safetensors`, unos 55 MB), mientras que los pesos congelados del BERT base se reconstruyen desde `bert-base-uncased` mediante codigo remoto.

Su relevancia es experimental y de investigacion: sirve como sonda reproducible de atencion subcuadratica sobre un backbone estandar, pero su precision real en SST-2 (50,11% frente al 91,63% del profesor) indica que no es un modelo listo para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer BERT-base con atencion `nexus` subcuadratica en las 12 capas (sustituye MHA cuadratica) |
| Parametros totales | 110 M (backbone BERT-base); el repo solo almacena los parametros de atencion y cabeza de clasificacion (~55 MB en FP16) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (heredada de BERT-base, sin dato explicito en la model card) |
| Tipos de cuantizacion | No disponible; pesos distribuidos en FP16 |
| Idiomas soportados | Ingles (`en`) |
| Licencia | MIT |
| Formato de pesos | `safetensors` (`attention_weights.safetensors`, FP16, serializacion modular de solo atencion) |

## Arquitectura y entrenamiento

El modelo parte de `bert-base-uncased` (12 capas, 110 M de parametros) y reemplaza en todas las capas la atencion multi-cabeza softmax de coste O(N^2) por el mecanismo `nexus`, con escalado subcuadratico O(N) u O(N log N). Los pesos base permanecen congelados y se inicializan en tiempo de carga desde el checkpoint original de BERT; el shim de codigo remoto (`modeling_neuralops_bert.py`) aplica encima los parametros de atencion destilados y la cabeza de clasificacion.

El entrenamiento sigue el protocolo NeuralOps Cached Representation Distillation: primero una etapa de alineacion de subespacio de estados ocultos y despues una etapa de destilacion con divergencia KL sobre logits combinada con entropia cruzada de la tarea. Se ejecuto en una RTX 3090 (Ampere, Tensor Cores activos) con 180 pasos de optimizacion, 47,9 segundos de duracion, throughput efectivo de 30 798,1 tokens/s y un pico de VRAM de 23 021 MB, sin asignacion de VRAM para el profesor gracias al cacheado offline de representaciones. La evaluacion se realizo sobre el split de validacion de SST-2 (872 muestras binarias).

## Capacidades

- Clasificacion de sentimiento binaria (positivo/negativo) en ingles sobre textos cortos tipo resena.
- Inferencia con `AutoModelForSequenceClassification` de Transformers usando `trust_remote_code=True`, y carga alternativa mediante la API `neuralops.hub.bert_zoo.load_pretrained_bert` o `load_surgeried_model`.
- Serializacion modular de pesos: reconstruccion automatica del backbone congelado desde `bert-base-uncased` y aplicacion de los adaptadores de atencion destilados.
- No dispone de generacion de texto, tool calling, capacidades de agente, vision, audio ni modo de razonamiento.
- Soporte multilingue limitado al ingles.

## Casos de uso

- Sonda de investigacion sobre atencion subcuadratica: permite medir el impacto de sustituir MHA por `nexus` en un backbone BERT estandar con un protocolo de destilacion reproducible y un coste de computo bajo (menos de un minuto en una RTX 3090).
- Reproduccion de experimentos de destilacion: el protocolo de cacheado offline de representaciones sirve como referencia para validar pipelines de knowledge distillation sin VRAM dedicada al profesor.
- Pruebas de integracion de la libreria NeuralOps: util para verificar el flujo de carga modular (`attention_weights.safetensors` mas backbone congelado) y el shim de codigo remoto en entornos de desarrollo.
- Prototipado de clasificadores de texto ligeros: el footprint de 55 MB en FP16 facilita desplegar variantes experimentales en entornos con almacenamiento y ancho de banda reducidos.
- Analisis de calibracion y colapso de modelos destilados: con una precision cercana al azar (50,11% en una tarea binaria), sirve como caso de estudio de fallos de convergencia en destilacion subcuadratica.
- Evaluacion comparativa de mecanismos de atencion: base para benchmarks internos que comparen `nexus` frente a atencion cuadratica en tareas GLUE.

## Benchmarks y rendimiento

Evaluacion sobre el split de validacion de GLUE SST-2 (872 muestras de clasificacion binaria):

| Metrica | Profesor (`bert-base-uncased`) | Estudiante pre-KD (`nexus`) | Modelo destilado post-KD | Delta |
|---|---|---|---|---|
| Precision SST-2 | 91,63% | 48,97% | 50,11% | +1,15% |
| Entropia cruzada de validacion | 0,2428 | Sin calibrar | 0,6985 | Convergido |

Telemetria de entrenamiento: 180 pasos, 47,9 s, 30 798,1 tokens/s, pico de 23 021 MB de VRAM en una RTX 3090.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el backbone BERT-base en FP16 requiere aproximadamente 220 MB de pesos mas overhead de activaciones, y el adaptador de atencion anade unos 55 MB.
- GPU recomendadas: cualquier GPU con al menos 1-2 GB de VRAM es suficiente para inferencia; el entrenamiento documentado se realizo en una NVIDIA RTX 3090 de 24 GB.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU consumer moderna (por ejemplo RTX 3060, RTX 4090) e incluso en CPU para lotes pequenos.
- Opciones de despliegue: Transformers con `trust_remote_code=True`; API de NeuralOps (`load_pretrained_bert`, `load_surgeried_model`). No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no se publican cifras de inferencia; solo el throughput de entrenamiento (30 798,1 tokens/s en RTX 3090).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | SST-2 (val) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `Hooshaai/bert-nexus-sst2` | 110 M (backbone) + adaptador de ~55 MB | No disponible | 50,11% | MIT | Hugging Face, requiere `trust_remote_code` |
| `google-bert/bert-base-uncased` (profesor) | 110 M | 512 tokens | 91,63% (segun la model card) | Apache 2.0 | Hugging Face, Transformers estandar |
| `textattack/bert-base-uncased-SST-2` | 110 M | 512 tokens | No disponible en la informacion proporcionada | Apache 2.0 | Hugging Face, Transformers estandar |
| `distilbert-base-uncased-finetuned-sst-2-english` | 66 M | 512 tokens | No disponible en la informacion proporcionada | Apache 2.0 | Hugging Face, Transformers estandar |

El modelo destilado con `nexus` queda muy por debajo del profesor en precision, por lo que no es competitivo como clasificador de sentimiento frente a alternativas BERT o DistilBERT ajustadas en SST-2.

## Limitaciones y advertencias

- Precision de 50,11% en una tarea binaria: practicamente equivalente a una prediccion aleatoria; no debe usarse en produccion para analisis de sentimiento.
- El propio autor etiqueta el resultado como "Subquadratic Probe", lo que confirma su caracter experimental.
- Requiere `trust_remote_code=True` y la libreria `neuralops`, ademas de descargar `bert-base-uncased` para reconstruir el backbone; no es un checkpoint autocontenido.
- Solo soporta ingles y clasificacion binaria de sentimiento; no hay generacion ni otras tareas.
- Riesgo de alucinacion no aplica directamente al ser un clasificador, pero si existe riesgo de predicciones mal calibradas (entropia cruzada de validacion de 0,6985).
- La licencia MIT permite uso comercial, pero el estado del modelo desaconseja cualquier despliegue real.
- El repositorio registra 51 descargas y 0 likes, sin evidencia de validacion externa por la comunidad.
- Los ejemplos de la model card referencian la organizacion `tahamajs` en lugar de `Hooshaai`, lo que puede causar confusion al cargar el modelo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Hooshaai/bert-nexus-sst2
- Organizacion Hoosha AI: https://huggingface.co/Hooshaai
- GitHub de Hoosha AI: https://github.com/Hooshaai
- Blog de investigacion: https://hooshaai.substack.com/
- Libreria NeuralOps: https://github.com/tahamajs/NeuralOps
- Modelo base: https://huggingface.co/bert-base-uncased
- Licencia MIT: https://github.com/tahamajs/NeuralOps/blob/main/LICENSE
