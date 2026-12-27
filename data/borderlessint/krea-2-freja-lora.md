# borderlessint/Krea-2-Freja-LoRA

## Resumen
Krea-2-Freja-LoRA es un adaptador LoRA de tipo personaje (original character) entrenado por borderlessint sobre el modelo base Krea-2-Turbo, orientado a generar imagenes fotorrealistas de una persona ficticia adulta llamada Freja, activada mediante la palabra de disparo `frejasint`. El repositorio incluye dos variantes de pesos: una para Krea 2 (V1, 218 MB) y otra para MOSS Image (138 MB), con un tamano total de repositorio de 0.4 GB.

El adaptador se distribuye en formato safetensors para la libreria diffusers y declara la etiqueta not-for-all-audiences, con una licencia propia denominada sint-fyi-model-license. Es relevante porque ilustra un caso de uso muy concreto en el ecosistema de generacion de imagen: la creacion de un personaje consistente y reutilizable, con recetas de generacion publicadas (10 pasos, CFG 1, sampler Euler, 1024x1280) y una advertencia explicita de uso exclusivo para adultos.

No se dispone de informacion sobre la arquitectura interna del modelo base ni sobre el numero de parametros del LoRA, mas alla del tamanio de los ficheros de pesos y de que se trata de un adaptador sobre un modelo diffusion text-to-image.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador sobre modelo diffusion text-to-image; arquitectura del base no disponible) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | sint-fyi-model-license (licencia "other", fichero LICENSE.md) |
| Formato de pesos | safetensors (krea-2-freja_v1.safetensors 218 MB; krea-2-freja_moss.safetensors 138 MB) |

## Arquitectura y entrenamiento
El artefacto es un LoRA, es decir, un conjunto de adaptadores de bajo rango que se carga sobre el modelo base krea/Krea-2-Turbo (y tambien sobre MOSS Image), relacion base_model_relation: adapter. La arquitectura del modelo subyacente, el numero de tokens de entrenamiento, la composicion del dataset y el uso de tecnicas como RLHF o DPO no estan disponibles en la informacion proporcionada.

La model card indica que el adaptador fue entrenado sobre Krea 2 Raw y que las pruebas se hicieron sobre Krea 2 Turbo con 10 pasos, CFG 1, sampler Euler y resolucion 1024x1280. Se recomienda un peso de 1.0, reducible a 0.8 cuando se combina con otros LoRA. No se detalla la innovacion tecnica ni el procedimiento de captura de datos del personaje.

## Capacidades
- Generacion de imagenes text-to-image fotorrealistas de un personaje femenino ficticio consistente mediante la palabra de disparo `frejasint`.
- Control de vestuario mediante prompt (sin especificar ropa, el personaje aparece con un jersey de lana oscuro).
- Generacion de retratos en primer plano, planos medios y cuerpo completo.
- Generacion de expresiones y situacion (sonrisa, risa, expresion calmada) segun el prompt.
- Compatibilidad con Krea 2 Turbo y con MOSS Image mediante el fichero correspondiente.
- Integracion en ComfyUI (carpeta models/loras) y en flujos diffusers.
- Generacion de clips de video corto con prompts de movimiento (el widget incluye un ejemplo de 5 segundos con descripcion temporal por tramos), aunque la model card no detalla el pipeline de video empleado.

## Casos de uso
- Creacion de personaje consistente para narrativa visual: usar `frejasint` como ancla de identidad en una serie de ilustraciones o storyboards, manteniendo rasgos faciales y paleta de pelo y ojos entre escenas.
- Prototipado de concept art fotorrealista: generar variantes de vestuario y localizacion (playa, bar, calle, interior) con 10 pasos y CFG 1 para iterar rapido sobre propuestas visuales.
- Produccion de retratos publicitarios ficticios: usar la receta de primer plano con luz de ventana para generar imagenes de stock de una persona no real, evitando problemas de derechos de imagen.
- Pruebas de integracion de LoRA en pipelines propios: validar carga de adaptadores safetensors en diffusers o ComfyUI y comparar comportamiento entre Krea 2 y MOSS Image.
- Generacion de clips cortos con movimiento controlado: emplear el ejemplo de prompt temporal (tramos de 0 a 2 s, 2 a 4 s y 4 a 5 s) para animar tomas fijas de retrato.
- Experimentacion con apilado de LoRA: combinar el adaptador a peso 0.8 con otros LoRA de estilo para estudiar el efecto sobre la fidelidad del personaje.
- Docencia y demostracion de tecnicas de entrenamiento de personajes: usar la ficha y las recetas publicadas como ejemplo de configuracion de inferencia (10 pasos, CFG 1, Euler, 1024x1280).

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware
- VRAM estimada para inferencia: no disponible de forma explicita; depende del modelo base Krea-2-Turbo o MOSS Image sobre el que se cargue el adaptador, no solo de los 138-218 MB del fichero LoRA.
- GPU recomendadas: no disponible.
- Encaje en GPU de consumo: no disponible.
- Opciones de despliegue: ComfyUI (colocando el fichero en models/loras) y libreria diffusers; tambien generacion online a traves de la pagina de Civitai.
- Latencia y throughput: no disponibles; la unica referencia es la configuracion de 10 pasos, CFG 1, sampler Euler y resolucion 1024x1280 empleada en los ejemplos.

## Comparativa con modelos similares
No se dispone de datos de otros LoRA de personaje comparables en la informacion proporcionada.

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Krea-2-Freja-LoRA | LoRA sobre Krea-2-Turbo | no disponible | no disponible | sint-fyi-model-license | Hugging Face y Civitai |
| Alternativas de personaje comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias
- Contenido solo para adultos (18+): la model card declara explicitamente que todo el material es para mayores de edad y que la persona representada es ficticia.
- Prohibido su uso para representar personas reales o a menores de 18 anos, segun la licencia del autor.
- Etiqueta not-for-all-audiences: los ejemplos explicitos se alojan fuera de Hugging Face, en Civitai.
- Licencia sint-fyi-model-license con restricciones de uso comercial no detalladas en la informacion disponible; debe consultarse el fichero LICENSE.md antes de cualquier despliegue en produccion.
- Dependencia fuerte del prompt de vestuario: sin descripcion de ropa, el personaje aparece por defecto con jersey de lana oscuro, lo que puede introducir sesgo visual no deseado.
- Consistencia dependiente del peso del LoRA (1.0 recomendado, 0.8 con otros LoRA) y de la configuracion de muestreo; valores distintos pueden degradar la identidad del personaje.
- Riesgo de alucinacion visual y artefactos propio de los modelos de difusion; no hay datos cuantitativos de fidelidad publicados.
- Sin informacion sobre sesgos demograficos, idiomas de los prompts ni cobertura multilingue.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta; no hay evidencia de validacion por parte de la comunidad.

## Enlaces
- Hugging Face: https://huggingface.co/borderlessint/Krea-2-Freja-LoRA
- Modelo base: https://huggingface.co/krea/Krea-2-Turbo
- Pagina de Civitai (recetas y muestras): https://civitai.red/models/3026409
- Pagina de Civitai alternativa: https://civitai.com/models/3026409
- Licencia: LICENSE.md en el repositorio de Hugging Face
