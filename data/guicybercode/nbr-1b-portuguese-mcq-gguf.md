# guicybercode/NBR-1B-Portuguese-MCQ-GGUF

## Resumen

NBR-1B-Portuguese-MCQ-GGUF es una conversión a formato GGUF del modelo limajr/NBR-1B-Portuguese-MCQ, un modelo de lenguaje causal de 1.279.887.360 parámetros (aproximadamente 1,28 mil millones) especializado en portugués, con orientación declarada hacia preguntas de opción múltiple (MCQ). El repositorio lo publica el usuario guicybercode, que actúa únicamente como conversor de formato: el desarrollo del modelo original corresponde a limajr. La relevancia de esta ficha reside en que permite ejecutar el modelo en CPU sin Python ni GPU, mediante llama.cpp u Ollama, lo que rebaja la barrera de entrada para experimentación local en portugués.

El paquete incluye tres cuantizaciones generadas con llama.cpp a partir de una conversión previa a F16: Q4_K_M (835 MB), Q8_0 (1,36 GB) y F16 (2,56 GB). El repositorio ocupa 4,8 GB en total. La licencia es Apache-2.0, heredada del modelo original, lo que facilita el uso comercial y la redistribución con atribución.

No se han publicado resultados de benchmarks para estas cuantizaciones. El único control realizado por el autor es un "smoke test" de carga y generación con temperatura 0, que confirma que los ficheros producen texto en portugués pero que, según el propio autor, no constituye una evaluación. Cualquier decisión de producción debe basarse en la model card del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal (causal-lm); detalles internos no disponibles en la informacion proporcionada |
| Parametros totales | 1.279.887.360 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q4_K_M, Q8_0, F16 |
| Idiomas soportados | Portugues (pt), con etiqueta adicional pt-br |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (los pesos originales en safetensors pertenecen al modelo base) |

## Arquitectura y entrenamiento

El modelo base es un causal language model de aproximadamente 1,28 mil millones de parametros, etiquetado como modelo pequeno de lenguaje ("small-language-model") y orientado a portugues. La informacion disponible no detalla la arquitectura interna (numero de capas, dimensiones de atencion, tipo de normalizacion ni uso de atencion agrupada), el volumen de tokens de entrenamiento, la composicion del corpus ni si se aplicaron fases de RLHF o DPO. Tampoco se especifica la longitud de contexto nativa.

La contribucion de este repositorio es exclusivamente de formato: se ejecuto `convert_hf_to_gguf.py` sobre el modelo base para obtener F16 y, a partir de ahi, `llama-quantize` para generar Q4_K_M y Q8_0 con llama.cpp master sobre Linux x86_64. No hay reentrenamiento, destilacion ni ajuste posterior. La innovacion practica es la disponibilidad de pesos GGUF listos para inferencia en CPU, con compatibilidad declarada con llama.cpp, Ollama y text-generation-inference.

## Capacidades

- Generacion de texto en portugues (variante brasileña segun las etiquetas del repositorio).
- Respuesta a preguntas de opcion multiple (MCQ), proposito declarado en el nombre del modelo base.
- Inferencia local en CPU sin dependencias de Python ni GPU.
- Compatibilidad con llama.cpp mediante `llama-completion` y con Ollama.
- Soporte de plantilla de chat: no confirmado; el smoke test se ejecuto como completion en bruto sin plantilla de chat.
- Tool calling / function calling: no disponible en la informacion proporcionada.
- Capacidades de agente o razonamiento multi-paso: no disponibles.
- Vision, audio o modo thinking: no disponibles.
- Capacidades multilingues: limitadas al portugues segun la etiqueta de idioma del repositorio.

## Casos de uso

