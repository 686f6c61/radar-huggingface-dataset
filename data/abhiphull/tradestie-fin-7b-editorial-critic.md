# abhiphull/Tradestie-Fin-7B-Editorial-Critic

## Resumen

Tradestie-Fin-7B-Editorial-Critic es un modelo de lenguaje de 7.615 millones de parametros desarrollado por Tradestie, un fine-tune del conocido Qwen2.5-7B-Instruct. Su funcion es actuar como critico editorial institucional: audita borradores de informes de analisis de acciones (equity research) para evaluar su claridad, su exhaustividad y su estructura, con el objetivo declarado de alcanzar el nivel de publicaciones financieras como Barron's. No genera el informe, sino que lo revisa y devuelve una tarjeta de puntuacion estructurada en JSON.

El modelo forma parte de una familia de ocho modelos financieros de Tradestie (Apache 2.0), y esta disenado para operar emparejado con Tradestie-Fin-7B-Quant-Critic dentro de un bucle autonomo denominado Closed Critic-Orchestrator Loop. Mientras el Quant-Critic audita los calculos y las matematicas financieras, este Editorial-Critic se centra exclusivamente en los aspectos editoriales y de completitud del texto.

Es relevante ahora por su enfoque acotado (LLM-as-a-judge especializado en un dominio vertical) y por su licencia permisiva Apache 2.0, que permite integrarlo en pipelines de investigacion financiera sin restricciones de uso comercial. El modelo solo declara soporte para ingles y su corpus de entrenamiento es reducido (800 registros de critica editorial), lo que conviene tener en cuenta al evaluar su robustez.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (base Qwen2.5-7B-Instruct) |
| Parametros totales | 7.615.616.512 (~7,6 B) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible (heredada de Qwen2.5-7B-Instruct, no confirmada en la model card) |
| Tipos de cuantizacion | No disponible (pesos publicados en safetensors; cuantizaciones GGUF/AWQ no listadas) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Tamano del repositorio | 15,2 GB |
| Modelo base | Qwen/Qwen2.5-7B-Instruct |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Qwen2.5-7B-Instruct, un transformer decoder-only denso de aproximadamente 7,6 mil millones de parametros. Tradestie no modifica la arquitectura, sino que aplica un fine-tune sobre ella. Segun la model card, el entrenamiento se realizo sobre un corpus de 800 registros de critica editorial sin fuga de datos (zero-leak), de los cuales 650 corresponden a ajuste supervisado (SFT) y 150 a optimizacion por preferencias directas (DPO). La totalidad del corpus se distribuye bajo licencia Apache 2.0.

La innovacion tecnica no reside en la arquitectura sino en el diseno del flujo: el modelo esta especializado en emitir tarjetas de puntuacion JSON con campos definidos (`score`, `verdict`, `editorial_issues`, `questions_for_orchestrator`, `exact_fixes`) y en operar dentro de un bucle cerrado junto a otros modelos de la familia. La model card no detalla el numero de tokens de entrenamiento, la composicion exacta del dataset ni hiperparametros de entrenamiento.

## Capacidades

- Auditoria editorial de borradores de equity research: evalua la claridad, la estructura y la completitud del texto.
- Verificacion de la seccion "Key Takeaways" (resumen de 30 segundos) y del flujo institucional no plantillado.
- Comprobacion de equilibrio entre catalizadores alcistas (Bull Catalysts) y riesgos bajistas (Bear Risks) sin truncamiento.
- Deteccion de banners meta de IA, artefactos de formato sin procesar (por ejemplo "NA" o signos rotos) y falta de accionabilidad.
- Emision de tarjetas de puntuacion estructuradas en JSON con campos de puntuacion, veredicto, problemas editoriales, preguntas para el orquestador y correcciones exactas.
- Capacidad de actuar como juez (LLM-as-a-judge) dentro de un bucle multiagente de critica y orquestacion.
- Soporte de conversacion y generacion de texto en ingles.
- No se documentan capacidades de vision, audio, tool calling explicito ni modo de razonamiento extendido (thinking).

## Casos de uso

