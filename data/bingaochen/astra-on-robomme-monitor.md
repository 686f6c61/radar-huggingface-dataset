# bingaochen/Astra-on-RoboMME-Monitor

## Resumen

Astra-on-RoboMME-Monitor es un adaptador LoRA entrenado sobre el modelo vision-lenguaje Qwen3-VL-4B-Instruct, desarrollado por bingaochen como componente del sistema Astra-on-RoboMME. Su funcion es acotada y especializada: actua como monitor de completitud visual de subobjetivos en tareas de robotica, determinando a partir de observaciones visuales causales si el subobjetivo actual de un robot ha sido completado. La salida del modelo es estrictamente un valor booleano (`true` o `false`); no genera acciones de robot ni texto libre.

El modelo no es un VLA (vision-language-action) completo, sino un modulo de supervision dentro de un pipeline mayor de manipulacion robotica. Se apoya en la capacidad de razonamiento visual de Qwen3-VL-4B-Instruct, un transformer multimodal de 4.000 millones de parametros, y anade un adaptador de rango 16 sobre las capas lineales del modelo de lenguaje, manteniendo congelados el codificador visual y el alineador.

Su relevancia actual radica en la creciente necesidad de mecanismos de verificacion de progreso en agentes roboticos de multiples pasos: en lugar de depender de heuristicas de estado o de senales de recompensa dispersas, este monitor aprende a juzgar la finalizacion de subobjetivos directamente desde una ventana temporal de imagenes de camara frontal y de muneca. El repositorio es pequeno (0,1 GB) y la licencia Apache-2.0 facilita su reutilizacion, aunque el contrato de entrada es muy especifico y no admite sustituciones genericas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA sobre Qwen3-VL-4B-Instruct (transformer multimodal vision-lenguaje) |
| Parametros totales | 4.000 millones (modelo base); adaptador LoRA de 132.195.448 bytes |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (el contrato de entrada fija 10 imagenes y limita la generacion a 8 tokens) |
| Tipos de cuantizacion | no disponible (el stack original usa bf16) |
| Idiomas soportados | en |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (adapter_model.safetensors) + adapter_config.json |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen3-VL-4B-Instruct, un modelo vision-lenguaje con codificador visual y alineador multimodal congelados durante el entrenamiento. El LoRA tiene rango 16 y alpha 32, y se inserta exclusivamente en las capas lineales del modelo de lenguaje. El entrenamiento parte de un LoRA nuevo (no continuado) y se ejecuta durante 2.246 pasos, equivalentes a 2 epocas sobre 71.835 muestras, con un batch efectivo de 64 (8 GPUs, microbatch 4, acumulacion 2), tasa de aprendizaje 1e-4 y semilla 42. Se reservan 7.029 muestras de demostracion para validacion.

La supervision proviene de demostraciones grabadas de RoboMME en fase de demostracion. Se excluyen fronteras de etapa ambiguas y entradas visuales identicas con etiquetas conflictivas; las etiquetas de etapa terminal usan la lista de tareas completadas y las de espera en StopCube usan eventos de aproximacion. La inferencia original emplea MS-Swift `PtEngine` con bf16, FlashAttention 2, `max_tokens=8` y temperatura 0, ademas de un parche en el patch-embedding. El contrato de entrada es estricto: nombre de tarea, instruccion en lenguaje natural, subobjetivo actual y 10 imagenes ordenadas (ocho observaciones frontales muestreadas cada tres pasos de entorno, la observacion frontal al emitir el comando y la observacion actual de la camara de muneca).

## Capacidades

- Clasificacion binaria de completitud de subobjetivos roboticos a partir de imagenes.
- Razonamiento visual temporal sobre una ventana de 10 imagenes con orden causal fijo.
- Integracion de vistas de camara frontal y de muneca en una unica decision.
- Salida estrictamente booleana (`true`/`false`), parseada de forma estricta por el runner.
- No genera acciones de robot, texto libre ni explicaciones.
- No soporta tool calling ni function calling.
- No esta disenado para razonamiento multi-paso agente mas alla de la decision de completitud.
- Capacidad multilingue limitada al ingles segun la model card.
- No dispone de modo thinking, audio ni otras modalidades adicionales a la vision.

## Casos de uso

