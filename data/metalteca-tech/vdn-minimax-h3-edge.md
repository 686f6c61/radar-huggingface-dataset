# metalteca-tech/vdn-minimax-h3-edge

## Resumen

VDN-H3 Edge es un paquete de pesos en FP8 derivado de MiniMax-H3, distribuido por el usuario metalteca-tech y basado en el modelo de OpenVDN `vdn-minimax-h3` (a su vez derivado de MiniMax-H3). No se trata de un modelo entrenado de nuevo, sino de una redistribución lista para el motor FreeVideo con los pesos del transformer cuantizados en FP8 y las constantes AdaLN portables, lo que reduce de forma notable el espacio en disco y el ancho de banda de descarga respecto a los pesos originales en BF16.

El repositorio ocupa 164,1 GB e incluye dos formatos FP8 (por tensor y por canal), pero FreeVideo descarga únicamente el que coincide con la GPU detectada, unos 22,9 GB (21,4 GiB) más el codificador de texto y los decodificadores instalados por separado. El modelo cubre text-to-video, image-to-video y generación de audio asociada, con runs validados de 1344×768 a 243 y 362 fotogramas.

Es relevante ahora porque permite ejecutar un modelo de generación de vídeo de gran tamaño en GPUs de consumo y de centros de datos mediante rutas de cuantización específicas por arquitectura. Tiene una limitación importante de licencia: el acuerdo de MiniMax excluye la Unión Europea, el Reino Unido, Corea del Sur y Estados Unidos, por lo que su uso no está autorizado en territorio español.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (derivada de MiniMax-H3; el repositorio solo documenta el empaquetado FP8, no la arquitectura interna) |
| Parametros totales | no disponible (repo de 164,1 GB que contiene dos variantes FP8 y tablas AdaLN) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | FP8 por tensor (`cache/`) y FP8 por canal/pesos rowwise (`rowwise/cache/`); el paquete rowwise reutiliza 363 matrices FP8 ya preparadas sin recalcular |
| Idiomas soportados | en |
| Licencia | minimax-h3-community-license-agreement (licencia "other"; territorio aplicable: mundial excepto Union Europea, Reino Unido, Corea del Sur y Estados Unidos) |
| Formato de pesos | safetensors (freevideo-fp8-slim-v1, freevideo-adaln-v2) |

## Arquitectura y entrenamiento

El repositorio no documenta la arquitectura del transformer de MiniMax-H3 ni detalles de entrenamiento. Lo que sí documenta es que los pesos provienen de 101 grupos BF16 fusionados y que el paquete se publica como una transformación de ingeniería, sin entrenamiento adicional: la fuente es `OpenVDN/vdn-minimax-h3@751739ee5b9e3ac802dca5d5111075fdaeb47885` y no se realizó ningún ajuste posterior.

La innovación técnica está en la preparación para inferencia. Se ofrecen dos formatos FP8: per-tensor para Blackwell (incluida RTX 50) y rowwise (per-channel) para Ada/RTX 40 y Hopper/SM90, con Ampere/RTX 30 usando el almacenamiento rowwise con cómputo BF16. FreeVideo detecta la arquitectura de GPU y el sistema operativo, descarga únicamente la variante correspondiente y verifica los kernels en la máquina. Las proyecciones AdaLN originales se omiten, ahorrando aproximadamente 26,02 GB por instalación, y se sustituyen por dos juegos de tablas portables (horarios de ocho pasos para text-to-video y para keyframe visual) que no dependen de prompt, semilla, dimensiones, duración, GPU ni versiones de Torch/CUDA.

La validación reportada incluye dos pruebas de bit-identidad: la comparativa nativa/Windows-compat rowwise completó una petición de ocho pasos a 1344×768 y 243 fotogramas en Linux SM120 con latentes de vídeo/audio, RGB decodificado y audio idénticos bit a bit; el paquete slim per-tensor se comprobó frente al modelo completo preparado en una petición de 1344×768 y 362 fotogramas, también de forma bit-identica. No se añade ningún benchmark nuevo de Hopper, Ada ni Windows.

## Capacidades

