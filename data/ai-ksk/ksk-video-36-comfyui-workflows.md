# AI-KSK/ksk-video-36-comfyui-workflows

## Resumen

AI-KSK/ksk-video-36-comfyui-workflows no es un modelo de IA, sino un repositorio de contenido educativo publicado en Hugging Face por el canal AI-KSK. Corresponde al episodio 036 de su serie de vídeos sobre ComfyUI y recoge la documentación asociada a un tutorial sobre WAN 2.2, el modelo de generación de vídeo open source de 14B parámetros, y su aceleración mediante LightX2V y SageAttention. El repositorio se creó el 10 de diciembre de 2026 y su tamaño es de 0,0 GB, ya que no contiene pesos, JSON de flujos de trabajo ni ficheros binarios: únicamente el README descriptivo.

El contenido gira en torno a tres variantes de WAN 2.2 soportadas de forma nativa por ComfyUI (texto a vídeo, imagen a vídeo y un modelo multitarea fusionado), todas de 14B parámetros, más una variante ligera de 5B que emplea el VAE de WAN 2.2 mientras las de 14B usan el VAE de WAN 2.1. El autor documenta pruebas de aceleración con LightX2V, SageAttention, TeaCache, SLG, CFG Zero Star y Enhance A Video, con resultados medidos en una plataforma en la nube (优云智算).

La relevancia del repositorio es divulgativa, no técnica en el sentido de artefacto reutilizable: ofrece una guía práctica de despliegue en la nube, comparativas de tiempo de generación según resolución y pasos, y conclusiones sobre qué combinaciones de aceleradores funcionan en cada flujo. No se distribuye ningún modelo ni flujo ejecutable, por lo que no debe confundirse con un checkpoint o un pipeline desplegable.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (el repositorio no contiene modelo; documenta WAN 2.2, un modelo de difusión para vídeo) |
| Parametros totales | no disponible (el repositorio no contiene pesos; los modelos WAN 2.2 referenciados son de 14B y 5B) |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible en el repositorio; el autor menciona Q4_K_S como opción futura para el modelo de 14B |
| Idiomas soportados | no disponible (el contenido del README está en chino; los subtítulos del vídeo incluyen portugués de Brasil, coreano, japonés y español) |
| Licencia | Apache-2.0 para el README y la documentación de AI-KSK; los modelos de terceros (WAN 2.2, LightX2V, SageAttention, etc.) se rigen por sus propias licencias |
| Formato de pesos | no disponible (el repositorio no contiene pesos; tamaño 0,0 GB) |

## Arquitectura y entrenamiento

El repositorio no incluye arquitectura ni proceso de entrenamiento propios, ya que es material divulgativo. La arquitectura descrita en el vídeo corresponde a WAN 2.2, un modelo de difusión para generación de vídeo que, según la transcripción, emplea una combinación de modelo de alta frecuencia (que define el marco general) y modelo de baja frecuencia (que rellena el detalle), gestionados por dos muestreadores K en serie: los primeros pasos se asignan a la alta frecuencia y los siguientes a la baja. ComfyUI incorporó soporte nativo para tres variantes: texto a vídeo, imagen a vídeo y un modelo multitarea que cubre ambas tareas, todas de 14B parámetros, además de una variante de 5B que usa el VAE de WAN 2.2.

En cuanto a las técnicas de aceleración documentadas, el autor prueba LightX2V (modelo de aceleración para T2V e I2V, con un LoRA específico para 2.2), SageAttention (descrito como universal y sin problemas), TeaCache y SLG (que no recomienda en texto a vídeo), CFG Zero Star y Enhance A Video (que funcionan en T2V pero rompen la generación en I2V, por lo que se desactivan en ese flujo). No se aportan datos sobre número de tokens de entrenamiento, composición del dataset ni si hubo RLHF o DPO, porque el repositorio no entrena ningún modelo.

## Capacidades

- Documentación en vídeo y texto sobre el despliegue de WAN 2.2 en ComfyUI, con soporte nativo para texto a vídeo, imagen a vídeo y un modelo multitarea fusionado.
- Guía de aceleración de inferencia con LightX2V, SageAttention, TeaCache, SLG, CFG Zero Star y Enhance A Video, con indicación de qué combinaciones funcionan en cada flujo.
- Instrucciones de despliegue en la nube mediante una imagen de 优云智算 (identificador `kykahE29TDhD`) con arranque en un solo paso de ComfyUI.
- Recomendaciones de hardware: GPU de 24 GB (serie 40) para el modelo de 5B y de 48 GB para el de 14B.
- Comparativa de tiempos de generación según resolución y número de pasos (480P/10 pasos, 720P/10 pasos, 720P/20 pasos).
- Subtítulos en cinco idiomas (portugués de Brasil, coreano, japonés y español, además del original) para el contenido audiovisual.
- No ofrece tool calling, function calling, razonamiento multi-paso, visión ni audio: no es un modelo de lenguaje.

## Casos de uso

