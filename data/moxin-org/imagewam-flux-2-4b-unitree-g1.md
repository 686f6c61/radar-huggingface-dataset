# moxin-org/ImageWAM-FLUX.2-4B-Unitree-G1

## Resumen

ImageWAM-FLUX.2-4B-Unitree-G1 es una política robótica bimanual publicada por el equipo de robótica de Moxin, construida sobre la arquitectura ImageWAM (world-action model de imagen) y con el modelo generativo FLUX.2 [klein] base 4B de Black Forest Labs como backbone visual. El modelo toma tres vistas RGB de las cámaras del robot (cabeza y dos muñecas), el estado propioceptivo de 16 valores y una instrucción textual, y predice un bloque de 16 acciones futuras para un Unitree G1 a 30 Hz.

Su relevancia radica en que aplica un modelo de difusión de imágenes de 4.000 millones de parámetros a la predicción de acciones robóticas mediante un enfoque de world-action model: la salida conjunta incluye, de forma opcional, el fotograma predicho 16 pasos en el futuro, lo que permite evaluar la coherencia visual de la planificación además de la precisión de la acción. Ha sido entrenado específicamente sobre cuatro tareas del conjunto de datos LGG100 (drawer, biomanual, simple-pick y Stack-the-cubes).

La ficha se publica bajo licencia Apache 2.0, con un único checkpoint final en formato PyTorch de 9,04 GB, y la evaluación reportada es exclusivamente offline (error medio absoluto de 0,0209 radianes en juntas de brazo). No se han publicado resultados de éxito en bucle cerrado sobre un robot físico.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | World-action model de imagen sobre backbone FLUX.2 [klein] base 4B (transformer de difusion) con codificador de estado propioceptivo |
| Parametros totales | 4.000 millones aproximadamente en el backbone; no se detalla el total exacto de la politica completa |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 128 posiciones de texto (embeddings fijos por tarea); 16 acciones por bloque |
| Tipos de cuantizacion | No disponible (solo checkpoint PyTorch en punto flotante) |
| Idiomas soportados | no disponibles (las instrucciones de tarea son en ingles) |
| Licencia | Apache 2.0 |
| Formato de pesos | PyTorch (`checkpoints/weights/step_027950.pt`, 9,04 GB); VAE en `ae.safetensors` de FLUX.2-dev |

## Arquitectura y entrenamiento

ImageWAM combina un backbone generativo de imagenes FLUX.2 [klein] base 4B con un codificador de estado propioceptivo que mapea los 16 valores normalizados del robot a un unico token, situado a continuacion de los tokens validos de texto. La entrada visual son tres vistas de camara (cam_left_high 192×256, cam_left_wrist 96×128 y cam_right_wrist 96×128) mosaico en una imagen 288×256 en el formato compacto de RoboTwin, codificada por el VAE de FLUX.2. El texto de la tarea se envuelve en la plantilla "A video recorded from a robot's point of view executing the following instruction: {task}" y se codifica con los estados ocultos de las capas 9, 18 y 27 de Qwen3-4B concatenados, dando 128 posiciones y 7.680 caracteristicas por posicion.

El entrenamiento se realizo sobre cuatro tareas del conjunto LGG100 (drawer, biomanual, simple-pick y Stack-the-cubes), con 27.950 pasos completados. La salida principal es un bloque de acciones [16, 16] (16 acciones futuras, 0,53 s a 30 Hz) con el mismo esquema de 16 dimensiones que el estado (7 articulaciones por brazo mas dos pinzas Dex1). La rama de video es opcional y predice el fotograma en t+16. El modelo conserva la relacion temporal de los datos: la accion grabada precede al estado grabado en unas 3 muestras y las imagenes de camara tienen un retraso de unos 100 ms respecto al estado articular.

## Capacidades

- Prediccion de bloques de 16 acciones bimanuales (juntas y pinzas) para el Unitree G1 a 30 Hz.
- World-action modeling: prediccion opcional del fotograma futuro a t+16 para verificar coherencia visual de la planificacion.
- Fusion multimodal de tres vistas RGB (mosaico RoboTwin), estado propioceptivo de 16 valores e instruccion textual.
- Soporte de multiples instrucciones de tarea mediante embeddings de texto precalculados (text_cache) para las cuatro tareas de entrenamiento.
- Codificacion de texto en ingles con Qwen3-4B (capas 9, 18 y 27 concatenadas).
- No dispone de tool calling, function calling ni modo de razonamiento explicito.
- No incluye capacidades de vision general, audio ni generacion de lenguaje.

## Casos de uso

