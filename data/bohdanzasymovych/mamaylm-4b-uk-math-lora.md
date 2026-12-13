# BohdanZasymovych/MamayLM-4B-uk-math-lora

## Resumen

MamayLM-4B-uk-math-lora es un adaptador LoRA de ajuste supervisado (SFT) sobre el modelo base INSAIT-Institute/MamayLM-Gemma-3-4B-IT-v1.0, una adaptacion al ucraniano de Gemma 3 de 4B parametros desarrollada por INSAIT. El adaptador lo publica BohdanZasymovych como parte de la tarea 4 del curso UCU AI 2026 y su proposito es muy concreto: resolver problemas de matematicas verbales de quinto de primaria en ucraniano, razonando paso a paso y terminando la respuesta con el literal "Відповідь: <numero>".

El modelo no es un modelo generalista nuevo, sino un delta de pesos LoRA de rango 32 entrenado con Unsloth sobre 2327 ejemplos derivados del split de entrenamiento de una competicion. Las soluciones de entrenamiento se generaron con el modelo profesor Qwen/Qwen3-4B-Instruct-2507, filtrando solo aquellas cuyo resultado final coincide con la respuesta de referencia. El adaptador mejora la exactitud del modelo base en el split de validacion fijo (306 problemas), pasando del 91,8 % con few-shot al 95,8 % en decodificacion greedy.

Su relevancia es acotada pero clara: demuestra un flujo completo de destilacion de razonamiento matematico en un idioma de bajos recursos como el ucraniano, con un adaptador ligero (0,2 GB) que se puede fusionar sobre el modelo base y desplegar sin infraestructura adicional. Es una pieza util para quien necesite un resolutor de problemas aritmeticos escolares en ucraniano con formato de salida estricto y evaluable automaticamente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer decoder-only Gemma 3 (modelo base MamayLM-Gemma-3-4B-IT-v1.0) |
| Parametros totales | 4B en el modelo base; el adaptador LoRA es un delta (rango 32, repo de 0,2 GB) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada del modelo base Gemma 3) |
| Tipos de cuantizacion | base entrenado en QLoRA 4-bit; inferencia recomendada en float32 (Gemma 3 desborda en float16) |
| Idiomas soportados | ucraniano (uk) |
| Licencia | gemma |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre MamayLM-Gemma-3-4B-IT-v1.0, un transformer decoder-only de la familia Gemma 3 con 4B parametros adaptado al ucraniano. El entrenamiento se realizo con Unsloth mediante QLoRA: pesos del modelo base en 4 bits, computo en float16 sobre una GPU T4, perdida calculada unicamente sobre los tokens de la solucion. La configuracion LoRA usa rango 32, alpha 32 y modulos de atencion y proyecciones MLP del modelo de lenguaje, con 2 epocas, tasa de aprendizaje 0,0002, scheduler coseno y tamano de lote efectivo 16.

Los datos proceden del split de entrenamiento del fichero train.csv de la competicion (el split de validacion fijo se mantuvo aparte). Las soluciones las genero el profesor Qwen/Qwen3-4B-Instruct-2507 con 4 muestreos por problema a temperatura 0,7; solo se conservaron las soluciones cuya respuesta final coincide con la referencia, con hasta 2 soluciones distintas por problema, resultando en 2327 ejemplos de entrenamiento. No se usaron problemas ni respuestas del conjunto de test. La innovacion practica es el filtrado por exactitud de la respuesta final para garantizar la calidad del razonamiento destilado y el formato de salida canonico (entero, decimal con punto o fraccion reducida a/b).

## Capacidades

- Razonamiento aritmetico paso a paso sobre problemas verbales de matematicas de nivel de quinto de primaria en ucraniano.
- Generacion de cadenas de razonamiento explicitas seguidas de una linea final con el formato "Відповідь: <numero>".
- Normalizacion de la respuesta a formato canonico: entero sin espacios, decimal con punto sin ceros finales o fraccion reducida a/b.
- Especializacion monoidioma: el entrenamiento y la evaluacion se limitan al ucraniano.
- No se documenta soporte de tool calling, function calling, agentes multi-paso, vision, audio ni modo de razonamiento extendido mas alla de la cadena de pasos entrenada.
- No se documentan capacidades multilingues ni de codigo; el adaptador esta orientado exclusivamente a matematicas escolares.

## Casos de uso

