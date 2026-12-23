# Hooshaai/bert-nasc-attention-sst2

## Resumen

`Hooshaai/bert-nasc-attention-sst2` es un checkpoint derivado de `google-bert/bert-base-uncased` en el que los bloques de atencion softmax cuadratica de las 12 capas del transformer han sido sustituidos por el mecanismo `nasc_attention`, una atencion subcuadratica de complejidad efectiva O(N) u O(N log N) frente a O(N^2) de la multi-head attention estandar. Lo publica Hooshaai (Mohammad Taha Majlesi) dentro del proyecto NeuralOps, una biblioteca de atencion modular que serializa solo los pesos de atencion y la cabeza de clasificacion, no el backbone completo.

El modelo esta especializado en clasificacion binaria de sentimiento sobre SST-2 (split de validacion de GLUE, 872 muestras) y se ha destilado desde el profesor `bert-base-uncased` mediante el protocolo de destilacion con cache de representaciones de NeuralOps, ejecutado en una RTX 3090 de 24 GB en 108 pasos de optimizacion. Su interes practico es doble: por un lado, sirve como banco de pruebas reproducible de atencion subcuadratica sobre un backbone BERT conocido; por otro, su empaquetado modular (unos 55 MB en FP16 frente a los ~450 MB del BERT base) reduce el coste de distribucion de variantes experimentales de atencion.

El repo tiene 50 descargas y 0 likes, con licencia MIT, y requiere `trust_remote_code=True` porque incluye codigo de modelado propio (`modeling_neuralops_bert.py`). No es un modelo generativo: es un clasificador de secuencias en ingles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer BERT-base con atencion `nasc_attention` subcuadratica en las 12 capas |
| Parametros totales | 110 M (backbone `bert-base-uncased`); el repo solo almacena pesos de atencion y cabeza (~55 MB en FP16) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible de forma explicita; hereda la de `bert-base-uncased` (512 tokens) |
| Tipos de cuantizacion | No disponible; los pesos publicados estan en FP16 (`attention_only_fp16`) |
| Idiomas soportados | Ingles (en) |
| Licencia | MIT |
| Formato de pesos | `attention_weights.safetensors` (FP16), solo atencion y cabeza; el backbone se inicializa desde `bert-base-uncased` |
| Libreria | `neuralops` (con shim compatible con `transformers` via `trust_remote_code`) |
| Pipeline | `text-classification` |
| Dataset de evaluacion | GLUE SST-2 (split de validacion, 872 muestras) |

## Arquitectura y entrenamiento

El backbone es BERT-base uncased (12 capas, 768 dimensiones ocultas, 12 cabezas), pero cada bloque de auto-atencion ha sido reemplazado por `nasc_attention`, que segun la model card ofrece una complejidad operativa efectiva de O(N) u O(N log N) en lugar de la O(N^2) del MHA estandar. La serializacion es modular: el repo contiene unicamente los parametros de atencion destilados y la cabeza de clasificacion en FP16 (~55 MB), y el codigo remoto reconstruye el modelo cargando los pesos congelados del BERT base y aplicando encima los pesos de atencion.

El entrenamiento sigue el protocolo NeuralOps Cached Representation Distillation, con dos fases: alineamiento de subespacio oculto (stage 1) y KL sobre logits mas entropia cruzada de la tarea (stage 2). La destilacion se hizo sin asignar VRAM al profesor, cacheando offline las representaciones de `bert-base-uncased`. Telemetria declarada: 108 pasos de optimizacion, 48,7 s de duracion total, throughput efectivo de 18.182,7 tokens/s y pico de VRAM de 23.021 MB en una RTX 3090 (Ampere). No se detalla el corpus de entrenamiento mas alla de GLUE/SST-2 ni se especifica si hubo RLHF o DPO, algo esperable en un clasificador.

## Capacidades

- Clasificacion binaria de sentimiento (positivo/negativo) en ingles sobre textos estilo SST-2.
- Clasificacion de secuencias cortas a nivel de frase, con la cabeza de `AutoModelForSequenceClassification`.
- Inferencia con atencion subcuadratica, lo que en teoria reduce el coste computacional en secuencias largas respecto a BERT base.
- Carga modular via API de NeuralOps (`load_pretrained_bert` con `attention_type="nasc_attention"`) o via `transformers` con `trust_remote_code=True`.
- No soporta generacion de texto, tool calling, razonamiento multi-paso, agentes, vision ni audio.
- Sin modo de razonamiento explicito ni etiquetas think.

## Casos de uso

