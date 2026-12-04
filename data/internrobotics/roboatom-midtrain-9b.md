# InternRobotics/RoboAtom-Midtrain-9B

## Resumen

RoboAtom-Midtrain-9B es un modelo multimodal de tipo image-text-to-text desarrollado por InternRobotics, construido a partir de Qwen/Qwen3.5-9B y especializado en el dominio de la robotica mediante una fase de midtraining. Se trata de un checkpoint intermedio: se situa despues del entrenamiento de dominio robotico pero antes del SFT especifico de tarea y del ajuste con GRPO, por lo que su funcion es servir de base para posteriores especializaciones en lugar de ser un modelo listo para produccion.

El modelo cuenta con 9.409.813.744 parametros (aproximadamente 9,4 mil millones) en formato safetensors, con un repositorio de 18,8 GB, lo que sugiere pesos en bfloat16 sin cuantizar. Hereda la arquitectura Qwen3.5 (clase `Qwen3_5ForConditionalGeneration`) y la licencia Apache-2.0 del modelo base, lo que facilita su uso comercial y su integracion en pipelines existentes de transformers.

Su relevancia radica en que expone publicamente una etapa intermedia del pipeline de RoboAtom, permitiendo a investigadores reproducir o adaptar el entrenamiento de dominio robotico sin partir del modelo generalista. Al estar alineado con el ecosistema transformers y ser compatible con endpoints, puede desplegarse con las herramientas habituales, aunque su naturaleza de midtraining implica que no ha recibido alineamiento conversacional final.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal Qwen3.5 (image-text-to-text), clase Qwen3_5ForConditionalGeneration |
| Parametros totales | 9.409.813.744 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible en la model card; al ser safetensors en bfloat16 es cuantizable a GGUF/AWQ mediante herramientas externas |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (repositorio de 18,8 GB) |

## Arquitectura y entrenamiento

El modelo emplea la arquitectura de Qwen3.5, un transformer multimodal que procesa entradas de imagen y texto y genera texto, tal como refleja la clase `Qwen3_5ForConditionalGeneration` y el pipeline image-text-to-text. Los pesos se distribuyen en safetensors con un total de 9.409.813.744 parametros, coherente con un modelo denso de aproximadamente 9B en bfloat16.

El entrenamiento consiste en una fase de midtraining en el dominio de la robotica sobre el modelo base Qwen/Qwen3.5-9B, segun la model card. No se especifican en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF o DPO en esta etapa. La model card indica explicitamente que este checkpoint es previo al SFT especifico de tarea y al ajuste con GRPO, que forman parte del pipeline completo de RoboAtom descrito en el paper asociado (arXiv:2610.40207).

## Capacidades

- Generacion de texto e inferencia multimodal image-text-to-text, heredadas de la arquitectura Qwen3.5.
- Procesamiento de instrucciones y conversaciones multimodales (tag conversational), aunque sin el alineamiento final de un modelo instruido.
- Especializacion en dominio robotico adquirida durante el midtraining, orientada a tareas de percepcion y razonamiento sobre escenas y agentes roboticos.
- Punto de partida para SFT de tareas especificas y para ajuste con GRPO, segun el pipeline declarado por el autor.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Capacidades de agente y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible en la informacion proporcionada.
- Modo thinking, vision o audio adicionales: no disponible en la informacion proporcionada (solo se confirma la entrada image-text-to-text).

## Casos de uso

