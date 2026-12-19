# cagataydev/microduck-ma-019-pendulum

## Resumen

MicroDuck MA-019 Pendulum es un controlador de coordinación multiagente entrenado mediante MAPPO (Multi-Agent Proximal Policy Optimization) para un equipo de cuatro robots MicroDuck de Pollen Robotics en un entorno simulado con MuJoCo. El modelo forma parte de la colección MicroDuck Multi Agent de cagataydev (posición 19 de 50) y resuelve una tarea de coreografía colectiva: los cuatro robots deben girar en el sentido de las agujas del reloj por las cuatro esquinas de un recorrido y luego invertir el sentido, manteniendo la separación del grupo en cada giro.

Técnicamente no es un modelo de lenguaje, sino una política de control (actor) compartida entre cuatro robots, con un crítico central utilizado solo durante el entrenamiento. Cada robot observa su objetivo en un marco de ruta local, su propio movimiento, las posiciones y velocidades relativas de tres compañeros, los vectores de objetivo anunciados por estos y un reloj de fase. El actor opera a 2,5 Hz para ajustar rumbo y ritmo, mientras un rastreador de rumbo y la marcha congelada Pollen VelStand traducen esas decisiones en consignas articulares a 50 Hz, con MuJoCo ejecutándose a 200 Hz.

El modelo es relevante como ejemplo reproducible de coordinación multiagente con planificador compartido: la variante seleccionada (Guided MAPPO) combina un planificador de rutas que asigna un arco y un tiempo de liberación a cada robot en cada punto de control con ajustes locales aprendidos. En 16 ejecuciones de validación independientes logra 16/16 pasos de equipo sin contactos, frente a 0/16 de la primera pasada de MAPPO.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Política actor-crítico MAPPO (redes neuronales con capas ocultas heredadas de Team Crossing y cabeza de salida inicializada a cero) |
| Parámetros totales | No disponible |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (no es un modelo de lenguaje; ventana de observación local por robot) |
| Tipos de cuantización | No disponible (se distribuye actor en formato NumPy `.npz` y crítico en PyTorch `.pt`) |
| Idiomas soportados | No aplica (modelo de control robótico) |
| Licencia | No disponible |
| Formato de pesos | `actor.npz` (NumPy, cargado con `allow_pickle=False`), `critic.pt` (PyTorch), archivo fuente `source.tar.gz` |
| Frecuencia de control | Actor a 2,5 Hz; rastreador de rumbo y marcha a 50 Hz; simulación MuJoCo a 200 Hz |
| Entorno de simulación | MuJoCo 4.2, NumPy 2.5.5, ONNX Runtime 1.32 |
| Número de robots | 4 (un actor compartido con parámetros comunes) |
| Duración de episodio | 14,4 s con 2 puntos de control |

## Arquitectura y entrenamiento

El sistema sigue un esquema actor-crítico centralizado con ejecución descentralizada (CTDE) propio de MAPPO. Un único actor compartido entre los cuatro robots recibe, por robot, las siguientes observaciones: el objetivo en un marco de ruta local, su propio movimiento, las posiciones y velocidades relativas de los tres compañeros, los vectores de objetivo anunciados por los compañeros y el reloj de fase. Durante el entrenamiento, un crítico central observa las cuatro poses, velocidades y metas. El actor produce consignas de rumbo y ritmo a 2,5 Hz que un rastreador de rumbo y la marcha congelada Pollen VelStand convierten en objetivos articulares a 50 Hz, con el simulador MuJoCo ejecutándose a 200 Hz con retardo de servo y holgura mecánica.

El entrenamiento parte del modelo Team Crossing con las nuevas entradas inicializadas a peso cero. La primera pasada del actor se entrenó durante 24 actualizaciones; la variante alternativa (Guided MAPPO) se entrenó 14 actualizaciones con un planificador de rutas compartido que asigna un arco y un tiempo de liberación a cada robot en cada punto de control, usando las capas ocultas de Team Crossing y una cabeza de salida inicializada a cero. Cada actor aprende después ajustes locales de rumbo y ritmo. La versión seleccionada corresponde a la actualización 5 de 14, con 12 mundos de cuatro robots por actualización. La recompensa combina progreso del equipo, puntos de control superados, separación y equilibrio. La selección se realizó con ocho semillas de validación independientes, priorizando pasos de equipo y después contactos, estabilidad, llegadas y error con bonificación por espaciado.

## Capacidades

- Coordinación multiagente de cuatro robots MicroDuck en simulación MuJoCo para una coreografía de giro en esquinas con inversión de sentido.
- Control de rumbo y ritmo a 2,5 Hz con seguimiento de trayectorias en arcos asignados por un planificador compartido.
- Mantenimiento de separación entre robots y estabilidad (eje vertical del tronco por encima de 0,75) durante toda la maniobra.
- Gestión de puntos de control con plazos: cada robot debe estar a menos de 8,5 cm de su marca en cada instante de control.
- Robustez ante aleatorización física: fricción del suelo 0,80–1,13, tensión de alimentación 7,18–7,82 V, inicio, marcas, rumbo y retardo de motor aleatorizados.
- Ejecución sin contactos entre robots (0 contactos en 16/16 ejecuciones de validación de Guided MAPPO).
- Reproducción determinista del episodio mediante `multi_guide.guided_play(Path("."), 19, 1, weights, record=True)`.
- No soporta tool calling, agentes de lenguaje, razonamiento simbólico ni capacidades multilingües: es un controlador de simulación.

## Casos de uso

