# Geoffrey19/cei2-groot-n17-ur7e-inspirehand-112h-bread200-40k

## Resumen

cei2-groot-n17-ur7e-inspirehand-112h-bread200-40k es un modelo de politica robotica (vision-language-action, VLA) desarrollado por el usuario Geoffrey19 a partir de NVIDIA GR00T N1.7 (3B). Se trata de un fine-tuning completo sobre 200 episodios reales de teleoperacion en un brazo UR7e de Universal Robots con mano Inspire, para la tarea concreta de recoger dos trozos de pan de una mesa y colocarlos en una bandeja de bambu. El modelo parte de un checkpoint intermedio de "CEI mid-training" (no publicado) entrenado sobre 112 h de demostraciones DROID reorientadas al mismo embodiment, y no del checkpoint base de NVIDIA.

El interes del modelo es metodologico: documenta con detalle inusual el efecto de un preentrenamiento intermedio sobre el ajuste fino final, incluyendo la comparacion de curvas de perdida entre partir del checkpoint base y partir del mid-training (0,1701 frente a 1,0537 en los primeros 100 pasos, y 0,0085 frente a 0,0114 en la ventana 39.000-40.000). Es, por tanto, una referencia util para investigadores que trabajan en imitacion robotica con pocos datos y quieren evaluar el valor de un dominio intermedio.

El modelo tiene 3.144.016.000 parametros en float32 (1.030 tensores), ocupa 12,6 GB en el repositorio y se distribuye bajo licencia NVIDIA, restringida a investigacion y evaluacion no comercial. La tarea es de un solo escenario y un solo embodiment, sin conjunto de validacion ni evaluacion de exito reportada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | GR00T N1.7 (vision-language-action, transformer con encoder visual, LLM y action head de flow matching) |
| Parametros totales | 3.144.016.000 (1.030 tensores) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en float32; el checkpoint intermedio se guardo en bfloat16) |
| Idiomas soportados | no disponible (las instrucciones de tarea son en ingles en el dataset) |
| Licencia | NVIDIA License (nvidia-license), uso limitado a investigacion y evaluacion no comercial |
| Formato de pesos | safetensors |
| Entrada de estado/accion | 12-D: 6 articulaciones UR en radianes + 6 actuadores de la mano Inspire normalizados 0-1 |
| Horizonte de accion | chunks de 16 pasos, relativos al estado actual, en espacio articular (no EEF) |
| Entrada visual | una camara RGB exterior, 640x480 |
| Frecuencia de datos | 15 Hz |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura GR00T N1.7 de NVIDIA: un VLA que combina un encoder visual, un backbone tipo LLM y una action head entrenada con un objetivo de flow matching que predice chunks de acciones. El ajuste fino es completo: se entrenan el LLM (`--tune-llm`), el encoder visual (`--tune-visual`), el proyector y la action head. Las capas especificas del embodiment (encoder de estado y decoder de accion) pertenecen al slot `NEW_EMBODIMENT` en ambas fases, por lo que arrancan de los valores del mid-training y se reajustan.

El entrenamiento final usa 200 episodios reales (40.629 frames a 15 Hz, 110-321 frames por episodio, media de 13,5 s) de la tarea "Pick up both pieces of bread from the table and place them in the bamboo tray". Se emplearon 40.000 pasos con batch 32 en una sola GPU, learning rate pico de 2e-5 tras 1.000 pasos de warmup (2,5 %), decaimiento coseno hasta 0 en el paso 40.000, weight decay 1e-5 y precision mixta bfloat16 sobre pesos float32. La normalizacion es por percentiles q01/q99 mapeados a -1/+1 y recortados, con estadisticas por paso para los offsets de las acciones relativas.