- Investigacion en robotica: servir como checkpoint de referencia para estudiar el efecto del midtraining de dominio antes del SFT, comparando su comportamiento con el modelo base Qwen3.5-9B en tareas de percepcion robotica.
- Base para SFT de tareas roboticas: utilizar el modelo como inicializacion en lugar del modelo generalista para reducir el coste de adaptacion a tareas como planificacion de agarre o descripcion de escenas.
- Ajuste con GRPO: emplear este checkpoint como punto de partida del refuerzo con GRPO descrito en el pipeline de RoboAtom, reproduciendo el flujo completo del paper.
- Generacion de descripciones de escenas roboticas: procesar imagenes de camaras de robot y generar texto descriptivo sobre objetos y estados, aprovechando la naturaleza image-text-to-text del modelo.
- Evaluacion comparativa de midtraining: medir la degradacion o mejora de capacidades generales frente al modelo base para cuantificar el olvido catastrofico introducido por el dominio robotico.
- Desarrollo de pipelines de investigacion reproducibles: integrar el modelo en flujos de transformers con `AutoProcessor` y `device_map="auto"` para experimentos academicos con licencia Apache-2.0.
- Prototipado de asistentes para operadores de robot: usar el modelo como componente de razonamiento multimodal en entornos controlados de laboratorio, asumiendo que requiere SFT adicional antes de cualquier uso en produccion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bfloat16: aproximadamente 19-20 GB solo para pesos, mas overhead de activaciones y cache KV; se recomienda un minimo de 24 GB.
- VRAM estimada con cuantizacion a 8 bits: en torno a 10-11 GB para pesos; a 4 bits: en torno a 5-6 GB para pesos (estimaciones a partir del numero de parametros, no confirmadas por el autor).
- GPU recomendadas: A100 40/80 GB, H100, L40S o RTX 4090 para bfloat16; GPUs consumer de 12-16 GB con cuantizacion.
- Cabe en GPU consumer: si, en RTX 4090 (24 GB) en bfloat16 y en GPUs de 8-16 GB con cuantizacion.
- Opciones de despliegue: transformers (soporte nativo mediante `Qwen3_5ForConditionalGeneration`), vLLM y TGI previsiblemente por herencia de Qwen3.5 (no confirmado en la model card), llama.cpp/Ollama solo si se generan pesos GGUF externamente.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tipo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| RoboAtom-Midtrain-9B | 9,41B | no disponible | image-text-to-text, midtraining robotico | Apache-2.0 | Hugging Face (InternRobotics) |
| Qwen/Qwen3.5-9B (modelo base) | ~9B | no disponible | image-text-to-text generalista | no disponible en la informacion | Hugging Face (Qwen) |
| Checkpoints SFT/GRPO de RoboAtom | no disponible | no disponible | robotica, post-entrenamiento | no disponible | referenciados en la model card, sin datos de parametros |

La comparacion cuantitativa de rendimiento con alternativas no esta disponible, ya que no se han publicado benchmarks en la informacion proporcionada.

## Limitaciones y advertencias

- Es un checkpoint de midtraining: no ha recibido SFT de tarea ni GRPO, por lo que su comportamiento conversacional y su fiabilidad en instrucciones pueden ser inferiores a los de un modelo instruido.
- Riesgo de alucinacion no cuantificado: al no disponer de benchmarks ni evaluaciones publicadas, no puede estimarse su tasa de error en tareas concretas.
- Sesgos conocidos: no disponible; hereda los sesgos del corpus de Qwen3.5-9B y del dataset de midtraining robotico, no documentados en la model card.
- Idiomas soportados no especificados: no hay garantia de calidad multilingue mas alla de lo que herede del modelo base.
- Longitud de contexto no declarada: debe consultarse la documentacion de Qwen3.5-9B para planificar el despliegue.
- Licencia Apache-2.0 permisiva para uso comercial, pero se solicita citar el paper de RoboAtom (arXiv:2610.40207) al utilizar el modelo.
- No apto para produccion sin un SFT posterior: el propio autor lo presenta como etapa intermedia del pipeline.
- Fecha de creacion del repositorio (2026-12-04) y ausencia de descargas y likes: ecosistema y validacion externa practicamente inexistentes en el momento de la consulta.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/InternRobotics/RoboAtom-Midtrain-9B
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Pagina del proyecto: https://internrobotics.github.io/RoboAtom/
- Repositorio de codigo: https://github.com/InternRobotics/RoboAtom
- Paper: https://arxiv.org/abs/2610.40207
- Dataset: https://huggingface.co/datasets/InternRobotics/RoboAtom
- Coleccion de modelos: https://huggingface.co/InternRobotics/RoboAtom
