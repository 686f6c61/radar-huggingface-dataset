# AliAbid31/rl_course_vizdoom_health_gathering_supreme

## Resumen

`AliAbid31/rl_course_vizdoom_health_gathering_supreme` es un checkpoint de agente de aprendizaje por refuerzo profundo entrenado con el algoritmo APPO (Asynchronous Proximal Policy Optimization) sobre el entorno `doom_health_gathering_supreme` de ViZDoom. Lo publica el usuario AliAbid31 como artefacto de un curso de RL, utilizando Sample-Factory 2.0 como framework de entrenamiento y serializacion. No es un modelo de lenguaje: es una politica neuronal que controla al agente en un escenario de videojuego en primera persona.

El entorno `health_gathering_supreme` es una tarea de ViZDoom en la que el agente debe recoger objetos de salud mientras esquiva ataques de enemigos; es un benchmark clasico de control continuo parcialmente observable en el que se evalua la capacidad de un algoritmo de RL para aprender una politica robusta bajo ruido y dinamica no estacionaria.

Su relevancia es acotada: se trata de un artefacto docente con 0 descargas y 0 likes, sin licencia declarada ni idiomas, cuyo interes se limita a la reproducibilidad academica del pipeline Sample-Factory + Hugging Face Hub y a servir como punto de partida para reanudar entrenamiento o comparar hiperparametros de APPO.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Politica neuronal de aprendizaje por refuerzo profundo (APPO, Sample-Factory 2.0); arquitectura interna no disponible |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no aplica: no es un modelo de lenguaje; observaciones por paso del entorno) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (no aplica) |
| Licencia | no disponible |
| Formato de pesos | Checkpoint de Sample-Factory (pesos serializados por la libreria `sample-factory`); tamano del repo 0.1 GB |

## Arquitectura y entrenamiento

El modelo se entrena con APPO, un algoritmo on-policy de la familia PPO que desacopla la recoleccion de experiencias y el calculo de gradientes mediante workers asincronos, lo que permite escalar el entrenamiento en entornos como ViZDoom. La politica se ejecuta sobre observaciones de imagen del entorno `doom_health_gathering_supreme` y produce acciones discretas de movimiento y ataque; el detalle exacto de capas, canales y funciones de activacion no esta publicado en la model card.

El entrenamiento se realizo con Sample-Factory 2.0 (repositorio `alex-petrenko/sample-factory`, documentacion en samplefactory.dev). La model card documenta los comandos para descargar el checkpoint desde el Hub, ejecutar la politica con el script `enjoy` y reanudar el entrenamiento con `--restart_behavior=resume` y `--train_for_env_steps`. No se especifican en la informacion disponible el numero total de pasos de entorno, la composicion del dataset (aqui generado por interaccion con el simulador), ni si se aplicaron tecnicas adicionales como curricula o recompensas conformadas.

## Capacidades

- Control de agente en el entorno ViZDoom `doom_health_gathering_supreme`: seleccion de acciones discretas a partir de observaciones visuales del simulador.
- Aprendizaje por refuerzo on-policy con APPO, apto para reanudar entrenamiento y afinar hiperparametros.
- Evaluacion reproducible mediante el script `enjoy` de Sample-Factory.
- Carga y publicacion en Hugging Face Hub a traves de `sample_factory.huggingface.load_from_hub` y del flag `--push_to_hub`.
- No soporta generacion de texto, codigo, matematicas, vision general, tool calling, agentes multi-paso ni capacidades multilingues: no es un modelo de lenguaje.

## Casos de uso

- Reproduccion de practicas de curso: cargar el checkpoint con `load_from_hub` y ejecutar `enjoy` para verificar la politica entrenada y comparar curvas de recompensa frente a ejecuciones propias.
- Reanudacion de entrenamiento: usar `--restart_behavior=resume` con un `--train_for_env_steps` alto para continuar la optimizacion desde el estado guardado y estudiar el efecto de cambiar hiperparametros de APPO.
- Linea base en experimentos de RL: emplear la recompensa media declarada (6.82 +/- 3.24) como referencia para evaluar variantes de algoritmo, arquitectura de politica o preprocesado de observaciones en el mismo entorno.
- Docencia de pipelines de RL en la nube: ilustrar el flujo completo de entrenamiento, serializacion, subida al Hub y recuperacion de checkpoints con Sample-Factory 2.0.
- Analisis de robustez: ejecutar la politica bajo distintas semillas y condiciones del simulador para medir varianza en la recompensa, dado el intervalo reportado.
- Integracion en herramientas de seguimiento: los tags `tensorboard` indican que el entrenamiento genera registros compatibles con TensorBoard, utiles para inspeccionar curvas de aprendizaje y diagnostico.

## Benchmarks y rendimiento

Resultados declarados por el autor en el model-index de la model card (no verificados):

| Algoritmo | Entorno | Metrica | Valor | Verificado |
|---|---|---|---|---|
| APPO | doom_health_gathering_supreme | mean_reward | 6.82 +/- 3.24 | false |

No se han publicado resultados de benchmarks adicionales en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el tamano del repositorio es de 0.1 GB, por lo que el checkpoint cabe holgadamente en cualquier GPU consumer, pero no se publica el desglose de memoria.
- GPU recomendadas: no disponible. Para entrenamiento con Sample-Factory se recomienda una GPU con soporte CUDA; para inferencia basta una GPU de gama media o incluso CPU, aunque no se documentan requisitos concretos.
- Cabe en GPU consumer: si, por el tamano del artefacto (0.1 GB), aunque no hay datos oficiales de consumo de VRAM.
- Opciones de despliegue: Sample-Factory 2.0 (scripts `enjoy` y `train`); no se documentan exportaciones a ONNX, TensorRT ni otros formatos.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Algoritmo | Entorno | Recompensa media | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| AliAbid31/rl_course_vizdoom_health_gathering_supreme | APPO | doom_health_gathering_supreme | 6.82 +/- 3.24 | no disponible | Hugging Face Hub |
| Otros checkpoints de ViZDoom en Sample-Factory | APPO / PPO | doom_health_gathering_supreme | no disponible | no disponible | no disponible |

No se dispone de datos de modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Artefacto docente con 0 descargas y 0 likes: no hay evidencia de validacion por parte de la comunidad.
- Licencia no declarada: no se puede asumir uso comercial ni redistribucion sin consultar al autor.
- Metrica declarada como no verificada (`verified: false`): la recompensa media de 6.82 +/- 3.24 procede del propio autor y no ha sido reproducida de forma independiente.
- Alta varianza reportada (+/- 3.24 sobre una media de 6.82): la politica puede ser inestable entre episodios y semillas.
- Especifica de un unico entorno: no generaliza a otras tareas de ViZDoom ni a otros dominios sin reentrenamiento.
- No es un modelo de lenguaje: no debe evaluarse con benchmarks de NLP ni usarse para generacion de texto, codigo o dialogo.
- No se documentan detalles de arquitectura, hiperparametros ni pasos de entrenamiento, lo que dificulta la reproducibilidad exacta.
- Posibles sesgos del simulador y de la distribucion de episodios de entrenamiento; no se analizan en la model card.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/AliAbid31/rl_course_vizdoom_health_gathering_supreme
- Sample-Factory (repositorio): https://github.com/alex-petrenko/sample-factory
- Documentacion de Sample-Factory: https://www.samplefactory.dev/
- Guia de integracion con Hugging Face: https://www.samplefactory.dev/10-huggingface/huggingface/
