# InternRobotics/RoboAtom-Midtrain-27B

## Resumen

RoboAtom-Midtrain-27B es un modelo multimodal de tipo image-text-to-text desarrollado por InternRobotics, entrenado especificamente en el dominio de la robotica. Se presenta como la fase de "midtraining" del proyecto RoboAtom, previa al ajuste supervisado especifico de tarea (SFT) y al entrenamiento con GRPO, por lo que funciona como modelo base de dominio robotico antes de su especializacion final.

El modelo parte de Qwen/Qwen3.8-27B y lo adapta mediante entrenamiento intermedio sobre datos roboticos para la tarea de "Large-scale Atomic-Action Supervision for Robot Learning". Cuenta con unos 27.781 millones de parametros y se distribuye en formato safetensors con licencia Apache-2.0, lo que facilita su uso comercial. Su pipeline declarado es image-text-to-text, lo que implica capacidad de razonamiento conjunto sobre imagen y texto.

Resulta relevante porque las fases de midtraining en dominios especificos (robotica, acciones atomicas, trayectorias) ofrecen un punto de partida especializado para quien necesita adaptar un LLM multimodal de 27B a tareas de robotes sin partir de cero. Ademas, su licencia permisiva y la disponibilidad del dataset, codigo y paper asociados lo hacen util para investigacion reproducible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (clase Qwen3_5ForConditionalGeneration, familia Qwen3_5) |
| Parametros totales | 27.781.427.952 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en bfloat16; cuantizacion post-publicacion no documentada en la informacion disponible) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

RoboAtom-Midtrain-27B es un modelo multimodal construido sobre Qwen/Qwen3.8-27B, es decir, de la familia Qwen3_5, y se instancia mediante la clase Qwen3_5ForConditionalGeneration de transformers. Se trata de un modelo image-text-to-text que procesa simultaneamente imagenes y texto, lo que permite razonamiento visual y control de agentes roboticos basado en observacion.

El entrenamiento corresponde a una fase de midtraining en el dominio robotico, realizada antes del SFT especifico de tarea y del GRPO (optimizacion de politica con refuerzo). El objetivo declarado del proyecto es la "Large-scale Atomic-Action Supervision for Robot Learning", es decir, supervision a gran escala de acciones atomicas para aprendizaje de robots. No se detallan en la informacion disponible el numero de tokens de entrenamiento, la composicion exacta del dataset ni si se aplicaron tecnicas como RLHF o DPO en esta fase. Tampoco se documentan innovaciones tecnicas adicionales (decodificacion especulativa, atencion lineal, etc.) mas alla de la herencia arquitectonica de Qwen3_5.

## Capacidades

- Generacion de texto y razonamiento multimodal con entrada conjunta de imagen y texto.
- Comprension de escenas e imagenes, orientada a tareas de robotica (percepcion y planificacion visual).
- Razonamiento de tipo agente y de multiples pasos, por la herencia de la familia Qwen3_5 y su orientacion a "atomic actions".
- Capacidad conversacional (tag "conversational") y uso via pipeline transformers.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada (no se documenta explicitamente).
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Modo de razonamiento explicito (etiquetas think): no disponible en la informacion proporcionada.
- Capacidades de audio o video: no disponibles.

## Casos de uso

