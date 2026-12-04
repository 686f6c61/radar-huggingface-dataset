# InternRobotics/RoboAtom-Midtrain-27B

## Resumen

RoboAtom-Midtrain-27B es un modelo multimodal de tipo image-text-to-text desarrollado por InternRobotics, construido sobre Qwen/Qwen3.8-27B mediante un proceso de midtraining (preentrenamiento intermedio) especializado en el dominio de la robotica. Se trata de la version intermedia del modelo RoboAtom, es decir, el checkpoint previo a las fases de SFT (supervised fine-tuning) y GRPO (optimizacion de politica con recompensa) especificas de tarea descritas en el paper asociado. Su interes radica en que expone el estado del modelo tras la adaptacion al dominio robotico pero antes del ajuste fino para tareas concretas, lo que lo hace util como base para investigacion y para desarrollos posteriores.

El modelo cuenta con 27.781.427.952 parametros (aproximadamente 27,8 mil millones) y un repositorio de 55,6 GB, lo que sugiere pesos en formato safetensors con precision bfloat16. La arquitectura corresponde a la familia Qwen3.5, implementada en la libreria transformers mediante la clase Qwen3_5ForConditionalGeneration, con capacidad de procesar entradas conjuntas de imagen y texto.

Su relevancia actual reside en la creciente demanda de modelos fundacionales para robotica que combinen comprension visual y razonamiento linguistico, y en que se distribuye bajo licencia Apache-2.0, lo que facilita su uso comercial y su integracion en pipelines de investigacion sin las restricciones habituales de otras licencias.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal Qwen3.5 (image-text-to-text), clase Qwen3_5ForConditionalGeneration |
| Parametros totales | 27.781.427.952 (aproximadamente 27,8 B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en bfloat16, safetensors) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors |
| Tamano del repositorio | 55,6 GB |
| Modelo base | Qwen/Qwen3.8-27B |
| Fase de entrenamiento | Midtraining (previo a SFT y GRPO) |
| Fecha de publicacion | 2026-12-04 |

## Arquitectura y entrenamiento

El modelo se apoya en la arquitectura Qwen3.5, un transformer multimodal disenado para tareas de image-text-to-text, y se inicializa desde Qwen/Qwen3.8-27B. La model card indica explicitamente que se trata de un checkpoint de midtraining: el modelo ha pasado por una fase de preentrenamiento intermedio orientada al dominio de la robotica, pero no ha recibido aun el ajuste fino supervisado (SFT) ni la optimizacion con recompensa (GRPO) que se aplican en las etapas posteriores del pipeline RoboAtom. Esto implica que el modelo conserva el conocimiento general del base y ha incorporado senal adicional del dominio robotico, sin estar especializado en tareas concretas.

No se dispone en la informacion proporcionada de detalles sobre el numero de tokens de entrenamiento, la composicion del dataset de midtraining, ni sobre el uso de tecnicas como RLHF o DPO en esta fase. El paper asociado (arXiv:2610.40207) es la referencia indicada por el autor para obtener esos detalles. Tampoco se documentan innovaciones tecnicas adicionales como decodificacion especulativa o atencion lineal en la informacion disponible.

## Capacidades

- Procesamiento conjunto de imagen y texto (pipeline image-text-to-text), adecuado para tareas que requieren interpretar escenas visuales junto con instrucciones en lenguaje natural.
- Generacion de texto y razonamiento linguistico heredados del modelo base Qwen3.8-27B.
- Comprension visual orientada a robotica, fruto de la fase de midtraining en el dominio.
- Soporte de conversacion multi-turno (etiqueta conversational en la model card).
- Compatibilidad con endpoints (endpoints_compatible), lo que facilita su despliegue como servicio.
- Capacidad de servir como base para ajuste fino posterior en tareas roboticas especificas.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible en la informacion proporcionada.
- Modo thinking, vision adicional o audio: no disponible salvo la entrada image-text-to-text indicada.

## Casos de uso

