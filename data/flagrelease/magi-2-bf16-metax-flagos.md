# FlagRelease/Magi-2-BF16-metax-FlagOS

## Resumen
MAGI-2 es un modelo fundacional de generación conjunta de audio y vídeo desarrollado por Sand.ai (三呆科技), publicado el 29 de diciembre de 2026. Genera vídeo con audio a partir de prompts de texto, y admite condicionamiento por primer fotograma así como entradas de referencia que pueden ser imágenes, vídeos o audio. El modelo base tiene 482.259.460.480 parámetros totales, de los cuales activa unos 27.000 millones por token, y produce vídeo en 540p o 720p junto con audio estéreo a 44,1 kHz tras 16 pasos de denoising.

La ficha que se describe corresponde al repositorio FlagRelease/Magi-2-BF16-metax-FlagOS, una versión adaptada por la comunidad FlagOS ZhongZhi (众智) para ejecutarse en BF16 sobre aceleradores de siete fabricantes: T-Head, NVIDIA, MetaX, Hygon, Huawei Ascend, Moore Threads y Kunlunxin. Su relevancia inmediata es la portabilidad entre chips: la misma pila de inferencia corre en hardware NVIDIA y MetaX con resultados equivalentes, y en dos nodos con 16 GPU H100 la versión optimizada por FlagOS reduce un 21,5 % el tiempo mediano (P50) de generación de un vídeo de 10 segundos en 720p con audio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo de difusion para generacion conjunta de video y audio; detalles de la red no especificados en la informacion disponible) |
| Parametros totales | 482.259.460.480 (482,26 mil millones) |
| Parametros activos | ~27.000 millones por token (modelo Mixture of Experts) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16 (unico formato publicado en este repositorio) |
| Idiomas soportados | zh, en |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (repositorio de 965,1 GB) |

## Arquitectura y entrenamiento
La información disponible confirma que MAGI-2 es un modelo fundacional de generación audio-vídeo con 482.000 millones de parámetros totales y aproximadamente 27.000 millones activados por token, lo que implica una arquitectura de mezcla de expertos (MoE). El proceso de generación emplea 16 pasos de denoising para producir vídeo en 540p o 720p acompañado de audio estéreo a 44,1 kHz. El despliegue en el contenedor de FlagOS referencia componentes auxiliares del pipeline: Qwen3.5-27B, Wan2.2-TI2V-5B, EAR_VAE y MAGI-2-TurboVAED, que intervienen en la codificación, el decodificado y el control de latencia dentro de la pila de inferencia.

No se han publicado en la información disponible detalles sobre el número de tokens de entrenamiento, la composición del dataset, el uso de RLHF o DPO ni innovaciones concretas de atención o decodificación del modelo base. La adaptación de FlagOS sí documenta trabajo de ingeniería relevante: soporte multi-chip en BF16, ejecución distribuida con torch.distributed en dos nodos de ocho dispositivos cada uno, uso de RoCE/InfiniBand para la comunicación entre nodos y un VAE con procesamiento por teselas (LIGHTX2V_FL_MAGI2_TILED_VAE=official) para reducir la presión de memoria durante el decodificado. En dos nodos con 16 GPU NVIDIA H100, esta pila reduce un 21,5 % el tiempo mediano (P50) de generación de un clip de 10 segundos en 720p con audio.

## Capacidades
- Generación de vídeo a partir de texto (text-to-video) con resolución de 540p o 720p y 16 pasos de denoising.
- Generación conjunta de audio estéreo a 44,1 kHz sincronizado con el vídeo.
- Condicionamiento por primer fotograma (image-to-video) para fijar el inicio del clip.
- Entradas de referencia multimodales: imágenes, vídeos y audio como contexto de generación.
- Control de duración, resolución (por ejemplo 720x1280), tasa de fotogramas (25 fps en el ejemplo oficial) y semilla.
- API HTTP de tareas asíncronas con endpoint `/v1/tasks/video/`, tipos de tarea como `i2av` (imagen más audio a vídeo) y endpoint `/health`.
- Ejecución distribuida multi-nodo con cola de trabajos configurable (`--max_queue_size`) y puerto de métricas.
- Soporte multilingüe de prompts en chino e inglés.
- No se documentan en la información disponible capacidades de tool calling, razonamiento agéntico, visión de entrada arbitraria para QA ni modo de pensamiento.

