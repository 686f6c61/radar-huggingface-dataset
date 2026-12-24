# Hooshaai/bert-gdn2-attention-sst2

## Resumen

`bert-gdn2-attention-sst2` es un checkpoint experimental de clasificacion binaria de sentimiento (GLUE SST-2) publicado por Hoosha AI (Mohammad Taha Majlesi). Parte de `google-bert/bert-base-uncased` (110 M de parametros, encoder BERT de 12 capas) y sustituye los bloques de atencion softmax cuadraticos por el mecanismo `gdn2_attention` de la libreria NeuralOps, con complejidad efectiva subcuadratica (O(N) o O(N log N)).

El interes no esta en el rendimiento —la accuracy en la particion de validacion de SST-2 es del 49,08 %, practicamente equivalente a clasificar al azar y muy lejos del 91,63 % del BERT base original—, sino en el protocolo de serializacion y destilacion: el repositorio almacena unicamente los pesos de atencion y la cabeza de clasificacion en FP16 (unos 55 MB en `attention_weights.safetensors`), mientras que los pesos base congelados se reconstruyen en tiempo de carga desde `bert-base-uncased`. Es, por tanto, una sonda de investigacion sobre atencion subcuadratica y destilacion offline de representaciones, no un modelo listo para produccion.

El entrenamiento se ejecuto en una unica NVIDIA RTX 3090 (24 GB) durante 65,3 segundos y 8 pasos de optimizacion, con un pico de VRAM de 23 021 MB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder BERT-Base (12 capas) con atencion `gdn2_attention` subcuadratica |
| Parametros totales | ~110 M (BERT-Base); los pesos almacenados en el repo son solo atencion + cabeza: ~55 MB en FP16 |
| Parametros activos | No procede (no es MoE) |
| Longitud de contexto | No disponible (heredada de BERT-Base: 512 tokens, aunque no se explicita en la ficha) |
| Tipos de cuantizacion | No disponible; los pesos se serializan en FP16 |
| Idiomas soportados | Ingles (`en`) |
| Licencia | MIT |
| Formato de pesos | `attention_weights.safetensors` (FP16); requiere codigo remoto (`modeling_neuralops_bert.py`) y carga el base desde `bert-base-uncased` |
| Libreria | `neuralops` (tambien compatible con `transformers` con `trust_remote_code=True`) |
| Tarea | Clasificacion de texto (clasificacion binaria de sentimiento, SST-2) |
| Tamano del repositorio | 0,5 GB |
| Fecha de creacion | 2026-11-09 |
| Ultima actualizacion | 2026-12-19 |

## Arquitectura y entrenamiento

El modelo reemplaza las 12 capas de atencion softmax estandar de `bert-base-uncased` por el mecanismo `gdn2_attention`, que segun la model card ofrece complejidad operativa subcuadratica (O(N) o O(N log N)) frente a la O(N^2) del multi-head attention clasico. Los pesos base quedan congelados y los unicos parametros entrenados son los de atencion y la cabeza de clasificacion.

La destilacion sigue el "NeuralOps Cached Representation Distillation Protocol": alineacion de representaciones ocultas en subspace (fase 1) y combinacion de KL sobre logits con entropia cruzada de tarea (fase 2), con cache offline de las representaciones del profesor para evitar cargar el modelo docente en VRAM. El proceso completo fueron 8 pasos de optimizacion, 65,3 segundos en una RTX 3090 y 1004,2 tokens/segundo efectivos. No se detalla el corpus de entrenamiento (solo SST-2/GLUE), ni se menciona RLHF ni DPO.

## Capacidades

- Clasificacion binaria de sentimiento en ingles (0 = negativo, 1 = positivo).
- Compatible con la API `AutoModelForSequenceClassification` de Transformers mediante `trust_remote_code=True`.
- Carga modular a traves de la API de NeuralOps (`load_pretrained_bert`, `load_surgeried_model`), que reconstruye BERT-Base y aplica solo los pesos de atencion destilados.
- No ofrece generacion de texto, razonamiento, codigo, matematicas, vision, audio, tool calling ni soporte multilingue.
- No dispone de modo de razonamiento ni etiquetas think.

## Casos de uso

- Evaluacion comparativa de mecanismos de atencion subcuadratica: el checkpoint sirve como sonda para medir la degradacion de precision al sustituir MHA por `gdn2_attention` sin un entrenamiento completo, usando SST-2 como tarea de referencia.
- Investigacion sobre destilacion de representaciones offline: el protocolo de cache permite replicar experimentos en GPU de consumo (una unica RTX 3090) sin asignar VRAM al profesor, util para grupos con presupuesto limitado.
- Pruebas unitarias de integracion de la libreria NeuralOps: verificar la carga modular de pesos (`attention_weights.safetensors`), la reconstruccion desde `bert-base-uncased` y la ejecucion del codigo remoto en pipelines de CI.
- Prototipado de analisis de sentimiento en ingles con un modelo de muy bajo coste de almacenamiento (55 MB de pesos especificos), siempre que se acepte que la precision actual (~49 %) no es apta para decisiones reales.
- Estudio de serializacion parametro-eficiente: comparar el formato "attention only + base congelado" frente a subir el checkpoint completo de 450 MB, como referencia para estrategias de distribucion de modelos.
- Benchmark de infraestructura y telemetria de entrenamiento: el repositorio documenta throughput, pico de VRAM y duracion, util como caso de prueba reproducible para medir el rendimiento de entrenamiento de atenciones subcuadraticas en Ampere.

