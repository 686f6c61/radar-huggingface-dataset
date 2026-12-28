# moxin-org/ImageWAM-Qwen-Image-2.1-RoboTwin

## Resumen

ImageWAM-Qwen-Image-2.1-RoboTwin es un modelo de mundo y accion (world-action model) para robotica desarrollado por el equipo Moxin, con trabajo de entrenamiento y evaluacion de Jingwu Luo. Parte del modelo de edicion de imagen Qwen-Image-2.1 como backbone y se ha ajustado (fine-tuning) sobre las 50 tareas bipersonales (dual-arm) del conjunto de datos RoboTwin 2.0, en su version FastWAM publicada por yuanty.

El modelo resuelve el problema de mapear una instruccion en lenguaje natural, una imagen de tres camaras de robot y un vector de estado propioceptivo de 14 dimensiones a un bloque de 16 acciones futuras (chunk de acciones) y, opcionalmente, a un fotograma predicho a t+16. La arquitectura es una mezcla de transformers (mixture of transformers) en la que un DiT de edicion de imagen actua como experto de video y un DiT de acciones (tamano oculto 1024) se empareja capa por capa como experto de accion.

El modelo es relevante ahora porque propone una receta reutilizable de ImageWAM (se sigue la del modelo FLUX.2-4B RoboTwin) y porque demuestra el ajuste de un backbone de generacion/edicion de imagen de gran tamano a control de robots, con 7,12 B de parametros en el experto de video y 0,85 B en el experto de accion. Es un lanzamiento de investigacion, con licencia Qwen Research, sin descargas ni likes en el momento de la consulta y con un entrenamiento parcial (93% del plan previsto).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture of transformers (ImageWAM): DiT de video derivado de Qwen-Image-2.1 + DiT de accion (oculto 1024) emparejado capa por capa |
| Parametros totales | ~7,97 B (experto de video 7,12 B + experto de accion 0,85 B) |
| Parametros activos | no disponible (no es MoE disperso; ambos expertos se usan conjuntamente) |
| Longitud de contexto | 128 posiciones de texto enmascaradas (entrada de instruccion); 17 fotogramas en la rama de video |
| Tipos de cuantizacion | no disponible (el checkpoint se publica en bfloat16) |
| Idiomas soportados | no disponible |
| Licencia | qwen-research (Qwen Research License Agreement, uso de investigacion y evaluacion) |
| Formato de pesos | checkpoint `torch.save` (`step_065000.pt`) en bfloat16; no se distribuye en safetensors ni GGUF |

## Arquitectura y entrenamiento

El modelo sigue la receta ImageWAM del FLUX.2-4B RoboTwin, cambiando solo las piezas ligadas al backbone: el DiT de edicion, sus caracteristicas de texto, su VAE y la profundidad del experto de accion. La entrada de imagen agrupa las tres camaras RoboTwin (cada una de 480 x 640) en un mosaico de 288 x 256 (`compact_288x256`): `cam_high` arriba a 192 x 256, y `cam_left_wrist` y `cam_right_wrist` abajo a 96 x 128 cada una, reescaladas bilinealmente y normalizadas a [-1, 1] antes de pasar por el VAE de Qwen-Image-2.1. El estado propioceptivo (14 valores crudos, z-normalizados con `dataset_stats.json`) se codifica en un unico token colocado justo despues de los tokens validos de texto. La instruccion se envuelve con la plantilla "A video recorded from a robot's point of view executing the following instruction: {task}" y se codifica con el codificador de texto de Qwen-Image-2.1 (Qwen3-VL-8B): estados ocultos de la ultima capa decodificadora antes de la normalizacion final (4096 dimensiones), con plantilla de chat texto-a-imagen sin mensaje de sistema, rellenados a 128 posiciones con mascara de validez. La salida es un bloque de acciones de forma [16, 14] (objetivos absolutos de articulacion y pinza z-normalizados, desnormalizables con `dataset_stats.json` -> `action`) y, de forma opcional, un fotograma predicho de 288 x 256 en t+16.