- Manipulacion bimanual de cajones: el modelo ejecuta la tarea drawer abriendo un cajon con el brazo mas cercano, cogiendo un cubo morado con el otro brazo, colocandolo dentro y cerrando el cajon, gracias a su prediccion de 16 acciones futuras por bloque a 30 Hz.
- Transferencia de objetos entre superficies: con la tarea biomanual, el modelo mueve dos tazas a sus respectivas bases manteniendo el estado de ambas pinzas Dex1 en la prediccion, lo que permite coordinar los dos brazos sin colisiones.
- Pick-and-place simple en lineas de ensamblaje: la tarea simple-pick usa una unica instruccion para coger un cubo y dejarlo en una caja, adecuada como politica base para picking de objetos pequenos en entornos controlados.
- Apilamiento por color: la tarea Stack-the-cubes permite planificar una secuencia de tres bloques ordenados por color, con la rama de video opcional para comprobar la posicion del bloque antes de apilar.
- Evaluacion offline de politicas robóticas: el checkpoint permite medir el error medio absoluto de las juntas (0,0209 radianes sobre 316 muestras de cuatro episodios) y el error visual del fotograma predicho antes de desplegar en hardware.
- Investigacion en world-action models: el modelo sirve como referencia para estudiar la transferencia de backbones de difusion de imagenes a control robotico y comparar arquitecturas (FLUX.2, Qwen-Image-2.1 y otras) con la misma interfaz.
- Integracion en robótica de investigacion con Unitree G1: al ser Apache 2.0 y usar PyTorch, puede integrarse en pipelines de simulacion o recogida de datos para generar politicas iniciales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El unico dato numerico reportado es una evaluacion offline: error medio absoluto de la articulacion del brazo de 0,0209 radianes sobre 316 muestras de cuatro episodios retenidos. El exito en bucle cerrado sobre un G1 fisico no se ha medido.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el checkpoint final ocupa 9,04 GB en PyTorch, por lo que se requiere al menos esa cantidad en GPU mas el VAE y los tensores de activacion.
- GPU recomendadas: no disponibles; por tamano del backbone (4B) y el checkpoint, GPUs de 24 GB o mas son el minimo razonable para inferencia en precision completa.
- No se confirma que quepa en GPUs de consumo; una RTX 4090 de 24 GB es el limite inferior probable, no validado en la informacion proporcionada.
- Opciones de despliegue: inferencia en PyTorch (el repositorio no incluye conversiones GGUF ni Ollama); no se mencionan vLLM, llama.cpp ni TGI.
- Latencia y throughput: control a 30 Hz (periodo de 33 ms) segun la tasa de datos, pero no se reporta latencia medida del modelo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / salida | Licencia | Disponibilidad |
|---|---|---|---|---|
| ImageWAM-FLUX.2-4B-Unitree-G1 | ~4B (backbone FLUX.2 klein) | 128 tokens de texto, bloque de 16 acciones, 1 fotograma futuro | Apache 2.0 | Hugging Face (moxin-org) |
| Variante ImageWAM con Qwen-Image-2.1 | No disponible | Misma interfaz | No disponible | Mencionada en la model card |
| Variante ImageWAM con FLUX.2 9B | No disponible | Misma interfaz, texto con Qwen3-8B (12.288 dims) | No disponible | Mencionada en la model card |

No se dispone de resultados comparativos de rendimiento entre estas variantes ni frente a otras politicas roboticas en la informacion proporcionada.

## Limitaciones y advertencias

- La evaluacion es exclusivamente offline: no hay mediciones de exito en bucle cerrado sobre un Unitree G1 fisico, por lo que la fiabilidad real de despliegue no esta validada.
- El modelo esta especializado en cuatro tareas concretas de LGG100; no generaliza a instrucciones arbitrarias fuera de los embeddings de text_cache.
- Solo se publican embeddings fijos de texto para las cuatro tareas de entrenamiento (128 posiciones, 7.680 caracteristicas), lo que limita el uso con nuevas instrucciones sin recalcular el codificador Qwen3-4B.
- Sensibilidad a la sincronizacion temporal: el despliegue debe mantener la relacion de retraso entre imagenes de camara (unos 100 ms respecto al estado articular) y acciones grabadas (unas 3 muestras de adelanto).
- La salida de acciones y estados requiere desnormalizacion con dataset_stats.json; errores en esta normalizacion degradan la precision.
- Al estar entrenado con datos especificos del Unitree G1 y de camaras concreta (cam_left_high, cam_left_wrist, cam_right_wrist), no es directamente portable a otras plataformas sin reentrenamiento.
- No se dispone de informacion sobre sesgos, alucinacion visual ni comportamiento fuera de la distribucion de entrenamiento.
- La licencia Apache 2.0 permite uso comercial, pero el backbone base FLUX.2 [klein] base 4B y el VAE de FLUX.2-dev deben verificarse por separado (en la informacion disponible no se detalla su licencia).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/moxin-org/ImageWAM-FLUX.2-4B-Unitree-G1
- Licencia: https://huggingface.co/moxin-org/ImageWAM-FLUX.2-4B-Unitree-G1/blob/main/LICENSE.md
- Notas de revision y checksums: https://huggingface.co/moxin-org/ImageWAM-FLUX.2-4B-Unitree-G1/blob/main/MOXIN_RELEASE.md
- Codigo de entrenamiento: https://github.com/luo-jingw/ImageWAMFT
- Evaluacion offline: https://github.com/luo-jingw/ImageWAMFT/blob/ef76204864478a9f2624acf35e203a4416c0f802/docs/g1_training_results.md
- Arquitectura ImageWAM: https://github.com/yuyangalin/ImageWAM
- Paper original: https://arxiv.org/abs/2606.19531
- Repositorio de checkpoints fuente: https://huggingface.co/JingwuLuo/ImageWAM3backbones
- Modelo base: https://huggingface.co/black-forest-labs/FLUX.2-klein-base-4B
