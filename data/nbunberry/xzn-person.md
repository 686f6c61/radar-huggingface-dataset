# Nbunberry/xzn-person

## Resumen

Nbunberry/xzn-person es un adaptador LoRA de tipo DreamBooth para el modelo de difusion texto-a-imagen Krea 2, entrenado sobre la variante Krea 2 RAW y presentado por el autor sobre Krea 2 Turbo. Su funcion es incorporar un concepto concreto, invocado mediante el token disparador `xzn person`, de modo que el modelo base genere imagenes coherentes con ese sujeto en distintas composiciones (interiores, exteriores, primeros planos). El repositorio es de caracter experimental y muy reciente: fue creado el 6 de diciembre de 2026 y no registra descargas ni interacciones.

Se trata de un adaptador de bajo rango (LoRA) y no de un modelo completo, por lo que hereda del modelo base Krea 2 sus capacidades de generacion, su tokenizador de texto y su resolucion de salida. El peso del repositorio es de 1,0 GB y la licencia declarada es Apache 2.0. No se especifican idiomas soportados ni se publican resultados de evaluacion cuantitativa.

Su relevancia es acotada: sirve como ejemplo practico de personalizacion de Krea 2 mediante DreamBooth y como plantilla para quien quiera entrenar adaptadores similares con la libreria diffusers. No obstante, la ausencia de documentacion tecnica sobre el dataset de entrenamiento, los hiperparametros y las metricas limita su uso en entornos de produccion sin una evaluacion previa por parte del integrador.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador de bajo rango) sobre un modelo de difusion texto-a-imagen; modelo base krea/Krea-2-Raw |
| Parametros totales | no disponible (adaptador LoRA; el tamano del repo es de 1,0 GB) |
| Parametros activos | no aplica (no es un modelo MoE) |
| Longitud de contexto | no disponible (modelo texto-a-imagen; no aplica ventana de contexto de texto) |
| Tipos de cuantizacion | no disponible (el autor no documenta variantes de cuantizacion) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (pesos LoRA compatibles con diffusers; inferido del uso de `load_lora_weights`) |

## Arquitectura y entrenamiento

El adaptador se entrena con la tecnica DreamBooth aplicada como LoRA sobre Krea 2 RAW, segun indica la model card. DreamBooth permite vincular un sujeto concreto a un token raro (`xzn person`) mediante un conjunto reducido de imagenes de referencia, y la formulacion LoRA congela los pesos del modelo base e inyecta matrices de bajo rango en las capas de atencion, reduciendo drasticamente el numero de parametros entrenables y el coste de almacenamiento. El autor no detalla el numero de imagenes del dataset, el rango del adaptador, la tasa de aprendizaje ni el numero de pasos de entrenamiento.

Las muestras publicadas se generaron sobre Krea 2 Turbo con 8 pasos de inferencia y `guidance_scale=0.0`, un ajuste coherente con modelos de difusion destilados para pocos pasos. No se documenta el uso de RLHF, DPO ni tecnicas de alineacion adicionales, algo esperable en un adaptador de personalizacion visual. Tampoco se especifica si el entrenamiento empleo aumentos de datos, regularizacion por clase o tecnicas de preservacion del conocimiento previo del modelo base.

## Capacidades

- Generacion de imagenes texto-a-imagen condicionada por el token `xzn person`, que activa el concepto aprendido.
- Personalizacion de un sujeto concreto en multiples escenas: interiores, exteriores y primeros planos sobre fondo neutro, segun los ejemplos de la model card.
- Compatibilidad con la API de diffusers mediante `Krea2Pipeline` y `load_lora_weights`, lo que permite combinarlo con el modelo base Krea 2 Turbo o RAW.
- Inferencia rapida en configuracion Turbo: 8 pasos con `guidance_scale=0.0`.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, vision, audio ni modo de pensamiento, ya que se trata de un modelo generativo de imagenes.
- Soporte multilingue de prompts: no disponible (depende del codificador de texto del modelo base, no documentado en esta ficha).

## Casos de uso

