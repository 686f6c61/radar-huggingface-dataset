# ducido/RSS_checkpoint_on_SO101

## Resumen
RSS_checkpoint_on_SO101 es un checkpoint de GR00T N1.7 (familia de modelos de robotica de NVIDIA) afinado por el usuario ducido sobre el brazo robotico LeRobot SO-101 para la tarea concreta de apilar una taza de papel sobre una taza metalica. El modelo parte de nvidia/GR00T-N1.7-3B, con 3.144.016.000 parametros en pesos completos, y se ha entrenado exclusivamente en simulacion (pila RSS de Isaac-GR00T) a partir de 200 episodios generados con MimicGen, sin demostraciones reales.

El checkpoint es relevante como pieza de un pipeline real2sim2real reproducible para evaluar protocolos de generacion de datos sinteticos y transferencia sim2real en robots de bajo coste. La tarea se controla mediante instruccion en lenguaje natural, dos camaras RGB (top y wrist) y estado articular, y produce acciones absolutas a 30 Hz para el seguidor SO-101.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Derivada de nvidia/GR00T-N1.7-3B (politica robotica basada en modelo base NVIDIA Cosmos, con codificacion de vision, estado y lenguaje) |
| Parametros totales | 3.144.016.000 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors) |
| Idiomas soportados | Instrucciones en ingles (`stack the paper cup onto the metal cup`); no se detallan idiomas adicionales |
| Licencia | NVIDIA Open Model License (nvidia-open-model-license) |
| Formato de pesos | safetensors (repo de 12,6 GB); carga mediante el paquete Isaac-GR00T (`gr00t.policy.gr00t_policy.Gr00tPolicy`) |

## Arquitectura y entrenamiento
El modelo reutiliza la arquitectura de GR00T N1.7 (checkpoint base nvidia/GR00T-N1.7-3B) y se adapta a la encarnacion SO-101 como nuevo embodiment (`EmbodimentTag.NEW_EMBODIMENT`). Recibe dos imagenes RGB de 640x480 (camara superior y camara de muneca), el estado articular del brazo (`single_arm` de 5 articulaciones en grados y `gripper` en porcentaje, unidades LeRobot) y una descripcion textual de la tarea; emite 16 pasos de accion absolutos a 30 Hz, de los cuales se ejecutan los primeros 8 antes de volver a predecir.

El entrenamiento se hizo en simulacion: se usaron 200 episodios exitosos (157.840 fotogramas) generados con MimicGen a partir de 9 de las 10 demostraciones reales presentes en el dataset simulado `ducido/so101_stack_cups_twin_RSS`. Se siguio el `examples/finetune.sh` de NVIDIA con la configuracion de SO-100 y los valores por defecto: 10.000 pasos, batch de 32 y una unica GPU, usando el commit `83485ee` de Isaac-GR00T. No se empleo ninguna demostracion real del robot fisico durante el afinado.

## Capacidades
- Control de robots manipuladores de un brazo para la tarea especifica de apilado de tazas.
- Politica de imitacion condicionada por lenguaje natural en ingles.
- Fusion de entrada multimodal: dos camaras RGB (top y wrist), estado articular y texto.
- Prediccion de traysectorias de accion absolutas a 30 Hz (16 pasos, ejecucion de 8 en bucle cerrado).
- Adaptacion a nueva encarnacion (`NEW_EMBODIMENT`) usando el esquema de embodiment tags de GR00T.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso ni vision generalista fuera del dominio de la politica.

## Casos de uso
- Evaluacion de protocolos sim2real en robotica de bajo coste: el checkpoint sirve para medir cuanto transfiere una politica entrenada solo en el simulador de pila RSS antes de probar en el SO-101 real.
- Generacion de datos sinteticos con MimicGen: permite comparar tayectorias sinteticas frente a demostraciones humanas en la misma tarea de apilado.
- Investigacion en afinado de politicas fundacionales: reproduce un pipeline completo de finetuning de GR00T N1.7 con 10.000 pasos en una sola GPU y configuracion publicada, util para validar hiperparametros.
- Banco de pruebas de remuestreo y control a 30 Hz: el esquema de 16 pasos con ejecucion de 8 permite estudiar latencia y estabilidad de bucle cerrado en el SO-101.
- Integracion en entorno LeRobot: el modelo encaja con las unidades de estado y accion de LeRobot (grados y porcentaje de pinza), lo que facilita conectar el checkpoint a la pila de control del robot.
- Referencia para comparativas entre simuladores: la receta (`sim-eval`, tag `recipe-v2`) se ejecuta identica en cada simulador, de modo que el checkpoint actua como punto de control comun.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente que el modelo aun no se ha evaluado en el robot real y ofrece solo la tasa de exito del generador de datos en simulacion (200 episodios exitosos), no metricas de la politica.

