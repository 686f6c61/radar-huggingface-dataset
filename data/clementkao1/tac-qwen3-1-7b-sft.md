# clementkao1/tac-qwen3-1.7b-sft

## Resumen
tac-qwen3-1.7b-sft es un ajuste fino (SFT) del modelo Qwen3-1.7B desarrollado por Qwen y publicado por el usuario clementkao1. Se trata de una adaptacion para generacion de texto conversacional derivada del curso "training-agents-course", entrenada con la libreria TRL de Hugging Face sobre hardware a100-large mediante Hugging Face Jobs.

El modelo conserva el tamano de 1.720.574.976 parametros del Qwen3-1.7B base y se distribuye en formato safetensors (repo de 6,9 GB) con soporte para transformers, text-generation-inference y endpoints compatibles. Resuelve tareas de generacion de texto y conversacion multirrol, pero la model card no documenta detalles sobre datos de entrenamiento, idiomas, licencia ni resultados de evaluacion, por lo que su utilidad practica debe valorarse con cautela.

Su relevancia es limitada: se trata de un experimento de ajuste fino de bajo perfil (0 descargas y 0 likes en el momento de la consulta) vinculado a un curso de agentes, sirve como ejemplo reproducible de un pipeline SFT con TRL y como caso practico de ajuste de un Qwen3 pequeno.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Qwen3) |
| Parametros totales | 1.720.574.976 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento
El modelo es un ajuste fino supervisado (SFT) de Qwen/Qwen3-1.7B, por lo que hereda la arquitectura transformer del modelo base de Qwen. El entrenamiento se realizo con TRL 1.21.0 sobre Hugging Face Jobs en hardware a100-large, con las versiones de entorno: Transformers 5.25.1, PyTorch 2.16.0, Datasets 5.2.0 y Tokenizers 0.23.3.

La model card no especifica el numero de tokens de entrenamiento, la composicion del dataset, la presencia de RLHF o DPO posteriores ni innovaciones tecnicas adicionales. Dado que el modelo se etiqueta con "training-agents-course" y "sft", se deduce que el ajuste forma parte de un ejercicio de entrenamiento de agentes, pero no se detallan los datos ni los objetivos concretos.

## Capacidades
- Generacion de texto conversacional en formato de chat multirrol.
- Soporte de inferencia mediante pipeline de transformers con `device_map="auto"`.
- Compatibilidad con text-generation-inference y endpoints compatibles.
- Integracion con el ecosistema Hugging Face (TRL, transformers).
- Capacidades multilingues: no disponible.
- Tool calling / function calling: no disponible.
- Razonamiento agente y multi-step: no disponible (etiquetado como parte de un curso de agentes, sin detalle funcional).

## Casos de uso
- Ejemplo educativo de ajuste fino SFT: sirve para reproducir un pipeline completo de TRL con Qwen3-1.7B sobre a100-large, ilustrando el flujo de entrenamiento y despliegue con transformers.
- Prototipado de asistentes conversacionales: el modelo puede usarse con el pipeline de generacion de texto para respuestas de chat basicas en entornos de prueba, gracias a su formato conversacional.
- Pruebas de integracion con text-generation-inference: adecuado para validar despliegues TGI y endpoints compatibles en entornos de desarrollo sin requisitos de produccion.
- Comparativa de experimentos de ajuste: util como linea base para comparar el efecto del SFT frente al Qwen3-1.7B original en tareas de chat.
- Generacion de texto en entornos de baja capacidad: con 1.720 millones de parametros, cabe en GPU consumer y permite experimentar con generacion de texto en local.
- Docencia y demostraciones: al estar vinculado a un curso de agentes, sirve como material de referencia para mostrar el ciclo entrenamiento-despliegue.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware
- VRAM estimada para inferencia: no disponible de forma explicita; con 1.720 millones de parametros en bf16 se estiman alrededor de 3,5 GB solo de pesos, mas cache de KV segun contexto.
- GPU recomendadas: no especificadas en la model card; el entrenamiento se realizo en a100-large.
- GPU consumer: por tamano, es probable que quepa en GPUs consumer de 8 GB o superiores (por ejemplo RTX 3060 Ti, RTX 4060, RTX 4070), aunque no hay confirmacion oficial.
- Opciones de despliegue: transformers (pipeline), text-generation-inference y endpoints compatibles; no se documentan vLLM, llama.cpp ni Ollama.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares
| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| tac-qwen3-1.7b-sft | 1.720.574.976 | no disponible | no disponible | no disponible | Hugging Face (0 descargas) |
| Qwen/Qwen3-1.7B (base) | 1.720.574.976 | no disponible | no disponible | no disponible en esta ficha | Hugging Face |
| Alternativas de ~1,7B | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias
- La licencia no esta disponible en la informacion proporcionada, por lo que no se puede confirmar el uso comercial sin consultar el repositorio.
- No se documentan idiomas soportados ni longitud de contexto.
- Al ser un ajuste fino de bajo perfil (0 descargas, 0 likes), no hay evidencia comunitaria de calidad ni de estabilidad en produccion.
- Riesgo de alucinacion inherente a los modelos de generacion de texto de 1,7B; no hay evaluaciones publicadas que lo cuantifiquen.
- No hay informacion sobre sesgos conocidos.
- La model card no detalla el dataset de SFT, lo que impide evaluar sobreajuste o contaminacion.
- El nombre del repositorio sugiere un contexto de curso, no un modelo listo para produccion.

## Enlaces
- Hugging Face: https://huggingface.co/clementkao1/tac-qwen3-1.7b-sft
- Modelo base: https://huggingface.co/Qwen/Qwen3-1.7B
- TRL: https://github.com/huggingface/trl
