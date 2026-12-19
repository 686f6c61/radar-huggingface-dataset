# cagataydev/microduck-ma-027-convoy-bend

## Resumen

MicroDuck MA-027 Convoy Bend es un modelo de control multiagente entrenado con MAPPO (Multi-Agent Proximal Policy Optimization) para coordinar a cuatro robots MicroDuck en una formación cuadrada que debe recorrer un giro en ángulo recto manteniendo la cohesión del grupo. Lo desarrolla el usuario cagataydev como parte de la colección MicroDuck Multi Agent, y deriva por fine-tuning de cagataydev/microduck-team-crossing.

El modelo resuelve un problema concreto de robótica cooperativa: mantener una formación geométrica (cuadrado de cuatro unidades) a lo largo de un convoy que cambia de rumbo, con dos checkpoints intermedios y un límite de 14 segundos. Cada robot observa su objetivo en un marco local, su propio movimiento, posiciones y velocidades relativas de tres compañeros, sus vectores objetivo anunciados y un reloj de fase; un crítico central ve las cuatro poses durante el entrenamiento. La política resultante se ejecuta a 2,5 Hz sobre una marcha congelada (Pollen VelStand) que genera objetivos articulares a 50 Hz dentro de MuJoCo.

Es relevante porque demuestra coordinación multiagente con parámetros compartidos entre robots en un entorno físico simulado con fricción, voltaje y retardo de motor aleatorizados, y porque publica evaluación emparejada con 16 semillas retenidas (83100–83115) junto con los archivos de pesos, crítico y trazados de reproducción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Política de control multiagente (actor compartido por robot + crítico central) entrenada con MAPPO; no es un transformer de lenguaje |
| Parametros totales | no disponible (los pesos del actor se distribuyen como actor.npz; el crítico como critic.pt) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (no aplica; el modelo usa observaciones por paso, no ventanas de texto) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | no disponible |
| Formato de pesos | actor.npz (NumPy, cargar con allow_pickle=False) y critic.pt (PyTorch); archivo fuente source.tar.gz |

## Arquitectura y entrenamiento

El sistema es un controlador de simulación, no un modelo generativo. Un único actor con parámetros compartidos entre las cuatro unidades MicroDuck genera decisiones de rumbo y ritmo a 2,5 Hz. Cada robot observa: su objetivo en un marco de ruta local, su movimiento propio, posiciones y velocidades relativas de tres compañeros, los vectores objetivo anunciados por los compañeros y un reloj de fase. Durante el entrenamiento, un crítico central recibe las cuatro poses, velocidades y metas. Las salidas del actor se traducen en objetivos articulares a 50 Hz mediante un rastreador de rumbo y la marcha congelada Pollen VelStand; MuJoCo simula a 200 Hz con retardo de servo y holgura mecánica.

El entrenamiento se realizó con MAPPO durante 24 actualizaciones sobre 24, con 12 mundos de cuatro robots por actualización. El punto de partida es el modelo Team Crossing, con las nuevas entradas inicialmente ponderadas a cero. La recompensa combina progreso del equipo, checkpoints superados, separación entre robots y equilibrio. El escenario Convoy Bend exige que cada robot esté a menos de 8,5 cm de su marca en cada plazo (0,0 s, 6,0 s y 14,0 s), y falla si hay un solo contacto entre robots o si el eje vertical muestreado del tronco cae a 0,75 o menos. La simulación no se reinicia entre checkpoints. La evaluación emparejada usa las semillas 83100–83115 con aleatorización física (fricción del suelo 0,80–1,13, suministro 7,18–7,82 V, inicio, marcas, rumbo y retardo de motor aleatorizados).

## Capacidades

- Coordinación multiagente de cuatro robots MicroDuck en formación cuadrada.
- Seguimiento de una trayectoria con dos checkpoints y un giro en ángulo recto en 14,0 s.
- Control de rumbo y ritmo a 2,5 Hz, delegando el control articular a la marcha Pollen VelStand a 50 Hz.
- Observación de intenciones de compañeros (vectores objetivo anunciados) y reloj de fase compartido.
- Mantenimiento de separación sin contactos entre unidades y equilibrio (eje vertical del tronco por encima de 0,75).
- Robustez ante aleatorización de fricción, voltaje, rumbo inicial y retardo de motor.
- Reproducción determinista del episodio mediante multi_runtime.play(Path("."), 27, 1, weights, record=True).
- No soporta tool calling, function calling, razonamiento textual, visión, audio ni capacidades multilingües: es un controlador numérico de simulación.

## Casos de uso

- Validación de políticas de formación en simulación: usar el actor con MuJoCo 4.2 y la marcha VelStand para comprobar que una formación cuadrada completa un giro en ángulo recto dentro de los plazos, con umbral de 8,5 cm por marca.
- Estudio de coordinación multiagente con parámetros compartidos: comparar el actor MAPPO frente al controlador Team Crossing original y frente a dirección independiente usando las mismas 16 semillas (83100–83115) y el mismo report.json.
- Desarrollo de currículos de entrenamiento: el modelo sirve como punto de partida (fine-tuning) para tareas de convoy más complejas, ya que las nuevas entradas se inicializan a peso cero desde Team Crossing.
- Análisis de robustez física: ejecutar el episodio con la aleatorización de fricción (0,80–1,13) y voltaje (7,18–7,82 V) para medir sensibilidad a condiciones de contacto y alimentación.
- Generación de datos de demostración: grabar repeticiones con record=True para obtener poses (episode.json) y vídeo de reproducción del convoy.
- Evaluación de controladores alternativos: usar trials.json y report.json como referencia emparejada para comparar cualquier política candidata en el mismo escenario y semillas.
- Docencia e investigación en robótica: ilustrar cómo un crítico central y un actor compartido resuelven un problema de formación con restricciones geométricas y temporales.

