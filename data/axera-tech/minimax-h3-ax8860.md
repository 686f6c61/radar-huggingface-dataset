# AXERA-TECH/MiniMax-H3-AX8860

## Resumen

MiniMax-H3-AX8860 es el paquete de pesos y kernels del modelo de generación de vídeo MiniMax-H3 preparado por AXERA-TECH para ejecutarse íntegramente sobre la NPU del acelerador AX8860. Incluye el codificador de texto, el codificador visual, el DiT (Diffusion Transformer), el VAE de vídeo y el VAE de audio, de modo que todo el pipeline —desde el prompt hasta el MP4 final con pista de audio— corre en la NPU sin intervención de la GPU. El modelo genera vídeo a 24 fps con audio estéreo a 32 kHz mediante muestreo destilado en 4 pasos y sin CFG (classifier-free guidance).

El paquete cubre cuatro modos de uso: texto a vídeo, primer fotograma a vídeo (y primer/último fotograma para control de planos), vídeo a partir de 1–3 imágenes de referencia, y un preset de 15 segundos a 1344×768 que emplea generación en dos fases (una pasada a baja resolución de 672×384 y un refinado posterior a 1344×768). La relevancia de esta publicación es de despliegue: no es un checkpoint de entrenamiento, sino una distribución de inferencia lista para hardware de borde, con binarios C++ precompilados (CLI, servidor HTTP y web) y un modo de bajo consumo de memoria que reduce el pico de NPU a unos 7–11 GiB.

La ficha se centra en los datos publicados en la model card (presets, tiempos medidos, requisitos de memoria y estructura de directorios). Los detalles de arquitectura interna, número de parámetros y datos de entrenamiento no están documentados en la información disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DiT (Diffusion Transformer) con codificador de texto, codificador visual (ViT), VAE de vídeo y VAE de audio |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (el condicionamiento es por prompt, imagen de primer/último fotograma y 1–3 imágenes de referencia) |
| Tipos de cuantizacion | no disponible como cuantización declarada; el repo incluye pesos DiT en formato `dit/` (modo residente) y `dit_fp8/` (modo de baja memoria, lectura capa a capa) |
| Idiomas soportados | chino (zh), inglés (en) |
| Licencia | `other` (licencia personalizada; condiciones no detalladas en la model card) |
| Formato de pesos | no disponible (pesos propios del runtime `axdiffusion`, más kernels y manifiestos en `axmodels/`) |

## Arquitectura y entrenamiento

El pipeline combina un codificador de texto, un codificador visual ViT, un DiT de difusión, un VAE de vídeo y un VAE de audio, todos ejecutados en la NPU del AX8860. La generación emplea muestreo destilado de 4 pasos sin CFG, lo que explica los tiempos de denoising dominantes en las mediciones (478 s de 520 s totales en el preset 768p 16:9 de 5 segundos). La salida es vídeo a 24 fps con audio estéreo a 32 kHz.

El preset de 15 segundos a 1344×768 usa una estrategia de dos fases: primero genera el vídeo completo a 672×384 en 4 pasos, después lo amplía 2× y lo proyecta al espacio latente del modelo de refinado, y finalmente aplica 3 pasos de refinado a 1344×768 con el decodificador de vídeo del modelo de refinado. El modo de baja memoria (`--memory low`) carga cada peso cuando se necesita y lee el DiT capa a capa desde disco, manteniendo el pico de NPU en 7,3–10,7 GiB con tiempos de generación comparables al modo residente.

No se han publicado datos sobre número de tokens de entrenamiento, composición del dataset ni sobre el uso de RLHF o DPO en la información disponible.

## Capacidades

- Texto a vídeo (`txt2video`) con 6 relaciones de aspecto a 768p y 16:9 en 480p, 360p y 240p.
- Primer fotograma a vídeo (`img2video`): condicionamiento con una imagen inicial, una imagen final o ambas; con ambas, el vídeo transita del primer al último fotograma para controlar el plano.
- Vídeo a partir de imágenes de referencia (`ref2video`): 1–3 imágenes de referencia cuya identidad y escenario se trasladan al vídeo. Requiere el directorio `MiniMax-H3-Ref2V-AX8860`, con un conjunto de pesos DiT distinto.
- Generación de vídeo largo: preset de 15 segundos y 361 fotogramas a 1344×768 (solo en modo de baja memoria, 16:9), disponible para texto a vídeo y primer fotograma a vídeo.
- Generación de audio asociada: audio estéreo a 32 kHz producido por el VAE de audio en el mismo pipeline.
- Salida H.264 + AAC en MP4 si `ffmpeg` está presente en el sistema; en caso contrario, Motion-JPEG AVI y WAV.
- Modo de baja memoria (`--memory low`) para entornos con NPU de 8–11 GiB.
- Interfaz de servicio: CLI (`axdiffusion-cli`), servidor HTTP y página web (`axdiffusion-server`, puerto 18500 por defecto).
- No se documenta soporte de tool calling, function calling ni razonamiento multi-paso en la información disponible.

