# mdeep14/rl_course_vizdoom_health_gathering_supreme

## Resumen

Este repositorio contiene un agente de aprendizaje por refuerzo profundo entrenado con el algoritmo APPO (Asynchronous Proximal Policy Optimization) sobre el entorno `doom_health_gathering_supreme` de ViZDoom. Lo publica el usuario `mdeep14` como parte de un curso de reinforcement learning, y se distribuye a traves de la libreria Sample-Factory 2.0, el framework de RL asincrono desarrollado por Alex Petrenko. No se trata de un modelo de lenguaje ni de un modelo generativo: es una politica neuronal entrenada para jugar a un escenario concreto de un videojuego en primera persona.

El problema que resuelve es acotado y especifico: controlar un agente en un entorno de ViZDoom donde el objetivo es recoger botiquines (health packs) para sobrevivir el maximo tiempo posible, evitando a los enemigos. El escenario `health_gathering_supreme` es una variante de dificultad alta del clasico `health_gathering` de ViZDoom, ampliamente usada como benchmark de exploracion y control en RL.

Su relevancia es fundamentalmente educativa y de referencia: sirve como ejemplo reproducible de como entrenar, subir y recargar un agente de Sample-Factory desde Hugging Face, y como punto de partida para comparar algoritmos de RL en el mismo entorno. No es un modelo utilizable para tareas de NLP, vision general o generacion de texto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal convolucional + capas densas (politica y critica de APPO, Sample-Factory); detalles exactos no disponibles |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (entorno de RL, sin ventana de contexto textual) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | no disponible |
| Formato de pesos | pesos de Sample-Factory (checkpoint del framework); no disponible el detalle exacto de serializacion |
| Algoritmo | APPO (Asynchronous Proximal Policy Optimization) |
| Entorno | doom_health_gathering_supreme (ViZDoom) |
| Framework | Sample-Factory 2.0 |
| Tamano del repositorio | 0.1 GB |

## Arquitectura y entrenamiento

El agente se entrena con APPO, un algoritmo de policy gradient asincrono que combina ideas de PPO con un esquema de workers paralelos que recolectan experiencia y actualizan una politica compartida. En Sample-Factory, APPO se implementa con una red neuronal que procesa las observaciones del entorno (tipicamente imagenes RGB o de profundidad de ViZDoom, ademas de variables de estado) mediante capas convolucionales y densas, produciendo una distribucion sobre el espacio de acciones discreto del juego.

No se dispone de informacion sobre el numero de pasos de entorno utilizados, la composicion de datos (aqui no hay dataset de texto sino interacciones con el simulador), ni sobre el uso de tecnicas adicionales como recompensas conformadas o curriculum. La model card solo indica el algoritmo, el entorno y el resultado declarado de recompensa media. El checkpoint puede reanudarse para continuar entrenamiento mediante el script `train` de Sample-Factory con `--restart_behavior=resume`.

## Capacidades

- Control de agente en el entorno `doom_health_gathering_supreme` de ViZDoom: navegacion y recogida de botiquines para maximizar la supervivencia.
- Politica entrenada especificamente para ese escenario; no generaliza a otros entornos sin reentrenamiento.
- Reanudacion de entrenamiento desde el checkpoint publicado (resume training).
- Evaluacion reproducible mediante el script `enjoy` de Sample-Factory.
- No soporta tool calling, function calling ni razonamiento multi-paso en el sentido de los LLM.
- No tiene capacidades multilingues, vision general, audio ni generacion de texto.
- No dispone de modo thinking ni de etiquetas think.

## Casos de uso

