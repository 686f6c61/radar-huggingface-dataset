# LotusSirius/Morro-65m

## Resumen

Morro 65M es un modelo de lenguaje de 65,02 millones de parametros entrenado desde cero por Lotus Sirius Oy (Helsinki, Finlandia) para finlandes, sueco e ingles. Se presenta como una base de IA soberana y desplegable en local, disenada para investigacion offline y para organizaciones que necesitan control sobre su infraestructura. La version documentada es v0.2, fechada el 17 de diciembre de 2026.

El modelo se entreno con 1.000 millones de tokens sobre una unica GPU de portatil de 8 GB de VRAM en 12,85 horas, con un vocabulario de 65.536 tokens y una ventana de contexto arquitectonica de 8.192 tokens. Es un checkpoint de preentrenamiento: completa texto, pero no es un asistente ajustado por instrucciones y no responde preguntas de serie.

Su relevancia no esta en el rendimiento bruto, sino en el planteamiento: entrenamiento desde cero en Finlandia, sin dependencia de la nube, y una pipeline propietaria de inteligencia documental con respuestas fundamentadas en fuentes. No obstante, los pesos no se publican ni se licencian: la model card es una demostracion de capacidad tecnica y no una distribucion utilizable.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (no se detalla variante ni configuracion de capas) |
| Parametros totales | 65,02 M |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 8.192 tokens (arquitectonica) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | finlandes (fi), sueco (sv), ingles (en) |
| Licencia | lotus-sirius-proprietary-license (propietaria, todos los derechos reservados) |
| Formato de pesos | no disponible (los pesos no se publican) |
| Vocabulario | 65.536 tokens |
| Tokens de entrenamiento | 1.000 millones (1B) |

## Arquitectura y entrenamiento

La model card describe un modelo de lenguaje de 65,02 millones de parametros entrenado desde cero, con un vocabulario de 65.536 tokens y una ventana de contexto maxima de 8.192 tokens. No se especifican detalles de la arquitectura interna (numero de capas, dimensiones, mecanismo de atencion, normalizacion) ni la composicion del dataset de preentrenamiento. Tampoco se indica si hubo fases de ajuste como SFT, RLHF o DPO.

El dato tecnico mas destacado del entrenamiento es su eficiencia: 1.000 millones de tokens procesados en 12,85 horas sobre una GPU de portatil con 8 GB de VRAM, con un coste electrico estimado de aproximadamente 0,15 EUR (1,54 kWh de energia de pared, sin contar la cuota mensual fija). Lotus Sirius Oy indica que la arquitectura de la pipeline de fundamentacion, los metodos de grounding, los procedimientos de evaluacion y las tecnicas de optimizacion son propiedad intelectual de la empresa y no se divulgan.

## Capacidades

- Generacion de texto y continuacion de secuencias (modelo base de preentrenamiento).
- Capacidad multilingue limitada a finlandes, sueco e ingles.
- Ventana de contexto de 8.192 tokens a nivel de arquitectura, aunque la pipeline propietaria esta calibrada para pasajes cortos y medios, no para ingesta de ventana completa en una sola pasada.
- No es un asistente ajustado por instrucciones: no responde preguntas ni sigue ordenes de serie.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- No se documentan capacidades de vision, audio ni modo de razonamiento explicito.
- La pipeline propietaria construida sobre el modelo (no distribuida) anade generacion de respuestas fundamentadas en contexto suministrado y control de afirmaciones no soportadas.

## Casos de uso

- Investigacion sobre modelos de lenguaje de baja escala: el checkpoint sirve como referencia para estudiar el comportamiento de modelos de 65 M de parametros entrenados con 1B de tokens y ventana de 8.192 tokens, especialmente en idiomas de baja representacion como finlandes y sueco.
- Experimentos de entrenamiento reproducible en hardware de consumo: el dato de 12,85 horas en una GPU de 8 GB permite calibrar presupuestos de computo para proyectos de preentrenamiento desde cero en entornos academicos o de laboratorio.
- Evaluacion de tecnicas de grounding: la model card reporta resultados de una pipeline propietaria de respuestas fundamentadas (0/1.720 alucinaciones detectadas en configuracion con contexto suministrado, 94,5% de precision end-to-end en un conjunto interno de 600 filas), lo que sirve como referencia metodologica para disenar evaluaciones propias.
- Estudio de idiomas nordicos: el modelo cubre finlandes y sueco junto con ingles, por lo que puede emplearse para analizar el comportamiento de un modelo trilingue de vocabulario de 65.536 tokens en tareas de continuacion de texto en esos idiomas.
- Base para investigacion en IA soberana: el planteamiento de entrenamiento local sin nube y sin datos de entrenamiento opacos es un caso de estudio para organizaciones que evaluan requisitos de control de infraestructura y trazabilidad.
- Demostracion de eficiencia energetica en entrenamiento: el coste electrico estimado de 0,15 EUR para 1B de tokens sirve como referencia comparativa en estudios sobre consumo energetico de modelos pequenos.
- Nota: ninguno de estos casos implica uso en produccion, ya que los pesos no se distribuyen ni se licencian.

