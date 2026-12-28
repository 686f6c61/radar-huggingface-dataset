# ai-journey-india/dabbawala-dqn

## Resumen

Dabbawala DQN es un agente de aprendizaje por refuerzo profundo (Deep Q-Network) desarrollado por Raj Patil y Bhavesh Patil dentro del proyecto ai-journey, publicado bajo el identificador ai-journey-india/dabbawala-dqn en Hugging Face. El modelo decide qué tiffin (fiambrera) debe recoger o entregar a continuación un dabbawala en una ciudad simulada de 12 x 12 celdas inspirada en Bombay, con atascos móviles y un factor de monzón probabilístico.

Arquitectónicamente es muy ligero: dos perceptrones multicapa (MLP) pequeños compartidos entre todos los tiffins, con 50.689 parámetros en total y pesos de apenas 204 kB en safetensors y 210 kB en ONNX. No es un modelo de lenguaje ni tiene ventana de contexto: recibe un vector de 89 características por día (17 sobre el estado del día y 9 por cada uno de hasta 8 tiffins) y devuelve 8 valores Q, uno por tiffin.

Su relevancia es educativa y de investigación aplicada en RL: sirve para estudiar cómo funciona el deep Q-learning, comparar DQN frente a Double DQN, y contrastar políticas aprendidas con una regla heurística (parada más cercana) y un algoritmo genético. No está pensado para rutas reales ni para juzgar el trabajo de repartidores reales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Dos MLP pequeños compartidos entre tiffins (DQN); el primero codifica cada tiffin en 96 números, el segundo combina esa representación con la media y el máximo sobre todos los tiffins y emite un valor Q |
| Parametros totales | 50.689 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (entrada fija de 89 características; hasta 8 tiffins) |
| Tipos de cuantizacion | No disponible (pesos ya muy pequeños; no se documentan cuantizaciones) |
| Idiomas soportados | No disponible (no es un modelo de lenguaje) |
| Licencia | MIT |
| Formato de pesos | safetensors (model.safetensors, 204 kB) y ONNX (model.onnx, 210 kB) |

## Arquitectura y entrenamiento

El modelo es un DQN con arquitectura de red compartida por tiffin: una primera MLP transforma cada tiffin (9 características) en un vector de 96 dimensiones; una segunda MLP observa esos vectores junto con la media y el máximo sobre todos los tiffins y produce un único valor Q por tiffin. La entrada diaria completa consta de 89 números: 17 sobre el día (posición del dabbawala, reloj, lluvia, tiffins restantes y posición y dirección de tres atascos) más 9 por cada uno de los 8 tiffins. La salida son 8 valores, correspondientes al recompensa esperada del resto del día dividida por 20; se elige el mayor entre los tiffins aún pendientes.

El entrenamiento no usa dataset: la red jugó 57.600 días en un simulador propio (MIT) con entre 3 y 8 tiffins, probabilidad de resbalón entre 0 y 0.35, y direcciones y atascos nuevos cada día. La recompensa diaria es menos el tiempo medio de entrega en minutos, más 20 si todos los tiffins llegan a tiempo (60 minutos), menos 20 si todos llegan tarde. Se usó deep Q-learning con replay buffer de 400.000 decisiones, red objetivo renovada cada 200 pasos, pérdida Huber, epsilon decreciente de 1 a 0.05 en la primera mitad, Adam con tasa de aprendizaje de 1e-3 a 5e-5, lotes de 1.024 y 630.000 decisiones, sin descuento. El entrenamiento completo llevó unos 7 minutos en una GPU de portátil RTX 3050 Ti. Se entrenaron DQN y Double DQN con tres semillas cada uno y se publicó la semilla con mejor recompensa en 540 días de validación. El archivo `model.*` corresponde a DQN con semilla 0; los archivos `dqn_seed_*.safetensors` y `double_dqn_seed_*.safetensors` contienen las seis redes de la comparativa.

## Capacidades

- Toma de decisiones secuenciales en un entorno de refuerzo: elige qué tiffin atender a continuación maximizando la recompensa esperada del día.
- Política entrenada para un entorno de cuadrícula 12 x 12 con atascos móviles y lluvia probabilística (monzón).
- Manejo de entre 3 y 8 tiffins por día, con probabilidad de resbalón de 0 a 0.35.
- Exportación a ONNX para inferencia en navegador (0,3 ms por decisión) además de safetensors/PyTorch en CPU (0,6 ms por decisión en un hilo de portátil).
- No soporta tool calling, agentes multi-paso fuera del episodio diario, ni capacidades multilingües, de visión o de audio.

## Casos de uso

- Docencia de deep Q-learning: el modelo y su código permiten reproducir el ciclo completo (entorno, replay buffer, red objetivo, evaluación) en minutos, con la ventaja de que el entrenamiento cabe en una GPU de portátil.
- Comparación de algoritmos de RL: los seis checkpoints publicados (DQN y Double DQN con tres semillas) permiten estudiar la varianza entre semillas y la diferencia entre variantes sobre un mismo entorno.
- Benchmark de políticas heurísticas frente a aprendidas: la evaluación publicada compara DQN con una regla de parada más cercana y con un algoritmo genético, útil para enseñar cuándo una política aprendida gana y cuándo no.
- Demo interactiva en navegador: el modelo ONNX de 210 kB puede ejecutarse en el navegador (0,3 ms por decisión) para visualizar políticas en tiempo real en un Space de Hugging Face.
- Investigación sobre robustez a perturbaciones: el simulador permite variar la probabilidad de monzón y los atascos móviles para estudiar generalización a condiciones no vistas durante el entrenamiento.
- Prototipado de entornos Gymnasium personalizados: el código del simulador (MIT) sirve como base para construir entornos de logística urbana simplificados y entrenar otros agentes.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados), sobre 500 días de prueba con atascos móviles, promediando 3, 5 y 8 tiffins y la media de tres semillas de entrenamiento. Se compara con la regla de parada más cercana y con un algoritmo genético (tiempo medio de entrega en minutos, menor es mejor; en paréntesis la media ± desviación estándar de las tres semillas DQN).

