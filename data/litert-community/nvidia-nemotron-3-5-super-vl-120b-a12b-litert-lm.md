# litert-community/NVIDIA-Nemotron-3.5-Super-VL-120B-A12B-LiteRT-LM

## Resumen

NVIDIA-Nemotron-3.5-Super-VL-120B-A12B-LiteRT-LM es una conversion de terceros del modelo multimodal NVIDIA-Nemotron-3.5-Super-VL-120B-A12B-BF16 al formato LiteRT-LM, empaquetado como un unico archivo `.litertlm` de 71,45 GB. El objetivo es ejecutar el modelo en CPU sobre Linux x86-64 mediante la libreria `litert-lm` de Google AI Edge, sin necesidad de GPU. El tokenizador, la plantilla de chat y el codificador de vision van embebidos dentro del propio archivo.

El modelo base es un modelo vision-lenguaje de 120.000 millones de parametros totales con 12.000 millones activos (arquitectura MoE, segun el propio nombre del checkpoint), y esta orientado a tareas image-text-to-text. Esta version cuantizada a q4 permite realizar inferencia sobre CPU en maquinas con gran cantidad de RAM: en las pruebas publicadas por el autor se alcanzo un pico de 73,6 GB de RSS en un equipo con 188 GiB de RAM y dos Intel Xeon E5-2620 v3 (AVX2).

Su relevancia actual radica en que demuestra una via practica para desplegar modelos multimodales de gran tamano en entornos sin GPU, usando unicamente CPU x86-64 con AVX2 y la libreria LiteRT-LM. La licencia es openmdw-1.1, y el autor declara explicitamente que no es una release oficial de NVIDIA.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE multimodal (vision-lenguaje); arquitectura interna exacta no disponible en la informacion proporcionada |
| Parametros totales | 120B (segun el nombre del checkpoint) |
| Parametros activos | 12B (segun el nombre del checkpoint) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | q4 (archivo `-q4.litertlm`); no se indican otros formatos |
| Idiomas soportados | no disponible |
| Licencia | openmdw-1.1 |
| Formato de pesos | `.litertlm` (LiteRT-LM, archivo unico con tokenizador, plantilla de chat y codificador de vision embebidos) |
| Tamano del archivo | 71,45 GB |
| Tamano del repo | 71,4 GB |
| Libreria | `litert-lm` (probado con 0.19.2) |
| Backend | CPU XNNPACK, Linux x86-64 (requiere AVX2) |
| Modelo base | nvidia/NVIDIA-Nemotron-3.5-Super-VL-120B-A12B-BF16 |
| Pipeline | image-text-to-text |
| Fecha de creacion | 2026-12-22 |

## Arquitectura y entrenamiento

El modelo base es un modelo multimodal de arquitectura MoE con 120B parametros totales y 12B activos, tal como indica el nombre del checkpoint `NVIDIA-Nemotron-3.5-Super-VL-120B-A12B-BF16`. La informacion proporcionada no detalla la arquitectura interna (tipo de atencion, numero de capas, dimension del codificador de vision ni detalles del entrenamiento). No se dispone de datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO.

La innovacion tecnica destacable de esta ficha concreta no esta en el entrenamiento, sino en el proceso de conversion: el modelo se empaqueta en un unico archivo LiteRT-LM con el tokenizador, la plantilla de chat y el codificador de vision embebidos, y se cuantiza a q4 para ejecutarse en CPU x86-64 mediante XNNPACK. El autor indica que se probo en dos Intel Xeon E5-2620 v3 (AVX2, 12 nucleos, 24 hilos en total) con 188 GiB de RAM bajo Ubuntu 24.04. LiteRT-LM genera una cache de pesos en disco: 7,7 GB para la parte de texto y 3,3 GB para la parte de imagen, por lo que se recomienda disponer de unos 82,4 GB en disco contando el archivo del modelo.

## Capacidades

