# ambitionmagician/examforge-super-smollm3-3b-lora

## Resumen
ExamForge SUPER es un adaptador LoRA (r32, unos 242 MB) entrenado sobre el modelo base SmolLM3-3B de Hugging Face, desarrollado por Dr. Brent Allen Jensen (Radical Blueprinting Research) y publicado en el repositorio `ambitionmagician/examforge-super-smollm3-3b-lora`. Su proposito es convertir un pasaje fuente en items de examen estructurados y parseables automaticamente, con las respuestas ancladas en ese mismo pasaje, de modo que el examen generado pueda mantenerse fuera del conjunto de entrenamiento y evaluar de forma honesta a un modelo especialista.

El modelo resuelve un problema concreto de los constructores de datasets y evaluadores: generar examenes held-out que sean puntuables sin limpieza manual ni expresiones regulares, y sin respuestas inventadas mas alla del texto fuente. El autor reporta una mejora de F1 de 0,3372 (base) a 0,6502 sobre un examen sellado de 120 items, con tasa de parseo 1,000 y tasa de respuesta presente en el pasaje 1,000.

Es relevante ahora porque los adaptadores LoRA pequenos sobre modelos de 3B permiten especializar tareas de evaluacion con coste de entrenamiento y despliegue muy bajo, y porque la propuesta enfatiza la trazabilidad de la evaluacion (examen sellado, receipt verificable). El repositorio publico es una demo gratuita; el kit completo se distribuye por separado en Gumroad por 29 dolares.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer SmolLM3-3B; rango r32 |
| Parametros totales | No disponible (adaptador de unos 242 MB; el base SmolLM3-3B tiene 3B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | No disponible |
| Formato de pesos | Pesos PEFT/LoRA (libreria `peft`); el base en safetensors segun Hugging Face |

## Arquitectura y entrenamiento
El adaptador es un LoRA de rango 32 sobre SmolLM3-3B, cargado mediante la libreria `peft` y `transformers`. El modelo base SmolLM3-3B es un transformer de 3.000 millones de parametros de Hugging Face; el adaptador anade unas 242 MB de pesos entrenados especificamente para la tarea de generacion de items de examen parseables a partir de un pasaje.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, el uso de RLHF o DPO, ni innovaciones tecnicas adicionales (decodificacion especulativa, atencion lineal, etc.). El autor indica que el adaptador se entreno para una distribucion de tarea concreta y que el receipt procede de un examen sellado dentro de esa misma distribucion.

## Capacidades
- Generacion de items de examen estructurados y parseables automaticamente a partir de un pasaje fuente.
- Anclaje de respuestas en el pasaje: el autor reporta tasa 1,000 de respuestas presentes en el texto fuente.
- Generacion de texto en general, heredada del modelo base SmolLM3-3B.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Capacidades especiales (modo thinking, vision, audio): no disponibles en la informacion proporcionada.

## Casos de uso
- Construccion de examenes held-out para evaluar modelos especialistas: el adaptador transforma un pasaje en items con respuesta anclada, de modo que el examen puede generarse a partir de material que no entra en entrenamiento y puntuarse automaticamente con tasa de parseo alta.
- Creacion de datasets de evaluacion en dominios tecnicos: un equipo puede alimentar documentacion propia (normativa, manuales, papers) y obtener preguntas y respuestas verificables contra el texto, reduciendo el trabajo manual de limpieza.
- Evaluacion de calidad de modelos en pipelines de investigacion: al ser items parseables, se integran directamente en scripts de scoring sin expresiones regulares ni post-procesado artesanal.
- Generacion de material didactico para docentes: a partir de un texto de clase se producen preguntas con respuesta justificada en el propio pasaje, utiles para autoevaluacion.
- Auditoria de alucinacion en modelos: la tasa de respuesta-en-pasaje permite comprobar si un modelo responde con base en la fuente o inventa, usando el adaptador como generador de pruebas controladas.
- Prototipado rapido en entornos con recursos limitados: al ser un LoRA de 242 MB sobre un base de 3B, puede cargarse en una GPU de consumo y ejecutarse en local una vez descargado el base, lo que facilita experimentos sin infraestructura de servidor.
- Validacion de especialistas antes de despliegue: el flujo de examen sellado permite comparar el rendimiento del modelo base frente al especialista con una metrica objetiva (F1) antes de ponerlo en produccion.

## Benchmarks y rendimiento
El autor reporta los siguientes resultados sobre un examen sellado de 120 items held-out:

| Metrica | Base (SmolLM3-3B) | ExamForge SUPER | Diferencia |
|---|---|---|---|
| F1 | 0,3372 | 0,6502 | +0,3130 |
| Tasa de parseo | No disponible | 1,000 | No disponible |
| Tasa de respuesta en el pasaje | No disponible | 1,000 | No disponible |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. El autor advierte que el receipt corresponde a un examen sellado dentro de la misma distribucion de la tarea de entrenamiento y no demuestra inteligencia general ni rendimiento en formatos no relacionados.

## Requisitos de hardware
- VRAM estimada para inferencia: no disponible de forma explicita; el adaptador ocupa unos 242 MB y el base SmolLM3-3B se descarga en aproximadamente 6 GB en primera ejecucion.
- GPU recomendadas: no disponibles en la informacion proporcionada; el autor indica que se recomienda GPU y que CPU funciona lentamente.
- Cabe en GPU de consumo: no se especifican modelos concretos; por el tamano del base (3B) es plausible en GPUs de consumo con suficiente VRAM, pero no hay confirmacion en la informacion disponible.
- Opciones de despliegue: `transformers` + `peft` + `torch` segun el autor; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares
No disponible. La informacion proporcionada no incluye datos de modelos comparables de la misma categoria (adaptadores LoRA para generacion de examenes o modelos de 3B con la misma tarea). Como referencia estructural, el unico punto de comparacion documentado es el propio modelo base SmolLM3-3B, frente al que el autor reporta la mejora de F1 descrita en la seccion de benchmarks.

## Limitaciones y advertencias
- El receipt procede de un examen sellado en la misma distribucion de la tarea de entrenamiento; no prueba inteligencia general ni rendimiento en formatos no relacionados.
- El autor recomienda verificar los items generados antes de usarlos en evaluaciones de alto riesgo.
- El repositorio publico es una demo gratuita: el autor indica que la subida del fichero de pesos del adaptador estaba pendiente en la fecha de la nota (14 de diciembre de 2026) y que el kit completo se distribuye por separado en Gumroad.
- Licencia no disponible: no se puede confirmar si el uso comercial esta permitido; conviene revisar la licencia del modelo base SmolLM3-3B y los terminos del kit antes de uso en produccion.
- Idiomas soportados no disponibles: no hay garantia documentada de rendimiento en castellano u otros idiomas.
- Longitud de contexto no disponible: no se puede asumir soporte para pasajes muy largos.
- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Riesgo de alucinacion: el autor reporta tasa 1,000 de respuesta-en-pasaje en su examen sellado, pero no hay datos fuera de esa distribucion; persiste el riesgo en entradas atipicas.
- Dependencia del modelo base: requiere descargar SmolLM3-3B (unos 6 GB) en la primera ejecucion; el adaptador por si solo no es autocontenido.

## Enlaces
- Repositorio Hugging Face: https://huggingface.co/ambitionmagician/examforge-super-smollm3-3b-lora
- Modelo base: https://huggingface.co/HuggingFaceTB/SmolLM3-3B
- Kit completo en Gumroad: https://drbrentallenjensen.gumroad.com/l/klpsjf