- Revision editorial automatizada de informes de analisis: el modelo se situa al final de un pipeline de generacion de research y emite una tarjeta de puntuacion JSON que el orquestador usa para decidir si el borrador se publica o se regenera.
- Control de calidad en produccion editorial financiera: permite estandarizar la revision de claridad y estructura de cientos de borradores sin intervencion manual, devolviendo correcciones concretas en el campo `exact_fixes`.
- Bucle cerrado de critica y orquestacion: emparejado con Tradestie-Fin-7B-Quant-Critic, cubre de forma complementaria la auditoria cuantitativa y la editorial dentro de un sistema multiagente autonomo.
- Deteccion de artefactos y fallos de formato: identifica banners meta de IA, valores "NA" y signos rotos que degradan la presentacion institucional de un informe antes de su publicacion.
- Formacion y evaluacion de analistas: sirve como revisor automatico que explica que preguntas debe responder un borrador (`questions_for_orchestrator`) para alcanzar el estandar institucional.
- Verificacion de equilibrio argumental: comprueba que cada informe incluye tanto catalizadores alcistas como riesgos bajistas completos, util en flujos de cumplimiento y revision de sesgos de presentacion.
- Integracion como juez en pipelines de evaluacion: puede puntuar la calidad editorial de salidas de otros modelos de la familia y alimentar metricas de calidad en un sistema de evaluacion continua.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: en precision completa (BF16/FP16) los pesos ocupan aproximadamente 15,2 GB, por lo que se recomienda al menos 16-18 GB de VRAM para inferencia comoda; en cuantizacion de 8 bits, en torno a 8-9 GB; en 4 bits, en torno a 4-5 GB (estimaciones segun el tamano de pesos, no confirmadas por el autor).
- GPU recomendadas: A100 (40/80 GB), H100 y L40S para despliegues de produccion; RTX 4090 (24 GB) para inferencia en BF16 sin cuantizar.
- Cabe en GPU de consumo: si, en tarjetas de 24 GB (RTX 3090/4090) en BF16; en tarjetas de 8-12 GB mediante cuantizacion, aunque no se publican pesos GGUF oficiales.
- Opciones de despliegue: vLLM, TGI y transformers con safetensors; llama.cpp u Ollama requeririan convertir los pesos a GGUF, ya que no se distribuyen en ese formato.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia |
|---|---|---|---|---|
| Tradestie-Fin-7B-Editorial-Critic | ~7,6 B | No disponible | Critico editorial de equity research | Apache 2.0 |
| Tradestie-Fin-7B-Quant-Critic | 7 B | No disponible | Auditor cuantitativo y matematico (misma familia) | Apache 2.0 |
| Qwen2.5-7B-Instruct (base) | ~7,6 B | 131.072 tokens (segun Qwen) | Asistente generalista | Apache 2.0 |

La comparativa directa con otros criticos editoriales financieros de codigo abierto no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- El corpus de entrenamiento es reducido (800 registros), lo que puede limitar la generalizacion a estilos editoriales distintos de los del dominio de Tradestie.
- Solo declara soporte para ingles; no se garantiza un comportamiento correcto en castellano u otros idiomas.
- Es un modelo especializado en una tarea muy concreta (critica editorial de equity research); su rendimiento fuera de ese dominio no esta documentado y probablemente sea limitado.
- Riesgo de alucinacion en las correcciones emitidas (`exact_fixes`) y en las preguntas generadas (`questions_for_orchestrator`); conviene validar sus salidas antes de aplicarlas automaticamente.
- La model card no documenta sesgos conocidos, evaluaciones de seguridad ni resultados de benchmarks; no hay evidencia publica de su robustez frente a entradas adversarias.
- La longitud de contexto efectiva no se confirma en la model card; aunque el modelo base soporta contextos largos, el fine-tune no garantiza ese comportamiento.
- Licencia Apache 2.0: permite uso comercial y modificacion, pero no se ofrece ninguna garantia por parte del autor.
- Al ser un modelo con 0 descargas y 0 likes en el momento de la consulta, carece de validacion por parte de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/abhiphull/Tradestie-Fin-7B-Editorial-Critic
- Plataforma Tradestie: https://tradestie.com/
- Centro de LLM financieros de codigo abierto y benchmarks: https://tradestie.com/tools/open-source-finance-llm/
- Tradestie Smart Alerts: https://tradestie.com/apps/alerts/
- Modelo base Qwen2.5-7B-Instruct: https://huggingface.co/Qwen/Qwen2.5-7B-Instruct
- Modelo emparejado Tradestie-Fin-7B-Quant-Critic: https://huggingface.co/abhiphull/Tradestie-Fin-7B-Quant-Critic
- Orquestador Tradestie-Fin-8B-Orchestrator: https://huggingface.co/abhiphull/Tradestie-Fin-8B-Orchestrator
- Notebook de inicio (Google Colab T4): https://huggingface.co/abhiphull/Tradestie-Fin-3B-JSON/blob/main/Tradestie_Open_Finance_LLM_Student_Starter.ipynb