- Docencia de reinforcement learning: usar el checkpoint como ejemplo funcional de un agente APPO entrenado y cargarlo con `load_from_hub` para ilustrar el ciclo completo de entrenamiento, publicacion y evaluacion en un curso.
- Reproduccion de experimentos: servir como linea base para comparar variantes de APPO, hiperparametros o arquitecturas en el mismo entorno `doom_health_gathering_supreme`.
- Benchmark de exploracion: el escenario de recogida de salud es un test clasico de exploracion; el agente permite medir recompensa media y varianza frente a otras politicas.
- Punto de partida para fine-tuning: continuar el entrenamiento con `--restart_behavior=resume` para estudiar efectos de entrenamiento prolongado o cambios de recompensa.
- Integracion en pipelines de investigacion con Sample-Factory: cargar el modelo desde el Hub dentro de scripts automatizados de evaluacion o barridos de hiperparametros.
- Demostracion de despliegue en Hugging Face: ejemplo minimo de como subir y descargar artefactos de RL con la integracion oficial de Sample-Factory y el Hub.
- Estudio de robustez: analizar la varianza de la recompensa (declarada como 10.48 +/- 5.13) para discutir estabilidad de politicas en entornos parcialmente observables.

## Benchmarks y rendimiento

Datos declarados por el autor en el model-index (no verificados):

| Algoritmo | Entorno | Metrica | Valor |
|---|---|---|---|
| APPO | doom_health_gathering_supreme | mean_reward | 10.48 +/- 5.13 |

No se han publicado otros resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el repositorio ocupa 0.1 GB y la red es pequena, por lo que cabe holgadamente en cualquier GPU consumer, aunque no se especifica el consumo exacto.
- GPU recomendadas: no disponible. Para entrenamiento con Sample-Factory se suele usar GPU dedicada (por ejemplo, RTX 3090/4090 o A100), pero no hay dato confirmado para este checkpoint.
- Cabe en GPU consumer: muy probablemente si, dado el tamano del artefacto (0.1 GB) y la naturaleza de la politica; no confirmado en la informacion.
- Opciones de despliegue: Sample-Factory (scripts `enjoy` y `train`), carga desde el Hub con `sample_factory.huggingface.load_from_hub`. No aplica vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Algoritmo | Entorno | Contexto / parametros | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| mdeep14/rl_course_vizdoom_health_gathering_supreme | APPO | doom_health_gathering_supreme | no disponible | no disponible | Hugging Face (Sample-Factory) |
| Otros checkpoints de Sample-Factory en ViZDoom | APPO / PPO | variantes de ViZDoom | no disponible | no disponible | Hugging Face |
| Agentes de referencia de ViZDoom (baseline oficial) | varios | health_gathering | no disponible | no disponible | repositorio ViZDoom |

No se dispone de datos suficientes para una comparativa cuantitativa con alternativas concretas; la comparacion queda limitada a la categoria (agentes APPO en ViZDoom).

## Limitaciones y advertencias

- Modelo especifico de un unico entorno: no es reutilizable para NLP, vision general ni otras tareas sin reentrenamiento.
- Recompensa declarada no verificada (`verified: false`), con varianza alta (desviacion tipica de 5.13 sobre media de 10.48), lo que sugiere comportamiento inestable entre episodios.
- Sin licencia declarada: el uso comercial y la redistribucion no estan claramente permitidos; conviene contactar con el autor antes de cualquier uso fuera de investigacion.
- Sin informacion sobre sesgos, datos de entrenamiento ni reproducibilidad exacta (pasos, semillas, hiperparametros).
- Riesgo de sobreajuste al escenario concreto; el rendimiento en variantes del entorno no esta documentado.
- Repositorio con 0 descargas y 0 likes: sin validacion por parte de la comunidad.
- La fecha de creacion indicada (2026-12-07) es futura respecto a la informacion habitual; verificar la integridad del repositorio antes de usarlo en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/mdeep14/rl_course_vizdoom_health_gathering_supreme
- Sample-Factory (GitHub): https://github.com/alex-petrenko/sample-factory
- Documentacion de Sample-Factory: https://www.samplefactory.dev/
- Guia de integracion con Hugging Face: https://www.samplefactory.dev/10-huggingface/huggingface/
- ViZDoom (entorno): no disponible en la informacion proporcionada.
