# cagataydev/microduck-ma-042-drawbridge

## Resumen

Drawbridge es un controlador multi-agente de refuerzo (reinforcement learning) desarrollado por cagataydev dentro de la colección MicroDuck Multi Agent. Se trata de la ficha 42 de 50 de dicha colección y resuelve una tarea concreta de coordinación: mantener fijos dos centinelas exteriores mientras el par central intercambia posiciones, protegiendo las posiciones ancla durante la rotación. El modelo opera sobre cuatro robots simulados (denominados ducks) en MuJoCo y se entrena con MAPPO (Multi-Agent PPO) sobre el modelo base cagataydev/microduck-team-crossing.

El interés técnico reside en que un único actor con parámetros compartidos entre los cuatro robots aprende una política de coordinación en un entorno físico simulado con fricción, retardos de servo y holgura mecánica aleatorizados. No es un modelo de lenguaje ni de visión: es una política de control para robótica simulada, con observaciones locales, intenciones anunciadas de los compañeros y un reloj de fase. Su relevancia es la de un banco de pruebas reproducible de coordinación multi-agente con métricas de éxito verificables (16 de 16 ejecuciones retenidas superadas).

El repositorio tiene un tamaño de 0.0 GB según Hugging Face, lo que indica que los artefactos principales son ficheros pequeños de pesos (actor en formato NPZ, crítico en PyTorch) más un archivo de código fuente, no un modelo de gran tamaño.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Política de control multi-agente (actor compartido + crítico central) entrenada con MAPPO; no es un transformer ni un modelo de lenguaje |
| Parametros totales | No disponible (el repositorio declara 0.0 GB; los pesos del actor se distribuyen en actor.npz) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (no aplica; el actor observa el estado actual a 2.5 Hz, no una secuencia de texto) |
| Tipos de cuantizacion | No disponible; los pesos se publican en NPZ (NumPy) y PT (PyTorch), sin cuantización declarada |
| Idiomas soportados | No disponible (no es un modelo de lenguaje) |
| Licencia | No disponible |
| Formato de pesos | actor.npz (NumPy, cargado con allow_pickle=False), critic.pt (PyTorch), más source.tar.gz con el código y un gait externo velstand.onnx |

## Arquitectura y entrenamiento

El sistema se compone de un actor por tarea con parámetros compartidos entre los cuatro robots y un crítico central que solo se usa durante el entrenamiento. Cada duck observa su objetivo en un marco de ruta local, su propio movimiento, las posiciones y velocidades relativas de tres compañeros, los vectores de objetivo anunciados por estos y el reloj de fase. El crítico central ve las cuatro poses, velocidades y metas completas. El entrenamiento parte de cagataydev/microduck-team-crossing con las nuevas entradas inicialmente ponderadas a cero.

La política se ejecuta a 2.5 Hz y ajusta rumbo y ritmo; un rastreador de rumbo y la marcha congelada Pollen VelStand (pollen-robotics/microduck-policies) convierten esas decisiones en objetivos articulares a 50 Hz. MuJoCo corre a 200 Hz con retardo de servo y holgura. El entrenamiento se realizó con MAPPO, actualización 18 de 24, con 12 mundos de cuatro robots por actualización. La aleatorización cubre fricción del suelo (0.80–1.13), tensión de alimentación (7.18–7.82 V), posición inicial, marcas, rumbo y retardo del motor. La recompensa premia el progreso del equipo, los checkpoints superados, la separación y el equilibrio.

## Capacidades

- Coordinación multi-agente de cuatro robots simulados en una tarea de intercambio de posiciones con dos centinelas fijos.
- Política compartida: un solo actor controla los cuatro robots con los mismos parámetros.
- Observación de intenciones de compañeros (vectores de objetivo anunciados) y reloj de fase sincronizado.
- Control de rumbo y ritmo a 2.5 Hz traducido a objetivos articulares a 50 Hz mediante la marcha VelStand.
- Cumplimiento de checkpoints con tolerancia de 8.5 cm por duck en cada plazo.
- Restricción de seguridad aprendida: cualquier contacto entre ducks o inclinación del eje vertical del tronco a 0.75 o menos invalida la ejecución completa.
- Reproducción determinista del episodio mediante multi_runtime.play con semilla, aunque diferencias de coma flotante entre máquinas pueden alterar los contactos.
- No dispone de generación de texto, razonamiento simbólico, tool calling, visión, audio ni capacidades multilingües.

## Casos de uso

- Validación de algoritmos de coordinación multi-agente: el entorno sirve como benchmark reproducible con 16 semillas retenidas (83100–83115), aleatorización física y plazos, permitiendo comparar MAPPO frente a controladores independientes con métricas de éxito, contactos y error máximo.
- Investigación en políticas compartidas: permite estudiar cómo un actor con parámetros compartidos entre cuatro agentes generaliza a posiciones iniciales y rumbos aleatorizados sin entrenar un modelo por robot.
- Desarrollo de controladores jerárquicos: el esquema de actor a 2.5 Hz más rastreador de rumbo y marcha a 50 Hz sobre MuJoCo a 200 Hz sirve de plantilla para arquitecturas de control en capas con retardos de servo y holgura.
- Pruebas de robustez física: la aleatorización de fricción (0.80–1.13) y tensión (7.18–7.82 V) permite evaluar la sensibilidad de la política a condiciones de suelo y alimentación variables antes de trasladar ideas a hardware.
- Generación de demostraciones y material docente: el repositorio incluye replay.mp4, poster.jpg y episode.json con poses de reproducción, útiles para ilustrar coordinación multi-robot en cursos o artículos técnicos.
- Comparación de controladores en tareas de formación: la tabla de evaluación con MAPPO, Team Crossing original y dirección independiente (16/16, 16/16 y 0/16 de éxito respectivamente) sirve como referencia para medir la aportación de la coordinación aprendida frente a control reactivo.
- Integración en pipelines de simulación: el runtime (MuJoCo 4.2, NumPy 2.5.5, ONNX Runtime 1.32) permite ejecutar el actor dentro de bucles de evaluación automatizados con métricas de error máximo y contactos.

