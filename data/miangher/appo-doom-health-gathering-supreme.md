# miangher/appo-doom-health-gathering-supreme

## Resumen

`miangher/appo-doom-health-gathering-supreme` es un agente de aprendizaje por refuerzo entrenado con el algoritmo APPO (Asynchronous Proximal Policy Optimization) de Sample Factory 2.1.1 sobre el entorno ViZDoom 1.2.4 `doom_health_gathering_supreme`. Lo publica Miguel Angel Hernandez Martinez (miangher) como practica de la unidad 8.2 del curso de aprendizaje por refuerzo de Hugging Face. No es un modelo de lenguaje: es una politica neuronal de decision secuencial para un escenario de videojuego en primera persona.

El objetivo del agente es recoger objetos de salud y sobrevivir el mayor tiempo posible en el mapa `health_gathering_supreme`, un entorno de dificultad elevada del benchmark ViZDoom. Resolve el problema de navegacion y toma de decisiones bajo recompensa dispersa y episodios cortos, con observaciones en forma de fotogramas del juego. Los pesos se entrenaron desde cero durante 4.005.888 pasos y se evaluaron en 30 episodios, obteniendo una recompensa media de 11,3927 con desviacion estandar poblacional de 4,8696.

Es relevante como ejemplo reproducible y verificable de entrenamiento profundo de RL: el autor publica las metricas individuales y la suma SHA-256 de los pesos en `eval.json`, y el resultado supera el umbral de la practica (5 puntos). El repositorio tiene un tamano de 0,0 GB y solo incluye los pesos, no los recursos del entorno.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Politica neuronal de RL para ViZDoom (entrada basada en imagenes del juego); arquitectura concreta no disponible |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (entorno episodico de ViZDoom; no es un modelo de contexto de texto) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | `.pth` (archivo de checkpoint de PyTorch, libreria `sample-factory`) |

## Arquitectura y entrenamiento

El modelo sigue el algoritmo APPO implementado en Sample Factory 2.1.1, una variante asincrona de PPO disenada para entrenamiento distribuido de alta eficiencia en entornos de RL. La inferencia se ejecuta con ViZDoom 1.2.4 mediante `enjoy_vizdoom` sin renderizado, lo que permite evaluar politicas sobre observaciones del entorno sin visualizacion grafica. La metrica que Sample Factory envia al Hub es `true_objective`, y las recompensas con incentivos auxiliares se registran aparte en `eval.json`.

El entrenamiento es desde cero y se automatizo localmente con asistencia de OpenAI Codex. Se realizaron 4.005.888 pasos de entrenamiento y se evaluaron 30 episodios: la recompensa media obtenida fue de 11,3927 con una desviacion estandar poblacional de 4,8696, lo que deja 6,5230 puntos al restar la desviacion al media (el umbral de la practica es 5). El autor advierte de que los resultados corresponden a esta ejecucion y pueden variar con otras semillas. No se detallan datos sobre el diseno de la red, el tamano del dataset de experiencia, el uso de recompensas auxiliares concretas ni si hubo tecnicas adicionales de estabilizacion.

## Capacidades

- Toma de decisiones secuenciales sobre observaciones de ViZDoom en el entorno `doom_health_gathering_supreme`.
- Política de recogida de objetos de salud y supervivencia en el mapa `health_gathering_supreme`.
- Inferencia rapida y sin renderizado con `enjoy_vizdoom`; reporta `true_objective` como metrica de evaluacion.
- No soporta generacion de texto, razonamiento linguistico, codigo, matematicas, vision generalista ni tool calling.
- No tiene soporte multilingue ni de agentes multi-paso fuera del episodio de RL.
- Capacidad especial: los pesos son un checkpoint de inferencia para Sample Factory; no se proporcionan scripts de entrenamiento ni recursos del entorno.

## Casos de uso

