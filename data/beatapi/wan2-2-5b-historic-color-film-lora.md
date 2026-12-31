# beatapi/wan2.2-5b-historic-color-film-lora

## Resumen

`beatapi/wan2.2-5b-historic-color-film-lora` es un adaptador LoRA de rango 64 para el modelo de generacion de video texto-a-video Wan 2.2 TI2V-5B de Wan-AI, empaquetado por el usuario beatapi. Su proposito es transferir a la generacion de video una estetica de cine en color de principios del siglo XX, inspirada en la fotografia de triple exposicion de Prokudin-Gorsky y en las placas Autochrome: tonos ocre, verdes azulados apagados, rosas suaves y grano de pelicula analogico.

El adaptador ocupa 307,57 MB en precision F16 (600 tensores, rango 64) y se distribuye junto a un flujo de trabajo listo para ComfyUI compatible con la carga de modelos de 5B. La relevancia practica es que permite obtener ese look historico con un modelo base de 5B que, segun el autor, se ejecuta en GPU de consumo de 12 a 16 GB, sin necesidad de reentrenar ni de usar modelos de mayor tamano.

Se trata de un artefacto de estilo muy especifico y de publicacion reciente (31 de diciembre de 2026), sin metricas de uso ni evaluaciones publicadas hasta la fecha.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador de bajo rango) sobre un modelo de difusion para texto-a-video; modelo base Wan-AI/Wan2.2-TI2V-5B |
| Parametros totales | No aplica como modelo independiente; adaptador de rango 64 con 600 tensores y 307,57 MB en F16. El modelo base tiene 5B parametros |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No disponible (el modelo base procesa texto y video; no se declara ventana de contexto) |
| Tipos de cuantizacion | Pesos del adaptador en F16; no se documentan otras precisiones. Las cuantizaciones aplicables dependen del modelo base |
| Idiomas soportados | No disponible (el prompt de ejemplo y las etiquetas estan en ingles) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (`HSTcolorWan225b_000002000.safetensors`) |

## Arquitectura y entrenamiento

El artefacto es un LoRA de rango 64 aplicado como adaptador sobre el modelo Wan 2.2 TI2V-5B, un generador de video texto/imagen-a-video de la familia Wan 2.2 con 5.000 millones de parametros. El LoRA se inyecta en las capas del modelo base mediante el nodo `LoraLoaderModelOnly` en ComfyUI o mediante los cargadores de LoRA de `diffusers`; no modifica la arquitectura del modelo base, solo desplaza sus pesos en las proyecciones adaptadas.

El punto de control publicado corresponde al paso 2000 (`step-2000`) de un ajuste fino sobre fotografia en color de principios del siglo XX con estetica de triple exposicion (Prokudin-Gorsky y Autochrome). El prompt de activacion documentado es `HST style HD film, early 1900s`. No se detallan en la informacion disponible el numero de imagenes o clips del conjunto de entrenamiento, los hiperparametros de entrenamiento ni si hubo fases de refinamiento adicionales.

Segun la propia model card, los pesos originales de rango 64 pertenecen a `AlekseyCalvin/HSToric_Color_Wan2.2_5B_LoRA_BySilverAgePoets` y fueron reempaquetados por BeatAPI con verificacion SHA-256 (prefijo `bca62a4f1cc5...`) y un flujo de trabajo de ComfyUI para el modelo de 5B.

## Capacidades

- Generacion de video texto-a-video con estetica de pelicula en color historica (paleta ocre, verde azulado apagado, rosa suave y grano analogico) al aplicar el prompt de activacion `HST style HD film, early 1900s`.
- Control de la intensidad del estilo mediante la fuerza del LoRA: el autor recomienda 0,8-1,0 (0,9 por defecto) y bajar a 0,65 para un etalonaje vintage sutil sobre sujetos modernos.
- Generacion en formato cinematografico nativo del modelo base: 1280x704 y 121 fotogramas a 24 fps.
- Integracion directa en ComfyUI mediante el archivo `workflow_comfyui.json`, con el nodo `LoraLoaderModelOnly` ya conectado al cargador oficial de Wan 2.2 5B TI2V.
- Compatibilidad declarada con la libreria `diffusers` y el formato `safetensors`.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, vision, audio ni multilingueismo mas alla del prompt en ingles.

## Casos de uso

