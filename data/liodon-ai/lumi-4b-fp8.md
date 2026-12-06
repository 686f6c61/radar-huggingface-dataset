# liodon-ai/lumi-4b-FP8

## Resumen

lumi-4b-FP8 es una cuantizacion en FP8 dinamico del modelo ceia-research/lumi-4b, publicada por Liodon AI. Se trata de un checkpoint de generacion de texto de aproximadamente 3.970 millones de parametros (3.973.556.832 segun los pesos en safetensors) que mantiene la arquitectura del modelo original, identificada en los metadatos como `nemotron_h`, un diseno hibrido de la familia Nemotron. El objetivo del artefacto es reducir el peso en disco y la huella de memoria en inferencia sin necesidad de un conjunto de calibracion, de modo que el modelo pueda servirse en GPUs modernas con soporte nativo de FP8.

La relevancia de esta publicacion es practica: el checkpoint original ocupa 7,9 GB y esta version 4,8 GB, lo que rebaja el umbral de VRAM necesario para desplegar un modelo de casi 4.000 millones de parametros. La cuantizacion se realizo con llm-compressor bajo el esquema `FP8_DYNAMIC`, con pesos en FP8 (E4M3) por canal y activaciones cuantizadas dinamicamente por token en tiempo de inferencia. La cabeza `lm_head` se deja sin cuantizar.

No se dispone de informacion publicada sobre idiomas soportados, datos de entrenamiento ni resultados de benchmarks en la documentacion proporcionada. La ficha se limita a lo verificable en los metadatos y en la model card del autor de la cuantizacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | nemotron_h (hibrida, familia Nemotron; detalle interno no disponible) |
| Parametros totales | 3.973.556.832 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | FP8 dinamico (pesos E4M3 por canal, activaciones FP8 por token); `lm_head` sin cuantizar |
| Idiomas soportados | no disponible |
| Licencia | other (heredada del modelo base) |
| Formato de pesos | safetensors (compressed-tensors) |

## Arquitectura y entrenamiento

El checkpoint es una cuantizacion, no un modelo entrenado desde cero. La arquitectura subyacente aparece etiquetada como `nemotron_h`, lo que remite a la familia de modelos hibridos de NVIDIA Nemotron; los metadatos no detallan la composicion exacta de capas (atencion, state space o mezcla de ambas), por lo que ese dato queda como no disponible. El modelo base es ceia-research/lumi-4b, del que tampoco se aportan en esta informacion el volumen de tokens de entrenamiento, la composicion del dataset ni si hubo etapas de RLHF o DPO.

La innovacion tecnica de esta version es el esquema de cuantizacion. `FP8_DYNAMIC` convierte los pesos a FP8 (formato E4M3) por canal de forma anticipada y cuantiza las activaciones dinamicamente por token durante la inferencia. Al no requerir dataset de calibracion, los pesos cuantizados son esencialmente una conversion directa de los originales, sin sesgo introducido por una muestra de calibracion. El resultado pasa de 7,9 GB a 4,8 GB. La ejecucion en FP8 requiere GPU NVIDIA con compute capability igual o superior a 8.9 (Ada, Hopper o Blackwell); en GPUs anteriores, vLLM y TGI de-cuantizan para poder ejecutar, perdiendo la ventaja de velocidad y memoria.

## Capacidades

- Generacion de texto conversacional, segun la etiqueta `conversational` y el pipeline `text-generation`.
- Compatibilidad con endpoints (tag `endpoints_compatible`), orientada a despliegue como servicio.
- Ejecucion optimizada en vLLM, TGI y SGLang con soporte nativo de FP8.
- Razonamiento, codigo, matematicas, vision, tool calling, agentes y modo thinking: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible; los metadatos no declaran idiomas.

## Casos de uso

