# jungter/ucnrl-u44

## Resumen

UCNRL u44 es un agente de aprendizaje por refuerzo e imitación entrenado para jugar al minijuego *Ultimate Custom Night* (UCN) de la saga *Five Nights at Freddy's*, con los 50 personajes activos simultáneamente y en cualquier nivel de dificultad entre AI 1 y AI 77 (incluyendo niveles superiores a 20 propios del mod *UCN Unlocked*). Lo publica el usuario de Hugging Face jungter como parte del proyecto UCNRL, y se trata del checkpoint más reciente, fechado el 1 de enero de 2027.

El modelo es una red neuronal pequeña —un MLP con una GRU de 512 unidades y unos 3,2 millones de pesos para la política, más 3,3 millones adicionales para el crítico— que toma 256 características numéricas extraídas de lo que un jugador humano puede ver, oír o conocer de sus propios interruptores, y produce decisiones 60 veces por segundo. No procesa imágenes directamente: para jugar al juego real necesita un módulo de visión externo, `ucnrl-fused-v1`.

Su relevancia radica en que demuestra que una red de apenas 3 millones de parámetros, entrenada mediante imitación de un jugador scriptado en un simulador paralelizado (4.096 partidas simultáneas), puede alcanzar tasas de victoria del 95-96 % en niveles bajos y del 54-66 % en niveles extremos, y trasladar ese rendimiento al juego real (9 victorias de 15 partidas) sin leer el estado del juego desde memoria.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MLP con GRU de 512 unidades y salidas separadas por accion (puertas, conductos, ventilador, herramientas, mascara, linterna, oficina y monitor) |
| Parametros totales | 3,2 millones en la politica; 3,3 millones adicionales en el critico (no necesario para jugar) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (entrada fija de 256 caracteristicas numericas por decision; 60 decisiones por segundo) |
| Tipos de cuantizacion | no disponible (pesos en PyTorch, fichero `u44.pt`) |
| Idiomas soportados | no disponible (modelo de control, no de lenguaje) |
| Licencia | other |
| Formato de pesos | PyTorch (`u44.pt`, cargable con `torch.load(..., weights_only=True)`); el fichero contiene `policy`, `cfg` y `optimizer` |

## Arquitectura y entrenamiento

La politica es una red MLP con una GRU de 512 unidades que procesa una entrada de 256 números: 148 corresponden a lo que un jugador puede ver, oír o conocer de sus propios interruptores, y 108 se calculan a partir de ellos mediante `ucnrl/sim/public_memory.py` (versión 14). La red produce salidas independientes para cada subsistema de control (puertas, conductos de ventilación, ventilador, herramientas, máscara, linterna, oficina y monitor) y una pequeña corrección por cada nivel de IA, lo que permite operar en todo el rango AI 1-77 con un único modelo. El checkpoint incluye también un crítico de 3,3 millones de pesos que no es necesario en inferencia.

El entrenamiento combina imitación de un jugador scriptado (`ucnrl/agents/windows.py`) con aprendizaje por refuerzo en un simulador que ejecuta 4.096 partidas en paralelo. El simulador modela imperfecciones del juego real: avistamientos tardíos o fallidos, sonidos con retardo e input delay. El fichero `u44.pt` almacena los pesos de la política promediados (`policy`), las opciones de entrenamiento (`cfg`) y el estado del optimizador.

## Capacidades

- Control en tiempo real de *Ultimate Custom Night* a 60 decisiones por segundo.
- Manejo simultáneo de los 50 personajes del juego con un único modelo.
- Operación en cualquier nivel de IA entre 1 y 77, incluyendo niveles superiores a 20 del mod *UCN Unlocked*.
- Salidas separadas y especializadas para puertas, conductos, ventilador, herramientas, máscara, linterna, oficina y monitor.
- Generalización del simulador al juego real sin lectura del estado desde memoria (9 victorias de 15 partidas reales; 5 de 7 en la combinación 50/20).
- No procesa visión por sí mismo: requiere el módulo `ucnrl-fused-v1` como entrada visual en el juego real.
- No dispone de capacidades de lenguaje, tool calling ni razonamiento multi-paso.

## Casos de uso

