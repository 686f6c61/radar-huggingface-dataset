# cagataydev/microduck-023-penguin-shuffle

## Resumen

Microduck 023 Penguin Shuffle es una política de control robótico entrenada mediante aprendizaje por refuerzo (PPO) y distribuida en formato ONNX por el autor cagataydev dentro de la colección Microduck, que agrupa 100 políticas experimentales de locomoción para un robot caminante tipo pato ("duck walker"). El modelo no es un modelo de lenguaje: es un actor de control que genera correcciones motoras acotadas sobre una red de referencia congelada (VelStand) para reproducir una rutina de marcha llamada "Penguin Shuffle", caracterizada por pasos cortos y alternantes con un torso oscilante.

El actor se ejecuta junto a un host de control a 50 Hz que ajusta el yaw a partir del rumbo relativo y del desplazamiento lateral, y se acompaña de una secuencia de comandos que aporta la temporización y la intención del movimiento. En 96 ensayos frescos con condiciones físicas variables (6,50–8,19 V, dos lados de arranque, tres multiplicadores de fricción y distintos retardos de actuador) el controlador completó 95/96 pruebas, con un desplazamiento mediano de 104,0 cm, una inclinación máxima de 9,1° y un margen articular mínimo de 11,16°.

Su relevancia es acotada pero clara: sirve como ejemplo reproducible de entrenamiento de correcciones motoras sobre una política congelada en un simulador (mjlab), con evaluación detallada de criterios de paso y evidencia de ensayos publicada junto al modelo. Es un artefacto experimental de simulación, no un controlador validado en hardware real.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal pequeña de correcciones motoras acotadas sobre una red de referencia congelada (VelStand); no es un transformer ni un LLM |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (política de control, no modelo de lenguaje) |
| Tipos de cuantizacion | no disponible; se distribuye en ONNX |
| Idiomas soportados | en (etiqueta de la model card; el artefacto es una política de control, no genera texto) |
| Licencia | no disponible |
| Formato de pesos | ONNX (actor exportado); requiere el host acompañante para ejecutar la rutina |
| Tamano del repo | 0.0 GB (según metadatos de Hugging Face) |
| Frecuencia de control | 50 Hz (host de control) |
| Pipeline | robotics |
| Libreria | microduck |

## Arquitectura y entrenamiento

El modelo es un actor de control entrenado con PPO que aprende un conjunto pequeño de correcciones motoras acotadas ("bounded motor corrections") aplicadas sobre los objetivos articulares que produce una red VelStand congelada. La fuente de comandos aporta la temporización y la intención del movimiento; el host a 50 Hz corrige el yaw a partir del rumbo relativo y del desplazamiento lateral. No se utilizaron muestras de Bluetooth: todo el entrenamiento y la evaluación se realizan en simulación con mjlab.

La tarea revisada entrena una velocidad de comando más rápida, un roll objetivo, alternancia de pies y seguimiento de carril. Antes de comparar ambos actores se redujeron la velocidad, la inclinación y la amplitud de cabeza en casos de desarrollo con el caminante congelado. Los mundos de entrenamiento, el número de actualizaciones PPO, el tamaño de rollout y la semilla aparecen en la tabla de "Training and reproduction" de la model card, pero los valores no están completos en la información disponible.

La evaluación define un criterio de paso exigente: al menos 12 cambios de apoyo que superen un filtro de apoyo único de dos ticks, 35 cm de avance, un límite de carril de 15 cm, al menos 6° de dispersión de roll, un desplazamiento medio por intercambio no mayor de 5 cm, comprobación de vuelo cada 5 ms durante el cruce y una deriva de punto final de como máximo 12 mm en el último medio segundo. El evaluador CAD completo comprueba límites articulares y contacto con el suelo cada 5 ms; el contacto no podal, una inclinación pico superior a 20° o una violación de límite articular hacen fallar el ensayo.

## Capacidades