## Casos de uso

- Publicación de vídeo corto en redes: el preset 768p 9:16 de 3 segundos (229 s, 35,9 GiB de pico NPU) cubre el formato vertical de móvil con audio integrado, sin necesidad de pipeline de audio separado.
- Control de plano en producción audiovisual: `img2video` con `--image` y `--last-image` permite fijar el primer y el último fotograma y dejar que el modelo genere la transición, útil para storyboards y previsualización de secuencias.
- Consistencia de personaje entre planos: `ref2video` con 1–3 imágenes de referencia mantiene la identidad del sujeto y el escenario en el vídeo generado, aplicable a piezas de marca o series con personaje recurrente.
- Generación de vídeo largo para fondos y loops: el preset de 15 segundos a 1344×768 en modo de baja memoria (541 s de texto a vídeo, 9,1 GiB de pico) sirve para material de fondo, cabeceras o contenido de señalización.
- Iteración rápida de prompts y composición: los presets 240p (19 s para 3 segundos de texto a vídeo) y 360p (39 s) permiten validar la idea y el encuadre antes de lanzar la generación a 768p.
- Despliegue en hardware de borde sin GPU: los binarios `bin/` (AXCL, host aarch64 + tarjeta AX8860) y `bin/native/` (placa de desarrollo AX8860) permiten integrar la generación en servidores de borde con NPU, con un pico de memoria de sistema de unos 1,1 GiB a 768p.
- Servicio HTTP interno: `axdiffusion-server` expone una API y una interfaz web en el puerto 18500, adecuada para prototipos de herramientas internas de generación de vídeo.
- Previsualización de primer fotograma con underlay: `img2video` codifica el primer fotograma a la resolución de salida y garantiza que el primer fotograma del vídeo sea exactamente la imagen de entrada, lo que encaja en flujos de animación de fotografías o productos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad (FVD, VBench, etc.) en la información disponible. La model card sí publica mediciones de latencia y memoria en AX8860 (SDK 0.6.0, 4 núcleos NPU, 4 pasos):

| Tarea (768p 16:9, 5 s) | Total | Denoising 4 pasos | Decodificación vídeo | Pico NPU |
|---|---|---|---|---|
| Texto a vídeo | 520 s | 478 s | 41 s | 39,0 GiB |
| Primer fotograma a vídeo | 576 s | 517 s | 43 s | 42,0 GiB |
| Referencia a vídeo (1 imagen) | 575 s | 521 s | 41 s | 41,4 GiB |

| Tarea (480p) | 3 s | 5 s |
|---|---|---|
| Texto a vídeo | 67 s | 126 s |
| Primer fotograma a vídeo | 73 s | 165 s |
| Referencia a vídeo (1 imagen) | 102 s | 166 s |
| Referencia a vídeo (2 imágenes) | 121 s | no disponible |

| Tarea | 360p 3 s | 360p 5 s | 240p 3 s | 240p 5 s |
|---|---|---|---|---|
| Texto a vídeo | 39 s | 59 s | 19 s | 33 s |
| Primer fotograma a vídeo | 48 s | no disponible | 27 s | no disponible |
| Referencia a vídeo (1 imagen) | 57 s | no disponible | 36 s | no disponible |

| Modo baja memoria (`--memory low`) | Preset | Total | Fase 1 (4 pasos) | Escalado | Refinado (3 pasos) | Decodificación | Pico NPU |
|---|---|---|---|---|---|---|---|
| Texto a vídeo | 15 s 1344×768 | 541 s | 294 s | 15 s | 160 s | 50 s | 9,1 GiB |
| Primer fotograma a vídeo | 15 s 1344×768 | 554 s | 303 s | 15 s | 159 s | 50 s | 10,7 GiB |
| Texto a vídeo | 768p 16:9 5 s | 512 s | 458 s | — | — | — | 7,3 GiB |

