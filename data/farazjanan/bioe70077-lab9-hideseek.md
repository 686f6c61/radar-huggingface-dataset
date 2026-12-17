# farazjanan/bioe70077-lab9-hideseek

## Resumen

`farazjanan/bioe70077-lab9-hideseek` es un modelo de aprendizaje por refuerzo multiagente entrenado con PPO en PyTorch para un entorno 2D propio de tipo "hide and seek". Lo desarrolla Faraz Janan (Imperial College London) como parte de la practica final BIOE70077 Lab 9. No es un modelo de lenguaje: es una politica neuronal para controlar dos equipos (dos hiders y dos seekers) en un patio 2D con cajas, una rampa y una habitacion con puerta.

El entrenamiento se hizo con codigo propio de PPO multiagente (sin librerias de RL externas), una red por equipo y un critico centralizado que observa el estado completo. La red oculta tiene 128 unidades con activacion tanh. Se ejecutaron 5.645 iteraciones, 5.780.480 episodios y 13,5 horas de computo en una NVIDIA Quadro RTX 6000 de 24 GB, con un unico run y sin comparacion de semillas.

Su relevancia es academica y reproducible: sirve como ejemplo pequeno y verificable de entrenamiento multiagente con PPO, con logs y metricas incluidos. El propio autor advierte que el resultado es limitado: solo emerge la primera fase esperada (correr y perseguir), sin bloqueo de puerta ni uso de la rampa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal de politica (MLP, capa oculta de 128 unidades, activacion tanh) con critico centralizado; PPO multiagente |
| Parametros totales | No disponible (peso del checkpoint: 338 KB) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (no es modelo de lenguaje); horizonte de episodio de 120 pasos |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No aplica (no es modelo de lenguaje) |
| Licencia | Codigo: MIT; pesos del modelo: CC BY 4.0 |
| Formato de pesos | PyTorch (`model/hideseek_ppo.pt`, 338 KB) |

## Arquitectura y entrenamiento

El modelo implementa una politica de aprendizaje por refuerzo multiagente con PPO escrito en PyTorch. El entorno (`code/hs_env.py`) es un patio 2D por lotes con 2 hiders, 2 seekers, 3 cajas, una rampa y una habitacion con puerta; cada episodio dura 120 pasos y los seekers permanecen congelados durante los primeros 40. Cada equipo tiene su propia red y comparte un critico centralizado que ve el estado completo. La red oculta es de 128 unidades con tanh.

Hiperparametros registrados: `envs_in_parallel=1024`, `epochs=4`, `minibatches=4`, `gamma=0.99`, `gae_lambda=0.95`, `clip=0.2`, `learning_rate=0.0003`, `entropy_coef=0.01`, `value_coef=0.5`, `grad_clip=0.5`, con semilla fija (0 para inicializacion de red, 1 para el entorno). El entrenamiento se ejecuto en tres trabajos PBS consecutivos de 4 h 30 min (13,5 h totales) sobre una NVIDIA Quadro RTX 6000 de 24 GB, 4 nucleos de CPU y 16 GB de memoria host (nodo cx3-8-12). Software: Python 3.11.18, torch 2.7.1+cu126, numpy 1.24.4. Totales: 5.645 iteraciones, 5.780.480 episodios, 1 run sin comparacion de semillas. No se empleo libreria de RL externa.

## Capacidades

- Control de politicas multiagente en un entorno 2D propio (dos hiders y dos seekers).
- Aprendizaje por refuerzo con PPO y critico centralizado.
- Ejecucion de un episodio de 120 pasos con el checkpoint entrenado mediante `python load_and_run.py 1`.
- Reproduccion del entrenamiento con codigo y datos incluidos en el repositorio.
- No dispone de generacion de texto, codigo, matematicas, vision, audio, tool calling, agentes conversacionales ni capacidades multilingues.

## Casos de uso

- Docencia e investigacion en RL multiagente: el repositorio permite reproducir un entrenamiento PPO multiagente completo con logs y metricas, util como material de laboratorio.
- Experimentos de comparacion de semillas: sirve como linea base de un unico run para medir la varianza entre semillas en entornos de hide-and-seek.
- Estudio de emergencia de comportamientos: el autor documenta que solo aparece la fase de correr y perseguir, lo que permite analizar por que no emergen bloqueo de puerta ni uso de rampa a esta escala.
- Prototipado de entornos 2D por lotes: el entorno `hs_env.py` (13 KB) puede reutilizarse como plantilla para disenar entornos propios con recompensa y observaciones personalizadas.
- Validacion de infraestructura de entrenamiento: los trabajos PBS y los logs de `experiment_cards.json` documentan la ejecucion en cluster, util para replicar pipelines de entrenamiento.
- Analisis de politicas aprendidas: el script `load_and_run.py` y `data/film_numbers.json` permiten inspeccionar metricas concretas del checkpoint final (por ejemplo, hiders vistos 0,75 del tiempo tras la liberacion y seekers que atraviesan la puerta 2,00).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor incluye metricas del unico run en `data/film_numbers.json` y `data/metrics.jsonl`, con el resultado esperado del checkpoint final en un episodio de 120 pasos: hiders vistos 0,75 del tiempo tras la liberacion, seekers que atraviesan la puerta 2,00, rampa cruzada 0 y rampa bloqueada por hiders 0. No hay comparacion con otros modelos ni con varias semillas.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el checkpoint pesa 338 KB, por lo que la inferencia cabe en cualquier GPU o incluso en CPU.
- GPU recomendadas: no aplica para inferencia; para entrenamiento se uso una NVIDIA Quadro RTX 6000 de 24 GB.
- Cabe en GPU de consumo: si, con margen amplio, dado el tamano del modelo.
- Opciones de despliegue: ejecucion directa con PyTorch (`load_and_run.py`); no se documentan vLLM, llama.cpp, Ollama ni TGI, al no ser un modelo de lenguaje.
- Latencia y throughput: no disponibles; el entrenamiento completo tardo 13,5 h en el hardware citado.

## Comparativa con modelos similares

No disponible. No se han proporcionado modelos comparables en la informacion. Como referencia cualitativa, el propio autor senala que este run es de menor escala que el trabajo publicado de hide-and-seek y que no reproduce sus fases emergentes.

## Limitaciones y advertencias

- Un unico run sin segunda semilla: no se puede estimar la varianza del resultado.
- Escala reducida frente al trabajo publicado de hide-and-seek: no emergen el bloqueo de puerta, el uso de rampa ni el bloqueo de rampa.
- La politica final no debe interpretarse como un comportamiento de ocultacion sofisticado; las metricas de `data/film_numbers.json` son la referencia.
- No es un modelo de lenguaje: no tiene capacidades de generacion de texto, codigo, vision ni multilingues.
- Licencia: el codigo es MIT y los pesos son CC BY 4.0; se debe acreditar a Faraz Janan, Imperial College London.
- El repositorio ocupa 0,6 GB, en su mayor parte por `data/metrics.jsonl` (2,27 MB) y otros ficheros de datos; el checkpoint en si es pequeno.
- El autor indica que la pelicula del modulo es ahora "Hide and Seek: Tournament of Ages", con codigo y modelos en la carpeta `tournament`; la descripcion de esta ficha corresponde a la version anterior.

## Enlaces

- Hugging Face: https://huggingface.co/farazjanan/bioe70077-lab9-hideseek
- Repositorio del curso y tarjetas de experimento: no disponible como URL en la informacion proporcionada
- Paper o blog del autor: no disponible en la informacion proporcionada