- Correccion automatica de deberes de matematicas en ucraniano: el modelo produce una respuesta en formato canonico que se puede comparar por exact match contra la solucion de referencia, lo que simplifica la evaluacion sin postprocesado.
- Tutoria educativa paso a paso: al generar el razonamiento completo antes de la respuesta final, sirve para mostrar al alumno el procedimiento y no solo el resultado.
- Generacion de datasets sinteticos de matematicas en ucraniano: el adaptador puede producir soluciones razonadas que, tras validacion, alimenten otros entrenamientos o bancos de ejercicios.
- Evaluacion comparativa de modelos en idiomas de bajos recursos: sirve como referencia de cuanto mejora un LoRA especializado frente al modelo base con few-shot (95,8 % frente a 91,8 % en el split fijo).
- Integracion en pipelines de evaluacion automatica: el formato de salida fijo permite parsear la respuesta con una expresion regular sobre el ultimo "Відповідь:".
- Prototipado de asistentes educativos en ucraniano: al ser un adaptador de 0,2 GB fusionable sobre el modelo base, se puede desplegar en entornos con recursos limitados para pruebas de concepto.
- Investigacion sobre destilacion de razonamiento: el flujo profesor Qwen3-4B, filtrado por exactitud y SFT con Unsloth es replicable para otros idiomas o dominios.

## Benchmarks y rendimiento

| Benchmark | MamayLM-4B-uk-math-lora | Modelo base con few-shot |
|---|---|---|
| Exactitud en validacion fija (306 problemas, greedy) | 95,8 % | 91,8 % |

No se han publicado otros resultados de benchmarks (MMLU, GSM8K, HumanEval u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo base de 4B en float32 requiere aproximadamente 16 GB; en 4 bits, alrededor de 3-4 GB, aunque la model card advierte de que Gemma 3 desborda en float16 y recomienda float32 para la carga.
- GPU recomendadas: T4 fue suficiente para el entrenamiento QLoRA; para inferencia en float32 se recomienda al menos una GPU con 16 GB o superior (A100, H100, RTX 4090, RTX A4000).
- Cabe en GPU de consumo: si, en tarjetas con 16 GB o mas en float32; en configuraciones de 8 GB conviene usar cuantizacion, con la cautela del desbordamiento en float16.
- Opciones de despliegue: transformers con peft (merge_and_unload), vLLM y llama.cpp tras fusionar y convertir los pesos; no se documentan recetas especificas para Ollama o TGI.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MamayLM-4B-uk-math-lora | 4B (base) + LoRA | no disponible | 95,8 % en validacion fija propia | gemma | Hugging Face |
| INSAIT-Institute/MamayLM-Gemma-3-4B-IT-v1.0 | 4B | no disponible | 91,8 % con few-shot en la misma validacion | gemma | Hugging Face |
| Qwen/Qwen3-4B-Instruct-2507 | 4B | no disponible | no evaluado en esta validacion | no disponible en la informacion | Hugging Face |

La comparativa se limita a los modelos citados en la informacion proporcionada; no se dispone de datos de otros adaptadores matematicos en ucraniano para contrastar.

## Limitaciones y advertencias

- Dominio muy restringido: solo problemas verbales de matematicas de quinto de primaria en ucraniano; no es un modelo generalista.
- Riesgo de alucinacion en el razonamiento: aunque la respuesta final sea correcta, los pasos intermedios pueden contener errores o justificaciones inconsistentes.
- Dependencia del formato de prompt exacto usado en entrenamiento; fuera de ese prompt el rendimiento puede degradarse.
- Monoidioma: no se ha entrenado ni evaluado en castellano ni en otros idiomas.
- Licencia gemma: el uso comercial y la redistribucion estan sujetos a los terminos de la licencia Gemma, que imponen restricciones y obligaciones de atribucion.
- Advertencia tecnica: Gemma 3 desborda en float16, por lo que la carga en ese tipo puede producir resultados incorrectos; usar float32 o cuantizacion validada.
- El adaptador se entreno con datos generados por un profesor (Qwen3-4B) y filtrados por exactitud; puede heredar sesgos o patrones del profesor.
- No se documentan resultados en el conjunto de test de la competicion ni evaluaciones independientes.

## Enlaces

- Adaptador en Hugging Face: https://huggingface.co/BohdanZasymovych/MamayLM-4B-uk-math-lora
- Modelo base: https://huggingface.co/INSAIT-Institute/MamayLM-Gemma-3-4B-IT-v1.0
- Modelo profesor: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
