# ELEZIOR/MAGI-2-Omega-V1-INT8

## Resumen
MAGI-2-Omega-V1-INT8 es una modificacion no oficial del modelo de generacion de video y audio MAGI-2 (orientado a text-to-video e image-to-video) publicado por ELEZIOR. Su aportacion principal es habilitar la ejecucion local del modelo completo (que el autor cifra en unos 482B parametros) repartiendolo en anillo entre cuatro NVIDIA DGX Spark, sin depender de la nube y sin que ninguna maquina aloje los pesos completos. El modelo base es `sand-ai/MAGI-2` y la cuantizacion INT8 procede de `mesmertech/MAGI-2-INT8-ConvRot`.

Incluye dos modos de inferencia: "Quality" (16 pasos, metodo original, unos 14 minutos para un video de 5 s a 540p y 25 fps) y "Fast" (10 pasos con pasos de segundo orden, unos 9 minutos en la misma configuracion). La generacion es audiovisual: el video sale con pistas de audio generadas por el propio modelo. La cuantizacion INT8 se mide con desviaciones de 0,7-0,8 % en expertos frente a BF16, mientras que el 4-bit simple baja a 11-12 % de desviacion.

Los pesos almacenados son INT8, pero todos los calculos se ejecutan en BF16 y las capas 0, 1, 38 y 39 se mantienen en BF16. La licencia es `magi-model-community-license`, restringida a uso no comercial, y el autor advierte explicitamente de que se trata de una modificacion no aprobada por los creadores originales de MAGI-2.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | modelo de difusion audiovisual (video + audio) con capa de expertos en modo MoE; detalles internos no disponibles |
| Parametros totales | 482B (segun el autor) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (el pipeline recibe captions de texto) |
| Tipos de cuantizacion | INT8 (pesos almacenados) con calculo en BF16; capas 0, 1, 38 y 39 en BF16 |
| Idiomas soportados | no disponible |
| Licencia | magi-model-community-license (uso no comercial) |
| Formato de pesos | no disponible en el repo; los pesos se descargan externamente via `get_files.py` desde `mesmertech/MAGI-2-INT8-ConvRot` y `sand-ai/MAGI-2` |

## Arquitectura y entrenamiento
El modelo original es un generador audiovisual de MAGI-2: produce video y audio sincronizados a partir de texto (text-to-video) o de una imagen inicial (image-to-video). Segun la model card, los expertos representan el 96 % de los parametros, con capas de atencion en el tramo intermedio y una primera capa con mayor sensibilidad a la cuantizacion (1,75 % de desviacion en INT8 frente al 24 % en 4-bit), motivo por el cual las capas 0, 1, 38 y 39 se mantienen en BF16. La arquitectura interna (tipo de bloque, atencion, decodificadores) no se detalla en la informacion proporcionada.

El pipeline utiliza un lector de texto Qwen3.5-27B y decodificadores MAGI-2 TurboVAED, EAR VAE y Wan2.2 VAE. El entrenamiento original se baso en captions largos y estructurados; no se proporcionan cifras de tokens, mezcla del dataset ni existencia de RLHF/DPO. La modificacion de Omega anade dos aspectos: cuantizacion INT8 con calculo BF16 y ejecucion distribuida en anillo de cuatro DGX Spark (cada Spark mantiene 117 GB de expertos, unos 40 GB en memoria y el resto se lee desde SSD mientras la GPU trabaja; la comunicacion entre nodos usa cable de 200 Gb/s en un anillo sin switch).

