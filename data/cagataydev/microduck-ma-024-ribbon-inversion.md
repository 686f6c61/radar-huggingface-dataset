# cagataydev/microduck-ma-024-ribbon-inversion

## Resumen

MicroDuck MA-024 Ribbon Inversion es un checkpoint de control multi-agente entrenado con MAPPO (Multi-Agent Proximal Policy Optimization) para coordinar cuatro robots cuadrúpedos MicroDuck en un entorno simulado con MuJoCo. Lo publica el usuario cagataydev como parte de la colección MicroDuck Multi Agent, y es el vigésimo cuarto de cincuenta episodios de una serie de tareas de coreografía multi-robot. La tarea consiste en invertir el orden de cuatro carriles al cruzar una zona: cuatro patos parten en columnas separadas y deben intercambiar posiciones sin colisionar entre sí.

El modelo resuelve un problema de planificación y control descentralizado con observabilidad parcial: un actor compartido por los cuatro robots decide rumbo y ritmo a 2,5 Hz, mientras que un crítico centralizado (solo presente en entrenamiento) ve las poses, velocidades y objetivos de todo el equipo. La política se apoya en la marcha congelada Pollen VelStand, que traduce las decisiones de alto nivel en consignas articulares a 50 Hz dentro de una simulación MuJoCo a 200 Hz.

Su relevancia es acotada pero clara: sirve como referencia reproducible de coordinación multi-agente con restricciones duras de seguridad (cualquier contacto entre patos invalida el episodio) y demuestra que un planificador de rutas compartido combinado con ajustes locales aprendidos supera tanto al planificador solo como a MAPPO sin guía. No es un modelo de lenguaje ni un modelo fundacional: es un artefacto de investigación en robótica y aprendizaje por refuerzo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Política actor-crítico para control multi-agente (MAPPO guiado); actor compartido entre 4 robots con observaciones locales y crítico centralizado en entrenamiento |
| Parametros totales | No disponible (el checkpoint del actor se distribuye como `actor.npz` en NumPy; no se declara el recuento de parámetros) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (no es un modelo de secuencia; el horizonte del episodio es de 8,8 s con checkpoints intermedios) |
| Tipos de cuantizacion | No disponible (pesos en `actor.npz` y `critic.pt`, sin versiones cuantizadas publicadas) |
| Idiomas soportados | No aplica (modelo de control robótico, no procesa texto) |
| Licencia | No disponible |
| Formato de pesos | `actor.npz` (NumPy, cargado con `allow_pickle=False`), `critic.pt` (PyTorch), `source.tar.gz` con el código de ejecución |

## Arquitectura y entrenamiento

El sistema es un controlador jerárquico de dos niveles. En el nivel superior, un actor con parámetros compartidos entre los cuatro robots opera a 2,5 Hz y ajusta rumbo y ritmo. Cada pato observa su objetivo en un marco de ruta local, su propio movimiento, las posiciones y velocidades relativas de tres compañeros, los vectores de objetivo anunciados por estos y el reloj de fase. Durante el entrenamiento, un crítico centralizado ve las cuatro poses, velocidades y objetivos. En el nivel inferior, un rastreador de rumbo y la marcha congelada Pollen VelStand convierten esas decisiones en consignas articulares a 50 Hz, y MuJoCo simula a 200 Hz con retardo de servo y holgura mecánica.

El entrenamiento se hizo en dos pasadas. La primera política (MAPPO original) se entrenó durante 24 actualizaciones y fracasó por completo en la tarea (0/16 episodios de equipo). La segunda, seleccionada como Guided MAPPO, se entrenó durante 14 actualizaciones con 12 mundos de cuatro robots por actualización y añade un planificador de rutas compartido que asigna un arco y un instante de liberación a cada pato en cada checkpoint. La política reutiliza las capas ocultas de Team Crossing y añade una cabeza de salida inicializada a cero, de modo que el comportamiento parte del modelo base y aprende ajustes locales de rumbo y ritmo. La recompensa combina progreso del equipo, checkpoints superados, separación entre robots y equilibrio. La selección del checkpoint usó ocho semillas de validación independientes, ordenando por episodios de equipo superados y después por contactos, estabilidad, llegadas y error, con una bonificación por espaciado.

## Capacidades