- Investigacion y docencia en aprendizaje por refuerzo profundo: el modelo sirve como referencia para practicar algoritmos como APPO en Sample Factory y comparar resultados con el umbral de la practica (5 puntos).
- Reproduccion de resultados: el autor incluye `eval.json` con retornos individuales y la suma SHA-256 de los pesos, lo que permite verificar la integridad del checkpoint antes de repetir la evaluacion.
- Evaluacion de politicas en ViZDoom: con `enjoy_vizdoom` sin renderizado se puede medir `true_objective` de forma rapida sobre nuevos episodios y semillas.
- Comparacion de algoritmos: se puede usar como linea base de APPO frente a PPO, IMPALA u otras variantes sobre `doom_health_gathering_supreme`.
- Estudio de robustez por semilla: dado el intervalo 11,3927 +/- 4,8696 en 30 episodios, es util para analizar la varianza de una politica entrenada en un entorno con recompensa dispersa.
- Integracion en pipelines de evaluacion offline: al ser un checkpoint `.pth` de Sample Factory, puede colocarse en `checkpoint_p0` junto a `config.json` y cargarse en scripts automatizados de evaluacion de experimentos.

## Benchmarks y rendimiento

Datos declarados por el autor en el `model-index` de la model card, sin verificacion externa (`verified: false`):

| Tarea | Entorno | Metrica | Valor |
|---|---|---|---|
| Reinforcement Learning | doom_health_gathering_supreme | Mean reward | 11,3927 +/- 4,8696 |

Contexto adicional de la model card: la evaluacion cubrio 30 episodios tras 4.005.888 pasos de entrenamiento; la desviacion estandar poblacional es 4,8696 y el margen restando la desviacion (media - desviacion) es 6,5230 puntos, frente a un umbral de 5. No se han publicado resultados de benchmarks adicionales en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible (el tamano de la red no se detalla; un agente de ViZDoom con entrada de imagenes suele ser de decenas de megabytes, pero no se confirma dato alguno).
- GPU recomendadas: no disponibles; no se indica hardware de referencia.
- Ejecucion en consumer GPU: no se ha confirmado que exista requisito de GPU; la inferencia sin renderizado en ViZDoom puede ejecutarse con CPU o GPU, pero el modelo no especifica configuración recomendada.
- Opciones de despliegue: Sample Factory 2.1.1 con ViZDoom 1.2.4 y `enjoy_vizdoom` sin renderizado. No se indica soporte de vLLM, llama.cpp, Ollama ni TGI (no aplican a un agente de RL).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Arquitectura | Entorno | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| miangher/appo-doom-health-gathering-supreme | APPO (Sample Factory 2.1.1) | doom_health_gathering_supreme | no disponible | no disponible | no disponible | Hugging Face (0 descargas, 0 likes) |
| APPO en ViZDoom (referencia de Sample Factory) | APPO | ViZDoom | no disponible | no disponible | no disponible | no disponible |
| Otros agentes del curso de RL de Hugging Face | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |

No hay datos publicados de comparativas directas con modelos de la misma tarea en la informacion disponible. La unica referencia suministrada es el umbral de la practica (5 puntos), que este modelo supera con 6,5230 puntos tras restar la desviacion estandar.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles; al ser un agente de RL para un simulador concreto, su politica esta sobreajustada al entorno `doom_health_gathering_supreme` de ViZDoom 1.2.4.
- Riesgo de alucinacion: no aplica en el sentido de generacion de texto, pero la politica puede tomar acciones suboptimas o inestables fuera de la distribucion de entrenamiento.
- Varianza elevada: la evaluacion en 30 episodios da 11,3927 +/- 4,8696, por lo que el rendimiento real depende de la semilla y del episodio; el propio autor indica que otros resultados pueden variar.
- Limitacion de contexto: no es un modelo de lenguaje ni tiene ventana de contexto textual; su horizonte es el episodio de ViZDoom.
- Licencia no disponible: no se puede confirmar si el uso comercial esta permitido; conviene contactar con el autor antes de usarlo en produccion.
- Solo se incluyen los pesos: no se proporcionan los recursos del entorno, los scripts de entrenamiento ni `config.json` completo; para inferir hay que colocar el `.pth` en `checkpoint_p0` junto a `config.json`.
- Modelo educativo: declarado por el autor como practica de curso, no como modelo listo para produccion.
- Repositorio de 0,0 GB y sin descargas ni likes: el material puede no estar completo o puede faltar documentacion adicional.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/miangher/appo-doom-health-gathering-supreme
- Perfil de Hugging Face del autor: https://huggingface.co/miangher
- GitHub del autor: https://github.com/miangher
- LinkedIn del autor: https://www.linkedin.com/in/miangher
- Curso de aprendizaje por refuerzo de Hugging Face (unidad 8.2): https://huggingface.co/learn/deep-rl-course/en/unit0/introduction