## Capacidades
- Generacion de video a partir de texto (text-to-video) con audio sincronizado generado por el modelo.
- Generacion de video a partir de una imagen inicial (image-to-video).
- Generacion y sincronizacion de audio junto al video.
- Dos modos de inferencia: Quality (16 pasos) y Fast (10 pasos con metodo de segundo orden).
- Modo adicional `int8` (modelo INT8 sin capas BF16 de la modificacion).
- Ejecucion distribuida en cuatro DGX Spark en anillo sin switch.
- Integracion con ComfyUI mediante el nodo `ComfyUI-MAGI2-Omega`.
- Parametrizacion de aspect ratio (`--aspect 16:9`), fps (`--fps 12.5`) y longitud (hasta 5 s en las pruebas del autor).
- Compatibilidad con captions largos y estructurados, recomendados por el autor frente a prompts cortos.
- Enrutado y gestion de cola en los nodos (`busy_ports`, `busy_programs` en `ring.json`).

## Casos de uso
- Generacion local de clips audiovisuales corporativos: crear piezas de 5 s a 540p con audio integrado sin enviar prompts a terceros, porque el programa no transmite el texto a servicios externos.
- Prototipado de anuncios o cabeceras para produccion audiovisual: usar el modo Quality (16 pasos) para obtener mayor fidelidad cuando el tiempo por clip (unos 14 min) es aceptable en lote.
- Iteracion rapida creativa: usar el modo Fast (10 pasos, unos 9 minutos) para explorar variantes de una misma caption y semilla antes de elegir la toma final.
- Animacion de ilustraciones a partir de una imagen fija (image-to-video): apropiado para convertir una portada o concept art en un plano con movimiento y ambientacion sonora.
- Flujos de post-produccion en ComfyUI: integrar el nodo `ComfyUI-MAGI2-Omega` en una cadena existente para generar clips que se mezclan o encadenan con otros nodos, sin salir de la interfaz.
- Laboratorios e investigacion sobre inferencia distribuida: el reparto en anillo de cuatro DGX Spark con SSDs locales y red de 200 Gb/s sirve como banco de pruebas para estudiar mecanismos de sharding de modelos MoE de cientos de miles de millones de parametros.
- Demostraciones de generacion audiovisual en entornos sin acceso a la nube: el modelo puede operar completamente offline, adecuado para entornos de investigacion cerrados o con requisitos de confidencialidad estrictos.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

Unicas metricas reportadas en la model card (desviacion frente a los ficheros BF16 oficiales):

| Parte del modelo | Desviacion INT8 | Desviacion en 4-bit (comparacion) |
|---|---|---|
| Expertos (96 % del modelo) | 0,7-0,8 % | 11-12 % |
| Atencion, capas intermedias | 0,9 % | 12 % |
| Primera capa | 1,75 % (se mantiene en BF16) | 24 % |

Tiempos de referencia reportados por el autor en cuatro DGX Spark: entorno a 47 s por paso a 540p y 25 fps, unos 23 s a 12,5 fps; un clip de 5 s tarda aproximadamente 14 minutos en modo Quality y 9 minutos en modo Fast, incluyendo carga de modelo y lectura de texto.

