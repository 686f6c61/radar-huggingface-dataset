# eli-aifund/microduck-aifund-dash-hill

## Resumen

aifund-dash-hill es una política de control motriz (policy) entrenada mediante aprendizaje por refuerzo para el robot cuadrúpedo microduck de Pollen Robotics. No se trata de un modelo de lenguaje ni de un modelo generativo de propósito general, sino de un controlador neuronal exportado a ONNX que se carga en un slot de política del daemon del robot y se ejecuta a 50 Hz con un espacio de observación de 61 dimensiones y un espacio de acción de 14 dimensiones. El autor es el usuario eli-aifund y el modelo se distribuye a través de Hugging Face con la librería microduck y el pipeline robotics.

La política implementa una marcha (gait) de tipo "dash" con postura erguida (tall-posture) para ascenso de colinas, afinada mediante estrategias evolutivas (ES, evolution strategies) sobre el runner de la Arena. Según la model card, es una política "perpetua": se ejecuta de forma continua hasta que se le indique lo contrario, lo que la diferencia de habilidades puntuales o episódicas.

El modelo es relevante en el contexto de la robótica open source de bajo coste, donde microduck actúa como plataforma de experimentación para políticas de locomoción entrenadas en simulación y transferidas al robot real. El repositorio tiene un tamaño de 0,0 GB, lo que sugiere un artefacto muy ligero (típicamente un único fichero ONNX de pocos megabytes), coherente con un controlador de red pequeña apto para ejecución en el propio robot.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal de política para control motriz, exportada a ONNX (topología interna no disponible) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (no es un modelo de lenguaje; observación de 61 dimensiones por paso) |
| Tipos de cuantizacion | no disponible (se distribuye como policy.onnx) |
| Idiomas soportados | no disponible (no aplica) |
| Licencia | no disponible |
| Formato de pesos | ONNX (policy.onnx) y manifest.json con esquema 2 del manifiesto de políticas microduck |

## Arquitectura y entrenamiento

La arquitectura interna de la red no se detalla en la información disponible. Por el contexto (política de control para un cuadrúpedo de 61 observaciones y 14 acciones a 50 Hz), se trata de una red neuronal de política compacta, exportada a ONNX con el normalizador de observaciones integrado en el propio fichero, de modo que el robot puede alimentar observaciones en bruto sin preprocesado externo. El fichero manifest.json sigue el esquema 2 del manifiesto de políticas de microduck, documentado en el repositorio del daemon.

El entrenamiento se realizó con aprendizaje por refuerzo en el repositorio pollen-robotics/microduck_rl, rama aifund, commit c63728d7d, y el autor indica que la exportación se hizo desde un checkout con cambios sin confirmar. La política fue afinada mediante estrategias evolutivas (ES) sobre el runner de la Arena. No se especifican en la información disponible el número de pasos de entrenamiento, la composición del dataset, ni si hubo fases de RLHF o DPO (no aplicables en este dominio).

## Capacidades

- Locomoción continua ("perpetua") del microduck: ejecuta una marcha hasta recibir orden de parada.
- Marcha de tipo dash con postura erguida (tall-posture) orientada al ascenso de colinas.
- Control a 50 Hz con observaciones de 61 dimensiones y 14 acciones.
- Normalización de observaciones integrada en el ONNX: acepta observaciones en bruto.
- Carga como slot de política mediante el comando robotctl policy load.
- No dispone de generación de texto, razonamiento, código, matemáticas, visión, audio, tool calling ni capacidades multilingües.

## Casos de uso

- Locomoción en terreno inclinado: la política está afinada específicamente para ascenso de colinas, por lo que se usaría como controlador por defecto del microduck en entornos con pendientes suaves.
- Demostraciones de robótica educativa: al cargarse en un slot con robotctl, permite mostrar locomoción cuadrúpeda entrenada con RL en talleres y cursos sin necesidad de reentrenar.
- Investigación en transferencia sim-a-real: sirve como política de referencia para comparar estrategias de transferencia y ajuste evolutivo sobre el runner de la Arena.
- Evaluación de controladores en competición: al estar afinada sobre el runner de la Arena, encaja como participante en pruebas de velocidad o ascenso organizadas con microduck.
- Base para fine-tuning con ES: el autor documenta el repositorio y la rama de entrenamiento, de modo que otros equipos pueden partir de esta política y reafinarla para terrenos o cargas distintas.
- Pruebas de integración del daemon: al seguir el esquema 2 del manifiesto, resulta útil para validar el pipeline de carga de políticas del robotctl y el manejo de slots.
- Robot de bajo coste en producción ligera: un artefacto ONNX de tamaño mínimo permite ejecutarlo en el propio robot sin GPU dedicada, útil en despliegues de inspección o vigilancia con hardware limitado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; por el tamaño del repositorio (0,0 GB) y el formato ONNX, se espera un artefacto de pocos megabytes ejecutable en CPU.
- GPU recomendadas: no disponibles; no se requiere GPU para una política de este tamaño.
- ¿Cabe en GPU consumer? Sí, con alta probabilidad; también en CPU del propio robot.
- Opciones de despliegue: ONNX Runtime mediante el daemon microduck y el comando robotctl policy load; otras opciones no disponibles.
- Latencia y throughput estimados: no disponibles; el diseño apunta a ejecución a 50 Hz (20 ms por paso) en el controlador del robot.

## Comparativa con modelos similares

| Modelo | Tipo | Observaciones / acciones | Frecuencia | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| eli-aifund/microduck-aifund-dash-hill | Política RL para microduck (ONNX) | 61 / 14 | 50 Hz | no disponible | Hugging Face |
| Otras políticas de microduck en la Arena | Políticas RL para microduck | no disponible | no disponible | no disponible | Repositorio microduck_rl / Arena |
| Políticas de locomoción para cuadrúpedos comerciales (p. ej. Unitree) | Políticas RL propietarias o de investigación | no disponible | no disponible | habitualmente no comercial | No comparable directamente por plataforma |

No se dispone de datos de rendimiento de las alternativas en la información proporcionada, por lo que la comparación se limita a plataforma, formato y disponibilidad.

## Limitaciones y advertencias

- La licencia no está declarada, lo que impide confirmar si se permite uso comercial; conviene contactar con el autor antes de cualquier despliegue productivo.
- El modelo se exportó desde un checkout con cambios sin confirmar, lo que reduce la reproducibilidad exacta del entrenamiento.
- Es una política específica para ascenso de colinas y postura erguida; su comportamiento fuera de ese régimen (terrenos llanos, obstáculos, cargas) no está garantizado.
- Al ser una política "perpetua", requiere un mecanismo externo de parada o supervisión para evitar ejecuciones indefinidas no deseadas.
- No hay información sobre sesgos, alucinación ni limitaciones idiomáticas, ya que no es un modelo de lenguaje.
- No se documentan métricas de robustez, tasa de caídas ni comportamiento ante perturbaciones; faltan datos para evaluar su fiabilidad en producción.
- El número de descargas (10) y de likes (0) indica una validación comunitaria muy limitada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/eli-aifund/microduck-aifund-dash-hill
- Repositorio microduck: https://github.com/pollen-robotics/microduck
- Repositorio de entrenamiento: pollen-robotics/microduck_rl (rama aifund, commit c63728d7d)