- Generación de una rutina de marcha "Penguin Shuffle" de 10 segundos con pasos cortos y alternantes y torso oscilante.
- Control de locomoción bípeda simulada con alternancia de apoyo y seguimiento de carril.
- Corrección de yaw a 50 Hz a partir de rumbo relativo y desplazamiento lateral.
- Aplicación de correcciones motoras acotadas sobre objetivos articulares de una red de referencia congelada.
- Ejecución condicionada a una secuencia de comandos externa que aporta temporización e intención.
- Exportación a ONNX para integración con un host de simulación acompañante.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni capacidades multilingües: no es un modelo de lenguaje.
- No dispone de modo de razonamiento ni de capacidades de visión o audio.

## Casos de uso

- Evaluación de políticas de locomoción en simulación: el actor se integra en mjlab con el host a 50 Hz para reproducir la rutina y medir criterios de paso (cambios de apoyo, avance, roll, deriva) sobre ensayos frescos con condiciones variables.
- Estudio de correcciones motoras sobre políticas congeladas: sirve como caso de referencia para investigar si una red pequeña de correcciones acotadas mejora a una política base; en este caso, sobre 96 ensayos, el entrenamiento ganó 0 y perdió 0 pases frente al caminante base.
- Pruebas de robustez ante fricción y retardo de actuador: el modelo se somete a un conjunto de 32 casos con retardo motor fijo de 35 ms y multiplicadores de fricción de 0,71 y 1,29, donde tanto el controlador entrenado como el base pasaron 32/32.
- Validación de pipelines de exportación ONNX para robótica: el artefacto permite comprobar la integración entre un actor exportado y un host de control que genera comandos y aplica el lazo de yaw.
- Reproducción de experimentos de aprendizaje por refuerzo: la model card publica la secuencia de comandos, el manifiesto de entradas y los JSON de evidencia de cada ensayo, lo que facilita replicar la evaluación.
- Análisis de criterios de aceptación en control: los umbrales definidos (12 cambios de apoyo, 35 cm de avance, 15 cm de carril, 6° de roll, 12 mm de deriva) pueden reutilizarse como especificación de pruebas para otras políticas de marcha.
- Docencia y demostración de simulación robótica: los vídeos con capítulos, la comparación pareada base/entrenado y las trazas de movimiento permiten ilustrar el comportamiento de una política de control en un entorno simulado.

## Benchmarks y rendimiento

Los datos disponibles corresponden a ensayos de simulación, no a benchmarks de modelos de lenguaje.

| Metrica | Base walker | Entrenado (Penguin-127) |
|---|---|---|
| Ensayos completos | 95/96 | 95/96 |
| Comprobaciones individuales | 671/672 | 671/672 |
| Error de cabeza (RMS mediano) | 8,96° | 8,69° |
| Inclinación alta o contacto no podal | 0 | 0 |

| Metrica agregada (ensayos frescos) | Valor |
|---|---|
| Desplazamiento hacia delante (mediana) | 104,0 cm |
| Inclinación máxima | 9,1° |
| Margen articular mínimo | 11,16° |
| Fallos por contacto a 5 ms | 1 |

| Prueba de estrés (32 casos, retardo 35 ms, fricción 0,71 y 1,29) | Base | Entrenado |
|---|---|---|
| Ensayos superados | 32/32 | 32/32 |
| Banderas de inclinación alta o contacto con el suelo | no disponible | 0 |
| Margen articular mínimo | no disponible | 5,34° |

