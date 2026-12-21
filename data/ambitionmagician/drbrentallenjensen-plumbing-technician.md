# ambitionmagician/drbrentallenjensen-plumbing-technician

## Resumen

drbrentallenjensen-plumbing-technician es un modelo de lenguaje especializado en fontaneria, publicado por el autor independiente ambitionmagician (Dr. Brent Allen Jensen, Radical Blueprinting Research). Se trata de un fine-tune del modelo base HuggingFaceTB/SmolLM3-3B, con un adaptador especializado fusionado y cuantizado a GGUF Q4_K_M (aproximadamente 1,9 GB), disenado para responder preguntas sobre sistemas de fontaneria: suministro y drenaje, griferia, valvulas, calentadores de agua, presion, caudal, ventilacion, sifones y seguridad.

El modelo se presenta como una demo gratuita de un producto mayor (kits "Pro" de pago con una biblioteca de referencia consultable), orientada a ejecucion offline mediante Ollama o cualquier runner compatible con llama.cpp. Su relevancia es limitada pero clara: demuestra el patron de especializacion de un modelo pequeno (3B) mediante adaptadores y cuantizacion para dominios tecnicos concretos, con un caso de uso de estudio y consulta en campo sin conexion.

La informacion disponible es escasa: no hay datos publicados de arquitectura detallada, composicion del dataset, benchmarks estandar ni requisitos de hardware documentados mas alla del tamano del archivo GGUF.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base: SmolLM3-3B, transformer) |
| Parametros totales | no disponible (modelo base de 3B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF Q4_K_M |
| Idiomas soportados | ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

El modelo parte de HuggingFaceTB/SmolLM3-3B, un transformer de 3.000 millones de parametros, sobre el que el autor ha fusionado un adaptador especializado en fontaneria. El resultado se ha cuantizado a GGUF Q4_K_M, con un tamano de archivo de aproximadamente 1,9 GB. No se detalla en la informacion disponible el metodo de fine-tuning (LoRA, QLoRA, full fine-tune), la composicion del dataset ni si hubo etapas de RLHF o DPO.

El autor publica una "receipt" de evaluacion: en un examen held-out de 160 preguntas de fontaneria, el F1 medio por conjunto de tokens pasa de 0,3363 en el modelo base a 0,9578 en el modelo ajustado (delta +0,6215). El propio autor advierte que se trata de ejercicios sinteticos con plantillas, que 56 de las 160 preguntas selladas aparecen literalmente en el conjunto de entrenamiento (ciclo de conceptos) y que las plantillas de respuesta se repiten; por tanto, la mejora demuestra aprendizaje de plantillas y drills, no dominio real de la materia.

## Capacidades

- Generacion de texto en ingles sobre conceptos de fontaneria: suministro, drenaje, griferia, valvulas, calentadores de agua, presion, caudal, ventilacion, sifones y dimensionado basico.
- Resolucion de problemas de presion, caudal, porcentajes y tasas.
- Explicacion de conceptos de forma sencilla, comparacion de opciones y recorrido de ejemplos resueltos.
- Soporte de estudio: cuestionarios de repeticion previos a examenes y redaccion de preguntas para consultar a un fontanero con licencia.
- Ejecucion offline mediante Ollama o llama.cpp, sin nube ni cuenta.
- No se documenta soporte de tool calling, function calling, agentes, razonamiento multi-paso, vision, audio ni modo de pensamiento.

## Casos de uso

- Estudio para examenes de fontaneria: el modelo puede generar preguntas tipo test y explicar conceptos de presion, caudal y dimensionado, util como companero de repaso offline.
- Consulta en campo sin conexion: al ejecutarse en local con Ollama, permite describir un sintoma y obtener una orientacion inicial en lugares sin cobertura.
- Preparacion de preguntas para un profesional: ayuda a redactar una descripcion clara del problema y las preguntas pertinentes antes de llamar a un fontanero con licencia.
- Apoyo formativo en cursos tecnicos: explicar de forma sencilla como encaja un sistema de fontaneria (suministro, drenaje, ventilacion, sifones) y comparar dos opciones de diseno.
- Ejercicios de calculo: resolver problemas de presion, caudal, porcentajes y tasas con ejemplos resueltos paso a paso.
- Prototipado de asistentes de nicho: servir como base para desarrolladores que quieran evaluar el patron de especializacion de un modelo de 3B con adaptador y cuantizacion GGUF en un dominio vertical.
- Demo educativa de despliegue local: ilustrar como un modelo pequeno cuantizado a Q4_K_M (1,9 GB) puede ejecutarse en hardware modesto para tareas acotadas.

## Benchmarks y rendimiento

| Evaluacion | Modelo base | Modelo ajustado | Delta |
|---|---|---|---|
| Examen de fontaneria held-out (160 preguntas), F1 medio por conjunto de tokens | 0,3363 | 0,9578 | +0,6215 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. La unica metrica reportada es la del examen sintetico descrito, con la advertencia del autor de que 56 de las 160 preguntas selladas aparecen literalmente en entrenamiento y las plantillas de respuesta se repiten.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1,9 GB en GGUF Q4_K_M (tamano del archivo); el consumo real depende del runner y del contexto configurado.
- GPU recomendadas: no disponible; por tamano, el modelo es apto para GPU de consumo.
- Cabe en GPU de consumo: si, previsiblemente en cualquier GPU con 2-4 GB de VRAM libre o mas, y tambien en CPU mediante llama.cpp.
- Opciones de despliegue: Ollama (`ollama run ambitionmagician/drbrentallenjensen-plumbing-technician`), llama.cpp y cualquier runner compatible con GGUF.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye comparativas con otros modelos especializados en fontaneria ni con alternativas de la misma categoria. Como referencia estructural, el modelo base es HuggingFaceTB/SmolLM3-3B (licencia Apache-2.0, 3B parametros, ingles), pero no se dispone de datos comparativos de rendimiento frente a el mas alla del examen sintetico reportado.

## Limitaciones y advertencias

- El propio autor advierte que es un modelo pequeno de demo que "puede ser fluido y estar equivocado"; cualquier dato critico debe verificarse contra fuentes primarias.
- Es una ayuda de estudio, no instruccion de fontaneria con licencia: deben seguirse el codigo adoptado y la autoridad competente (AHJ), las licencias, las instrucciones del fabricante y las normas de seguridad.
- La mejora reportada en el examen sintetico demuestra aprendizaje de plantillas y drills, no dominio real de la materia; 56 de 160 preguntas selladas aparecen literalmente en entrenamiento.
- Solo soporta ingles; no hay soporte multilingue documentado.
- Riesgo de alucinacion relevante en un dominio tecnico y de seguridad como la fontaneria.
- Licencia Apache-2.0: permite uso comercial, pero sin garantias; el modelo se distribuye tal cual.
- Sin datos publicados de contexto maximo, sesgos conocidos ni evaluaciones independientes.
- Descargas y likes en Hugging Face: 0 en el momento de la consulta; el modelo es una demo sin adopcion documentada.

## Enlaces

- Hugging Face: https://huggingface.co/ambitionmagician/drbrentallenjensen-plumbing-technician
- Ollama: https://ollama.com/ambitionmagician/drbrentallenjensen-plumbing-technician
- Kits Pro del autor (Gumroad): https://drbrentallenjensen.gumroad.com
- Modelo base: https://huggingface.co/HuggingFaceTB/SmolLM3-3B
