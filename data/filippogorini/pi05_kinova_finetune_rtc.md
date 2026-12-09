# FilippoGorini/pi05_kinova_finetune_rtc

## Resumen

pi05_kinova_finetune_rtc es un ajuste fino completo del modelo vision-lenguaje-accion (VLA) π0.5 de Physical Intelligence, especializado en una unica tarea robotica: levantar un cubo azul ("lift the blue cube") con un brazo Kinova Gen3 de 6 grados de libertad equipado con pinza Robotiq 2F-85. Lo desarrolla Filippo Gorini en el marco de su tesis de master en la Universidad de Genova, y se publica como estudio piloto para probar la ejecucion asincrona mediante chunking en tiempo real durante el entrenamiento.

El modelo parte del checkpoint base de π0.5, que a su vez se construye sobre PaliGemma 3B (variante preentrenada a 224 px), y se ajusta con 60 demostraciones del dataset vla_kinova_gen3_joint_cubelift_v01. La relevancia es fundamentalmente metodologica: no busca un rendimiento de produccion, sino validar tecnicas de chunking temporal y ejecucion asincrona sobre una morfologia (embodiment) no vista durante el preentrenamiento.

El checkpoint publicado corresponde al paso 1000 de un unico run detenido de forma temprana, sin evaluacion formal. El repositorio ocupa 12,4 GB y se distribuye bajo los terminos de Gemma por derivar de PaliGemma.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-language-action basada en PaliGemma 3B (π0.5), transformer multimodal con cabecera de acciones |
| Parametros totales | aproximadamente 3B (heredados de PaliGemma 3B; no se especifica el total exacto tras el ajuste) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (el prompt es texto en ingles en minusculas, p. ej. `lift the blue cube`) |
| Licencia | Gemma Terms of Use (modelo derivado de Gemma) |
| Formato de pesos | no disponible (checkpoint openpi, servido con el fork de openpi) |

## Arquitectura y entrenamiento

El modelo es un VLA construido sobre PaliGemma 3B (google/paligemma-3b-pt-224). Recibe dos imagenes (camara externa en `base_0_rgb` y camara de muneca en `left_wrist_0_rgb`), un estado compuesto por 6 posiciones articulares en radianes mas la posicion de la pinza, y un prompt de texto. Produce chunks de 30 acciones a 30 Hz: 6 posiciones articulares absolutas en radianes mas el estado de la pinza (umbralizado a abrir/cerrar).

El ajuste fino es completo desde el checkpoint base de π0.5, con tamano de lote 32 y el calendario por defecto de openpi. La innovacion tecnica destacable es el chunking en tiempo real durante el entrenamiento (prefijo de 0 a 7 acciones), orientado a la ejecucion asincrona. No se aplico aumento por retardo de actuacion. El entrenamiento se detuvo de forma temprana en el paso 1000 dentro de un estudio piloto sin evaluacion formal.

## Capacidades

- Generacion de acciones de control articular para una tarea de manipulacion concreta (levantar un cubo azul).
- Percepcion visual multimodal a partir de dos camaras (externa y de muneca).
- Condicionamiento por instruccion de texto en ingles, en minusculas y sin puntuacion.
- Produccion de chunks de 30 acciones a 30 Hz para ejecucion asincrona.
- Control de pinza de dos estados (abrir/cerrar) mediante umbralizacion.
- Especializacion de tarea unica: no es un modelo generalista y no cubre otras tareas ni morfologias.

## Casos de uso