El entrenamiento usa el conjunto yuanty/robotwin2.0-fastwam: 50 tareas x 550 episodios (50 limpios y 500 aleatorizados por tarea), 27.500 episodios y 6.075.103 fotogramas a 50 fps. Cada fotograma dentro de los rangos no inactivos (89,29% de los fotogramas) es una muestra, con una split de validacion por episodio del 1%; las instrucciones son las cadenas por fotograma del dataset (921.032 cadenas distintas, plantillas vistas de RoboTwin). El objetivo es flow matching con lambda_video 0,5 y lambda_action 1,0, y shift 5,0 en entrenamiento e inferencia. El video usa 17 fotogramas (16 acciones). Se aplica aumento de datos con p=0,5 (color jitter 0,2/0,2/0,2/0,03, gamma 0,9-1,1, ruido gaussiano 0,01, recorte con reescalado aleatorio de 0,95-1,0 y rotacion de +/-5 grados). Optimizador AdamW (betas 0,9 y 0,95, lr 1e-4, weight decay 0,01), 3.495 pasos de calentamiento (5%) y coseno hasta 1e-6; batch global 384 (48 por GPU x 8 GPUs) sin acumulacion; precisión bf16, DeepSpeed ZeRO-2, clipping de gradiente 1,0 y 8 x NVIDIA B300.

El calendario estaba fijado en 69.900 pasos de optimizador (5 epocas) y se detuvo en el paso 67.110; los pesos publicados son del paso 65.000, el ultimo checkpoint guardado, es decir, el 93% del plan. La tasa de aprendizaje coseno en ese paso es 2,32e-6 frente a un pico de 1e-4 y un suelo de 1e-6.

## Capacidades

- Prediccion de acciones de robot: genera bloques de 16 acciones futuras de 14 dimensiones (articulaciones y pinzas de dos brazos aloha-agilex) a partir de observacion visual y estado.
- Politica visuomotora condicionada por instruccion en lenguaje natural.
- Modelado de video opcional: predice el fotograma observado a t+16 (rama de video del world model).
- Control de robot de doble brazo (dual-arm) sobre las 50 tareas de RoboTwin 2.0.
- Uso de estado propioceptivo normalizado (articulaciones y pinzas) como entrada adicional al texto y la imagen.
- Inferencia por flow matching con shift 5,0 para ambos expertos.
- No dispone de soporte de tool calling, function calling ni agentes multi-paso documentado.
- Capacidades multilingues: no documentadas.

## Casos de uso

- Evaluacion de politicas en RoboTwin 2.0: el modelo sirve como politica preentrenada sobre las 50 tareas oficiales y puede evaluarse directamente con la receta de evaluacion ImageWAM RoboTwin (que localiza `dataset_stats.json` tres niveles por encima del archivo de pesos).
- Investigacion en world-action models: permite estudiar la mezcla de transformers con un DiT de edicion de imagen como experto de video frente a alternativas como FLUX.2-4B, manteniendo la misma receta de datos y objetivo.
- Generacion de trayectorias de manipulacion de doble brazo: dado el estado actual de las 14 articulaciones y las tres camaras, produce las siguientes 16 consignas absolutas de articulacion y pinza, utiles para teleoperacion asistida o planificacion a corto plazo.
- Comparacion de backbones de imagen para robotica: sirve para medir el efecto de cambiar Qwen-Image-2.1 por FLUX.2-4B en la calidad de las acciones generadas, gracias a que solo difieren las partes ligadas al backbone.
- Prediccion de observaciones futuras para verificacion: la rama opcional de video estima el fotograma a t+16 para comprobar coherencia entre la accion planificada y la escena esperada.
- Entrenamiento continuado o ajuste sobre subconjuntos de tareas: la configuracion Hydra (`config.yaml`) con rutas relativas y `dataset_stats.json` facilita reproducir el entrenamiento o especializar el modelo en un subconjunto de las 50 tareas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- El modelo se distribuye en bfloat16 con un archivo de pesos de aproximadamente 15,9 GB en el repositorio (coherente con ~7,97 B parametros). Para inferencia en bf16 serían necesarios del orden de 16-18 GB de VRAM solo para pesos, mas memoria para el VAE, el codificador de texto (Qwen3-VL-8B) y activaciones.
- Longitud estimada de VRAM: no disponible de forma oficial (no hay cifras publicadas por el autor).
- GPU recomendadas: no disponible. El entrenamiento se ejecuto con 8 x NVIDIA B300, lo que da una idea de la escala requerida para reproducir el ajuste.
- Opciones de despliegue: no disponible. El repositorio no documenta integraciones con vLLM, llama.cpp, Ollama ni TGI; el checkpoint es un dict de `torch.save` que requiere cargar el codigo de entrenamiento y las rutas locales de Qwen-Image-2.1 (transformer y VAE).
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| ImageWAM-Qwen-Image-2.1-RoboTwin (este) | ~7,97 B (video 7,12 B + accion 0,85 B) | 128 posiciones de texto; 17 fotogramas | qwen-research | Hugging Face (checkpoint torch) |
| ImageWAM-FLUX.2-4B-RoboTwin (yuyangalin) | no disponible | no disponible | no disponible | Hugging Face |
| Qwen-Image-2.1 (modelo base) | no disponible | no disponible | no disponible | Hugging Face |
| RoboTwin 2.0 (entorno de tareas) | aplica igual a los modelos anteriores | 50 tareas | no disponible | conjunto de datos FastWAM y entorno |

