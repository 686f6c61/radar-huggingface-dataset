# farazjanan/bioe70077-lab9-rushhour

## Resumen

Rush Hour at South Kensington es un modelo de aprendizaje por refuerzo (reinforcement learning) desarrollado por el Dr. Faraz Janan en el Imperial College London, en el marco del laboratorio BIOE70077 (Lab 9). No es un modelo de lenguaje: es una política de control entrenada con PPO (Proximal Policy Optimization) implementada en JAX que gobierna a 40 peatones simulados que cruzan un corredor en direcciones opuestas. El objetivo del experimento es observar si surgen carriles (lanes) de forma espontánea sin que se imponga ninguna regla de circulación.

Cada peatón percibe 24 rayos de distancia (separados entre peatones que van en su misma dirección y peatones que vienen de frente), su distancia a cada pared, su propia velocidad y su posición a lo largo del corredor. La red neuronal es compartida por todos los peatones, con parámetros que suman apenas 192 KB en formato `.npz`. El entorno se simula con pasos de 0,25 segundos y la mitad de los peatones camina en cada sentido.

El resultado es honesto pero limitado: la política final alcanza una puntuación de orden de carril (lane-order score) de 0,74 sobre 16 multitudes de prueba, por debajo del umbral de 0,80 que el autor usa para considerar que los carriles se han formado. Se trata, por tanto, de una pieza docente y reproducible, no de un sistema listo para producción ni de un modelo de peatones realistas.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Red neuronal feed-forward compartida, entrenada con PPO en JAX/Flax/Optax |
| Parámetros totales | No disponible (pesos de 192 KB en `.npz`; el número exacto de parámetros no se declara) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (no es un modelo de lenguaje; observación de 24 rayos más distancia a paredes, velocidad y progreso) |
| Tipos de cuantización | No disponible (pesos en `.npz` de precisión nativa) |
| Idiomas soportados | No disponible (no procesa lenguaje) |
| Licencia | Código: MIT; pesos del modelo: CC BY 4.0 |
| Formato de pesos | `.npz` (NumPy), dos ficheros: `rushhour_ppo_final.npz` y `rushhour_untrained.npz` |

## Arquitectura y entrenamiento

La arquitectura es una red neuronal pequeña compartida por los 40 peatones, implementada con Flax y entrenada con PPO escrito en JAX/optax. El entorno (`crowd.py`) simula un corredor bidimensional con 40 peatones, paso temporal de 0,25 s y mitad de la multitud en cada sentido. La observación de cada peatón combina 24 rayos de distancia (desglosados por dirección del tráfico), distancia a cada pared, velocidad propia y progreso a lo largo del corredor. No se proporciona ninguna regla de carril: el comportamiento de carril, si emerge, lo hace por optimización.

Los hiperparámetros declarados son: 64 multitudes en paralelo, 128 pasos por actualización, 4000 actualizaciones, 4 épocas, 8 minibatches, gamma 0,98, GAE lambda 0,95, clip 0,2, learning rate 0,0003, coeficiente de entropía 0,003, coeficiente de valor 0,5 y grad clip 0,5. El entrenamiento se ejecutó el 4 de diciembre de 2026 en una NVIDIA Quadro RTX 6000 (24 GB) con 4 núcleos de CPU y 24 GB de RAM, con un tiempo de bucle de 19,8 minutos (20 min 25 s de walltime PBS). Se realizaron cuatro ejecuciones: A y B (4000 actualizaciones, 20 min) y C y D (unas 9000 actualizaciones, 100 min, jobs 103924 y 103925). En total se acumularon 32.768.000 pasos de multitud y 1.310.720.000 pasos de peatón. La ejecución mostrada es la A, elegida por tener la mayor puntuación de orden de carril sobre 16 multitudes de prueba (A 0,737; D 0,729; B 0,622; C 0,468). Software: Python 3.11.18, JAX 0.9.2, optax 0.2.9, flax 0.12.6, numpy 2.4.6.

## Capacidades

- Control de políticas multiagente: una única red compartida gobierna a 40 agentes simultáneamente en un entorno simulado.
- Navegación reactiva basada en sensores: usa 24 rayos de distancia más información de paredes, velocidad y progreso para decidir el movimiento.
- Aprendizaje de comportamiento colectivo: la política final produce cruces (376 cruces en 3 minutos en la comprobación del repositorio) y una ordenación parcial de carriles sin regla explícita.
- Evaluación reproducible: incluye script `load_and_run.py` con modos `final` y `untrained` para comparar política entrenada frente a no entrenada.
- No soporta tool calling, function calling, agentes multi-step, capacidades multilingües, visión, audio ni modo de razonamiento. No es un modelo de lenguaje.

## Casos de uso

