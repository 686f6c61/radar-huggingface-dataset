# mlboydaisuke/NVIDIA-Nemotron-3.5-Super-VL-120B-A12B-LiteRT-LM

## Resumen

NVIDIA-Nemotron-3.5-Super-VL-120B-A12B-LiteRT-LM es una conversión de terceros del modelo multimodal nvidia/NVIDIA-Nemotron-3.5-Super-VL-120B-A12B-BF16 a un único fichero ejecutable con LiteRT-LM, la librería de inferencia de Google AI Edge. El paquete integra en el mismo fichero el tokenizador, la plantilla de chat y el codificador de visión, de modo que permite hacer preguntas sobre texto e imágenes en la CPU de una máquina Linux x86-64 sin necesidad de GPU ni de un stack de inferencia tradicional.

El autor de la conversión es el usuario mlboydaisuke, no NVIDIA, y el artefacto está cuantizado a 4 bits (71,45 GB). El modelo base pertenece a la familia Nemotron 3.5 Super VL, con 120B parámetros totales y 12B activos según la nomenclatura A12B, lo que apunta a una arquitectura de mezcla de expertos (MoE) con capacidad de visión y lenguaje. Es relevante porque demuestra que un modelo de ese tamaño puede ejecutarse en CPU con memoria del orden de 73 GB, abriendo la inferencia multimodal a servidores sin aceleradores.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (el modelo base es de tipo MoE segun la nomenclatura A12B; detalles no publicados en la informacion disponible) |
| Parametros totales | 120B (segun el nombre del modelo base) |
| Parametros activos | 12B (segun la nomenclatura A12B del modelo base) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | q4 (unico fichero publicado, 71,45 GB) |
| Idiomas soportados | No disponible |
| Licencia | openmdw-1.1 (etiquetada como "other" en los metadatos de Hugging Face) |
| Formato de pesos | .litertlm (LiteRT-LM), un unico fichero con tokenizador, plantilla de chat y codificador de vision integrados |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del modelo base ni su proceso de entrenamiento: no se especifican el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. La nomenclatura "Super-VL-120B-A12B" indica un modelo de vision y lenguaje con 120B parametros totales y 12B activos, lo que es consistente con una arquitectura de mezcla de expertos, pero no se han publicado detalles tecnicos adicionales en la model card del repositorio.

La innovacion destacable de esta publicacion es el formato de empaquetado: un unico fichero `.litertlm` que contiene los pesos cuantizados a 4 bits, el tokenizador, la plantilla de chat y el codificador de vision, ejecutable con `litert-lm` 0.19.2 en CPU x86-64 mediante el backend XNNPACK. El autor verifico el funcionamiento en dos Intel Xeon E5-2620 v3 (AVX2, 12 nucleos y 24 hilos en total) con 188 GiB de RAM bajo Ubuntu 24.04, con un pico de memoria de 73,6 GB al procesar 11 imagenes. LiteRT-LM genera ademas una cache de pesos en disco de 7,7 GB para la parte de texto y 3,3 GB para la parte de imagen.

## Capacidades

- Generacion de texto y respuesta a preguntas sobre imagenes (pipeline image-text-to-text).
- Descripcion de imagenes y lectura de texto visible (OCR basico), verificado con un cartel de ejemplo con tres lineas de texto.
- Procesamiento de multiples imagenes en un mismo mensaje (hasta 11 imagenes en la prueba del autor).
- Modo de troceado (`--tiles`) para figuras grandes con texto pequeno: divide la imagen en tiles de 512x512 y anade una miniatura.
- Inferencia en CPU x86-64 con backend XNNPACK, sin GPU.
- Configuracion de pensamiento desactivable (`enable_thinking=False` en el ejemplo), lo que sugiere soporte de etiquetas think en el modelo base.
- Soporte de tool calling y agentes: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible.

## Casos de uso