No se dispone de otros modelos ImageWAM comparables con datos completos en la informacion proporcionada; la receta de evaluacion y entrenamiento es comun al modelo FLUX.2-4B de la misma familia.

## Limitaciones y advertencias

- Licencia de investigacion y evaluacion (qwen-research): no se permite su uso comercial segun la model card ("Research and evaluation only").
- Entrenamiento parcial: se ejecutaron 67.110 de los 69.900 pasos previstos y se publican los pesos del paso 65.000 (93% del calendario), por lo que no esta completo al 100%.
- Ambito cerrado a RoboTwin 2.0: el modelo se ha ajustado sobre 50 tareas concretas y una configuracion de robot aloha-agilex de 14 articulaciones; no se documenta generalizacion a otros robots, camaras o dominios.
- Idiomas e instrucciones: las cadenas de texto provienen de las plantillas vistas de RoboTwin; no hay datos sobre idiomas distinto del ingles ni sobre generalizacion linguistica.
- Riesgo de alucinacion y coherencia: no hay evaluaciones publicadas de robustez ni de generacion de video; el uso en produccion seria arriesgado sin validacion adicional.
- El repositorio no incluye logs de entrenamiento, estados del optimizador, caracteristicas de texto ni datos; ademas, `config.yaml` contiene rutas relativas que deben resolverse desde el directorio raiz y hay que sustituir las rutas del transformer y del VAE de Qwen-Image-2.1 por copias locales.
- La codificacion de instrucciones nuevas requiere transformers >= 5.
- El modelo no soporta tool calling ni agentes; no es adecuado para integraciones como asistente generalista.
- No se publican benchmarks ni cifras de latencia; cualquier estimacion de rendimiento debe hacerse internamente.
- Al ser un lanzamiento reciente (creado y actualizado el 28 de diciembre de 2026) con 0 descargas y 0 likes, no existe evidencia comunitaria de uso ni validacion independiente.

## Enlaces

- Hugging Face: https://huggingface.co/moxin-org/ImageWAM-Qwen-Image-2.1-RoboTwin
- Paper ImageWAM: https://arxiv.org/abs/2606.19531 (referencia arxiv:2606.19531)
- Modelo de referencia FLUX.2-4B RoboTwin: https://huggingface.co/yuyangalin/ImageWAM-FLUX.2-4B-RoboTwin
- Modelo base Qwen-Image-2.1: https://huggingface.co/Qwen/Qwen-Image-2.1
- Conjunto de datos: https://huggingface.co/datasets/yuanty/robotwin2.0-fastwam
- Contribucion de Jingwu Luo: https://huggingface.co/JingwuLuo/imagewam-qwenimage2.1-robotwin
- Licencia: https://huggingface.co/moxin-org/ImageWAM-Qwen-Image-2.1-RoboTwin/blob/main/LICENSE
- Aviso: https://huggingface.co/moxin-org/ImageWAM-Qwen-Image-2.1-RoboTwin/blob/main/NOTICE
- Notas de revision y checksums: https://huggingface.co/moxin-org/ImageWAM-Qwen-Image-2.1-RoboTwin/blob/main/MOXIN_RELEASE.md