- Estudio de ejecucion asincrona en robotica: sirve como referencia para validar el chunking en tiempo real (prefijo de 0 a 7 acciones) y medir como afecta a la estabilidad del control en un brazo Kinova Gen3.
- Reproduccion de experimentos de tesis: permite replicar el pipeline de ajuste fino completo de π0.5 sobre 60 demostraciones y comparar con el checkpoint base.
- Prueba de transferencia entre morfologias: util para investigar como se comporta un VLA preentrenado en un embodiment no visto durante el preentrenamiento.
- Banco de pruebas de suavizado de acciones: el ripple de aproximadamente 10 Hz permite evaluar tecnicas de filtrado paso bajo antes de enviar consignas al brazo.
- Calibracion de encoders articulares: los offsets estimados de las articulaciones 2 a 5 sirven para estudiar correcciones cinematicas basadas en camara en brazos Gen3.
- Docencia y formacion en VLA: ejemplo compacto (3B, 60 demostraciones) para ilustrar el ciclo completo de datos, entrenamiento y despliegue con openpi.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente que el checkpoint 1000 pertenece a un estudio piloto sin evaluacion formal.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial; por el tamano del modelo (aproximadamente 3B) se situa en el rango de 6-8 GB en precision de 16 bits, aunque no se confirma en la documentacion.
- GPU recomendadas: no especificadas por el autor; el despliegue se realiza mediante el fork de openpi (rama `train_rtc`).
- Cabe en GPU de consumo: previsiblemente si, dado el tamano de PaliGemma 3B, aunque no hay confirmacion oficial.
- Opciones de despliegue: servidor de politicas de openpi (fork `FilippoGorini/openpi`, rama `train_rtc`). No se documentan vLLM, llama.cpp, Ollama ni TGI para este caso.
- Latencia y throughput: no disponibles; el control opera a 30 Hz con chunks de 30 acciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| pi05_kinova_finetune_rtc | aprox. 3B | no disponible | Tarea unica (cubo azul, Kinova Gen3) | Gemma Terms of Use | Hugging Face |
| π0.5 base (Physical Intelligence) | no disponible | no disponible | VLA generalista multi-tarea | no disponible | openpi (GitHub) |
| PaliGemma 3B (google/paligemma-3b-pt-224) | 3B | no disponible | Vision-lenguaje (sin control motor) | Gemma Terms of Use | Hugging Face |

No se dispone de datos de rendimiento comparativo en la informacion proporcionada.

## Limitaciones y advertencias

- Especializado en una unica tarea y un unico embodiment: no generaliza a otras tareas ni brazos sin reentrenamiento.
- Ripple de aproximadamente 10 Hz aprendido de los datos (estados publicados a 40 Hz, grabados a 30 Hz): provoca vibracion del brazo y requiere suavizado, por ejemplo filtrado paso bajo, antes de enviar consignas.
- Offsets de encoders en las articulaciones 2 a 5 (estimados, no medidos): +0,748 grados, +0,330 grados, -3,994 grados y -0,162 grados. La correccion propuesta no ha sido probada.
- Entrenamiento detenido de forma temprana en el paso 1000, sin evaluacion formal: el rendimiento real no esta cuantificado.
- Dataset piloto de solo 60 demostraciones, lo que limita la robustez y la cobertura de condiciones.
- Licencia Gemma: uso comercial sujeto a los Gemma Terms of Use y a la Gemma Prohibited Use Policy; los datasets tienen licencia separada.
- Riesgo de alucinacion y sesgos: no documentados por el autor; al ser un modelo de accion, el fallo se manifiesta como movimientos incorrectos o inestables.
- Idiomas: solo se documenta prompt en ingles en minusculas y sin puntuacion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/FilippoGorini/pi05_kinova_finetune_rtc
- Dataset: https://huggingface.co/datasets/FilippoGorini/vla_kinova_gen3_joint_cubelift_v01
- Fork de openpi (rama `train_rtc`): https://github.com/FilippoGorini/openpi
- Repositorio openpi de Physical Intelligence: https://github.com/Physical-Intelligence/openpi
- Modelo base PaliGemma: https://huggingface.co/google/paligemma-3b-pt-224
- Terminos de uso de Gemma: https://gemma.ai/resources/terms
- Politica de uso prohibido de Gemma: https://gemma.ai/resources/prohibited-use/