La innovacion documentada es el arranque desde un mid-training: GR00T N1.7 se ajusto previamente sobre 112 h de DROID reorientadas al robot UR7e + Inspire (44.234 episodios de vista unica, 12.089.490 frames), con batch global 1024 en 16 GPU, learning rate 5e-5 y 50.000 pasos. El autor senala dos discrepancias entre ese corpus y los datos finales: la parametrizacion de la mano (12 articulaciones en el modelo robotico frente a 6 actuadores normalizados en los datos reales) y el rango articular del brazo, que difiere de forma sustancial en las seis articulaciones (por ejemplo, `ur_joint_2` en -2,43 a -1,47 rad en los datos finales frente a 0,20 a 2,19 rad en el mid-training). No se comprobo si la diferencia se debe a otra configuracion del brazo o a otra convencion de angulos.

## Capacidades

- Generacion de acciones motoras: predice chunks de 16 pasos de consignas articulares relativas al estado para 6 articulaciones del brazo UR7e y 6 actuadores de la mano Inspire.
- Percepcion visual: procesa una imagen RGB exterior de 640x480 para condicionar la politica.
- Condicionamiento por lenguaje: acepta una descripcion de tarea (`annotation.human.task_description`) como instruccion.
- Imitacion de una tarea especifica: pick-and-place de dos piezas de pan en una bandeja de bambu.
- Integracion con el ecosistema LeRobot y la libreria `gr00t` de NVIDIA.
- No soporta tool calling ni function calling: es un modelo de politica robotica, no un asistente conversacional.
- No soporta razonamiento multi-paso en el sentido de agentes de texto, ni modo thinking, ni audio.
- Capacidades multilingues: no disponibles; el dataset de instrucciones esta en ingles.

## Casos de uso

- Investigacion en imitacion con pocos datos: sirve como referencia reproducible para medir cuanto aporta un mid-training de dominio frente a partir del checkpoint base, usando las curvas de perdida publicadas y el mismo protocolo de ajuste.
- Reproduccion de la tarea de pick-and-place de pan: el modelo puede desplegarse en un UR7e con mano Inspire para ejecutar exactamente la tarea entrenada, siempre en el mismo entorno, iluminacion y camara.
- Estudio de transferencia entre embodiments: comparar el comportamiento de este checkpoint con `cei2-groot-n17-base-bread200-40k` y `cei2-pi05-base-bread200-fp32`, que comparten datos y difieren en el punto de partida o en la arquitectura.
- Analisis de desajustes de parametrizacion: la diferencia documentada entre 12 articulaciones de mano del mid-training y 6 actuadores reales es un caso de estudio util para quienes adaptan modelos entre robots.
- Base para nuevos ajustes finos: el checkpoint puede servir de inicializacion para tareas relacionadas en el mismo brazo y mano, aunque no hay evidencia publicada de que generalice.
- Docencia y formacion en robotica: el repositorio incluye estadisticas, orden de articulaciones y detalles de normalizacion que facilitan explicar un pipeline VLA completo de principio a fin.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor indica explicitamente que las 200 episodios se usaron integramente para entrenamiento, sin split de validacion, y que el exito de la tarea no se evaluo (`task_outcome` figura como `not_assessed` en todos los episodios). La unica metrica reportada es la perdida de entrenamiento del objetivo de flow matching, que son ajustes a los episodios de entrenamiento y no medidas de calidad de la politica:

| Pasos | GR00T desde base | GR00T desde mid-training CEI |
|---|---|---|
| 0-100 | 1,0537 | 0,1701 |
| 9.900-10.000 | 0,0400 | 0,0251 |
| 19.000-20.000 | 0,0220 | 0,0152 |
| 29.900-30.000 | 0,0131 | 0,0095 |
| 39.000-40.000 | 0,0114 | 0,0085 |

## Requisitos de hardware

