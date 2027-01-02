# czz2233/Human-Expression-Model-V1

## Resumen

Human Expression Model V1 (HEM V1) es un modelo de generacion de movimiento 3D y animacion de personajes desarrollado por el usuario czz2233, disenado para convertir prompts en ingles, junto con anotaciones espaciales (puntos temporizados, lineas, flechas, planos y cajas), en animaciones 3D editables dentro de Blender. Resuelve el problema de producir actuaciones de personaje completas —cuerpo, manos, cara y labios— a partir de direccion en lenguaje natural, manteniendo la posibilidad de editar partes aisladas sin regenerar toda la toma.

El modelo combina una red de movimiento de cuerpo y otra de manos, mas un modelo facial dedicado, sobre la base de NVIDIA Kimodo-SOMA-RP-v1.2, extendida a 32 capas en cada red de movimiento. Suma 723,6 millones de parametros de movimiento (629,9M cuerpo, 20,8M manos, 72,9M cara) y se apoya en Qwen3.5-9B y modulos de condicionamiento adicionales. Su relevancia actual radica en que permite animacion de personaje local en GPU de 12 GB con salidas de hasta 120 fps y tomas de hasta 15 segundos, integrandose como complemento de Blender 5.x, CLI o agente de IA.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Redes de movimiento (cuerpo y manos) de 32 capas sobre Kimodo-SOMA-RP-v1.2, mas modelo facial dedicado y condicionamiento con Qwen3.5-9B |
| Parametros totales | 723,6M de parametros de movimiento (cuerpo 629,9M, manos 20,8M, cara 72,9M); Qwen3.5-9B y modulos de condicionamiento adicionales |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (tomas de 0,2 a 15 segundos) |
| Tipos de cuantizacion | no disponible (perfiles de 12 GB y 16 GB con los mismos pesos) |
| Idiomas soportados | ingles (en) |
| Licencia | hem-community-v1 (licencia "other"); uso comercial de la animacion generada permitido |
| Formato de pesos | safetensors; salidas en NPZ de movimiento y pistas de eventos en JSON y CSV |

## Arquitectura y entrenamiento

HEM V1 parte de NVIDIA Kimodo-SOMA-RP-v1.2 y amplia ambas redes de movimiento a 32 capas cada una, anadiendo modelos dedicados para manos y cara. La representacion de salida cubre un personaje con 30 articulaciones corporales, 21 puntos por mano y 51 canales faciales, incluido lip sync. La generacion nativa es a 30 Hz, con interpolacion estimada de fotogramas intermedios para alcanzar 30, 60, 90 o 120 fps.

El condicionamiento combina texto en ingles con controles espaciales y temporales: puntos temporizados, lineas, flechas, planos, cajas, objetivos de mano en movimiento, poses clave y animacion aproximada. El modelo se apoya en Qwen3.5-9B para el procesamiento del lenguaje y modulos de condicionamiento adicionales. No se dispone de datos sobre el numero de tokens de entrenamiento, composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. La generacion utiliza 36 pasos de muestreo en los benchmarks citados.

## Capacidades

- Generacion de movimiento 3D de personaje completo a partir de prompt en ingles: cuerpo, manos, cara y labios.
- Generacion de 1 a 8 tomas (takes) por prompt en Blender, con cambio entre previsualizaciones, fijacion de semilla y aplicacion de la favorita.
- Edicion selectiva de la actuacion: reescritura completa por prompt o aislamiento de cuerpo, manos, cara, mirada o labios, con rango de fotogramas y fuerza configurables.
- Control espacial y temporal mediante puntos temporizados, lineas, flechas, planos, cajas y objetivos de mano en movimiento.
- Soporte de poses clave y animacion aproximada como entrada.
- Salida a 30, 60, 90 o 120 fps, con duracion de 0,2 a 15 segundos.
- Exportacion a keyframes editables en Blender, NPZ de movimiento y pistas de eventos en JSON y CSV.
- Flujo de trabajo via complemento de Blender 5.x, linea de comandos o agente de IA.
- Capacidad de sincronizacion labial (lip sync) incluida en los 51 canales faciales.

## Casos de uso

- Animacion de personajes en Blender para produccion audiovisual: el modelo genera tomas de hasta 15 segundos a partir de prompts en ingles y entrega keyframes editables, lo que permite integrar la actuacion directamente en la escena sin modelar a mano.
- Iteracion rapida de actuaciones: generar de 1 a 8 tomas por prompt, fijar la semilla preferida y aplicar la variacion elegida reduce el coste de explorar opciones creativas.
- Edicion fina de expresiones y gestos: aislando cara, mirada o labios se puede corregir una sonrisa que se apaga o cambiar lineas habladas sin regenerar el cuerpo (0,91 s para dos lineas nuevas y 1,53 s para un cambio de mirada, segun el autor).
- Prototipado de videojuegos: generar animaciones de cuerpo y manos (30 articulaciones y 21 puntos por mano) a 30-120 fps para previsualizar movimientos de personaje antes de la captura de movimiento definitiva.
- Creacion de contenido para redes y demos: el flujo con agente de IA y CLI permite producir clips de 0,2 a 15 segundos de forma local en GPU de 12 GB, util para estudios pequenos sin infraestructura cloud.
- Direccion espacial de escenas: el uso de planos, cajas y objetivos de mano en movimiento permite dirigir acciones como coger un objeto o boxear con referencias geometricas explicitas.
- Sincronizacion labial para doblaje: los 51 canales faciales, incluido lip sync, sirven para ajustar lineas habladas sobre una actuacion ya generada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

