# misapapa71/model-mari-krea2

## Resumen

`misapapa71/model-mari-krea2` es un adaptador LoRA de tipo DreamBooth para el modelo de difusion texto-a-imagen Krea 2, desarrollado por el usuario misapapa71 y publicado bajo licencia Apache 2.0. El adaptador se entrena sobre los pesos de `krea/Krea-2-Raw` y se utiliza en inferencia sobre `krea/Krea-2-Turbo`, la variante destilada de pocos pasos del mismo modelo base. Su funcion es inyectar un concepto o identidad concreta (invocada mediante el token `model-Mari-krea2`) en el espacio latente del modelo base sin necesidad de reentrenarlo.

El repositorio ocupa aproximadamente 1 GB, lo que es coherente con un adaptador LoRA de rango moderado sobre un transformer de difusion de gran tamano, aunque el peso exacto de los ficheros de adaptador no se detalla en la informacion disponible. Se distribuye en formato compatible con la libreria `diffusers` y se integra mediante `load_lora_weights` sobre el pipeline `Krea2Pipeline`.

Por su naturaleza, no es un modelo fundacional autonomo sino un artefacto de personalizacion: su relevancia depende enteramente del modelo base Krea 2, sobre el que no se aportan especificaciones tecnicas en la informacion disponible (parametros, contexto, arquitectura interna). La ficha siguiente documenta lo que se puede afirmar con rigor y marca explicitamente como "no disponible" todo aquello que la model card no cubre.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador de bajo rango) sobre un modelo de difusion texto-a-imagen; arquitectura del modelo base no disponible |
| Parametros totales | no disponible (el repo ocupa ~1.0 GB; el desglose de parametros del adaptador no se especifica) |
| Parametros activos | no aplica (no es un modelo MoE) |
| Longitud de contexto | no disponible (los modelos de difusion no usan contexto de tokens en el sentido de los LLM; la longitud de prompt no se documenta) |
| Tipos de cuantizacion | no disponible (no se listan variantes GGUF, FP8 ni otras; el ejemplo de uso emplea `torch.bfloat16`) |
| Idiomas soportados | no disponible (el prompt de instancia y los ejemplos estan en ingles) |
| Licencia | Apache 2.0 |
| Formato de pesos | pesos compatibles con `diffusers` (carga via `load_lora_weights`); no se confirma safetensors de forma explicita |
| Modelo base | `krea/Krea-2-Raw` (entrenamiento) y `krea/Krea-2-Turbo` (inferencia) |
| Token de activacion | `model-Mari-krea2` |
| Metodo de entrenamiento | DreamBooth-LoRA |
| Pasos de inferencia recomendados | 8 (segun los ejemplos de la model card) |
| Guidance scale recomendado | 0.0 (en los ejemplos con Turbo) |

## Arquitectura y entrenamiento

El artefacto es un adaptador LoRA entrenado mediante la tecnica DreamBooth sobre el modelo `krea/Krea-2-Raw`. DreamBooth permite asociar un sujeto o concepto concreto a un token raro (en este caso `model-Mari-krea2`) mediante un conjunto reducido de imagenes de referencia, ajustando solo las matrices de bajo rango inyectadas en las capas del modelo base. El resultado es un fichero de pesos que se combina con el modelo fundacional en tiempo de inferencia.

La model card indica que el entrenamiento se realizo sobre la variante RAW y que las muestras se generaron sobre la variante Turbo con 8 pasos de inferencia y `guidance_scale=0.0`, lo que sugiere que el adaptador es compatible con la destilacion de pocos pasos de Turbo. No se especifican el numero de imagenes de entrenamiento, el rango del LoRA, la tasa de aprendizaje, el numero de pasos ni la composicion del dataset. Tampoco se documenta si hubo regularizacion con imagenes de clase ni tecnicas adicionales como prior preservation.

No se dispone de informacion sobre la arquitectura interna del modelo base Krea 2 (tipo de backbone, variante de difusion, uso de flow matching o de un transformer de difusion) en la documentacion proporcionada.

## Capacidades

- Generacion de imagenes texto-a-imagen condicionada por el concepto aprendido, invocado con el token `model-Mari-krea2`.
- Personalizacion de identidad o sujeto concreto sobre el modelo base Krea 2, sin reentrenar el modelo completo.
- Compatibilidad con la variante Turbo del modelo base para generacion en 8 pasos, lo que reduce el coste de inferencia.
- Integracion directa con la libreria `diffusers` mediante `Krea2Pipeline` y `load_lora_weights`.
- Composicion de escenas guiada por prompt: los ejemplos de la model card muestran el sujeto en interior sobre mesa de madera, en exterior sobre hierba y en primer plano sobre fondo liso.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, vision de entrada, audio ni modo thinking, por no ser aplicables a un modelo de difusion texto-a-imagen.