- Generacion de texto y descripcion de imagenes (pipeline image-text-to-text).
- Lectura de texto visible en imagenes: en la prueba publicada, el modelo transcribio correctamente un cartel con "OPEN", "9 AM - 5 PM" y "Room 204".
- Procesamiento de multiples imagenes por mensaje: el ejemplo del autor admite hasta 11 imagenes en un mismo mensaje (con `max_num_images`).
- Modo de tiles para figuras grandes con texto pequeno: divide la imagen en tiles de 512x512 en una rejilla acorde a su aspecto (hasta 10 tiles) y anade una miniatura de 512x512.
- Modo de razonamiento configurable: la API `ThinkingConfig` permite activar o desactivar el modo de pensamiento (etiquetas think).
- Conversaciones multi-turno mediante `create_conversation` y envio asincrono de mensajes (`send_message_async`).
- Control de muestreo mediante `SamplerConfig` (por ejemplo, `top_k=1` en el ejemplo).
- Limite de tokens de salida configurable (`max_output_tokens`).
- No se documentan en la informacion disponible capacidades de tool calling, function calling, agentes, audio ni otros idiomas distintos del que se use en las instrucciones.

## Casos de uso

- Extraccion de texto en documentos y carteles escaneados: el modelo lee texto visible en imagenes; en la prueba publicada transcribio correctamente un cartel con tres lineas de texto. Adecuado para digitalizar rotulos, formularios o capturas en entornos sin GPU.
- Analisis de figuras tecnicas y graficas con texto pequeno: mediante la opcion `--tiles`, el modelo divide la figura en tiles de 512x512 y anade una miniatura, lo que permite leer numeros y etiquetas que a resolucion 512x512 se perderian. El autor senala que en la figura de benchmarks de la model card original, la version con tiles recupero 35 numeros frente a 5 sin tiles.
- Descripcion automatica de imagenes en pipelines de accesibilidad: el modelo genera descripciones estructuradas de imagenes (bordes, disposicion, contenido textual) ejecutandose en CPU, lo que permite integrarlo en servidores sin GPU.
- Procesamiento por lotes de imagenes en servidores x86-64 con mucha RAM: con un pico de 73,6 GB de RSS y una cache de pesos reutilizable de 11 GB en disco, el modelo puede atender cargas de trabajo de vision-lenguaje en maquinas con 128-192 GiB de RAM.
- Asistente multimodal en entornos air-gapped: al ser un archivo unico descargable con `hf download` y ejecutarse con `litert-lm` en CPU, puede desplegarse en redes aisladas sin dependencias de GPU ni servicios en la nube.
- Analisis de capturas de pantalla o diagramas con multiples imagenes por consulta: el ejemplo admite hasta 11 imagenes en un mensaje, util para comparar varias figuras o capturas en una misma pregunta.
- Prototipado e investigacion de inferencia multimodal en CPU: permite evaluar un modelo MoE de 120B en hardware x86-64 convencional con AVX2, sin adquirir GPU de datacenter.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

