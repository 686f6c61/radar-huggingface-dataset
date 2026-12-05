# misapapa71/model-harumi-krea2

## Resumen

model-harumi-krea2 es un adaptador LoRA de tipo DreamBooth para el modelo de difusion texto-a-imagen Krea 2, desarrollado por el usuario misapapa71. El adaptador se entrena sobre Krea-2-Raw y se presenta para su uso sobre Krea-2-Turbo, la variante destilada para inferencia rapida del mismo modelo base. Su funcion es introducir un concepto o sujeto concreto, invocable mediante el token `model-Harumi-krea2`, dentro del espacio latente del modelo base sin necesidad de reentrenar la red completa.

El repositorio tiene un tamano de 1,0 GB y se distribuye bajo licencia Apache 2.0. Se publica con la libreria diffusers y la etiqueta de plantilla sd-lora, lo que indica compatibilidad con el ecosistema estandar de adaptadores LoRA de diffusers. El modelo base declarado es krea/Krea-2-Raw, con vinculo de adaptador explicito a ese mismo checkpoint.

La relevancia de esta ficha es acotada: se trata de un adaptador de concepto de autoria individual, sin descargas ni interacciones registradas en el momento de la consulta, y sin documentacion tecnica publicada sobre el dataset de entrenamiento, hiperparametros o evaluacion. La informacion disponible permite describir el uso previsto y los requisitos de despliegue, pero no validar su calidad de forma objetiva.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador de bajo rango) sobre un modelo de difusion texto-a-imagen Krea 2; no disponible el detalle interno de la red base |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es un modelo MoE) |
| Longitud de contexto | no disponible (modelo de imagen, no de texto) |
| Tipos de cuantizacion | no disponible; el ejemplo oficial usa bfloat16 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | pesos de diffusers para LoRA (carga via `load_lora_weights`); no se especifica GGUF ni safetensors de forma explicita |

## Arquitectura y entrenamiento

El adaptador es un LoRA entrenado con la tecnica DreamBooth sobre Krea-2-Raw. DreamBooth permite especializar un modelo de difusion sobre un sujeto o concepto concreto a partir de un conjunto reducido de imagenes de referencia, asociandolo a un token unico. En este caso el token de activacion es `model-Harumi-krea2`, que debe incluirse en el prompt para que el adaptador modifique la generacion.

No se dispone de informacion sobre el numero de imagenes de entrenamiento, la resolucion, el rango del LoRA, la tasa de aprendizaje, el numero de pasos ni si se aplicaron tecnicas de regularizacion como prior preservation. Tampoco se documenta si el adaptador se entreno con captions automaticos o manuales. El autor indica que las muestras se generaron sobre Krea-2-Turbo con 8 pasos de inferencia y `guidance_scale=0.0`, lo que sugiere un uso orientado a la variante Turbo del modelo base.

## Capacidades

- Generacion de imagenes texto-a-imagen condicionada por el adaptador, con el concepto invocable mediante el token `model-Harumi-krea2`.
- Especializacion de un sujeto o concepto concreto sobre el modelo base Krea 2, sin reentrenar la red completa.
- Compatibilidad con el pipeline `Krea2Pipeline` de diffusers y carga mediante `load_lora_weights`.
- Uso previsto sobre Krea-2-Turbo con inferencia de 8 pasos y `guidance_scale=0.0`.
- Composicion de escenas: los ejemplos de la model card cubren interiores (mesa de madera), exteriores (cesped) y primer plano sobre fondo liso.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, vision de entrada ni audio; es un modelo exclusivamente de generacion de imagen.

## Casos de uso

