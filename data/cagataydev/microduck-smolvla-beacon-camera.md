# cagataydev/microduck-smolvla-beacon-camera

## Resumen

MicroDuck SmolVLA Camera es un checkpoint de politica visomotora (VLA, vision-language-action) para robotica simulada, desarrollado por el usuario cagataydev y publicado bajo licencia Apache 2.0. Se trata de un fine-tune del checkpoint `cagataydev/microduck-smolvla-beacon-varied`, que a su vez parte de SmolVLA, y esta especializado en una tarea concreta: un pato virtual que debe aproximarse a un poste rojo o azul dentro de un entorno de simulacion MuJoCo, respetando un margen de holgura (clearance) y deteniendose de forma fiable.

El modelo tiene 450.046.176 parametros (unos 450 millones) y un tamano de repositorio de 1,2 GB en formato safetensors, gestionado mediante la libreria LeRobot. Su relevancia actual radica en que documenta de forma muy transparente un experimento de aumento de datos sobre la camara (variaciones de brillo, desplazamiento vertical y oscilacion de imagen) y su efecto medible en la tasa de exito, algo poco habitual en fichas de modelos roboticos.

No es un modelo de lenguaje generalista: no genera texto libre ni codigo, sino comandos de accion a partir de imagenes y consignas en ingles. Su utilidad esta acotada a investigacion en politicas VLA, evaluacion de robustez perceptiva y desarrollo de controladores de parada sobre entornos simulados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VLA (vision-language-action) basada en SmolVLA; detalles internos de capas no disponibles |
| Parametros totales | 450.046.176 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible (entrada de imagen 128 x 128 y consigna textual; sin ventana de contexto declarada) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (las consignas de evaluacion estan en ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (libreria lerobot) |

## Arquitectura y entrenamiento

El modelo sigue el paradigma SmolVLA: una politica que recibe observaciones visuales (proyeccion estabilizada de 128 x 128 pixeles) junto con una consigna en lenguaje natural y emite comandos de accion. La ficha del autor no detalla el numero de capas, la dimension oculta ni el mecanismo de fusion entre el codificador visual y el modulo de lenguaje, por lo que esos datos quedan como no disponibles.

El entrenamiento parte del checkpoint de 28 plantillas `microduck-smolvla-beacon-varied` y aplica 1.600 actualizaciones adicionales sobre el mismo conjunto de demostraciones (`cagataydev/microduck-beacon-demonstrations`), ejecutadas en un nodo H200. Durante el fine-tune se aplica aumento de datos sobre la imagen de camara: desplazamiento aleatorio, variacion de brillo y de ganancia por canal, dejando aproximadamente un 20 % de las muestras sin transformar. Las seis primeras peticiones emparejadas de cada lote comparten una transformacion identica. La seleccion del checkpoint final se hizo por error minimo de comando en validacion, en el paso 1600. No se menciona uso de RLHF ni DPO.

## Capacidades

- Generacion de comandos de accion para un agente simulado a partir de imagen y consigna textual.
- Navegacion hacia objetivos identificados por color (poste rojo o azul) en escenas sinteticas.
- Control de parada: el checkpoint aprende a detenerse ante el poste, aunque el comportamiento de parada depende de la calibracion y el autor recomienda una regla externa adicional.
- Robustez perceptiva parcial frente a condiciones de camara degradadas: 60 % de brillo, desplazamiento de 6 pixeles hacia abajo y oscilacion de hasta 3 pixeles horizontales y 5 verticales.
- Interpretacion de consignas en ingles con varias plantillas (cuatro plantillas nuevas en la evaluacion de robustez).
- No soporta tool calling, function calling, razonamiento multi-paso simbolico, vision general, audio ni generacion de texto libre.

## Casos de uso

- Evaluacion de robustez perceptiva en robotica simulada: el checkpoint permite medir, con escenas y semillas identicas, cuanto degrada el rendimiento una camara con brillo reducido o vibracion, lo que sirve para decidir si merece la pena aumentar datos antes de entrenar.
- Desarrollo de controladores de parada: el autor demuestra que anadir una regla externa basada en el tamano aparente del poste eleva los aciertos de 474/512 a 509/512 y elimina las violaciones de holgura, por lo que el modelo sirve como base para investigar politicas de frenado.
- Banco de pruebas reproducible de politicas VLA: el repositorio incluye `beacon_stop_eval.py`, que ejecuta comparativas locales entre el checkpoint padre y el adaptado sin necesidad de hardware real.
- Investigacion en aumento de datos visual: al comparar el padre (224/256) con el adaptado (241/256) bajo las mismas 32 semillas, se puede cuantificar el beneficio del data augmentation sobre la camara.
- Docencia y prototipado en MuJoCo: el modelo y sus scripts de evaluacion permiten montar un laboratorio de robotica simulado de bajo coste en una GPU de consumo.
- Referencia metodologica para fichas tecnicas: el autor publica metricas por condicion, trayectorias grabadas y codigo del evaluador, lo que lo convierte en un ejemplo de evaluacion transparente para otros equipos.
- Validacion de pipelines LeRobot: al estar empaquetado con la libreria lerobot y en safetensors, sirve para probar la carga, inferencia y registro de checkpoints en ese ecosistema.

## Benchmarks y rendimiento

| Evaluacion | Checkpoint padre | Este checkpoint | Violaciones de holgura |
|---|---:|---:|---:|
| Aproximaciones, evaluacion ciega (256 layouts) | no disponible | 1.907 / 2.048 | 31 |
| Aproximaciones, escenas nuevas (64 layouts) | 58 / 64 | 61 / 64 | 2 en ambos |
| Condicion estandar (64) | 60 / 64 | 61 / 64 | 0 -> 0 |
| Brillo al 60 % (64) | 55 / 64 | 62 / 64 | 1 -> 0 |
| Desplazamiento 6 pixeles abajo (64) | 52 / 64 | 56 / 64 | 4 -> 2 |
| Imagen oscilante (64) | 57 / 64 | 62 / 64 | 1 -> 1 |
| Total cuatro condiciones (256) | 224 / 256 | 241 / 256 | 6 en el padre |
| Nuevos layouts, controlador externo de parada (512) | no aplica | 509 / 512 | 0 |
| Nuevos layouts, solo pesos (512) | no aplica | 474 / 512 | 5 |

Pares completos con el checkpoint adaptado: 29/32 en estandar, 30/32 con brillo reducido, 24/32 con desplazamiento y 30/32 con oscilacion. Con el controlador externo de parada, las ocho peticiones se completan en 62 de 64 casos, frente a 47 de 64 usando solo los pesos.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 450 millones de parametros en safetensors (1,2 GB de repositorio) cabe holgadamente en GPU de consumo, aunque el autor no publica cifras de memoria.
- GPU recomendadas: el entrenamiento se realizo en un H200; para inferencia no se indican modelos concretos.
- Cabe en GPU de consumo: si, por el tamano del checkpoint, aunque no hay confirmacion del autor ni cifras de latencia.
- Opciones de despliegue: libreria LeRobot; el script `beacon_stop_eval.py` admite `--device cuda`. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. La unica referencia temporal es que la imagen se alimenta a SmolVLA cada 0,2 segundos en la reproduccion publicada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento relevante | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| microduck-smolvla-beacon-camera (este) | 450.046.176 | no disponible | 241/256 en cuatro condiciones; 509/512 con regla externa | apache-2.0 | Hugging Face, 8 descargas |
| microduck-smolvla-beacon-varied (padre) | no disponible | no disponible | 224/256 en las mismas cuatro condiciones | no disponible | Hugging Face |
| SmolVLA (modelo base de la familia) | no disponible | no disponible | no disponible | no disponible | no disponible |

No se han identificado en la informacion proporcionada otros modelos comparables de la misma categoria con datos de rendimiento publicados.

## Limitaciones y advertencias

- Entrenado y evaluado exclusivamente en simulacion MuJoCo; el autor indica explicitamente que ningun robot real ha sido probado con este modelo.
- El resultado de 509/512 depende de un controlador de parada externo (`beacon_confirm.py`) y de una escena sintetica calibrada; los pesos por si solos no incluyen esa regla.
- El comportamiento de parada es sensible a la calibracion; sin ella, el checkpoint comete violaciones de holgura (5 en 512 intentos en la evaluacion con pesos solos).
- Las pruebas de robustez aplican transformaciones sobre pixeles (brillo, desplazamiento, oscilacion); no permiten concluir nada sobre movimiento real de camara ni distorsion de lente.
- Las evaluaciones usan escenas sinteticas y dos postes virtuales de tamano fijo, con consignas en ingles; no hay datos sobre generalizacion a otros objetos, colores o idiomas.
- La tarea es muy acotada (aproximarse y detenerse ante un poste); no es un modelo de proposito general y no debe usarse para generacion de texto, codigo o razonamiento.
- No se publican datos de sesgos, alucinacion, cuantizacion ni latencia, por lo que la evaluacion en produccion requeriria mediciones propias.
- La licencia Apache 2.0 permite uso comercial, pero el modelo depende de la libreria LeRobot y de los terminos de los checkpoints base de la familia SmolVLA, cuyas condiciones no se detallan en la informacion disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/cagataydev/microduck-smolvla-beacon-camera
- Modelo base (varied): https://huggingface.co/cagataydev/microduck-smolvla-beacon-varied
- Dataset de demostraciones: https://huggingface.co/datasets/cagataydev/microduck-beacon-demonstrations
- Coleccion MicroDuck VLA: https://huggingface.co/collections/cagataydev/microduck-vla-6b25d25d4f572e3dc34f0d03
- Evaluaciones ciegas (held-out): https://huggingface.co/datasets/cagataydev/microduck-beacon-held-out-evaluations
- Estudio de parada: https://huggingface.co/datasets/cagataydev/microduck-beacon-stop-study
- Confirmacion de parada: https://huggingface.co/datasets/cagataydev/microduck-beacon-stop-confirmation
- Video de reproduccion: https://huggingface.co/cagataydev/microduck-smolvla-beacon-camera/resolve/main/replay.mp4
- Comparativa de politicas: https://huggingface.co/cagataydev/microduck-smolvla-beacon-camera/resolve/main/comparison.mp4
- Trayectorias grabadas: https://huggingface.co/cagataydev/microduck-smolvla-beacon-camera/resolve/main/motion.tar
- Metricas de entrenamiento: https://huggingface.co/cagataydev/microduck-smolvla-beacon-camera/resolve/main/training.json
