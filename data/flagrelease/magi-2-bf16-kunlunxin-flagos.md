# FlagRelease/Magi-2-BF16-kunlunxin-FlagOS

## Resumen

MAGI-2 es un modelo fundacional conjunto de generacion de audio y video desarrollado por Sand.ai (三呆科技), publicado el 29 de diciembre de 2026. A partir de una descripcion en texto genera de forma simultanea video y audio sincronizado, y permite condicionar la generacion con el primer fotograma, imagenes, videos o audio de referencia.

Se trata de un modelo de gran escala: 482.000 millones de parametros totales con unos 27.000 millones activados por token, lo que indica una arquitectura de mezcla de expertos (MoE). Tras 16 pasos de eliminacion de ruido produce video en 540p o 720p acompanado de audio estereo a 44,1 kHz.

La version recogida en esta ficha es la adaptacion de FlagOS para chips Kunlunxin (P800), realizada por la comunidad FlagOS ZhongZhi (众智), que forma parte de una adaptacion multi-chip a siete fabricantes (T-Head, NVIDIA, MetaX, Hygon, Huawei Ascend, Moore Threads y Kunlunxin) sobre pesos BF16. Su relevancia radica en que demuestra que un modelo de difusion audio-video de casi medio billon de parametros puede ejecutarse fuera del ecosistema NVIDIA con perdida practicamente nula de calidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo de difusion generativa audio-video de tipo MoE (no se detalla la arquitectura interna en la informacion disponible) |
| Parametros totales | 482.259.460.480 (metadatos del Hub) |
| Parametros activos | Aproximadamente 27.000 millones por token |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (los pesos publicados estan en BF16) |
| Idiomas soportados | Chino (zh) e ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

MAGI-2 se presenta como un modelo conjunto de generacion de video y audio: un unico sistema produce las dos modalidades a partir de un prompt textual en lugar de encadenar un generador de video con otro de audio. La cifra de 482.000 millones de parametros totales frente a unos 27.000 millones activos por token confirma un diseno de mezcla de expertos dispersa, en la que solo una fraccion de los expertos participa en cada paso de denoising.

El proceso de inferencia emplea 16 pasos de eliminacion de ruido y genera video de 540p o 720p junto con audio estereo de 44,1 kHz. El pipeline de la release incluye varios componentes separados: un codificador de texto (*text_encoder*), un VAE de video, un VAE de audio (*ear_vae*) y el modelo base (*base*), montados como directorios independientes en el contenedor de despliegue. No se ha publicado en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO.

## Capacidades

- Generacion de video y audio sincronizados a partir de un prompt de texto (entrada `task: t2av`).
- Condicionamiento por primer fotograma del video.
- Condicionamiento por imagenes, videos o audio de referencia como entradas adicionales.
- Salida de video en 540p y 720p con audio estereo a 44,1 kHz tras 16 pasos de eliminacion de ruido.
- Generacion de clips de hasta 10 segundos (la medicion de latencia P50 se refiere a clips de 10 segundos en 720p con audio).
- Soporte de prompts en chino e ingles.
- Despliegue mediante servidor HTTP propio con endpoint `/generate` y comprobacion de estado en `/status`.
- Aceleracion mediante FlagGEMS (operadores de GPU de la comunidad FlagOS) y ejecucion distribuida multi-nodo con la libreria de colectivos BKCL.
- No disponible: capacidad de tool calling, function calling, agentes o razonamiento multimodal.

## Casos de uso

- Publicidad y creatividad automática: con 10 segundos de video 720p con audio por generacion, un equipo de marketing puede producir variantes de un anuncio desde un guion textual sin grabar localizaciones ni montar sonido, usando el primer fotograma para fijar la imagen de marca.
- Television, cine y postproducción: el condicionamiento por video o audio de referencia permite ampliar planos, generar B-roll o rellenar transiciones manteniendo coherencia de estilo y con la pista de audio ya sincronizada, lo que ahorra el paso de doblaje y mezcla.
- Educación y e-learning: conversion de guiones docentes en clips explicativos en chino o ingles con narración de 44,1 kHz integrada, sin depender de plataformas de voz externas.
- Prototipado de videojuegos: generacion rápida de cinemáticas y fondos animados con sonido ambiental para maquetas jugables, usando imagenes de referencia para respetar la direccion de arte existente.
- Redes sociales y contenido corto: producción masiva de clips verticales u horizontales de 10 segundos a partir de descendientes textuales para pruebas A/B de campañas.
- Soberanía tecnológica y despliegue sobre hardware no NVIDIA: el uso de la build FlagOS para Kunlunxin P800 permite a organizaciones con aceleradores alternativos ejecutar un modelo de 482.000 millones de parametros sin depender de H100, con una calidad equivalente (vbench++ de 87,96 frente a 87,77 de la version NVIDIA).
- Investigación en generación multimodal: la licencia Apache-2.0 y la liberación de pesos y código de inferencia permiten ajustes finos, estudios de sincronización audio-video y comparación de pilas de software.

## Benchmarks y rendimiento