| Tiffins | Monzón p | Dabbawala DQN (min) | A tiempo (%) | Regla más cercana (min) | Algoritmo genético (min) |
|---|---|---|---|---|---|
| 3 | 0 | 32,4 (32,4 ± 0,0) | 94,3 (94,4 ± 0,1) | 33,3 | 33,4 |
| 3 | 0,1 | 33,6 (33,6 ± 0,1) | 92,5 (92,8 ± 0,3) | 34,4 | 34,9 |
| 3 | 0,3 | 35,4 (35,5 ± 0,1) | 90,8 (90,6 ± 0,3) | 36,3 | 36,9 |
| 5 | 0 | 42,3 (42,0 ± 0,6) | 80,8 (81,1 ± 0,7) | 43,6 | 42,5 |
| 5 | 0,1 | 43,8 (43,6 ± 0,3) | 77,3 (77,9 ± 0,8) | 45,0 | 44,6 |
| 5 | 0,3 | 46,9 (46,5 ± 0,5) | 72,8 (73,4 ± 0,7) | 47,9 | 47,0 |
| 8 | 0 | 51,9 (52,0 ± 0,2) | 65,1 (65,2 ± 0,4) | 53,7 | 52,7 |
| 8 | 0,1 | 54,4 (54,3 ± 0,2) | 61,6 (61,9 ± 0,3) | 55,5 | 55,2 |
| 8 | 0,3 | 58,4 (58,7 ± 0,2) | 57,2 (56,9 ± 0,3) | 59,7 | 59,0 |

Métrica agregada declarada en model-index: tiempo medio de entrega de 43,8 minutos en el escenario de referencia (5 tiffins, monzón 0,1).

## Requisitos de hardware

- Inferencia en CPU: viable sin GPU; 50.689 parámetros y pesos de 204 kB (safetensors) o 210 kB (ONNX). La model card reporta 0,6 ms por decisión en un hilo de CPU de portátil y 0,3 ms en navegador.
- GPU: no requerida para inferencia; el entrenamiento completo se realizó en unos 7 minutos en una RTX 3050 Ti de portátil, incluso compartiendo GPU con otros dos entrenamientos.
- Cabe en cualquier GPU de consumo e incluso en entornos sin GPU.
- Opciones de despliegue: PyTorch (safetensors), ONNX Runtime y ejecución en navegador; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplican a un DQN).
- Latencia y throughput: 0,6 ms/decisión en CPU de portátil; 0,3 ms/decisión en navegador. La mayor parte del tiempo se consume en calcular los tiempos de viaje percibidos, no en la red.

## Comparativa con modelos similares

No existen modelos públicos equivalentes documentados para este entorno específico. La comparativa relevante es frente a las políticas con las que se evaluó, según los datos del propio autor:

| Política | Naturaleza | Tiempo medio 5 tiffins, monzón 0,1 (min) | Licencia | Disponibilidad |
|---|---|---|---|---|
| Dabbawala DQN (este modelo) | Red neuronal DQN, 50.689 parámetros | 43,8 | MIT | Hugging Face + GitHub |
| Regla de parada más cercana | Heurística determinista | 45,0 | MIT (en el repositorio) | GitHub |
| Algoritmo genético | Búsqueda metaheurística con replanificación | 44,6 | MIT (en el repositorio) | GitHub |

## Limitaciones y advertencias

- Es una simulación, no un sistema de rutas real: solo conoce una ciudad inventada de 12 x 12 celdas, tres puentes, hasta 8 tiffins y una probabilidad de resbalón de hasta 0,35.
- Peor que la planificación cuando el tráfico es predecible: sin atascos o con atascos estáticos, el algoritmo genético es entre 1,3 y 4,9 minutos más rápido, porque la red nunca vio esos días durante el entrenamiento.
- Con atascos móviles la ventaja es pequeña (alrededor de un minuto), y un algoritmo genético que replanifica en cada parada obtiene resultados similares.
- Tiene días malos: con 5 tiffins es más lenta que el algoritmo genético en el 45 % de los días, con diferencias de hasta 25 minutos en un caso.
- No modela personas: el dabbawala puede cargar cualquier número de tiffins, nunca se cansa y solo cuenta una hora de almuerzo.
- Licencia MIT: permite uso comercial y modificación, pero el autor desaconseja explícitamente su uso en entregas reales, mapas reales o para juzgar el trabajo de personas reales.
- Riesgo de alucinación no aplica (no es un modelo generativo de texto), pero sí existe riesgo de sobreajuste al simulador y de extrapolación incorrecta fuera de las condiciones de entrenamiento.

## Enlaces

- Hugging Face: https://huggingface.co/ai-journey-india/dabbawala-dqn
- Demo (Space): https://huggingface.co/spaces/ai-journey-india/dabbawala-dqn
- Repositorio del proyecto (carpeta 08-dabbawala-dqn): https://github.com/bhaveshvinodpatil20/ai-journey/tree/main/08-dabbawala-dqn
- Entorno de simulación: https://github.com/bhaveshvinodpatil20/ai-journey/blob/main/08-dabbawala-dqn/src/env.py
- Notebook de evaluación: https://github.com/bhaveshvinodpatil20/ai-journey/blob/main/08-dabbawala-dqn/notebooks/03_evaluation.ipynb
- Perfil del autor Raj Patil: https://github.com/rajpatil1390
- Perfil del autor Bhavesh Patil: https://github.com/bhaveshvinodpatil20
