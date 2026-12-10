# Lloydwqe23/gemma-3-4b-it-ukr-math-code-verified-lora

## Resumen

El modelo `Lloydwqe23/gemma-3-4b-it-ukr-math-code-verified-lora` es un adaptador LoRA (PEFT) sobre el modelo base `google/gemma-3-4b-it`, desarrollado por el usuario Lloydwqe23 en el contexto del curso UCU AI 2026 (HW4). Su proposito es resolver problemas de matematicas de quinto grado en ucraniano mediante la generacion de un pequeno programa en Python cuyo valor impreso constituye la respuesta final. El adaptador no responde directamente con el resultado numerico, sino que produce codigo ejecutable como mecanismo de razonamiento (tool-use).

El modelo aborda un problema concreto: mejorar la precision en tareas aritmeticas de primaria en ucraniano frente al modelo base, que ya parte de una base solida (87,9% con enfoque de codigo y 79,7% con cadena de pensamiento). El adaptador alcanza un 99,3% de precision en un split de validacion fijo de 306 problemas, mediante una receta de destilacion desde `Qwen/Qwen3-4B-Instruct-2507` con verificacion por ejecucion y testing metamorfico.

Es relevante como ejemplo de pipeline de destilacion verificada: cada programa generado se ejecuta y solo se conserva si su salida coincide con la respuesta de referencia, ademas de someterse a pruebas metamorficas para eliminar programas que aciertan por la razon equivocada. El repositorio ocupa 0,2 GB y esta etiquetado con `peft`, `safetensors`, `lora`, `unsloth` y `tool-use`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer decoder-only Gemma 3 (modelo base google/gemma-3-4b-it) |
| Parametros totales | 4B en el modelo base; el adaptador LoRA es un subconjunto (r=16, alpha=16) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (el entrenamiento uso max length 1024) |
| Tipos de cuantizacion | no disponible como artefacto publicado; el entrenamiento uso QLoRA con base en 4 bits |
| Idiomas soportados | ucraniano (uk) |
| Licencia | no disponible |
| Formato de pesos | safetensors (adaptador PEFT) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre `google/gemma-3-4b-it`, un transformer decoder-only multimodal de 4B parametros. El LoRA se entrena con QLoRA (base cuantizada a 4 bits) usando Unsloth en una unica GPU T4, con r=16, alpha=16, dropout 0, aplicado a todas las capas lineales del modelo de lenguaje, con la perdida calculada solo en los turnos del asistente. El optimizador es AdamW de 8 bits, learning rate 2e-4, schedule lineal, 2 epocas, batch efectivo 16 y longitud maxima 1024.

Los datos de entrenamiento combinan 1220 problemas reales del split de entrenamiento del dataset del curso (Kmit Math 5, solo texto) y 800 problemas sinteticos generados por plantillas para seis habilidades (F-REDUCE, N-ROUND, F-MIXED, N-DIVREM, P-PCT, D-MUL10). Las soluciones fueron escritas por el modelo profesor `Qwen/Qwen3-4B-Instruct-2507` (1 greedy + 4 muestras, T=0.7) y cada programa se ejecuto, conservandose solo si su salida coincidia con la respuesta de referencia (hasta 2 programas verificados por problema). Ademas se aplico testing metamorfico: un programa con respuesta correcta se reejecuta con los numeros de 8 problemas nuevos de la misma plantilla y solo se conserva si acierta los 8, eliminando programas que aciertan por la razon equivocada. El dataset final contiene 3128 ejemplos (2041 reales, 1087 sinteticos). No se usaron modelos propietarios ni los problemas de test.

## Capacidades

- Generacion de codigo Python como mecanismo de razonamiento para resolver problemas aritmeticos de primaria.
- Razonamiento matematico en ucraniano sobre problemas de quinto grado (reduccion de fracciones, redondeo, division con resto, porcentajes, multiplicacion por potencias de 10, operaciones mixtas).
- Tool-use implicito: el modelo produce un bloque de codigo que debe ejecutarse externamente para obtener la respuesta.
- Capacidades heredadas del modelo base Gemma 3 4B-it (generacion de texto, vision, instrucciones generales), aunque el adaptador esta especializado y no se documenta su comportamiento fuera del dominio matematico.
- Capacidades multilingues limitadas al ucraniano en el dominio entrenado.

## Casos de uso

