# ambitionmagician/drbrentallenjensen-quantum-computing

## Resumen

`drbrentallenjensen-quantum-computing` es un modelo especializado en computacion cuantica publicado por el investigador independiente Dr. Brent Allen Jensen (Radical Blueprinting Research) bajo el identificador `ambitionmagician`. Se trata de un ajuste fino de HuggingFaceTB.SmolLM3-3B-Base con un adaptador especializado en conceptos de computacion cuantica (qubits, superposicion, entrelazamiento, puertas cuanticas, circuitos, correccion de errores y algoritmos como Shor y Grover), distribuido como GGUF cuantizado en Q4_K_M para su ejecucion local.

El modelo resuelve un nicho concreto: servir como asistente de estudio offline para estudiantes, docentes y profesionales que preparan cursos, entrevistas o preguntas tecnicas sobre computacion cuantica sin depender de servicios en la nube. Con 3.075.098.624 parametros en pesos completos y un repositorio de 1,9 GB, esta disenado para ejecutarse en hardware de consumo mediante llama.cpp u Ollama.

Su relevancia actual radica en ser un ejemplo de especializacion vertical de un modelo pequeno (SmolLM3-3B) con evidencia empirica limitada pero verificable: el autor reporta una mejora de F1 de 0,2636 a 0,3501 sobre un examen propio de 160 preguntas, aunque el propio autor advierte de que se trata de una demo educativa y no de un sistema fiable para uso productivo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivado de HuggingFaceTB.SmolLM3-3B-Base; arquitectura detallada del base no disponible en la informacion proporcionada) |
| Parametros totales | 3.075.098.624 |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GGUF Q4_K_M |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

El modelo parte de HuggingFaceTB.SmolLM3-3B-Base (3B parametros) al que se le ha fusionado un adaptador especializado en computacion cuantica, y el resultado se ha cuantizado a GGUF Q4_K_M. La informacion disponible no detalla la arquitectura interna del modelo base ni la naturaleza exacta del adaptador (LoRA, full fine-tuning u otro), por lo que esos datos deben considerarse no disponibles.

El entrenamiento se realizo con 6.000 pares de preguntas y respuestas sinteticas, mas 320 pares de validacion, durante 750 pasos (750/750), con una perdida final de entrenamiento de 0,306. El autor indica que un tema por modelo y que el dataset es variado, no plantillas repetitivas: reporta 0/0 de fuga verbatim y un Jaccard maximo de 4-gramas de prompt de 0,12. No se menciona uso de RLHF, DPO ni tecnicas de alineacion adicionales; tampoco se documenta decodificacion especulativa, atencion lineal ni innovaciones tecnicas especificas.

La unica metrica de evaluacion reportada es un examen propio de 160 preguntas sobre computacion cuantica, congelado antes del entrenamiento, en el que el modelo base obtiene F1 0,2636 y el modelo ajustado F1 0,3501 (delta +0,0865 en F1 medio por conjuntos de tokens). El criterio de aceptacion era delta >= +0,05 y el resultado se marca como PASS.

## Capacidades

- Generacion de texto en ingles sobre conceptos de computacion cuantica: qubits, superposicion, entrelazamiento, puertas cuanticas, circuitos, medicion, decoherencia, correccion de errores, algoritmos de Shor y Grover y metodos variacionales.
- Explicaciones pedagogicas en lenguaje llano: el autor sugiere pedir explicaciones simples, comparaciones entre opciones y recorridos guiados por ejemplos.
- Generacion de preguntas de estudio y simulacion de examenes: el modelo se presenta como companero de estudio para preparar cursos o entrevistas.
- Formulacion de preguntas tecnicas mejor dirigidas a investigadores en activo.
- Ejecucion 100% offline mediante llama.cpp u Ollama, sin dependencias de servicios en la nube.
- No se documenta soporte de tool calling, function calling, agentes, razonamiento multi-paso explicito, vision, audio ni modo de pensamiento.

## Casos de uso

- Estudio autonomo de conceptos basicos: un estudiante puede pedir explicaciones de superposicion o entrelazamiento en lenguaje llano y resolver dudas puntuales antes de un examen, aprovechando que el modelo esta afinado sobre un dominio acotado y se ejecuta sin conexion.
- Preparacion de entrevistas tecnicas: el modelo puede generar y responder preguntas tipicas sobre puertas cuanticas, circuitos, decoherencia y algoritmos, util como ensayo previo a entrevistas en roles de computacion cuantica.
- Asistencia docente fuera de linea: un profesor puede usarlo en aula o en entornos sin red para generar ejemplos, comparativas entre plataformas de hardware cuantico y preguntas de repaso.
- Generacion de material de estudio a partir de prompts: el modelo produce resumenes de un tema concreto (por ejemplo, correccion de errores) que el usuario puede revisar y contrastar con fuentes primarias.
- Apoyo en investigacion preliminar: formulacion de preguntas mas precisas y comprobacion de vocabulario basico antes de consultar a un investigador o revisar papers, sin pretender sustituir esa consulta.
- Despliegue en entornos sin conectividad: al ser un GGUF de 1,9 GB, puede ejecutarse en un portatil o un equipo de campo sin internet, util para formacion en ubicaciones con conectividad restringida.

