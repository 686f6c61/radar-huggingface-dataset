# ambitionmagician/examforge-super-smollm3-3b-lora

## Resumen
ExamForge SUPER es un adaptador LoRA (rango 32) entrenado sobre el modelo base HuggingFaceTB/SmolLM3-3B, publicado por el investigador independiente Dr. Brent Allen Jensen (Radical Blueprinting Research) bajo el identificador ambitionmagician/examforge-super-smollm3-3b-lora. Su proposito es convertir un pasaje fuente en items de examen limpios y parseables por maquina, con las respuestas ancladas al propio pasaje, de modo que el conjunto de evaluacion quede aislado del entrenamiento y las metricas resultantes sean honestas.

El adaptador ocupa aproximadamente 242 MB y se carga sobre el modelo base de 3B parametros, que se descarga desde Hugging Face en la primera ejecucion (unos 6 GB) y despues opera completamente en local. La propuesta encaja en el flujo de trabajo de quienes construyen modelos especialistas o bancos de preguntas: generar el examen a partir de un texto, mantenerlo fuera del entrenamiento y puntuar sin limpieza manual ni expresiones regulares.

Es relevante porque aborda un problema concreto de contaminacion de benchmarks (fuga del examen al conjunto de entrenamiento) con un adaptador pequeno y una licencia permisiva (Apache-2.0). No obstante, el repositorio publico solo contiene la model card y el recibo de resultados: los pesos del adaptador no estan en el repositorio y se distribuyen mediante un kit de pago (29 USD) en Gumroad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT, rango 32) sobre un transformer decoder-only (SmolLM3-3B) |
| Parametros totales | No disponible (adaptador de ~242 MB; modelo base de 3B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | No disponible en el repositorio publico (el kit incluye adaptador, config y tokenizer; el modelo base se carga en safetensors) |

## Arquitectura y entrenamiento
El modelo es un adaptador LoRA de rango 32 acoplado a HuggingFaceTB.SmolLM3-3B, un transformer decoder-only de 3.000 millones de parametros. La carga se realiza con `transformers` y `peft` mediante `PeftModel.from_pretrained` sobre el modelo base, que se descarga en la primera ejecucion. El adaptador pesa unos 242 MB, coherente con un LoRA r32 sobre un modelo de 3B.

No se detallan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset, ni si se emplearon tecnicas de RLHF o DPO. El kit de pago incluye una libreria de referencia de 953 fragmentos sobre diseno de examenes y protocolo de examen sellado, con embeddings de 1024 dimensiones (BAAI/bge-large-en-v1.5), que el autor asocia a un modulo RAG de asignatura. El entrenamiento esta orientado a una unica tarea: generar items de examen parseables a partir de un pasaje.

## Capacidades
- Generacion de items de examen (preguntas y respuestas) a partir de un pasaje fuente.
- Anclaje de respuestas al contenido del pasaje (answer-in-passage).
- Produccion de salida estructurada y parseable por maquina (tasa de parseo reportada de 1,000).
- Flujo de trabajo offline tras la descarga inicial del modelo base.
- Integracion opcional con recuperacion aumentada (RAG) mediante la libreria de 953 fragmentos incluida en el kit de pago.
- Inferencia con `transformers` y `peft`; se recomienda GPU, aunque funciona en CPU de forma lenta.
- Capacidades de tool calling, agentes, vision o audio: no disponibles en la informacion proporcionada.

## Casos de uso
- Generacion de examenes para evaluacion de modelos especialistas: el adaptador convierte un pasaje en items puntuables, que pueden mantenerse fuera del entrenamiento para medir de forma honesta si el especialista ha mejorado.
- Creacion de bancos de preguntas para docentes: a partir de un texto de referencia, se obtienen preguntas y respuestas ya ancladas al material, reduciendo la revision manual.
- Construccion de datasets de evaluacion parseables: la salida estructurada y la tasa de parseo completa evitan trabajo de limpieza con expresiones regulares.
- Auditoria de contaminacion de benchmarks: al generar items desde un pasaje concreto y sellarlos, se reduce el riesgo de que el examen acabe filtrandose en datasets de entrenamiento.
- Generacion en local y sin conexion: tras la descarga del modelo base, la generacion se ejecuta en maquina propia, adecuado para entornos con restricciones de privacidad.
- Prototipos de pipelines de evaluacion con RAG: el kit permite indexar material de referencia (953 fragmentos con embeddings bge-large-en-v1.5) y generar examenes en funcion de la asignatura.
- Evaluacion de calidad de contenido educativo: se puede generar un examen por pasaje y usar las respuestas para comprobar la comprension o el ajuste de un modelo o curso.

## Benchmarks y rendimiento

| Metrica | Modelo base | ExamForge SUPER | Diferencia |
|---|---|---|---|
| F1 (examen sellado de 120 items) | 0,3372 | 0,6502 | +0,3130 |
| Tasa de parseo | No disponible | 1,000 | - |
| Tasa de respuesta en el pasaje (answer-in-passage) | No disponible | 1,000 | - |

El recibo corresponde a un examen sellado de 120 items perteneciente a la misma distribucion de tarea con la que se entreno el especialista. No se han publicado resultados en benchmarks generalistas (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware
- VRAM estimada para inferencia: no disponible en la informacion proporcionada; el modelo base de 3B en precision de 16 bits requiere aproximadamente 6 GB segun el peso de descarga indicado, y el adaptador anade unos 242 MB.
- GPU recomendadas: no se indica una GPU concreta; el autor senala que se recomienda GPU y que CPU funciona de forma lenta.
- Encaje en GPU de consumo: no confirmado de forma explicita; por tamano del base (3B) es potencialmente viable en tarjetas de consumo con 8-12 GB, pero el dato no esta publicado.
- Opciones de despliegue: `transformers` con `peft` (metodo documentado). No se mencionan vLLM, llama.cpp, Ollama ni TGI; al ser un adaptador LoRA sobre un modelo base en safetensors, la integracion con otros motores no esta verificada en la informacion disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ExamForge SUPER (LoRA sobre SmolLM3-3B) | 3B (base) + LoRA r32 | No disponible | Generacion de items de examen anclados al pasaje | Apache-2.0 | Model card y recibo publicos; pesos via kit de pago |
| SmolLM3-3B (modelo base) | 3B | No disponible | Modelo de proposito general | Apache-2.0 | Publico en Hugging Face |
| Otros adaptadores LoRA de tarea especifica | Variable | No disponible | Especializacion por tarea | Variable | No disponible |

No se dispone de modelos comparables en la misma categoria de generacion de examenes anclados al pasaje con datos publicados.

## Limitaciones y advertencias
- El recibo de rendimiento proviene de un examen sellado dentro de la misma distribucion de la tarea de entrenamiento; no demuestra capacidad general ni rendimiento en formatos no relacionados.
- El repositorio publico solo contiene la model card y el recibo: los pesos del adaptador no estan en el repositorio y se obtienen mediante el kit de pago en Gumroad (29 USD).
- Se recomienda verificar los items generados antes de utilizarlos en pruebas de alto riesgo.
- La longitud de contexto, los idiomas soportados y las cuantizaciones no estan documentados en la informacion disponible.
- Riesgo de sesgo y de alucinacion: no documentado explicitamente; la tasa answer-in-passage de 1,000 reduce el riesgo de respuestas inventadas en la tarea, pero no garantiza ausencia de sesgos en el modelo base.
- La licencia declarada es Apache-2.0; conviene revisar la distribucion por el kit de pago y si el autor impone condiciones adicionales en su tienda.

## Enlaces
- Repositorio en Hugging Face: https://huggingface.co/ambitionmagician/examforge-super-smollm3-3b-lora
- Kit completo en Gumroad: https://drbrentallenjensen.gumroad.com/l/klpsjf
- Modelo base SmolLM3-3B: https://huggingface.co/HuggingFaceTB/SmolLM3-3B
- Modelo de embeddings citado en el kit: https://huggingface.co/BAAI/bge-large-en-v1.5