## Casos de uso
- Publicidad y contenido de marca: generar clips de 10 segundos en 720p con audio sincronizado a partir de un brief textual, usando el primer fotograma como referencia de estilo para mantener coherencia visual entre piezas.
- Prototipado de animación y storyboards animados: convertir una ilustración o fotograma clave en un plano en movimiento con sonido ambiente, lo que permite validar ritmo y encuadre antes de producir en 3D.
- Doblaje y sonorización automática de material existente: alimentar el modelo con un vídeo de referencia y un prompt de audio para regenerar la pista sonora con ambiente y efectos coherentes con la escena.
- Creación de fondos y transiciones para vídeo musical: generar planos de 540p/720p con audio estéreo y encadenarlos en edición, aprovechando el control de semilla para reproducir tomas.
- Demostraciones técnicas y material de formación: producir ejemplos cortos con audio para documentación de producto o cursos, donde la generación conjunta evita montar dos pipelines separados de vídeo y sonido.
- Evaluación comparativa de hardware en centros de datos: el mismo servicio permite medir latencia y throughput en distintos aceleradores (NVIDIA H100, MetaX C550) para decidir despliegue, dado que ya existe paridad documentada entre las pilas NVIDIA y MetaX.
- Generación de recursos para videojuegos y experiencias interactivas: clips con audio ambiental que se sirven bajo demanda desde una API de tareas, con la semilla fijada para reproducibilidad.

## Benchmarks y rendimiento

| Metrica | Magi-2-Nvidia-Origin | Magi-2-Metax-FlagOS |
|---|---|---|
| vbench++, subconjunto de 30 entradas | 87,77 | 87,82 |

Además, en dos nodos con 16 GPU NVIDIA H100, la versión optimizada por FlagOS reduce un 21,5 % el tiempo mediano (P50) de generación de un vídeo de 10 segundos en 720p con audio respecto de la pila de referencia. No se han publicado en la información disponible resultados de MMLU, HumanEval, GSM8K ni de otras tareas, que además no corresponden a este tipo de modelo.

## Requisitos de hardware
- Repositorio de pesos: 965,1 GB en safetensors a BF16; requiere almacenamiento de al menos 1 TB por nodo o montaje compartido accesible desde ambos hosts.
- Configuración de referencia documentada: dos hosts con ocho MetaX C550 de 64 GiB cada uno (512 GiB de memoria aceleradora total), 16 dispositivos en total, con interconexión RoCE/InfiniBand.
- Configuración NVIDIA de referencia: dos nodos con 16 GPU H100.
- No cabe en GPU de consumo: el tamaño de pesos (965 GB) y el número de dispositivos exigido por el pipeline descartan tarjetas como RTX 4090 o similares.
- Contenedor: `harbor.baai.ac.cn/flagrelease-public/magi2-official-metax-c550:20261229-roce-ep16-r1`, con digest `sha256:eee3fa14a695a7a14745eaf8239ee36457b7fa9447173636d21f908d7fff8049`.
- Entorno de host verificado: Ubuntu 22.04.5 LTS, Docker 29.1.3, driver MetaX 3.8.1, SDK MACA 3.9.0.
- Opciones de despliegue: servidor de inferencia LightX2V dentro del contenedor, lanzado con `torch.distributed.run` en modo multi-nodo; API en el puerto 18302 y métricas en el 18303 por defecto. No se documentan soportes para vLLM, llama.cpp, Ollama ni TGI, dado que no es un modelo de lenguaje estándar.
- Memoria compartida y bloqueo: `--shm-size 16g` y `--ulimit memlock=-1:-1`, con `--ipc private` y acceso a `/dev/dri`, `/dev/mxcd` y `/dev/infiniband`.
- Latencia y throughput: no disponibles como cifras absolutas; solo se conoce la mejora del 21,5 % en P50 para un clip de 10 segundos a 720p con audio en dos nodos de H100.