## Benchmarks y rendimiento

| Evaluacion | Base (SmolLM3-3B-Base original) | Modelo ajustado | Delta |
|---|---|---|---|
| Examen propio de computacion cuantica (160 preguntas, F1 medio por token-set) | 0,2636 | 0,3501 | +0,0865 |

No se han publicado resultados de benchmarks externos (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. El unico dato de rendimiento procede de un examen interno disenado por el propio autor, no de un benchmark estandarizado de terceros.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1,9 GB en Q4_K_M para el archivo de pesos; con overhead de contexto y KV cache se recomienda al menos 2,5-3 GB de VRAM o memoria unificada.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM es suficiente, dado el tamano del modelo; GPUs de gama alta (A100, H100) son innecesarias y no aportan ventaja practica. Una RTX 4090 o similar ejecutaria el modelo con holgura.
- Compatibilidad con GPU de consumo: si, cabe en GPUs de consumo con 4 GB o mas de VRAM; tambien es ejecutable en CPU.
- Opciones de despliegue: Ollama (`ollama run ambitionmagician/drbrentallenjensen-quantum-computing`) y cualquier runner compatible con llama.cpp (`llama-cli -m quantum-computing-Q4_K_M.gguf`). No se documenta soporte especifico de vLLM o TGI.
- Latencia y throughput: no disponibles en la informacion proporcionada. El autor sugiere `-n 256` como longitud de generacion en el ejemplo de llama-cli.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en dominio | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| drbrentallenjensen-quantum-computing | 3,075B | No disponible | F1 0,3501 en examen interno de 160 preguntas | Apache-2.0 | GGUF en Hugging Face y Ollama |
| HuggingFaceTB.SmolLM3-3B-Base | 3,075B (aprox.) | No disponible en la informacion proporcionada | F1 0,2636 en el mismo examen interno | No disponible en la informacion proporcionada | Hugging Face |
| Modelos generalistas de 3B sin especializacion cuantica | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos suficientes en la informacion proporcionada para comparar con alternativas especializadas en computacion cuantica de terceros. La unica comparacion documentada es frente a su propio modelo base, con la mejora de F1 ya indicada.

## Limitaciones y advertencias

- Riesgo de alucinacion elevado: el propio autor advierte de que el modelo "puede ser fluido y estar equivocado". Es una demo educativa, no una fuente de referencia.
- Unica metrica de evaluacion interna: la mejora de F1 se midio sobre un examen propio de 160 preguntas generadas sinteticamente por el autor. El propio documento indica que el delta demuestra aprendizaje sobre esa distribucion sintetica, no dominio real de la materia.
- Idiomas: solo ingles; no se documenta soporte de castellano ni de otros idiomas.
- Longitud de contexto: no disponible en la informacion proporcionada; no debe asumirse una ventana amplia.
- Sesgos conocidos: no se documentan de forma especifica, pero al ser un ajuste sobre datos sinteticos generados por el autor, hereda posibles sesgos del modelo base y del dataset.
- Uso comercial: la licencia Apache-2.0 permite uso comercial, pero el autor recomienda explicitamente limitarlo a fines educativos o de estudio y verificar cualquier afirmacion relevante contra fuentes primarias.
- Afirmaciones sobre ventaja cuantica: el autor advierte de que deben etiquetarse como demostradas, en fase de laboratorio o especulativas.
- Ausencia de soporte de tool calling, agentes y multimodalidad: limitado a generacion de texto en el dominio cuantico.
- El modelo se distribuye con fines de demostracion gratuita; el autor vende versiones "Pro" de pago en Gumroad, lo que conviene tener en cuenta a la hora de valorar el modelo como producto.

## Enlaces

- Hugging Face: https://huggingface.co/ambitionmagician/drbrentallenjensen-quantum-computing
- Ollama: https://ollama.com/ambitionmagician/drbrentallenjensen-quantum-computing
- Modelo base: HuggingFaceTB.SmolLM3-3B-Base (referenciado en la model card; no se incluye URL explicita en la informacion proporcionada)
- Kit Pro del autor: https://drbrentallenjensen.gumroad.com
- Licencia Apache-2.0: https://www.apache.org/licenses/LICENSE-2.0 (referencia general de la licencia indicada en la model card)
