# AXERA-TECH/SmolVLM2-500M-Video-Instruct-AX650-llama.cpp

## Resumen

SmolVLM2-500M-Video-Instruct-AX650-llama.cpp es una distribucion portada por AXERA-TECH de SmolVLM2-500M-Video-Instruct (HuggingFaceTB) empaquetada como GGUF para ejecutarse en las NPU AX650 y AX650N mediante el backend generico ggml-axera de llama.cpp. El paquete incluye el modelo principal en cuantizacion Q8_0 (417 MiB), el codificador visual en F16 (190 MiB) y los binarios ARM64 necesarios para inferencia multimodal de imagen y frames de video (image-text-to-text).

El modelo base es un VLM compacto de aproximadamente 409 millones de parametros de pesos completos, con ventana de contexto configurable hasta 8192 tokens en el script de despliegue. Su relevancia ahora reside en que demuestra ejecucion 100 % en NPU sin fallback a CPU, con cifras concretas: `pp512` a 1420,7 tok/s, `tg128` a 46,17 tok/s, TTFT multimodal en caliente de 1657,3 ms y un consumo total de CMM de 886,3 MiB en un SoC con 4 GiB de CMM.

Se trata de una adaptacion de despliegue en borde, no de un modelo nuevo: los pesos derivan del checkpoint oficial y se publican bajo Apache-2.0, orientados a equipos que integran vision y OCR ligero en hardware especifico AX650/AX650N.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-language multimodal sobre llama.cpp/ggml (back-end NPU ggml-axera); arquitectura interna del backbone no detallada en la informacion disponible |
| Parametros totales | 409.252.800 (pesos completos segun metadatos del Hub) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | Hasta 8192 tokens en la configuracion de referencia (`-c 8192`); no aplica en llama.cpp |
| Tipos de cuantizacion | Q8_0 para el modelo principal; F16 para el codificador visual (mmproj); modo visual INT8 o 12-bit seleccionable |
| Idiomas soportados | Ingles (`en` como unico idioma declarado) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (`SmolVLM2-500M-Video-Instruct-Q8_0.gguf`, `mmproj-SmolVLM2-500M-Video-Instruct-f16.gguf`) |

## Arquitectura y entrenamiento

La informacion disponible no documenta la arquitectura interna del modelo base (capa de percepcion visual, tipo de transformer, composicion del dataset, numero de tokens de entrenamiento ni si hubo RLHF o DPO). Lo que si se detalla es el pipeline de ejecucion: llama.cpp con el backend generico de NPU ggml-axera, un codificador visual servido como `mmproj` en F16 y una opcion por variable de entorno `AX650_VIT_INT8=1` que cuantiza el ViT a INT8 con el objetivo de reducir presion de memoria. El reparto de trabajo se describe como 100 % NPU con cero fallback a CPU: tanto el prefill como la decodificacion se ejecutan en la NPU del AX650/AX650N.

Los binarios incluidos corresponden a la build `38fc17d0e` de llama.cpp (llama-server, llama-cli, llama-completion, llama-mtmd-cli, llama-bench y llama-perplexity), lo que permite tambien medir perplejidad y reproducir benchmarks desde el propio paquete.

## Capacidades

- Comprension de imagenes: describe escenas, identifica objetos (probado sobre un autobus azul y blanco de `bus.jpg`) y realiza OCR sobre texto visible en la escena (identifica la cadena `"cero emisiones"`).
- Comprension de frames de video: el modelo base es de la familia Video-Instruct y se invoca en modo multimodal de un solo fotograma por turno mediante llama-mtmd-cli o llama-server.
- Generacion de texto en ingles, con conversacion multi-turno (tag `conversational`).
- Inferencia multimodal hasta 8K tokens de contexto, lo que permite incluir varias imagenes o prompts extensos.
- Servicio de API compatible con OpenAI (`llama-server`, puerto 8080 por defecto) para integracion con clientes estandar.
- Capacidad de OCR ligero en escenas reales, documentada con una precision puntual sobre un unico texto de prueba.
- No se documentan tool calling, function calling, modo thinking ni agentes multi-paso en la informacion proporcionada.
- No se documenta soporte de audio ni de video continuo con contexto temporal largo.

## Casos de uso

