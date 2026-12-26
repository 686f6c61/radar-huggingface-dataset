# fidel1234/Krea2

## Resumen

Krea2 es un repositorio de adaptadores LoRA (Low-Rank Adaptation) para los modelos de difusion Krea-2-Raw y Krea-2-Turbo, publicado por el usuario fidel1234 bajo licencia MIT. El paquete contiene una coleccion creciente de LoRA orientados sobre todo a la generacion de personajes de etnia asiatica, con especial enfasis en fisionomia japonesa, y esta disenado para integrarse en flujos de trabajo con diffusers y ComfyUI tanto sobre checkpoints base como sobre variantes turbo.

El repositorio, de 52,7 GB, agrupa en torno a 200 ficheros LoRA en formato safetensors, cada uno acompanado de una imagen de muestra con el mismo nombre que lleva embebido el workflow y la palabra de activacion. Con mas de un millon de descargas registradas y 75 likes, es uno de los recursos de personalizacion mas descargados del ecosistema Krea 2 en el momento de su ultima actualizacion (25 de diciembre de 2026).

Su relevancia actual radica en que resuelve un problema muy concreto de los modelos de difusion: la falta de consistencia y representacion matizada de rasgos etnicos especificos cuando se genera con un checkpoint generalista. Al ser LoRA de rango bajo, se puede aplicar sobre el modelo base sin reentrenarlo, con pesos recomendados de 0,8 a 1,0 y entre 20 y 30 pasos de inferencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (Low-Rank Adaptation) sobre modelo de difusion Krea-2 |
| Parametros totales | no disponible (adaptadores LoRA; no se indica el rango ni el numero de parametros entrenables) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de generacion de imagen) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; la cuantizacion depende del checkpoint base y del runtime) |
| Idiomas soportados | no disponibles (interfaz de prompts en texto; la model card no detalla idiomas) |
| Licencia | MIT (con la condicion adicional de cumplir la Krea 2 Community License Agreement y la Acceptable Use Policy del modelo base) |
| Formato de pesos | safetensors (un fichero .safetensors por LoRA, acompanado de .png de muestra) |
| Modelo base | krea/Krea-2-Raw y krea/Krea-2-Turbo |
| Libreria | diffusers |
| Tamano del repositorio | 52,7 GB |
| Framework de entrenamiento | AI-Toolkit, entrenado sobre Krea2 Raw |
| Peso recomendado | 0,8 - 1,0 |
| Pasos de inferencia recomendados | 20 - 30 |

## Arquitectura y entrenamiento

El repositorio no es un modelo completo sino un conjunto de adaptadores LoRA de rango bajo entrenados sobre Krea-2-Raw mediante AI-Toolkit y compatibles tambien con Krea-2-Turbo. Cada adaptador modifica un subconjunto de capas del modelo de difusion base para desplazar la distribucion de salida hacia rasgos de personajes asiaticos, principalmente japoneses, sin alterar el resto del comportamiento generativo del checkpoint. La model card no detalla el rango de las matrices LoRA, el numero de parametros entrenables ni la tasa de aprendizaje empleada.

El dataset de entrenamiento es una seleccion manual ("hand-cherry-picked") con una mezcla equilibrada de planos cercanos, planos medios, cuerpo entero y distintos angulos, pensada para permitir control flexible de encuadre y perspectiva. No se especifica el numero de imagenes, la resolucion de entrenamiento ni si se aplicaron tecnicas de regularizacion como captions invertidos o dropout. Cada adaptador se distribuye con una imagen de muestra cuyo nombre coincide con el del fichero safetensors; el workflow de generacion y la palabra de activacion estan embebidos unicamente en los metadatos de esa imagen, no en el safetensors, de modo que arrastrar la imagen a ComfyUI carga automaticamente workflow, parametros y trigger word.

## Capacidades

- Generacion de imagenes fotorrealistas y estilizadas de personajes de etnia asiatica (especialmente japonesa) mediante prompts de texto.
- Control de encuadre y perspectiva: los LoRA fueron entrenados con planos cercanos, medios, cuerpo entero y varios angulos, lo que permite variar la composicion sin perder consistencia facial.
- Compatibilidad dual: funciona sobre Krea-2-Raw (calidad maxima) y sobre Krea-2-Turbo (menos pasos, mayor velocidad).
- Integracion con ComfyUI y con la libreria diffusers de Hugging Face.
- Carga automatica de workflow y palabra de activacion arrastrando la imagen de muestra al interfaz.
- Ajuste fino de intensidad del efecto mediante el peso del LoRA (rango recomendado 0,8 - 1,0).
- No ofrece capacidades de texto, razonamiento, codigo, tool calling, agentes, vision ni audio: es exclusivamente un adaptador de generacion de imagen.

## Casos de uso

