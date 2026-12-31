# beatapi/qwen-image-2.1-anime-consistency-lora

## Resumen

`beatapi/qwen-image-2.1-anime-consistency-lora` es un LoRA de rango 32 para consistencia de personajes anime sobre el modelo base `Qwen/Qwen-Image-2.1`, publicado por beatapi el 31 de diciembre de 2026. Resuelve un problema concreto de los flujos de generación de imágenes con personajes recurrentes: mantener estables el peinado, los ojos, el vestuario y el entintado (lineart) entre distintos ángulos, expresiones y escenas, algo que los modelos de difusión genéricos degradan cuando se eliminan referencias directas de la imagen de entrada.

El adaptador se entrenó sobre hojas de personaje de cuatro vistas y referencias multi-expresión, y se distribuye empaquetado con los pesos en BF16 verificados por SHA-256 (448 tensores, 160,06 MB) junto con un flujo de trabajo oficial para ComfyUI (`workflow_comfyui.json`) que enlaza el nodo `LoraLoaderModelOnly` al subgrafo cargador de Qwen-Image-2.1. El repositorio ocupa 0,2 GB y se publica bajo licencia Apache-2.0, lo que permite uso comercial sin restricciones adicionales.

Es relevante ahora porque el pipeline `image-to-image` de Qwen-Image-2.1 admite hasta 10 imágenes de referencia más PNG/WebP con transparencia, y este LoRA aporta la capa de identidad necesaria para explotar esa capacidad en producción (ilustración editorial, storyboards, merchandising, doblaje visual). El modelo no tiene aún descargas ni «likes» registrados en Hugging Face, por lo que su validación comunitaria es inexistente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (Low-Rank Adaptation) sobre el modelo de difusion Qwen-Image-2.1; rango 32, 448 tensores |
| Parametros totales | No disponible (adaptador de 160,06 MB en BF16; el modelo base no reporta parametros en la informacion) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo de imagen; ventana de prompt no especificada) |
| Tipos de cuantizacion | Pesos del adaptador en BF16; cuantizaciones del modelo base no disponibles |
| Idiomas soportados | No disponibles (prompts en ingles en los ejemplos de la model card) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (`Qwen2.1_Anime_consistency.safetensors`), BF16, SHA-256 `0c171eb802ea...` |

## Arquitectura y entrenamiento

El artefacto es un adaptador LoRA de rango 32 que se inyecta sobre el modelo de difusión Qwen-Image-2.1. Según la model card, se entrenó con hojas de personaje anime de cuatro vistas y referencias multi-expresión, con el objetivo de fijar identidad de personaje (cabello, ojos, vestuario y lineart) a lo largo de ángulos y escenas. El autor lo presenta como una alternativa ligera de 160 MB frente a un ajuste completo del modelo base.

El paquete incluye un flujo de trabajo oficial de ComfyUI (`workflow_comfyui.json`) con el nodo `LoraLoaderModelOnly` ya conectado al subgrafo cargador de Qwen-Image-2.1. La model card documenta ajustes de inferencia recomendados: fuerza del LoRA entre 0,75 y 0,9 (0,85 por defecto), sampler Euler con `FlowMatchEulerDiscreteScheduler` en modo `simple`, 28 pasos y CFG 4,0, y resolución de 1024×1024 o 1280×832. No se detallan volumen de datos, composición del dataset, número de pasos de entrenamiento ni si hubo etapas de RLHF o DPO.

## Capacidades

- Generacion y edicion de imagenes en estilo anime con consistencia de personaje entre vistas y expresiones.
- Edicion imagen a imagen (pipeline `image-to-image`) con encuadre de referencia que no obstruya al personaje.
- Conservacion de lineart y sombreado cel (cel shading) segun los ajustes recomendados.
- Integracion directa en ComfyUI mediante el flujo de trabajo incluido y en Diffusers por declaracion de libreria.
- Soporte de referencias multiples del modelo base: hasta 10 imagenes de referencia y PNG/WebP con transparencia opcional.
- Prompts en ingles documentados con ejemplos (retrato, perfil de accion, plano de tres cuartos).

## Casos de uso

