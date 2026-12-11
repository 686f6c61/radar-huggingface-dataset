# IliaLarchenko/BEHAVIOR2026VLA

## Resumen

BEHAVIOR2026VLA es un checkpoint de politica vision-lenguaje-accion (VLA) desarrollado por Ilia Larchenko y el equipo Robot Learning Collective para el 2026 BEHAVIOR Challenge, una competicion de robotica de manipulacion domestica organizada en torno al simulador OmniGibson y el robot Galaxea R1Pro. El modelo resuelve una unica politica compartida para las 100 tareas domesticas del desafio, desde limpiar superficies hasta manipular objetos en entornos de cocina y bano, sin necesidad de un modelo distinto por tarea.

Tecnicamente es una adaptacion de Pi0.5 (Physical Intelligence) con un backbone PaliGemma de vision-lenguaje y un experto de accion entrenado con flow matching, sumando 2,9 mil millones de parametros. La particularidad del diseno es que no usa prompts de texto: la tarea y la etapa semantica se inyectan como embeddings aprendidos (100 tareas y 413 etapas), lo que simplifica el despliegue y elimina la variabilidad de instrucciones en lenguaje natural.

Es relevante ahora porque demuestra que una sola politica puede cubrir un espectro amplio de tareas heterogeneas con un q-score de 0,392 en evaluacion local, y porque publica pesos, codigo y un informe tecnico completo bajo licencia Apache 2.0, algo poco habitual en el ambito de los modelos VLA de robotica.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VLA basada en Pi0.5: PaliGemma (vision-lenguaje) + experto de accion con flow matching |
| Parametros totales | 2,9 mil millones |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (condicionamiento por embeddings de tarea y etapa, sin prompts de texto) |
| Licencia | Apache 2.0 |
| Formato de pesos | Orbax (checkpoint EMA, 10,7 GB); tokenizador FAST en `assets/` |
| Entradas | 3 camaras RGB 224x224 (cabeza y dos munecas), estado del robot, tarea, etapa actual |
| Salidas | chunks de accion de 30 pasos sobre 21 grados de libertad (base 3, tronco 2, dos brazos 7 cada uno, dos pinzas 1 cada una) |
| Condicionamiento | embeddings aprendidos para 100 tareas y 413 etapas semanticas (2-9 por tarea) |
| Dataset de entrenamiento | behavior-1k/2026-challenge-demos (20.000 demostraciones) |
| Tamano del repo | 10,8 GB |

## Arquitectura y entrenamiento

El modelo sigue el esquema de Pi0.5: un modelo vision-lenguaje PaliGemma procesa las tres vistas de camara y el estado del robot, y un experto de accion mas pequeno genera los chunks de accion mediante flow matching. La condicion de tarea no se pasa como texto, sino como embeddings aprendidos de tarea (100) y de etapa semantica (413), lo que estructura la politica en fases intermedias y reduce la ambiguedad de instrucciones. La salida son 30 pasos de accion sobre 21 grados de libertad del Galaxea R1Pro.

El entrenamiento se realizo durante 200.000 pasos sobre las 20.000 demostraciones del dataset del desafio 2026, partiendo de un checkpoint convertido de la solucion de 2025 (warm start). Se uso el optimizador AdamW con EMA de 0,995, 10 muestras de flujo con reduccion de varianza por observacion y perdidas auxiliares de etapa semantica y de tokenizacion FAST. El tokenizador FAST de acciones se emplea solo como perdida auxiliar de entrenamiento, no en inferencia.

## Capacidades

- Generacion de acciones de manipulacion robotica en chunks de 30 pasos sobre 21 grados de libertad.
- Percepcion visual multi-camara: procesa simultaneamente vista de cabeza y de ambas munecas a 224x224.
- Ejecucion de 100 tareas domesticas distintas con una sola politica, incluyendo tareas nuevas del desafio 2026.
- Razonamiento implicito por etapas: la politica distingue entre 2 y 9 fases semanticas por tarea.
- Control de base movil, tronco, dos brazos y dos pinzas en el robot Galaxea R1Pro dentro de OmniGibson.
- No soporta tool calling ni function calling.
- No soporta agentes conversacionales ni razonamiento multi-paso en lenguaje natural.
- No tiene capacidades multilingues en el sentido habitual: no consume ni produce texto.
- No dispone de modo de pensamiento (thinking), vision generativa ni audio.

## Casos de uso

