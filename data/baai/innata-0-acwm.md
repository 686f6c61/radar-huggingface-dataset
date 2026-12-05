# BAAI/Innata-0-ACWM

## Resumen

Innata-0-ACWM es un modelo de mundo (world model) condicionado por acciones desarrollado por BAAI (Beijing Academy of Artificial Intelligence) dentro del proyecto Innata-0. Su funcion es predecir video a partir de una observacion inicial (una imagen de 736 × 544) y una secuencia de acciones de robot normalizadas, concretamente acciones absolutas de efector final en el formato RoboTwin con 20 valores por fotograma a 16 Hz. No es un modelo de lenguaje ni un generador de video generico: es un simulador aprendido de dinamica visual orientado a la investigacion en robotica y aprendizaje por refuerzo basado en modelo.

El checkpoint contiene aproximadamente 15.750 millones de parametros (15.749.524.912 segun los tensores safetensors) distribuidos en dos torres de modelo y siete shards en formato safetensors, con un tamano de repositorio de 31,5 GB. Esta version publicada contiene los pesos promediados por media movil exponencial (EMA), lo que suele indicar un checkpoint estabilizado para inferencia mas que un estado intermedio de entrenamiento.

Su relevancia actual radica en que los world models condicionados por acciones son una pieza clave para planificacion, evaluacion de politicas y generacion de datos sinteticos en robotica, y este checkpoint se publica bajo licencia Apache 2.0 con codigo de inferencia y guia de evaluacion reproducibles sobre el benchmark WorldArena 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo de mundo condicionado por acciones con dos torres (detalle interno no disponible); tag de pipeline `cosmos3_omni`; requiere VAE Wan2.2 |
| Parametros totales | 15.749.524.912 (~15,75 B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible (entrada: imagen inicial 736 × 544 + secuencia de acciones a 16 Hz; numero maximo de fotogramas no especificado) |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors sin cuantizar) |
| Idiomas soportados | no disponible (caption de tarea; idioma no especificado) |
| Licencia | Apache 2.0 (pesos); el codigo de inferencia y el VAE Wan2.2 tienen terminos propios |
| Formato de pesos | safetensors (7 shards, ~31,5 GB); VAE externo en `.pth` (Wan2.2_VAE.pth) |

## Arquitectura y entrenamiento

La model card describe el modelo como un world model condicionado por acciones con dos torres ("two model towers") y aproximadamente 15,75 B de parametros. La informacion publicada no detalla la composicion interna de esas torres, el tipo de bloques (transformer denso, difusion, hibrido u otro) ni el mecanismo exacto de inyeccion de las acciones. El tag `cosmos3_omni` y el uso obligatorio del VAE de Wan2.2-TI2V-5B para codificar y decodificar video sugieren una arquitectura generativa de video latente que reutiliza un autoencoder externo, pero la model card no confirma el paradigma de generacion.

El contrato de entrada es explicito: imagen inicial de 736 × 544, un caption de tarea en el formato del ejemplo de inferencia y acciones absolutas de efector final normalizadas (20 valores por fotograma, 16 Hz). La salida es un video predicho. El checkpoint distribuido contiene pesos EMA. No se especifican en la informacion disponible el volumen de datos de entrenamiento, la composicion del dataset, ni si se aplicaron etapas de RLHF, DPO o ajuste por preferencias; tampoco se detallan innovaciones como decodificacion especulativa o atencion lineal.

## Capacidades

- Prediccion de video condicionada por acciones: genera fotogramas futuros a partir de una observacion inicial y una trayectoria de acciones de robot.
- Simulacion aprendida de dinamica para entornos de manipulacion tipo RoboTwin, con acciones de efector final absolutas.
- Condicionamiento por lenguaje: acepta un caption de tarea que describe el objetivo, en el formato definido por el ejemplo de inferencia.
- Generacion de rollouts multi-paso: la secuencia de acciones se consume fotograma a fotograma a 16 Hz, lo que permite simular episodios completos.
- Evaluacion de politicas de robot: el modelo puede actuar como simulador para puntuar politicas contra el protocolo WorldArena 2.0 Track 1.
- Generacion de datos sinteticos de video para aumento de dataset en robotica.
- No se documentan capacidades de tool calling, function calling, agentes de texto, razonamiento simbolico, matematicas, vision general, audio ni modo de razonamiento explicito.

## Casos de uso

- Evaluacion de politicas de manipulacion: ejecutar una politica candidata contra el world model en lugar del simulador fisico, generando episodios completos y midiendo exito con el protocolo de WorldArena 2.0 Track 1. Es adecuado porque el modelo acepta directamente acciones de efector final a 16 Hz y produce video evaluable.
- Generacion de datos sinteticos para entrenamiento: producir rollouts de video etiquetados con acciones para aumentar el dataset de una politica, especialmente en tareas donde la recoleccion real es costosa.
- Planificacion basada en modelo (model-based planning): usar el modelo para desplegar mentalmente varias secuencias de acciones desde una observacion dada y seleccionar la que produce la prediccion visual mas coherente con el objetivo descrito en el caption.
- Validacion de preprocesado y convenciones de acciones: comparar el comportamiento del modelo con distintas normalizaciones de acciones RoboTwin para detectar errores de pipeline antes de desplegar en robot real.
- Investigacion en world models: banco de pruebas reproducible para estudiar como la precision de la prediccion visual decae con el horizonte temporal y como afecta el caption de tarea.
- Pruebas de regresion de entornos simulados: contrastar un simulador fisico existente con las predicciones del modelo para detectar discrepancias de dinamica o de calibracion.
- Demostraciones y prototipado rapido: generar videos de resultado de una tarea descrita en lenguaje sin necesidad de ejecutar el robot, util para comunicacion tecnica y revision de disenos de tarea.

