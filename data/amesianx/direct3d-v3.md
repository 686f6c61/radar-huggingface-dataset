# amesianx/Direct3D-V3

## Resumen

Direct3D-V3 es un modelo de difusion en dominio voxel nativo para generacion de mallas 3D de alta fidelidad (image-to-3D). Lo desarrollan investigadores de la Nanjing University, DreamTech, The University of Hong Kong y la University of Oxford, y fue aceptado en ACM Transactions on Graphics (SIGGRAPH Asia 2026). Su propuesta tecnica es eliminar el cuello de botella VAE de los pipelines de difusion latente y modelar directamente rejillas SDF voxelizadas mediante diffusion transformers, lo que permite conservar detalle fino de superficie.

El pipeline es en cascada: una primera etapa (VecShape, publicada en un repositorio aparte) genera una malla gruesa a partir de la imagen de referencia y, a continuacion, Direct3D-V3 aplica etapas de refinamiento a resoluciones de 512, 1024 y opcionalmente 1536. La version liberada en el Hub incorpora mejoras respecto a la evaluada en el articulo: condicionamiento de imagen combinando caracteristicas de cuatro capas de DINOv3 y entrenamiento con el optimizador Muon.

El repositorio ocupa 15,3 GB en formato safetensors y la licencia es MIT. No hay descargas ni likes registrados en el momento de la consulta y no se han publicado resultados de benchmarks numericos en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Diffusion transformer en dominio voxel (SDF), sin VAE latente, en cascada multirresolucion |
| Parametros totales | No disponible (tres denoisers: `shape_transformers_512`, `1024` y `1536`) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (no es un modelo de texto) |
| Tipos de cuantizacion | No disponible (pesos publicados en safetensors sin cuantizar) |
| Idiomas soportados | No disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (`model.safetensors` por etapa, con `config.json` y `model_index.json`) |

## Arquitectura y entrenamiento

Direct3D-V3 sigue una arquitectura de difusion basada en transformers de atencion completa que actua sobre representaciones 3D explicitas: rejillas de funcion de distancia con signo (SDF) voxelizadas con resolucion 512, 1024 y 1536. Al operar en el dominio voxel y eliminar el codificador automatico (VAE), el modelo evita la perdida de detalle que introducen los cuellos de botella latentes convencionales, a costa de una carga computacional mayor en atencion.

El condicionamiento visual se obtiene combinando caracteristicas de cuatro capas de un codificador DINOv3, configurable en el campo `image_encoder` de `model_index.json` (acepta un ID del Hub o un directorio local). El entrenamiento usa el optimizador Muon, que segun la model card aceleró la convergencia e incremento la calidad de las mallas. El modelo depende de FlashAttention 2 y de extensiones CUDA propias para voxelizacion y relleno de huecos, compiladas con C++20 sobre PyTorch 2.14.1 y CUDA 13.0. El numero de tokens de entrenamiento, la composicion del dataset y el uso de etapas de refinamiento (RLHF/DPO) no estan disponibles en la informacion proporcionada.

## Capacidades

- Generacion de mallas 3D de alta fidelidad a partir de una imagen de referencia (pipeline `image-to-3d`), con detalle de superficie superior a la version evaluada en el articulo.
- Generacion de rejillas SDF voxelizadas en tres niveles de detalle (512, 1024 y 1536) mediante cascada.
- Refinamiento de mallas existentes: acepta un OBJ, GLB o PLY alineado con la imagen de referencia mediante `--coarse-mesh` y omite VecShape y Qwen.
- Generacion de diversidad: el muestreo por difusion produce mallas variadas para una misma condicion visual.
- Condicionamiento geométrico recomendado: mapas de normales de superficie o renders de arcilla blanca ("white clay") para maximizar el detalle reconstruido.
- No es un modelo de texto: no hay generacion de texto, razonamiento simbolico ni atendiendo a idiomas.

## Casos de uso