- Supervision de subobjetivos en pipelines de manipulacion robotica: el monitor recibe la ventana causal de imagenes y decide si el subobjetivo actual ha terminado, permitiendo al planificador avanzar a la siguiente etapa sin heuristicas manuales de estado.
- Verificacion de finalizacion en tareas de pick-and-place: con la imagen de muneca y la secuencia frontal, el modelo puede confirmar si el objeto ha sido depositado en la ubicacion objetivo antes de emitir la siguiente orden.
- Deteccion de esperas en tareas con obstaculos o puertas (StopCube): las etiquetas de aproximacion permiten al monitor reconocer cuando el robot debe esperar en lugar de considerar la etapa completada.
- Evaluacion cerrada de politicas VLA: integrado en el runner de Astra-on-RoboMME, sirve para medir la tasa de exito por subobjetivo en el split de test oficial, con reproducibilidad mediante hashes y revisiones fijadas.
- Reintento y recuperacion de errores: si el monitor devuelve `false` tras un numero de pasos, el sistema puede reemitir el comando, lo que genera una nueva instancia de comando y una nueva imagen de referencia.
- Investigacion en supervision de progreso: como modulo independiente del VLA, permite estudiar el impacto de monitores visuales frente a senales de recompensa en el aprendizaje y la evaluacion de agentes roboticos.
- Filtrado de datos de demostracion: las etiquetas de completitud pueden usarse para segmentar demostraciones grabadas en subobjetivos y construir datasets de entrenamiento mas limpios.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el modelo base de 4.000 millones de parametros en bf16 requiere aproximadamente 8-9 GB solo para pesos, mas memoria para el codificador visual, el adaptador y las 10 imagenes de entrada.
- GPU recomendadas: cualquier GPU CUDA compatible con FlashAttention; el entrenamiento uso 8 GPUs (modelo no especificado).
- Cabe en GPU de consumo: probablemente si en tarjetas con 16 GB o mas (RTX 4080/4090, RTX A5000), aunque no esta verificado en la informacion proporcionada.
- Opciones de despliegue: el stack validado es MS-Swift `PtEngine` con PEFT, Transformers 4.57.3, PyTorch 2.9.1, PEFT 0.18.1 y FlashAttention 2.8.3; no se valida un pipeline generico de Transformers ni un chat prompt estandar.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Astra-on-RoboMME-Monitor | 4.000 M (base) + LoRA | no disponible | Monitor binario de completitud visual | Apache-2.0 | Hugging Face (adaptador) |
| Qwen3-VL-4B-Instruct | 4.000 M | no disponible en la informacion | Vision-lenguaje general | no disponible en la informacion | Hugging Face |
| Monitores heuristicos de estado | no aplica | no aplica | Verificacion de progreso por reglas | variable | Codigo propio |

No se dispone de datos de rendimiento comparativo entre estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo solo emite `true` o `false`; no produce acciones ni explicaciones, por lo que no puede sustituir a un VLA.
- El contrato de entrada es estricto: 10 imagenes en un orden concreto y plantillas de texto que deben coincidir con `examples/champ/input_contract.py`. Un prompt de chat generico no es un sustituto validado.
- El modelo base no esta incluido en el repositorio y debe descargarse por separado con la revision fijada `ebb281ec70b05090aa6165b016eac8ec08e71b17`.
- La instantanea historica del modelo base en GCP no se ha comparado byte a byte con esa revision, lo que introduce un riesgo de reproducibilidad.
- El entrenamiento se detuvo en el paso final sin seleccion por validacion, lo que puede implicar sobreajuste o una eleccion suboptima del checkpoint.
- La regeneracion del dataset desde las demostraciones HDF5 originales no esta completamente empaquetada, lo que limita la reproducibilidad del entrenamiento.
- Riesgo de alucinacion en la decision booleana ante entradas fuera de distribucion o ventanas visuales ambiguas.
- Sesgos conocidos: no documentados en la informacion disponible; al entrenarse solo con datos de RoboMME, la generalizacion a otros entornos roboticos es incierta.
- Idioma limitado al ingles; las instrucciones y plantillas deben respetar ese idioma.
- Licencia Apache-2.0 para el adaptador, pero el modelo base Qwen, el entorno RoboMME y el VLA preentrenado conservan sus propias licencias y atribuciones, que deben verificarse para uso comercial.
- El stack de inferencia requiere una compilacion compatible de FlashAttention y un entorno Python aislado del entorno JAX/VLA.

## Enlaces

- Hugging Face: https://huggingface.co/bingaochen/Astra-on-RoboMME-Monitor
- Modelo base: https://huggingface.co/Qwen/Qwen3-VL-4B-Instruct
- Repositorio de codigo: https://github.com/bingaochen/Astra-on-RoboMME
- Instrucciones de instalacion: https://github.com/bingaochen/Astra-on-RoboMME/blob/main/README.md
