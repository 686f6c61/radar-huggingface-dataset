# MakcDutch/MamayLM-4B-uk-school-math-train

## Resumen

MamayLM-4B-uk-school-math-train es un ajuste fino mediante QLoRA del modelo INSAIT-Institute/MamayLM-Gemma-3-4B-IT-v1.0, desarrollado por el usuario MakcDutch en el contexto de la asignatura UCU AI 2026 (HW4). El objetivo concreto es resolver problemas de matematicas de quinto de primaria redactados en ucraniano, combinando generacion de texto con vision (image-text-to-text) al heredar la arquitectura multimodal de Gemma 3.

El modelo parte de los 4.300.079.472 parametros del checkpoint base de Gemma 3 4B y se distribuye como pesos fusionados en precision de 16 bits (safetensors), con un repositorio de 8,6 GB. La innovacion principal no esta en la arquitectura, sino en la estrategia de datos: las 2413 soluciones de entrenamiento fueron generadas por Qwen3-8B en modo no-thinking y filtradas por verificacion automatica contra la respuesta de referencia, lo que reduce el ruido en el corpus de destilacion.

Es relevante como ejemplo de destilacion verificada aplicada a un dominio estrecho y de un idioma con pocos recursos como el ucraniano. El modelo ofrece dos formatos de respuesta (pot, con plan y programa Python ejecutable, y cot, con razonamiento paso a paso) y reporta una precision del 97,7% en el split de validacion con el modo pot, aunque se trata de una evaluacion propia sobre 306 problemas y no de benchmarks estandarizados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (Gemma 3 4B, image-text-to-text) |
| Parametros totales | 4.300.079.472 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (heredada del modelo base Gemma 3 4B; no se especifica en la model card) |
| Tipos de cuantizacion | pesos publicados en 16 bits (safetensors); el entrenamiento uso QLoRA de 4 bits sobre la base; no se publican GGUF ni otras cuantizaciones |
| Idiomas soportados | ucraniano (uk) |
| Licencia | gemma (Gemma Terms of Use) |
| Formato de pesos | safetensors (transformers) |

## Arquitectura y entrenamiento

El modelo conserva la arquitectura del checkpoint base MamayLM-Gemma-3-4B-IT-v1.0, un Gemma 3 de 4B parametros con capacidad de entrada de imagen y texto. Sobre esa base se aplico un ajuste QLoRA con Unsloth: base cuantizada a 4 bits, LoRA de rango 16 y alpha 16 aplicado a las capas de atencion y MLP del modelo de lenguaje, learning rate 0,0002 con schedule coseno, 2 epocas, batch efectivo de 16 y longitud maxima de 1024 tokens. El entrenamiento se ejecuto en una Tesla T4 en fp16 durante 49 minutos, con la perdida calculada unicamente sobre el turno del asistente.

Los datos de entrenamiento son 2413 soluciones generadas por Qwen3-8B en modo no-thinking sobre la parte de train del fichero train.csv de la tarea (excluyendo el 20% reservado para validacion). Solo se conservaron las soluciones verificadas contra la respuesta de referencia, ya fuera mediante la ejecucion del programa generado o la comprobacion de la respuesta final. El corpus cubre dos formatos con los mismos prompts usados en inferencia: pot (plan corto mas programa Python que ejecuta el llamante) y cot (razonamiento paso a paso terminado en "Відповідь: <numero>"). No se documenta uso de RLHF ni DPO.

## Capacidades

- Resolucion de problemas matematicos escolares (nivel de quinto de primaria) formulados en ucraniano.
- Generacion de programas Python ejecutables como parte de la respuesta (formato pot), con plan previo.
- Razonamiento paso a paso en texto con respuesta final normalizada (formato cot).
- Procesamiento de entradas imagen-texto heredado del modelo base Gemma 3 4B, aunque el ajuste se centra en texto matematico.
- Generacion de texto conversacional en ucraniano.
- Capacidad de autoconsistencia mediante el modo adaptive_sc: compara las salidas greedy de pot y cot y, si discrepan, vota sobre 8 muestras adicionales de cada formato con temperatura 0,7.
- Soporte de tool calling y function calling: no documentado en la model card; no disponible.
- Soporte de agentes y razonamiento multi-paso: parcial, limitado al patron plan-programa-ejecucion del formato pot.
- Capacidades multilingues: unicamente ucraniano declarado.

## Casos de uso

- Correccion automatica de deberes de matematicas: el modelo genera un programa Python (pot) que el sistema ejecuta para obtener la respuesta, lo que permite verificar el resultado de forma determinista antes de mostrarlo al alumno.
- Tutoria escolar en ucraniano: el formato cot produce explicaciones paso a paso adecuadas para mostrar el procedimiento, no solo el resultado, en una interfaz educativa.
- Generacion de bancos de ejercicios resueltos: a partir de enunciados nuevos, el modelo puede producir pares problema-solucion verificables por ejecucion, utiles para ampliar datasets de entrenamiento.
- Integracion en pipelines de evaluacion educativa: el modo adaptive_sc, con votacion sobre multiples muestras, sirve para escenarios donde prima la precision sobre la latencia, como la calificacion por lotes.
- Prototipado de asistentes para lenguas de bajos recursos: sirve como referencia de como adaptar un modelo multimodal de 4B a un idioma concreto con un presupuesto de una sola GPU T4 y menos de una hora de entrenamiento.
- Extraccion estructurada de soluciones: el patron plan mas programa permite separar la logica de resolucion del texto final, facilitando el registro y la auditoria de cada respuesta en sistemas de gestion del aprendizaje.
- Experimentacion en destilacion verificada: util como caso de estudio para investigadores que quieran replicar el filtrado por verificacion automatica con modelos generadores de mayor tamano.

