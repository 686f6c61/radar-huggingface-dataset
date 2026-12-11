# Astroko/AERIUM-App

## Resumen

AERIUM-App es un paquete de aplicacion distribuido a traves de Hugging Face por el desarrollador Astroko. No se trata de un modelo de lenguaje independiente, sino de un simulador de gestion de aerolineas llamado AERIUM 5.3 que integra varios adaptadores LoRA sobre modelos base de la familia Qwen3 para distintas funciones: redaccion de articulos periodisticos, seleccion de acciones operativas y chat general. La distribucion se realiza como binarios compilados para Windows AMD64 (ZIP de aproximadamente 6,9 GB) y Android 14+ ARM64 (APK de aproximadamente 2 GB).

El componente de IA se articula en tres piezas: un LoRA sobre Qwen3-1.7B entrenado con 200 elementos fundamentados en informes oficiales y 600 ejemplos de instrucciones para la redaccion de articulos; un LoRA separado sobre Qwen3.5-0.8B que selecciona acciones permitidas por el motor del simulador; y un modelo de chat general de 4B en PC y 2B en telefono/web. El repositorio ocupa 10,9 GB e incluye pesos fusionados y cuantizados, ademas de los avisos de licencia Apache-2.0 y las notas MIT de llama.cpp.

La relevancia de esta ficha es limitada desde el punto de vista de la investigacion en IA: se trata de un producto de aplicacion cerrado con documentacion escasa, sin resultados de benchmarks publicados y con cero descargas en el momento de la consulta. Resulta util, eso si, como ejemplo de integracion de LoRA de Qwen3 en un simulador de escritorio y movil con inferencia local.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA sobre modelos base Qwen3 (transformer); arquitectura exacta de los adaptadores no disponible |
| Parametros totales | No disponible como cifra unica; componentes: LoRA sobre Qwen3-1.7B, LoRA sobre Qwen3.5-0.8B, modelos de chat de 4B (PC) y 2B (telefono/web) |
| Parametros activos | No aplica (no se documenta como MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Pesos fusionados y cuantizados; esquemas concretos no disponibles |
| Idiomas soportados | Coreano (ko) |
| Licencia | Apache-2.0 (incluye avisos MIT de llama.cpp) |
| Formato de pesos | Pesos fusionados y cuantizados empaquetados dentro de binarios de aplicacion; formato de fichero individual no disponible |

## Arquitectura y entrenamiento

La informacion disponible no describe la arquitectura interna de los adaptadores mas alla de que son LoRA sobre modelos Qwen3 y Qwen3.5. El LoRA de redaccion de articulos se entreno sobre 200 elementos fundamentados en informes oficiales mas 600 ejemplos de instrucciones, segun la model card. El LoRA de operaciones selecciona acciones permitidas por el motor del simulador. No se especifican el numero de tokens de entrenamiento, la composicion detallada del dataset, ni si se aplicaron tecnicas de RLHF o DPO.

La model card advierte explicitamente que los ejemplos de entrenamiento y los resumenes fueron curados por un asistente y no aprobados por un editor humano, y que las comprobaciones automaticas de numeros, fechas y formato no constituyen una verificacion factual completa. La inferencia en PC usa por defecto el backend NVIDIA CUDA, con opcion de CPU en la funcion de chat; la inferencia web local se conecta a la aplicacion companion de Windows y emplea CPU.

## Capacidades

- Redaccion de articulos periodisticos dentro del simulador, a partir de informes oficiales, mediante el LoRA sobre Qwen3-1.7B.
- Seleccion de acciones operativas permitidas por el motor del simulador mediante un LoRA sobre Qwen3.5-0.8B.
- Chat general con modelos de 4B en PC y 2B en telefono/web.
- Inferencia local en Windows con backend CUDA y opcion de CPU.
- Ejecucion en Android 14+ ARM64 con modelos de noticias y operaciones incluidos en el paquete.
- Soporte de coreano como unico idioma documentado.
- No se documenta soporte de tool calling, function calling, agentes multi-paso, vision, audio ni modo de razonamiento explicito.

## Casos de uso

- Simulacion de gestion de aerolineas: el paquete completo permite ejecutar un juego de gestion con generacion automatica de noticias y articulos basados en los informes internos del simulador, lo que anade ambientacion narrativa sin salir de la aplicacion.
- Generacion de articulos periodisticos internos: el LoRA sobre Qwen3-1.7B redacta borradores a partir de datos del informe oficial, adecuado para un contexto de juego donde el usuario revisa y edita el texto antes de publicarlo.
- Seleccion de acciones operativas: el LoRA sobre Qwen3.5-0.8B elige entre acciones permitidas por el motor, lo que permite automatizar decisiones operativas dentro de las reglas del simulador.
- Chat de asistencia al jugador en PC: el modelo de 4B ofrece conversacion general con contexto del juego en equipos de escritorio con GPU NVIDIA.
- Despliegue en movil: la APK para Android 14+ ARM64 permite jugar con inferencia local de los modelos de noticias y operaciones, con descarga explicita del modelo general de 2B.
- Evaluacion de integracion de LoRA de Qwen3 en aplicaciones de escritorio: el paquete sirve como referencia practica de como empaquetar pesos fusionados y cuantizados junto a un runtime llama.cpp en un binario distribuible.
- Prototipado de simuladores con IA generativa: util para desarrolladores que quieran estudiar el patron de separar modelos por funcion (redaccion, operaciones, chat) en lugar de usar un unico modelo grande.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita. Como referencia orientativa, un modelo de 4B en cuantizacion de 4 bits requiere del orden de 2,5 a 3 GB de VRAM, y uno de 1,7B en torno a 1 a 1,5 GB, pero estos calculos no proceden de la documentacion del autor.
- GPU recomendadas: NVIDIA CUDA es el backend por defecto en PC; no se especifican modelos concretos de GPU.
- Cabe en GPU de consumo: previsiblemente si para los modelos de 0,8B, 1,7B y 2B; el de 4B requiere comprobar la VRAM disponible, dato no confirmado por el autor.
- Opciones de despliegue: aplicacion empaquetada con runtime llama.cpp (MIT); no se documenta compatibilidad con vLLM, Ollama ni TGI.
- Latencia y throughput: no disponibles. La model card indica que la inferencia fisica en Android no ha sido verificada para esta version y que las combinaciones de GPU/NPU Qualcomm compatibles varian segun el telefono.
- Almacenamiento: ZIP de Windows de 6.904.914.657 bytes y APK de Android de 1.985.968.237 bytes.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| AERIUM-App (este paquete) | LoRA sobre Qwen3-1.7B, Qwen3.5-0.8B y modelos de chat de 4B/2B | No disponible | Apache-2.0 | Binarios Windows y Android en Hugging Face | Producto de aplicacion cerrado, sin benchmarks, solo coreano |
| Qwen3-1.7B (base) | 1,7B | No disponible en esta ficha | Apache-2.0 | Pesos abiertos en Hugging Face | Modelo base sobre el que se entrena el LoRA de redaccion |
| Qwen3.5-0.8B (base) | 0,8B | No disponible en esta ficha | Apache-2.0 | Pesos abiertos en Hugging Face | Modelo base sobre el que se entrena el LoRA de operaciones |

No se dispone de informacion suficiente para comparar rendimiento con alternativas de la misma categoria.

## Limitaciones y advertencias

- Solo se documenta coreano como idioma soportado; no hay evidencia de capacidades multilingues.
- La model card advierte que los borradores de articulos requieren edicion contra el informe oficial y que las comprobaciones automaticas no constituyen verificacion factual completa, lo que implica riesgo de alucinacion en cifras, fechas y formatos.
- Los ejemplos de entrenamiento y resumenes fueron curados por un asistente, no por un editor humano.
- La inferencia fisica en Android no ha sido verificada para esta version; el soporte de GPU/NPU Qualcomm varia por telefono.
- El modelo general de 2B en Android debe descargarse explicitamente; los de noticias y operaciones van incluidos.
- Se recomienda exportar las partidas guardadas antes de instalar la APK y no borrar la aplicacion 5.2 LoRA previa.
- No se publican benchmarks, lo que impide evaluar el rendimiento de forma objetiva.
- Aunque la licencia es Apache-2.0, el producto se distribuye como binario compilado sin acceso documentado a los pesos por separado, lo que limita la reutilizacion.
- Cero descargas y cero likes en el momento de la consulta: no hay evidencia de uso ni validacion por parte de la comunidad.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Astroko/AERIUM-App
- Centro de descargas: https://aerium.astro-korea.workers.dev/download.html
- Modelo base Qwen3-1.7B: https://huggingface.co/Qwen/Qwen3-1.7B
- Modelo base Qwen3.5-0.8B: https://huggingface.co/Qwen/Qwen3.5-0.8B