- Evaluacion de MCQ en portugues: el modelo puede usarse como linea base para experimentos de respuesta a preguntas de opcion multiple en entornos academicos, ejecutandose en portatiles sin GPU gracias a la cuantizacion Q4_K_M de 835 MB.
- Prototipado offline en CPU: equipos sin acceso a GPU pueden desplegar el modelo con Ollama para validar ideas de producto en portugues antes de invertir en infraestructura.
- Generacion de texto asistida en aplicaciones de escritorio: al caber en memoria RAM convencional, permite integrar autocompletado o redaccion breve en herramientas locales sin conexion.
- Filtrado y clasificacion de texto en portuguess: utilizable como generador de etiquetas o respuestas cortas en pipelines de procesamiento por lotes donde el coste por token es critico.
- Educacion y demostraciones: sirve para ensenar el funcionamiento de la cuantizacion GGUF y de llama.cpp en cursos, comparando la calidad de salida entre Q4_K_M, Q8_0 y F16.
- Pruebas de regresion de infraestructura: su tamano reducido lo hace adecuado para validar despliegues de llama.cpp, Ollama o TGI en entornos CI antes de mover modelos mayores.
- Investigacion sobre modelos pequenos en portugues: punto de partida para estudiar el comportamiento de modelos de ~1B parametros en una lengua con menos recursos, siempre que se complemente con evaluaciones propias.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor indica explicitamente que no se ejecutaron benchmarks sobre los ficheros cuantizados y que el smoke test solo verifica la carga y la generacion de texto en portugues. Como referencia cualitativa, con el prompt "A capital do Brasil é" y temperatura 0, la salida de Q4_K_M responde "Sao Paulo" (incorrecto; la capital es Brasilia) y continua con texto divagatorio; la salida de Q8_0 tambien responde "Sao Paulo" y deriva en contenido politico. Estos resultados no constituyen una evaluacion y sugieren precaucion sobre la fiabilidad factual del modelo base.

## Requisitos de hardware

- VRAM/RAM estimada: Q4_K_M requiere aproximadamente 0,9-1,2 GB de RAM; Q8_0 alrededor de 1,5-1,8 GB; F16 en torno a 2,8-3,2 GB (incluyendo overhead de contexto y runtime).
- GPU recomendadas: no son necesarias; cualquier GPU con al menos 4 GB de VRAM puede alojar la version F16. Para CPU, basta con un procesador x86_64 moderno.
- Compatibilidad con GPU de consumo: si, practicamente cualquier GPU de consumo reciente puede ejecutar las tres cuantizaciones; el modelo esta pensado para CPU.
- Opciones de despliegue: llama.cpp (`llama-completion`, `llama-quantize`), Ollama y text-generation-inference (segun etiquetas del repositorio).
- Latencia y throughput: no disponibles en la informacion proporcionada. Con 1,28B parametros en Q4_K_M sobre CPU, se espera una generacion interactiva en hardware de escritorio, pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| NBR-1B-Portuguese-MCQ-GGUF | 1,28B | No disponible | Portugues | Apache-2.0 | GGUF |
| limajr/NBR-1B-Portuguese-MCQ (base) | 1,28B | No disponible | Portugues | Apache-2.0 | Safetensors |
| Modelos pequenos multilingues de ~1B (p. ej. familia Qwen o Llama) | ~1-1,5B | Variable | Multiples | Variable | GGUF, safetensors |

La comparacion cuantitativa con alternativas no esta disponible: no hay benchmarks publicados de este modelo ni datos de rendimiento que permitan situarlo frente a otros modelos de ~1B parametros. La ventaja diferencial frente al modelo base es el formato GGUF y la ejecucion en CPU; frente a modelos multilingues genericos, la especializacion en portugues es la unica diferencia documentada.

## Limitaciones y advertencias

- Fiabilidad factual baja segun el propio smoke test: el modelo afirma que la capital de Brasil es Sao Paulo, un error factual basico.
- Riesgo elevado de alucinacion y de derivas tematicas, incluyendo contenido politico no solicitado en las salidas de ejemplo.
- No se han publicado evaluaciones de sesgo, toxicidad ni seguridad.
- Longitud de contexto desconocida; no se recomienda su uso en tareas que requieran ventanas largas sin verificacion previa.
- Cobertura limitada al portugues; el rendimiento en castellano u otras lenguas no esta documentado y probablemente sea deficiente.
- El repositorio es una conversion de terceros: los creditos y la responsabilidad sobre el comportamiento del modelo recaen en limajr, no en guicybercode.
- Aunque la licencia Apache-2.0 permite uso comercial, la falta de evaluaciones y los errores factuales observados desaconsejan su despliegue en produccion sin una validacion exhaustiva y salvaguardas.
- No se ha confirmado la existencia de plantilla de chat; el uso como asistente conversacional puede requerir ingenieria de prompt adicional.

## Enlaces

- Repositorio GGUF: https://huggingface.co/guicybercode/NBR-1B-Portuguese-MCQ-GGUF
- Modelo base: https://huggingface.co/limajr/NBR-1B-Portuguese-MCQ
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Ollama: https://ollama.com
- Text generation inference: https://github.com/huggingface/text-generation-inference