- Vigilancia y analitica de video en borde: ejecucion 100 % en NPU con 886,3 MiB de CMM deja mas de 3 GiB libres en el AX650N; permite procesar fotogramas de camaras IP a 41,79 tok/s de decodificacion multimodal sin cargar la CPU del sistema.
- OCR de carteleria y senalizacion en vehiculos o espacios industriales: el modelo lee texto impreso en escenas reales (probado con `"cero emisiones"`); util en control de acceso, flotas o inspeccion automatica de rotulos.
- Asistente de descripcion de imagenes por voz para dispositivos de accesibilidad: latencia de TTFT en caliente de 1,657 s con `AX650_VIT_INT8=1`, suficiente para respuesta casi interactiva en un dispositivo embebido.
- Clasificacion y enrutado de imagenes en pipelines de manufactura: el paquete sirve un endpoint compatible con OpenAI que se puede integrar en un sistema MES o en un broker local, reduciendo el coste de nube para inspeccion visual de bajo nivel semantico.
- Prototipado de agentes visuales ligeros sobre cajas con NPU AX650N: los binarios `llama-server` y `llama-mtmd-cli` permiten hacer pruebas sin entorno Linux de escritorio; se puede encadenar deteccion tradicional (OpenCV) con descripcion textual generada por el modelo.
- Formacion y demostracion de despliegue de llama.cpp en NPU: el repositorio incluye `run.sh` y `bench.sh` para reproducir `pp512`, `tg128`, `pp2048` y `pp4096`, lo que permite comparar configuraciones de cinta de bits visual (INT8 frente a 12-bit) con datos medidos sobre el propio hardware.
- Moderacion de contenido visual en camaras de bajo consumo: al consumir 277,3 MiB de RAM del host y 886,3 MiB de CMM en modo multimodal, el balance de memoria permite convivir con otras aplicaciones del board.
- Lectura de etiquetas y tickets en dispositivos de campo: con un contexto de 8K tokens, se pueden pasar varias imagenes en una unica conversacion y pedir comparaciones entre ellas sin perder el historial textual.

## Benchmarks y rendimiento

Datos publicados por el autor en la model card (AX650N, 4 GiB CMM, build `38fc17d0e`, `-c 8192`, un usuario concurrente, 100 % NPU):

| Prueba | Resultado |
|---|---|
| `llama-bench` pp512 (`-ngl 99 -fa 1 -b 512 -ub 512`) | 1420,7 tok/s |
| `llama-bench` pp2048 | 1064,6 tok/s |
| `llama-bench` pp4096 | 697,9 tok/s |
| `llama-bench` tg128 | 46,17 tok/s |
| Decodificacion a distintas profundidades de contexto (`tg64`) | 0: 46,56 tok/s · 4096: 29,06 tok/s · 7680: 22,48 tok/s |
| Memoria en modo texto puro (`-c 8192`, pico) | 747,6 MiB de CMM · 204,3 MiB de VmHWM |
| TTFT multimodal en caliente (`AX650_VIT_INT8=1`, `bus.jpg`, 5 slices/357 tokens) | 1657,3 ms |
| Decodificacion multimodal (`AX650_VIT_INT8=1`) | 41,79 tok/s |
| Memoria multimodal en pico (`AX650_VIT_INT8=1`) | 886,3 MiB de CMM · 277,3 MiB de VmHWM |
| TTFT multimodal (visual 12-bit, `AX650_VIT_INT8=0`) | 1800,8 ms |
| Decodificacion multimodal (visual 12-bit) | 42,48 tok/s |
| Memoria multimodal en pico (visual 12-bit) | 938,6 MiB de CMM · 277,5 MiB de VmHWM |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K ni similares) en la informacion disponible. La unica metrica cualitativa es el acierto del OCR sobre un unico texto de prueba.

## Requisitos de hardware

