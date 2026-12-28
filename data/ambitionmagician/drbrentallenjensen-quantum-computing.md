# ambitionmagician/drbrentallenjensen-quantum-computing

## Resumen
`ambitionmagician/drbrentallenjensen-quantum-computing` es un modelo especializado en computacion cuantica distribuido en formato GGUF y derivado de `HuggingFaceTB/SmolLM3-3B-Base` (3.075.098.624 de parametros). Lo publica el autor ambitionmagician (atribuido en la model card a Dr. Brent Allen Jensen, investigador independiente de Radical Blueprinting Research) como version demo gratuita de una supuesta linea de kits "Pro". El objetivo declarado es responder de forma concisa sobre qubits, superposicion, entrelazamiento, puertas cuanticas, circuitos, medicion, decoherencia, correccion de errores, algoritmos de Shor y Grover y metodos variacionales, ejecutandose en local sin servicios en la nube.

El modelo se ofrece como una cuantizacion Q4_K_M de un modelo base de 3B al que se ha fusionado un adaptador especializado. La model card declara un ajuste sobre 6.000 pares de pregunta-respuesta sinteticos de entrenamiento y 320 de validacion, 750/750 pasos y una perdida final de entrenamiento de 0,306, con una mejora de F1 de 0,2636 a 0,3501 en un examen interno de 160 preguntas. Su relevancia es limitada pero practica: ocupa unos 1,9 GB, funciona en hardware de consumo y sirve como ejemplo de especializacion mediante adaptadores fusionados y cuantizacion GGUF orientada a uso offline.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de SmolLM3-3B-Base; detalles especificos no disponibles) |
| Parametros totales | 3.075.098.624 |
| Parametros activos | No aplica (el modelo base no se declara como MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q4_K_M (GGUF) |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (tamano del repo: 1,9 GB) |

## Arquitectura y entrenamiento
El modelo parte de `HuggingFaceTB/SmolLM3-3B-Base`, un transformer decoder-only de 3.075.098.624 de parametros, y se distribuye como un adaptador de especializacion fusionado en el modelo base y posteriormente cuantizado a GGUF Q4_K_M. La model card no detalla la configuracion interna de capas, atencion, dimension oculta ni posicionamiento; toda esa informacion queda "no disponible" a nivel de esta ficha, y habria que consultar la del modelo base para conocerla.

El entrenamiento declarado utiliza datos sinteticos variados (no plantillas repetitivas): 6.000 pares de pregunta-respuesta de entrenamiento y 320 de validacion, con 750/750 pasos y una perdida final de entrenamiento de 0,306. No se mencionan datos de RLHF ni DPO. El autor reporta una evaluacion sellada sobre 160 preguntas de un examen de computacion cuantica con un F1 medio de conjunto de tokens que pasa de 0,2636 en el modelo base a 0,3501 en el ajustado (delta de +0,0865), y afirma que la fuga literal es 0/0 y que la Jaccard maxima de 4-gramas del prompt es 0,12. El propio autor advierte que este delta demuestra aprendizaje sobre esa distribucion sintetica y no dominio real de la materia. El formato de prompt indicado es `### Instruction:` / `### Response:`.

## Capacidades
- Generacion de texto en ingles orientada a explicaciones concisas de conceptos de computacion cuantica: qubits, superposicion, entrelazamiento, puertas, circuitos, medicion, decoherencia y correccion de errores.
- Explicacion de algoritmos: Shor, Grover y metodos variacionales, segun la model card.
- Comparacion de plataformas de hardware cuantico y apoyo a estudio, preparacion de entrevistas o formulacion de preguntas para investigadores.
- Generacion de ejemplos guiados y uso como apoyo de estudio tipo tutor o sistema de cuestionarios.
- Ejecucion totalmente offline en local, sin nube ni registro.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: solo ingles.
- Capacidades especiales (modo pensamiento, vision, audio): no disponibles.

## Casos de uso
- Apoyo de estudio para asignaturas de computacion cuantica: el modelo puede explicar de forma concisa superposicion, entrelazamiento o decoherencia a partir de preguntas en lenguaje natural, con respuestas breves adecuadas para repaso offline.
- Preparacion de entrevistas tecnicas: sirve para lanzar preguntas sobre qubits, puertas y algoritmos y obtener respuestas de referencia rapidas, sin depender de conexion.
- Ensayo de preguntas para investigadores: dado un tema concreto (por ejemplo, correccion de errores o ventaja de Grover), el modelo ayuda a redactar preguntas mas precisas que luego se validan con fuentes primarias.
- Comparacion inicial de plataformas cuanticas: como primer borrador de pros y contras entre tecnologias de qubits, siempre con verificacion posterior por la tendencia a la alucinacion del modelo.
- Entorno de aprendizaje sin conectividad: al occupy unos 1,9 GB en GGUF Q4_K_M, puede ejecutarse en un portatil con llama.cpp u Ollama en aviones, zonas rurales o laboratorios aislados.
- Prototipado de asistentes locales especializados: util como base para probar pipelines de generacion offline con formato `### Instruction:` / `### Response:` en aplicaciones de nicho educativo.
- Documentacion de apoyo para talleres introductorios: permite generar borradores de explicaciones para guiones de clase que el docente revisa y corrige antes de publicar.

## Benchmarks y rendimiento
La model card solo reporta una evaluacion interna del autor, no benchmarks publicos estandar (MMLU, HumanEval, GSM8K, etc. no aparecen). Los datos declarados son:

| Metrica | Modelo base | Modelo ajustado | Delta |
|---|---|---|---|
| F1 medio de conjunto de tokens en examen interno de 160 preguntas de computacion cuantica | 0,2636 | 0,3501 | +0,0865 |

No se han publicado resultados de benchmarks estandar en la informacion disponible.

## Requisitos de hardware
- VRAM estimada para inferencia en Q4_K_M: aproximadamente 2 a 2,5 GB considerando pesos (1,9 GB) y cache de contexto, segun la longitud efectiva de contexto utilizada; los valores exactos no estan disponibles.
- GPU recomendadas: no hay recomendaciones del autor; por tamano, cabe con holgura en cualquier GPU consumer con 4 GB o mas de VRAM (por ejemplo, GTX 1650 de 4 GB, RTX 3050, RTX 4060, RTX 4090) y tambien en Apple Silicon.
- Cabe en GPU consumer: si, practicamente en cualquier GPU moderna con 4 GB o mas de VRAM; tambien puede ejecutarse en CPU.
- Opciones de despliegue: llama.cpp (`llama-cli`, `llama-server`), Ollama (`ollama run ambitionmagician/drbrentallenjensen-quantum-computing`) y cualquier runner compatible con GGUF; vLLM y TGI no estan indicados explicitamente para este artefacto.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ambitionmagician/drbrentallenjensen-quantum-computing | 3.075.098.624 | No disponible | Especialista en computacion cuantica, GGUF Q4_K_M | Apache-2.0 | Hugging Face y Ollama |
| HuggingFaceTB/SmolLM3-3B-Base | 3B | No disponible en esta ficha | Modelo base generalista en ingles | Apache-2.0 (segun el repositorio base, por confirmar) | Hugging Face |
| Otros especialistas GGUF de 3B en nichos tecnicos | No disponible | No disponible | Especializacion por adaptador fusionado | Variable | Variable |

## Limitaciones y advertencias
- Riesgo de alucinacion elevado: el propio autor indica que el modelo "puede ser fluido y equivocado" y que es solo una ayuda de estudio y educativa.
- La mejora medida (F1 de 0,2636 a 0,3501) procede de un examen interno sobre distribucion sintetica; no demuestra dominio real de la materia ni equivalencia con benchmarks publicos.
- Sesgos conocidos: no se documentan sesgos especificos, pero al derivar de un modelo base en ingles y de datos sinteticos puede arrastrar sesgos del base y de la generacion sintetica; no disponible mas detalle.
- Idioma: solo ingles; no hay soporte declarado de castellano ni de otros idiomas.
- Contexto: la longitud de contexto no esta declarada en la informacion disponible, lo que impide garantizar conversaciones largas o documentos extensos.
- Licencia Apache-2.0, permisiva para uso comercial, pero el autor califica el modelo como demo educativa y remite a kits "Pro" de pago para un especialista mayor; conviene revisar los terminos de los kits si se pretende integracion comercial.
- Las afirmaciones sobre ventaja cuantica y aplicaciones deben etiquetarse como demostradas, de laboratorio o especulativas, segun la propia model card.
- El modelo se distribuye solo en GGUF Q4_K_M; no hay variantes en safetensors ni otras cuantizaciones disponibles en la informacion proporcionada, lo que limita el ajuste fino posterior.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/ambitionmagician/drbrentallenjensen-quantum-computing
- Demo en Ollama: https://ollama.com/ambitionmagician/drbrentallenjensen-quantum-computing
- Modelo base: https://huggingface.co/HuggingFaceTB/SmolLM3-3B-Base
- Kits "Pro" del autor: https://drbrentallenjensen.gumroad.com