- Generación de vídeo a partir de texto (text-to-video) con FreeVideo.
- Generación de vídeo a partir de imagen (image-to-video), además de I2VA, L2VA y FL2VA mediante keyframes visuales o referencias visuales cuando el contrato exacto de timesteps del motor coincide con el horario visual.
- Generación de audio asociada al vídeo; la validación compara latentes de audio además de latentes de vídeo.
- Programas de ocho pasos precalculados para text-to-video y para keyframe visual, portables sin regenerar constantes.
- Compatibilidad con LoRA: las LoRAs ordinarias de atención y FF conservan las tablas AdaLN; las LoRAs que cambian la modulación requieren las proyecciones originales de la revisión histórica fijada.
- Ejecución en inglés como único idioma declarado.
- Compatible con ComfyUI vía la integración de FreeVideo y con el instalador de línea de comandos.
- No se documentan tool calling, function calling, agentes ni modo de razonamiento; el modelo es de generación de vídeo/audio.

## Casos de uso

- Generación de clips de vídeo a partir de una descripción textual en equipos locales: el instalador de FreeVideo detecta la GPU (Blackwell, Ada/Hopper o Ampere), descarga el formato FP8 adecuado (unos 22,9 GB) y ejecuta text-to-video de ocho pasos, evitando la descarga completa del modelo BF16.
- Animación de imágenes fijas para producción de piezas cortas: image-to-video permite convertir keyframes visuales en secuencias de vídeo con un horario de pasos preparado y sin regenerar constantes al cambiar semilla, prompt o resolución.
- Generación de vídeo con audio sincronizado: el modelo produce latentes de audio en la misma petición que de vídeo, validado con decodificación de audio bit-identica a 1344×768 y 243 fotogramas.
- Prototipado de vídeo en estaciones con RTX 40/50 sin infraestructura de datos: las rutas rowwise y per-tensor reducen el requisito de almacenamiento a 21,4 GiB de pesos frente a 164,1 GB del repositorio completo, con recálculo nulo del BF16 original.
- Flujos de trabajo integrados en ComfyUI: la misma selección automática de formato se aplica a la integración ComfyUI, permitiendo composición visual de nodos con generación de vídeo y audio sin gestión manual de cuantizaciones.
- Replicación de resultados deterministas en pipelines de evaluación: la publication incluye SHA256SUMS, bundle.json, publication.json y READY.json para verificar identidad de fuente y verificar que los milisegundos digitales coinciden bit a bit con entregas posteriores.
- Uso en estaciones con RTX 30/Ampere: el paquete rowwise se ejecuta con almacenamiento FP8 y cómputo BF16, ofreciendo una opción viable aunque más lenta que en GPUs Blackwell o Hopper.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandarizados (MMLU, HumanEval, VBench u otros) en la información disponible.

Existen dos verificaciones de equivalencia numérica, pero no son benchmarks de calidad:

| Prueba | Configuración | Resultado |
|---|---|---|
| Rowwise nativo vs. compatibilidad Windows | 8 pasos, 1344×768, 243 fotogramas, Linux SM120 | Latentes de vídeo/audio, RGB decodificado y audio idénticos bit a bit |
| Slim per-tensor vs. modelo completo preparado | 1344×768, 362 fotogramas | Idénticos bit a bit |

## Requisitos de hardware

- Tamaño de pesos descargados: aproximadamente 22,9 GB / 21,4 GiB por formato (más codificador de texto y decodificadores instalados aparte). El repositorio completo ocupa 164,1 GB porque incluye ambas variantes FP8 y las tablas AdaLN.
- Blackwell (incluida RTX 50): ruta per-tensor (`cache/`), detectada automáticamente por FreeVideo.
- Ada / RTX 40 y Hopper / SM90: ruta rowwise (`rowwise/cache/`). Ada también admite per-tensor FP8, pero mantener la política rowwise es una decisión de compatibilidad de salida del software.
- Ampere / RTX 30: almacenamiento rowwise con cómputo BF16.
- Windows con ruta rowwise: usa el GEMM FP8 escalar de FreeVideo más escalado fusionado de fila/columna, porque la build de PyTorch de Windows fijada excluye su implementación rowwise nativa. Linux usa la ruta rowwise nativa.
- VRAM total recomendada: no disponible explícitamente; el tamaño de los pesos FP8 (21,4 GiB) más codificadores y decodificadores implica cifras sustancialmente superiores a 24 GB para un ajuste cómodo en GPU individual, pero el repositorio no publica cifras concretas.
- Capaz en GPU de consumo: no hay confirmación explícita para RTX 4090 o RTX 5090; la documentación solo asegura compatibilidad por arquitectura y cita pruebas en Linux SM120, sin indicar VRAM pico.
- Despliegue: FreeVideo (launcher, línea de comandos, integración con ComfyUI). No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI, que están orientados a LLM.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento publicado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| VDN-H3 Edge (`metalteca-tech`) | no disponible (pesos FP8 de ~22,9 GB) | no disponible | no disponible (sin benchmarks) | MiniMax H3 Community License (excluye UE, Reino Unido, Corea del Sur y EE. UU.) | Hugging Face y ModelScope |
| `OpenVDN/vdn-minimax-h3` (modelo base) | no disponible | no disponible | no disponible | MiniMax H3 Community License | Hugging Face (`OpenVDN`) |
| `OpenVDN/vdn-minimax-h3-edge` | no disponible | no disponible | no disponible (mismas pruebas de bit-identidad) | MiniMax H3 Community License | Hugging Face y ModelScope |
| MiniMax-H3 (modelo original) | no disponible | no disponible | no disponible | MiniMax H3 Community License | no disponible |