- Analisis de documentos y figuras tecnicas en servidores sin GPU: el modelo puede procesar figuras grandes con texto pequeno mediante el modo `--tiles`, que trocea la imagen en tiles de 512x512 y anade una miniatura, adecuado para entornos donde no hay aceleradores disponibles.
- Digitalizacion de carteles y rotulos: lectura de texto visible en imagenes, como demuestra el ejemplo del cartel con "OPEN", "9 AM - 5 PM" y "Room 204", util para inventario visual o accesibilidad.
- Clasificacion y descripcion automatica de imagenes en pipelines por lotes: al ejecutarse en CPU con un unico fichero y cache de pesos reutilizable, encaja en procesos batch sobre servidores Xeon existentes.
- Asistencia a usuarios con discapacidad visual: descripcion detallada de imagenes y del texto que contienen, con salida en lenguaje natural estructurado.
- Verificacion de contenido visual en entornos aislados: al no requerir GPU ni servicios externos, puede desplegarse en redes internas para revisar imagenes antes de su publicacion.
- Prototipado de aplicaciones multimodales en estaciones de trabajo con mucha RAM: permite evaluar un modelo de 120B en CPU antes de invertir en infraestructura GPU.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor solo reporta datos operativos: pico de memoria RSS de 72,2 GB con mensajes de una y dos imagenes y 73,6 GB con 11 imagenes, sobre dos Intel Xeon E5-2620 v3 con 188 GiB de RAM. No se proporcionan cifras de latencia ni de throughput.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica; el fichero esta pensado para ejecucion en CPU.
- RAM necesaria: pico medido de 73,6 GB con 11 imagenes; el autor solo probo una maquina con 188 GiB de RAM.
- Espacio en disco: 71,45 GB para el fichero del modelo mas 11 GB de cache de pesos (7,7 GB de texto y 3,3 GB de imagen), en total unos 82,4 GB.
- CPU: probado en dos Intel Xeon E5-2620 v3 con AVX2 (12 nucleos, 24 hilos); el ejemplo usa 4 hilos.
- GPU recomendadas: no disponible; no se documenta soporte de GPU.
- Opciones de despliegue: `litert-lm` 0.19.2 con Python 3.12 y el backend `litert_lm.Backend.CPU` (XNNPACK).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| NVIDIA-Nemotron-3.5-Super-VL-120B-A12B-LiteRT-LM (esta ficha) | 120B totales / 12B activos | No disponible | .litertlm (q4) | openmdw-1.1 | Conversion de terceros para CPU con LiteRT-LM |
| nvidia/NVIDIA-Nemotron-3.5-Super-VL-120B-A12B-BF16 | 120B totales / 12B activos | No disponible | BF16 (safetensors) | No disponible | Modelo base oficial de NVIDIA en precision completa |
| Otros modelos comparables | No disponible | No disponible | No disponible | No disponible | No se dispone de datos de alternativas en la informacion proporcionada |

## Limitaciones y advertencias

- Es una conversion de terceros, no una publicacion oficial de NVIDIA; el autor lo indica explicitamente.
- La cuantizacion a 4 bits puede degradar la precision respecto al modelo base en BF16.
- Cada imagen se introduce a 512x512, resolucion insuficiente para texto pequeno en figuras grandes; el autor observo que el modelo base tambien leia poco a ese tamano (5 numeros distintos frente a 35 con su procesamiento propio de 2944x1152).
- El modo `--tiles` puede cortar numeros o palabras en los bordes de los tiles.
- Solo se ha probado en una maquina con 188 GiB de RAM; el comportamiento con menos memoria no esta documentado.
- El limite de tokens de salida del ejemplo (900 o 1024) puede truncar respuestas largas.
- Sesgos conocidos: no disponible.
- Riesgo de alucinacion: no cuantificado en la informacion disponible.
- Idiomas soportados: no disponible.
- Licencia openmdw-1.1: consultar los terminos antes de uso comercial; los metadatos la etiquetan como "other".
- El repositorio tiene 0 descargas y 0 likes, sin validacion de la comunidad.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/mlboydaisuke/NVIDIA-Nemotron-3.5-Super-VL-120B-A12B-LiteRT-LM
- Fichero del modelo: https://huggingface.co/mlboydaisuke/NVIDIA-Nemotron-3.5-Super-VL-120B-A12B-LiteRT-LM/blob/main/NVIDIA-Nemotron-3.5-Super-VL-120B-A12B-q4.litertlm
- Modelo base: https://huggingface.co/nvidia/NVIDIA-Nemotron-3.5-Super-VL-120B-A12B-BF16
- LiteRT-LM (Google AI Edge): https://github.com/google-ai-edge/LiteRT-LM