- Control de brazos roboticos en entornos de laboratorio: el modelo puede interpretar imagenes de la camara del robot y texto de instruccion para generar pianificacion de acciones atomicas, gracias a su entrenamiento especifico en supervision de acciones atomicas para robot learning.
- Investigacion en robotes de manipulacion: sirve como base congelada o ajustable para experimentos de SFT sobre datasets propios, ya que se distribuye antes de la fase SFT/GRPO y el proyecto publica dataset y codigo de referencia.
- Prototipado de pipelines de percepcion-accion: el pipeline image-text-to-text permite integrar el modelo en bucles de control donde una imagen observada se traduce en una accion textual o estructurada.
- Generacion de datos sinteticos de entrenamiento robotico: puede usarse para anotar imagenes con descripciones de acciones atomicas y acelerar la creacion de datasets de supervision.
- Evaluacion comparativa de modelos de dominio robotico: al ser un punto medio de la cadena de entrenamiento (midtraining), permite medir la contribucion del preentrenamiento especifico de dominio frente al modelo base Qwen3.8-27B.
- Demos interactivas en Hugging Face y documentacion tecnica: el modelo es compatible con endpoints y transformers, lo que facilita desplegar demos en Spaces o endpoints para mostrar capacidades multimodales.
- Aprendizaje por refuerzo posterior (GRPO): como base ya mid-trained, es un punto de partida idoneo para aplicar tecnicas de RL sobre tareas concretas de robotica sin volver a entrenar desde el modelo generalista.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: en bfloat16, los 27.781 millones de parametros ocupan aproximadamente 55,6 GB de pesos; se necesita al menos esa cantidad mas margen para activaciones y cache. Con cuantizacion a 8 bits se reduciria a unos 28 GB y a 4 bits unos 14 GB (cuantizacion no documentada oficialmente, solo estimacion por disposicion de pesos safetensors).
- GPU recomendadas: para bfloat16 completo, una A100 de 80 GB o una H100 de 80 GB en una sola tarjeta; en configuraciones multi-GPU, dos A100 40 GB con paralelismo tensorial. Una RTX 4090 de 24 GB no soporta los pesos en bfloat16 sin cuantizar o offloading.
- Cabe en GPU consumer: en bfloat16 no cabe en GPU consumer (55,6 GB). En cuantizacion a 4 bits podria encajar en una RTX 4090 de 24 GB con margen ajustado, siempre que se aplique cuantizacion no documentada en la informacion proporcionada.
- Opciones de despliegue: carga nativa via transformers con AutoProcessor y Qwen3_5ForConditionalGeneration (dtype bfloat16 y device_map="auto"); el tag endpoints_compatible indica compatibilidad con Inference Endpoints de Hugging Face. No se documenta soporte oficial para vLLM, llama.cpp ni Ollama en la informacion disponible, aunque por el formato safetensors y la clase Qwen3_5 sería esperable compatibilidad con vLLM/TGI previa adaptacion no confirmada.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tipo de tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| RoboAtom-Midtrain-27B | 27,78B | no disponible | image-text-to-text (robotica) | Apache-2.0 | Hub HF, safetensors |
| Qwen/Qwen3.8-27B (modelo base) | no disponible | no disponible | image-text-to-text | no disponible en la informacion proporcionada | Hub HF |
| Otros modelos roboticos de 27B | no disponible | no disponible | no disponible | no disponible | no disponible |

En la informacion proporcionada no se identifican alternativas publicadas directamente comparables en tarea y tamano, por lo que la comparativa se limita al modelo base Qwen3.8-27B y a un espacio generico de modelos roboticos. No se dispone de datos cuantitativos de rendimiento para establecer comparaciones numericas.

## Limitaciones y advertencias

- No se han publicado resultados de benchmarks en la informacion disponible, por lo que su rendimiento relativo frente a modelos generalistas no esta documentado.
- Es un modelo de midtraining previo a SFT y GRPO: no esta optimizado para tareas concretas y puede requerir ajuste adicional para uso en produccion.
- Idiomas soportados no disponibles; no hay garantia de buen rendimiento fuera del ingles o de los idiomas presentes en los datos de midtraining.
- Longitud de contexto no disponible; para planificacion de agentes con historiales largos se debe validar empiricamente.
- No se documenta soporte de tool calling, modo de razonamiento explicito ni capacidades de audio/video.
- Riesgo de alucinacion en descripciones visuales y acciones propuestas: no se reportan tasas de error; en entornos roboticos esto puede traducirse en acciones erroneas, por lo que se recomienda validacion humana o sistemas de seguridad.
- Sesgos conocidos: no disponibles en la informacion proporcionada; al heredar de Qwen3.8-27B pueden persistir sesgos de su preentrenamiento.
- Licencia Apache-2.0: permite uso comercial con atribucion; se pide citar el paper de RoboAtom. Conviene revisar el archivo LICENSE del repositorio para obligaciones exactas.
- El repo pesa 55,6 GB en safetensors: la descarga y el almacenamiento requieren infraestructura adecuada.
- El modelo se publica con 67 descargas y 1 "like" en el momento de la consulta; su madurez como artefacto en produccion es baja.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/InternRobotics/RoboAtom-Midtrain-27B
- Pagina del proyecto RoboAtom: https://internrobotics.github.io/RoboAtom/
- Repositorio GitHub: https://github.com/InternRobotics/RoboAtom
- Paper (arXiv:2610.40207): https://arxiv.org/abs/2610.40207
- Dataset RoboAtom: https://huggingface.co/datasets/InternRobotics/RoboAtom
- Coleccion de modelos RoboAtom: https://huggingface.co/InternRobotics/RoboAtom
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