- Ilustracion de personajes para narrativa y videojuegos: aplicar el LoRA sobre Krea-2-Raw con peso 0,9 y 25-30 pasos para obtener retratos consistentes de personajes asiaticos en distintos encuadres, reutilizando la misma palabra de activacion en toda la serie.
- Diseno de personajes para manga y anime: el entrenamiento con angulos variados permite generar hojas de personaje (vistas frontal, tres cuartos y perfil) manteniendo coherencia facial entre tomas.
- Prototipado rapido en produccion creativa: usar la variante Turbo con 20 pasos para iterar bocetos de composicion antes de renderizar la version final sobre Raw.
- Generacion de material promocional o editorial: crear retratos y planos medios de modelos con rasgos asiaticos para campanas, respetando la clausula de uso responsable de la model card.
- Flujos automatizados en ComfyUI: encadenar el LoRA con nodos de upscaling, control de pose o inpainting arrastrando la imagen de muestra para recuperar el workflow exacto y reutilizarlo como plantilla en pipelines batch.
- Investigacion sobre personalizacion de modelos de difusion: el repositorio sirve como caso de estudio de LoRA de rango bajo entrenados con AI-Toolkit sobre un checkpoint concreto, con dataset curado manualmente y distribucion de assets emparejados (safetensors + png con metadatos).
- Creacion de variantes por artista o estilo: al haber unos 200 LoRA en el repositorio, se pueden combinar o comparar adaptadores individuales para estudiar el efecto de distintos subconjuntos de datos sobre el mismo modelo base.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye metricas cuantitativas como FID, CLIP score, evaluaciones humanas ni comparaciones numericas con otros LoRA. Los unicos datos de adopcion son las descargas (mas de 3,4 millones acumuladas segun la actualizacion del 25 de diciembre de 2026) y los 75 likes del repositorio.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la model card; depende integramente del checkpoint base Krea-2 y de la precision o cuantizacion usada. El LoRA anade una sobrecarga minima frente al modelo base.
- GPU recomendadas: no especificadas por el autor. Al tratarse de un adaptador sobre un modelo de difusion de gran tamano, el requisito real lo marca Krea-2-Raw o Krea-2-Turbo.
- Compatibilidad con GPU de consumo: no confirmada en la informacion disponible; dependera de si el checkpoint base cabe en la VRAM de la GPU concreta.
- Opciones de despliegue: diffusers (libreria declarada en el repositorio) y ComfyUI (mencionado explicitamente en la model card para checkpoints raw y turbo). No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a modelos de difusion de imagen.
- Latencia y throughput: no disponibles. Los unicos parametros de rendimiento indicados son el rango de pasos recomendado (20-30) y el peso del LoRA (0,8-1,0).

## Comparativa con modelos similares

| Aspecto | fidel1234/Krea2 (estos LoRA) | LoRA genericos para SDXL / Flux | Checkpoint Krea-2-Raw / Turbo sin LoRA |
|---|---|---|---|
| Tipo | Adaptadores LoRA sobre Krea-2 | Adaptadores LoRA sobre otros modelos de difusion | Modelo base completo |
| Parametros | no disponible (rango LoRA no publicado) | variable segun adaptador | no disponible en la informacion |
| Contexto | no aplica (generacion de imagen) | no aplica | no aplica |
| Enfoque | Personajes de etnia asiatica, con encuadres variados | Variable; muchos sin curaduria de dataset documentada | Generacion generalista sin sesgo de rasgos especificos |
| Licencia | MIT + licencia comunitaria de Krea 2 | variable (MIT, CreativeML, otras) | Licencia comunitaria de Krea 2 |
| Disponibilidad | Hugging Face, diffusers y ComfyUI | Hugging Face y ComfyUI | Hugging Face (krea/Krea-2-Raw, krea/Krea-2-Turbo) |
| Rendimiento comparado | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks que permitan comparar cuantitativamente estos LoRA con alternativas equivalentes.

## Limitaciones y advertencias

- Sesgo y representacion: los adaptadores estan entrenados especificamente para rasgos asiaticos, con enfasis en fisionomia japonesa; no estan pensados para otras etnias y pueden degradar la diversidad de salida si se aplican de forma indiscriminada.
- Riesgo de alucinacion visual: como cualquier modelo de difusion, puede generar artefactos anatomicos, manos deformes o detalles inconsistentes; la model card no documenta tasas de fallo.
- Restricciones de licencia: aunque el repositorio declara MIT, el uso obliga a cumplir la Krea 2 Community License Agreement y la Acceptable Use Policy del modelo base. Es un requisito adicional a verificar antes de un uso comercial.
- Uso responsable: el autor advierte explicitamente contra contenido enganoso, danino o no consentido de las personas representadas; el usuario asume la responsabilidad de lo que genere.
- Dependencia del modelo base: el rendimiento real, la VRAM necesaria y la calidad final dependen del checkpoint Krea-2 subyacente, no del LoRA en si.
- Parametros de activacion ocultos: la palabra de activacion y el workflow solo estan en los metadatos de las imagenes de muestra, no en los safetensors; si se pierde o elimina la imagen, no hay forma documentada de recuperar el trigger desde el fichero de pesos.
- Documentacion incompleta: no se publican rango LoRA, numero de imagenes de entrenamiento, resolucion, ni resultados de evaluacion, lo que dificulta auditar el comportamiento del adaptador en produccion.
- Repositorio en evolucion: la model card indica que el contenido crece (unos 200 LoRA y actualizaciones frecuentes), por lo que el hash y el conjunto exacto de ficheros pueden cambiar con el tiempo; conviene fijar una revision concreta en pipelines reproducibles.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/fidel1234/Krea2
- Visor de muestra (Space): https://huggingface.co/spaces/fidel1234/Krea2_Asian_Character_Showcase
- Modelo base Krea-2-Raw: https://huggingface.co/krea/Krea-2-Raw
- Modelo base Krea-2-Turbo: https://huggingface.co/krea/Krea-2-Turbo
- Imagen de muestra de la model card: https://cdn-uploads.huggingface.co/production/uploads/6976c9f5ed83a19aef9c76ba/CG6YPB27oaSv2jcx9LiXW.png
