# hex-community/flux2-klein-4b

## Resumen

FLUX.2 [klein] 4B es un modelo de difusion texto-a-imagen y edicion de imagenes desarrollado originalmente por Black Forest Labs. Esta ficha concreta, publicada por hex-community, no es el modelo original sino una conversion del mismo al contenedor HNF v10 para el motor Héctor, un runtime de inferencia local escrito en C++/CUDA. La conversion preserva los pesos bajo licencia Apache 2.0 y anade cuantizaciones especificas (HQ44 y HQ8) pensadas para GPUs de consumo.

El modelo base combina un text encoder basado en Qwen3 (recortado a las 27 capas que el pipeline realmente lee) con un transformer de difusion (DiT) y un VAE en FP16. La pipeline genera imagenes en 4 pasos, lo que reduce drasticamente el coste computacional frente a modelos de difusion de 20-50 pasos, y admite tanto generacion desde prompt como edicion a partir de una imagen de referencia.

La relevancia de esta publicacion es practica: ofrece dos variantes cuantizadas que caben en GPUs de 8 GB y 12 GB respectivamente, con latencias medidas de 2,1 a 3,9 segundos por imagen de 1024x1024 segun hardware, manteniendo una calidad visual equivalente a los pesos FP16 originales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Difusion (DiT) con text encoder Qwen3 recortado a 27 capas y VAE en FP16 |
| Parametros totales | no disponible (el modelo base se denomina 4B) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | HQ44 (text encoder y bloques DiT en HQ44, resto del DiT en HQ8, VAE en FP16); HQ8 (text encoder y DiT en HQ8, VAE en FP16) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | HNF v10 (contenedor del motor Héctor) |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura de difusion con transformer (DiT) como generador principal, acompanado de un text encoder Qwen3 y un VAE. La conversion al formato HNF v10 recorta el text encoder a las 27 capas que el pipeline utiliza, renombra y reempaqueta los tensores, y cuantiza los pesos del text encoder y del transformer a HQ8 o HQ44. El tokenizer, la plantilla de chat y los ajustes del pipeline quedan embebidos en el propio archivo HNF.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo fases de RLHF o DPO en el modelo original. La innovacion destacable de esta publicacion es la propia conversion: permite ejecutar un modelo de difusion FLUX.2 en 4 pasos sobre GPUs de consumo mediante un runtime C++/CUDA especializado, con cuantizaciones calibradas para minimizar la perdida de calidad perceptible. El autor advierte que, como en cualquier cambio de pesos en un modelo de difusion, una misma semilla puede producir una composicion ligeramente distinta respecto a los pesos originales.

## Capacidades

- Generacion de imagenes texto-a-imagen a partir de un prompt descriptivo.
- Edicion de imagenes a partir de una foto de referencia mediante instrucciones en lenguaje natural (por ejemplo, cambiar el color de un coche o el fondo).
- Generacion en 4 pasos de difusion, lo que reduce la latencia frente a pipelines de mas pasos.
- Soporte de resoluciones cuadradas de 1024x1024 y edicion de imagenes con relaciones de aspecto no cuadradas (por ejemplo, 1376x592).
- Ejecucion local en GPUs de consumo gracias a las cuantizaciones HQ44 y HQ8.
- No se documentan capacidades de tool calling, agentes, vision de entrada mas alla de la imagen de referencia, audio ni modo de razonamiento explicito.

## Casos de uso

- Generacion de ilustraciones para prototipado rapido: con 2,1 segundos por imagen de 1024x1024 en una GPU de 8 GB, el modelo permite iterar sobre variaciones de un prompt en tiempo casi interactivo durante el diseno de conceptos.
- Edicion de fotografia de producto: la variante HQ44 puede modificar el color o el entorno de una foto de referencia (por ejemplo, cambiar el color de un coche y situarlo en una carretera nevada) en 2,8 segundos, lo que encaja en flujos de retoque semi-automatico.
- Generacion de assets para videojuegos o entornos 3D: la baja latencia y el soporte de edicion permiten producir variantes de texturas o conceptos a partir de una imagen base sin salir de una estacion de trabajo con GPU de consumo.
- Creacion de contenido para redes sociales y marketing: el modelo genera imagenes cuadradas de 1024x1024 en pocos segundos, adecuado para producir borradores visuales en lote sobre hardware modesto.
- Investigacion en difusion y cuantizacion: al estar empaquetado en HNF v10 con cuantizaciones HQ8 y HQ44, sirve como banco de pruebas para estudiar el impacto de la cuantizacion en modelos de difusion de 4 pasos.
- Despliegue en entornos con recursos limitados: la variante HQ44 esta pensada para GPUs de 8 GB, lo que permite ejecutar un modelo FLUX.2 en estaciones de trabajo sin GPUs de datacenter.
- Edicion asistida de imagenes en pipelines locales: la capacidad de tomar una foto de referencia y aplicar instrucciones textuales permite integrar el modelo en herramientas de escritorio de edicion por lenguaje natural.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor unicamente reporta latencias medidas con el motor Héctor:

