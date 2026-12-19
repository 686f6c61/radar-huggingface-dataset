# cagataydev/microduck-ma-044-guard-change

## Resumen

MicroDuck MA-044 "Guard Change" es una política de control multi-agente entrenada con MAPPO (Multi-Agent Proximal Policy Optimization) para coordinar a cuatro robots cuadrúpedos MicroDuck en un entorno simulado con MuJoCo. El modelo resuelve un problema de coreografía cooperativa: hacer que cuatro unidades intercambien posiciones (los centinelas retroceden mientras los refuerzos avanzan desde la retaguardia) sin colisiones y manteniendo la verticalidad, con checkpoints temporizados a 4,0 s y 11,2 s.

Lo desarrolla el usuario cagataydev como parte de la colección MicroDuck Multi Agent (pieza 44 de 50) y se presenta como un fine-tuning de la política base "Team Crossing". Es relevante porque demuestra un pipeline completo de entrenamiento multi-agente con observaciones parciales, crítico centralizado y despliegue en tiempo real sobre un simulador físico con fricción, retardo de servo y holgura mecánica aleatorizados.

El modelo no es un modelo de lenguaje: es un coordinador de alto nivel que emite consignas de rumbo y velocidad a 2,5 Hz, delegando el control articular a una marcha congelada (Pollen VelStand) que opera a 50 Hz.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Política actor-crítico MAPPO sobre red neuronal (PyTorch); actor compartido entre 4 robots, crítico centralizado solo en entrenamiento |
| Parametros totales | No disponible (pesos del actor en `actor.npz`, crítico en `critic.pt`) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (observación por agente: objetivo en marco local, movimiento propio, posiciones y velocidades relativas de 3 compañeros, vectores de objetivo anunciados y reloj de fase) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No aplica (modelo de control robótico) |
| Licencia | No disponible |
| Formato de pesos | `actor.npz` (NumPy, cargado con `allow_pickle=False`), `critic.pt` (PyTorch), `source.tar.gz` (código fuente) |

## Arquitectura y entrenamiento

La política sigue un esquema actor-crítico centralizado con ejecución descentralizada (CTDE). Un único actor con parámetros compartidos entre los cuatro robots decide rumbo y ritmo a 2,5 Hz; un crítico central que observa las cuatro poses, velocidades y objetivos se usa únicamente durante el entrenamiento. El actor parte de la política "Team Crossing" y las nuevas entradas arrancan con peso cero, de modo que el aprendizaje añade capacidades sin degradar el comportamiento base.

El entrenamiento usa MAPPO con 24 actualizaciones (el checkpoint publicado corresponde a la actualización 18) y 12 mundos de cuatro robots por actualización. La recompensa combina progreso del equipo, checkpoints superados, separación entre agentes y equilibrio. La simulación se ejecuta en MuJoCo 4.2 a 200 Hz con retardo de servo y holgura; el seguimiento de rumbo y la marcha congelada Pollen VelStand convierten las consignas del actor en objetivos articulares a 50 Hz. La aleatorización de dominio cubre fricción del suelo (0,80–1,13), tensión de alimentación (7,18–7,82 V), posición inicial, marcas, orientación y retardo de motor.

## Capacidades

- Coordinación multi-agente de cuatro robots con un actor de parámetros compartidos.
- Intercambio de posiciones ("guard change"): los centinelas ceden el paso mientras los refuerzos avanzan desde la retaguardia.
- Navegación a checkpoints temporizados (4,0 s y 11,2 s) con tolerancia de 8,5 cm por robot.
- Evitación de colisiones entre robots y mantenimiento de verticalidad (eje superior del tronco > 0,75).
- Observaciones parciales: cada robot ve a sus tres compañeros en marco relativo y los vectores de objetivo anunciados.
- Control jerárquico: consignas de alto nivel a 2,5 Hz sobre una marcha congelada a 50 Hz.
- Reproducción determinista de episodios con semilla fija (`multi_runtime.play(Path("."), 44, 1, weights, record=True)`).

## Casos de uso