- Servicio de generacion de texto conversacional: el modelo puede exponerse como API mediante `vllm serve` y atender peticiones de chat multi-turno, aprovechando el formato compressed-tensors para cargar directamente en FP8.
- Despliegue en GPUs de gama profesional con poca memoria: al ocupar 4,8 GB en disco y requerir menos VRAM que el checkpoint original, encaja en tarjetas como L4 o L40S con compute capability 8.9, habituales en entornos cloud de coste contenido.
- Prototipado rapido de asistentes: el arranque con una sola linea en vLLM, TGI o SGLang permite levantar un endpoint funcional en minutos para validar flujos de producto antes de invertir en modelos mayores.
- Backend de aplicaciones internas de redaccion y resumen: para tareas de generacion de texto sin requisitos de contexto extremo, el modelo ofrece un coste por inferencia bajo al ejecutarse en FP8.
- Evaluacion comparativa de cuantizacion: sirve como referencia para medir la perdida de calidad de FP8 dinamico frente al modelo base ceia-research/lumi-4b en tareas propias.
- Inferencia por lotes en pipelines de datos: con SGLang o vLLM se puede procesar volumen de textos (clasificacion generativa, extraccion, parafrasis) en GPUs Ada/Hopper aprovechando el throughput de FP8.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: los pesos ocupan aproximadamente 4,8 GB; con cache KV y overhead de runtime, un despliegue realista parte de unos 8-10 GB de VRAM, aunque la cifra exacta depende de la longitud de contexto, que no se ha publicado.
- GPU recomendadas: H100, H200, L40S, L4 y RTX 40-series (compute capability 8.9 o superior) para ejecucion nativa en FP8. Blackwell (B100, B200, GB10) tambien soportado.
- GPUs consumer: si, en la familia RTX 40 (por ejemplo RTX 4090) gracias al soporte FP8 de Ada; en GPUs anteriores el runtime de-cuantiza y se pierde la ventaja.
- Opciones de despliegue: vLLM (`vllm serve liodon-ai/lumi-4b-FP8`), Text Generation Inference (imagen oficial de TGI) y SGLang (`python -m sglang.launch_server`).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| liodon-ai/lumi-4b-FP8 | 3.973.556.832 | no disponible | FP8 dinamico (compressed-tensors) | other | Hugging Face, 83 descargas |
| ceia-research/lumi-4b (base) | no disponible (pesos originales 7,9 GB) | no disponible | sin cuantizar | other | Hugging Face |
| Alternativas de ~4B en FP8 | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de rendimiento ni de especificaciones de modelos terceros comparables en la informacion proporcionada, por lo que la comparativa se limita al modelo base y a esta cuantizacion.

## Limitaciones y advertencias

- La licencia es "other": no se detallan en la informacion proporcionada los terminos exactos ni si se permite uso comercial; es imprescindible revisar la licencia del modelo base ceia-research/lumi-4b antes de desplegar en produccion.
- La cuantizacion FP8 puede introducir degradacion de calidad respecto al modelo original; no se han publicado evaluaciones que la cuantifiquen.
- La ejecucion en FP8 exige compute capability 8.9 o superior; en hardware anterior el runtime de-cuantiza y se pierden los beneficios de memoria y velocidad, con lo que el checkpoint pierde su proposito.
- No hay informacion sobre sesgos, riesgo de alucinacion, idiomas soportados ni longitud de contexto, lo que impide evaluar su idoneidad para dominios sensibles.
- El modelo tiene 83 descargas y 0 likes en el momento de la consulta, y la cuantizacion la firma un tercero (Liodon AI), no el autor original; conviene validar la fidelidad de la conversion antes de adoptarlo.
- El tag `custom_code` implica que la carga requiere `trust_remote_code=True` en transformers, con el riesgo de seguridad asociado a ejecutar codigo del repositorio.

## Enlaces

- Modelo cuantizado: https://huggingface.co/liodon-ai/lumi-4b-FP8
- Modelo base: https://huggingface.co/ceia-research/lumi-4b
- Herramienta de cuantizacion (llm-compressor): https://github.com/vllm-project/llm-compressor
- Perfil del autor de la cuantizacion: https://huggingface.co/liodon-ai
- vLLM: https://github.com/vllm-project/vllm
- Text Generation Inference: https://github.com/huggingface/text-generation-inference
- SGLang: https://github.com/sgl-project/sglang