## Casos de uso

- Prototipado de personajes consistentes: utilizar el token `model-Mari-krea2` para generar variaciones del mismo sujeto en distintos entornos (interior, exterior, fondo neutro) y mantener la coherencia visual entre imagenes de un mismo proyecto.
- Generacion de material para pruebas de concepto en diseno grafico: producir rapidamente imagenes de referencia de un personaje o producto concreto sobre el modelo base Krea 2 Turbo en 8 pasos, lo que abarata la iteracion.
- Creacion de assets para videojuegos o narrativa visual: emplear el adaptador para mantener la apariencia de un personaje a lo largo de varias ilustraciones generadas con el mismo pipeline.
- Demostraciones de personalizacion con DreamBooth: servir como ejemplo reproducible de como entrenar y desplegar un LoRA sobre Krea 2 para equipos que quieran replicar el flujo con sus propios sujetos.
- Integracion en pipelines de `diffusers`: cargar el adaptador sobre `Krea2Pipeline` en un script de Python para generar lotes de imagenes de forma programatica, tal como muestra el snippet de la model card.
- Evaluacion comparativa de adaptadores LoRA: usar este repositorio como referencia para medir la calidad de la personalizacion sobre Krea 2 frente a otros adaptadores entrenados con el mismo metodo.
- Generacion de imagenes de catalogo o ficha de producto ficticio: el ejemplo de "mesa de madera en interior" sugiere su uso para componer escenas de presentacion de un objeto o personaje concreto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye metricas objetivas (FID, CLIP score, similitud de identidad) ni comparaciones cuantitativas con otros adaptadores.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita. El adaptador pesa ~1.0 GB en disco, pero la VRAM necesaria depende del modelo base Krea 2 Turbo, cuyas especificaciones no se detallan en la informacion proporcionada.
- GPU recomendadas: no disponible. El ejemplo de la model card usa `torch.bfloat16` sobre `cuda`, lo que implica una GPU con soporte de bfloat16 (serie Ampere o posterior en NVIDIA), pero no se indican modelos concretos.
- Compatibilidad con GPU de consumo: no confirmada. Depende del modelo base; el adaptador en si es ligero, pero el pipeline completo requiere cargar Krea 2 Turbo en memoria.
- Opciones de despliegue: `diffusers` con `Krea2Pipeline` y `load_lora_weights` es el unico metodo documentado. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a modelos de difusion de este tipo.
- Latencia y throughput: no disponibles. La model card indica 8 pasos de inferencia con `guidance_scale=0.0` sobre Turbo, lo que sugiere una generacion rapida, pero no se aportan tiempos medidos.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye otros adaptadores LoRA comparables sobre Krea 2 ni datos de rendimiento que permitan una comparacion rigurosa con alternativas de la misma categoria.

## Limitaciones y advertencias

- Dependencia total del modelo base: el adaptador no funciona de forma autonoma; requiere cargar `krea/Krea-2-Turbo` (o RAW) y su rendimiento esta acotado por el del modelo fundacional.
- Sesgos: no documentados. Al ser un LoRA entrenado sobre un sujeto concreto con un dataset no especificado, puede heredar sesgos del modelo base y del conjunto de imagenes de entrenamiento.
- Riesgo de sobreajuste al sujeto: al ser un DreamBooth, el adaptador puede reproducir de forma rigida la apariencia del sujeto de entrenamiento y limitar la variabilidad en poses o contextos no vistos.
- Alucinacion visual: como todo modelo generativo, puede producir detalles inconsistentes, anatomia incorrecta o artefactos, especialmente en composiciones complejas o con prompts ambiguos.
- Idiomas: la model card solo documenta prompts en ingles; no se confirma el soporte de otros idiomas.
- Licencia: Apache 2.0 permite uso comercial, pero conviene verificar la licencia del modelo base Krea 2, ya que las condiciones del adaptador no sustituyen a las del modelo fundacional.
- Trazabilidad limitada: repositorio con 28 descargas y 0 likes en el momento de la consulta, sin documentacion sobre el dataset de entrenamiento ni validacion externa; no se recomienda para produccion sin una evaluacion propia.
- Sin garantias de mantenimiento: el autor no publica hoja de ruta ni versionado; la fecha de actualizacion es proxima a la de creacion.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/misapapa71/model-mari-krea2
- Modelo base de entrenamiento: https://huggingface.co/krea/Krea-2-Raw
- Modelo base de inferencia (Turbo): https://huggingface.co/krea/Krea-2-Turbo
- Libreria diffusers: https://github.com/huggingface/diffusers