- Generacion de retratos o imagenes de un sujeto concreto de forma consistente: el adaptador permite reproducir el mismo concepto en distintas escenas (interior, exterior, primer plano) manteniendo la identidad visual aprendida por DreamBooth.
- Prototipado de personajes para narrativa visual: un estudio pequeno puede generar variaciones de un personaje en multiples encuadres sin entrenar un modelo propio desde cero, apoyandose en la inferencia rapida de Krea-2-Turbo (8 pasos).
- Creacion de material promocional o de marca personal: el token unico permite integrar un sujeto recurrente en composiciones generadas por prompt, util para campanas con un mismo protagonista.
- Pruebas de concepto en investigacion sobre personalizacion de modelos de difusion: sirve como ejemplo practico de un flujo DreamBooth-LoRA sobre Krea 2 para comparar tecnicas de adaptacion de bajo rango.
- Generacion de imagenes de referencia para ilustracion o diseno: el adaptador puede producir borradores rapidos de un sujeto en contextos variados antes de un trabajo manual posterior.
- Integracion en pipelines de diffusers para automatizacion de generacion por lotes: al cargarse como LoRA sobre `Krea2Pipeline`, puede encadenarse en scripts que generen multiples variaciones con prompts distintos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma especifica para Krea 2; el adaptador LoRA anade una sobrecarga minima sobre el modelo base. Como referencia, el ejemplo oficial carga el pipeline en bfloat16 sobre CUDA.
- GPU recomendadas: no disponibles para Krea 2. El ejemplo usa `torch_dtype=torch.bfloat16` y `.to("cuda")`, lo que requiere una GPU compatible con bfloat16 (Ampere o posterior, como A100, H100, RTX 30xx/40xx).
- Ajuste en GPU de consumo: no confirmado; depende del peso del modelo base Krea 2, que no se documenta en esta ficha.
- Opciones de despliegue: diffusers con `Krea2Pipeline` y `load_lora_weights`. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, que no aplican a modelos de difusion de imagen en este flujo.
- Latencia y throughput: no disponibles; el autor indica 8 pasos de inferencia sobre Krea-2-Turbo, lo que reduce el coste frente a un muestreo completo, pero no se aportan tiempos medidos.

## Comparativa con modelos similares

| Modelo | Tipo | Modelo base | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| model-harumi-krea2 | LoRA DreamBooth texto-a-imagen | krea/Krea-2-Raw | no disponible | no aplica | Apache 2.0 | Hugging Face, 0 descargas |
| Krea-2-Raw / Krea-2-Turbo (modelo base) | Modelo de difusion texto-a-imagen | no aplica | no disponible | no aplica | no disponible en esta ficha | Hugging Face (krea) |
| Otros LoRA DreamBooth para difusion (genericos) | Adaptador de concepto | variable | no disponible | no aplica | variable | Hugging Face |

No se dispone de datos de rendimiento ni de parametros del modelo base Krea 2 en la informacion proporcionada, por lo que la comparacion cuantitativa no es posible.

## Limitaciones y advertencias

- Ausencia de evaluacion: no hay benchmarks, metricas de similitud ni validacion cualitativa mas alla de tres imagenes de muestra.
- Riesgo de sobreajuste o perdida de diversidad: los LoRA DreamBooth entrenados con pocas imagenes pueden reproducir el sujeto de forma rigida o degradar la calidad en prompts alejados del concepto.
- Dependencia del token: el concepto solo se activa incluyendo `model-Harumi-krea2` en el prompt; su omision puede producir resultados no deseados.
- Sesgos: no documentados; al derivar de un modelo base de difusion, puede heredar sesgos de representacion del dataset original de Krea 2.
- Alucinacion visual: como todo modelo generativo de imagen, puede producir artefactos, anatomia incorrecta o incoherencias en escenas complejas.
- Idiomas: no disponible; no se especifica el soporte multilingue de prompts.
- Licencia: Apache 2.0 permite uso comercial, pero el adaptador hereda las condiciones del modelo base Krea 2, cuyos terminos no se detallan en esta ficha y deben verificarse por separado.
- Madurez: repositorio con 0 descargas y 0 interacciones, sin garantia de mantenimiento ni soporte.
- Uso responsable: al tratarse de un adaptador de identidad o sujeto, debe evitarse su aplicacion para suplantacion o generacion de contenido enganoso sin consentimiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/misapapa71/model-harumi-krea2
- Modelo base declarado: https://huggingface.co/krea/Krea-2-Raw
- Variante Turbo citada en los ejemplos: https://huggingface.co/krea/Krea-2-Turbo
- Documentacion de diffusers sobre LoRA: https://huggingface.co/docs/diffusers