- Coordinación multi-agente de cuatro robots cuadrúpedos en simulación MuJoCo con observabilidad parcial y política compartida.
- Inversión de orden de cuatro carriles: los cuatro patos deben intercambiar posiciones y llegar a sus marcas en 8,8 s.
- Cumplimiento de restricciones duras de seguridad: un solo contacto entre patos o un eje vertical muestreado por debajo de 0,75 invalida el episodio completo.
- Control jerárquico a dos frecuencias: decisiones de rumbo y ritmo a 2,5 Hz y consignas articulares a 50 Hz mediante la marcha VelStand.
- Generalización a perturbaciones físicas: fricción de suelo entre 0,80 y 1,13, tensión de alimentación entre 7,18 y 7,82 V, y aleatorización de posición inicial, marcas, rumbo y retardo de motor.
- Reproducción determinista del episodio mediante `multi_guide.guided_play(Path("."), 24, 1, weights, record=True)`.
- No soporta tool calling, agentes de lenguaje, razonamiento simbólico, visión, audio ni capacidades multilingües: es exclusivamente un controlador de robótica simulado.

## Casos de uso

- Investigación en coordinación multi-agente: el checkpoint sirve como línea base reproducible para comparar algoritmos MAPPO con y sin planificador compartido bajo las mismas 16 semillas (83100–83115), la misma aleatorización física y los mismos plazos.
- Estudio de planificación jerárquica en robótica: permite aislar la contribución del planificador de rutas (10/16 episodios superados por sí solo) frente a los ajustes locales aprendidos (12/16), lo que resulta útil para diseñar arquitecturas de control con capas de planificación y capas reactivas.
- Evaluación de seguridad en enjambres: la métrica de contactos entre robots y la restricción de eje vertical permiten medir cuánto margen de seguridad introduce el guiado (4 de 16 ejecuciones con contacto frente a 16 de 16 en MAPPO sin guía).
- Transferencia a hardware como objetivo de investigación: el pipeline (actor a 2,5 Hz más marcha VelStand a 50 Hz) está pensado para ejecutarse sobre los MicroDuck reales de Pollen Robotics, aunque el autor advierte explícitamente de que no se han realizado pruebas en hardware ni se incluyen comandos de Bluetooth.
- Generación de datos de demostración y currículos: el código de reproducción y los ficheros `episode.json` con poses de reproducción permiten grabar trayectorias etiquetadas para entrenar o validar otros controladores.
- Análisis de robustez frente a no idealidades de simulación: las variaciones de fricción, tensión y retardo de motor permiten estudiar la sensibilidad de la política a parámetros físicos antes de plantear un despliegue real.
- Benchmarking interno de la colección MicroDuck: al ser el episodio 24 de 50 de la serie, sirve para comparar dificultad y tasas de éxito entre tareas de coreografía (cruce de equipo, inversión de cinta, etc.).

## Benchmarks y rendimiento

Resultados publicados en la model card sobre 16 semillas reservadas (83100–83115), con aleatorización física y plazos idénticos para todos los controladores:

| Controlador | Episodios de equipo superados | Ejecuciones con contacto | Erguidos | Error máximo medio |
|---|---:|---:|---:|---:|
| Guided MAPPO (seleccionado) | 12/16 | 4 | 16/16 | 4,1 cm |
| Primer pase de MAPPO | 0/16 | 16 | 16/16 | 5,1 cm |
| Solo planificador | 10/16 | 6 | 16/16 | 4,2 cm |
| Team Crossing original | 0/16 | 16 | 16/16 | 42,7 cm |
| Dirección independiente | 0/16 | 16 | 15/16 | 11,4 cm |