- Correccion automatica de problemas matematicos escolares en ucraniano: el adaptador genera un programa cuya ejecucion produce la respuesta, permitiendo validar la solucion de forma determinista en lugar de confiar en la salida textual del modelo.
- Generacion de material didactico verificado: dado un problema de primaria, se obtiene codigo ejecutable que puede integrarse en un banco de ejercicios con respuesta comprobable.
- Pipeline de evaluacion de modelos matematicos: sirve como referencia de destilacion verificada para comparar estrategias de cadena de pensamiento frente a generacion de codigo.
- Asistente educativo para estudiantes ucranianos: el sistema ejecuta el codigo generado y devuelve el numero resultante, reduciendo errores aritmeticos frente a la respuesta directa.
- Investigacion en destilacion y verificacion: el repositorio documenta una receta reproducible (filtro por ejecucion + testing metamorfico) aplicable a otros dominios de matematicas escolares.
- Prototipado de agentes con tool-use: el modelo ejemplifica el patron de delegar el calculo a un interprete de Python, util para disenar agentes que combinan LLM e intérprete de codigo.
- Generacion de problemas sinteticos etiquetados: las plantillas y la funcion de etiquetado descritas pueden reutilizarse para ampliar datasets de matematicas en ucraniano.

## Benchmarks y rendimiento

Resultados de validacion sobre un split fijo de 306 problemas (decodificacion greedy), segun la model card:

| Modelo / configuracion | Precision |
|---|---|
| Gemma-3-4B-it base, cadena de pensamiento | 79,7% |
| Gemma-3-4B-it base, codigo (1 programa) | 87,9% |
| Misma receta, solo datos reales, filtro por respuesta | 99,0% |
| Misma receta, + sinteticos, filtro por respuesta | 98,7% |
| Este adaptador, codigo (1 programa) | 99,3% |

No se han publicado resultados de benchmarks estandar (MMLU, GSM8K, HumanEval) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el adaptador se aplica sobre Gemma 3 4B-it; en 4 bits el modelo base ocupa aproximadamente 2,5-3 GB, y en fp16 alrededor de 8 GB. El adaptador LoRA anade un coste marginal.
- GPU recomendadas: el entrenamiento se realizo en una unica T4 (16 GB). Para inferencia es suficiente una GPU consumer con 8 GB o mas en cuantizacion de 4 bits.
- Cabe en GPU consumer: si, en tarjetas como RTX 3060 12 GB, RTX 4060 Ti 16 GB o RTX 4090, especialmente con cuantizacion.
- Opciones de despliegue: PEFT + Transformers (carga del adaptador sobre el modelo base), vLLM con soporte de adaptadores LoRA, llama.cpp/Ollama si se fusiona el adaptador y se convierte a GGUF. El flujo requiere un interprete de Python externo para ejecutar el codigo generado.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Precision (split 306) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este adaptador (Gemma-3-4B-it + LoRA) | 4B + LoRA | no disponible | 99,3% (codigo) | no disponible | Hugging Face |
| Gemma-3-4B-it base | 4B | no disponible | 87,9% (codigo) / 79,7% (CoT) | Gemma Terms | Hugging Face |
| Qwen3-4B-Instruct-2507 (profesor) | 4B | no disponible | no disponible | no disponible | Hugging Face |

No se dispone de datos de benchmarks comparables con otros adaptadores especializados en matematicas en ucraniano en la informacion proporcionada.

## Limitaciones y advertencias

- Especializado exclusivamente en matematicas de quinto grado en ucraniano; su rendimiento fuera de ese dominio no esta documentado y probablemente degrade las capacidades generales del modelo base.
- Requiere un entorno de ejecucion de codigo (interprete de Python) para obtener la respuesta; sin ejecucion, la salida del modelo no es directamente utilizable.
- Riesgo de alucinacion en problemas fuera de las plantillas entrenadas; la verificacion por ejecucion mitiga errores aritmeticos pero no garantiza correccion semantica.
- La licencia no esta declarada en la informacion disponible, por lo que el uso comercial queda sin clarificar y ademas hereda las condiciones del modelo base Gemma.
- El modelo base se entreno con QLoRA en una unica T4 con 2 epocas y longitud maxima 1024; problemas con enunciados mas largos pueden quedar truncados.
- No se han publicado evaluaciones independientes ni benchmarks estandar; las cifras de precision provienen del propio autor sobre un split fijo.
- El repositorio tiene 0 descargas y 0 likes, sin validacion externa de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/Lloydwqe23/gemma-3-4b-it-ukr-math-code-verified-lora
- Modelo base: https://huggingface.co/google/gemma-3-4b-it
- Modelo profesor: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
- Unsloth: https://github.com/unslothai/unsloth
- PEFT: https://github.com/huggingface/peft