## Comparativa con modelos similares

| Modelo | Parametros | Salida | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MAGI-2 (FlagRelease/Magi-2-BF16-metax-FlagOS) | 482.259.460.480 totales, ~27.000 millones activos | Video 540p/720p y audio estereo 44,1 kHz | no disponible | apache-2.0 | Hugging Face y ModelScope (BF16, contenedor MetaX) |
| Wan2.2-TI2V-5B | no disponible en esta fuente | Video (componente auxiliar del pipeline MAGI-2) | no disponible | no disponible | Referenciado como dependencia del contenedor |
| Qwen3.5-27B | no disponible en esta fuente | Texto (componente auxiliar del pipeline MAGI-2) | no disponible | no disponible | Referenciado como dependencia del contenedor |

No se dispone de datos de comparación con otros modelos de generación conjunta audio-vídeo en la información suministrada; las alternativas anteriores aparecen únicamente como componentes del pipeline de MAGI-2 y no como modelos equivalentes de la misma tarea.

## Limitaciones y advertencias
- Generación de vídeo a 16 pasos de denoising: los tiempos por clip son altos y el despliegue exige dos nodos completos de 8 aceleradores cada uno; no es viable en infraestructura pequeña.
- El repositorio declara únicamente BF16: no hay cuantizaciones GGUF, FP8 ni INT8 publicadas, por lo que la memoria mínima no se puede reducir con las herramientas habituales.
- Idiomas soportados limitados a chino e inglés según los metadatos; el rendimiento con prompts en castellano no está documentado.
- Riesgo de alucinación audiovisual: como modelo generativo de difusión, puede producir contenido incoherente con el prompt, artefactos de movimiento o desincronización audiovisual; no se documentan tasas de fallo.
- Sesgos: no se publica información sobre composición del dataset ni análisis de sesgos; la ausencia de datos impide estimar sesgos demográficos o culturales.
- Licencia Apache 2.0 con permisos de uso comercial, pero la model card indica que es necesario revisar las licencias aplicables y obtener acceso autorizado a los checkpoints; los componentes auxiliares montados en el contenedor (Qwen3.5-27B, Wan2.2-TI2V-5B, EAR_VAE, MAGI-2-TurboVAED) tienen licencias propias que deben comprobarse por separado.
- El pipeline requiere montar los directorios de pesos con rutas y enlaces simbólicos resueltos dentro del contenedor, y los nodos deben compartir el coordinator mediante RoCE/InfiniBand; errores de configuración de interfaz (`MAGI2_SOCKET_IFNAME`, `MAGI2_IB_HCA`, `MAGI2_IB_GID_INDEX`) impiden el arranque.
- El repositorio muestra 0 descargas y 0 likes en el momento de la consulta, y el contenido del README citado se corta en la sección de invocación; conviene verificar el resto de la documentación en el repositorio original antes de producción.
- Restricciones de seguridad y filtrado de contenido: no se detallan en la información disponible, algo relevante dado que el modelo genera audio y vídeo realistas.

## Enlaces
- Repositorio Hugging Face: https://huggingface.co/FlagRelease/Magi-2-BF16-metax-FlagOS
- Organización FlagRelease en Hugging Face: https://huggingface.co/FlagRelease
- Imagen de contenedor: harbor.baai.ac.cn/flagrelease-public/magi2-official-metax-c550:20261229-roce-ep16-r1
- Comando de descarga de pesos (ModelScope): `modelscope download --model FlagRelease/Magi-2-BF16-metax-FlagOS`
- Model card oficial de MAGI-2 (Sand.ai): referencia citada en el README, URL no disponible en la información suministrada
- No se han proporcionado enlaces a papers, blogs, repositorios de código ni demos adicionales.
