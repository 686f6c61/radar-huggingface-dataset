# Hooshaai/bert-galerkin-attention-sst2

## Resumen

`Hooshaai/bert-galerkin-attention-sst2` es un checkpoint de clasificacion de sentimiento en ingles derivado de `google-bert/bert-base-uncased`, en el que los bloques de atencion softmax cuadraticos de las 12 capas del transformer se sustituyen por el mecanismo `galerkin_attention` de la libreria NeuralOps. El autor es Hoosha AI (Mohammad Taha Majlesi) y el modelo se publica bajo licencia MIT con la libreria `neuralops` y codigo remoto (`trust_remote_code=True`).

El objetivo del proyecto es demostrar que una atencion subcuadratica ($O(N)$ o $O(N \log N)$) puede sustituir a la atencion cuadratica estandar en BERT y recuperar rendimiento competitivo mediante destilacion de representaciones en cache, sin asignar VRAM al modelo profesor. Sobre la particion de validacion de GLUE SST-2 (872 muestras binarias) alcanza un 84,63 % de accuracy, frente al 91,63 % del profesor `bert-base-uncased` y solo el 43,58 % del estudiante sin destilar.

Es relevante ahora porque propone una via de serializacion modular: en lugar de redistribuir los 450 MB completos del BERT base congelado, el repositorio almacena unicamente los pesos de atencion y la cabeza de clasificacion en FP16 (~55 MB), y el codigo remoto reconstruye el modelo base al vuelo. El entrenamiento completo se ejecuto en una sola NVIDIA GeForce RTX 3090 de 24 GB en 50,9 segundos y 225 pasos de optimizacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder BERT-Base con atencion `galerkin_attention` subcuadratica en las 12 capas |
| Parametros totales | 110 M (base BERT-Base); el repositorio almacena solo los pesos de atencion y la cabeza de clasificacion (~55 MB en FP16) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (heredada de BERT-Base, no especificada en la model card) |
| Tipos de cuantizacion | No disponible; los pesos se publican en FP16 (`attention_only_fp16`) |
| Idiomas soportados | Ingles (`en`) |
| Licencia | MIT |
| Formato de pesos | `safetensors` (`attention_weights.safetensors`, FP16) con codigo remoto `modeling_neuralops_bert.py` |

## Arquitectura y entrenamiento

El modelo parte de `bert-base-uncased` (110 M de parametros, 12 capas, encoder bidireccional) y reemplaza en todas las capas la atencion multi-cabeza softmax de complejidad $O(N^2)$ por `galerkin_attention`, con coste efectivo $O(N)$ o $O(N \log N)$. Los pesos del BERT base permanecen congelados y se inicializan desde el checkpoint original de Hugging Face; el repositorio solo contiene los parametros de atencion entrenados y el adaptador de clasificacion.

El entrenamiento sigue el protocolo NeuralOps Cached Representation Distillation: una etapa 1 de alineamiento de estados ocultos en subespacios y una etapa 2 con perdida KL sobre logits mas entropia cruzada de la tarea. Las representaciones del profesor se cachean fuera de linea, de modo que no se reserva VRAM para el modelo profesor durante el entrenamiento. Se ejecutaron 225 pasos en 50,9 s sobre una RTX 3090 (Ampere, Tensor Cores activas), con un throughput efectivo de 36 208,7 tokens/s y un pico de VRAM de 13 512 MB.

## Capacidades

- Clasificacion de secuencias binaria de sentimiento (positivo/negativo) en ingles, con salida de logits de dos clases.
- Inferencia compatible con `AutoModelForSequenceClassification` de Transformers mediante `trust_remote_code=True`.
- Carga modular a traves de la API `neuralops.hub.bert_zoo.load_pretrained_bert` y `neuralops.hub.load_surgeried_model`.
- Atencion subcuadratica, pensada para reducir el coste computacional y de memoria en secuencias largas respecto a la atencion cuadratica.
- No dispone de generacion de texto, tool calling, capacidades de agente, vision, audio ni modo de razonamiento: es exclusivamente un clasificador de secuencias.
- Capacidad multilingue: no, solo ingles.

## Casos de uso

- Analisis de sentimiento en resenas de producto o comentarios de usuarios en ingles: el modelo devuelve una etiqueta binaria por secuencia y puede desplegarse como microservicio de inferencia con la cabeza de clasificacion incluida en el checkpoint.
- Moderacion de contenido y triaje de opiniones: al ser un clasificador ligero (~55 MB de pesos descargables), permite filtrar grandes volumenes de texto en CPU o GPU de gama media antes de pasar a modelos mayores.
- Investigacion en atencion subcuadratica: sirve como referencia reproducible para comparar `galerkin_attention` frente a softmax estandar en una tarea GLUE concreta (SST-2) y con un protocolo de destilacion documentado.
- Evaluacion de tecnicas de destilacion con cache de representaciones: el modelo es un ejemplo funcional del protocolo NeuralOps, util para validar pipelines de destilacion sin asignar VRAM al profesor.
- Clasificacion por lotes en pipelines de datos: integrable en scripts de procesamiento offline que etiquetan corpus en ingles y alimentan dashboards de opinion o analitica de marca.
- Base para fine-tuning ligero en tareas de clasificacion de texto en ingles: al cargar el BERT base congelado y los pesos de atencion destilados, se puede adaptar la cabeza a otras tareas de clasificacion con coste de entrenamiento reducido.
- Pruebas de integracion de la libreria NeuralOps: util como smoke test de la API `load_pretrained_bert` y del codigo remoto en entornos de desarrollo.

