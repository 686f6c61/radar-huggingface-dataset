# alphaedge-ai/mt5-base-mar-32768

## Resumen

`alphaedge-ai/mt5-base-mar-32768` es una version reducida de `google/mt5-base` optimizada para marati (codigo `mr`) mediante reduccion del vocabulario por el metodo de trimming. El modelo conserva la arquitectura encoder-decoder de mT5, pero recorta el vocabulario de 250.112 a 32.768 tokens, lo que reduce el numero de parametros un 57,32% (de 582.401.280 a 248.560.896) y el tamano del repositorio a 2,0 GB.

El objetivo es ofrecer una huella de memoria mucho menor para tareas de generacion texto-a-texto y fill-mask en marati, manteniendo un comportamiento cercano al modelo original en ese idioma. Es relevante para despliegues con restricciones de VRAM o de almacenamiento donde no se necesita cobertura multilingue amplia.

El modelo se publico en el Hub el 10 de marzo de 2026 y se actualizo el 22 de diciembre de 2026. Cuenta con 15 descargas y 0 likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (mT5) |
| Parametros totales | 248.560.896 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | marati (`mr`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo parte de `google/mt5-base`, un transformer encoder-decoder preentrenado de forma masiva y multilingue (paper mT5, arXiv:2010.11934). Sobre esa base se aplica trimming de vocabulario: se minan 200.000 textos del dataset `lbourdois/fineweb-2-trimming` para identificar los tokens relevantes para marati y se eliminan del vocabulario los tokens poco usados en ese idioma. El vocabulario resultante tiene 32.768 tokens, una reduccion del 86,90% respecto a los 250.112 originales.

Se conservan los 256 tokens de byte (byte fallback) y los 100 tokens centinela `<extra_id_N>` del vocabulario original. No se indica en la informacion disponible si hubo un reentrenamiento adicional tras el trimming, ni detalles sobre datos de RLHF o DPO. El modelo base se marca en los metadatos como `base_model_relation: quantized`, aunque el artefacto publicado son pesos safetensors de transformers.

## Capacidades

- Generacion de texto texto-a-texto en marati (pipeline `text2text-generation`).
- Relleno de mascaras (fill-mask), segun el pipeline declarado en el Hub.
- Procesamiento de texto en marati con un vocabulario especifico de 32.768 tokens.
- Soporte de byte fallback mediante los 256 tokens de byte conservados.
- Soporte de tokens centinela `<extra_id_N>` para tareas tipo span corruption o denoising.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, vision ni audio.
- Capacidad multilingue limitada: el autor advierte que el rendimiento en otros idiomas puede degradarse porque se eliminaron tokens no usados en marati.

## Casos de uso

- Relleno de mascaras en textos en marati: util para tareas de completado de frases, correccion o preprocesado linguistico donde se necesita un modelo encoder-decoder ligero con vocabulario especifico del idioma.
- Generacion de resumenes o parafraseo en marati: el pipeline text2text permite alimentar un texto de entrada y obtener una salida generada, con una huella de memoria menor que el mT5-base completo.
- Clasificacion o etiquetado mediante formulacion seq2seq: convertir tareas de clasificacion en generacion de etiquetas textuales en marati, aprovechando el encoder-decoder.
- Despliegue en entornos con VRAM limitada: al reducir parametros un 57,32% y el vocabulario un 86,90%, el modelo es adecuado para servidores modestos o GPUs de consumo donde mT5-base completo no cabria con comodidad.
- Prototipado e investigacion en PLN para marati: base ligera para experimentos de fine-tuning en tareas downstream del idioma sin cargar el modelo multilingue completo.
- Traduccion o transformacion de texto dentro de un pipeline de procesamiento documental en marati: integrable via transformers en flujos batch de generacion texto-a-texto.
- Evaluacion de tecnicas de trimming: el modelo sirve como referencia practica para comparar el impacto de la reduccion de vocabulario en calidad y memoria frente al modelo original.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 248.560.896 parametros, en precision fp32 los pesos ocupan aproximadamente 1 GB y en fp16/bf16 aproximadamente 0,5 GB, a lo que hay que sumar memoria de activaciones y del vocabulario reducido.
- GPU recomendadas: no disponibles en la informacion proporcionada.
- Compatibilidad con GPU de consumo: por el tamano de pesos (inferior a 1 GB en fp16), es previsible que quepa en GPUs de consumo, aunque no se especifican modelos concretos.
- Opciones de despliegue: transformers (libreria declarada); no se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Vocabulario | Idiomas | Licencia | Notas |
|---|---|---|---|---|---|
| `alphaedge-ai/mt5-base-mar-32768` | 248.560.896 | 32.768 | marati (`mr`) | Apache 2.0 | Version trimmed de mT5-base |
| `google/mt5-base` | 582.401.280 | 250.112 | multilingue | Apache 2.0 | Modelo base original |
| Otros modelos comparables | no disponible | no disponible | no disponible | no disponible | No se han identificado alternativas en la informacion proporcionada |

## Limitaciones y advertencias

- Rendimiento degradado en idiomas distintos del marati: el autor advierte explicitamente que el modelo puede no funcionar bien fuera del idioma objetivo porque se eliminaron tokens del vocabulario.
- Riesgo de alucinacion: no se documenta una evaluacion especifica; como modelo generativo seq2seq, existe riesgo de generar contenido incorrecto.
- Longitud de contexto: no disponible en la informacion proporcionada.
- Sesgos conocidos: no disponibles.
- Restricciones de licencia: Apache 2.0 permite uso comercial con atribucion y cumplimiento de sus terminos; no se indican restricciones adicionales.
- Caveat de produccion: al ser una version trimmed, la calidad puede diferir del mT5-base original; se recomienda validar en la tarea concreta antes de desplegar.
- El pipeline declarado es `fill-mask`, aunque los tags incluyen `text2text-generation`; conviene verificar la configuracion de uso en transformers.
- Popularidad muy baja en el Hub (15 descargas, 0 likes), lo que limita la evidencia comunitaria sobre su comportamiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/alphaedge-ai/mt5-base-mar-32768
- Modelo base: https://huggingface.co/google/mt5-base
- Dataset de minado: https://huggingface.co/datasets/lbourdois/fineweb-2-trimming
- Blog sobre trimming: https://huggingface.co/blog/lbourdois/introduction-to-trimming
- Paper mT5: https://arxiv.org/abs/2010.11934
