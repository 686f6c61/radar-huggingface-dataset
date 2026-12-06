# AXERA-TECH/MiniMax-H3-AX8860

## Resumen

MiniMax-H3-AX8860 es un paquete de pesos y kernels del modelo de generación de vídeo MiniMax-H3, adaptado por AXERA-TECH para ejecutarse íntegramente sobre la NPU del SoC AX8860. No se trata de un modelo nuevo: es una compilación del modelo original de MiniMax (texto a vídeo con audio) cuyos componentes —codificador de texto, codificador visual, DiT, VAE de vídeo y VAE de audio— se ejecutan todos en la NPU, sin intervención de la GPU ni de la CPU para las etapas de cómputo pesado.

La relevancia de esta ficha es doble. Por un lado, documenta una de las pocas implementaciones de un modelo de vídeo generativo de gran tamaño que corre en hardware de borde (edge) con aceleración NPU dedicada. Por otro, el repositorio incluye el runtime C++ `axdiffusion.cpp`, con interfaz de línea de comandos, servidor HTTP y página web, lo que permite desplegar generación de vídeo en un dispositivo embebido sin depender de CUDA.

El modelo cubre tres tareas: texto a vídeo, imagen a vídeo (primer fotograma, último fotograma o ambos) y vídeo a partir de imágenes de referencia. Genera vídeo a 24 fps con audio estéreo a 32 kHz, con muestreo destilado de 4 pasos y sin CFG. El repositorio ocupa 48,4 GB e incluye dos directorios de modelo independientes (uno para texto/imagen a vídeo y otro para referencia a vídeo).

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | DiT (diffusion transformer) con VAE de vídeo y VAE de audio; codificador de texto y codificador visual (ViT) separados |
| Parámetros totales | no disponible |
| Parámetros activos | no disponible (no es MoE según la información disponible) |
| Longitud de contexto | no disponible (limitada por longitud de secuencia del DiT; se documentan límites prácticos por resolución y duración) |
| Tipos de cuantización | no disponible (pesos y kernels precompilados para NPU AX8860; no se documentan formatos de cuantización alternativos) |
| Idiomas soportados | chino (zh), inglés (en) |
| Licencia | other (pesos propiedad de MiniMax, sujetos a la licencia del repositorio upstream) |
| Formato de pesos | kernels y manifiestos propietarios para NPU (`axmodels/`), directorios `dit/`, `text_encoder/`, `vit/`, `vae/`; binarios precompilados aarch64 |
| Resolución de salida | 768p (6 relaciones de aspecto), 480p, 360p, 240p (solo 16:9) |
| Duración | 3 s (73 fotogramas) y 5 s (124 fotogramas) |
| Frecuencia de fotogramas | 24 fps |
| Audio | estéreo a 32 kHz |
| Pasos de muestreo | 4 (fijo), sin CFG |

## Arquitectura y entrenamiento

La información disponible no detalla el proceso de entrenamiento del modelo original. Lo que sí se documenta es la arquitectura de despliegue: un pipeline de difusión con un DiT como generador principal, un codificador de texto que transforma el prompt en embeddings, un codificador visual ViT que procesa las imágenes de condición (primer fotograma, último fotograma o referencias) y dos decodificadores VAE, uno para vídeo y otro para audio. El muestreo es destilado a 4 pasos fijos y prescinde de classifier-free guidance, lo que reduce el coste computacional por inferencia.

La innovación técnica destacable no está en el modelo sino en la implementación: todos los componentes se ejecutan en la NPU del AX8860 (4 núcleos), con los pesos cargados en memoria NPU al arrancar (unos 26 s de inicio y unos 29,5 GiB residentes). El proceso mantiene un uso de memoria de sistema muy bajo (unos 1,1 GiB de pico en 768p), lo que permite dedicar el SoC casi por completo a la generación. El repositorio separa dos conjuntos de pesos DiT: uno para texto e imagen a vídeo y otro específico para referencia a vídeo, de modo que cada proceso carga solo el directorio que necesita.

## Capacidades

