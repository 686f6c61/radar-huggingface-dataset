# adidukrembzuai/MedChain-R1-4B

## Resumen

MedChain-R1-4B es un modelo vision-lenguaje de 4.539 millones de parametros (4,54B) desarrollado por el autor adidukrembzuai y construido sobre Qwen3.5-4B. Su tarea principal es el grounding secuencial de imagenes medicas: recibe una secuencia corta de imagenes clinicas junto con una pregunta y devuelve una caja delimitadora en coordenadas de pixel, precedida de una racionalizacion clinica. El modelo esta especializado en radiologia, resonancia magnetica (MRI) y tomografia computarizada (CT), y cubre ocho tareas del benchmark MedSG-Bench y diez modalidades de imagen.

La relevancia del modelo reside en su enfoque de supervision: en lugar de entrenar solo con la respuesta correcta, se entrena con cadenas de razonamiento clinico (deliberative chain-of-thought, dCoT-SFT) sobre el corpus MedChain, que contiene 182.573 racionalizaciones filtradas. Posteriormente se aplica GRPO con una recompensa basada en IoU y formato. El resultado es un modelo de 4B que supera en mIoU y Acc@0.5 a MedSeq-Grounder de 7B en la media del benchmark, lo que demuestra que la supervision de razonamiento puede compensar una diferencia de escala.

