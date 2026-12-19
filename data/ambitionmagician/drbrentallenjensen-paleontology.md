# ambitionmagician/drbrentallenjensen-paleontology

## Resumen

Paleontology specialist (demo) es un modelo de generacion de texto en ingles afinado a partir de HuggingFaceTB/SmolLM3-3B, desarrollado por el investigador independiente Dr. Brent Allen Jensen (Radical Blueprinting Research). Su proposito es responder preguntas sobre fosiles, vida antigua y tiempo geologico en un entorno completamente offline, sin necesidad de nube ni cuenta de usuario.

Se distribuye como un archivo GGUF cuantizado en Q4_K_M de aproximadamente 1,9 GB, lo que permite ejecutarlo en hardware modesto mediante Ollama o cualquier runtime compatible con llama.cpp. Segun la model card, el autor fusiono un adaptador especializado de paleontologia sobre el modelo base y reporta una mejora de +0,6974 de F1 medio por conjunto de tokens sobre el modelo base en un examen propio de paleontologia con ejercicios plantillados en distribucion.

El modelo se presenta explicitamente como una demo gratuita de un kit "Pro" de mayor tamano que el autor comercializa aparte. Es relevante como ejemplo de especializacion de bajo coste sobre un modelo pequeno de 3B, orientada a uso educativo y de campo sin conectividad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de SmolLM3-3B; detalles internos no disponibles) |
| Parametros totales | Aproximadamente 3B (heredados del modelo base SmolLM3-3B) |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GGUF Q4_K_M (unica cuantizacion publicada) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

El modelo parte de HuggingFaceTB.SmolLM3-3B, un transformer de aproximadamente 3.000 millones de parametros, y le incorpora un adaptador especializado de paleontologia que el autor fusiona en los pesos finales antes de cuantizar a GGUF Q4_K_M. No se dispone de informacion sobre el numero de tokens de entrenamiento del adaptador, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO.

La unica metrica de entrenamiento publicada es un "recibo de examen sellado": una mejora de +0,6974 de F1 medio por conjunto de tokens sobre el modelo base en un examen de paleontologia propio, compuesto por ejercicios plantillados en distribucion. El propio autor advierte que una puntuacion en ejercicios de entrenamiento no constituye garantia de rendimiento en campo. No se documentan innovaciones tecnicas adicionales como decodificacion especulativa o atencion lineal.

## Capacidades

- Generacion de texto en ingles sobre temas de paleontologia: identificacion de fosiles, vida antigua, extinciones, evolucion y tiempo geologico.
- Explicacion de conceptos a distintos niveles de profundidad, comparacion entre opciones y resolucion de ejemplos guiados.
- Generacion de preguntas de estudio y simulacion de examenes (quizzes) sobre la materia.
- Redaccion de preguntas para consultar a un experto humano.
- Ejecucion completamente offline en hardware de consumo.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: solo ingles.
- Capacidades especiales (modo de razonamiento, vision, audio): no disponibles.

## Casos de uso

- Identificacion preliminar de hallazgos fosiles en campo: el modelo puede recibir una descripcion textual del hallazgo y ofrecer hipotesis sobre su posible significado, util en entornos sin cobertura donde no se puede consultar documentacion en linea.
- Apoyo educativo en aulas y museos: sirve como companero de estudio para explicar conceptos de evolucion y extinciones, comparar periodos geologicos o resolver dudas puntuales sin requerir conexion a internet.
- Preparacion de examenes: el modelo puede generar preguntas tipo test y sesiones de repaso sobre paleontologia, aprovechando su ajuste especifico sobre ejercicios plantillados.
- Planificacion de visitas a museos o lecciones: ayuda a estructurar itinerarios, seleccionar piezas relevantes y redactar guiones didacticos sobre vida antigua.
- Asistencia en investigacion documental ligera: redaccion de preguntas para especialistas humanos y resumen de conceptos basicos antes de acudir a fuentes primarias.
- Uso en dispositivos con recursos limitados: al ocupar unos 1,9 GB en Q4_K_M, puede desplegarse en portatiles sin GPU dedicada mediante Ollama o llama.cpp, lo que facilita prototipos educativos y demos locales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. La unica metrica reportada por el autor es:

| Metrica | Resultado |
|---|---|
| F1 medio por conjunto de tokens en examen propio de paleontologia (vs. modelo base) | +0,6974 |

Se trata de una evaluacion interna sobre ejercicios plantillados en distribucion, no de un benchmark publico comparable.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 2-3 GB en cuantizacion Q4_K_M (archivo de 1,9 GB mas overhead de contexto y runtime).
- GPU recomendadas: cualquier GPU con 4 GB o mas de VRAM; tambien funciona en CPU.
- Cabe en GPU de consumo: si, en tarjetas como RTX 3050, RTX 3060, RTX 4060 o superiores; tambien en equipos sin GPU dedicada.
- Opciones de despliegue: Ollama (`ollama run ambitionmagician/drbrentallenjensen-paleontology`), llama.cpp y cualquier runtime compatible con GGUF. vLLM y TGI no estan documentados para este artefacto.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Paleontology specialist (demo) | ~3B | No disponible | Apache-2.0 | GGUF Q4_K_M | Especializado en paleontologia, solo ingles |
| HuggingFaceTB.SmolLM3-3B (base) | ~3B | No disponible en esta ficha | Apache-2.0 | Safetensors / GGUF | Modelo generalista del que deriva |
| Modelos generalistas de 3B (p. ej. Llama 3.2 3B, Qwen2.5 3B) | ~3B | 128K / 32K segun modelo | Licencias variables | Safetensors / GGUF | Mayor cobertura general pero sin especializacion en paleontologia |

La comparativa se limita a modelos de tamano similar; no se dispone de datos de rendimiento comparativos publicados para este especialista frente a alternativas.

## Limitaciones y advertencias

- El propio autor advierte que es un modelo pequeno de demo que "puede ser fluido y estar equivocado"; recomienda verificar cualquier dato critico contra fuentes primarias.
- Riesgo de alucinacion en identificaciones de fosiles, dataciones y taxonomia; no debe usarse como sustituto de juicio profesional, normativa vigente ni procedimientos de sitio.
- Solo soporta ingles; no hay capacidades multilingues documentadas.
- La metrica de mejora (+0,6974 F1) proviene de ejercicios plantillados en distribucion, no de evaluaciones independientes en campo.
- No se documentan sesgos conocidos, pero al derivar de un modelo base generalista puede heredar sesgos de este.
- Licencia Apache-2.0: permite uso comercial con las obligaciones de atribucion correspondientes; no obstante, el autor comercializa un kit "Pro" separado, por lo que conviene revisar terminos si se planea un producto basado en esta demo.
- No hay informacion sobre longitud de contexto, por lo que no se recomienda para tareas que requieran ventanas extensas.

## Enlaces

- Hugging Face: https://huggingface.co/ambitionmagician/drbrentallenjensen-paleontology
- Ollama: https://ollama.com/ambitionmagician/drbrentallenjensen-paleontology
- Modelo base: https://huggingface.co/HuggingFaceTB/SmolLM3-3B
