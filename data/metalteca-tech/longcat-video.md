# metalteca-tech/LongCat-Video

## Resumen

LongCat-Video es un modelo fundacional de generacion de video de 13.600 millones de parametros desarrollado por Meituan (equipo LongCat) y distribuido en el repositorio `metalteca-tech/LongCat-Video` de Hugging Face. Unifica en una sola arquitectura tres tareas: texto-a-video, imagen-a-video y continuacion de video, con entrenamiento nativo en esta ultima, lo que le permite generar videos de varios minutos sin deriva de color ni degradacion de calidad.

El modelo emplea una estrategia de generacion de grueso a fino en los ejes temporal y espacial, combinada con Block Sparse Attention para mejorar la eficiencia a resoluciones altas, y produce video a 720p y 30 fps en cuestiones de minutos. Se ha ajustado con RLHF multi-recompensa basado en GRPO (Group Relative Policy Optimization).

Es relevante ahora porque se publica bajo licencia MIT, con pesos en safetensors y soporte para la libreria `diffusers`, lo que facilita su integracion en pipelines abiertos de generacion de video. El repositorio ocupa 83,3 GB y el paper tecnico esta disponible en arXiv (2510.22200).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (modelo de difusion para video; detalles de backbone no especificados en la informacion proporcionada) |
| Parametros totales | 13.600 millones (13,6B) |
| Parametros activos | No aplica (no se indica que sea MoE) |
| Longitud de contexto | No disponible (soporta generacion de video de varios minutos) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Ingles (en), chino (zh) |
| Licencia | MIT |
| Formato de pesos | Safetensors |

## Arquitectura y entrenamiento

LongCat-Video es un modelo de generacion de video de 13,6B de parametros que unifica texto-a-video, imagen-a-video y continuacion de video en un unico marco. La informacion disponible no detalla el tipo exacto de backbone (transformer de difusion, etc.), pero si describe dos innovaciones clave: una estrategia de generacion de grueso a fino a lo largo de los ejes temporal y espacial, que permite producir video 720p a 30 fps en pocos minutos, y Block Sparse Attention, que mejora la eficiencia especialmente a resoluciones altas. La configuracion habilita FlashAttention-2 por defecto, con opcion de usar FlashAttention-3 o xformers.

El entrenamiento incluye preentrenamiento nativo en la tarea de continuacion de video, lo que habilita la generacion de videos de varios minutos sin deriva de color ni perdida de calidad. Ademas, se ha ajustado mediante RLHF con multi-recompensa basado en Group Relative Policy Optimization (GRPO). No se especifican en la informacion disponible el numero de tokens de entrenamiento ni la composicion exacta del dataset.

## Capacidades

- Generacion de texto a video (text-to-video).
- Generacion de imagen a video (image-to-video).
- Continuacion de video (video-continuation), con soporte para videos largos de varios minutos.
- Generacion de video largo sin deriva de color ni degradacion de calidad.
- Generacion interactiva de video (script `run_demo_interactive_video.py`).
- Generacion a 720p y 30 fps mediante estrategia de grueso a fino.
- Soporte multilingue en ingles y chino para las instrucciones textuales.
- Ejecucion en una o varias GPU mediante context parallelism (`--context_parallel_size`).
- Integracion con la libreria `diffusers` y `transformers`.

## Casos de uso

- Generacion de video publicitario a partir de texto: el modelo produce clips 720p a 30 fps en minutos, adecuado para prototipado rapido de anuncios y storyboards.
- Extension de material audiovisual existente: la tarea nativa de continuacion de video permite alargar tomas ya grabadas sin cortes visibles ni deriva de color.
- Creacion de contenido para redes sociales: generacion de clips largos a partir de una imagen o un texto, con soporte bilingue (ingles y chino) para campanas internacionales.
- Prototipado de escenas para produccion cinematografica o videojuegos: imagen-a-video para previsualizar movimientos de camara y transiciones antes de la produccion final.
- Generacion interactiva de video: el script de generacion interactiva permite explorar variaciones en tiempo real durante sesiones de diseno creativo.
- Investigacion en modelos del mundo (world models): el modelo se presenta como un primer paso hacia world models, util para experimentos academicos sobre simulacion visual y continuidad temporal.
- Pipelines de aumento de datos para entrenamiento de modelos de vision: generacion de clips sinteticos etiquetados a partir de texto para ampliar datasets de video.

## Benchmarks y rendimiento

No se han publicado resultados numericos de benchmarks en la informacion disponible. La model card indica que, segun evaluaciones internas y publicas, el modelo alcanza un rendimiento comparable a los principales modelos abiertos de generacion de video y a soluciones comerciales recientes, pero no se proporcionan cifras concretas (MMLU, FVD, VBench u otras) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 13,6B de parametros en safetensors y un repositorio de 83,3 GB, se requiere hardware de gama alta (multiples GPU o GPU con gran capacidad de memoria).
- GPU recomendadas: no especificadas en la informacion disponible; el soporte de context parallelism con `torchrun --nproc_per_node=2` sugiere despliegue en configuraciones multi-GPU.
- Cabe en GPU de consumo: no disponible; el tamano del modelo y del repositorio hace improbable su ejecucion en GPU de consumo sin cuantizacion, y no se documentan tipos de cuantizacion.
- Opciones de despliegue: scripts oficiales con `torchrun` (single-GPU y multi-GPU con context parallelism), soporte de `diffusers`, FlashAttention-2/3 o xformers, y una interfaz Streamlit (`run_streamlit.py`).
- Latencia y throughput estimados: la model card indica que genera video 720p a 30 fps "en minutos" mediante generacion de grueso a fino, sin cifras concretas de latencia o throughput.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye datos de modelos comparables de la misma categoria (generacion de video texto-a-video/imagen-a-video) con parametros, contexto, rendimiento o licencia que permitan una comparacion rigurosa.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos especificos en la informacion disponible.
- Riesgo de alucinacion: como modelo generativo de video, puede producir contenido visual no fiel a la instruccion; no se documentan tasas de error.
- Limitaciones de contexto o idioma: el soporte de idiomas se limita a ingles y chino; no se indica soporte para castellano.
- Restricciones de licencia: licencia MIT, que permite uso comercial y modificacion con atribucion; no se senalan restricciones adicionales en la informacion disponible.
- Caveats para produccion: el modelo requiere 83,3 GB de pesos y no se documentan opciones de cuantizacion; el despliegue en GPU de consumo no esta soportado de forma explicita. El aviso de la model card solicita FlashAttention-2 (o alternativas) y CUDA 12.4 con torch 2.6.
- La informacion sobre arquitectura exacta, datos de entrenamiento y benchmarks numericos no esta disponible en el material proporcionado.

## Enlaces

- Modelo en Hugging Face (repositorio de metalteca-tech): https://huggingface.co/metalteca-tech/LongCat-Video
- Modelo original en Hugging Face (meituan-longcat): https://huggingface.co/meituan-longcat/LongCat-Video
- Paper tecnico (arXiv 2510.22200): https://huggingface.co/papers/2510.22200
- Pagina del proyecto: https://meituan-longcat.github.io/LongCat-Video/
- Repositorio en GitHub: https://github.com/meituan-longcat/LongCat-Video
- Licencia MIT (modelo original): https://huggingface.co/meituan-longcat/LongCat-Video/blob/main/LICENSE
- Cuenta de Twitter/X: https://x.com/Meituan_LongCat