- Investigación en aprendizaje por imitación: el checkpoint sirve como referencia reproducible de cómo combinar imitación de un script y RL con 4.096 entornos paralelos para tareas de control de alta frecuencia.
- Simulación y evaluación de políticas: `copy_eval.py` permite evaluar el modelo en el simulador a distintos niveles (por ejemplo, 20, 45 y 77) con 1.024 partidas, útil para comparar checkpoints del proyecto.
- Estudio de transferencia sim-a-real: el modelo está entrenado con ruido de percepción (avistamientos tardíos, sonidos con retardo, input delay) y se ha probado en el juego real sin leer memoria, lo que lo convierte en un caso de estudio de robustez.
- Benchmarking de agentes para videojuegos: con 3,2 millones de parámetros y 60 Hz de decisión, es una línea base ligera para comparar arquitecturas (MLP + GRU frente a alternativas) en entornos con muchas acciones discretas.
- Desarrollo de módulos de visión para juegos: sirve como consumidor de `ucnrl-fused-v1`, permitiendo validar pipelines de extracción de características visuales y su efecto en la tasa de victoria.
- Docencia y divulgación de RL: el tamaño reducido y la licencia de proyecto fan lo hacen manejable para explicar conceptos de política, crítico, entrenamiento paralelo y promediado de pesos en un caso concreto y medible.

## Benchmarks y rendimiento

Porcentaje de noches ganadas en el simulador, con todos los personajes al mismo nivel de IA y la acción más probable en cada paso:

| AI | 5 | 10 | 20 | 32 | 40 | 45 | 50 | 60 | 68 | 70 | 77 |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Noches ganadas | 95 % | 96 % | 70 % | 90 % | 78 % | 85 % | 66 % | 65 % | 63 % | 61 % | 54 % |

Tamaño de muestra: 2.048 noches en los niveles 20 y 45, y 372 noches en el resto. En el juego real, el modelo ganó 9 de 15 noches repartidas por todos los niveles y 5 de 7 en la combinación 50/20, sin leer el estado del juego desde memoria; el autor indica que son demasiado pocas partidas para calcular una tasa exacta. No se han publicado resultados de benchmarks estandarizados (MMLU, HumanEval, GSM8K u otros) porque el modelo no es de lenguaje.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 100 MB en fp32 para la política (3,2 millones de parámetros); el fichero del repositorio ocupa 0,1 GB e incluye crítico y optimizador.
- GPU recomendadas: cualquier GPU con soporte de PyTorch, incluidas GTX 1050 Ti o superiores; el cuello de botella es la latencia por paso a 60 Hz, no la memoria.
- Cabe en cualquier GPU de consumo, integrada moderna e incluso en CPU para una sola partida.
- Opciones de despliegue: PyTorch (`torch.load(..., weights_only=True)`) dentro del repositorio UCNRL; no se han publicado integraciones con vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput estimados: 60 decisiones por segundo en tiempo real; el simulador evalúa 4.096 noches en paralelo durante el entrenamiento, pero no se publican cifras de throughput de inferencia.

## Comparativa con modelos similares

No se han identificado en la información disponible modelos comparables de la misma categoría (agentes de RL para *Ultimate Custom Night* o para control de juegos con 50 personajes simultáneos). Se indica "no disponible".

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan; la política está entrenada contra un jugador scriptado concreto, por lo que puede heredar sus patrones de decisión.
- Riesgo de alucinación: no aplica en el sentido de lenguaje, pero el modelo puede tomar decisiones erróneas bajo condiciones de percepción distintas a las simuladas (ruido visual o sonoro mayor del previsto).
- Dependencia de un módulo de visión externo (`ucnrl-fused-v1`) para jugar al juego real; la política no ve imágenes por sí misma.
- Evaluación en el juego real limitada a 15 partidas (9 victorias), insuficiente para estimar una tasa fiable.
- Licencia "other" sin texto explícito en la información disponible; el autor aclara que *Ultimate Custom Night* y todo lo que se ve y oye en él pertenece a Scott Cawthon y a los demás autores del juego, y *UCN Unlocked* a sus modders. Es un proyecto fan para investigación, no afiliado a ellos, y nada en el repositorio concede derechos sobre las imágenes o sonidos del juego.
- Uso comercial: no se especifica autorización; la naturaleza fan del proyecto y la ausencia de derechos sobre el videojuego hacen desaconsejable su uso comercial.
- Solo soporta el juego *Ultimate Custom Night* y el rango de niveles AI 1-77; no es un modelo generalista.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/jungter/ucnrl-u44
- Repositorio del proyecto UCNRL: https://github.com/Ungter/UCNRL
- Módulo de visión requerido para el juego real: https://huggingface.co/jungter/ucnrl-fused-v1
- Dataset de visión: https://huggingface.co/datasets/jungter/ucnrl-vision
- Dataset de grabaciones: https://huggingface.co/datasets/jungter/ucnrl-recordings