## Requisitos de hardware
- VRAM estimada para inferencia: no disponible explicitamente; con 3.144.016.000 parametros, en FP16 se situa en el entorno de 6-7 GB solo de pesos (estimacion a partir del numero de parametros, no documentada por el autor).
- GPU recomendadas: no especificadas; el entrenamiento se realizo con una unica GPU (tipo no detallado).
- Compatibilidad con GPU de consumo: no confirmada; por tamano de pesos seria previsible en GPUs de 16-24 GB en precision nativa, pero no hay datos publicados.
- Despliegue: ejemplo oficial con `Gr00tPolicy` en CUDA (`device="cuda:0"`) del paquete Isaac-GR00T; no se documentan llaves soportadas para vLLM, llama.cpp, Ollama o TGI (modelo de robotica, no de generacion de texto).
- Acceso previo necesario: el modelo base `nvidia/Cosmos-Reason2-2B` es gated y requiere autorizacion para cargar el checkpoint.
- Latencia y throughput: no disponibles; la politica opera a 30 Hz con ejecucion de 8 pasos por inferencia, pero no se publican medidas.

## Comparativa con modelos similares
No hay comparativas publicadas por el autor. Alternativas de la misma categoria (politicas GR00T N1.x sobre SO-101) no estan recogidas en la informacion disponible.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ducido/RSS_checkpoint_on_SO101 | 3.144.016.000 | no disponible | sin evaluacion real publicada | NVIDIA Open Model License | HF (acceso a modelo base gated) |
| nvidia/GR00T-N1.7-3B (base) | 3.000.000.000 (aprox., segun nombre) | no disponible | no disponible | NVIDIA Open Model License | HF (gated) |
| Alternativas SO-101 | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias
- No evaluado en el robot real: no hay evidencia publicada de exito en el SO-101 fisico.
- Entrenado solo en simulacion y con 9 demostraciones fuente; el riesgo de brecha sim2real (diferencias de iluminacion, textura, calibracion de camaras) no es despreciable.
- Requisito de preprocesado estricto: la imagen `top` de 640x360 debe ir centrada en un lienzo negro de 640x480 (60 filas negras arriba y abajo); no cumplir esto invalida las predicciones.
- Vocabulario de instruccion limitado: la tarea se controla con la frase `stack the paper cup onto the metal cup`; no hay soporte documentado de otras instrucciones.
- Idiomas: la model card solo documenta la instruccion en ingles; no se detallan capacidades multilingues.
- Licencia: NVIDIA Open Model License, con terminos adicionales; conviene revisarlos antes de uso comercial. El checkpoint depende de un modelo base gated (`nvidia/Cosmos-Reason2-2B`), por lo que el acceso y la redistribucion pueden estar sujetos a autorizacion.
- Riesgo de sobreajuste a la simulacion de pila RSS y al ensemble de camaras/estados concreto del SO-101; la transferibilidad a otros brazos o configuraciones no esta documentada.
- Riesgo de alucinacion en el sentido de prediccion de acciones no validas: no hay informacion publicada sobre modos de fallo, limites de seguridad ni paradas de emergencia.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/ducido/RSS_checkpoint_on_SO101
- Dataset simulado: https://huggingface.co/datasets/ducido/so101_stack_cups_twin_RSS
- Repositorio de recetas: `ducido/real2sim2real` (rama `sim-eval`, tag `recipe-v2`)
- Modelo base: https://huggingface.co/nvidia/GR00T-N1.7-3B
- Modelo dependiente gated: https://huggingface.co/nvidia/Cosmos-Reason2-2B
- Framework: Isaac-GR00T (commit `83485ee`)
- Licencia NVIDIA Open Model License: https://www.nvidia.com/en-us/agreements/enterprise-software/nvidia-open-model-license/
