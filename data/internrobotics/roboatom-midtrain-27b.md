# InternRobotics/RoboAtom-Midtrain-27B

## Resumen

RoboAtom-Midtrain-27B es un modelo multimodal de tipo image-text-to-text desarrollado por InternRobotics, derivado mediante ajuste del modelo base Qwen/Qwen3.8-27B. Se trata de la fase de *midtrain* del proyecto RoboAtom, un trabajo de investigacion (arXiv:2610.40207) orientado a la supervision de acciones atomicas a gran escala para aprendizaje de robots. El modelo se publica antes de las fases de SFT especifico de tarea y GRPO, por lo que representa un checkpoint intermedio del pipeline de entrenamiento del proyecto.

Con 27.781.427.952 parametros (aproximadamente 27,8 mil millones) y un tamano de repositorio de 55,6 GB en formato safetensors, el modelo esta pensado para tareas de robotica que combinan percepcion visual y generacion de texto o acciones. Su relevancia actual radica en que ofrece una base preentrenada en dominio robotico bajo licencia Apache-2.0, lo que facilita su reutilizacion y fine-tuning por parte de la comunidad investigadora.

La informacion disponible sobre el modelo es limitada: la model card es muy escueta y no detalla composicion del dataset, longitudes de contexto ni resultados de benchmarks. Los datos que faltan se indican explicitamente como "no disponible" a lo largo de esta ficha.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3_5 (clase `Qwen3_5ForConditionalGeneration`), multimodal image-text-to-text |
| Parametros totales | 27.781.427.952 (aproximadamente 27,8 B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; la model card usa bfloat16) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo pertenece a la familia Qwen3_5 y se carga mediante la clase `Qwen3_5ForConditionalGeneration` de la libreria transformers, con un procesador multimodal (`AutoProcessor`) que confirma su naturaleza image-text-to-text. El pipeline declarado en el Hub es `image-text-to-text`, lo que implica un codificador visual acoplado a un modelo de lenguaje generativo. No se dispone de detalles sobre el numero de capas, dimensiones ocultas, mecanismo de atencion ni si emplea alguna variante MoE; la metadata de parametros activos no esta presente, por lo que se asume un modelo denso, aunque no puede confirmarse con la informacion disponible.

En cuanto al entrenamiento, la model card indica unicamente que se trata de la fase de *midtrain* en dominio robotico del proyecto RoboAtom, previa a las fases de SFT especifico de tarea y GRPO (optimizacion de politica con refuerzo). El paper asociado, "RoboAtom: Large-scale Atomic-Action Supervision for Robot Learning" (arXiv:2610.40207), sugiere que el entrenamiento incorpora supervision de acciones atomicas a gran escala, pero no se proporcionan en la informacion disponible el numero de tokens, la composicion del dataset ni los detalles del proceso de RLHF/DPO. Tampoco se documentan innovaciones tecnicas concretas como decodificacion especulativa o atencion lineal.

## Capacidades

- Generacion de texto multimodal: el pipeline image-text-to-text indica soporte para entradas de imagen y texto y salida de texto.
- Razonamiento y generacion de codigo: no disponible de forma explicita en la informacion proporcionada; al derivar de Qwen3.8-27B es plausible, pero no se confirma.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible (el campo de idiomas del Hub no esta informado).
- Capacidades especiales: el modelo esta especializado en dominio robotico (tag `robotics`) y en supervision de acciones atomicas, segun el titulo del paper. No se documentan modos de pensamiento, audio ni otras modalidades.

## Casos de uso