## Benchmarks y rendimiento

Evaluacion en la particion de validacion de GLUE SST-2 (872 muestras de clasificacion binaria):

| Metrica | Profesor (`bert-base-uncased`) | Estudiante pre-KD (`gdn2_attention`) | Modelo destilado |
|---|---:|---:|---:|
| Accuracy SST-2 | 91,63 % | 50,92 % | 49,08 % |
| Entropia cruzada de validacion | 0,2428 | no calibrada | 0,6984 |
| Delta de accuracy | - | - | -1,83 % frente al pre-KD |

La accuracy del modelo destilado (49,08 %) esta por debajo del azar binario y muy lejos del profesor; el propio autor lo etiqueta como "subquadratic probe". No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible explicitamente. Con BERT-Base (110 M de parametros) en FP16 se situa en el entorno de 0,5 a 1 GB, incluyendo activaciones para secuencias cortas; no confirmado por el autor.
- GPU de entrenamiento reportada: NVIDIA GeForce RTX 3090 (24 GB), con pico de 23 021 MB y 65,3 s de duracion.
- Cabe ampliamente en GPU de consumo: cualquier tarjeta con 8 GB o mas (RTX 3060 Ti, RTX 4070, RTX 4090) es suficiente para inferencia; el modelo se entreno en una RTX 3090.
- Opciones de despliegue: `transformers` con `trust_remote_code=True`, la API de NeuralOps (`load_pretrained_bert`, `load_surgeried_model`), o exportacion manual a ONNX. No se documenta soporte de llama.cpp, vLLM, Ollama ni TGI.
- Latencia y throughput: no se reportan cifras de inferencia; solo el throughput de entrenamiento de 1004,2 tokens/s.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Accuracy SST-2 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `bert-gdn2-attention-sst2` | ~110 M base + atencion destilada (55 MB en repo) | No disponible (heredada de BERT-Base) | 49,08 % | MIT | Hugging Face (Hooshaai) |
| `bert-base-uncased` (profesor) | 110 M | 512 tokens | 91,63 % (referencia del autor) | Apache 2.0 | Hugging Face (google-bert) |
| Alternativas subcuadraticas tipo Linear Transformer / Performer en BERT | Variable | Variable | No disponible | Variable | No disponible |

No se dispone de datos de otros modelos comparables de la misma tarea en la informacion proporcionada, aparte del profesor `bert-base-uncased` citado en la model card.

## Limitaciones y advertencias

- Rendimiento practicamente aleatorio (49,08 % de accuracy en validacion SST-2, por debajo del azar binario). No debe usarse para clasificacion real.
- Requiere `trust_remote_code=True` y ejecuta codigo remoto (`modeling_neuralops_bert.py`) al cargar: implica revisar el codigo antes de usarlo en produccion.
- La carga depende de descargar `bert-base-uncased` (unos 450 MB) ademas de los 55 MB de pesos de atencion: el "footprint" efectivo en disco/red no es de 55 MB.
- Solo ingles y solo clasificacion binaria de sentimiento; no soporta generacion ni tareas generativas.
- Entrenado con 8 pasos de optimizacion: probable sobreajuste extremo o infradaptacion; no se documenta la composicion del corpus ni posibles sesgos.
- La longitud de contexto efectiva del mecanismo `gdn2_attention` no se especifica, por lo que la ganancia real de eficiencia a secuencias largas no esta verificada.
- Licencia MIT, permisiva para uso comercial, pero sin garantias de idoneidad dado el estado experimental.
- Las referencias en la model card apuntan a la organizacion `tahamajs` mientras que el repositorio pertenece a `Hooshaai`: los ejemplos de codigo deben adaptarse al identificador correcto.
- No hay modelos de referencia publicados para validar que la degradacion se deba al mecanismo de atencion y no a la infraadaptacion del estudiante.

## Enlaces

- Pagina del modelo en Hugging Face: https://huggingface.co/Hooshaai/bert-gdn2-attention-sst2
- Organizacion Hoosha AI: https://huggingface.co/Hooshaai
- GitHub de Hoosha AI: https://github.com/Hooshaai
- Repositorio de la libreria NeuralOps: https://github.com/tahamajs/NeuralOps
- Licencia NeuralOps (MIT): https://github.com/tahamajs/NeuralOps/blob/main/LICENSE
- Blog de investigacion: https://hooshaai.substack.com/
- Modelo base: https://huggingface.co/google-bert/bert-base-uncased
- Dataset GLUE / SST-2: https://huggingface.co/datasets/glue
