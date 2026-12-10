# funseshon/faju

## Resumen

`funseshon/faju` es un adaptador LoRA de tipo DreamBooth para el modelo de difusion de imagenes Krea 2, desarrollado por el usuario funseshon y publicado bajo licencia Apache 2.0. No se trata de un modelo de lenguaje ni de un modelo fundacional autonomo: es un peso adicional de 1,7 GB que se carga sobre la base `krea/Krea-2-Raw` (y se infiere preferentemente sobre `krea/Krea-2-Turbo`) para ensenar un concepto visual concreto, invocado mediante el token `FAJU`.

El problema que resuelve es el habitual en personalizacion de modelos texto-a-imagen: incorporar un sujeto o estilo propio (en este caso, el concepto "FAJU") sin reentrenar la red completa. El adaptador se distribuye en formato diffusers y se integra con la clase `Krea2Pipeline`, lo que permite cargarlo con una sola llamada a `load_lora_weights` y combinarlo con la inferencia rapida de la variante Turbo en 8 pasos.

La relevancia es acotada: se trata de un artefacto de nicho con 14 descargas y sin likes en el momento de la consulta, orientado a quien ya trabaje con el ecosistema Krea 2 y quiera reproducir el concepto FAJU. La model card es muy escueta y no aporta informacion sobre dataset de entrenamiento, hiperparametros, resolucion o evaluacion cuantitativa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador de bajo rango) sobre un modelo de difusion texto-a-imagen Krea 2; no se especifica la arquitectura interna de la base |
| Parametros totales | no disponible (el repo ocupa 1,7 GB; el numero de parametros del adaptador no se declara) |
| Parametros activos | no aplica (no es un modelo MoE) |
| Longitud de contexto | no aplica (modelo texto-a-imagen); no se especifica la longitud maxima del prompt |
| Tipos de cuantizacion | no disponible en la model card; al ser un LoRA en diffusers se puede combinar con la precision de la base (la base se carga en bfloat16 en el ejemplo oficial) |
| Idiomas soportados | no disponible; los prompts de ejemplo estan en ingles |
| Licencia | Apache 2.0 |
| Formato de pesos | pesos diffusers (libreria `diffusers`), compatibles con `load_lora_weights`; no se declara GGUF ni safetensors de forma explicita |

## Arquitectura y entrenamiento

El artefacto es un LoRA de bajo rango entrenado con DreamBooth sobre Krea 2 RAW, segun indica la model card. DreamBooth es una tecnica de ajuste fino con regularizacion que asocia un token raro (aqui `FAJU`) a un concepto visual, de modo que el token actua como disparador en la generacion. El adaptador se inyecta en las capas del modelo base y se infiere sobre Krea 2 Turbo, la variante destilada para pocos pasos.

No se publican datos sobre el numero de imagenes de entrenamiento, la resolucion, el rango del LoRA, la tasa de aprendizaje, el numero de pasos ni si se aplicaron tecnicas adicionales de regularizacion o aumento de datos. Tampoco se documenta la composicion del dataset ni si el concepto FAJU corresponde a un sujeto real, un personaje ficticio o un estilo. La unica innovacion tecnica reseñable es la propia eleccion de la base: entrenar sobre RAW y desplegar sobre Turbo permite combinar calidad de entrenamiento con inferencia en 8 pasos y `guidance_scale=0.0`, tal como muestra el ejemplo de la model card.

## Capacidades

- Generacion de imagenes texto-a-imagen condicionada por el token `FAJU`, que activa el concepto aprendido.
- Composicion de escenas complejas cuando se combina con el prompt: la model card demuestra escenas cinematograficas, pintura al oleo y macrofotografia con el mismo concepto.
- Transferencia de estilo fotografico y pictorico mediante la formulacion del prompt (cinematografico, oleo vintage, macro).
- Inferencia rapida en 8 pasos con Krea 2 Turbo y `guidance_scale=0.0`.
- Integracion programatica en pipelines de Python mediante `diffusers` y `Krea2Pipeline`.
- No soporta tool calling, agentes, razonamiento multi-paso, vision de entrada, audio ni generacion de texto: es exclusivamente un adaptador de generacion de imagenes.
- Capacidades multilingues: no documentadas; los ejemplos estan en ingles y no se declara soporte de otros idiomas en el prompt.

## Casos de uso