- Coreografía de robots de escuadrón: el modelo coordina el relevo de posiciones de cuatro unidades en formación, útil para demostraciones de robótica de enjambre y validación de políticas multi-agente.
- Investigación en MAPPO y CTDE: sirve como referencia reproducible con código fuente, pesos del actor y crítico, y configuración de aleatorización de dominio documentada.
- Evaluación de robustez sim-a-real: los rangos de fricción, tensión y retardo de motor permiten estudiar la sensibilidad de la política antes de trasladarla a hardware.
- Generación de datos de entrenamiento por imitación: los episodios grabados (`episode.json`, `replay.mp4`) pueden usarse como demostraciones para políticas de un solo agente o para aprendizaje por refuerzo offline.
- Benchmark de coordinación multi-robot: la tabla de 16 semillas retenidas (83100–83115) con métricas de error máximo y contactos sirve como línea base para comparar controladores.
- Validación de pipelines de simulación: el runtime fijado (MuJoCo 4.2, NumPy 2.5.5, ONNX Runtime 1.32) permite reproducir contactos y trayectorias en entornos de CI.

## Benchmarks y rendimiento

Resultados publicados en la model card sobre 16 semillas retenidas (83100–83115) con aleatorización física y plazos:

| Controlador | Equipos aprobados | Runs con contacto | Vertical | Error máximo medio |
|---|---:|---:|---:|---:|
| MAPPO | 16/16 | 0 | 16/16 | 4,9 cm |
| Original Team Crossing | 16/16 | 0 | 16/16 | 5,0 cm |
| Independent steering | 16/16 | 0 | 16/16 | 5,0 cm |

El autor advierte explícitamente de que un empate no demuestra mejora por entrenamiento. La coreografía nominal parte de las posiciones (-47, -21), (7, -21), (7, 21) y (-47, 21) cm y termina en (7, -21), (7, -49), (7, 49) y (7, 21) cm a los 11,2 s.

## Requisitos de hardware

- VRAM estimada: no disponible; el actor se carga como `actor.npz` en NumPy y el crítico en PyTorch, por lo que la huella es mínima (el repositorio ocupa 0,0 GB).
- GPU recomendadas: no se especifican; la inferencia del actor a 2,5 Hz no requiere GPU.
- GPU de consumo: el cuello de botella es la simulación MuJoCo a 200 Hz con cuatro robots, no la red neuronal; cualquier CPU moderna debería bastar para la reproducción.
- Opciones de despliegue: runtime propio (`multi_runtime.play`) con MuJoCo 4.2, NumPy 2.5.5 y ONNX Runtime 1.32 para la marcha VelStand (`velstand.onnx`).
- Latencia y throughput: no disponibles; la model card indica 25 fps en la grabación del replay y un episodio de 11,2 s.

## Comparativa con modelos similares

| Modelo | Tipo | Robots | Resultado en 16 semillas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MicroDuck MA-044 Guard Change | MAPPO, actor compartido | 4 | 16/16, 4,9 cm | No disponible | Hugging Face |
| MicroDuck Team Crossing | Política base (fine-tune origen) | 4 | 16/16, 5,0 cm | No disponible | Hugging Face |
| Independent steering | Controlador de referencia | 4 | 16/16, 5,0 cm | No disponible | Referencia en la model card |
| Pollen VelStand | Marcha congelada (control articular) | 1 | No aplica | No disponible | Hugging Face (pollen-robotics/microduck-policies) |

## Limitaciones y advertencias

- Es un coordinador de simulación: depende de posiciones del simulador, intenciones de compañeros y objetivos sincronizados; no hay muestras de Bluetooth, pruebas en mundo real ni comandos de hardware.
- El actor no debe usarse en un slot de marcha individual; requiere el runtime multi-agente completo.
- Las diferencias de coma flotante entre máquinas pueden alterar los contactos y, por tanto, la reproducción exacta del episodio.
- La licencia no está disponible, por lo que no puede confirmarse el uso comercial.
- El autor advierte de que el empate con los controladores de referencia no demuestra mejora por entrenamiento.
- La evaluación se limita a 16 semillas y a un escenario de coreografía; no hay datos de generalización a otras formaciones, número de robots o terrenos.
- No se publican detalles de sesgos, alucinación ni comportamiento fuera de distribución más allá de la aleatorización de dominio descrita.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/cagataydev/microduck-ma-044-guard-change
- Colección MicroDuck Multi Agent: https://huggingface.co/collections/cagataydev/microduck-multi-agent-6b25cc1be83a616826756ef8
- Modelo base Team Crossing: https://huggingface.co/cagataydev/microduck-team-crossing
- Políticas MicroDuck de Pollen Robotics: https://huggingface.co/pollen-robotics/microduck-policies
- Replay del episodio: https://huggingface.co/cagataydev/microduck-ma-044-guard-change/resolve/main/replay.mp4