El autor unicamente reporta datos operativos de la prueba realizada: pico de memoria RSS de 72,2 GB en mensajes de una y dos imagenes, y 73,6 GB con 11 imagenes, sobre dos Intel Xeon E5-2620 v3 con 188 GiB de RAM. Tambien menciona que, en la figura de precision de benchmarks de la model card original, la respuesta del modelo a partir de una imagen de 512x512 contuvo 5 numeros distintos (y alcanzo el limite de 1.024 tokens de la ejecucion), frente a 35 numeros usando el procesamiento de imagen propio del modelo original a 2944x1152.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica en la configuracion documentada; la ejecucion es en CPU. No se proporcionan datos de VRAM para una hipotetica ejecucion en GPU.
- RAM necesaria: pico de RSS de 72,2 GB (1-2 imagenes) y 73,6 GB (11 imagenes); el autor solo probo en una maquina con 188 GiB de RAM.
- CPU: Linux x86-64 con AVX2; probado en dos Intel Xeon E5-2620 v3 (12 nucleos, 24 hilos en total).
- GPU recomendadas: no disponible; el backend documentado es CPU XNNPACK.
- Cabe en GPU consumer: no disponible (no se documenta soporte de GPU en esta conversion).
- Almacenamiento: 71,45 GB para el archivo del modelo mas 11 GB de cache de pesos (7,7 GB texto + 3,3 GB imagen), unos 82,4 GB en total.
- Opciones de despliegue: `litert-lm` 0.19.2 con Python 3.12 (probado con 3.12.3), `pillow` y `huggingface_hub`; descarga con `hf download`. No se documentan vLLM, llama.cpp, Ollama ni TGI para este formato.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / backend | Licencia | Notas |
|---|---|---|---|---|---|
| NVIDIA-Nemotron-3.5-Super-VL-120B-A12B-LiteRT-LM (esta ficha) | 120B totales / 12B activos | no disponible | `.litertlm`, CPU x86-64 (XNNPACK) | openmdw-1.1 | Conversion de terceros, archivo unico de 71,45 GB, q4 |
| nvidia/NVIDIA-Nemotron-3.5-Super-VL-120B-A12B-BF16 (modelo base) | 120B totales / 12B activos | no disponible | BF16 | no disponible en la informacion proporcionada | Release oficial de NVIDIA; procesamiento de imagen propio a 2944x1152 |
| Otras conversiones LiteRT-LM de la comunidad | no disponible | no disponible | `.litertlm` | variable | No se dispone de datos concretos en la informacion proporcionada |

No se dispone de informacion suficiente para comparar con alternativas de otros autores en parametros, contexto o rendimiento.

## Limitaciones y advertencias

- Es una conversion de terceros, no una release oficial de NVIDIA; el autor lo indica explicitamente.
- Requiere una cantidad de RAM muy elevada: pico de 73,6 GB de RSS, y solo se probo en una maquina con 188 GiB de RAM. En maquinas con menos memoria no hay datos de funcionamiento.
- La resolucion de entrada de imagen es de 512x512, demasiado baja para texto pequeno en figuras grandes; sin la opcion `--tiles` se pierde precision en la lectura de numeros y etiquetas.
- Con `--tiles` se anaden hasta 10 tiles de 512x512 mas una miniatura, lo que aumenta el consumo de memoria y de tokens; el ejemplo limita la salida a 900 tokens en ese caso.
- El borde de un tile puede cortar un numero o una palabra, segun advierte el autor.
- La ejecucion documentada usa `top_k=1`, es decir, decodificacion greedy en el ejemplo; no hay datos sobre calidad con otros parametros de muestreo.
- No hay informacion sobre sesgos, riesgo de alucinacion, idiomas soportados ni longitud de contexto.
- La licencia openmdw-1.1 debe revisarse antes de un uso comercial; no se detallan en la informacion disponible las restricciones concretas.
- El formato `.litertlm` esta ligado a la libreria `litert-lm` (probado con la version 0.19.2); no se documenta compatibilidad con otros runtimes.
- La cache de pesos ocupa 11 GB adicionales en disco y debe conservarse para reutilizarla.
- El modelo base es BF16 y esta conversion esta cuantizada a q4; no se documenta la perdida de precision respecto al original.

## Enlaces

- Hugging Face (esta conversion): https://huggingface.co/litert-community/NVIDIA-Nemotron-3.5-Super-VL-120B-A12B-LiteRT-LM
- Archivo del modelo: https://huggingface.co/litert-community/NVIDIA-Nemotron-3.5-Super-VL-120B-A12B-LiteRT-LM/blob/main/NVIDIA-Nemotron-3.5-Super-VL-120B-A12B-q4.litertlm
- Modelo base: https://huggingface.co/nvidia/NVIDIA-Nemotron-3.5-Super-VL-120B-A12B-BF16
- Repositorio LiteRT-LM: https://github.com/google-ai-edge/LiteRT-LM