## Benchmarks y rendimiento

Datos de la evaluación publicada en la model card sobre 16 semillas retenidas (83100–83115) con aleatorización física y plazos:

| Controlador | Éxito del equipo | Ejecuciones con contacto | Erguido | Error máximo medio |
|---|---:|---:|---:|---:|
| MAPPO | 16/16 | 0 | 16/16 | 4.7 cm |
| Original Team Crossing | 16/16 | 0 | 16/16 | 4.8 cm |
| Dirección independiente | 0/16 | 16 | 14/16 | 41.3 cm |

El error máximo se define como la mayor distancia de cualquier marca en su plazo, promediada sobre las ejecuciones. La model card advierte explícitamente de que un empate no demuestra que el entrenamiento haya mejorado el rendimiento. No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible, ya que no aplican a este tipo de modelo.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el repositorio declara 0.0 GB y los artefactos son ficheros pequeños (actor.npz, critic.pt), por lo que la política cabe holgadamente en cualquier GPU consumer o incluso en CPU.
- GPU recomendadas: no se especifican; el cuello de botella es la simulación MuJoCo a 200 Hz con cuatro robots, no la inferencia de la red.
- Cabe en GPU consumer: sí, previsiblemente en cualquier GPU con soporte para PyTorch y ONNX Runtime; no se detallan modelos concretos.
- Opciones de despliegue: runtime propio basado en MuJoCo 4.2, NumPy 2.5.5 y ONNX Runtime 1.32, con la marcha VelStand en velstand.onnx colocada en el directorio de código extraído. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican.
- Latencia y throughput: no disponibles; la model card indica que el actor se ejecuta a 2.5 Hz y la marcha a 50 Hz sobre MuJoCo a 200 Hz, con una duración de episodio de 7.2 s y reproducción a 25 fps.

## Comparativa con modelos similares

| Modelo | Tipo | Agentes | Éxito (16 semillas) | Contactos | Licencia | Disponibilidad |
|---|---|---:|---:|---:|---|---|
| microduck-ma-042-drawbridge (MAPPO) | Política RL multi-agente | 4 | 16/16 | 0 | No disponible | Hugging Face |
| microduck-team-crossing (original) | Política RL multi-agente | 4 | 16/16 | 0 | No disponible | Hugging Face |
| Dirección independiente (baseline) | Control reactivo | 4 | 0/16 | 16 | No aplica | Baseline de la evaluación |
| pollen-robotics/microduck-policies (VelStand) | Marcha de bajo nivel | 1 | No evaluado en esta tarea | No disponible | No disponible | Hugging Face |

No se dispone de otros modelos comparables de la misma categoría fuera de la colección MicroDuck Multi Agent.

## Limitaciones y advertencias

- Es un coordinador de simulación: depende de posiciones del simulador, intenciones de compañeros y objetivos sincronizados; no se han realizado pruebas con Bluetooth, ensayos en el mundo real ni comandos de hardware.
- El actor no debe colocarse en una ranura de marcha individual; está diseñado para la coordinación de cuatro robots, no para el control de un solo duck.
- Cualquier contacto entre ducks o una inclinación del eje vertical del tronco a 0.75 o menos invalida toda la ejecución, lo que hace la política frágil ante perturbaciones no modeladas.
- Diferencias de coma flotante entre máquinas pueden cambiar los contactos y, por tanto, el resultado de la reproducción.
- La licencia no está declarada, por lo que el uso comercial queda sin garantía legal explícita.
- El empate con el modelo base (16/16 frente a 16/16, 4.7 cm frente a 4.8 cm) no demuestra mejora; la model card lo señala expresamente.
- No hay información sobre sesgos, alucinación o cobertura idiomática porque el modelo no procesa lenguaje ni datos textuales.
- El entrenamiento se detuvo en la actualización 18 de 24, por lo que la política publicada no corresponde a un entrenamiento completo.

## Enlaces

- Hugging Face: https://huggingface.co/cagataydev/microduck-ma-042-drawbridge
- Colección MicroDuck Multi Agent: https://huggingface.co/collections/cagataydev/microduck-multi-agent-6b25cc1be83a616826756ef8
- Modelo base Team Crossing: https://huggingface.co/cagataydev/microduck-team-crossing
- Marcha Pollen VelStand: https://huggingface.co/pollen-robotics/microduck-policies
- Replay de la tarea: https://huggingface.co/cagataydev/microduck-ma-042-drawbridge/resolve/main/replay.mp4
- Póster del episodio: https://huggingface.co/cagataydev/microduck-ma-042-drawbridge/resolve/main/poster.jpg
