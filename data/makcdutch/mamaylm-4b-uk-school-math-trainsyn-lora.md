# MakcDutch/MamayLM-4B-uk-school-math-trainsyn-lora

## Resumen

MamayLM-4B-uk-school-math-trainsyn-lora es un adaptador LoRA para el modelo INSAIT-Institute/MamayLM-Gemma-3-4B-IT-v1.0, desarrollado por el usuario MakcDutch en el contexto de la asignatura UCU AI 2026 (HW4). El adaptador especializa el modelo base en la resolución de problemas de matemáticas escolares de quinto grado en ucraniano, un nicho poco cubierto por los modelos generalistas. El problema que resuelve es la generación fiable de soluciones verificables a enunciados aritméticos en ucraniano, mediante dos formatos de respuesta: un plan corto seguido de un programa Python ejecutable (pot) y una cadena de razonamiento textual que termina en la respuesta numérica (cot).

El modelo base es un Gemma 3 de 4B parámetros, ajustado previamente por INSAIT-Institute para instrucciones en búlgaro y adaptado al ucraniano por el autor. Sobre esa base, el LoRA entrena con 11 013 soluciones generadas por Qwen/Qwen3-8B en modo no-thinking, filtradas por verificación contra la respuesta de referencia. El adaptador ocupa solo 0,2 GB, lo que lo hace ligero de distribuir y de aplicar sobre el modelo base.

La relevancia de esta ficha radica en su enfoque de destilación verificada: no se aceptan soluciones sin comprobar, y se combinan formatos program-of-thought y chain-of-thought con un mecanismo de voto adaptativo que alcanza el 100 % de precisión en el conjunto de validación reportado. Es un ejemplo práctico de cómo un adaptador pequeño puede especializar un modelo de 4B en una tarea concreta con garantías de corrección.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Gemma 3) con adaptador LoRA sobre las capas de atención y MLP del modelo de lenguaje |
| Parametros totales | 4B en el modelo base; el adaptador LoRA tiene r=16, alpha=16 (número exacto de parámetros del adaptador no disponible) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la información proporcionada (el entrenamiento usó max length 1024) |
| Tipos de cuantizacion | QLoRA 4-bit para entrenamiento; el adaptador se distribuye en safetensors. Cuantizaciones de inferencia del modelo fusionado no disponibles |
| Idiomas soportados | Ucraniano (uk) |
| Licencia | Gemma (licencia de Google para modelos Gemma) |
| Formato de pesos | Safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre MamayLM-Gemma-3-4B-IT-v1.0, un transformer decoder-only de la familia Gemma 3 con 4B parámetros. El entrenamiento emplea Unsloth QLoRA con base cuantizada a 4 bits, rango LoRA r=16, alpha=16, aplicado a las capas de atención y MLP del modelo de lenguaje (no se mencionan las capas de visión). Se usó learning rate 0,0002, schedule coseno, 1 época, batch efectivo 16, longitud máxima 1024 y precisión fp16 sobre una Tesla T4 durante 115 minutos. La pérdida se calcula únicamente sobre el turno del asistente.

Los datos de entrenamiento consisten en 11 013 soluciones generadas por Qwen/Qwen3-8B en modo no-thinking, conservadas solo si se verificaban contra la respuesta de referencia (salida de programa o respuesta final). Los problemas provienen de la parte de entrenamiento del train.csv de HW4 (excluyendo el 20 % fijo de validación) más problemas sintéticos generados con scripts Python propios, con respuestas calculadas por código y eliminando enunciados que aparecían en validación o test. Se entrenaron dos formatos con los mismos prompts que en inferencia: pot (plan corto + programa Python ejecutado por el llamante) y cot (razonamiento paso a paso terminado en "Відповідь: <número>"). La innovación destacable es la destilación verificada por ejecución y el mecanismo adaptive_sc, que combina pot y cot con votación sobre 8 muestras adicionales de cada formato (T=0,7) cuando no coinciden.

## Capacidades

- Resolución de problemas de matemáticas escolares de quinto grado en ucraniano, con enunciados de tipo word problem.
- Generación en formato program-of-thought (pot): plan corto seguido de un programa Python que el llamante ejecuta para obtener la respuesta.
- Generación en formato chain-of-thought (cot): razonamiento textual paso a paso que finaliza con la etiqueta "Відповідь: <número>".
- Modo adaptativo (adaptive_sc): compara las respuestas greedy de pot y cot y, si discrepan, vota sobre 8 muestras adicionales de cada formato con temperatura 0,7.
- Comprensión y generación en ucraniano para el dominio matemático entrenado.
- No se documentan capacidades de tool calling, function calling, agentes multi-paso, visión, audio ni modo thinking en la información proporcionada.

## Casos de uso

