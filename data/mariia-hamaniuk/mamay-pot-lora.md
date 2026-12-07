# Mariia-Hamaniuk/mamay-pot-lora

## Resumen

`Mariia-Hamaniuk/mamay-pot-lora` es un adaptador LoRA (PEFT) entrenado sobre el modelo base `INSAIT-Institute/MamayLM-Gemma-3-4B-IT-v1.0`, un modelo de 4 mil millones de parametros derivado de la familia Gemma 3. El adaptador esta especializado en la resolucion de problemas matematicos de tipo "word problem" de quinto grado en ucraniano mediante la estrategia de program-of-thought (PoT): en lugar de responder directamente, el modelo genera un programa corto en Python que almacena el resultado en una variable `answer`, y ese programa se ejecuta externamente para obtener la solucion.

El modelo resuelve un problema concreto y muy acotado: la evaluacion automatica de razonamiento matematico en ucraniano con verificacion determinista del resultado. Al delegar el calculo en un interprete de Python, se elimina el error aritmetico del propio modelo de lenguaje, lo que resulta relevante para pipelines de evaluacion educativa y para investigacion sobre tecnicas de PoT en modelos pequenos.

Se distribuye como adaptador de 0,2 GB en formato safetensors, con licencia Gemma y soporte exclusivo del idioma ucraniano. No es un modelo de proposito general: es un artefacto de investigacion ligado a un conjunto de datos de competicion y a un repositorio de codigo externo para el prompt y la extraccion de la respuesta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer decoder-only (Gemma 3 4B) |
| Parametros totales | No disponible (adaptador LoRA con r=16 sobre el modelo base de 4B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (heredada del modelo base Gemma 3 4B) |
| Tipos de cuantizacion | No disponible (entrenado en 16-bit LoRA; el adaptador se publica en safetensors) |
| Idiomas soportados | Ucraniano (uk) |
| Licencia | Gemma |
| Formato de pesos | safetensors (adaptador PEFT) |
| Libreria | peft |
| Tamano del repositorio | 0,2 GB |
| Modelo base | INSAIT-Institute/MamayLM-Gemma-3-4B-IT-v1.0 |
| Rango LoRA / alpha | r=16 / alpha=16 |
| Descargas / likes | 0 / 0 |

## Arquitectura y entrenamiento

El adaptador se aplica sobre todas las proyecciones de atencion y MLP del modelo de lenguaje del base MamayLM-Gemma-3-4B-IT. El entrenamiento se realizo con Unsloth en precision de 16 bits, rango r=16 y alpha=16, durante 2 epocas con learning rate 2e-4, schedule coseno, batch efectivo de 16 y calculo de perdida solo sobre las respuestas. Todo el entrenamiento se ejecuto en una unica GPU T4.

Los datos de entrenamiento combinan tres fuentes. Primero, el split de entrenamiento (80% "fit" de `train.csv`, estratificado por habilidad con semilla 42); el 20% de validacion nunca se usa para entrenar. Segundo, soluciones generadas por un profesor: `Qwen/Qwen3-4B` en modo sin thinking, temperatura 0,7 y 4 muestras por problema, conservando solo programas cuya ejecucion producia exactamente la respuesta de referencia y como maximo 2 programas por problema. Tercero, problemas sinteticos generados con una plantilla propia que cubre 29 habilidades y calcula respuestas exactas, descartando los que coinciden con enunciados de validacion o test. El numero total de ejemplos aparece como marcador `<N>` sin rellenar en la model card, por lo que no esta disponible. La innovacion principal es el uso de program-of-thought con verificacion por ejecucion: el modelo no calcula, escribe codigo que se ejecuta fuera.

## Capacidades

- Generacion de programas Python cortos a partir de un enunciado matematico en ucraniano, con el resultado almacenado en la variable `answer`.
- Razonamiento matematico de nivel de quinto grado (problemas de palabras) en ucraniano.
- Estrategia program-of-thought: separa el razonamiento linguistico del calculo aritmetico.
- Inferencia con self-consistency: la model card reporta resultados con 8 muestras, lo que implica capacidad de generar multiples programas por problema.
- No se documenta soporte de tool calling, function calling generico, agentes multi-paso, vision ni audio.
- Capacidad multilingue limitada al ucraniano segun la etiqueta de idioma del repositorio.
- No se documenta modo thinking explicito; el profesor Qwen3 se uso en modo sin thinking.

## Casos de uso

- Evaluacion automatica de problemas matematicos escolares en ucraniano: el adaptador genera un programa por enunciado y un ejecutor externo produce la respuesta, lo que permite corregir de forma determinista y auditable en lugar de comparar texto libre.
- Investigacion sobre program-of-thought en modelos pequenos: sirve como punto de partida reproducible (LoRA r=16, Unsloth, una T4) para estudiar si un modelo de 4B puede delegar el calculo en codigo ejecutable.
- Generacion de datasets sinteticos verificados: el pipeline de filtrado por ejecucion (solo se conservan programas cuya salida coincide con la referencia) es reutilizable para construir corpus de razonamiento matematico con etiquetas exactas.
- Tutoria educativa asistida: dado un problema de quinto grado, el sistema puede mostrar el programa generado como explicacion paso a paso del calculo, util en plataformas de aprendizaje de matematicas en ucraniano.
- Benchmarking de estrategias de inferencia: la model card compara prompting directo, greedy y self-consistency con 8 muestras, por lo que el adaptador sirve para medir la ganancia de PoT y de muestreo multiple en un dominio controlado.
- Prototipado de asistentes de resolucion de problemas con verificacion: en un pipeline de produccion, el programa generado se ejecuta en un sandbox y solo se acepta la respuesta si la ejecucion termina sin error, lo que reduce el riesgo de alucinacion aritmetica.

## Benchmarks y rendimiento

La model card incluye una tabla de exactitud de validacion sobre 306 problemas de `train.csv`, pero los valores aparecen como marcadores `<acc>` sin rellenar en la informacion proporcionada.

| Modelo / inferencia | Exactitud |
|---|---|
| MamayLM base, mejor prompting | no disponible |
| Este adaptador, greedy | no disponible |
| Este adaptador, self-consistency (8 muestras) | no disponible |

No se han publicado resultados de benchmarks estandar (MMLU, GSM8K, HumanEval) en la informacion disponible.

## Requisitos de hardware

- El adaptador pesa 0,2 GB, pero requiere cargar el modelo base MamayLM-Gemma-3-4B-IT-v1.0 (4B parametros) para inferencia.
- VRAM estimada: no disponible en la informacion proporcionada; depende de la cuantizacion del modelo base y del backend.
- GPU recomendadas: el entrenamiento se realizo en una T4, lo que indica que el adaptador es ligero; la inferencia del base de 4B es viable en GPUs consumer con cuantizacion, aunque no se documentan cifras concretas.
- Opciones de despliegue: PEFT con Transformers para cargar el adaptador; no se documenta soporte explicito de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.
- Requiere un ejecutor externo de Python (sandbox) para obtener la respuesta final a partir del programa generado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este adaptador (mamay-pot-lora) | LoRA sobre 4B | no disponible | PoT en ucraniano, grado 5 | Gemma | Hugging Face, 0 descargas |
| INSAIT-Institute/MamayLM-Gemma-3-4B-IT-v1.0 | 4B | no disponible | Modelo base instruct en ucraniano | Gemma | Hugging Face |
| Qwen/Qwen3-4B | 4B | no disponible | Modelo general, usado como profesor | no disponible en la informacion | Hugging Face |

No se dispone de datos de rendimiento comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Dominio muy restringido: solo problemas matematicos de quinto grado en ucraniano; no es un modelo de proposito general.
- Dependencia de un ejecutor externo: la respuesta final solo es valida si el programa se ejecuta en un sandbox seguro; el modelo por si solo no devuelve la solucion numerica.
- La model card contiene marcadores sin rellenar (`<N>`, `<acc>`, ``), por lo que no se pueden verificar el tamano del dataset ni la exactitud reportada.
- Riesgo de alucinacion en el codigo generado: programas sintacticamente validos pero logicamente incorrectos pueden ejecutarse y producir respuestas erroneas sin error de ejecucion.
- Sesgos conocidos: no documentados en la informacion disponible.
- Restricciones de licencia: licencia Gemma, con las condiciones de uso de la familia Gemma para uso comercial; conviene revisar los terminos antes de desplegar.
- Idiomas: solo ucraniano; el rendimiento en otros idiomas no esta documentado.
- Repositorio sin descargas ni likes y creado en diciembre de 2026, sin senales de validacion por parte de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/Mariia-Hamaniuk/mamay-pot-lora
- Modelo base: https://huggingface.co/INSAIT-Institute/MamayLM-Gemma-3-4B-IT-v1.0
- Modelo profesor: https://huggingface.co/Qwen/Qwen3-4B
- Repositorio de codigo (prompts y ejecutor): no disponible (la model card referencia `` sin rellenar)
