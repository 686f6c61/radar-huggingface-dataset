# borderlessint/Krea-2-Stillroom-LoRA

## Resumen

Krea 2 Stillroom LoRA es un adaptador de tipo LoRA para generacion de imagenes a partir de texto (text-to-image) desarrollado por borderlessint y publicado bajo el paraguas de Sint.fyi. Se monta sobre el modelo base krea/Krea-2-Turbo (y sobre MOSS Image) mediante la libreria `diffusers` o ComfyUI, y su funcion es aplicar un estilo fotografico concreto: interiores europeos desgastados, luz natural fria y escasa, paleta lavada y grano de pelicula fotografica.

El repositorio contiene dos ficheros safetensors: uno de 138 MB para MOSS 1.0 y otro de 218 MB para Krea 1.0, lo que suma un total de 0,4 GB. No es un modelo autonomo: requiere cargar el modelo base por separado. La palabra de activacion (`instance_prompt`) es `adbsint`, aunque el autor indica que a fuerza completa el estilo se aplica sin ella.

La relevancia practica es limitada pero clara: es un adaptador pequeno (acentuadamente menor que un checkpoint completo) que permite reproducir una estetica cinematografica y melancolica sin cambiar de modelo base ni de precision de inferencia. El modelo esta etiquetado como `not-for-all-audiences` y restringido a mayores de 18 anos, y su licencia es la `sint-fyi-model-license`, no una licencia abierta estandar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador de bajo rango) sobre modelo base de difusion text-to-image; arquitectura del base no disponible |
| Parametros totales | No disponible (ficheros de 138 MB y 218 MB; el numero de parametros del adaptador no se declara) |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No aplica / no disponible |
| Tipos de cuantizacion | No disponible; el adaptador se distribuye en safetensors y se indica que se usa en la precision del base |
| Idiomas soportados | No disponible (el prompt de ejemplo esta en ingles) |
| Licencia | `sint-fyi-model-license` (licencia "other", con restricciones; ver LICENSE.md) |
| Formato de pesos | safetensors (`krea-2-stillroom_moss-1-0.safetensors`, `krea-2-stillroom_krea-1-0.safetensors`) |
| Modelo base | krea/Krea-2-Turbo (relacion: adapter); tambien compatible con MOSS Image |
| Pipeline | text-to-image |
| Libreria | diffusers |
| Tamano del repositorio | 0,4 GB |
| Palabra de activacion | `adbsint` (opcional a fuerza completa) |

## Arquitectura y entrenamiento

El artefacto es un LoRA, es decir, un conjunto de matrices de bajo rango que se inyectan en las capas del modelo base sin modificar sus pesos originales. El autor justifica explicitamente esta eleccion: un fichero pequeno por base en lugar de un checkpoint completo por cada precision, de modo que el adaptador se ejecuta "en la precision en la que ya ejecutas el base". Se proporcionan dos variantes: una para MOSS Image (version MOSS 1.0, 138 MB) y otra para Krea 2 (version Krea 1.0, 218 MB).

En cuanto a la carga en ComfyUI, se recomienda el nodo `LoraLoaderModelOnly` aplicado despues del base oficial, con fuerza 1.0 sobre Krea 2 Turbo y H3 y 1.4 sobre MOSS. Los ajustes por base estan documentados en las notas de version. No se dispone de informacion sobre el dataset de entrenamiento, el numero de imagenes, el numero de pasos, la composicion de los datos ni si se emplearon tecnicas de refinamiento como RLHF o DPO; ninguno de estos datos aparece en la model card. Tampoco se documenta ninguna innovacion tecnica adicional (decodificacion especulativa, atencion lineal u otras).

## Capacidades

- Generacion de imagenes fotorrealistas a partir de texto en ingles con una estetica cinematografica concreta: luz natural baja y fria, color lavado, interiores europeos desgastados y textura de fotografia analogica.
- Aplicacion de estilo mediante palabra de activacion `adbsint` (opcional a fuerza completa).
- Compatibilidad con dos modelos base distintos: Krea 2 (Krea 2 Turbo y H3) y MOSS Image.
- Control de fuerza del adaptador (1.0 en Krea 2 Turbo/H3, 1.4 en MOSS), lo que permite regular la intensidad del estilo.
- Integracion con ComfyUI (nodo `LoraLoaderModelOnly`) y con la libreria `diffusers`.
- Generacion de imagenes en formato vertical 1024x1280 segun las recetas publicadas (res_multistep y euler, 20 a 30 pasos, CFG 1 a 3).
- No se documentan capacidades de vision, audio, tool calling, agentes, razonamiento multi-paso ni multilingues.

## Casos de uso

