# farazjanan/bioe70077-lab9-rushhour

## Resumen

`farazjanan/bioe70077-lab9-rushhour` es un modelo de aprendizaje por refuerzo (RL) entrenado para simular el cruce de 40 peatones en un corredor bidireccional, bajo el contexto del laboratorio BIOE70077 de Imperial College London. El autor es Faraz Janan, y el artefacto combina código de simulación y entrenamiento en JAX con dos ficheros de pesos: una política final entrenada con PPO y una política sin entrenar.

El modelo resuelve un problema de control multiagente con política compartida: los 40 peatones usan la misma red neuronal y perciben su entorno mediante 24 rayos de distancia (separados por sentido de marcha), distancias a las paredes, velocidad propia y posición longitudinal en el corredor. No se impone ninguna regla de carril; el objetivo es observar si emerge un comportamiento ordenado (formación de carriles) a partir del entrenamiento.

Es relevante como ejemplo docente y reproducible de RL en JAX con PPO, con registro detallado de hiperparámetros, tiempos de entrenamiento y métricas de evaluación. No es un modelo de lenguaje ni un modelo fundacional: es una política de control para un entorno simulado 2D, con un tamaño de pesos de 192 KB por fichero `.npz`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal de política y valor compartida (MLP, detalles de capas no disponibles) entrenada con PPO en JAX/Flax |
| Parametros totales | No disponible (pesos en `rushhour_ppo_final.npz` de 192 KB) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (no es un modelo de lenguaje) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible (no es un modelo de lenguaje) |
| Licencia | CC BY 4.0 para los pesos (`LICENSE-MODELS.txt`); MIT para el código (`LICENSE`) |
| Formato de pesos | `.npz` (NumPy/JAX) |

## Arquitectura y entrenamiento

La política se entrena con PPO implementado en JAX/optax, con una única red compartida por los 40 peatones del corredor. El entorno es una simulación propia de multitudes en JAX (`crowd.py`): 40 peatones, mitad en cada sentido, con pasos de 0,25 s. La observación de cada peatón incluye 24 rayos de distancia (separados para peatones en su mismo sentido y en sentido contrario), distancia a cada pared, velocidad propia y distancia recorrida en el corredor. La configuración usada en la ejecución A es: 64 multitudes en paralelo, 128 pasos por actualización, 4.000 actualizaciones, 4 épocas, 8 minibatches, gamma 0,98, GAE lambda 0,95, clip 0,2, learning rate 0,0003, entropy coef 0,003, value coef 0,5 y grad clip 0,5.

El entrenamiento se realizó el 4 de diciembre de 2026 en una NVIDIA Quadro RTX 6000 de 24 GB con 4 núcleos de CPU y 24 GB de memoria host. La ejecución A duró 19,8 minutos de bucle de entrenamiento (20 min 25 s de walltime PBS) y acumuló 4.000 actualizaciones, 32.768.000 pasos de multitud y 1.310.720.000 pasos de peatón. Se realizaron cuatro ejecuciones: A y B con 4.000 actualizaciones (20 min) y C y D con unas 9.000 actualizaciones (100 min cada una, con observaciones adicionales). La ejecución mostrada es la A, elegida por obtener la mayor puntuación de orden de carril en 16 multitudes de test (A 0,737; D 0,729; B 0,622; C 0,468). El software utilizado fue Python 3.11.18, JAX 0.9.2, optax 0.2.9, Flax 0.12.6 y NumPy 2.4.6.

## Capacidades

- Control de multitudes en simulación 2D: gestión de 40 peatones en un corredor bidireccional con política compartida.
- Percepción basada en rayos de distancia: 24 rayos diferenciados por sentido de marcha, más distancias a paredes, velocidad y posición longitudinal.
- Aprendizaje de comportamiento colectivo sin reglas explícitas de carril: la política debe descubrir por sí sola cómo evitar colisiones y avanzar.
- Evaluación reproducible: scripts `evaluate.py` y `load_and_run.py` para ejecutar la política entrenada o la no entrenada sobre multitudes de test.
- No dispone de generación de texto, razonamiento simbólico, código, visión, tool calling ni capacidades multilingües.

## Casos de uso