El autor indica explícitamente que una sola semilla no permite establecer una ventaja repetible del controlador entrenado sobre el base.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el repositorio ocupa 0.0 GB y el actor es una red pequeña exportada a ONNX, por lo que la huella de memoria es reducida.
- GPU recomendadas: no disponible; al tratarse de una política de control pequeña, la inferencia no requiere GPU dedicada.
- Cabe en GPU de consumo: previsiblemente sí, dado el tamaño del artefacto, aunque no se publican requisitos concretos.
- Opciones de despliegue: ejecución del actor ONNX junto al host de control a 50 Hz; no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de artefacto.
- Latencia y throughput estimados: no disponibles; el lazo de control opera a 50 Hz y el evaluador CAD comprueba contacto y límites cada 5 ms.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Rendimiento publicado | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Microduck 023 Penguin Shuffle | Política de control RL (ONNX) | no disponible | no aplica | 95/96 ensayos frescos; 32/32 en estrés | no disponible | Hugging Face |
| Microduck 022 Duck School | Política de control RL (misma colección) | no disponible | no aplica | no disponible | no disponible | Hugging Face |
| Microduck 024 Runway Model | Política de control RL (misma colección) | no disponible | no aplica | no disponible | no disponible | Hugging Face |
| Caminante base VelStand (referencia congelada) | Política de referencia | no disponible | no aplica | 95/96 ensayos frescos; 32/32 en estrés | no disponible | Incluida como base de comparación |

No se dispone de datos de modelos comparables fuera de la colección Microduck.

## Limitaciones y advertencias

- Modelo experimental y de simulación únicamente: la model card indica "Simulation only"; no hay validación en hardware físico.
- El actor ONNX necesita el host acompañante y la secuencia de comandos para reproducir la rutina; una entrada constante del panel de control no reproduce el vídeo completo.
- Una sola semilla de entrenamiento: el autor advierte que no permite establecer una ventaja repetible frente al caminante base (0 pases ganados, 0 perdidos en 96 ensayos).
- Sin datos de licencia: no se especifica licencia, por lo que el uso comercial queda sin definir.
- Sesgos conocidos: no disponibles.
- Riesgo de alucinación: no aplica (no es un modelo generativo de texto).
- Limitaciones de contexto o idioma: no aplica; la etiqueta de idioma "en" no implica capacidades lingüísticas.
- Restricciones de producción: el criterio de paso deja el ángulo de dedo sin restringir y el margen articular mínimo en la prueba de estrés baja a 5,34°, lo que reduce el margen de seguridad.
- El repositorio figura con tamaño 0.0 GB en los metadatos, por lo que los pesos pueden no estar completos o el tamaño está redondeado.

## Enlaces

- Hugging Face: https://huggingface.co/cagataydev/microduck-023-penguin-shuffle
- Colección Microduck (100 políticas): https://huggingface.co/collections/cagataydev/microduck-6b24c32e4031f985b078f6a2
- Modelo anterior (022 Duck School): https://huggingface.co/cagataydev/microduck-022-duck-school
- Modelo siguiente (024 Runway Model): https://huggingface.co/cagataydev/microduck-024-runway-model
- Vídeo principal: https://huggingface.co/cagataydev/microduck-023-penguin-shuffle/resolve/main/penguin.mp4
- Vídeo con capítulos: https://huggingface.co/cagataydev/microduck-023-penguin-shuffle/resolve/main/media/chapters.mp4
- Vídeo comparativo base/entrenado: https://huggingface.co/cagataydev/microduck-023-penguin-shuffle/resolve/main/paired.mp4
- Secuencia de comandos del host: https://huggingface.co/cagataydev/microduck-023-penguin-shuffle/blob/main/stage_host.py
- Manifiesto de entradas: https://huggingface.co/cagataydev/microduck-023-penguin-shuffle/blob/main/manifest.json
- Detalles del ensayo: https://huggingface.co/cagataydev/microduck-023-penguin-shuffle/blob/main/penguin.json
- Evidencia de ensayos frescos (base): https://huggingface.co/cagataydev/microduck-023-penguin-shuffle/blob/main/evidence/fresh-raw.json
- Evidencia de ensayos frescos (entrenado): https://huggingface.co/cagataydev/microduck-023-penguin-shuffle/blob/main/evidence/fresh-penguin-127.json
- Evidencia de estrés (base): https://huggingface.co/cagataydev/microduck-023-penguin-shuffle/blob/main/evidence/stress-raw.json
- Evidencia de estrés (entrenado): https://huggingface.co/cagataydev/microduck-023-penguin-shuffle/blob/main/evidence/stress-penguin-127.json