- Generación de vídeo a partir de texto (`txt2video`) con prompt descriptivo.
- Generación de vídeo a partir de primer fotograma (`img2video`), útil para animar una imagen fija.
- Generación de vídeo con primer y último fotograma simultáneamente, lo que permite controlar la transición entre dos imágenes y el encuadre final.
- Generación de vídeo a partir de 1 a 3 imágenes de referencia (`ref2video`), manteniendo el sujeto y el escenario de las referencias en el vídeo resultante.
- Generación de audio sincronizado con el vídeo, en estéreo a 32 kHz.
- Soporte de seis relaciones de aspecto en 768p (21:9, 16:9, 4:3, 1:1, 3:4, 9:16) y de resoluciones reducidas (480p, 360p, 240p) para pruebas rápidas de prompt y composición.
- Interfaz de línea de comandos, servidor HTTP asíncrono (`/v1/videos`) y página web integrada en el binario `axdiffusion-server`.
- No se documenta soporte de tool calling, function calling ni razonamiento multi-paso; el modelo es exclusivamente generativo de vídeo.

## Casos de uso

- Publicación de vídeo corto en redes: generar clips verticales de 3 o 5 segundos en 9:16 a 768p directamente en el dispositivo, sin subir material a la nube. La relación 9:16 y la duración corta encajan con formatos de stories y reels.
- Prototipado rápido de ideas audiovisuales: usar 240p o 360p para iterar sobre el prompt y la composición en 19-59 s por clip, y solo después lanzar la versión final a 768p.
- Animación de fotografías para presentaciones o catálogos: la tarea `img2video` con primer fotograma permite convertir una imagen de producto o un retrato en un clip breve con movimiento.
- Control de transiciones entre dos imágenes: la tarea de primer y último fotograma sirve para generar intermedios animados entre dos estados de una escena, útil en storyboards y previsualización de montaje.
- Generación de vídeo con personaje consistente: con `ref2video` y 1-3 imágenes de referencia se puede mantener la identidad visual de un sujeto a lo largo de varios clips, aplicable a series de contenido con personaje fijo.
- Demostraciones y ferias en hardware de borde: el servidor HTTP integrado y la página web permiten montar un puesto de demostración donde el público introduce un prompt y recibe un vídeo generado localmente, sin conexión a internet.
- Integración en pipelines automatizados: el endpoint `/v1/videos` asíncrono y el nombrado determinista de archivos (`<tarea>_<timestamp>_<ancho>x<alto>_<duración>_seed<semilla>`) facilitan encadenar generación y publicación en un flujo de trabajo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad (FVD, CLIP score, etc.) en la información disponible. Sí se documentan medidas de latencia y memoria en el hardware objetivo, AX8860 con SDK 0.6.0, 4 núcleos NPU y 4 pasos de muestreo:

| Tarea (768p, 16:9) | Duración | Tiempo total | De ellos, denoising | Decodificación de vídeo | Pico de memoria NPU |
|---|---|---|---|---|---|
| Texto a vídeo | 5 s | 520 s | 478 s | 41 s | 39,0 GiB |
| Imagen a vídeo (primer fotograma) | 5 s | 576 s | 517 s | 43 s | 42,0 GiB |
| Referencia a vídeo (1 referencia) | 5 s | 575 s | 521 s | 41 s | 41,4 GiB |

| Tarea (480p) | 3 s | 5 s |
|---|---|---|
| Texto a vídeo | 67 s | 126 s |
| Imagen a vídeo | 73 s | 165 s |
| Referencia a vídeo (1 referencia) | 102 s | 166 s |

| Tarea (360p / 240p) | 360p 3 s | 360p 5 s | 240p 3 s | 240p 5 s |
|---|---|---|---|---|
| Texto a vídeo | 39 s | 59 s | 19 s | 33 s |
| Imagen a vídeo | 48 s | no disponible | 27 s | no disponible |
| Referencia a vídeo (1 referencia) | 57 s | no disponible | 36 s | no disponible |

Datos adicionales de rendimiento: el arranque con todos los pesos en memoria NPU tarda unos 26 s; la memoria NPU residente tras la carga es de unos 29,5 GiB; en 480p el pico está entre 32 y 36 GiB y en 360p/240p entre 31 y 34 GiB. La codificación VAE de la imagen de condición añade 4-6 s al total. El uso de memoria de sistema es de aproximadamente 1,1 GiB de pico en 768p.

## Requisitos de hardware

