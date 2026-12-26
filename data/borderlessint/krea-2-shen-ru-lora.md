# borderlessint/Krea-2-Shen-Ru-LoRA

## Resumen
Krea 2 Shen Ru es un LoRA de personaje original para generacion de imagenes por texto, publicado por borderlessint y distribuido bajo la licencia `sint-fyi-model-license`. Se entrena sobre el modelo base `krea/Krea-2-Turbo`, y el autor incluye ademas una variante compatible con MOSS Image (version V1). El LoRA permite invocar de forma consistente a un personaje ficticio adulto, Shen Ru, mediante las palabras de activacion `rusint` (Krea 2) y `moss1sint` (MOSS Image).

El artefacto no es un modelo de lenguaje ni un modelo fundacional: es un adaptador ligero de difusion de 218 MB (124 MB en la variante MOSS, 138 MB segun la ficha) pensado para usarse en Diffusers o ComfyUI sobre Krea 2 o MOSS Image. Su relevancia hoy es la reutilizacion de un personaje concreto en flujos de generacion de imagen fotorrealista, con pesos pequenos que se cargan junto al checkpoint base.

La model card declara contenido para adultos (18+) y una restriccion explicita de uso: no mostrar a personas reales ni a menores de edad. El resto de especificaciones del modelo fundacional (arquitectura, contexto, cuantizaciones) no se detalla en la informacion disponible.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador de bajo rango) sobre modelo de difusion texto-a-imagen; arquitectura del modelo base no disponible |
| Parametros totales | No disponible; tamano del artefacto LoRA: 218 MB (`krea-2-shen-ru_krea-2.safetensors`) y 138 MB (`krea-2-shen-ru_v1.safetensors`) |
| Parametros activos | No aplica (no es un MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible; los pesos se distribuyen en `.safetensors` (formato de precision del adaptador no especificado) |
| Idiomas soportados | No disponible (modelo texto-a-imagen; los prompts de ejemplo estan en ingles) |
| Licencia | `sint-fyi-model-license` (licencia "other" con archivo LICENSE.md) |
| Formato de pesos | safetensors (`krea-2-shen-ru_krea-2.safetensors`, `krea-2-shen-ru_v1.safetensors`) |

## Arquitectura y entrenamiento
El artefacto es un LoRA: un conjunto de matrices de bajo rango que se suma al modelo base `krea/Krea-2-Turbo` (tag `base_model:adapter`). La model card indica que la variante para Krea 2 se entreno sobre Krea 2 Raw y la variante V1 sobre MOSS Image Base. No se publican datos sobre numero de pasos, learning rate, resolucion de entrenamiento, tamano del dataset ni composicion de las imagenes.

La model card aporta recetas de inferencia verificadas por el autor: para Krea 2 recomienda 10 pasos, CFG 1, sampler Euler simple y resolucion 1024x1280; para MOSS Image recomienda 30 pasos, CFG 3, Euler simple, shift 5, skip layer guidance en el bloque 22 hasta el 50 % y resolucion 832x1088. Son parametros de inferencia, no detalles de entrenamiento.

## Capacidades
- Generacion de imagenes fotorrealistas de un personaje ficticio original ("Shen Ru") mediante las palabras de activacion `rusint` y `moss1sint`.
- Consistencia de identidad: la model card indica que el rostro, la piel y el cabello se reproducen sin necesidad de describirlos, y que basta con especificar la ropa y la escena.
- Soporte de prompts con descripcion de escena, vestuario, iluminacion y composicion; varios ejemplos incluyen planos de cuerpo entero y medios planos.
- Capacidad de generar fotogramas iniciales o keyframes para clips de video de 5 segundos (la model card incluye un ejemplo de prompt con estructura temporal 0-2 s, 2-4 s, 4-5 s y un mp4 asociado).
- Integracion en pipelines de difusion: funciona en ComfyUI y mediante la libreria Diffusers.
- Compatibilidad con dos modelos base distintos (Krea 2 y MOSS Image) mediante archivos separados.
- Contenido para adultos: la model card advierte que el modelo es 18+ y que las muestras explicitas se alojan en Civitai.

## Casos de uso
- Prototipado de personaje en produccion audiovisual: generar keyframes consistentes de un personaje ficticio con prompts que fijan vestuario y escena, usando los 10 pasos y CFG 1 recomendados para Krea 2 Turbo para iterar rapido.
- Storyboarding de escenas cortas: el LoRA mantiene el rostro y el cabello del personaje a lo largo de planos y localizaciones distintas (calle, playa, interior), lo que reduce la deriva de identidad entre fotogramas.
- Diseno de vestuario y pruebas de estilo: al no tener que describir el rostro, el prompt se puede dedicar por completo a prendas, materiales, paletas e iluminacion, util para explorar variantes visuales.
- Preproduccion de clips de imagen a video: la model card incluye un prompt con estructura temporal de 5 segundos para generar el primer fotograma de un plano, que se usa como referencia en un pipeline de video.
- Catalogo de personajes para un estudio independiente: el LoRA mide 218 MB frente a un checkpoint completo, lo que permite mantener varios personajes en el mismo entorno de inferencia y cargarlos selectivamente en ComfyUI.
- Integracion en aplicaciones de creacion de imagenes con Diffusers: al ser un adaptador safetensors estandar, se puede cargar sobre el modelo base dentro de un servicio de generacion bajo demanda.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible. La model card solo documenta recetas de generacion (pasos, CFG, resolucion y seeds de ejemplo), sin metricas cuantitativas de calidad, similitud de identidad ni latencia.

## Requisitos de hardware
- El LoRA pesa 218 MB (Krea 2) o 138 MB (MOSS Image); la VRAM dominante la marca el modelo base, cuyo tamano no se especifica en la informacion disponible.
- No se indican GPU recomendadas ni VRAM estimada para los modelos base en la informacion disponible.
- Compatibilidad con GPU de consumo: no verificable sin datos del checkpoint base; el adaptador en si no anade requisitos significativos.
- Despliegue: ComfyUI (guardar el archivo en `models/loras` y cargarlo sobre Krea 2 o MOSS Image) y libreria Diffusers. No se mencionan vLLM, llama.cpp, Ollama ni TGI, al no tratarse de un modelo de lenguaje.
- Latencia y throughput: no disponibles. Los parametros de inferencia publicados son 10 pasos / CFG 1 / 1024x1280 (Krea 2) y 30 pasos / CFG 3 / 832x1088 (MOSS Image).

## Comparativa con modelos similares
| Modelo | Tipo | Tamano | Base | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|---|
| Krea 2 Shen Ru (este LoRA) | LoRA de personaje | 218 MB (Krea 2) / 138 MB (MOSS Image) | Krea 2 Turbo y MOSS Image | `sint-fyi-model-license` | Hugging Face y Civitai | Trasgos `rusint` / `moss1sint`; restriccion 18+ |
| Otros LoRA de personaje de Krea 2 | LoRA de personaje | No disponible | Krea 2 | No disponible | No disponible | No se han identificado alternativas concretas en la informacion proporcionada |
| Modelos base Krea 2 Turbo | Texto-a-imagen | No disponible | No disponible | No disponible | Hugging Face (`krea/Krea-2-Turbo`) | Necesario para usar el LoRA; arquitectura y specs no disponibles |
| MOSS Image Base | Texto-a-imagen | No disponible | No disponible | No disponible | No disponible | Base alternativa para la variante V1 del LoRA |

No se han podido obtener datos cuantitativos de modelos comparables en la informacion disponible.

## Limitaciones y advertencias
- Licencia `sint-fyi-model-license` con restricciones explicitas: uso solo para adultos (18+) y prohibicion de representar a personas reales o a menores de 18 anos. Es imprescindible revisar `LICENSE.md` antes de cualquier uso comercial.
- Contenido para adultos: el modelo esta marcado como `not-for-all-audiences` y las muestras explicitas estan en una pagina separada de Civitai; no es apto para productos generalistas sin filtrado.
- Riesgo de alucinacion visual: como cualquier modelo de difusion, puede generar anatomias incorrectas, manos deformes o detalles incoherentes; no se han publicado metricas de fidelidad.
- Identidad del personaje: el LoRA se ha disenado para reproducir un rosto y cabello concretos; puede no generalizar bien fuera de las resoluciones y recetas recomendadas (1024x1280 en Krea 2, 832x1088 en MOSS Image).
- Dependencia del modelo base: los prompts y parametros de muestreo cambian entre Krea 2 y MOSS Image, por lo que el archivo debe elegirse segun el checkpoint; mezclarlos puede degradar la calidad.
- Idiomas: no hay informacion sobre soporte de prompts en castellano; los ejemplos documentados estan en ingles.
- Sin benchmarks publicados ni datos de entrenamiento, no es posible auditar sesgos demograficos ni el origen de los datos.
- Fecha de creacion muy reciente (20 de diciembre de 2026) y cero descargas/likes en el momento de la consulta: no hay validacion comunitaria independiente.

## Enlaces
- Hugging Face: https://huggingface.co/borderlessint/Krea-2-Shen-Ru-LoRA
- Modelo base mencionado: https://huggingface.co/krea/Krea-2-Turbo
- Pagina de Civitai con muestras y recetas: https://civitai.red/models/3037504
- Base MOSS Image referenciada en la model card (PornMaster Moss SFT_V1): https://civitai.red/models/3008033
- Licencia: `LICENSE.md` en el repositorio de Hugging Face
