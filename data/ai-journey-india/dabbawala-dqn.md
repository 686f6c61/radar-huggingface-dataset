# ai-journey-india/dabbawala-dqn

## Resumen

Dabbawala DQN es un agente de aprendizaje por refuerzo profundo desarrollado por Raj y Bhavesh Patil dentro del proyecto educativo ai-journey. Resuelve un problema de enrutamiento secuencial en un simulador de una ciudad ficticia de Mumbai de 12 x 12 celdas: decidir a qué tiffin (fiambrera) debe atender un dabbawala a continuación, en presencia de atascos móviles y una probabilidad de resbalón (monzón) de entre 0 y 0,35.

El modelo es deliberadamente diminuto: 50.689 parámetros repartidos en dos MLPs que comparten pesos entre todos los tiffins. La primera red codifica cada tiffin en un vector de 96 números; la segunda recibe esos vectores junto con la media y el máximo globales y devuelve un valor por tiffin (recompensa esperada del resto del día dividida entre 20).

Su relevancia es fundamentalmente didáctica: sirve para estudiar DQN y Double DQN frente a una heurística (regla del stop más cercano) y un algoritmo genético, con un entrenamiento reproducible de unos 7 minutos en una RTX 3050 Ti. No es un sistema de enrutamiento real ni un modelo de lenguaje.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Doble MLP con pesos compartidos entre tiffins (estimador de valores Q, enfoque DQN) |
| Parametros totales | 50.689 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no es un modelo de lenguaje; estado de 89 numeros por dia) |
| Tipos de cuantizacion | no disponible (los pesos son FP32 en safetensors y ONNX) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (204 kB), ONNX (210 kB) |

## Arquitectura y entrenamiento

La arquitectura consta de dos perceptrones multicapa pequeños compartidos por todos los tiffins. La entrada (`seen`) tiene 89 números por día: 17 sobre el día (posición del dabbawala, reloj, lluvia, tiffins restantes y posición/dirección de tres atascos) más 9 por cada uno de los 8 tiffins. La primera red proyecta cada tiffin a 96 dimensiones; la segunda combina esas representaciones con la media y el máximo sobre todos los tiffins y emite 8 valores Q escalados (recompensa del resto del día dividida entre 20).

El entrenamiento es Q-learning profundo con replay buffer de 400.000 decisiones, red objetivo renovada cada 200 pasos y pérdida de Huber. Épsilon decae de 1 a 0,05 en la primera mitad. Optimizador Adam con tasa de aprendizaje de 1e-3 a 5e-5, lotes de 1.024 y 630.000 decisiones en total, sin descuento temporal. Se entrenaron DQN y Double DQN con tres semillas cada uno y se publicó la semilla con mejor recompensa en 540 días de validación. No se usó dataset: el agente jugó 57.600 días en el simulador del repositorio (licencia MIT), con entre 3 y 8 tiffins, probabilidad de resbalón entre 0 y 0,35 y direcciones y atascos nuevos cada día. Tiempo de entrenamiento: unos 7 minutos en una RTX 3050 Ti de portátil.

## Capacidades

- Toma de decisiones secuencial en un entorno tipo Gymnasium: selección del siguiente tiffin a entregar.
- Aprendizaje por refuerzo tabular no; el agente generaliza sobre estados mediante MLPs.
- Exportación a ONNX para inferencia en navegador (0,3 ms por decisión) y en CPU (0,6 ms en un hilo).
- Comparación reproducible frente a dos baselines: regla del stop más cercano y algoritmo genético.
- No soporta tool calling, ni generación de texto, ni visión, ni audio, ni multilingüismo: no es un modelo de lenguaje.
- Estado y acción acotados al simulador: 12 x 12 celdas, tres puentes, máximo 8 tiffins, monzón hasta 0,35.

## Casos de uso

- Docencia de Q-learning y DQN: el repositorio incluye cuadernos de evaluación y el código del entorno, útil para cursos o talleres sobre refuerzo con un entrenamiento de minutos en GPU consumer.
- Estudio comparativo DQN frente a Double DQN: los ficheros `dqn_seed_*.safetensors` y `double_dqn_seed_*.safetensors` permiten reproducir las seis redes del experimento y analizar estabilidad frente a semillas.
- Experimentos sobre sobreajuste al dominio: al no haber visto días sin atascos, sirve para ilustrar cómo una política aprende las dinámicas del entorno de entrenamiento y falla fuera de ellas.
- Pruebas de despliegue ONNX en navegador: la demo de Hugging Face Spaces ejecuta el modelo a 0,3 ms por decisión, un caso práctico para validar pipelines de inferencia web.
- Base para variantes de RL: es un punto de partida pequeño (50.689 parámetros) para probar mejoras como recompensas densas, mayor horizonte o acciones con carga limitada.
- Análisis de robustez estocástica: con probabilidad de resbalón configurable (0 a 0,35) se pueden medir curvas de rendimiento bajo incertidumbre creciente.
- Evaluación de baselines heurísticos: cuantificar cuándo una regla simple (stop más cercano) o un algoritmo genético superan a una política aprendida, útil en proyectos de logística simulada.