- Docencia en aprendizaje por refuerzo: el repositorio sirve como ejemplo completo y reproducible de un pipeline PPO en JAX, desde el entorno hasta la evaluación, con logs y tarjetas de experimento que citan la fuente de cada dato.
- Estudio de comportamiento colectivo emergente: permite analizar si surgen carriles espontáneos en una multitud bidireccional y comparar la puntuación de orden de carril entre políticas entrenadas y no entrenadas.
- Reproducción de experimentos: los ficheros `train_log.json`, `film_eval.json` y `experiment_cards.json` permiten replicar y auditar las ejecuciones A, B, C y D con sus hiperparámetros y tiempos.
- Comparación de algoritmos de RL: la implementación en JAX/optax es un punto de partida para sustituir PPO por otros algoritmos y medir el efecto sobre la formación de carriles.
- Simulación de multitudes en entornos controlados: útil como banco de pruebas para estudiar dinámicas de flujo peatonal en un corredor 2D, siempre con la advertencia de que no modela peatones reales.
- Material de evaluación para cursos: el script `load_and_run.py` permite a estudiantes comprobar en tres pasos el resultado de una política entrenada frente a una no entrenada y discutir las limitaciones del resultado.

## Benchmarks y rendimiento

Los datos disponibles son métricas del propio entorno, no benchmarks estándar de ML:

| Métrica | Política final (run A) | Política no entrenada |
|---|---|---|
| Puntuación de orden de carril (media 16 multitudes) | 0,74 | 0,57 |
| Cruces en 3 minutos (media 16 multitudes) | 374,5 | No disponible |
| Cruces en 3 minutos (una multitud, comprobación del repo) | 376 | 0 |
| Eventos de colisión (una multitud) | 132 | No disponible |
| Puntuación de orden de carril (una multitud) | 0,74 | 0,62 |

Comparativa entre ejecuciones (puntuación de orden de carril sobre 16 multitudes): A 0,737; D 0,729; B 0,622; C 0,468. El umbral para considerar que se han formado carriles es 0,80, y ninguna ejecución lo alcanza. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) porque el modelo no es de lenguaje.

## Requisitos de hardware

- VRAM estimada para inferencia: mínima; los pesos ocupan 192 KB por fichero `.npz`, por lo que cabe en cualquier GPU con unos pocos cientos de MB libres, e incluso en CPU.
- GPU recomendadas: no requiere GPU dedicada; el entrenamiento se realizó en una NVIDIA Quadro RTX 6000 (24 GB). Para reproducir el entrenamiento completo conviene una GPU con al menos 8-16 GB y 4 núcleos de CPU.
- Cabe en GPU de consumo: sí, en cualquier GPU consumer moderna (RTX 3060, RTX 4060, etc.) e incluso en CPU para inferencia.
- Opciones de despliegue: ejecución directa con Python 3.11 y `pip install -r requirements.txt`; no se contemplan vLLM, llama.cpp, Ollama ni TGI porque no es un modelo de lenguaje.
- Latencia y throughput: no disponibles de forma desagregada; el entrenamiento de 4000 actualizaciones tardó 19,8 minutos en la Quadro RTX 6000.

## Comparativa con modelos similares

No disponible. No se han identificado en la información proporcionada modelos comparables de la misma categoría (políticas PPO para simulación de multitudes en JAX). Las alternativas habituales serían entornos de simulación de peatones como JuPedSim o frameworks de RL multiagente, pero no se dispone de datos de rendimiento comparables en esta ficha.

## Limitaciones y advertencias

- Los carriles no se forman completamente: la puntuación de 0,74 queda por debajo del umbral de 0,80 que el propio autor usa para contar carriles. Cuatro ejecuciones (dos de ellas de 100 minutos con observaciones extra) no mejoraron el resultado.
- Es un corredor bidimensional de juguete, no un modelo de peatones reales; no debe usarse para planificación urbana, seguridad peatonal ni simulaciones de evacuación.
- El repositorio está en estado de publicación parcial: según la model card, los pesos, el código de entrenamiento y los ficheros de datos grandes se añaden en una segunda fase de subida; hasta que aparezcan en la lista de ficheros, los tres pasos de carga y ejecución no funcionan.
- La memoria exacta de GPU se toma de la documentación de CX3, no de `nvidia-smi`, según admite el autor.
- No hay datos de sesgos, alucinación ni multilingüismo porque no es un modelo de lenguaje; esas categorías no aplican.
- Licencia: el código es MIT, pero los pesos del modelo son CC BY 4.0, lo que exige atribución a Dr. Faraz Janan, Imperial College London, en cualquier uso o redistribución.
- Solo se muestra la ejecución A, seleccionada por tener la mejor puntuación entre las cuatro; esto puede introducir un sesgo de selección al presentar resultados.

## Enlaces

- Hugging Face: https://huggingface.co/farazjanan/bioe70077-lab9-rushhour
- Repositorio del curso (mencionado en la model card, con `experiment_cards.json`): no disponible como URL directa en la información proporcionada
- Model card original: incluida en la página de Hugging Face arriba enlazada