- Aprendizaje de despliegue de WAN 2.2 en ComfyUI: el repositorio sirve como guía para poner en marcha los tres flujos nativos (T2V, I2V y multitarea) en una instancia en la nube, con la imagen preconfigurada y la orden de arranque indicada.
- Evaluación de estrategias de aceleración: un equipo que quiera reducir el coste de generación de vídeo puede consultar qué aceleradores funcionan en cada flujo y cuáles rompen la salida, evitando pruebas a ciegas.
- Planificación de hardware: las recomendaciones de 24 GB frente a 48 GB de VRAM y las mediciones de tiempo (2, 10 y 30 minutos según configuración) permiten dimensionar una instancia antes de contratarla.
- Formación de nuevos usuarios de ComfyUI: el material explica la lógica de los dos muestreadores K (alta y baja frecuencia) y el papel de cada nodo de ganancia, útil como introducción práctica.
- Referencia para creadores de contenido técnico: el formato de episodio con transcripción, subtítulos multilingües y enlaces a plataformas (Bilibili, YouTube, RunningHub) puede servir de plantilla para documentar flujos de trabajo.
- Selección de resolución y pasos según presupuesto: la comparativa 480P/10 pasos frente a 720P/10 y 720P/20 pasos permite elegir la configuración con mejor relación calidad-tiempo para un caso concreto (el autor concluye que la de 2 minutos y 121 fotogramas a 24 fps es la más rentable).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El repositorio únicamente incluye mediciones de tiempo de generación realizadas por el autor, que se recogen a continuación como referencia práctica y no como benchmark comparativo:

| Configuracion | Resolucion | Pasos | Tiempo medido |
|---|---|---|---|
| Texto a video (LightX2V + SageAttention) | 480P | 10 | 2 minutos (121 fotogramas, 24 fps, 5 s) |
| Texto a video (LightX2V + SageAttention) | 720P | 10 | 10 minutos |
| Texto a video (LightX2V + SageAttention) | 720P | 20 | 30 minutos |
| Texto a video (flujo nativo sin aceleracion) | 720P | no disponible | 30 minutos (referencia citada por el autor) |

El autor afirma una mejora de al menos el 200 % con LightX2V y SageAttention en igualdad de resolución y longitud, y cita un comentario de la comunidad según el cual el modelo de 14B tarda 5 minutos por paso en una RTX 3090. Estas cifras no están verificadas de forma independiente.

## Requisitos de hardware

- VRAM estimada: no disponible de forma oficial; el autor recomienda 24 GB (serie 40) para el modelo de 5B y 48 GB para el de 14B.
- GPU recomendadas: RTX 4090 de 24 GB para el flujo de 5B; GPU de 48 GB de la serie 40 para los flujos de 14B. El autor cita una RTX 3090 con resultados muy lentos (5 minutos por paso en 14B).
- Cabe en GPU de consumo: sí para el modelo de 5B en 24 GB; el de 14B requiere 48 GB o cuantización (el autor menciona Q4_K_S como opción no probada en ese episodio).
- Opciones de despliegue: ComfyUI con soporte nativo de WAN 2.2, imagen de 优云智算 `kykahE29TDhD` con arranque en un paso, y el entorno online RunningHub para ejecutar los flujos sin instalación local.
- Latencia y throughput: 2 minutos para 5 s de vídeo a 480P y 10 pasos; 10 minutos a 720P y 10 pasos; 30 minutos a 720P y 20 pasos (mediciones del autor en la plataforma en la nube indicada).

## Comparativa con modelos similares

No disponible. El repositorio no es un modelo y no incluye comparativas con otros sistemas; la única comparación interna es entre variantes de WAN 2.2 (5B frente a 14B, T2V frente a I2V) y entre configuraciones de aceleración.

## Limitaciones y advertencias

- El repositorio no contiene ningún modelo, peso ni flujo de trabajo JSON ejecutable: es únicamente documentación, por lo que no puede desplegarse ni evaluarse como artefacto de IA.
- Las mediciones de tiempo y las conclusiones sobre aceleradores provienen de pruebas del autor en una plataforma concreta; no hay verificación independiente ni protocolo reproducible publicado.
- Las recomendaciones de hardware y de combinaciones de aceleradores están ligadas a la versión de ComfyUI y a los modelos de terceros disponibles en la fecha del vídeo (julio de 2026 según la transcripción), y pueden quedar obsoletas.
- Los modelos de terceros (WAN 2.2, LightX2V, SageAttention, TeaCache, SLG, CFG Zero Star, Enhance A Video) se rigen por sus propias licencias y deben obtenerse por separado; la licencia Apache-2.0 del repositorio no se extiende a ellos.
- El contenido está redactado en chino y las cifras y nombres de plataformas (优云智算, RunningHub) requieren contexto para un lector hispanohablante.
- El autor declara no tener relación con los autores de los modelos, Comfy Org ni RunningHub, por lo que no hay garantía de soporte ni de actualización.
- No hay información sobre sesgos, alucinación o rendimiento multilingüe del modelo documentado, porque el repositorio no evalúa esas dimensiones.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/AI-KSK/ksk-video-36-comfyui-workflows
- Vídeo original en YouTube: https://www.youtube.com/watch?v=4T5KapexwKI
- Vídeo original en Bilibili: https://www.bilibili.com/video/BV1M78ozAEih/
- Entorno online RunningHub (mencionado en la model card, sin URL directa en la información disponible)
- Imagen de despliegue en 优云智算: identificador `kykahE29TDhD` (sin URL directa en la información disponible)