## Benchmarks y rendimiento

| Benchmark | Resultado | Notas |
|---|---|---|
| WorldArena 2.0 Track 1 | 67,63 | Puntuacion del technical report; la reevaluacion con este release genero los 1.000 episodios y completo el scoring de 8 de las 15 metricas, pero la puntuacion global nueva aun no se ha calculado |

No se han publicado en la informacion disponible resultados de MMLU, HumanEval, GSM8K ni de otros benchmarks de lenguaje, lo cual es coherente con la naturaleza del modelo (generacion de video condicionada por acciones, no modelo de lenguaje).

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita. Con 15,75 B de parametros en precision de entrenamiento (probablemente bf16/fp16), los pesos ocupan del orden de 31,5 GB, por lo que se necesita al menos una GPU con 40 GB o mas para cargar el checkpoint completo sin cuantizar; a ello hay que sumar el VAE Wan2.2 y las activaciones de video.
- GPU recomendadas: la model card exige una GPU NVIDIA compatible con CUDA 13; por el volumen de pesos, A100 80 GB, H100 o GPUs profesionales de 48 GB o mas son las opciones realistas. No se confirma soporte en RTX 4090 (24 GB) con los pesos publicados.
- Cabe en GPU consumer: no disponible; con 31,5 GB de pesos en safetensors no cabe en una GPU de 24 GB sin cuantizacion, y no se documentan recetas de cuantizacion.
- Opciones de despliegue: el repositorio oficial `innata-framework-inference` con `uv` (grupo `cu130`), Python 3.13 y el script `examples/release-smoke/run.py`. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que ademas no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Innata-0-ACWM (BAAI) | ~15,75 B | Imagen 736 × 544 + acciones 20 valores/fotograma a 16 Hz | World model de video condicionado por acciones | Apache 2.0 (pesos) | Hugging Face, codigo de inferencia publico |
| Modelos comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone en la informacion proporcionada de datos verificables sobre modelos alternativos de la misma categoria (world models condicionados por acciones) como para establecer una comparacion con parametros, contexto y rendimiento. Se indica "no disponible" en lugar de estimar cifras.

## Limitaciones y advertencias

- Checkpoint de investigacion: la model card lo describe explicitamente como research checkpoint; no se garantiza robustez fuera de la distribucion de tareas de entrenamiento.
- Dependencia fuerte del preprocesado: los resultados dependen de la imagen inicial, el caption, los ajustes de muestreo, el hardware y la distribucion de tareas; pequenos errores en la normalizacion de acciones o en el formato del caption degradan la salida.
- Convenciones de accion rigidas: solo se documenta el formato RoboTwin de acciones absolutas de efector final con 20 valores por fotograma a 16 Hz; otros robots o espacios de accion no estan soportados segun la informacion disponible.
- Evaluacion incompleta: la puntuacion global de la reevaluacion con este release no se ha calculado (solo 8 de 15 metricas puntuadas), por lo que el 67,63 corresponde al technical report y no necesariamente a este checkpoint.
- Riesgo de alucinacion visual: como modelo generativo de video, puede producir dinamicas fisicamente plausibles pero incorrectas; no debe usarse como sustituto de validacion en robot real sin supervision.
- Licencias encadenadas: los pesos son Apache 2.0, pero el VAE Wan2.2 se descarga por separado con sus propios terminos, y el repositorio de inferencia, el dataset, el evaluador y el tokenizer pueden tener condiciones adicionales.
- Idiomas: no se especifica que idiomas admite el caption de tarea ni como se comporta con textos fuera del ingles.
- Sesgos: no se documentan sesgos conocidos en la informacion disponible; al entrenarse presumiblemente con datos de robotica, heredara los sesgos de escenas, objetos y morfologias presentes en ese corpus.
- Sin datos de cuantizacion ni de despliegue en hardware consumer, lo que limita su uso fuera de entornos con GPUs de datacenter.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/BAAI/Innata-0-ACWM
- Pagina del proyecto: https://baai-eai.github.io/innata-0/
- Technical report (arXiv): https://arxiv.org/abs/2611.30254
- Codigo de inferencia: https://github.com/baai-eai/innata-framework-inference
- Guia del smoke test: https://github.com/baai-eai/innata-framework-inference/blob/main/docs/release-smoke.md
- Guia de evaluacion: https://github.com/baai-eai/innata-framework-inference/blob/main/docs/release-evaluation.md
- Guia de WorldArena: https://github.com/baai-eai/innata-framework-inference/blob/main/docs/acwm-worldarena.md
- VAE Wan2.2 (dependencia externa): https://huggingface.co/Wan-AI/Wan2.2-TI2V-5B
- Licencia Apache 2.0: https://huggingface.co/BAAI/Innata-0-ACWM/blob/main/LICENSE