## Benchmarks y rendimiento

Resultados publicados en la model card sobre la particion de validacion de GLUE SST-2 (872 muestras de clasificacion binaria):

| Metrica | Profesor (`bert-base-uncased`) | Estudiante pre-KD (`galerkin_attention`) | Modelo destilado post-KD | Delta |
|---|---:|---:|---:|---:|
| Accuracy GLUE SST-2 | 91,63 % | 43,58 % | 84,63 % | +41,06 % |
| Entropia cruzada de validacion | 0,2428 | No calibrada | 0,4392 | Convergida |

Telemetria de entrenamiento: 225 pasos, 50,9 s, 36 208,7 tokens/s, pico de VRAM de 13 512 MB en una RTX 3090 de 24 GB.

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el checkpoint descargable ocupa ~55 MB en FP16 y requiere cargar ademas el BERT base congelado (~110 M de parametros, ~440 MB en FP32 o ~220 MB en FP16).
- GPU recomendadas: cualquier GPU con al menos ~1-2 GB de VRAM libre para inferencia en FP16; el entrenamiento documentado se ejecuto en una NVIDIA GeForce RTX 3090 de 24 GB con un pico de 13 512 MB.
- Cabe en GPU de consumo: si, en tarjetas consumer de gama media y alta (por ejemplo RTX 3060 o superiores) y en CPU para inferencia por lotes pequenos.
- Opciones de despliegue: Transformers con `trust_remote_code=True`, la API de NeuralOps (`load_pretrained_bert`, `load_surgeried_model`) y, en general, cualquier runtime que soporte el codigo remoto del modelo; no se documentan exportaciones a GGUF, vLLM, Ollama ni TGI.
- Latencia y throughput: no se publican cifras de inferencia; solo el throughput de entrenamiento (36 208,7 tokens/s).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | SST-2 accuracy | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `Hooshaai/bert-galerkin-attention-sst2` | 110 M (base) | No disponible | 84,63 % | MIT | Hugging Face, requiere `trust_remote_code` |
| `google-bert/bert-base-uncased` (profesor) | 110 M | 512 tokens | 91,63 % (segun la model card) | Apache 2.0 | Hugging Face |
| BERT-Base fine-tuned en SST-2 (referencia estandar de la literatura) | 110 M | 512 tokens | En torno al 93 % (no verificado en la informacion disponible) | Apache 2.0 | Hugging Face |

La comparativa se limita a variantes de BERT-Base porque no se han proporcionado datos de otros modelos de la misma categoria en la informacion disponible.

## Limitaciones y advertencias

- El modelo solo clasifica sentimiento binario en ingles; no genera texto ni resuelve otras tareas.
- La accuracy destilada (84,63 %) queda 7 puntos por debajo del profesor `bert-base-uncased` (91,63 %) y por debajo de los fine-tunings estandar de BERT-Base en SST-2, por lo que no es adecuado para produccion con requisitos de precision altos sin validacion adicional.
- La entropia cruzada de validacion del estudiante (0,4392) es casi el doble que la del profesor (0,2428), lo que indica menor calibracion de las probabilidades.
- El estudiante sin destilar obtenia solo un 43,58 % de accuracy, lo que sugiere que el rendimiento depende criticamente de los pesos destilados y no de la inicializacion.
- Requiere ejecutar codigo remoto (`trust_remote_code=True`), lo que implica revisar `modeling_neuralops_bert.py` antes de desplegarlo en entornos de produccion.
- La longitud de contexto no se especifica en la model card; se asume la de BERT-Base, pero no esta confirmada.
- El modelo es muy reciente (creado en noviembre de 2026) y tiene un uso minimo (36 descargas, 0 likes), por lo que carece de validacion independiente de la comunidad.
- Riesgo de alucinacion: no aplica de forma directa al ser un clasificador, pero si existe riesgo de clasificaciones erroneas en dominios alejados del corpus SST-2 (resenas de peliculas).
- Sesgos conocidos: no se documentan sesgos especificos; al heredar el tokenizador y los pesos base de `bert-base-uncased`, puede arrastrar los sesgos del corpus original en ingles.
- Licencia MIT: permite uso comercial, pero conviene verificar la compatibilidad con la licencia Apache 2.0 del BERT base subyacente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Hooshaai/bert-galerkin-attention-sst2
- Organizacion Hoosha AI en Hugging Face: https://huggingface.co/Hooshaai
- Repositorio NeuralOps en GitHub: https://github.com/tahamajs/NeuralOps
- Licencia NeuralOps: https://github.com/tahamajs/NeuralOps/blob/main/LICENSE
- GitHub de Hoosha AI: https://github.com/Hooshaai
- Blog de investigacion: https://hooshaai.substack.com
- Modelo base: https://huggingface.co/bert-base-uncased