| Configuracion | Hardware | Resolucion | Tiempo |
|---|---|---|---|
| HQ8 | RTX 4070 Ti | 1024x1024 | 2,6 s |
| HQ8 | RTX 2080 Ti | 1024x1024 | 3,9 s |
| HQ44 (con text encoder cargado) | GPU de 8 GB (unos 7,3 GB de VRAM libre) | 1024x1024 | 2,1 s |
| HQ44 (recargando text encoder) | GPU de 8 GB | 1024x1024 | 3,4 s |
| HQ44 | GPU de 8 GB | Edicion de foto 1376x592 | 2,8 s |

Las mediciones se realizaron con 4 pasos de difusion y, a partir de la segunda imagen, con todos los componentes cargados en memoria.

## Requisitos de hardware

- VRAM estimada: unos 7,3 GB libres para la variante HQ44 (pensada para GPUs de 8 GB) y 12 GB o mas para la variante HQ8.
- GPU recomendadas: RTX 4070 Ti y RTX 2080 Ti para HQ8; cualquier GPU con al menos 8 GB de VRAM para HQ44.
- Cabe en GPUs de consumo: si, tanto en tarjetas de 8 GB (HQ44) como de 12 GB o superiores (HQ8).
- Opciones de despliegue: motor Héctor (C++/CUDA), compilado desde la rama `main` del repositorio, que incorporo soporte para FLUX.2 el 2026-12-06. No se documentan otros runtimes (vLLM, llama.cpp, Ollama, TGI) para este formato HNF.
- Latencia y throughput: 2,1-3,9 segundos por imagen de 1024x1024 en los hardware medidos; 2,8 segundos para editar una foto de 1376x592 con HQ44.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones comparables en la informacion proporcionada para establecer una comparativa rigurosa con otros modelos de difusion. La unica referencia disponible es el modelo base original, black-forest-labs/FLUX.2-klein-4B, del que esta publicacion es una conversion cuantizada:

| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| hex-community/flux2-klein-4b (HQ44/HQ8) | no disponible (base 4B) | no disponible | Apache 2.0 | HNF v10 | Hugging Face |
| black-forest-labs/FLUX.2-klein-4B | 4B (segun denominacion) | no disponible | Apache 2.0 | no disponible | Hugging Face |

## Limitaciones y advertencias

- La conversion no anade ningun filtro propio de contenido; Black Forest Labs recomienda a los desplegadores del modelo 4B filtrar contenido NSFW y material protegido tanto en entradas como en salidas.
- Al cambiar los pesos de un modelo de difusion, una misma semilla puede producir composiciones ligeramente distintas respecto al modelo original, aunque la calidad sea equivalente a ojo.
- El formato HNF v10 esta atado al motor Héctor; no es un formato estandar y requiere compilar el runtime desde la rama `main`.
- No se documentan idiomas soportados, sesgos conocidos ni tasas de alucinacion; al ser un modelo de generacion de imagenes, el riesgo principal es la generacion de contenido no deseado o inexacto respecto al prompt.
- La licencia Apache 2.0 permite uso comercial, pero se deben respetar las notas de uso responsable y la politica de uso del modelo original.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validacion de la comunidad sobre esta conversion concreta.
- No se dispone de informacion sobre el numero de parametros exactos, la longitud de contexto del text encoder ni la composicion del dataset de entrenamiento.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/hex-community/flux2-klein-4b
- Modelo base original: https://huggingface.co/black-forest-labs/FLUX.2-klein-4B
- Motor Héctor: https://github.com/andres-agv/Hector-engine-v1.1