- VRAM estimada para inferencia: los pesos en float32 suman aproximadamente 12,6 GB; en bfloat16 o float16 bajarían a unos 6,3 GB, y en int8 a unos 3,2 GB, aunque no se han publicado configuraciones de cuantizacion probadas para este modelo.
- GPU recomendadas: el entrenamiento se hizo en una sola GPU, sin especificar modelo; para inferencia en tiempo real a 15 Hz conviene una GPU de datacenter (A100, H100) o una consumer de gama alta con al menos 16 GB de VRAM para pesos en bfloat16.
- Cabe en GPU consumer: previsiblemente si, en tarjetas con 16 GB o mas (RTX 4080, 4090, 5080) usando bfloat16, aunque no hay mediciones publicadas.
- Opciones de despliegue: la libreria `gr00t` de NVIDIA y el ecosistema LeRobot son las vias documentadas; no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no son adecuados para un modelo de politica robotica.
- Latencia y throughput: no disponibles. El control opera a 15 Hz en los datos, pero no se reporta el tiempo de inferencia del modelo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / horizonte | Datos de ajuste | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| cei2-groot-n17-ur7e-inspirehand-112h-bread200-40k (este) | 3,14 B | chunks de 16 pasos | 200 episodios, desde mid-training CEI | NVIDIA, no comercial | Publico en HF |
| Geoffrey19/cei2-groot-n17-base-bread200-40k | no disponible | chunks de 16 pasos | 200 episodios, desde GR00T N1.7 base | NVIDIA, no comercial | Publico en HF |
| Geoffrey19/cei2-pi05-base-bread200-fp32 | no disponible | no disponible | 200 episodios, desde pi05 base | no disponible | Publico en HF |
| nvidia/GR00T-N1.7-3B | 3 B (aproximado) | no disponible | preentrenamiento general de NVIDIA | NVIDIA | Publico en HF |

La comparacion relevante es interna al propio autor: mismo dataset y mismo protocolo, distinto punto de partida (base frente a mid-training) o distinta arquitectura (GR00T frente a pi05). No hay datos publicados de exito de tarea que permitan ordenar estos checkpoints por calidad de politica.

## Limitaciones y advertencias

- Sin evaluacion: no existe split de validacion ni medida de exito; la perdida de entrenamiento no es un indicador fiable de rendimiento en el robot.
- Sobreajuste probable: 40.000 pasos sobre 200 episodios de un unico escenario, con ajuste completo del LLM y del encoder visual, favorece la memorizacion del entorno.
- Generalizacion nula demostrada: no hay evidencia de que funcione con otra camara, iluminacion, posicion de los objetos o tarea distinta.
- Desajuste de parametrizacion: la mano paso de 12 articulaciones en el mid-training a 6 actuadores normalizados, y los rangos articulares del brazo difieren de forma notable; el autor no verifico la causa.
- Sesgos: al derivar de DROID y de un unico laboratorio, puede heredar sesgos de las demostraciones de teleoperacion (posiciones, velocidades y estrategias concretas del operador).
- Riesgo de alucinacion motora: como todo modelo generativo de acciones, puede producir trayectorias plausibles pero fisicamente invalidas; requiere limites de seguridad y parada de emergencia en el robot.
- Idiomas: las instrucciones estan en ingles y no se documenta soporte de otros idiomas.
- Licencia: NVIDIA License restringe el uso a investigacion y evaluacion no comercial; cualquier despliegue comercial requiere revisar el fichero LICENSE del repositorio.
- Reproducibilidad parcial: el checkpoint intermedio de mid-training no esta publicado, por lo que no se puede reproducir exactamente el punto de partida de este ajuste.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Geoffrey19/cei2-groot-n17-ur7e-inspirehand-112h-bread200-40k
- Modelo hermano desde el checkpoint base: https://huggingface.co/Geoffrey19/cei2-groot-n17-base-bread200-40k
- Modelo hermano pi05: https://huggingface.co/Geoffrey19/cei2-pi05-base-bread200-fp32
- Modelo base NVIDIA: https://huggingface.co/nvidia/GR00T-N1.7-3B
- Repositorio Isaac-GR00T: https://github.com/NVIDIA/Isaac-GR00T
- Dataset DROID: https://droid-dataset.github.io/