## Requisitos de hardware
- Hardware minimo: 4x NVIDIA DGX Spark conectados en anillo (1-2-3-4-1) con cuatro cables, sin switch.
- Disco: aproximadamente 147 GB libres por Spark y 60 GB adicionales en el primer nodo.
- Memoria: casi toda la memoria de cada Spark en uso durante la ejecucion (unos 77 GB en el lado GPU a 25 fps); el autor recomienda cerrar otros modelos.
- No cabe en GPU consumer convencional (RTX 4090, etc.).
- Reparto interno: cada Spark mantiene 117 GB de expertos mas una parte compartida; unos 40 GB permanecen en memoria y el resto se lee desde SSD de forma solapada con el calculo.
- Comunicacion: enlaces directos de 200 Gb/s entre los cuatro nodos.
- Software: Python 3.12 en cada Spark, `build-essential`, `python3-dev` y `python3-venv`; los kernels se compilan una vez con Triton (requiere compilador C y `Python.h`); acceso SSH sin contrasena desde el primer Spark a los otros tres.
- Despliegue: script `omega.py` (con `--setup`, `--check`, `--mode`, `--image`, `--aspect`, `--fps`) y descarga de pesos mediante `get_files.py`; opcion de nodo para ComfyUI (`ComfyUI-MAGI2-Omega`).
- Por memoria disponible en DGX Spark y por la arquitectura de ejecucion, no se contempla despliegue en vLLM/TGI/llama.cpp/Ollama en la documentacion proporcionada; soitening: no disponible.
- Latencia y throughput: entorno a 47 s por paso (540p, 25 fps) y unos 23 s a 12,5 fps; 5 s de video en unos 14 min (Quality) o 9 min (Fast).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MAGI-2-Omega-V1-INT8 (esta ficha) | 482B (segun autor), expertos al 96 % | no disponible | 47 s/paso a 540p 25 fps en 4x DGX Spark; desviacion INT8 0,7-0,8 % en expertos | magi-model-community-license (no comercial) | repositorio HF `ELEZIOR/MAGI-2-Omega-V1-INT8` |
| sand-ai/MAGI-2 (modelo base oficial) | no disponible en esta ficha (mismo 482B citado) | no disponible | no disponible | no disponible | `sand-ai/MAGI-2` en Hugging Face |
| mesmertech/MAGI-2-INT8-ConvRot (cuantizacion INT8 de terceros) | no disponible | no disponible | no disponible | no disponible | `mesmertech/MAGI-2-INT8-ConvRot` en Hugging Face |

No se dispone de otros modelos comparables con datos suficientes en la informacion proporcionada.

## Limitaciones y advertencias
- Modificacion no oficial: el autor advierte de que Omega no esta creada ni aprobada por los creadores de MAGI-2.
- Licencia restrictiva: `magi-model-community-license` limita el uso a fines no comerciales; para produccion comercial es imprescindible revisar el archivo `LICENSE` y contactar con los titulares de los derechos.
- Requisito de hardware excepcional: cuatro DGX Spark, red en anillo, ~147 GB de disco libre por nodo y casi toda la memoria del nodo en uso. No funciona en GPUs de consumo.
- Limitacion de longitud y resolucion verificada: las pruebas del autor cubren videos de 5 s en 540p y aspect 9:16; el comportamiento con configuraciones mayores no esta documentado.
- Rendimiento no documentado en benchmarks estandar (MMLU, VBench y similares ausentes en la informacion). No hay cifras de calidad perceptual publicadas por el autor.
- Dependencia de descargas externas: los pesos no estan en el repositorio, se obtienen de terceros (`mesmertech/MAGI-2-INT8-ConvRot`, `sand-ai/MAGI-2`, Qwen3.5-27B, MAGI-2 TurboVAED, EAR VAE, Wan2.2 VAE). Conviene verificar la integridad y las licencias de esas fuentes.
- Dependencia de Triton y compilador C en los cuatro nodos; errores de compilacion o de red SSH sin password bloquean la ejecucion.
- El uso de captions cortos degrada la calidad respecto a captions largos y estructurados, segun el autor.
- Idiomas soportados no disponibles; no se documenta si el modelo maneja prompts en castellano con la misma calidad que en ingles.
- Riesgo de alucinacion en contenido audiovisual no documentado; al ser un modelo generativo de video y audio, existe riesgo de artefactos visuales o desincronizacion que conviene evaluar en cada caso de uso.

## Enlaces
- Hugging Face: https://huggingface.co/ELEZIOR/MAGI-2-Omega-V1-INT8
- Modelo base: https://huggingface.co/sand-ai/MAGI-2
- Cuantizacion INT8 de terceros: https://huggingface.co/mesmertech/MAGI-2-INT8-ConvRot
- Nodo ComfyUI: https://huggingface.co/ELEZIOR/ComfyUI-MAGI2-Omega
- Ejemplos de video (del propio repositorio): resuelve/main/examples/courier-quality.mp4 y resuelve/main/examples/courier-fast.mp4
