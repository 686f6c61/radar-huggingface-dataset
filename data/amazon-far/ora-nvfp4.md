# Amazon-FAR/Ora-NVFP4

## Resumen

Ora-NVFP4 es la version cuantizada de Ora, un modelo vision-language-action (VLA) de 9B parametros desarrollado por Amazon-FAR (Amazon Frontier AI & Robotics) que razona en lenguaje natural y controla dos brazos roboticos a 30 Hz. El modelo parte de Ora-BF16 y se ha cuantizado con NVIDIA ModelOpt AWQ-lite calibrado sobre observaciones roboticas reales, empaquetando los pesos de las capas MLP del decodificador en NVFP4 y manteniendo las proyecciones de atencion y atencion lineal en FP8 por fila.

La relevancia de esta ficha radica en que Ora-NVFP4 es una variante de despliegue optimizada para GPUs Blackwell, orientada a reducir el coste de inferencia en entornos roboticos donde la latencia de control (30 Hz) es critica. La arquitectura subyacente es de tipo Qwen3.5 híbrida (atencion completa y atencion lineal), con procesadores de camara y tokenizadores especificos para texto y acciones.

El repositorio ocupa 10.0 GB y se distribuye en formato safetensors bajo licencia Apache-2.0. No se han publicado datos de idiomas soportados ni resultados de benchmarks en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-language-action (VLA) basada en Qwen3.5 hibrida (atencion completa + atencion lineal) |
| Parametros totales | 9B (segun model card) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | NVFP4 (MLP del decodificador) + FP8 por fila (proyecciones de atencion y atencion lineal) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (repo de 10.0 GB) |

## Arquitectura y entrenamiento

Ora es un modelo vision-language-action de 9B parametros con arquitectura Qwen3.5 hibrida, que combina capas de atencion completa con capas de atencion lineal. El modelo integra un procesador de camara y tokenizadores separados para texto y acciones, lo que le permite mapear observaciones visuales y comandos en lenguaje natural a acciones de control para dos brazos roboticos a 30 Hz.

La variante NVFP4 se obtiene a partir de Ora-BF16 mediante cuantizacion con NVIDIA ModelOpt AWQ-lite, calibrada sobre observaciones roboticas grabadas. Los pesos de las MLP del decodificador se empaquetan en NVFP4 y las proyecciones de atencion y atencion lineal se almacenan en FP8 por fila. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO; la model card indica que el paper, el codigo de entrenamiento y la infraestructura de RL estan "coming soon".

## Capacidades

- Razonamiento en lenguaje natural combinado con control motor de dos brazos roboticos.
- Control en tiempo real a 30 Hz, adecuado para bucles de control de robot.
- Procesamiento de vision mediante un procesador de camara integrado.
- Tokenizacion especifica de acciones, separada del tokenizador de texto.
- Generacion de acciones roboticas a partir de observaciones visuales e instrucciones en lenguaje.
- Capacidades multilingues: no disponible.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Modo de pensamiento (etiquetas think): no disponible.

## Casos de uso

- Manipulacion robotica de doble brazo en laboratorio: el modelo recibe imagenes de camara e instrucciones en lenguaje y emite acciones a 30 Hz, lo que permite tareas de pick-and-place, ensamblaje o manipulacion cooperativa entre dos brazos.
- Investigacion en VLA: sirve como punto de partida para experimentos de razonamiento en lenguaje acoplado a control motor, gracias a su naturaleza vision-language-action y a la disponibilidad de checkpoints en la coleccion de Amazon-FAR.
- Despliegue en GPUs Blackwell: la variante NVFP4/FP8 esta pensada para runtimes que soporten los kernels mixtos de Ora, reduciendo el coste de inferencia en estaciones de trabajo con GPU Blackwell.
- Integracion en pipelines de robotica industrial: el control a 30 Hz y la cuantizacion de 8 bits permiten embarcar el modelo en celdas de trabajo donde el espacio de VRAM y la latencia son restrictivos.
- Evaluacion comparativa de cuantizacion: al existir Ora-BF16 como modelo base, Ora-NVFP4 permite medir el impacto de NVFP4/FP8 en la precision de las tareas de manipulacion frente a la version en BF16.
- Prototipado de asistentes roboticos: el modelo puede combinarse con un tokenizador de acciones para generar trayectorias a partir de comandos en lenguaje natural en entornos de investigacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el repo de pesos ocupa 10.0 GB en safetensors, por lo que la huella en memoria sera del orden de esa cifra mas el overhead del runtime (no confirmado).
- GPU recomendadas: GPUs NVIDIA Blackwell, segun la model card, para aprovechar los kernels mixtos NVFP4/FP8.
- Compatibilidad con GPU consumer: no disponible; la model card no confirma soporte en RTX 4090 ni en otras GPU consumer.
- Opciones de despliegue: no se especifican runtimes concretos (vLLM, llama.cpp, Ollama, TGI); la model card indica que se requiere un runtime que soporte los kernels mixtos NVFP4/FP8 de Ora.
- Latencia y throughput: el modelo esta disenado para control a 30 Hz, pero no se publican cifras de latencia ni throughput medidos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Ora-NVFP4 | 9B | no disponible | Apache-2.0 | Hugging Face (Amazon-FAR/Ora-NVFP4) |
| Ora-BF16 | 9B | no disponible | Apache-2.0 | Hugging Face (Amazon-FAR/Ora-BF16) |
| Otros VLA de doble brazo | no disponible | no disponible | no disponible | no disponible |

La unica alternativa directamente comparable en la informacion disponible es Ora-BF16, el modelo base sin cuantizar del que deriva Ora-NVFP4. No se dispone de datos de benchmarks ni de otros modelos VLA comparables en la informacion proporcionada.

## Limitaciones y advertencias

- La cuantizacion NVFP4/FP8 puede degradar la precision de las acciones roboticas frente a Ora-BF16; no se han publicado evaluaciones que cuantifiquen esta perdida.
- Requiere un runtime que soporte los kernels mixtos NVFP4/FP8 de Ora y, segun la model card, GPUs Blackwell; el uso en otras GPU no esta confirmado.
- No se dispone de informacion sobre sesgos, idiomas soportados ni comportamiento fuera de dominio.
- Riesgo de alucinacion en la generacion de lenguaje y de acciones no evaluado en la informacion disponible.
- La licencia Apache-2.0 permite uso comercial, pero el paper, el codigo de entrenamiento y la infraestructura de RL no estan publicados ("coming soon"), lo que limita la reproducibilidad.
- El modelo esta orientado a robotica; su uso fuera de ese dominio no esta documentado.
- El recuento de parametros de 9B proviene de la model card y no ha sido verificado de forma independiente.

## Enlaces

- Hugging Face: https://huggingface.co/Amazon-FAR/Ora-NVFP4
- Modelo base: https://huggingface.co/Amazon-FAR/Ora-BF16
- Web del proyecto: https://ora-omni.github.io
- GitHub: https://github.com/amazon-far/Ora#usage
- Coleccion de checkpoints: https://huggingface.co/collections/Amazon-FAR/ora-6b20afcb4bc1fc17457e350c