- Investigacion en robotica de manipulacion domestica: sirve como linea base reproducible para comparar nuevas politicas VLA sobre las 100 tareas del BEHAVIOR Challenge, ya que publica pesos, normalizacion y tokenizador.
- Benchmarking de tecnicas de flow matching: permite evaluar el impacto de muestras de flujo con reduccion de varianza y de perdidas auxiliares de etapa en una tarea de control continuo realista.
- Entrenamiento por warm start: el checkpoint es un punto de partida util para fine-tuning en tareas de cocina, limpieza o manipulacion de objetos con pocas demostraciones adicionales.
- Estudio de condicionamiento por embeddings frente a prompts de texto: al eliminar el lenguaje natural como entrada, facilita aislar el efecto del condicionamiento estructurado en tareas largas.
- Desarrollo de sistemas de dos etapas: la propia solucion del equipo combina esta politica con un segundo modulo para las 14 tareas de peor rendimiento, un patron reutilizable en produccion robotica.
- Simulacion a gran escala en OmniGibson: el modelo puede ejecutarse en pipelines de evaluacion automatizada con 10 episodios por tarea para medir q-score y tasa de exito.
- Transferencia sim-to-real como linea de investigacion: la arquitectura y los pesos sirven de base para experimentos de adaptacion al robot fisico Galaxea R1Pro, aunque no hay evidencia publicada de resultados en hardware real.

## Benchmarks y rendimiento

Evaluacion local con el criterio oficial de exito y q-score: 100 tareas, 10 episodios por tarea (instancias 301-310), solo politica aprendida.

| Tareas | Numero | q-score |
|---|---|---|
| Todas | 100 | 0,392 |
| Compartidas con el desafio 2025 | 50 | 0,371 |
| Nuevas en 2026 | 50 | 0,412 |

El q-score otorga 1 a un exito completo y, en caso contrario, credito parcial proporcional a la fraccion de predicados de objetivo satisfechos. No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la informacion disponible, y no serian aplicables a un modelo de accion robotica.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial; con 2,9 mil millones de parametros en precision completa se situa en torno a 6-12 GB, pero el formato Orbax y las dependencias de Pi0.5 condicionan el despliegue.
- GPU recomendadas: no disponibles en la informacion proporcionada; por tamano, una GPU con 16-24 GB de memoria deberia ser suficiente para inferencia en FP16/BF16.
- Cabe en GPU de consumo: probablemente si en RTX 4090 (24 GB) y RTX 3090 (24 GB); no confirmado por el autor.
- Opciones de despliegue: el checkpoint esta en Orbax y requiere el codigo de behavior-1k-solution-2026; no hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI, que no estan orientados a politicas VLA.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Entradas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| BEHAVIOR2026VLA | 2,9 B | no disponible | 3 camaras RGB, estado, tarea y etapa por embedding | Apache 2.0 | Pesos en HF, codigo en GitHub |
| Pi0.5 (Physical Intelligence) | no disponible en la informacion | no disponible | vision, lenguaje, estado | no disponible | no disponible |
| Solucion 2025 de IliaLarchenko (behavior_submission) | no disponible | no disponible | vision, estado | no disponible | Pesos en HF |
| Otros VLA del BEHAVIOR Challenge | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de rendimiento comparables de Pi0.5 ni de otras politicas del desafio en la informacion proporcionada, por lo que la comparativa se limita a parametros, entradas y licencia.

## Limitaciones y advertencias

- El q-score global de 0,392 implica que la mayoria de episodios no alcanzan exito completo; el modelo no es apto para despliegue autonomo sin supervision.
- Las 14 tareas con peor rendimiento requieren un segundo modulo especifico descrito en el repositorio y el informe tecnico; la politica sola no las cubre de forma fiable.
- Entrenado exclusivamente en simulacion (OmniGibson) con el robot Galaxea R1Pro; no hay evidencia de transferencia a hardware real.
- No acepta prompts de texto: solo funciona con las 100 tareas y 413 etapas predefinidas, lo que limita su reutilizacion fuera del desafio.
- Riesgo de sobreajuste a las instancias 301-310 y al dataset de demostraciones del desafio; el rendimiento fuera de esa distribucion no esta medido.
- Sesgos conocidos: no documentados por el autor; al ser un modelo de accion, los sesgos relevantes serian de distribucion de escenas y objetos del dataset.
- La licencia Apache 2.0 permite uso comercial, pero las dependencias de Pi0.5 y PaliGemma pueden tener condiciones adicionales que deben verificarse antes de produccion.
- El formato Orbax y la ausencia de cuantizaciones publicadas complican el despliegue en entornos con requisitos de latencia estrictos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/IliaLarchenko/BEHAVIOR2026VLA
- Checkpoint 2025 (warm start): https://huggingface.co/IliaLarchenko/behavior_submission
- Codigo de la solucion: https://github.com/Robot-Learning-Collective/behavior-1k-solution-2026
- Informe tecnico: https://arxiv.org/abs/2611.14432
- Blog de Pi0.5: https://www.physicalintelligence.company/blog/pi05
- BEHAVIOR Challenge: https://behavior.stanford.edu/challenge/
