# jeongsang-ryu/ur-vla-500m

## Resumen

UR-VLA 500M es un modelo vision-language-action (VLA) de 508 millones de parametros desarrollado por UNICORN Racing, disenado para conducir un coche de carreras a escala 1/10 en simulacion (plataforma RoboRacer / F1TENTH) y explicar en texto las decisiones que toma. Se obtiene por ajuste fino de SmolVLM2-500M-Video-Instruct: recibe una imagen de camara frontal, una instruccion en ingles y la velocidad propia, y devuelve texto de razonamiento, 8 waypoints y una velocidad objetivo.

El modelo resuelve la combinacion de percepcion visual, razonamiento en lenguaje natural y accion motora en un unico modelo compacto de 508M parametros, reduciendo el coste computacional frente a VLA de mayor tamano (por ejemplo, familias de miles de millones de parametros). Su interes ahora radica en que demuestra que un modelo pequeno puede ejecutar tareas de conduccion autonoma en bucle cerrado con planificacion explicita y sin contacto en las pruebas publicadas, aunque exclusivamente en simulacion.

No esta pensado para produccion ni vehiculos reales: la model card indica explicitamente que nunca se ha conducido en un coche fisico y que la razon textual sigue plantillas de entrenamiento. La licencia es Apache 2.0, lo que facilita su reutilizacion en investigacion y desarrollo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-language-action (VLA) basada en SmolVLM2-500M-Video-Instruct (transformer multimodal con vision encoder y cabeza de accion especifica) |
| Parametros totales | 507.985.922 (aproximadamente 508M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (la entrada es una imagen 512 x 320, una instruccion en ingles y la velocidad; no se especifica ventana de tokens) |
| Tipos de cuantizacion | no disponible en la model card (repo en float16, aproximadamente 1,0 GB) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (repo de 1,0 GB en float16) |
| Entrada | Imagen RGB uint8 320 x 512 (camara frontal, FOV vertical de 62 grados, altura 0,365 m, inclinacion 15 grados hacia abajo), instruccion en ingles, velocidad propia |
| Salida | Texto de razonamiento, 8 waypoints cada 0,3 m (x hacia delante, y a la izquierda) y velocidad objetivo |
| Libreria de carga | ur-vla (no carga solo con transformers) |
| Pipeline | robotics |

## Arquitectura y entrenamiento

UR-VLA 500M reutiliza el backbone de SmolVLM2-500M-Video-Instruct como vision-language model y le anade la parte de accion (queries de accion y cabeza de accion) dentro del paquete `ur-vla`. El ajuste fino cubre todas las partes del modelo base excepto los embeddings de palabras y la capa de salida.

El entrenamiento se realizo sobre 57.600 imagenes simuladas. Las acciones provienen de un programa que conoce el estado exacto del simulador (etiquetas privilegiadas), mientras que las etiquetas de razonamiento se generaron a partir de plantillas en ingles. No se menciona en la model card el uso de RLHF, DPO ni otra fase de alineamiento adicional.

La evaluacion se realiza en tres circuitos no vistos durante el entrenamiento, con arranques aleatorios y un retardo simulado de decision de 0,25 s. Los resultados publicados en la model card se presentan en la seccion de benchmarks y rendimiento.

## Capacidades

- Generacion de texto de razonamiento breve junto con la accion de conduccion, explicando por que el coche actua de una determinada forma.
- Planificacion de trayectoria: produce 8 waypoints cada 0,3 m (coordenadas x hacia delante, y a la izquierda).
- Control de velocidad: devuelve una velocidad objetivo ademas de los waypoints.
- Comprension de instrucciones en ingles, por ejemplo "Drive normally. Stay behind the car ahead." o "Go fast. Overtake slower cars.".
- Percepcion visual a partir de una unica imagen de camara frontal 512 x 320.
- Ejecucion de maniobras de seguimiento y adelantamiento de coches mas lentos dentro del simulador.
- Entrada multimodal combinada: imagen, texto e informacion numerica auxiliar (velocidad propia).
- Multilingue: no, solo ingles segun los metadatos.
- Tool calling: no disponible.
- Vision, audio: vision si; audio no disponible.

## Casos de uso

- Investigacion en conduccion autonoma simulada: permite entrenar y evaluar politicas VLA pequenas en RoboRacer / F1TENTH con coste bajo, integrate en pipelines de experimentacion del paquete `ur-vla`.
- Benchmark para modelos compactos: sirve como linea base reproducible de un VLA de 500M parametros frente al CNN de comparacion incluido en `baseline_cnn/`.
- Estudio de razonamiento explicito en robtica: el modelo genera texto de razonamiento junto con la accion, lo que facilita analizar el comportamiento cualitativo de la politica en simulacion.
- Pruebas de seguimiento y adelantamiento en circuitos desconocidos: la model card reporta 48/48 ejecuciones sin contacto al seguir a un coche mas lento y 48/48 adelantamientos, util para validar estrategias de conduccion.
- Educacion y prototipado en IA robtica: demuestra el ajuste fino de un LMM a una tarea de accion con datos privilegiados de simulador y etiquetas textuales por plantillas.
- Evaluacion de interaccion entre dos agentes: la model card prueba dos coches controlados por el mismo modelo ("Two cars, both driven by the model"), escenario util para estudiar comportamientos emergentes en conduccion multiagente.
- Comparacion con modelos tradicionales de vision y control: el CNN incluido permite contrastar el enfoque VLA frente a un enfoque clasico en el mismo entorno.

## Benchmarks y rendimiento

Resultados publicados en la model card: tres circuitos no usados en entrenamiento, arranques aleatorios, retardo simulado de decision de 0,25 s.

| Situacion | Instruccion | Ejecuciones sin contacto | Adelanto | Velocidad media |
|---|---|---:|---:|---:|
| Solo | Drive normally. Stay behind the car ahead. | 48/48 | - | 1,39 m/s |
| Seguir a un coche mas lento | Drive normally. Stay behind the car ahead. | 48/48 | - | 0,66 m/s |
| Adelantar a un coche mas lento | Go fast. Overtake slower cars. | 48/48 | 48/48 | 1,87 m/s |
| Dos coches, ambos controlados por el modelo | Go fast. Overtake slower cars. | 48/48 | 48/48 | 1,98 m/s |

No se han publicado en la informacion disponible resultados de benchmarks estandar como MMLU, HumanEval o GSM8K, ni comparativas cuantitativas con otros VLA.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 3 GB de GPU en uso segun la model card (pesos en float16 de 1,0 GB, mas activaciones y vision encoder).
- GPU recomendadas: cualquier GPU consumer con al menos 4-6 GB de VRAM deberia ser suficiente; no se especifican modelos concretos en la documentacion.
- Cabe en GPU consumer: si, en tarjetas como RTX 3050/3060/4060 o superiores por VRAM, dado el bajo consumo de memoria indicado.
- Opciones de despliegue: el modelo no carga solo con `transformers`; requiere el paquete `ur-vla` (`pip install "ur-vla[model] @ git+https://github.com/unicorn-racing/ur-vla"`). No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles (solo se menciona un retardo simulado de 0,25 s en los experimentos, no una medida de rendimiento real del modelo).

## Comparativa con modelos similares

No se dispone en la informacion proporcionada de comparativas con otros VLA en formatos de parametros, contexto y licencia. Los unicos elementos comparables documentados son:

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| UR-VLA 500M | 508M | no disponible | 48/48 sin contacto en simulacion (ver tabla) | Apache 2.0 | Hugging Face + GitHub |
| Baseline CNN (`baseline_cnn/`) | no disponible | no disponible | proporciona la linea base de comparacion usada por el autor | no disponible | Repositorio GitHub del proyecto |
| SmolVLM2-500M-Video-Instruct | aproximadamente 500M | no disponible en esta ficha | no disponible | no disponible en esta ficha | Hugging Face (modelo base) |

Otros VLA de la literatura (OpenVLA, RT-2, etc.) se consideran comparables por tarea pero no se aportan datos especificos en la informacion proporcionada; por tanto, se indica "no disponible" para cualquier metrica comparativa adicional.

## Limitaciones y advertencias

- Entrenado y evaluado exclusivamente en simulacion, en pistas planas delimitadas por conductos, con un unico tipo de coche rival y velocidades de hasta 2 m/s.
- Nunca se ha probado en un coche real; la model card desaconseja explicitamente su uso en vehiculos que puedan causar dano a personas.
- El razonamiento textual sigue las plantillas del conjunto de entrenamiento, por lo que puede no reflejar analisis causal real de la imagen.
- Solo soporta instrucciones en ingles segun los metadatos; el rendimiento con otros idiomas no esta documentado.
- Riesgo de alucinacion en el texto de razonamiento no cuantificado.
- Requiere el paquete `ur-vla`; no es compatible con una carga directa en `transformers`, lo que limita su integracion en infraestructuras estandar.
- Sesgos: no se documentan sesgos especificos, aunque el entrenamiento con acciones de un programa privilegiado puede limitar la generalizacion fuera del dominio simulado.
- Licencia Apache 2.0: permite uso comercial en terminos generales del estandar, pero el autor limita implicitamente su uso a contextos no peligrosos en las notas de la model card.
- Escala de velocidades baja (hasta 2 m/s) y alcance limitado, no apto para despliegues a mayor escala sin reentrenamiento.
- Repositorio recien creado (descargas 0, likes 0), sin comunidad validada ni versionado adicional documentado.

## Enlaces

- Hugging Face: https://huggingface.co/jeongsang-ryu/ur-vla-500m
- Repositorio GitHub (codigo, simulador, instrucciones y resultados): https://github.com/unicorn-racing/ur-vla
- Seccion de resultados en GitHub: https://github.com/unicorn-racing/ur-vla#results
- GIF de ejemplo de adelantamiento: https://raw.githubusercontent.com/unicorn-racing/ur-vla/main/media/overtake.gif
- Modelo base: https://huggingface.co/HuggingFaceTB/SmolVLM2-500M-Video-Instruct