## Benchmarks y rendimiento

Evaluación sobre 500 días de test por configuración, idénticos para todos los agentes. Se muestra el resultado de la red publicada y, entre paréntesis, media ± desviación estándar de las tres semillas de DQN. Las columnas de regla y algoritmo genético muestran tiempo medio de entrega en minutos.

| Tiffins | Monzon p | Entrega media (min) | A tiempo (%) | Regla stop cercano (min) | Algoritmo genetico (min) |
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

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible, ya que el modelo no es de lenguaje.

## Requisitos de hardware

- VRAM estimada: inferior a 50 MB; los pesos pesan 204 kB en safetensors y 210 kB en ONNX.
- GPU recomendada: ninguna obligatoria. Entrenamiento completo en una RTX 3050 Ti de portátil en unos 7 minutos con otras dos redes entrenándose en paralelo.
- Cabe en cualquier GPU consumer y también en CPU. Inferencia de una decisión: 0,6 ms en un hilo de CPU de portátil y 0,3 ms en navegador.
- Opciones de despliegue: PyTorch (código `src.dqn.Agent`), ONNX Runtime y Hugging Face Spaces para la demo.
- Throughput: no se documenta una cifra agregada; con 0,6 ms por decisión en CPU equivale, en el mejor caso, a unas 1.600 decisiones por segundo por hilo.
- vLLM, llama.cpp, Ollama o TGI no son aplicables: no es un modelo de lenguaje.

## Comparativa con modelos similares

| Aspecto | Dabbawala DQN | Regla del stop más cercano | Algoritmo genético |
|---|---|---|---|
| Tipo | Red neuronal DQN (RL) | Heurística determinista | Búsqueda evolutiva |
| Parámetros | 50.689 | 0 | 0 |
| Entrega media (8 tiffins, p=0,3) | 58,4 min | 59,7 min | 59,0 min |
| A tiempo (8 tiffins, p=0,3) | 57,2 % | no disponible | no disponible |
| Licencia | MIT | MIT (código del repo) | MIT (código del repo) |
| Disponibilidad | Hugging Face (safetensors, ONNX) | Repositorio | Repositorio |
| Coste computacional | 0,3-0,6 ms por decisión | coste despreciable | mayor coste de planificación |

Frente a baselines de la misma tarea, la red gana a la regla del stop más cercano en todas las filas evaluadas, por márgenes de 0,9 a 1,7 minutos. Frente al algoritmo genético, gana entre 0,4 y 1,0 minutos cuando hay atascos móviles, pero pierde (1,3 a 4,9 minutos) cuando el tráfico es predecible o estático. No hay otros modelos comparables publicados en la información disponible.

## Limitaciones y advertencias

- Es un simulador, no un sistema real de enrutamiento: solo conoce la rejilla de 12 x 12 celdas con tres puentes y un máximo de 8 tiffins.
- Peor que planificar con tráfico predecible: sin atascos o con atascos estáticos, el algoritmo genético es 1,3 a 4,9 minutos más rápido; la red nunca vio esos días en entrenamiento.
- Con atascos móviles la ventaja es pequeña (en torno a un minuto) y un algoritmo genético que replanifica en cada parada obtiene resultados equivalentes.
- Tiene días malos: con 5 tiffins es más lenta que el algoritmo genético en el 45 % de los días, en un caso por 25 minutos.
- Modelo del dabbawala irreal: carga ilimitada de tiffins, sin fatiga y con un único horario de entrega de 60 minutos.
- Sesgo de dominio: los comportamientos aprendidos están atados a la distribución de entrenamiento (monzón hasta 0,35, nuevos atascos cada día).
- No es un modelo de lenguaje: no tiene capacidades lingüísticas, de razonamiento simbólico ni de generación de código, y no se le debe evaluar en esa categoría.
- Licencia MIT: permite uso comercial sin restricciones, pero el código y el entorno proceden del repositorio del autor y conviene citar la autoría y el simulador.
- En producción, no usar para entregas reales, mapas reales ni para inferir el comportamiento de repartidores humanos.

## Enlaces

- [Modelo en Hugging Face](https://huggingface.co/ai-journey-india/dabbawala-dqn)
- [Demo en Hugging Face Spaces](https://huggingface.co/spaces/ai-journey-india/dabbawala-dqn)
- [Repositorio ai-journey (carpeta 08-dabbawala-dqn)](https://github.com/bhaveshvinodpatil20/ai-journey/tree/main/08-dabbawala-dqn)
- [Entorno del simulador](https://github.com/bhaveshvinodpatil20/ai-journey/blob/main/08-dabbawala-dqn/src/env.py)
- [Cuaderno de evaluación](https://github.com/bhaveshvinodpatil20/ai-journey/blob/main/08-dabbawala-dqn/notebooks/03_evaluation.ipynb)