## Benchmarks y rendimiento

La model card no publica resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) para el modelo base. Los unicos datos de rendimiento corresponden a la pipeline propietaria de fundamentacion, evaluada internamente con contexto suministrado:

| Medida | Resultado | Alcance |
|---|---:|---|
| Alucinaciones detectadas | 0 / 1.720 (0,0%) | Cinco conjuntos internos, configuracion con contexto suministrado, evaluacion automatizada interna |
| Precision end-to-end, conjunto interno congelado | 567 / 600 (94,5%) | Todos los tipos de tarea, contexto suministrado, pipeline evaluada |
| Precision end-to-end, conjunto interno limpio | 560 / 600 (93,3%) | Todos los tipos de tarea, contexto suministrado, pipeline evaluada |
| Holdout independiente | 59 / 60 (98,3%) | 60 filas nunca usadas para ajuste, IC 95% de Wilson 91,1-99,7% |

Estos resultados pertenecen a la pipeline de aplicacion, no al modelo base, y proceden de una evaluacion automatizada interna, no de una auditoria humana independiente.

## Requisitos de hardware

- VRAM de entrenamiento: 8 GB, segun la model card (una GPU de portatil).
- VRAM estimada para inferencia: no disponible de forma explicita; por el tamano del modelo (65,02 M de parametros), en precision de 16 bits ocuparia del orden de 130 MB de pesos, pero la model card no publica cifras de inferencia ni cuantizaciones.
- GPU recomendadas: no disponible. El unico hardware mencionado es una GPU de portatil de 8 GB usada para el entrenamiento.
- Cabe en GPU de consumo: si, segun el dato de entrenamiento en 8 GB; no se detallan modelos concretos.
- Opciones de despliegue (vLLM, llama.cpp, Ollama, TGI): no disponible. Los pesos no se publican, por lo que no hay despliegue posible fuera de Lotus Sirius Oy.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

No se dispone de datos comparativos publicados en la informacion proporcionada. Como referencia de categoria, los modelos de ~60-70 M de parametros suelen emplearse en investigacion de escala reducida, pero no se han encontrado en la informacion disponible resultados de benchmarks de Morro 65M que permitan una comparacion rigurosa con alternativas.

| Aspecto | Morro 65M | Alternativas de ~65M |
|---|---|---|
| Parametros | 65,02 M | no disponible |
| Contexto | 8.192 tokens | no disponible |
| Idiomas | fi, sv, en | no disponible |
| Licencia | Propietaria, sin cesion de derechos | no disponible |
| Pesos publicos | No | no disponible |
| Benchmarks publicados | No (solo pipeline propietaria) | no disponible |

## Limitaciones y advertencias

- Los pesos, checkpoints, tokenizer, codigo fuente, datasets de entrenamiento y componentes ajustados no se publican ni se licencian. La model card indica explicitamente que no se conceden derechos de uso.
- La licencia es propietaria (lotus-sirius-proprietary-license): prohibido descargar, copiar, modificar, ajustar, redistribuir o explotar comercialmente sin autorizacion previa por escrito de Lotus Sirius Oy.
- El modelo base es un checkpoint de preentrenamiento: no responde preguntas ni sigue instrucciones de serie.
- El resultado de 0/1.720 alucinaciones corresponde a la pipeline propietaria en configuracion con contexto suministrado, no al modelo base, y procede de una evaluacion automatizada interna sin auditoria humana independiente.
- La cobertura del holdout independiente es de solo 60 filas (IC 95% 91,1-99,7%), lo que limita la precision de la estimacion.
- La ventana de 8.192 tokens no esta evaluada en ingesta de ventana completa; la pipeline esta calibrada para pasajes cortos y medios.
- El entrenamiento con 1B de tokens es reducido para un modelo de 65 M, lo que previsiblemente limita la calidad y la cobertura factual del modelo base frente a modelos entrenados con volumenes muy superiores.
- No se documentan sesgos conocidos, riesgo de alucinacion del modelo base, ni comportamiento fuera de los tres idiomas declarados.
- No hay datos de cuantizacion, despliegue ni latencia, por lo que no es posible evaluar su viabilidad en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/LotusSirius/Morro-65m
- Licencia (referenciada en la model card): LICENSE (archivo del repositorio, no accesible como URL independiente en la informacion disponible)
- No se han encontrado en la informacion proporcionada otros enlaces a papers, blogs, repositorios o demos.