- Corrección automática de deberes de matemáticas: el adaptador genera un programa Python verificable (pot) para cada enunciado, de modo que el sistema educativo puede ejecutar el código y comparar el resultado con la respuesta del alumno, reduciendo falsos positivos frente a una simple comparación de texto.
- Tutoría de matemáticas en ucraniano: con el formato cot, el modelo produce explicaciones paso a paso terminadas en la respuesta numérica, adecuadas para mostrar al estudiante el razonamiento completo de un problema de quinto grado.
- Generación de bancos de ejercicios con solución verificada: el pipeline pot permite crear nuevos enunciados sintéticos y validar automáticamente sus respuestas ejecutando el programa generado, útil para ampliar datasets educativos en ucraniano.
- Evaluación de sistemas de razonamiento matemático: el conjunto de validación de 306 problemas estratificado por habilidad sirve como referencia para comparar estrategias de decodificación (pot, cot, adaptive_sc) en modelos pequeños.
- Integración en asistentes de estudio offline: al ser un adaptador de 0,2 GB sobre un modelo de 4B, puede desplegarse en entornos con recursos limitados para resolver problemas aritméticos sin depender de APIs externas.
- Investigación en destilación verificada: el método de filtrar soluciones de Qwen3-8B por verificación contra la respuesta de referencia es replicable para otros dominios e idiomas de bajos recursos, como base para experimentos de destilación con garantías de corrección.
- Preprocesamiento de datos educativos: el modelo puede etiquetar o normalizar respuestas numéricas en ucraniano dentro de pipelines de limpieza de corpus escolares, usando el normalizador de respuestas incluido en el repositorio del proyecto.

## Benchmarks y rendimiento

Resultados de validación reportados por el autor sobre 306 problemas (20 % de train.csv, estratificado por habilidad):

| Metodo | Precision |
|---|---|
| pot | 99,0 % |
| cot | 95,1 % |
| pot→cot fallback | 99,0 % |
| adaptive_sc | 100,0 % |

No se han publicado resultados en benchmarks estándar (MMLU, GSM8K, HumanEval) en la información disponible. Las cifras anteriores corresponden únicamente al conjunto de validación interno del proyecto HW4 y no son directamente comparables con benchmarks públicos.

## Requisitos de hardware

- VRAM estimada para inferencia: el adaptador LoRA añade un coste mínimo; el modelo base de 4B en fp16 requiere aproximadamente 8 GB de VRAM, y en cuantización 4-bit alrededor de 3-4 GB (estimación orientativa, no confirmada en la información proporcionada).
- GPU recomendadas: el entrenamiento se realizó en una Tesla T4; para inferencia son suficientes GPUs consumer con 8 GB o más, como RTX 3060, RTX 4060 Ti o RTX 4090.
- Cabe en GPU consumer: sí, especialmente con cuantización 4-bit, aunque el adaptador se distribuye para aplicarse sobre el modelo base.
- Opciones de despliegue: PEFT para cargar el adaptador sobre el modelo base; el ecosistema Unsloth para fusión y cuantización; llama.cpp, Ollama o vLLM tras fusionar el adaptador con el modelo base y convertir a GGUF (no documentado explícitamente en la información disponible).
- Latencia y throughput: no disponibles. El entrenamiento consumió 115 minutos en una T4 para 1 época con batch efectivo 16 y longitud máxima 1024.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MamayLM-4B-uk-school-math-trainsyn-lora | 4B (base) + LoRA r=16 | No disponible | Matemáticas escolares en ucraniano, pot/cot | Gemma | Hugging Face (adaptador) |
| INSAIT-Institute/MamayLM-Gemma-3-4B-IT-v1.0 | 4B | No disponible | Instrucciones en búlgaro/ucraniano | Gemma | Hugging Face |
| Qwen/Qwen3-8B | 8B | No disponible | Propósito general, multilingüe | No disponible | Hugging Face |

No se dispone de datos de benchmarks comparables entre estos modelos en la información proporcionada, por lo que la comparación se limita a parámetros, licencia y disponibilidad.

## Limitaciones y advertencias

- El adaptador está especializado exclusivamente en problemas de matemáticas de quinto grado en ucraniano; su rendimiento fuera de ese dominio o idioma no está evaluado y probablemente sea deficiente.
- El 100 % de precisión de adaptive_sc se midió sobre 306 problemas de validación del propio proyecto; no hay garantía de que se mantenga en problemas externos o de mayor dificultad.
- Las soluciones de entrenamiento provienen de Qwen3-8B y pueden heredar sesgos o errores de ese modelo, aunque se filtraron por verificación contra la respuesta de referencia.
- El formato pot requiere que el llamante ejecute el código Python generado; esto introduce riesgos de seguridad si el código no se ejecuta en un entorno aislado.
- La licencia Gemma impone restricciones de uso comercial y obligaciones de atribución; es necesario revisar los términos de Google antes de un despliegue en producción.
- El modelo base es un ajuste de INSAIT-Institute sobre Gemma 3, por lo que se acumulan las limitaciones y sesgos del modelo original, no documentadas en esta ficha.
- No se documentan capacidades de tool calling, agentes, visión ni audio; no deben asumirse.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica ausencia de validación por parte de la comunidad.

## Enlaces

- Hugging Face del adaptador: https://huggingface.co/MakcDutch/MamayLM-4B-uk-school-math-trainsyn-lora
- Modelo base: https://huggingface.co/INSAIT-Institute/MamayLM-Gemma-3-4B-IT-v1.0
- Modelo generador de soluciones: https://huggingface.co/Qwen/Qwen3-8B
- Repositorio del proyecto (hw4lib.py, prompts y ejecutor de código): no disponible como enlace en la información proporcionada
- Paper o blog del proyecto: no disponible en la información proporcionada
