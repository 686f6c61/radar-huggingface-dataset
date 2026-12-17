# Amazon-FAR/stopwatch-policy-2b

## Resumen

StopWatch policy 2B es un modelo de politica para navegacion orientada a objetos (object-goal navigation) desarrollado por Amazon-FAR. Parte de Qwen/Qwen3-VL-2B-Instruct (revision 89644892e4d85e24eaac8bacfd4f463576704203) y se ha ajustado para leer observaciones RGB junto con un objetivo explicito y emitir acciones discretas de navegacion: Stop, Forward, Left y Right. Forma una pipeline junto al modelo de percepcion de 4B del mismo proyecto (stopwatch-perception-4b), que predice inventario semantico, visibilidad del objetivo y distancia al objetivo.

El modelo tiene 2.127.532.032 parametros en pesos bf16 con el layout estandar de `Qwen3VLForConditionalGeneration` y un tamano de repositorio de 4,3 GB. Su relevancia radica en que demuestra un enfoque de grounding de objetivo explicito combinado con un modelo de vision-lenguaje pequeno (2B) para tareas de navegacion en entornos simulados (Habitat-Lab), con resultados publicados en tres benchmarks de vocabulario abierto (OVON, MP3D-OV, HSSD-OV).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3-VL (vision-lenguaje, transformer multimodal), layout `Qwen3VLForConditionalGeneration` |
| Parametros totales | 2.127.532.032 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (la pipeline procesa las ultimas 128 frames por paso) |
| Tipos de cuantizacion | no disponible (pesos publicados en bf16 safetensors) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (bf16) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura Qwen3-VL de su base, Qwen/Qwen3-VL-2B-Instruct, y se carga con `AutoModelForImageTextToText` y `AutoProcessor` de transformers. Los pesos se mantienen en el layout estandar de Qwen3-VL, lo que facilita su integracion con el ecosistema transformers. La politica consume observaciones RGB y un objetivo explicito (goal grounding) y produce una de cuatro acciones discretas de navegacion.

El entrenamiento se realizo sobre trayectorias de exploracion de frontera de OVON, MP3D y HSSD, disponibles en el dataset Amazon-FAR/stopwatch-data. No se detallan en la informacion disponible el numero de tokens, la composicion exacta del dataset ni si se emplearon tecnicas de RLHF o DPO. La pipeline completa requiere que el modelo de percepcion emparejado realice un prefill completo de las ultimas 128 frames en cada paso.

## Capacidades

- Navegacion orientada a objetos: selecciona acciones discretas (Stop, Forward, Left, Right) a partir de observaciones RGB y un objetivo explicito.
- Grounding de objetivo: interpreta un objetivo en lenguaje natural y lo relaciona con la observacion visual.
- Razonamiento multimodal imagen-texto: hereda las capacidades de Qwen3-VL-2B-Instruct para procesar imagen y texto conjuntamente.
- Integracion en pipeline de percepcion-politica: trabaja junto a stopwatch-perception-4b, que aporta inventario semantico, visibilidad y distancia al objetivo.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible como capacidad general; el modelo esta especializado en el bucle de navegacion.
- Capacidades multilingues: no disponible.

## Casos de uso

- Navegacion autonomica en simulacion (Habitat-Lab): el modelo se usa dentro de la pipeline StopWatch para evaluar agentes que deben alcanzar un objeto objetivo en escenas 3D, con las acciones discretas y el criterio de exito (STOP con distancia geodesica inferior a 0,25 m) definidos en el paper.
- Investigacion en object-goal navigation: sirve como politica de referencia reproducible para comparar metodos de grounding de objetivo en los benchmarks OVON, MP3D-OV y HSSD-OV.
- Desarrollo de agentes roboticos simulados: al separar percepcion (4B) y politica (2B), permite iterar sobre la politica sin reentrenar el modulo de percepcion, reduciendo coste computacional en experimentos.
- Evaluacion de tecnicas de exploracion de frontera: el modelo se entreno con trayectorias de frontier exploration, por lo que es adecuado para estudiar como la politica decide cuando detenerse frente a seguir explorando.
- Prototipado de pipelines multimodales con transformers: al mantener el layout estandar de Qwen3-VL y cargarse con `AutoModelForImageTextToText`, se integra facilmente en flujos de experimentacion con Hugging Face.
- Base para fine-tuning en dominios de navegacion especificos: al estar bajo licencia Apache 2.0 y partir de un modelo de 2B, es viable reajustarlo para nuevos entornos o vocabularios de objetivos con recursos moderados.
- Generacion de datos sinteticos de navegacion: puede emplearse para rodar politicas en simulador y recoger trayectorias etiquetadas para entrenar otros modelos.

