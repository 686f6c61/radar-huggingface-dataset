# adamsardo/gemma

## Resumen

`adamsardo/gemma` no es un modelo de lenguaje, sino un adaptador LoRA de tipo DreamBooth para el modelo de difusion texto-a-imagen Krea 2, entrenado sobre la variante Krea 2 RAW y pensado para usarse sobre Krea 2 Turbo. Lo publica el usuario adamsardo en Hugging Face bajo licencia Apache 2.0 y su unico proposito es inyectar un concepto concreto, invocado mediante el token `gemmadeller`, en las generaciones del modelo base. El repositorio ocupa 0,8 GB y contiene unicamente los pesos del adaptador, no un modelo completo.

Su relevancia es acotada: se trata de un LoRA de personalizacion (un concepto, presumiblemente una persona u objeto concreto) con 11 descargas y 0 likes en el momento de la consulta, sin documentacion sobre el dataset de entrenamiento, el numero de pasos, el rango del adaptador ni evaluaciones cuantitativas. Resulta util como ejemplo de flujo de trabajo DreamBooth-LoRA sobre la familia Krea 2 y para quien quiera reproducir la estetica o el concepto entrenado, pero no constituye una pieza de infraestructura general.

Dado que el objeto publicado es un adaptador y no un modelo fundacional, varias de las filas habituales de esta ficha (parametros totales, longitud de contexto, idiomas, benchmarks) no aplican o no estan disponibles; se indica explicitamente en cada caso.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador de bajo rango) sobre un modelo de difusion texto-a-imagen (Krea 2); no disponible el detalle interno del modelo base |
| Parametros totales | no disponible (el repo pesa 0,8 GB, pero no se desglosa el numero de parametros del adaptador ni del base) |
| Parametros activos | no aplica (no es un modelo MoE) |
| Longitud de contexto | no aplica (modelo de imagen); no disponible la longitud maxima de prompt del pipeline Krea 2 |
| Tipos de cuantizacion | no disponible; los ejemplos usan `torch_dtype=torch.bfloat16` |
| Idiomas soportados | no disponible (los prompts de ejemplo estan en ingles) |
| Licencia | Apache 2.0 |
| Formato de pesos | pesos de adaptador LoRA compatibles con la libreria `diffusers` (no se especifica si incluye safetensors) |

## Arquitectura y entrenamiento

El adaptador se entrena con DreamBooth-LoRA sobre Krea 2 RAW y se presenta para inferencia sobre Krea 2 Turbo con 8 pasos de muestreo y `guidance_scale=0.0`. La model card no documenta el rango del LoRA, la tasa de aprendizaje, el numero de pasos de entrenamiento, el tamano ni la composicion del dataset de imagenes, ni si se aplicaron tecnicas de regularizacion o prior preservation. Tampoco se indica que modulo del UNet o del transformer de difusion se adapta.

La unica innovacion tecnica reseñable es de proceso, no de arquitectura: el uso de un modelo base "RAW" para el entrenamiento y su aplicacion sobre la variante "Turbo" destilada, lo que permite generar con muy pocos pasos (8) manteniendo el concepto aprendido. No hay informacion sobre decodificacion especulativa, atencion lineal ni otras optimizaciones, que en cualquier caso corresponderian al modelo base y no al adaptador.

## Capacidades

- Generacion de imagenes condicionada por texto a traves del pipeline `Krea2Pipeline` de `diffusers`.
- Inyeccion de un concepto especifico mediante el token disparador `gemmadeller`.
- Composicion del concepto en distintos escenarios descritos en el prompt: interiores sobre mesa de madera, exteriores sobre hierba y primer plano con fondo liso.
- Inferencia rapida sobre Krea 2 Turbo con 8 pasos y `guidance_scale=0.0`.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni procesamiento de lenguaje natural: es exclusivamente un adaptador de imagen.
- No dispone de modo thinking, vision de entrada, audio ni capacidades multilingues documentadas.

## Casos de uso