- Prototipado de personalizacion visual: un desarrollador puede cargar el LoRA sobre Krea 2 Turbo en diffusers y generar variaciones del sujeto `xzn person` en pocos segundos, usando el fragmento de codigo de la model card como punto de partida para validar el flujo completo.
- Generacion de material grafico para pruebas de concepto: el adaptador permite crear imagenes coherentes de un mismo personaje en escenarios distintos (mesa de madera, cesped, fondo neutro), util para maquetas de producto o storyboards.
- Base para entrenar adaptadores propios: sirve como referencia de estructura de repositorio (tags, `instance_prompt`, widget de ejemplos) para quien vaya a publicar sus propios LoRA de DreamBooth sobre Krea 2.
- Investigacion sobre personalizacion con pocos datos: al ser un adaptador de 1,0 GB con licencia Apache 2.0, puede emplearse para estudiar como afecta el rango y el numero de pasos a la fidelidad del sujeto, aunque el autor no publique los hiperparametros.
- Integracion en pipelines de generacion por lotes: mediante scripts de diffusers se pueden producir conjuntos de imagenes del mismo concepto para catalogos, avatares o ilustracion editorial, siempre que la calidad se valide manualmente.
- Demostraciones y docencia: el ejemplo de codigo incluido en la model card es directamente ejecutable y sirve para explicar el flujo de carga de LoRA en diffusers en talleres o tutoriales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card unicamente incluye tres imagenes de muestra generadas con Krea 2 Turbo a 8 pasos y `guidance_scale=0.0`, sin metricas objetivas (FID, CLIP score, similitud facial ni evaluaciones humanas).

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma especifica; depende del modelo base Krea 2. El adaptador LoRA anade una sobrecarga minima frente a los pesos completos del modelo base.
- GPU recomendadas: no disponibles en la informacion proporcionada; el ejemplo de la model card usa `torch_dtype=torch.bfloat16` y `.to("cuda")`, lo que sugiere GPUs con soporte de bfloat16 (serie Ampere o superior, como A100, H100 o RTX 30xx/40xx).
- Compatibilidad con GPU de consumo: no confirmada; el repositorio del adaptador ocupa 1,0 GB, pero el modelo base Krea 2 determina el requisito real de VRAM.
- Opciones de despliegue: diffusers es la via documentada por el autor (`Krea2Pipeline` + `load_lora_weights`). No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a modelos de difusion de imagenes en este formato.
- Latencia y throughput estimados: no disponibles; la unica referencia es la configuracion de 8 pasos en Krea 2 Turbo, sin tiempos medidos.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Nbunberry/xzn-person | LoRA DreamBooth sobre Krea 2 | no disponible (repo de 1,0 GB) | no aplica | sin benchmarks publicados | Apache 2.0 | Hugging Face, 0 descargas |
| krea/Krea-2-Raw | Modelo base texto-a-imagen | no disponible | no aplica | no disponible en esta ficha | no disponible en esta ficha | Hugging Face |
| krea/Krea-2-Turbo | Modelo base destilado para pocos pasos | no disponible | no aplica | no disponible en esta ficha | no disponible en esta ficha | Hugging Face |

No se dispone de datos de benchmarks ni de especificaciones detalladas de los modelos base en la informacion proporcionada, por lo que la comparativa cuantitativa con alternativas de la misma categoria (por ejemplo, otros LoRA de personalizacion sobre modelos de difusion) no esta disponible.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados por el autor; al ser un adaptador de personalizacion sobre un sujeto concreto, puede reproducir sesgos presentes en el dataset de entrenamiento y en el modelo base.
- Riesgo de alucinacion visual: como todo modelo de difusion, puede generar detalles anatomicos o de escena inconsistentes, especialmente con prompts alejados de los ejemplos de entrenamiento.
- Limitaciones de contexto e idioma: no se especifican idiomas soportados ni robustez ante prompts en castellano; el token disparador `xzn person` debe incluirse literalmente para activar el concepto.
- Restricciones de licencia: la licencia declarada es Apache 2.0, pero el uso comercial del adaptador esta condicionado por la licencia del modelo base Krea 2, que no se detalla en esta ficha y debe verificarse por separado.
- Caveat para produccion: el repositorio tiene 0 descargas y 0 likes, sin documentacion de hiperparametros ni evaluacion cuantitativa; no se recomienda su uso en produccion sin una validacion previa de calidad y de fidelidad del sujeto.
- Dependencia del modelo base: el adaptador no funciona de forma autonoma; requiere cargar Krea 2 (RAW o Turbo) y la version de diffusers que incluya `Krea2Pipeline`, cuya disponibilidad y estabilidad no se confirman en la informacion proporcionada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Nbunberry/xzn-person
- Modelo base Krea 2 RAW: https://huggingface.co/krea/Krea-2-Raw
- Modelo base Krea 2 Turbo (referenciado en el codigo de ejemplo): https://huggingface.co/krea/Krea-2-Turbo
- Libreria diffusers: https://github.com/huggingface/diffusers
- Documentacion de carga de LoRA en diffusers: https://huggingface.co/docs/diffusers/using-diffusers/loading_adapters