## Benchmarks y rendimiento

Los unicos datos publicados son la precision de validacion sobre 306 problemas (20% de train.csv, estratificado por habilidad), reportada por el autor:

| Metodo | Precision |
|---|---|
| pot | 97,7% |
| cot | 90,5% |
| pot→cot fallback | 97,7% |
| adaptive_sc | 100,0% |

No se han publicado resultados en benchmarks estandarizados (MMLU, GSM8K, HumanEval) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en 16 bits: aproximadamente 8,6 GB solo para pesos, mas overhead de activaciones y cache KV; en la practica se recomienda entre 10 y 12 GB para contextos cortos.
- Cuantizacion a 8 bits: en torno a 4,5-5 GB de pesos; a 4 bits, en torno a 2,5-3 GB, aunque no se publican versiones GGUF oficiales y habria que generarlas.
- GPU recomendadas: A100 o H100 para despliegue con concurrencia; RTX 4090, RTX 3090 o L4 para inferencia en 16 bits sin problemas de memoria.
- Cabe en GPU de consumo: si, en tarjetas con 12 GB o mas en 16 bits (RTX 3060 12 GB, RTX 4070 Ti, RTX 4080); en 8 GB requiere cuantizacion.
- Opciones de despliegue: transformers, text-generation-inference (el repo incluye el tag endpoints_compatible), vLLM; llama.cpp u Ollama solo si se generan pesos GGUF propios.
- Latencia y throughput: no disponibles en la informacion proporcionada; el entrenamiento se completo en 49 minutos sobre una Tesla T4, dato que no permite extrapolar rendimiento de inferencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MamayLM-4B-uk-school-math-train | 4,3B | no disponible | Matematicas escolares en ucraniano, multimodal | gemma | Hugging Face (2 descargas) |
| INSAIT-Institute/MamayLM-Gemma-3-4B-IT-v1.0 | 4,3B aprox. | no disponible | Asistente general en bulgaro/ucraniano sobre Gemma 3 | gemma | Hugging Face (modelo base) |
| Qwen/Qwen3-8B | 8B aprox. | no disponible | Razonamiento general, modo thinking y no-thinking | Apache 2.0 (segun el modelo original) | Hugging Face (generador de los datos de entrenamiento) |

La comparacion con Qwen3-8B es pertinente porque fue el modelo usado para destilar las soluciones, pero no se dispone de resultados de benchmarks comparables entre ambos en la informacion proporcionada.

## Limitaciones y advertencias

- Dominio muy estrecho: el ajuste esta orientado exclusivamente a problemas de matematicas de quinto de primaria en ucraniano; el rendimiento fuera de ese ambito no esta evaluado y probablemente degrade las capacidades generales del modelo base.
- Evaluacion limitada: el 97,7% y el 100% proceden de 306 problemas del propio split de validacion, sin conjunto de test independiente ni comparacion con benchmarks publicos; el modo adaptive_sc multiplica el coste de inferencia.
- Riesgo de alucinacion: aunque el formato pot se apoya en ejecucion de codigo, el modelo puede generar programas incorrectos o planes que no correspondan al enunciado; la verificacion por ejecucion es imprescindible.
- Dependencia de un ejecutor externo: el formato pot requiere que el llamante ejecute el codigo generado, lo que introduce riesgos de seguridad si no se aisla la ejecucion.
- Sesgos: no documentados por el autor; al derivar de Gemma 3 y de datos sinteticos de Qwen3-8B, puede heredar sesgos de ambos y del corpus de problemas escolares utilizado.
- Idioma: solo se declara ucraniano; no hay garantias de calidad en castellano ni en otros idiomas.
- Licencia Gemma: el uso comercial esta sujeto a los terminos de uso de Gemma, que imponen restricciones y obligaciones de atribucion; conviene revisarlos antes de un despliegue en produccion.
- Madurez: el repositorio tiene 2 descargas y 0 likes, sin senales de validacion por parte de la comunidad; no se han publicado cuantizaciones ni herramientas de despliegue adicionales.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/MakcDutch/MamayLM-4B-uk-school-math-train
- Modelo base: https://huggingface.co/INSAIT-Institute/MamayLM-Gemma-3-4B-IT-v1.0
- Generador de datos de entrenamiento: https://huggingface.co/Qwen/Qwen3-8B
- Repositorio del proyecto con prompts, ejecutor de codigo y normalizador (hw4lib.py): no disponible como enlace directo en la informacion proporcionada
- Paper, blog o demo adicionales: no disponibles en la informacion proporcionada