El error máximo se define como la mayor distancia de cualquier pato a su marca en el instante del plazo, promediada sobre las ejecuciones. El autor advierte de que un empate no demuestra mejora por entrenamiento. Los 4 episodios fallidos de Guided MAPPO se documentan en el registro de ensayos (`trials.json`). No se han publicado resultados de benchmarks adicionales (tipo MMLU, HumanEval o GSM8K) porque no aplican a este tipo de modelo.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el actor se distribuye como `actor.npz` y el crítico como `critic.pt`, sin que se declare el tamaño en parámetros. El coste dominante no es el de la red neuronal sino el de la simulación MuJoCo a 200 Hz con cuatro robots.
- GPU recomendadas: no se especifican. La inferencia del actor a 2,5 Hz es trivial en CPU; el cuello de botella es la simulación física, que puede ejecutarse en CPU.
- Cabe en GPU de consumo: previsiblemente sí, dado que la política es pequeña y la simulación MuJoCo no requiere aceleración gráfica, aunque el autor no publica requisitos mínimos.
- Opciones de despliegue: el runtime documentado es MuJoCo 4.2, NumPy 2.5.5 y ONNX Runtime 1.32, con la marcha VelStand fijada en `velstand.onnx`. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de artefacto.
- Latencia y throughput: el episodio completo dura 8,8 s de tiempo simulado y la reproducción se graba a 25 fps; no se publican cifras de latencia de inferencia ni de rendimiento en tiempo real.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Contexto / horizonte | Rendimiento en la tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| MicroDuck MA-024 Ribbon Inversion (Guided MAPPO) | Actor-crítico MAPPO guiado por planificador | No disponible | 8,8 s, 4 checkpoints | 12/16 episodios, 4/16 con contacto | No disponible | Hugging Face, `actor.npz` + código |
| MicroDuck MA-024 Ribbon Inversion (primer pase MAPPO) | MAPPO sin planificador | No disponible | 8,8 s | 0/16 episodios, 16/16 con contacto | No disponible | Misma rama del repo |
| MicroDuck Team Crossing (modelo base) | MAPPO para cruce de equipo | No disponible | No disponible | 0/16 en esta tarea, error máximo 42,7 cm | No disponible | Hugging Face, colección MicroDuck |
| Planificador solo (control) | Planificador de rutas sin ajustes aprendidos | No aplica | 8,8 s | 10/16 episodios, 6/16 con contacto | No disponible | Incluido en el código fuente |

La comparativa relevante es interna a la colección: el modelo base Team Crossing no transfiere directamente a la tarea de inversión de carriles (0/16), y la ganancia de Guided MAPPO sobre el planificador solo es de dos episodios (12/16 frente a 10/16), con una reducción de contactos de 6 a 4. No se conocen modelos públicos comparables de otros autores para esta tarea concreta.

## Limitaciones y advertencias

- Es un coordinador de simulación: depende de posiciones del simulador, de las intenciones anunciadas por los compañeros y de objetivos sincronizados. No se han hecho pruebas en hardware real ni se incluyen comandos de Bluetooth.
- El actor no debe usarse en un slot de marcha individual: está diseñado para el control coordinado del equipo, no para pilotar un robot aislado.
- Tasa de éxito del 75 % (12/16): uno de cada cuatro episodios falla, y 4 de 16 presentan contacto entre robots, lo que invalida la ejecución según las reglas de la tarea.
- Riesgo de sobreajuste a las condiciones de entrenamiento: la evaluación usa 16 semillas fijas (83100–83115) y el autor advierte de que un empate entre controladores no demuestra mejora; la selección del checkpoint se hizo sobre 8 semillas de validación separadas.
- Sensibilidad numérica: el propio autor señala que diferencias de coma flotante entre máquinas pueden alterar los contactos, lo que complica la reproducibilidad exacta entre plataformas.
- Dependencia de artefactos externos: requiere `velstand.onnx` de Pollen Robotics colocado en el directorio extraído, además de versiones concretas de MuJoCo (4.2), NumPy (2.5.5) y ONNX Runtime (1.32).
- Licencia no declarada: no se especifica licencia, por lo que el uso comercial queda sin marco legal claro y debe consultarse con el autor.
- Sin información sobre sesgos ni alucinación: no aplica en el sentido habitual, pero el modelo no tiene capacidad de generalizar fuera del dominio de la tarea entrenada (cuatro patos, cuatro carriles, 8,8 s).
- Documentación mínima: 0 descargas y 0 likes en el momento de la consulta, sin idiomas ni licencia declarados, lo que indica un artefacto de investigación sin soporte ni mantenimiento garantizado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/cagataydev/microduck-ma-024-ribbon-inversion
- Colección MicroDuck Multi Agent: https://huggingface.co/collections/cagataydev/microduck-multi-agent-6b25cc1be83a616826756ef8
- Modelo base Team Crossing: https://huggingface.co/cagataydev/microduck-team-crossing
- Reproducción del episodio (vídeo): https://huggingface.co/cagataydev/microduck-ma-024-ribbon-inversion/resolve/main/replay.mp4
- Ficheros del checkpoint: `actor.npz`, `critic.pt`, `source.tar.gz`, `report.json`, `trials.json`, `episode.json` en el repositorio del modelo
- Marcha VelStand de Pollen Robotics: https://huggingface.co/pollen-robotics/microduck-policies