- Investigacion en aprendizaje de robots: el modelo sirve como punto de partida para experimentos de supervision de acciones atomicas, ya que ha sido preentrenado en dominio robotico y puede fine-tunearse con SFT y GRPO segun el pipeline del proyecto RoboAtom.
- Fine-tuning especifico de tarea: al publicarse antes de las fases de SFT y GRPO, es adecuado para equipos que quieran aplicar su propio ajuste supervisado sobre una base ya adaptada al dominio robotico.
- Percepcion visual para manipulacion: al aceptar entradas de imagen y texto, puede emplearse para interpretar escenas y generar descripciones o instrucciones en tareas de manipulacion robotica.
- Generacion de instrucciones y planes en entornos simulados: el modelo puede producir texto condicionado por observaciones visuales, util en pipelines de planificacion de alto nivel.
- Evaluacion comparativa de metodos de midtraining: sirve como referencia para medir el efecto de distintas estrategias de SFT y RL sobre un mismo checkpoint base.
- Reproduccion de resultados del paper: al estar bajo Apache-2.0 y con enlaces a codigo y dataset, permite reproducir y extender los experimentos de RoboAtom.
- Integracion en pipelines de investigacion con transformers: la carga mediante `Qwen3_5ForConditionalGeneration` y `AutoProcessor` facilita su incorporacion en notebooks y scripts de evaluacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con 27,8 B parametros en bfloat16 (aproximadamente 2 bytes por parametro) se necesitan alrededor de 55-56 GB solo para los pesos, mas overhead de activaciones y cache KV; en cuantizacion de 8 bits rondaria los 28 GB y en 4 bits unos 14-15 GB, aunque no se han publicado cuantizaciones oficiales.
- GPU recomendadas: para bfloat16 completo, GPU de 80 GB como A100 o H100; para cuantizacion 8 bits, GPU de 40-48 GB como A100 40GB o L40S; para 4 bits, GPU de 24 GB como RTX 4090 o RTX 3090.
- Cabe en consumer GPU: si, en RTX 4090 (24 GB) o RTX 3090 (24 GB) con cuantizacion de 4 bits; en bfloat16 no cabe en GPU de consumo.
- Opciones de despliegue: transformers (metodo documentado en la model card); no se documentan soporte oficial para vLLM, llama.cpp, Ollama ni TGI, aunque al ser un modelo Qwen3_5 es probable la compatibilidad con vLLM, pero no esta confirmado.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Enfoque | Disponibilidad |
|---|---|---|---|---|---|
| RoboAtom-Midtrain-27B | 27,8 B | no disponible | Apache-2.0 | Robotica multimodal (midtrain) | Hugging Face |
| Qwen/Qwen3.8-27B (base) | 27 B (aproximado) | no disponible | no disponible en la informacion | LLM multimodal generalista | Hugging Face |
| Alternativas roboticas de ~27B | no disponible | no disponible | no disponible | Robotica | no disponible |

La comparativa se limita al modelo base Qwen/Qwen3.8-27B, del que RoboAtom-Midtrain-27B es un fine-tune en dominio robotico. No se dispone de datos de benchmarks ni de especificaciones detalladas de alternativas comparables en la informacion proporcionada, por lo que no es posible establecer una comparacion cuantitativa de rendimiento.

## Limitaciones y advertencias

- Es un checkpoint de *midtrain*: no ha pasado por SFT especifico de tarea ni por GRPO, por lo que su rendimiento en tareas finales sera inferior al de los modelos completos del proyecto RoboAtom.
- Sesgos conocidos: no disponible; al derivar de Qwen3.8-27B hereda los sesgos del modelo base, pero no se documentan.
- Riesgo de alucinacion: no se han publicado evaluaciones de fiabilidad; como todo modelo generativo, existe riesgo de alucinacion, especialmente en dominio robotico si se usa fuera de distribucion.
- Limitaciones de contexto o idioma: no disponible; no se informa la longitud de contexto ni los idiomas soportados.
- Restricciones de licencia: Apache-2.0 permite uso comercial y modificacion, con obligacion de mantener avisos de licencia y atribucion; se solicita citar el paper de RoboAtom.
- Caveats para produccion: el modelo no esta disenado para despliegue directo en produccion sin fine-tuning adicional; requiere hardware de alta gama (80 GB en bfloat16) o cuantizacion; la documentacion es escasa y no hay benchmarks publicados que permitan validar su rendimiento.
- El modelo tiene muy poca traccion en el Hub (36 descargas, 1 like en el momento de la consulta), lo que limita la evidencia comunitaria sobre su comportamiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/InternRobotics/RoboAtom-Midtrain-27B
- Pagina del proyecto: https://internrobotics.github.io/RoboAtom/
- Repositorio GitHub: https://github.com/InternRobotics/RoboAtom
- Paper (arXiv): https://arxiv.org/abs/2610.40207
- Dataset: https://huggingface.co/datasets/InternRobotics/RoboAtom
- Coleccion de modelos: https://huggingface.co/InternRobotics/RoboAtom
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