- Generacion de activos 3D para videojuegos y experiencias XR: convertir una foto o un render de concepto en una malla voxelizada con detalle fino para posterior retopologia y texturizado en un pipeline de produccion.
- Prototipado rapido de producto: a partir de una imagen de referencia se obtiene una geometria en minutos para validar proporciones antes de un modelado CAD formal.
- Reconstruccion a partir de recursos existentes: pasar una malla gruesa propia (OBJ/GLB/PLY) y una imagen alineada con `--coarse-mesh` para refinar el detalle sin depender de VecShape.
- Escaneo y digitalizacion de objetos fisicos: usar el modelo como etapa de refinamiento sobre la malla obtenida por fotogrametria, combinando mapas de normales para recuperar ranuras y bordes finos.
- Contenido para e-commerce y catalogos 3D: generar vistas y mallas a partir de fotografias de producto para configuradores y visores interactivos.
- Investigacion en generacion 3D: servir como referencia reproducible de difusion sin VAE latente en dominio voxel, con pesos y codigo de inferencia liberados para comparar frente a pipelines latentes.
- Refinamiento multirresolucion selectivo: lanzar solo las etapas 512 y 1024 para resultados rapidos y activar la etapa 1536 cuando se necesite el maximo detalle superficial.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- El repositorio de pesos ocupa 15,3 GB, repartidos entre tres denoisers (`shape_transformers_512`, `1024` y `1536`). La VRAM necesaria durante la inferencia no esta especificada en la model card.
- El pipeline usa atencion completa sobre rejillas voxel de hasta 1536, con extensiones CUDA de FlashAttention 2 y voxelizacion; el pico de memoria crece con la resolucion activada (la etapa 1536 es la mas exigente).
- Entorno de referencia indicado por el autor: Linux, Python 3.12, PyTorch 2.14.1, CUDA 13.0 y compilador C++20. No se detallan GPU minimas ni recomendadas (A100, H100, RTX 4090 u otras).
- Cabida en GPU de consumo: no disponible; no es un modelo que pueda ejecutarse en CPU de forma practica dadas las dependencias CUDA y las extensiones compiladas.
- Opciones de despliegue: inferencia CLI (`infer.py`) y demo Gradio (`app.py`) del repositorio oficial; no hay soporte de vLLM, llama.cpp, Ollama ni TGI, al no ser un modelo de lenguaje.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Categoria | Parametros | Licencia | Contexto / resolucion | Disponibilidad |
|---|---|---|---|---|---|
| Direct3D-V3 | Image-to-3D, difusion voxel sin VAE | No disponible | MIT | Cascada 512 / 1024 / 1536 | Pesos y codigo de inferencia en el Hub y GitHub |
| VecShape (DreamTech) | Generador de malla gruesa (etapa 1 del pipeline) | No disponible | No disponible | Malla inicial previa a la cascada | Repositorio y pesos en el Hub |
| Otros modelos de image-to-3D open source | Image-to-3D | No disponible | Variable | Variable | No disponible |

No se dispone en la informacion proporcionada de datos comparativos de parametros, contexto o rendimiento frente a alternativas concretas de image-to-3D.

## Limitaciones y advertencias

- La inferencia requiere compilar extensiones CUDA propias (voxelizacion y relleno de huecos) y FlashAttention 2 con C++20; una configuracion incorrecta de CUDA, PyTorch o el compilador impide su ejecucion.
- El condicionamiento por imagen AS-RGB puede no recuperar geometria fina; el autor recomienda explicitamente convertir la entrada a mapa de normales o render de arcilla blanca, lo que añade una etapa de preprocesado (GPT Image 2.5 o Lotus-2).
- Sin benchmark publico en la informacion disponible, no hay evidencia comparativa cuantitativa frente a otros generadores 3D.
- Las mallas generadas por difusion pueden presentar artefactos geometricos, huecos o componentes desconectados; la model card incluye una extension de relleno de huecos, pero no documenta tasas de fallo.
- La generacion de texturas aun no esta liberada (aparece como tarea pendiente) y el codigo de entrenamiento tampoco.
- La licencia MIT permite uso comercial sin restricciones de copyleft, pero los pesos dependen de encoders DINOv3 externos cuyas propias licencias deben verificarse por separado.
- No hay informacion sobre sesgos, sesgo geografico o idiomatico, porque el modelo no procesa texto; el riesgo de alucinacion se traslada a geometria inventada en vistas ocluidas.
- El repositorio figura con 0 descargas y 0 likes en el momento de la consulta, por lo que no existe validacion comunitaria publicada.

## Enlaces

- Hugging Face del modelo: https://huggingface.co/amesianx/Direct3D-V3
- Pagina del proyecto: https://dreamtechai.github.io/Direct3D-V3
- Demostracion en Spaces: https://huggingface.co/spaces/wushuang98/Direct3D-V3
- Repositorio en GitHub: https://github.com/DreamTechAI/Direct3D-V3
- Articulo en ACM DL: https://dl.acm.org/doi/10.1145/3842524
- Preprint en arXiv: https://arxiv.org/abs/2611.26511
- Repositorio VecShape (etapa 1): https://github.com/DreamTechAI/VecShape
- Lotus-2 (mapas de normales): https://github.com/EnVision-Research/Lotus-2