- Ilustracion de marca o personaje: usar `FAJU` como disparador para mantener la coherencia visual de un personaje o mascota en una serie de ilustraciones, cargando el LoRA sobre Krea 2 Turbo y variando solo la descripcion de la escena.
- Prototipado rapido de concept art: generar variantes de un concepto en 8 pasos para explorar direcciones visuales antes de encargar arte final, gracias al bajo coste de inferencia de la variante Turbo.
- Creacion de assets para videojuegos o narrativa transmedia: producir bocetos de personajes, criaturas u objetos del universo FAJU en estilos distintos (cinematografico, pictorico, macro) segun la necesidad del proyecto.
- Generacion de material para redes sociales o campanas: obtener imagenes tematicas coherentes con un concepto propio sin depender de un artista para cada pieza, con la licencia Apache 2.0 como margen de uso comercial.
- Investigacion sobre personalizacion de modelos de difusion: emplear el adaptador como caso de estudio de DreamBooth sobre una base reciente (Krea 2), comparando la fidelidad del concepto entre RAW y Turbo.
- Integracion en herramientas creativas internas: cargar el LoRA en un servicio basado en `diffusers` que exponga generacion de imagenes a un equipo de diseno, reutilizando el pipeline oficial de la model card.
- Pruebas de reproducibilidad: verificar que los prompts de ejemplo de la model card producen resultados consistentes en el entorno propio, como paso previo a adoptar el adaptador en produccion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye metricas objetivas (FID, CLIP score, similitud de concepto) ni comparaciones cuantitativas con otros LoRA o con la base sin adaptador; solo presenta tres imagenes de muestra generadas en Turbo a 8 pasos.

## Requisitos de hardware

- VRAM estimada: no disponible de forma oficial. El adaptador pesa 1,7 GB en disco; la VRAM necesaria la determina la base Krea 2, que la model card carga en `bfloat16` sobre CUDA, no el LoRA.
- GPU recomendadas: no especificadas por el autor. Por el uso de `torch_dtype=torch.bfloat16` y la carga en CUDA, se orienta a GPU con soporte de bfloat16 (familia Ampere o superior, como A100, H100 o RTX 30/40).
- Cabe en GPU de consumo: no confirmado; depende del peso de Krea 2 Turbo, que no se detalla en la informacion disponible.
- Opciones de despliegue: `diffusers` con `Krea2Pipeline` y `load_lora_weights`, tal como documenta la model card. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a un modelo de difusion de este tipo.
- Latencia y throughput: no disponibles. La unica referencia es la configuracion de 8 pasos de inferencia con `guidance_scale=0.0` sobre Turbo, que reduce el coste frente a un muestreo completo.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye otros LoRA o adaptadores comparables para Krea 2, ni datos de rendimiento que permitan una comparacion rigurosa con alternativas de la misma categoria.

## Limitaciones y advertencias

- Documentacion minima: la model card no detalla dataset, hiperparametros, rango del LoRA ni evaluacion, lo que dificulta reproducir el entrenamiento o predecir su comportamiento fuera de los prompts de ejemplo.
- Dependencia de la base: el adaptador solo funciona con Krea 2 (entrenado sobre RAW, mostrado sobre Turbo); no es utilizable con otros modelos de difusion.
- Riesgo de sobreajuste al concepto: al ser un DreamBooth con un token disparador, puede imponer el concepto FAJU incluso cuando el prompt no lo requiera, o degradar la diversidad de las composiciones.
- Sesgos: no documentados. Al no publicarse la procedencia de las imagenes de entrenamiento, no es posible evaluar sesgos de representacion ni riesgo de memorizacion de material protegido.
- Alucinacion visual: como todo modelo generativo, puede producir anatomias, textos o estructuras fisicamente incoherentes, especialmente en los 8 pasos de Turbo con `guidance_scale=0.0`.
- Idioma: no se declara soporte multilingue; los prompts de ejemplo estan en ingles y el comportamiento con prompts en castellano no esta verificado.
- Licencia: Apache 2.0 permite uso comercial, pero el autor no aclara la licencia o procedencia de las imagenes de entrenamiento, lo que traslada al usuario la responsabilidad sobre posibles reclamaciones de terceros.
- Madurez: 14 descargas y 0 likes indican un artefacto sin validacion por la comunidad; conviene probarlo en un entorno controlado antes de integrarlo en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/funseshon/faju
- Modelo base: https://huggingface.co/krea/Krea-2-Raw
- Variante de inferencia mencionada en la model card: https://huggingface.co/krea/Krea-2-Turbo
- Libreria diffusers: https://github.com/huggingface/diffusers
- Documentacion de carga de LoRA en diffusers: https://huggingface.co/docs/diffusers/using-diffusers/loading_adapters