El modelo se publica bajo licencia Apache 2.0, con pesos en safetensors y compatibilidad con transformers y endpoints. Su tamano contenido permite desplegarlo en hardware de gama alta de consumo, lo que resulta relevante para entornos clinicos con recursos limitados que necesitan capacidades de localizacion visual medica.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-lenguaje transformer (base Qwen3.5-4B) |
| Parametros totales | 4.539.265.536 (4,54B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors |
| Modalidad de entrada | Imagen-texto (image-text-to-text) |
| Modelo base | Qwen/Qwen3.5-4B |
| Tamano del repositorio | 9,1 GB |
| Tareas cubiertas | 8 tareas de MedSG-Bench, 10 modalidades de imagen |
| Datasets de entrenamiento | adidukrembzuai/MedChain-R1-data, MedSG-Bench/MedSG-Bench |

## Arquitectura y entrenamiento

MedChain-R1-4B parte de Qwen3.5-4B, un modelo vision-lenguaje multimodal, y se especializa mediante un pipeline de dos fases. La primera fase, denominada dCoT-SFT (deliberative chain-of-thought supervised fine-tuning), entrena al modelo sobre el corpus MedChain, compuesto por 182.573 racionalizaciones filtradas que cubren las ocho tareas de MedSG-Bench y diez modalidades de imagen. Cada racionalizacion se genera en dos pasos: un VLM medico (FlemingVL-38B) redacta una explicacion tipo caption, y un refinador multimodal (Qwen3.5-397B-A17B) reexamina las imagenes, la pregunta y la caja anotada para producir una explicacion condicionada por la caja con razonamiento cruzado entre imagenes explicito. La segunda fase aplica GRPO (Group Relative Policy Optimization) con una recompensa combinada de IoU y formato, aunque el paper indica que esta fase aporta solo +0,37 mIoU tras el dCoT-SFT.

La innovacion tecnica principal es la supervision de razonamiento como mecanismo para mejorar el grounding: el modelo primero escribe una racionalizacion en etiquetas think y despues emite la caja en el formato de respuesta. Los hallazgos del paper muestran que forzar una respuesta inmediata reduce el mIoU en 2,9 puntos, y condicionar el modelo con una racionalizacion de otra tarea lo reduce en 12,2 puntos, lo que evidencia que la calidad y pertinencia del contexto de razonamiento condicionan directamente la precision de la localizacion.

## Capacidades

- Grounding secuencial de imagenes medicas: localiza hallazgos en secuencias de imagenes y devuelve cajas delimitadoras en coordenadas de pixel.
- Razonamiento clinico con cadena de pensamiento: genera una racionalizacion explicita antes de la respuesta, usando etiquetas think.
- Grounding de diferencias de imagen (IDG): tareas de diferencia registrada (RDG) y no registrada (NRDG).
- Grounding de consistencia de imagen (ICG): multi-vista (MV), seguimiento de objetos (OT), concepto (VCG), parche (VPG), cross-modal (CMG) y referring (RG).
- Procesamiento multi-imagen: maneja secuencias de imagenes como entrada.
- Modalidades cubiertas: radiologia, MRI y CT, entre las diez modalidades del benchmark.
- Generacion de texto conversacional en el contexto de la tarea de grounding.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponibles en la informacion proporcionada.

## Casos de uso

- Localizacion de nodulos en estudios comparativos: el modelo recibe dos imagenes (estudio previo y actual) y una pregunta clinica, identifica el nuevo nodulo y devuelve su caja delimitadora. Es adecuado porque su entrenamiento en tareas de diferencia registrada y no registrada le permite razonar sobre cambios entre imagenes antes de localizar.

- Seguimiento de lesiones en series temporales: en tareas de object tracking, el modelo localiza la misma estructura o lesion a lo largo de una secuencia de imagenes, lo que resulta util para monitorizar la evolucion de un hallazgo en estudios de seguimiento.

- Grounding cross-modal entre modalidades: permite localizar una estructura identificada en una modalidad (por ejemplo, CT) y referenciarla en otra (por ejemplo, MRI), gracias a su entrenamiento en la tarea CMG del benchmark.

- Asistencia a radiologos en la revision de informes: el modelo genera una racionalizacion clinica que explica por que localiza un hallazgo en una region concreta, lo que facilita la verificacion humana de la prediccion y sirve como apoyo documental.

- Anotacion asistida de datasets medicos: con un mIoU medio de 74,96 en MedSG-Bench, el modelo puede preanotar cajas delimitadoras en imagenes medicas para que un especialista las revise, reduciendo el coste de crear corpus de entrenamiento.

- Investigacion en razonamiento visual medico: el modelo permite estudiar como la supervision de cadena de pensamiento afecta al grounding, ya que su diseno separa explicitamente la fase de razonamiento de la fase de localizacion.

- Despliegue en entornos con recursos limitados: al ser un modelo de 4B con pesos en safetensors y licencia Apache 2.0, puede ejecutarse en infraestructura de gama alta de consumo, lo que facilita prototipos en hospitales o laboratorios sin clústeres dedicados.

## Benchmarks y rendimiento

Resultados en MedSG-Bench (9.630 preguntas de test), expresados como mIoU / Acc@0.5 en porcentaje. IDG: diferencia registrada (RDG) y no registrada (NRDG). ICG: multi-vista (MV), seguimiento de objetos (OT), concepto (VCG), parche (VPG), cross-modal (CMG) y referring (RG).

| Grupo | Modelo | Tamano | RDG | NRDG | MV | OT | VCG | VPG | CMG | RG | Media |
|---|---|---|---|---|---|---|---|---|---|---|---|
| General | Qwen2.5-VL | 72B | 4,37 / 2,60 | 3,46 / 0,80 | 7,22 / 2,78 | 13,11 / 7,70 | 10,33 / 3,50 | 26,45 / 6,30 | 16,32 / 7,00 | 20,19 / 14,10 | 13,35 / 6,12 |
| General | InternVL3 | 78B | 0,20 / 0,00 | 0,53 / 0,00 | 6,35 / 2,43 | 13,03 / 8,00 | 3,57 / 0,90 | 11,81 / 2,50 | 3,34 / 0,85 | 12,76 / 8,10 | 6,44 / 2,90 |
| General | LLaVA-OneVision | 72B | 2,58 / 0,80 | 2,87 / 0,90 | 11,74 / 1,39 | 9,61 / 2,30 | 10,95 / 3,30 | 32,38 / 20,30 | 16,24 / 5,40 | 15,43 / 6,68 | 13,21 / 5,18 |
| General | Migician | 7B | 15,26 / 7,80 | 14,49 / 6,10 | 18,16 / 7,84 | 21,38 / 14,90 | 14,23 / 7,20 | 28,87 / 13,70 | 21,41 / 12,15 | 25,30 / 18,02 | 20,29 / 11,39 |
| General | Qwen3.5 (zero-shot) | 27B | 0,00 / 0,00 | 0,00 / 0,00 | 8,48 / 4,88 | 28,39 / 24,50 | 0,25 / 0,00 | 2,50 / 0,20 | 0,25 / 0,00 | 0,82 / 0,00 | 4,42 / 3,15 |
| Medico | HuatuoGPT-Vision | 34B | 1,44 / 0,00 | 2,15 / 0,00 | 9,41 / 1,65 | 13,25 / 8,30 | 6,43 / 0,70 | 14,53 / 1,40 | 10,60 / 2,60 | 8,60 / 1,75 | 8,57 / 2,09 |
| Medico | MedGemma | 27B | 0,01 / 0,00 | 0,06 / 0,00 | 5,29 / 2,26 | 22,26 / 16,10 | 2,27 / 0,00 | 3,11 / 0,30 | 2,92 / 0,35 | 5,35 / 0,61 | 4,94 / 2,14 |
| Medico | MedGRPO-7B-RL | 7B | 0,09 / 0,00 | 0,06 / 0,00 | 3,68 / 1,48 | 17,63 / 15,00 | 4,57 / 0,40 | 18,44 / 1,20 | 0,78 / 0,15 | 9,31 / 3,37 | 6,27 / 2,45 |
| Medico | MedSeq-Grounder | 7B | 83,29 / 93,20 | 83,72 / 94,10 | 55,03 / 60,19 | 62,10 / 67,20 | 74,11 / 82,60 | 85,25 / 98,80 | 78,77 / 82,75 | 60,43 / 65,59 | 72,55 / 79,71 |
| Ours | MedChain-R1 (dCoT-SFT) | 4B | 82,86 / 93,30 | 81,30 / 91,20 | 54,01 / 58,97 | 64,77 / 71,00 | 70,64 / 78,80 | 90,21 / 99,70 | 83,39 / 87,00 | 69,67 / 79,28 | 74,96 / 82,37 |
| Ours | MedChain-R1 (+GRPO) | 4B | 83,82 / 94,50 | 83,21 / 92,70 | 54,80 / 59,93 | 67,90 / 76,20 | 66,09 / 72,10 | 89,43 / 99,80 | 83,59 / 87,55 | 70,72 / 80,30 | 75,32 / 82,89 |

Hallazgos adicionales del paper: dCoT-SFT alcanza 74,96, 76,60 y 77,24 mIoU a 4B, 9B y 27B respectivamente; el modelo de 27B mejora al mejor modelo previo en 4,69 mIoU y 5,49 Acc@0.5. Frente a un modelo de 4B entrenado solo con respuesta, dCoT-SFT mejora el mIoU en 3,56 (IC 95%: 3,13–4,00), con incrementos de 14,7–16,1 en difference grounding y de 6,5 en object tracking, pero con retrocesos de 2,2 a 3,2 en multi-view, patch y referring.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada. Como referencia orientativa, un modelo de 4,54B en precision completa (fp16) requiere aproximadamente 9 GB solo para pesos, cantidad que aumenta con el contexto y las imagenes de entrada.
- GPU recomendadas: no disponibles en la informacion proporcionada. Por tamano, cabria esperar funcionamiento en GPUs de gama alta de consumo con suficiente VRAM, aunque el fabricante no lo especifica.
- Cabe en GPU de consumo: no confirmado en la informacion disponible; el tamano del modelo (4,54B) lo hace plausible en GPUs de consumo con VRAM suficiente, pero no hay datos oficiales.
- Opciones de despliegue: compatible con transformers y endpoints segun los tags del repositorio. No se especifican integraciones con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | mIoU medio (MedSG-Bench) | Acc@0.5 media | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| MedChain-R1-4B | 4,54B | No disponible | 74,96 (SFT) / 75,32 (+GRPO) | 82,37 / 82,89 | Apache 2.0 | Hugging Face |
| MedSeq-Grounder | 7B | No disponible | 72,55 | 79,71 | No disponible | No disponible en la informacion |
| MedGRPO-7B-RL | 7B | No disponible | 6,27 | 2,45 | No disponible | No disponible en la informacion |
| MedGemma | 27B | No disponible | 4,94 | 2,14 | No disponible | No disponible en la informacion |

MedChain-R1-4B supera a MedSeq-Grounder (7B) en la media del benchmark pese a tener aproximadamente la mitad de parametros, y supera ampliamente a modelos medicos de mayor tamano como MedGemma (27B) y MedGRPO-7B-RL (7B) en las tareas de grounding evaluadas.

## Limitaciones y advertencias

- El rendimiento es dependiente de la tarea: frente a un modelo de 4B entrenado solo con respuesta, el dCoT-SFT retrocede entre 2,2 y 3,2 puntos de mIoU en multi-view, patch y referring, por lo que no es uniformemente superior en todas las tareas.
- La calidad de la prediccion depende del contexto de razonamiento: forzar una respuesta inmediata reduce el mIoU en 2,9 puntos, y usar una racionalizacion de otra tarea lo reduce en 12,2 puntos. En produccion es necesario garantizar que el modelo genere su propia racionalizacion pertinente.
- La fase GRPO aporta una mejora marginal (+0,37 mIoU en el benchmark de 4B) con efectos dependientes de la tarea, por lo que no debe esperarse una ganancia sustancial de la version con RL.
- El modelo esta especializado en grounding de imagenes medicas; no se documentan capacidades generales de conversacion, codigo, matematicas ni tool calling.
- No se han publicado datos sobre sesgos, riesgo de alucinacion en dominios fuera del grounding ni comportamiento multilingue.
- Uso clinico: se trata de un modelo de investigacion; no se documenta validacion regulatoria ni uso diagnostico aprobado. Cualquier aplicacion clinica requiere supervision de profesionales sanitarios.
- La licencia Apache 2.0 permite uso comercial, pero no se especifican restricciones adicionales sobre datos medicos ni sobre el corpus MedChain.
- No se dispone de informacion sobre la longitud de contexto soportada, lo que limita la planificacion de despliegues con secuencias de imagenes largas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/adidukrembzuai/MedChain-R1-4B
- Modelo de 9B: https://huggingface.co/adidukrembzuai/MedChain-R1-9B
- Dataset MedChain-R1-data: https://huggingface.co/datasets/adidukrembzuai/MedChain-R1-data
- Dataset MedSG-Bench: https://huggingface.co/datasets/MedSG-Bench/MedSG-Bench
- Paper (arXiv): https://arxiv.org/abs/2611.00041
- Codigo (GitHub): https://github.com/adinathdukre/MedChain-R1
- Modelo base Qwen3.5-4B: https://huggingface.co/Qwen/Qwen3.5-4B