Otras mediciones relevantes: el arranque en modo residente tarda unos 26 s y deja 29,5 GiB de NPU ocupados en reposo; el modo de baja memoria arranca en 2–3 s con unos 3 GiB en reposo. La codificación VAE del primer fotograma o de la imagen de referencia cuesta 4–6 s, ya incluidos en los totales. La memoria de sistema del proceso a 768p tiene un pico de aproximadamente 1,1 GiB.

## Requisitos de hardware

- Acelerador: NPU AX8860 (4 núcleos). No se documenta ejecución en GPU ni en CPU.
- Memoria NPU en modo residente: 29,5 GiB en reposo; picos de 33,5–39,2 GiB según relación de aspecto y duración a 768p, 32–36 GiB a 480p y 31–34 GiB a 360p/240p.
- Memoria NPU en modo de baja memoria: pico de 7,3 GiB (768p 5 s), 9,1 GiB (15 s texto a vídeo) y 10,7 GiB (15 s primer fotograma a vídeo).
- Memoria de sistema: pico de proceso de unos 1,1 GiB a 768p.
- Host: aarch64 con tarjeta AX8860 mediante AXCL (`bin/`) o placa de desarrollo AX8860 nativa (`bin/native/`). El modo de baja memoria y el preset de 15 s solo se han probado en la versión nativa de placa.
- Almacenamiento: el repositorio ocupa 87,0 GB; `dit_fp8/` y `refine/` pueden omitirse si no se usan el modo de baja memoria ni el preset de 15 s.
- Dependencias: `ffmpeg` en el PATH para obtener MP4 H.264 + AAC; sin él, la salida es Motion-JPEG AVI y WAV.
- Despliegue: runtime propio `axdiffusion.cpp` (CLI, servidor HTTP y web). No se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Throughput medido: 520 s por clip de 5 s a 768p 16:9 (texto a vídeo), 126 s a 480p y 33 s a 240p.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones de modelos comparables en la información proporcionada. La única referencia cruzada de la model card es MiniMax-H3-Image-AX8860, que comparte codificador de texto y codificador visual con este paquete y sirve como referencia de estructura de directorios.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MiniMax-H3-AX8860 | no disponible | no disponible | 520 s / clip 5 s 768p 16:9 en AX8860 | `other` | Hugging Face, 37.096 descargas |
| MiniMax-H3-Ref2V-AX8860 | no disponible | no disponible | 575 s / clip 5 s 768p 16:9 (1 referencia) | `other` | Incluido en el mismo repo |
| MiniMax-H3-Image-AX8860 | no disponible | no disponible | no disponible | `other` | Hugging Face (repo separado) |

## Limitaciones y advertencias

- Licencia `other`: las condiciones concretas de uso comercial no están detalladas en la model card; es necesario consultar el texto de la licencia en el repositorio antes de un despliegue comercial.
- Solo se documentan los idiomas chino e inglés; el comportamiento con prompts en castellano no está verificado.
- El paquete está atado al hardware AX8860 y al runtime `axdiffusion`; no hay rutas de ejecución en GPU o CPU documentadas, lo que limita la portabilidad.
- Los picos de memoria en modo residente (hasta 39,2 GiB a 768p 21:9 de 5 s) obligan a usar el modo de baja memoria en configuraciones de NPU más pequeñas, y ese modo solo se ha probado en la placa de desarrollo nativa.
- El preset de 15 segundos solo está disponible en 16:9, a 1344×768 y en modo de baja memoria.
- Los tiempos publicados corresponden a la primera petición tras arrancar el proceso en la mayoría de los casos; las cifras de 480p de texto a vídeo y primer fotograma a vídeo son de peticiones consecutivas en un proceso residente, por lo que no son directamente comparables entre filas.
- El repositorio ocupa 87,0 GB; conviene descargar solo el subdirectorio del modo que se vaya a usar.
- No se han publicado evaluaciones de sesgo, tasas de alucinación visual ni métricas de calidad objetivas del vídeo generado.
- La generación a 768p tarda varios minutos por clip (hasta 576 s en primer fotograma a vídeo), lo que descarta su uso interactivo en tiempo real.
- El audio se genera de forma conjunta con el vídeo; no se documenta control independiente del contenido de audio mediante el prompt.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/AXERA-TECH/MiniMax-H3-AX8860
- Runtime de inferencia axdiffusion.cpp: https://github.com/AXERA-TECH/axdiffusion.cpp
- Modelo relacionado (MiniMax-H3-Image-AX8860): https://huggingface.co/AXERA-TECH/MiniMax-H3-Image-AX8860