- **Hojas de personaje para produccion**: generar vistas frontal, lateral y trasera de un mismo personaje a partir de una referencia, manteniendo cabello, ojos y vestuario gracias al entrenamiento sobre sheets de cuatro vistas.
- **Storyboards y animaticos**: producir fotogramas consecutivos en los que el personaje mantiene identidad entre poses, encuadres y escenarios de iluminacion distintos, con una fuerza de LoRA de 0,75–0,9 para no bloquear la pose.
- **Edicion de ilustracion existente**: aplicar retoques (cambio de fondo, expresion, vestuario) mediante image-to-image sin rehacer la imagen desde cero, aprovechando la ventana de 1024×1024 o 1280×832.
- **Merchandising y productos derivados**: generar variantes del personaje en distintos encuadres y formatos a partir de una referencia aprobada, reduciendo la deriva visual entre lotes.
- **Prototipado de personajes para videojuegos o novelas visuales**: iterar expresiones y angulos con un flujo ComfyUI reproducible antes de pasar a modelado 3D o arte final.
- **Generacion por lotes en pipelines creativos**: automatizar carpetas de imagenes con el mismo personaje usando el `workflow_comfyui.json` como plantilla y el nodo `LoraLoaderModelOnly` para cargar el adaptador.
- **Acceso sin GPU local**: usar la API de BeatAPI para generar o editar con referencias multiples (hasta 10 imagenes) cuando no se dispone de equipo de inferencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma directa; el adaptador ocupa 160,06 MB en BF16 y se suma al modelo base Qwen-Image-2.1, cuyo requisito de VRAM no aparece en la informacion disponible.
- GPU recomendadas: no disponible (la model card no enumera GPU objetivo ni valores de memoria).
- Encaje en GPU de consumo: no disponible; la model card ofrece como alternativa la API en la nube de BeatAPI para ejecutar sin GPU local.
- Opciones de despliegue: ComfyUI (flujo `workflow_comfyui.json` incluido, con `LoraLoaderModelOnly`), Diffusers (libreria declarada), y la API de BeatAPI (`/v1/images/tasks`, modelo `qwen-image-2.1`, con sondeo de estado y campo `poll_after_seconds`).
- Latencia y throughput estimados: no disponibles; la API devuelve `poll_after_seconds` (5 s por defecto en el ejemplo) para el sondeo asincrono de tareas.

## Comparativa con modelos similares

No hay en la informacion proporcionada datos de rendimiento ni especificaciones de modelos comparables, por lo que la comparativa cuantitativa no esta disponible. Las unicas referencias al ecosistema en la model card son el modelo base `Qwen/Qwen-Image-2.1`, los pesos originales `WarmBloodAban/Qwen-Image-2.1-LoRAs` de los que este paquete deriva, y los endpoints `qwen-image-2.1` y `qwen-image-3-5` de BeatAPI, sin cifras asociadas.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la informacion proporcionada; al tratarse de un LoRA entrenado sobre arte anime, la composicion del dataset determina sesgos de estilo que no se han documentado.
- Riesgo de alucinacion: en modelos de difusion se manifiesta como deriva de identidad (cambio de color de pelo, ojos o ropa) cuando se baja la fuerza del LoRA o el encuadre de referencia queda obstruido; la model card recomienda mantener 0,75–0,9 para evitar que el LoRA bloquee la pose.
- Limitaciones de contexto o idioma: no se especifican idiomas soportados; los prompts documentados estan en ingles. No se informa de longitud de prompt maxima.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero los pesos derivan de `WarmBloodAban/Qwen-Image-2.1-LoRAs` y del modelo base Qwen-Image-2.1; conviene verificar la licencia del base y de los pesos originales antes de redistribuir.
- Validacion: 0 descargas y 0 «likes» en el momento de la consulta; no hay evaluacion independiente que confirme la consistencia anunciada.
- Repositorio con actualizacion de 6 segundos respecto a la creacion (31/12/2026 05:09:33 a 05:09:39), lo que indica publicacion inicial sin historial de mantenimiento.
- Prompts del ejemplo incluyen descripciones largas y especificas; no se documenta comportamiento con prompts cortos o negativos.

## Enlaces

- Hugging Face: https://huggingface.co/beatapi/qwen-image-2.1-anime-consistency-lora
- Modelo base: https://huggingface.co/Qwen/Qwen-Image-2.1
- Pesos originales citados: https://huggingface.co/WarmBloodAban/Qwen-Image-2.1-LoRAs
- API Qwen Image 2.1 de BeatAPI: https://beatapi.io/qwen-image-2-1-api
- API Qwen Image 3.5 de BeatAPI: https://beatapi.io/qwen-image-3-5-api
- Creacion de claves de API: https://beatapi.io/dashboard/apikeys