- Retrato editorial con estetica de cine independiente: usar el adaptador con un prompt de escena (por ejemplo, una mujer bajo una farola en una calle de adoquines mojados) y los ajustes recomendados (20 pasos, CFG 1, res_multistep, 1024x1280) para obtener una imagen con luz fria y grano analogico sin describir el estilo en el prompt.
- Ilustracion de portada para narrativa o prensa: el estilo melancolico y de interior europeo encaja en articulos de viajes, ficcion o reportajes; el adaptador evita tener que cargar un checkpoint completo adicional.
- Moodboard de direccion de arte: generar variantes rapidas con la misma semilla y cambiar solo el sujeto para explorar paleta, iluminacion y ambientacion antes de una produccion fotografica real.
- Prototipado rapido en pipelines de difusion: al ser un LoRA de 138-218 MB, se puede versionar en un repositorio junto con el base y aplicar en `diffusers` con `LoraLoaderModelOnly` sin duplicar pesos.
- Generacion en local sin instalacion adicional: el flujo recomendado por el autor es soltar el fichero en `models/loras` de ComfyUI y cargarlo sobre MOSS Image o Krea 2, lo que simplifica el despliegue en un equipo de trabajo ya configurado.
- Generacion de contenido para adultos (18+) en plataformas restringidas: el modelo esta explicitamente orientado a ese uso y el autor remite a su pagina de Civitai para las muestras explicitas; debe cumplirse la restriccion de no representar personas reales ni menores.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible en la model card. El adaptador anade 138 MB (MOSS) o 218 MB (Krea 2) sobre el peso del modelo base, por lo que el requisito dominante es el del base (Krea 2 Turbo o MOSS Image), cuyo consumo no se detalla.
- GPU recomendadas: no disponible. Dependen del modelo base utilizado.
- Compatibilidad con GPU de consumo: no disponible de forma directa; el autor ofrece generacion online en Civitai como alternativa sin instalacion.
- Opciones de despliegue: ComfyUI (nodo `LoraLoaderModelOnly` tras el base oficial), libreria `diffusers`, y generacion online en la pagina de Civitai.
- Latencia y throughput: no disponibles. Las recetas publicadas indican 20 pasos con res_multistep y CFG 1 (y 30 pasos con euler y CFG 3 en un caso), a 1024x1280, pero sin tiempos de ejecucion.

## Comparativa con modelos similares

No se dispone de datos de rendimiento ni de especificaciones de modelos comparables en la informacion proporcionada. Como referencia estructural, el propio autor menciona dos artefactos alternativos:

| Modelo | Tipo | Base | Tamano | Ventaja | Licencia |
|---|---|---|---|---|---|
| Krea 2 Stillroom LoRA (este) | LoRA | Krea-2-Turbo / MOSS Image | 138-218 MB por fichero | Un fichero pequeno por base y por precision | sint-fyi-model-license |
| Checkpoint Stillroom | Checkpoint completo | No disponible | No disponible | Un solo fichero, sin configuracion adicional | No disponible |
| Otros LoRA de estilo sobre Krea 2 / MOSS | LoRA | Krea-2-Turbo / MOSS Image | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Contenido restringido: el modelo esta etiquetado `not-for-all-audiences` y es solo para mayores de 18 anos.
- Prohibicion de personas reales: el autor indica que ninguna persona del modelo o de la pagina es real y que no debe usarse para representar a personas reales ni a menores de 18 anos.
- Licencia no abierta: se rige por la `sint-fyi-model-license`, con condiciones adicionales en LICENSE.md; deben revisarse antes de cualquier uso comercial.
- Dependencia del modelo base: no es un modelo autonomo; requiere Krea 2 o MOSS Image, con sus propios requisitos de hardware y licencia.
- Idioma: los prompts de ejemplo estan en ingles y no se declaran idiomas soportados; el comportamiento con prompts en castellano no esta documentado.
- Sesgos: no se documenta analisis de sesgos del adaptador ni del dataset de entrenamiento.
- Riesgo de alucinacion: no disponible; al tratarse de un generador de imagenes, el riesgo relevante es la generacion de contenido no solicitado o inapropiado, no la alucinacion textual.
- Sin datos de entrenamiento: no se publica informacion sobre el dataset, el numero de imagenes ni el proceso de entrenamiento, lo que dificulta evaluar su generalizacion.
- Sin benchmarks: no hay metricas objetivas de calidad ni comparativas publicadas.
- Popularidad muy baja: 38 descargas y 0 likes en el momento de la consulta, por lo que la validacion de la comunidad es practicamente nula.

## Enlaces

- Hugging Face: https://huggingface.co/borderlessint/Krea-2-Stillroom-LoRA
- Pagina de Civitai (recetas, prompts y muestras explicitas): https://civitai.red/models/3026414
- Checkpoint Stillroom: https://civitai.com/models/3027217
- Video de la comunidad (YouTube): https://www.youtube.com/watch?v=Wr8pGtTgEmw
- Video de presentacion de Stillroom (YouTube): https://www.youtube.com/watch?v=eNsTh-umG-s
- Modelo base: https://huggingface.co/krea/Krea-2-Turbo
- Licencia: LICENSE.md (en el repositorio de Hugging Face)