- Coreografía robótica de exhibición en simulación: el modelo ejecuta una maniobra coordinada de cuatro robots con dos puntos de control y 14,4 s de duración, útil para generar vídeos de demostración y validar pipelines de control antes de trasladarlos a hardware.
- Investigación en aprendizaje por refuerzo multiagente: sirve como referencia reproducible de MAPPO con planificador compartido, con semillas, aleatorización física y métricas de evaluación publicadas para comparar variantes de algoritmo.
- Evaluación de planificadores de rutas: la comparación entre Guided MAPPO, Planner alone, First MAPPO pass y Team Crossing permite medir cuánto aporta el aprendizaje local frente a la planificación pura (4,2 cm de error medio peor frente a 4,3 cm del planificador solo).
- Banco de pruebas de robustez física: las condiciones aleatorizadas de fricción, tensión y retardo de motor permiten estudiar la sensibilidad de políticas de control a perturbaciones de simulación.
- Desarrollo de controladores jerárquicos: el diseño actor a 2,5 Hz más rastreador de rumbo y marcha VelStand a 50 Hz sirve como plantilla para arquitecturas de control por capas en robótica de patas.
- Validación de pipelines de simulación: la integración con MuJoCo 4.2, NumPy 2.5.5 y ONNX Runtime 1.32, junto con la reproducción de poses en `episode.json`, permite comprobar la consistencia numérica entre máquinas.

## Benchmarks y rendimiento

Resultados publicados en la model card sobre 16 semillas de validación independientes (83100–83115) con aleatorización física y plazos comunes:

| Controlador | Pasos de equipo | Ejecuciones con contacto | Erguido | Error medio peor |
|---|---:|---:|---:|---:|
| Guided MAPPO | 16/16 | 0 | 16/16 | 4,2 cm |
| First MAPPO pass | 0/16 | 16 | 16/16 | 7,6 cm |
| Planner alone | 16/16 | 0 | 16/16 | 4,3 cm |
| Original Team Crossing | 0/16 | 16 | 14/16 | 10,6 cm |
| Independent steering | 0/16 | 16 | 15/16 | 7,8 cm |

El error peor se define como la mayor distancia de cualquier robot a su marca cuando vence el plazo, promediada sobre las ejecuciones. La model card advierte explícitamente de que un empate no demuestra que el entrenamiento haya mejorado el rendimiento, en referencia a la cercanía entre Guided MAPPO (4,2 cm) y Planner alone (4,3 cm).

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el repositorio ocupa 0,0 GB y los pesos son un actor en NumPy y un crítico en PyTorch de tamaño reducido, por lo que la inferencia cabe en CPU.
- GPU recomendadas: no se especifican; el cuello de botella es la simulación MuJoCo a 200 Hz, no la inferencia de la red.
- Cabe en GPU de consumo: sí, cualquier GPU consumer es suficiente para la red; el rendimiento vendrá limitado por la simulación física.
- Opciones de despliegue: ejecución directa con MuJoCo 4.2, NumPy 2.5.5 y ONNX Runtime 1.32; la marcha VelStand se carga como `velstand.onnx` en el directorio de código extraído.
- Latencia y throughput: no disponibles; la model card indica que las diferencias de coma flotante entre máquinas pueden alterar los contactos, lo que afecta a la reproducibilidad.

## Comparativa con modelos similares

| Modelo | Tipo | Robots | Pasos de equipo (16 semillas) | Contactos | Error medio peor | Licencia |
|---|---|---:|---:|---:|---:|---|
| Guided MAPPO (este modelo) | MAPPO con planificador | 4 | 16/16 | 0 | 4,2 cm | No disponible |
| First MAPPO pass | MAPPO sin planificador | 4 | 0/16 | 16 | 7,6 cm | No disponible |
| Planner alone | Planificador sin aprendizaje | 4 | 16/16 | 0 | 4,3 cm | No disponible |
| Original Team Crossing | Modelo base | 4 | 0/16 | 16 | 10,6 cm | No disponible |
| Independent steering | Control independiente | 4 | 0/16 | 16 | 7,8 cm | No disponible |

No se dispone de comparación con controladores externos a la colección MicroDuck.

## Limitaciones y advertencias

- Es un coordinador de simulación: depende de posiciones del simulador, intenciones de los compañeros y objetivos sincronizados. No hay muestras de Bluetooth, ensayos en mundo real ni comandos de hardware.
- El actor no debe usarse en un slot individual de marcha; está diseñado para el rol de coordinación del equipo.
- Las diferencias de coma flotante entre máquinas pueden cambiar los contactos, lo que compromete la reproducibilidad exacta de las ejecuciones.
- La licencia no está disponible, por lo que no se puede confirmar el uso comercial.
- El margen de mejora frente al planificador puro es pequeño (4,2 cm frente a 4,3 cm de error medio peor); la model card advierte de que un empate no demuestra mejora por entrenamiento.
- La evaluación se limita a 16 semillas de validación y a una única tarea de coreografía; no hay datos de generalización a otras trayectorias, números de robots o condiciones físicas fuera del rango aleatorizado.
- No hay información sobre sesgos, alucinación ni comportamiento fuera de distribución más allá de las condiciones declaradas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/cagataydev/microduck-ma-019-pendulum
- Colección MicroDuck Multi Agent: https://huggingface.co/collections/cagataydev/microduck-multi-agent-6b25cc1be83a616826756ef8
- Modelo base Team Crossing: https://huggingface.co/cagataydev/microduck-team-crossing
- Políticas Pollen VelStand: https://huggingface.co/pollen-robotics/microduck-policies
- Replay de la tarea: https://huggingface.co/cagataydev/microduck-ma-019-pendulum/resolve/main/replay.mp4
- Póster del replay: https://huggingface.co/cagataydev/microduck-ma-019-pendulum/resolve/main/poster.jpg
- Ejecución original (revisión anterior): https://huggingface.co/cagataydev/microduck-ma-019-pendulum/tree/a6ae42a32dea4174cbaa72c81f5fd7eb9c3f2879