- Hardware objetivo: SoC AX8860 de AXERA con NPU de 4 núcleos y SDK 0.6.0. No se documenta ejecución en GPU convencional.
- Memoria NPU: unos 29,5 GiB residentes tras la carga; pico de 39-42 GiB en 768p, 32-36 GiB en 480p y 31-34 GiB en 360p/240p. El dispositivo debe disponer de esa capacidad de memoria NPU.
- Memoria de sistema: muy baja, en torno a 1,1 GiB de pico en 768p.
- GPU recomendadas: no aplica; el modelo está compilado para NPU AX8860. No cabe en GPU de consumo (RTX 4090, etc.) con estos binarios.
- Opciones de despliegue: binarios precompilados `axdiffusion-cli` y `axdiffusion-server` (aarch64) incluidos en `bin/`; servidor HTTP con endpoint asíncrono `/v1/videos` y página web en el puerto 18500 por defecto.
- Dependencia externa: `ffmpeg` en el `PATH` para producir MP4 H.264 + AAC; sin él, la salida es AVI Motion-JPEG y WAV.
- Latencia: de 19 s (240p, 3 s de vídeo) a 576 s (768p, 5 s, imagen a vídeo) por clip, según resolución, duración y tarea. El throughput no se documenta en clips por minuto, pero puede derivarse de estos tiempos.

## Comparativa con modelos similares

| Modelo | Tipo | Resolución / duración | Hardware | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MiniMax-H3-AX8860 (esta ficha) | Texto/imagen/referencia a vídeo con audio | Hasta 768p, 3-5 s, 24 fps, audio 32 kHz | NPU AX8860 | other (pesos MiniMax) | Hugging Face, binarios aarch64 |
| MiniMax-H3 (original) | Texto a vídeo con audio | No disponible en la información proporcionada | GPU (no especificado) | Sujeta a licencia de MiniMax | Repositorio upstream de MiniMax |
| MiniMax-H3-Image-AX8860 | Generación de imagen en AX8860 | No disponible | NPU AX8860 | other | Hugging Face (mismo autor) |

No se dispone de datos de benchmarks comparativos con otros modelos de vídeo (por ejemplo, de la familia open source de generación de vídeo) en la información proporcionada, por lo que no se puede establecer una comparación cuantitativa de calidad.

## Limitaciones y advertencias

- La licencia es "other": los pesos pertenecen a MiniMax y su uso queda sujeto a la licencia del repositorio upstream. Es imprescindible revisarla antes de cualquier uso comercial.
- El número de pasos de muestreo está fijado en 4; no se documenta la posibilidad de ajustarlo, lo que limita el control fino sobre calidad frente a velocidad.
- La tarea de primer y último fotograma en 768p y 5 s falla por superar la longitud de secuencia máxima en las relaciones 21:9, 16:9 y 9:16; hay que usar 3 s, relaciones 4:3/1:1/3:4 o bajar a 480p.
- La generación con 2-3 imágenes de referencia solo está validada en 480p y 3 s; en 768p supera la longitud de secuencia disponible.
- En 240p pueden aparecer costuras visibles por el troceado de la decodificación de vídeo.
- En composiciones verticales (3:4, 9:16) con prompts que describen escenas horizontales, el modelo puede generar el contenido girado; conviene reforzar en el prompt que se trata de un plano vertical.
- Idiomas soportados limitados a chino e inglés; no se documenta soporte de castellano en los prompts.
- Riesgo de alucinación visual y de inconsistencias en escenas complejas no cuantificado en la información disponible; no hay métricas de fidelidad publicadas.
- El despliegue está atado al hardware AX8860; no hay ruta documentada para ejecutarlo en GPU o CPU convencionales.
- El consumo de memoria NPU (hasta 42 GiB en el peor caso) exige un dispositivo con esa capacidad; no es un modelo desplegable en equipos de consumo.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/AXERA-TECH/MiniMax-H3-AX8860
- Runtime C++ axdiffusion.cpp: https://github.com/AXERA-TECH/axdiffusion.cpp
- Documentación de la API HTTP: `docs/api.md` dentro del repositorio axdiffusion.cpp
- Modelo relacionado (imagen): https://huggingface.co/AXERA-TECH/MiniMax-H3-Image-AX8860
- Modelo original MiniMax-H3: no disponible en la información proporcionada