| Metricas | MAGI-2-Nvidia-Origin | MAGI-2-Kunlunxin-FlagOS |
|---|---|---|
| vbench++ (subconjunto de 30 muestras) | 87,77 | 87,96 |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. Como dato de rendimiento del sistema, en dos nodos con 16 GPU NVIDIA H100 la version optimizada con FlagOS redujo un 21,5 % el tiempo mediano (P50) de generacion de un video de 10 segundos en 720p con audio respecto a la pila nativa.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita. Con 482.000 millones de parametros en BF16 (2 bytes por parametro), el peso bruto ronda los 965 GB, cifra coherente con el tamano del repositorio (965,1 GB); se requiere por tanto memoria agregada de al menos ese orden, repartida entre varios aceleradores.
- Configuracion de referencia Kunlunxin: 16 chips Kunlunxin P800 repartidos en 2 nodos (8 dispositivos `xpu` por nodo), con interfaz de red de colectivos BKCL sobre `bond0` e InfiniBand expuesta dentro del contenedor.
- Configuracion de referencia NVIDIA: 2 nodos con 16 GPU H100 para el calculo del P50 de generacion.
- No cabe en GPU de consumo: el volumen de pesos en BF16 (alrededor de 965 GB) descarta tarjetas como la RTX 4090. No se ha publicado ningun tipo de cuantizacion de menor precision.
- Opciones de despliegue: contenedor Docker de FlagOS (`harbor.baai.ac.cn/flagrelease-public/magi2-kunlunxin001-...`) con la herramienta `magi2-p800` (`check`, `check-text`, `serve`), servidor HTTP en el puerto configurable `MAGI2_HTTP_PORT` (18153 en el ejemplo) y carga de pesos desde ModelScope. La pila incluye SGLang 0.5.18 y FlagGEMS; el contenedor esta construido sobre Python 3.10, PyTorch 2.9 y el runtime XRT 102.
- Software de host validado: Ubuntu 22.04.4 LTS, Docker 24.0.7, driver y SDK 5.19.0.0.
- Latencia y throughput: no disponibles en valores absolutos; solo se conoce la mejora relativa del 21,5 % en el P50 de un clip de 10 segundos 720p con audio frente a la pila nativa.

## Comparativa con modelos similares

| Modelo | Parametros | Modalidades | Licencia | Hardware de referencia | Benchmark |
|---|---|---|---|---|---|
| MAGI-2 (Kunlunxin FlagOS) | 482.000 millones (unos 27.000 millones activos) | Texto a video + audio conjunto, condicionado por imagen, video o audio | Apache-2.0 | 16 chips Kunlunxin P800 (2 nodos) | vbench++ 87,96 |
| MAGI-2 (Nvidia Origin) | 482.000 millones (unos 27.000 millones activos) | Igual que la version FlagOS | Apache-2.0 | 16 GPU NVIDIA H100 (2 nodos) | vbench++ 87,77 |
| Alternativas externas | no disponible | no disponible | no disponible | no disponible | no disponible |

En la informacion proporcionada no se describen modelos comparables de otros desarrolladores con generacion audio-video conjunta y esta escala de parametros; la unica comparacion disponible es entre las dos implementaciones de MAGI-2 sobre pilas de hardware distintas.

## Limitaciones y advertencias

- Escala prohibitiva: con 482.000 millones de parametros en BF16 y un repositorio de 965,1 GB, el modelo exige un clúster multi-nodo y no es viable en infraestructura de un solo servidor convencional o de consumo.
- Solo se publican pesos en BF16: no se documentan cuantizaciones GGUF, INT8 ni INT4, lo que impide reducir el consumo de memoria.
- Idiomas limitados a chino e ingles; no hay evidencia de soporte para castellano u otras lenguas.
- No se documentan sesgos, tasas de alucinacion ni evaluaciones de seguridad en la informacion disponible; el riesgo propio de los modelos generativos de video y audio (contenido sintetico realista, voces plausibles) debe gestionarse con controles de contenido y etiquetado de material generado.
- Licencia Apache-2.0: permite uso comercial, modificacion y redistribucion con atribucion y con la inclusion del texto de licencia; aun asi, conviene revisar las condiciones del contenedor y de las dependencias (SGLang, FlagGEMS, runtime de Kunlunxin) antes de un despliegue comercial.
- La configuracion de servidor documentada asume rutas absolutas concretas montadas como volumen y variables de entorno especificas (`MAGI2_CKPT_ROOT`, `BKCL_RDMA_NICS`, `MASTER_ADDR`), por lo que la portabilidad requiere ajustar el fichero de arranque.
- La adaptacion a Kunlunxin depende de una imagen Docker concreta y etiquetada por fecha; las actualizaciones de driver, SDK o runtime XRT deben validarse contra esa etiqueta.
- Solo se reporta un benchmark de calidad visual (vbench++, 30 muestras); no hay metricas publicas de fidelidad del audio, sincronizacion labial, coherencia temporal a 10 segundos ni evaluaciones de robustez de prompts.
- El numero de descargas y de likes del repositorio es 0 en el momento de la consulta, lo que indica una publicacion muy reciente y una comunidad de usuarios aun no consolidada.

## Enlaces

- [FlagRelease/Magi-2-BF16-kunlunxin-FlagOS en Hugging Face](https://huggingface.co/FlagRelease/Magi-2-BF16-kunlunxin-FlagOS)
- [Descarga de pesos via ModelScope (FlagRelease/MAGI-2-BF16-kunlunxin-FlagOS)](https://modelscope.cn/models/FlagRelease/MAGI-2-BF16-kunlunxin-FlagOS)
- [AnythingLLM](https://anythingllm.com/)
- Repositorios, papers o demos adicionales: no disponibles en la informacion proporcionada.