- Prototipado de personalizacion de marca: cargar el LoRA sobre Krea 2 Turbo para generar variaciones de un mismo concepto (aqui `gemmadeller`) en distintos entornos y elegir las mejores composiciones antes de invertir en un entrenamiento mayor.
- Generacion de material grafico para pruebas de concepto: producir imagenes de catalogo o mockups con el concepto entrenado en interiores, exteriores y fondos neutros, tal como muestran los tres ejemplos de la model card.
- Investigacion sobre DreamBooth-LoRA: usar el adaptador como caso de estudio reproducible para analizar como se transfiere un concepto entrenado en la variante RAW a la variante Turbo con solo 8 pasos.
- Integracion en pipelines de `diffusers`: el codigo de la model card (`Krea2Pipeline.from_pretrained` mas `load_lora_weights`) permite incorporarlo a scripts de generacion por lotes o a servicios internos de sintesis de imagen.
- Pruebas de estilismo y direccion de arte: comparar el mismo prompt con y sin el adaptador para evaluar cuanto condiciona el concepto la salida del modelo base.
- Docencia y demos de ajuste fino eficiente: el reducido tamano del repo (0,8 GB) y la licencia Apache 2.0 facilitan su uso en talleres practicos sobre LoRA y difusion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye metricas objetivas (FID, CLIP score, similitud de concepto) ni comparaciones cuantitativas con otros adaptadores.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; depende enteramente del modelo base Krea 2 Turbo, no del adaptador, cuyo peso adicional es marginal (repo de 0,8 GB).
- El ejemplo oficial usa `torch_dtype=torch.bfloat16` y `.to("cuda")`, lo que exige una GPU con soporte de bfloat16 (Ampere o posterior en NVIDIA).
- GPU recomendadas: no disponibles; por el tipo de tarea (difusion texto-a-imagen en bfloat16) son razonables tarjetas de gama alta con 16 GB o mas de VRAM, pero el autor no lo especifica.
- Compatibilidad con GPU de consumo: no confirmada; no hay datos sobre si cabe en una RTX 4090 u otras tarjetas consumer.
- Opciones de despliegue: `diffusers` con `Krea2Pipeline` y `load_lora_weights`; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, que no aplican a modelos de difusion de imagen.
- Latencia y throughput: no disponibles; la model card solo indica 8 pasos de inferencia en la variante Turbo.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye otros adaptadores LoRA para Krea 2 ni datos de rendimiento que permitan una comparacion rigurosa. Como referencia estructural, cualquier otro LoRA DreamBooth para Krea 2 seria comparable en categoria, pero no se dispone de sus especificaciones.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados; al ser un adaptador entrenado sobre un concepto concreto, hereda los sesgos del dataset de entrenamiento (no publicado) y los del modelo base Krea 2.
- Riesgo de alucinacion visual: como todo modelo de difusion, puede generar detalles anatomicos o fisicos incoherentes, especialmente con prompts alejados de los ejemplos de entrenamiento.
- Limitaciones de contexto e idioma: los prompts de ejemplo estan en ingles y no se documenta soporte multilingue; la fidelidad del concepto puede degradarse con prompts largos o muy distintos a los vistos durante el entrenamiento.
- Restricciones de licencia: el adaptador es Apache 2.0, pero el uso comercial depende tambien de la licencia del modelo base Krea 2, que no se detalla en la informacion disponible; conviene verificarla antes de explotarlo en produccion.
- Caveats para produccion: sin documentacion sobre el dataset, el entrenamiento ni evaluaciones, no es recomendable como componente critico sin una validacion propia; el numero de descargas (11) y la ausencia de likes sugieren poca validacion por parte de la comunidad.
- El nombre del repositorio (`gemma`) puede confundirse con la familia de modelos de lenguaje Gemma de Google; no tiene relacion con ella.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/adamsardo/gemma
- Modelo base: https://huggingface.co/krea/Krea-2-Raw
- Variante Turbo citada en los ejemplos: https://huggingface.co/krea/Krea-2-Turbo
- Libreria diffusers: https://github.com/huggingface/diffusers