- Analisis de sentimiento en resenas de producto o comentarios de usuarios en ingles: el modelo devuelve logits de dos clases directamente, con una precision declarada del 91,51 % en SST-2, suficiente para un clasificador de primera linea en un pipeline de moderacion o analitica.
- Banco de pruebas de atencion subcuadratica: util para investigadores que quieran comparar `nasc_attention` frente a MHA estandar sobre un backbone BERT fijo, sin reentrenar el modelo completo.
- Prototipado rapido de clasificadores de texto: al publicarse solo ~55 MB de pesos de atencion y cabeza, el coste de descarga y de carga es minimo frente a un BERT completo.
- Filtrado previo en pipelines de datos: clasificar rapidamente polaridad de frases cortas antes de pasarlas a un modelo mayor o a un LLM, reduciendo coste computacional.
- Investigacion en destilacion con cache offline: el checkpoint sirve como referencia reproducible del protocolo NeuralOps Cached Representation Distillation (108 pasos, 48,7 s en RTX 3090).
- Evaluacion comparativa en GLUE SST-2: punto de partida para medir el impacto de cambiar el mecanismo de atencion en una tarea estandarizada.
- Clasificacion de sentimiento en entornos con VRAM limitada: el modelo cabe en cualquier GPU consumer moderna y, al no requerir el backbone completo en disco, simplifica despliegues en contenedores pequenos.

## Benchmarks y rendimiento

Evaluacion declarada en la model card sobre el split de validacion de GLUE SST-2 (872 muestras):

| Metrica | Profesor (`bert-base-uncased`) | Estudiante pre-KD (`nasc_attention`) | Modelo destilado |
|---|---:|---:|---:|
| Precision SST-2 | 91,63 % | 90,37 % | 91,51 % |
| Delta frente a pre-KD | — | — | +1,15 % |
| Entropia cruzada de validacion | 0,2428 | No calibrada | 0,2953 |

Telemetria de entrenamiento: 108 pasos, 48,7 s, 18.182,7 tokens/s, pico de 23.021 MB de VRAM en RTX 3090. No se han publicado resultados en otros benchmarks (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo completo en FP16 ocupa aproximadamente 220 MB de pesos (110 M de parametros) mas activaciones; cabe holgadamente en cualquier GPU con 2 GB o mas.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4090, etc.); en entrenamiento se uso una RTX 3090 de 24 GB con pico de 23 GB, pero esa cifra corresponde al proceso de destilacion, no a la inferencia.
- Cabe en GPU consumer: si, en practicamente todas las NVIDIA Ampere o superiores, y tambien en CPU para inferencia por lotes pequenos.
- Opciones de despliegue: `transformers` con `trust_remote_code=True`, API de NeuralOps (`load_pretrained_bert` o `load_surgeried_model`), y en teoria cualquier runtime que soporte safetensors con codigo personalizado. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles para inferencia; solo se reporta el throughput de entrenamiento (18.182,7 tokens/s en RTX 3090).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | SST-2 (acc.) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `Hooshaai/bert-nasc-attention-sst2` | 110 M (backbone) + cabeza | 512 (heredado) | 91,51 % | MIT | Hugging Face, requiere `trust_remote_code` |
| `google-bert/bert-base-uncased` (fine-tuned SST-2) | 110 M | 512 | 91,63 % (profesor declarado) | Apache 2.0 | Hugging Face |
| `textattack/bert-base-uncased-SST-2` | 110 M | 512 | ~92 % en SST-2 (referencia habitual) | Apache 2.0 | Hugging Face |
| `distilbert-base-uncased-finetuned-sst-2-english` | 66 M | 512 | ~91 % en SST-2 | Apache 2.0 | Hugging Face |

La comparativa se limita a clasificadores BERT-like en SST-2; no se dispone de datos publicados para comparar `nasc_attention` frente a otras atenciones subcuadraticas (Linformer, Performer, etc.) en este checkpoint.

## Limitaciones y advertencias

- El modelo solo clasifica sentimiento binario en ingles; no es un modelo generativo ni multilingue.
- La precision reportada (91,51 %) procede de un unico split de validacion de SST-2 (872 muestras); no hay evaluacion en test ni en dominios fuera de resenas.
- La entropia cruzada del modelo destilado (0,2953) es peor que la del profesor (0,2428), lo que sugiere cierta perdida de calibracion aunque la precision sea similar.
- Requiere `trust_remote_code=True`, lo que implica ejecutar codigo arbitrario del autor; conviene auditar `modeling_neuralops_bert.py` antes de usarlo en produccion.
- La model card menciona el identificador `tahamajs/bert-nasc-attention-sst2` en los ejemplos de codigo, mientras que el repo publicado es `Hooshaai/bert-nasc-attention-sst2`; hay que verificar cual resuelve correctamente al cargar.
- No se documentan sesgos del modelo; al heredar el backbone `bert-base-uncased` y entrenarse en SST-2, es esperable que arrastre sesgos de genero, raza y dominio de ese corpus.
- Riesgo de alucinacion no aplica en sentido estricto (es un clasificador), pero si de sobreconfianza en textos fuera de distribucion.
- Licencia MIT permite uso comercial, pero el backbone base (`bert-base-uncased`) tiene licencia Apache 2.0, que tambien lo permite.
- El repo tiene muy poca traccion (50 descargas, 0 likes) y fecha de creacion en 2026; no hay evidencia de uso en produccion ni de validacion independiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Hooshaai/bert-nasc-attention-sst2
- Modelo base: https://huggingface.co/google-bert/bert-base-uncased
- Repositorio NeuralOps: https://github.com/tahamajs/NeuralOps
- Organizacion Hoosha AI en Hugging Face: https://huggingface.co/Hooshaai
- GitHub de Hoosha AI: https://github.com/Hooshaai
- Blog de investigacion: https://hooshaai.substack.com/