## Benchmarks y rendimiento

Evaluación emparejada con 16 semillas retenidas (83100–83115), aleatorización física y plazos:

| Controlador | Éxito del equipo | Ejecuciones con contacto | Erguido | Error peor medio |
| --- | ---: | ---: | ---: | ---: |
| MAPPO | 16/16 | 0 | 16/16 | 5,1 cm |
| Team Crossing original | 16/16 | 0 | 16/16 | 5,2 cm |
| Dirección independiente | 16/16 | 0 | 16/16 | 5,0 cm |

El autor advierte explícitamente que un empate no demuestra que el entrenamiento haya mejorado el rendimiento. No se han publicado resultados de benchmarks adicionales en la información disponible.

## Requisitos de hardware

- No se especifican requisitos de VRAM ni GPU en la información disponible; el actor se carga con NumPy y el crítico con PyTorch, por lo que la inferencia puede ejecutarse en CPU.
- El entorno de ejecución requiere MuJoCo 4.2, NumPy 2.5.5 y ONNX Runtime 1.32, además de la marcha VelStand (velstand.onnx) colocada en el directorio de código extraído.
- No hay datos de latencia ni throughput publicados; la cadencia nominal es de 2,5 Hz para el actor, 50 Hz para objetivos articulares y 200 Hz para la simulación.
- No se indica compatibilidad con vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- El tamaño del repositorio es de 0,0 GB, por lo que el despliegue es ligero en disco.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Contexto | Rendimiento en la tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| cagataydev/microduck-ma-027-convoy-bend | Controlador multiagente MAPPO | no disponible | no aplica | 16/16, error peor medio 5,1 cm | no disponible | Hugging Face |
| cagataydev/microduck-team-crossing | Controlador multiagente base | no disponible | no aplica | 16/16, error peor medio 5,2 cm | no disponible | Hugging Face |
| Dirección independiente (línea base del informe) | Controlador sin coordinación | no disponible | no aplica | 16/16, error peor medio 5,0 cm | no disponible | Referencia en report.json |
| pollen-robotics/microduck-policies (VelStand) | Política de marcha individual | no disponible | no aplica | no evaluado en esta tarea | no disponible | Hugging Face |

## Limitaciones y advertencias

- Es un coordinador de simulación: depende de posiciones del simulador, intenciones de compañeros y objetivos sincronizados; no hay muestras de Bluetooth, pruebas en hardware real ni comandos físicos.
- El actor no debe usarse en una ranura de marcha individual; está diseñado para el rol de coordinación del equipo.
- Las diferencias de coma flotante entre máquinas pueden alterar los contactos y, por tanto, el resultado del episodio.
- Cualquier contacto entre robots o un eje vertical del tronco igual o inferior a 0,75 provoca el fallo de toda la ejecución.
- El éxito del equipo en la evaluación (16/16) es idéntico al de las líneas base, por lo que no hay evidencia publicada de mejora sobre Team Crossing o dirección independiente.
- La licencia no está disponible, lo que impide confirmar condiciones de uso comercial.
- No se especifican sesgos ni limitaciones idiomáticas porque el modelo no procesa texto ni lenguaje.
- El escenario está acotado a una formación de cuatro robots, dos checkpoints y 14,0 s; no hay datos sobre generalización a otras geometrías, número de robots o duraciones.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/cagataydev/microduck-ma-027-convoy-bend
- Colección MicroDuck Multi Agent: https://huggingface.co/collections/cagataydev/microduck-multi-agent-6b25cc1be83a616826756ef8
- Modelo base Team Crossing: https://huggingface.co/cagataydev/microduck-team-crossing
- Políticas MicroDuck (VelStand): https://huggingface.co/pollen-robotics/microduck-policies
- Reproducción en vídeo: https://huggingface.co/cagataydev/microduck-ma-027-convoy-bend/resolve/main/replay.mp4
- Póster de la reproducción: https://huggingface.co/cagataydev/microduck-ma-027-convoy-bend/resolve/main/poster.jpg
- Actor (actor.npz): https://huggingface.co/cagataydev/microduck-ma-027-convoy-bend/resolve/main/actor.npz
- Crítico (critic.pt): https://huggingface.co/cagataydev/microduck-ma-027-convoy-bend/resolve/main/critic.pt
- Archivo fuente (source.tar.gz): https://huggingface.co/cagataydev/microduck-ma-027-convoy-bend/resolve/main/source.tar.gz
- Informe de puntuaciones (report.json): https://huggingface.co/cagataydev/microduck-ma-027-convoy-bend/resolve/main/report.json
- Ensayos emparejados (trials.json): https://huggingface.co/cagataydev/microduck-ma-027-convoy-bend/resolve/main/trials.json
- Poses de reproducción (episode.json): https://huggingface.co/cagataydev/microduck-ma-027-convoy-bend/resolve/main/episode.json