- Reconstruccion estilizada de archivo historico: generar planos de lugares, oficios o escenarios de principios del siglo XX con la paleta Autochrome para documentales, exposiciones o piezas de museo, usando el prompt de activacion y los ajustes recomendados (CFG 4,0-5,0 y 20-30 pasos).
- Produccion de cabeceras y cortinillas para cine o television: crear clips de 121 fotogramas a 24 fps y 1280x704 con grano analogico coherente para secuencias de apertura o transiciones de epoca.
- Etalonaje generativo en lugar de postproduccion: aplicar un grado de color vintage a material moderno reduciendo la fuerza del LoRA a 0,65, sin pasar por un pipeline de correccion de color tradicional.
- Prototipado rapido de escenas para guion y previsualizacion: iterar sobre prompts como los tres ejemplos documentados (muelle con barco de vapor, plaza con tranvia, ferrocarril de montana) en una GPU de consumo de 12-16 GB antes de comprometer un rodaje.
- Contenido editorial y publicitario de tematica retro: portadas, anuncios o piezas de redes con una identidad visual coherente, aprovechando que el estilo se controla con un unico prompt y un escalar de fuerza.
- Generacion de video en la nube sin GPU local: la model card documenta el uso de las API Wan 3.0 y Muse Video 2 de BeatAPI para obtener 720p/1080p estilizado por HTTP, con un ejemplo en Python de creacion de tarea y sondeo de estado.
- Flujos de trabajo reproducibles en ComfyUI: el JSON incluido permite compartir una configuracion exacta (LoRA, pasos, CFG, resolucion y fotogramas) entre equipos, lo que facilita la consistencia entre distintos operadores.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no se publica una cifra exacta; el autor indica que el modelo base Wan 2.2 5B TI2V con este LoRA se ejecuta en una unica GPU de consumo de 12-16 GB con 20-30 pasos y CFG 4,0-5,0.
- El adaptador en si ocupa 307,57 MB en F16, por lo que el coste adicional de memoria respecto al modelo base es pequeno.
- GPU recomendadas: no se enumeran modelos concretos; la referencia es el rango de 12-16 GB (por ejemplo, RTX 3060 de 12 GB, RTX 4070 Ti de 12 GB, RTX 4080 de 16 GB, RTX 4090 de 24 GB). No se mencionan A100 ni H100.
- Caben en GPU de consumo segun la propia model card, siempre que se cumpla el rango de 12-16 GB indicado.
- Opciones de despliegue documentadas: ComfyUI (con el `workflow_comfyui.json` incluido y el nodo `LoraLoaderModelOnly`) y `diffusers`. No se documentan vLLM, llama.cpp, Ollama ni TGI, ya que no son aplicables a un modelo de difusion de video.
- Latencia y throughput: no disponibles. La unica referencia temporal implícita es un sondeo de hasta 120 iteraciones con espera de 8 segundos por defecto en el ejemplo de la API en la nube, que no describe el rendimiento local.
- Salida nativa esperada: 1280x704, 121 fotogramas a 24 fps (unos 5 segundos de video).

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto / resolucion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| beatapi/wan2.2-5b-historic-color-film-lora | LoRA sobre Wan 2.2 TI2V-5B | Adaptador rango 64 (307,57 MB); base 5B | 1280x704, 121 fotogramas a 24 fps (recomendado) | Apache-2.0 | Hugging Face (0 descargas, 0 likes) |
| Wan-AI/Wan2.2-TI2V-5B | Modelo base texto/imagen-a-video | 5B | Configurable; nativo 1280x704 | No disponible en la informacion | Hugging Face, modelo oficial |
| AlekseyCalvin/HSToric_Color_Wan2.2_5B_LoRA_BySilverAgePoets | LoRA original de estilo historico | Rango 64 (pesos originales) | Sujeto al modelo base | No disponible en la informacion | Hugging Face |
| Wan 3.0 API / Muse Video 2 API (BeatAPI) | Servicio de video en la nube | No aplica (API) | 720p/1080p, duracion configurable (ejemplo de 5 s) | Comercial, por clave de API | Servicio gestionado |

No se dispone de datos de rendimiento comparados entre estas alternativas en la informacion proporcionada.

## Limitaciones y advertencias

- Repositorio sin validacion de la comunidad: 0 descargas y 0 likes en el momento de la consulta; se publico y actualizo el 31 de diciembre de 2026, con apenas 16 segundos entre creacion y ultima actualizacion.
- El adaptador es un repackaging: los pesos originales proceden de `AlekseyCalvin/HSToric_Color_Wan2.2_5B_LoRA_BySilverAgePoets`. Conviene verificar la procedencia y la licencia de los pesos originales, que no se detalla.
- Especializacion muy estrecha: fuera del dominio de pelicula historica en color, el LoRA puede degradar la fidelidad al prompt original o imponer un etalonaje no deseado; el autor sugiere bajar la fuerza a 0,65 para mitigarlo, pero no hay evaluaciones objetivas.
- Riesgo de alucinacion visual y de artefactos propios de los modelos de difusion de video: no existen metricas publicadas de consistencia temporal, fidelidad al prompt ni calidad percibida.
- Dependencia estricta del modelo base: solo es valido con `Wan-AI/Wan2.2-TI2V-5B`; no funciona con otras variantes de Wan 2.2 ni con otros modelos.
- No se documentan idiomas soportados; los ejemplos y el prompt de activacion estan en ingles, y no hay datos sobre el comportamiento con prompts en castellano.
- No se declara nada sobre sesgos: el estilo evoca la fotografia de principios del siglo XX, epoca con sesgos de representacion notables, que pueden heredarse en las salidas.
- Licencia Apache-2.0 declarada para el repositorio, pero sin informacion sobre terminos de los pesos originales ni sobre el uso comercial de las salidas generadas.
- Las referencias a las API de pago de BeatAPI presentes en la model card son material promocional del autor; no son requisito para el uso local y no se han verificado.
- Al ser un LoRA y no un modelo completo, no se puede cuantizar de forma independiente: las opciones de cuantizacion dependen exclusivamente del modelo base.

## Enlaces

- Hugging Face: https://huggingface.co/beatapi/wan2.2-5b-historic-color-film-lora
- Modelo base: https://huggingface.co/Wan-AI/Wan2.2-TI2V-5B
- Pesos originales del LoRA: https://huggingface.co/AlekseyCalvin/HSToric_Color_Wan2.2_5B_LoRA_BySilverAgePoets
- API Wan 3.0 (BeatAPI): https://beatapi.io/wan-3-0-api
- API Muse Video 2 (BeatAPI): https://beatapi.io/muse-video-2-api
- Claves de API (BeatAPI): https://beatapi.io/dashboard/apikeys