- Plataforma obligatoria: SoC AI (爱芯) AX650 o AX650N, con 4 GiB de CMM y 2 GiB de memoria de sistema; los binarios son ARM64 y el backend es exclusivo de esta NPU. No hay builds alternativos que soporten CUDA, ROCm o CPU en este repositorio.
- VRAM/CMM: 747,6 MiB de memoria CMM para inferencia multimodal pico; 747,6 MiB en modo texto puro con `-c 8192`; ~620 MiB en total si se cuantiza el ViT a INT8 (`AX650_VIT_INT8=1`).
- Memoria del host: ~277 MiB de VmHWM en uso multimodal; 204,3 MiB en texto puro.
- Almacenamiento: ~720 MiB entre pesos, mmproj, binarios y scripts; el autor recomienda reservar al menos 1,2 GiB libres.
- GPU de consumo: no aplica; el modelo no se distribuye para GPU x86 ni Apple Silicon en este repositorio.
- Despliegue: llama.cpp con backend ggml-axera; el paquete trae `llama-server`, `llama-cli`, `llama-completion`, `llama-mtmd-cli`, `llama-bench` y `llama-perplexity`, ademas de los scripts `run.sh` y `bench.sh`. Opciones activas en los arranques: `-c 8192`, servicio en el puerto 8080, variable `VISION=0` para forzar modo texto.
- Latencia y throughput: las cifras anteriores (1420,7 tok/s de prefill corto, 46,17 tok/s de generacion textual, 41,79 tok/s multinodal, TTFT de 1657,3 ms). La caida de rendimiento con contexto largo es notable: pasa de 46,56 tok/s en contexto vacio a 22,48 tok/s a 7680 tokens.
- Requisitos de sistema: librerias estandar de board en `/soc/lib`; los scripts fijan `LD_LIBRARY_PATH`. Salida limpia recomendada via `Ctrl+C` (SIGINT) para liberar correctamente CMM y recursos de NPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / hardware | Licencia | Rendimiento del hardware objetivo |
|---|---|---|---|---|---|
| SmolVLM2-500M-Video-Instruct-AX650-llama.cpp (este) | 409,25M (Q8_0 ~417 MiB) | Hasta 8192 en config de referencia | GGUF + binarios AX650/AX650N | Apache-2.0 | 1420,7 tok/s pp512, 46,17 tok/s tg128 |
| SmolVLM2-500M-Video-Instruct (HuggingFaceTB, base) | ~500M (metadatos, checkpoint original) | no disponible en la informacion | Safetensors / transformers (no GGUF) | Apache-2.0 | no aplica: no se ejecuta sobre la NPU AX650 en la informacion disponible |
| Otros VLM compactos tipo Qwen2-VL-2B o PaliGemma | no disponible en la busqueda | no disponible | no disponible | no disponible | no disponible: no hay datos de ejecucion sobre AX650 en la informacion disponible |

La comparativa relevante es contra el propio checkpoint base: el paquete AX650 cambia el formato a GGUF, anade binarios y cuantiza el modelo, lo que permite ejecutar el modelo en un SoC de borde donde la version de transformers no esta soportada. No hay en la informacion disponible comparaciones con otros VLM ligeros sobre el mismo hardware, ni numeros de calidad que permitan afirmar si la cuantizacion Q8_0 degrada la salida.

## Limitaciones y advertencias

- Dependencia de hardware: el paquete solo es utilizable en AX650 y AX650N; los binarios son ARM64 y el backend es ggml-axera. No hay rutas de ejecucion aportadas para CUDA, ROCm, CPU ni Apple Silicon en este repositorio.
- Enfoque de idioma: los metadatos declaran solo `en`. Cualquier despliegue en castellano o en otros idiomas no esta respaldado por la documentacion del modelo; el ejemplo de OCR es de texto en espanol, pero eso no implica capacidades multilingues generales.
- Riesgo de alucinacion: el OCR solo se ha comprobado sobre una cadena concreta de una imagen; no hay evaluaciones sobre precision de lectura en documentos densos, texto manuscrito o baja resolucion. En despliegues de inspeccion o lectura documental conviene validar con datos propios.
- Prestacion y memoria: el contexto se degrada de forma severa; en 7680 tokens la velocidad de decodificacion cae a 22,48 tok/s frente a 46,56 tok/s a contexto vacio. La configuracion de 8K tokens no es gratis.
- Calidad no evaluada: no se han publicado MMLU, HumanEval, GSM8K ni metricas de exactitud en VQA, por lo que no se puede garantizar que la version Q8_0 mantenga el comportamiento del checkpoint original.
- Licencia: Apache-2.0 permite uso comercial, pero el repositorio incluye binarios precompilados de llama.cpp (build `38fc17d0e`) cuyo cumplimiento de atribuciones debe verificarse por separado junto con los terminos de distribucion de las librerias de sistema AXERA (`/soc/lib`), de los que la informacion disponible no detalla licencia.
- Adopcion nula: 0 descargas y 0 likes en el momento de la publicacion, con fechas de creacion y actualizacion el mismo dia (2026-12-31); no hay historial que avale estabilidad en produccion.
- Cierre del servicio: no se documenta ningun metodo alternativo a SIGINT (`Ctrl+C`) para liberar memoria CMM y recursos NPU; matar el proceso por otros medios puede dejar recursos retenidos.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/AXERA-TECH/SmolVLM2-500M-Video-Instruct-AX650-llama.cpp
- Modelo base: https://huggingface.co/HuggingFaceTB/SmolVLM2-500M-Video-Instruct
- Licencia incluida en el repositorio: `LICENSE` (Apache-2.0)
- No se han encontrado en la busqueda web papers, blogs, demos ni repositorios adicionales asociados a este port.