## Benchmarks y rendimiento

Resultados de la pipeline emparejada percepcion-politica en los benchmarks de vocabulario abierto limpios (criterio: STOP con distancia geodesica inferior a 0,25 m a cualquier punto de vista de instancia de una clase objetivo aceptada, medido sobre el navmesh del protocolo Stretch):

| Benchmark | Exitos / episodios | Tasa de exito |
|---|---|---|
| OVON val_unseen clean | 1606 / 2309 | 69,6% |
| MP3D-OV | 595 / 1193 | 49,9% |
| HSSD-OV | 988 / 1751 | 56,4% |

No se han publicado en la informacion disponible resultados de benchmarks estandar de lenguaje (MMLU, HumanEval, GSM8K) para este modelo.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 4,3 GB en bf16 para los pesos del modelo (2,13B parametros); en cuantizacion de 8 bits o 4 bits el requisito se reduce, aunque no se publican cuantizaciones oficiales.
- GPU recomendadas: no disponibles de forma especifica en la informacion; por tamano, cabe en GPUs consumer con 8 GB o mas de VRAM en bf16.
- Cabe en consumer GPU: si, en tarjetas como RTX 3060 12 GB, RTX 4070, RTX 4090, siempre que se anada memoria para el modelo de percepcion de 4B en la pipeline completa.
- Opciones de despliegue: transformers con `AutoModelForImageTextToText` y `AutoProcessor`; la pipeline completa requiere el codigo de amazon-far/stopwatch y Habitat-Lab. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles. La pipeline realiza prefill completo de las ultimas 128 frames en cada paso, lo que condiciona el coste por decision.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Amazon-FAR/stopwatch-policy-2b | 2,13B | no disponible | Politica de navegacion object-goal | Apache 2.0 | Hugging Face |
| Amazon-FAR/stopwatch-perception-4b | no disponible (4B por nombre) | no disponible | Percepcion (inventario, visibilidad, distancia) | no disponible | Hugging Face |
| Qwen/Qwen3-VL-2B-Instruct | 2B (clase) | no disponible | Vision-lenguaje general | no disponible en la informacion | Hugging Face |

No se dispone de datos de rendimiento de los modelos comparables en la informacion proporcionada, por lo que no se puede establecer una comparativa cuantitativa.

## Limitaciones y advertencias

- La model card esta marcada como "Draft model card", por lo que la documentacion puede estar incompleta o cambiar.
- El modelo esta especializado en navegacion object-goal en simulacion (Habitat-Lab); no es un modelo de proposito general y su uso fuera de ese dominio no esta validado.
- Requiere el codigo de la pipeline StopWatch para la construccion de prompts y la evaluacion; no funciona de forma aislada sin el modelo de percepcion emparejado.
- Los resultados de benchmarks corresponden a la pipeline completa (percepcion + politica), no solo a esta politica de 2B.
- Los subconjuntos "clean" excluyen fallos de anotacion y conjuntos de destino vacios o inalcanzables, lo que debe tenerse en cuenta al comparar con otros trabajos.
- No se dispone de informacion sobre sesgos, riesgo de alucinacion, idiomas soportados ni cuantizaciones oficiales.
- La licencia Apache 2.0 permite uso comercial, pero la dependencia del modelo base Qwen3-VL-2B-Instruct y de Habitat-Lab puede imponer condiciones adicionales que deben verificarse.

## Enlaces

- Hugging Face: https://huggingface.co/Amazon-FAR/stopwatch-policy-2b
- Modelo de percepcion emparejado: https://huggingface.co/Amazon-FAR/stopwatch-perception-4b
- Dataset de entrenamiento: https://huggingface.co/datasets/Amazon-FAR/stopwatch-data
- Repositorio de codigo: https://github.com/amazon-far/stopwatch
- Paper (arXiv): https://arxiv.org/abs/2610.23841
- Modelo base: https://huggingface.co/Qwen/Qwen3-VL-2B-Instruct