- Docencia de aprendizaje por refuerzo: el repositorio sirve como ejemplo completo y reproducible de PPO en JAX, con hiperparámetros, logs y métricas de evaluación incluidos, adecuado para prácticas de laboratorio universitario.
- Estudio de comportamiento emergente en sistemas multiagente: permite analizar si una política compartida sin reglas de carril desarrolla orden espacial, midiendo la puntuación de orden de carril en multitudes de test.
- Comparación de configuraciones de entrenamiento: los ficheros de log (`train_log.json`, 1,10 MB) y las cuatro ejecuciones A-D permiten comparar el efecto de más actualizaciones y observaciones adicionales sobre la métrica final.
- Prototipado de simulaciones de multitudes en JAX: el entorno `crowd.py` puede reutilizarse como base para experimentos de simulación peatonal o de agentes en corredores.
- Evaluación de políticas de control en entornos con colisiones: la métrica de eventos de colisión (132 en la ejecución de comprobación) permite estudiar el equilibrio entre avance y seguridad.
- Reproducción de resultados de investigación docente: el script `load_and_run.py final` reproduce en tres pasos el resultado publicado (puntuación 0,74, 376 cruces en 3 minutos con 40 peatones), útil para verificación independiente.

## Benchmarks y rendimiento

Los datos de rendimiento publicados en la model card se resumen a continuación. Las cifras de la película promedian 16 multitudes de test; las de la comprobación del repositorio provienen de una sola multitud.

| Metrica | Politica final | Politica sin entrenar |
|---|---|---|
| Puntuacion de orden de carril (media 16 multitudes) | 0,74 | 0,57 |
| Cruces en 3 minutos (40 peatones, media 16 multitudes) | 374,5 | No disponible |
| Puntuacion de orden de carril (comprobacion, 1 multitud) | 0,74 | 0,62 |
| Cruces en 3 minutos (comprobacion, 1 multitud) | 376 | 0 |
| Eventos de colision (comprobacion, 1 multitud) | 132 | No disponible |

Puntuaciones de orden de carril por ejecución en 16 multitudes de test: A 0,737; D 0,729; B 0,622; C 0,468. El umbral para considerar que se han formado carriles es 0,80, por lo que ninguna ejecución lo alcanza.

## Requisitos de hardware

- Inferencia: el fichero de pesos ocupa 192 KB, por lo que la política cabe en CPU sin dificultad; no se ha publicado una estimación de VRAM para inferencia.
- Entrenamiento: se realizó en una NVIDIA Quadro RTX 6000 de 24 GB con 4 núcleos de CPU y 24 GB de memoria host. La memoria exacta de GPU se tomó de la documentación de CX3, no de `nvidia-smi`, según indica la propia model card.
- GPU consumer: no se han publicado pruebas en GPU consumer; por el tamaño de la red (192 KB de pesos) es previsible que quepa en cualquier GPU consumer, aunque este dato no está verificado en la información disponible.
- Despliegue: el repositorio proporciona `load_and_run.py` y `requirements.txt` para ejecución local con Python 3.11 y JAX; no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles. El entrenamiento de 4.000 actualizaciones (32.768.000 pasos de multitud) tardó 19,8 minutos en el hardware citado.

## Comparativa con modelos similares

No se han proporcionado modelos comparables en la información disponible. Se trata de una política de RL para una simulación docente concreta (BIOE70077 Lab 9), no de un modelo fundacional con alternativas directas publicadas en la misma ficha.

## Limitaciones y advertencias

- Los carriles no se formaron completamente: la puntuación de 0,74 está por debajo del umbral de 0,80 usado para contar carriles, y la propia model card lo etiqueta como formación parcial.
- Cuatro ejecuciones no lograron superar el umbral; dos ejecuciones adicionales de 100 minutos con observaciones extra tampoco mejoraron el resultado.
- Es un corredor 2D de juguete, no un modelo de peatones reales; no debe extrapolarse a simulación peatonal realista ni a robótica sin validación adicional.
- La memoria exacta de GPU durante el entrenamiento no se verificó con `nvidia-smi`, sino que se tomó de la documentación del clúster.
- El repositorio tiene 0 descargas y 0 likes en Hugging Face en el momento de la consulta, por lo que no hay evidencia de uso comunitario ni de replicaciones independientes.
- Licencia: los pesos son CC BY 4.0 (requiere atribución a Faraz Janan, Imperial College London) y el código es MIT; el uso comercial está permitido con atribución, pero el alcance práctico es limitado al ser un artefacto docente.
- No es un modelo de lenguaje: no tiene capacidades de texto, idiomas, tool calling ni agentes; cualquier uso fuera de la simulación de multitudes requiere reentrenamiento.

## Enlaces

- Hugging Face: https://huggingface.co/farazjanan/bioe70077-lab9-rushhour
- No se han encontrado otros enlaces (papers, blogs, repositorios o demos) en la información disponible.
