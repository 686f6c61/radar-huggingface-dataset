# endercat-ai/endercat-2

## Resumen

EnderCat 2 (Beta) es un paquete de despliegue publicado por endercat-ai en Hugging Face bajo el identificador `endercat-ai/endercat-2`. No se trata de un modelo generativo con pesos propios, sino de un envoltorio (wrapper) de API construido sobre un backend de generacion de video LTX-2.5 que el operador debe configurar de forma externa. El repositorio contiene el handler personalizado para Hugging Face Inference Endpoints, un cliente Python, la configuracion y un GIF de marca de agua animada; no incluye los pesos de LTX-2.5.

El proposito del paquete es ofrecer una capa de orquestacion que convierte peticiones de texto (o texto mas imagen de referencia) en videos de 10 o 15 segundos con audio sincronizado, encadenando clips de cinco segundos generados por el backend LTX-2.5. Cada clip se genera a partir del ultimo fotograma del anterior, lo que proporciona continuidad visual entre segmentos. El resultado se concatena con FFmpeg y se le superpone una marca de agua animada que forma parte de los pixeles exportados.

La relevancia del proyecto es limitada y de caracter experimental: se etiqueta explicitamente como beta, con capacidad restringida y un limite global de 30 videos por dia natural (UTC) gestionado mediante una base de datos SQLite compartida. No es un checkpoint de proposito general ni un modelo que pueda ejecutarse localmente sin un servicio LTX-2.5 independiente. La licencia no esta declarada en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No aplica (wrapper de API sobre backend LTX-2.5; el repositorio no contiene pesos) |
| Parametros totales | No disponible (no se distribuyen pesos) |
| Parametros activos | No disponible |
| Longitud de contexto | No aplica; limite de prompt de 1.000 caracteres |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | No disponible |
| Formato de pesos | No aplica (handler Python, cliente y GIF de marca de agua; sin safetensors ni GGUF) |

## Arquitectura y entrenamiento

El repositorio no contiene un modelo entrenado. Se trata de un bundle de despliegue que implementa un handler personalizado para Hugging Face Inference Endpoints. La logica del handler consiste en: recibir un prompt de hasta 1.000 caracteres, dividir la duracion solicitada (solo 10 o 15 segundos) en segmentos de cinco segundos (dos clips para 10 s, tres para 15 s), invocar al servicio LTX-2.5 configurado mediante variables de entorno (`LTX_API_URL`, `LTX_API_TOKEN`, `LTX_API_KEY`) y encadenar los clips pasando el ultimo fotograma de cada uno como imagen de referencia al siguiente.

El contrato con el backend exige que el servicio LTX-2.5 acepte peticiones `POST` en JSON con los campos `prompt`, `duration_seconds`, `generate_audio` y opcionalmente `reference_image_base64`, y que devuelva un MP4 de seis segundos con audio en forma de `video_base64` o `video_url`. El handler recorta cada segmento a exactamente cinco segundos, extrae el ultimo fotograma y concatena los clips con FFmpeg, superponiendo la marca de agua animada (fondo verde neon eliminado por keying, con saltos a posicion aleatoria cada dos segundos aproximadamente). No se documenta ningun proceso de entrenamiento, dataset, RLHF ni innovacion tecnica propia; toda la capacidad generativa reside en el servicio LTX-2.5 externo.

## Capacidades

- Generacion de video a partir de texto (text-to-video) con duraciones de 10 o 15 segundos.
- Generacion de video a partir de texto mas imagen de referencia (image-to-video), usando el parametro `reference_image_path` del cliente.
- Generacion de audio sincronizado con cada clip, solicitado al backend LTX-2.5.
- Encadenamiento de clips con continuidad visual mediante el ultimo fotograma como referencia.
- Concatenacion y postprocesado con FFmpeg, incluida la superposicion de marca de agua animada.
- Control de cuota global diaria (30 videos por dia UTC) mediante SQLite.
- Cliente Python (`EnderCat2Client`) para integracion desde aplicaciones.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso.
- No se documentan capacidades multilingues; el limite es de 1.000 caracteres por prompt.

## Casos de uso