Los unicos datos de rendimiento proporcionados son tiempos de generacion y memoria: para una reverencia de 4,7 segundos, 4,29 s en local y 2,88 s en cloud; 7,27 GiB de VRAM pico en local y 11,52 GiB en cloud, con 36 pasos de muestreo y la misma semilla. La mediana de generacion de texto en cloud fue de 2,61 s sobre 118 peticiones en caliente. Ediciones locales: 0,91 s para dos lineas habladas nuevas y 1,53 s para un cambio de mirada, incluyendo exportacion.

## Requisitos de hardware

- VRAM estimada: 7,27 GiB de pico en PyTorch para la toma de referencia en local; 11,52 GiB en cloud. Hay que anadir memoria para Blender, escritorio y driver.
- GPU recomendadas: RTX 5070 (local, 12 GB) y RTX PRO 6000 Blackwell Server (cloud). Existen perfiles de 12 GB y 16 GB para NVIDIA que usan los mismos pesos; el de 12 GB mantiene mas del modelo de lenguaje en RAM del sistema.
- Cabe en GPU de consumo: si, en tarjetas NVIDIA de 12 GB o superiores.
- Plataformas: Windows y Linux con NVIDIA CUDA; Apple Silicon en macOS 14+ con MLX y MPS. Linux y macOS sin probar segun el autor.
- Opciones de despliegue: complemento de Blender 5.x, linea de comandos y agente de IA. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 4,29 s local y 2,88 s cloud para 4,7 s de animacion (36 pasos); mediana de 2,61 s en 118 peticiones en caliente.
- Descarga: 28,5 GB con pesos, complemento de Blender, Mira, agente y ejemplos; la instalacion anade dependencias de Python.

## Comparativa con modelos similares

No se han identificado modelos comparables en la informacion disponible.

| Modelo | Parametros | Contexto/duracion | Licencia | Disponibilidad |
|---|---|---|---|---|
| Human Expression Model V1 | 723,6M de movimiento + Qwen3.5-9B | Tomas de 0,2 a 15 s, 30-120 fps | hem-community-v1 | Hugging Face, 28,5 GB |
| no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- El modelo procesa prompts en ingles unicamente; el soporte multilingue no esta disponible.
- Solo genera un personaje por actuacion y una duracion maxima de 15 segundos por toma.
- La generacion nativa es a 30 Hz; los fotogramas intermedios de 60, 90 y 120 fps son estimados.
- Linux y macOS estan sin probar segun el autor, pese a existir soporte declarado para MLX y MPS.
- Los picos de VRAM medidos son solo del proceso PyTorch; en produccion hay que sumar Blender, escritorio y driver, por lo que 12 GB puede resultar ajustado.
- No hay datos publicados sobre sesgos, dataset de entrenamiento, tasa de alucinacion ni evaluaciones cualitativas independientes.
- La licencia hem-community-v1 permite el uso comercial de la animacion generada, pero conviene revisar los terminos del archivo LICENSE para otros usos de los pesos.
- El pipeline de Hugging Face figura como no disponible y el repositorio no tiene descargas ni likes, por lo que la adopcion y el mantenimiento son incipientes.

## Enlaces

- Hugging Face: https://huggingface.co/czz2233/Human-Expression-Model-V1
- Instalacion local: https://huggingface.co/czz2233/Human-Expression-Model-V1/blob/main/INSTALL.md
- 36 ejemplos en ingles: https://huggingface.co/czz2233/Human-Expression-Model-V1/blob/main/STUDIES.md
- Prompts de ejemplo: https://huggingface.co/czz2233/Human-Expression-Model-V1/blob/main/PROMPTS.md
- Guia de prompts: https://huggingface.co/czz2233/Human-Expression-Model-V1/blob/main/GUIDE.md
- Guia de agente: https://huggingface.co/czz2233/Human-Expression-Model-V1/blob/main/AGENTS.md
- Metodologia y costes: https://huggingface.co/czz2233/Human-Expression-Model-V1/blob/main/METHODS.md
- Detalle de prompts y semillas: https://huggingface.co/czz2233/Human-Expression-Model-V1/blob/main/FILM.md
- Licencia: https://huggingface.co/czz2233/Human-Expression-Model-V1/blob/main/LICENSE
- Paper de referencia: arxiv:2410.21747
- Apoyo al autor: https://ko-fi.com/czz2233
- Medios de ejemplo: https://huggingface.co/czz2233/Human-Expression-Model-V1/resolve/main/media/Mira.mp4, https://huggingface.co/czz2233/Human-Expression-Model-V1/resolve/main/media/Boxing.mp4, https://huggingface.co/czz2233/Human-Expression-Model-V1/resolve/main/media/Sprint.mp4, https://huggingface.co/czz2233/Human-Expression-Model-V1/resolve/main/media/Box.mp4
- JSON de peticiones: https://huggingface.co/czz2233/Human-Expression-Model-V1/blob/main/studies/Requests/31.json, https://huggingface.co/czz2233/Human-Expression-Model-V1/blob/main/studies/Requests/27.json, https://huggingface.co/czz2233/Human-Expression-Model-V1/blob/main/studies/Requests/25.json
- Video de referencia: https://huggingface.co/czz2233/Human-Expression-Model-V1/resolve/main/studies/Playback/31_side.mp4