- Investigacion en robotica fundacional: el checkpoint de midtraining sirve como punto de partida reproducible para experimentar con fases de SFT y GRPO, permitiendo comparar el efecto de cada etapa del pipeline RoboAtom.
- Desarrollo de asistentes para manipulacion robotica: el modelo puede interpretar imagenes de escenas y generar instrucciones o descripciones textuales, util para prototipar interfaces de control de alto nivel antes de especializar el modelo.
- Anotacion y descripcion de escenas visuales: dado su pipeline image-text-to-text, puede emplearse para generar descripciones textuales de imagenes en dominios roboticos, como apoyo a la construccion de datasets.
- Base para ajuste fino en tareas de navegacion o percepcion: al estar entrenado en dominio robotico, reduce el coste de adaptacion frente a partir de un modelo generalista.
- Evaluacion comparativa de estrategias de midtraining: investigadores pueden usar este checkpoint para estudiar que conocimiento del dominio se adquiere antes del SFT y como afecta al rendimiento final.
- Despliegue en entornos de investigacion con licencia permisiva: la licencia Apache-2.0 permite integrarlo en proyectos academicos e industriales sin restricciones de uso comercial, siempre que se cite el paper.
- Prototipado de pipelines multimodales en transformers: la integracion con AutoProcessor y Qwen3_5ForConditionalGeneration facilita su uso en flujos existentes de Hugging Face.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bfloat16: aproximadamente 55,6 GB solo para los pesos, mas memoria adicional para el procesador multimodal, cache KV y activaciones; se recomienda un minimo de 64-80 GB de VRAM para inferencia comoda.
- GPU recomendadas: A100 80 GB, H100 80 GB o configuraciones multi-GPU para bfloat16 sin cuantizar.
- En GPU de consumo: no cabe en una RTX 4090 (24 GB) en bfloat16; requeriria cuantizacion a 8 o 4 bits, no documentada oficialmente en la informacion disponible.
- Opciones de despliegue: transformers (soporte nativo segun la model card); vLLM, llama.cpp, Ollama o TGI no se mencionan en la informacion disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Enfoque | Disponibilidad |
|---|---|---|---|---|---|
| RoboAtom-Midtrain-27B | 27,8 B | no disponible | Apache-2.0 | Robotica multimodal (midtraining) | Hugging Face |
| Qwen/Qwen3.8-27B (base) | 27 B (aproximado) | no disponible | no disponible en la informacion | Multimodal generalista | Hugging Face |
| Alternativas roboticas de tamano similar | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparacion con otros modelos roboticos de tamano comparable no puede completarse con la informacion proporcionada; se indica "no disponible" para esos campos.

## Limitaciones y advertencias

- Es un checkpoint de midtraining: no ha recibido SFT ni GRPO, por lo que su comportamiento en tareas concretas puede ser menos alineado que el de las versiones finales del pipeline RoboAtom.
- Riesgo de alucinacion inherente a los modelos generativos; no se documentan evaluaciones de fidelidad en la informacion disponible.
- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Longitud de contexto e idiomas soportados no documentados, lo que limita la planificacion de despliegues con requisitos especificos.
- Aunque la licencia es Apache-2.0, el autor solicita citar el paper arXiv:2610.40207 en caso de uso.
- No se documentan cuantizaciones oficiales; el uso en hardware de consumo requerira conversion propia y validacion.
- Al ser un modelo de dominio robotico, su rendimiento fuera de ese ambito puede ser inferior al del modelo base Qwen3.8-27B.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/InternRobotics/RoboAtom-Midtrain-27B
- Pagina del proyecto: https://internrobotics.github.io/RoboAtom/
- Repositorio GitHub: https://github.com/InternRobotics/RoboAtom
- Paper: https://arxiv.org/abs/2610.40207
- Dataset: https://huggingface.co/datasets/InternRobotics/RoboAtom
- Coleccion de modelos: https://huggingface.co/InternRobotics/RoboAtom
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