- Generacion de clips promocionales cortos: el paquete permite producir videos de 10 o 15 segundos con audio a partir de un prompt descriptivo, adecuado para teasers de producto o redes sociales, siempre que se configure un backend LTX-2.5 operativo.
- Animacion de personajes a partir de una imagen: usando `reference_image_path`, se puede generar un video partiendo de un diseno de personaje, util para prototipos de animacion o avatares.
- Pruebas de concepto de pipelines text-to-video: el handler sirve como capa de orquestacion para validar integraciones de generacion de video con audio antes de invertir en infraestructura propia.
- Demostraciones internas con marca de agua: la marca de agua animada incorporada en los pixeles permite distribuir resultados de prueba sin riesgo de que se elimine facilmente, lo que encaja en entornos de evaluacion cerrados.
- Integracion en aplicaciones moviles o web mediante el cliente Python: el cliente permite invocar el endpoint desde un backend de aplicacion, manteniendo el token de Hugging Face fuera del cliente final.
- Generacion por lotes con cuota controlada: el limite global de 30 videos diarios y la base de datos SQLite facilitan despliegues de bajo volumen con control de consumo, por ejemplo para un equipo pequeno que evalua la calidad del backend LTX-2.5.
- Prototipado de anuncios cortos con audio: la solicitud de audio sincronizado por clip permite explorar videos con banda sonora sin montaje manual.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica al repositorio, que no contiene pesos; el consumo de GPU depende del servicio LTX-2.5 externo, no documentado.
- GPU recomendadas: no disponibles para el wrapper; el backend LTX-2.5 requerira su propia infraestructura, no especificada.
- Cabe en GPU de consumo: no determinado; el handler en si no ejecuta inferencia, pero el backend externo puede requerir GPU dedicada.
- Opciones de despliegue: Hugging Face Inference Endpoints con handler personalizado (`handler.py`), imagen de contenedor con `ffmpeg` y `ffprobe` en PATH, almacenamiento persistente montado en `/data` para la base de datos SQLite, y una sola replica para mantener el contador global. ZeroGPU no es un runtime adjunto a un repositorio de modelo; si se requiere, necesita un Space como host de ejecucion.
- Latencia y throughput estimados: no disponibles; dependen del backend LTX-2.5 y del encadenamiento de dos o tres clips por peticion.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| EnderCat 2 (Beta) | No aplica (wrapper) | Prompt de 1.000 caracteres | No disponible | No disponible | Repositorio Hugging Face con handler; requiere backend LTX-2.5 externo |
| LTX-2.5 (backend subyacente) | No disponible | No disponible | No disponible | No disponible | Servicio externo configurable; no incluido en este repositorio |
| Alternativas text-to-video de codigo abierto | No disponible | No disponible | No disponible | No disponible | No disponible en la informacion proporcionada |

No se dispone de datos suficientes para establecer una comparativa cuantitativa con modelos de la misma categoria.

## Limitaciones y advertencias

- No es un modelo de proposito general ni un checkpoint con pesos: sin un servicio LTX-2.5 configurado, el repositorio no genera video.
- Estado beta con capacidad intencionalmente limitada; el autor lo describe como software beta, no como prototipo ni modelo general.
- Limite global de 30 videos por dia UTC compartido por todo el despliegue, no por usuario.
- Solo admite duraciones de 10 y 15 segundos y prompts de hasta 1.000 caracteres.
- La marca de agua animada forma parte de los pixeles exportados y el cliente no puede desactivarla.
- Requiere FFmpeg y FFprobe en el contenedor y almacenamiento persistente en `/data` para que la cuota sobreviva a reinicios.
- Se recomienda una sola replica; escalar horizontalmente rompe el contador SQLite global.
- El token del endpoint debe mantenerse en el backend de la aplicacion; nunca embebido en apps publicas.
- La licencia no esta declarada, por lo que el uso comercial queda sin marco claro; deben revisarse los terminos del servicio LTX-2.5 antes de desplegar.
- No se documentan sesgos, riesgos de alucinacion ni idiomas soportados; el comportamiento generativo depende enteramente del backend externo.
- ZeroGPU no puede adjuntarse directamente al repositorio de modelo; requiere un Space como host.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/endercat-ai/endercat-2
- No se han encontrado en la informacion proporcionada enlaces adicionales a papers, blogs, repositorios o demos.