No se han identificado en la información proporcionada otros modelos de generación de vídeo comparables con datos verificables de parámetros o benchmarks.

## Limitaciones y advertencias

- Licencia: el MiniMax H3 Community License Agreement restringe el territorio aplicable al mundo excluyendo la Unión Europea, el Reino Unido, la República de Corea y los Estados Unidos. El texto indica que el uso fuera de ese territorio no está autorizado y sugiere contactar con MiniMax para obtener una licencia. España queda dentro de la UE, por lo que el uso y la distribución en territorio español están excluidos del acuerdo tal como se describe.
- Obligaciones de redistribución: toda distribución debe incluir el acuerdo de licencia, llevar avisos de modificación en ficheros modificados e incluir el archivo NOTICE en distribuciones a terceros que no sean servicios alojados (hosted services).
- La licencia del código de OpenVDN (OPENVDN-CODE-LICENSE) es independiente y no altera la licencia de los pesos y tablas derivadas.
- El tamaño del repositorio (164,1 GB) puede provocar descargas costosas si no se utiliza el instalador de FreeVideo con la selección automática de formato; descargar manualmente ambos formatos es innecesario.
- No se ha entrenado un modelo nuevo: la calidad generativa es la de MiniMax-H3, y los datos disponibles no reportan evaluaciones de calidad, sesgos ni tasas de alucinación visual.
- Los horarios AdaLN portables cubren únicamente el text-to-video de ocho pasos y el horario visual; horarios no soportados o LoRAs que modifican la modulación requieren las proyecciones AdaLN originales de la revisión histórica fijada (`4f16eb1066d96592b84be0de532069f5d69fcfa9`).
- La ruta rowwise en Windows usa una implementación alternativa (GEMM FP8 escalar) porque la build de PyTorch fijada no incluye la implementación nativa, con posibles diferencias de rendimiento respecto a Linux.
- Las pruebas publicadas de bit-identidad se realizaron en Linux SM120 y con comparaciones per-tensor concretas; no hay benchmarks nuevos para Hopper, Ada ni Windows, por lo que el rendimiento en esas plataformas no está cuantificado.
- El modelo solo declara inglés como idioma soportado; no hay evidencia de calidad en castellano ni en otros idiomas.
- No hay soporte documentado de tool calling, agentes ni modo de razonamiento; es un modelo de generación multimedia, no un LLM conversacional.

## Enlaces

- Hugging Face (ID del repositorio): https://huggingface.co/metalteca-tech/vdn-minimax-h3-edge
- Hugging Face (mismo paylaod, cuenta OpenVDN): https://huggingface.co/OpenVDN/vdn-minimax-h3-edge
- Revisión histórica con proyecciones AdaLN originales: https://huggingface.co/OpenVDN/vdn-minimax-h3-edge/tree/4f16eb1066d96592b84be0de532069f5d69fcfa9
- ModelScope: https://modelscope.ai/models/OpenVDN/vdn-minimax-h3-edge
- FreeVideo (motor): https://github.com/FlashML-org/FreeVideo
- Modelo base en Hugging Face: https://huggingface.co/OpenVDN/vdn-minimax-h3
