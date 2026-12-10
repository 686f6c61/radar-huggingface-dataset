# MakcDutch/MamayLM-4B-uk-school-math-train-lora

## Resumen

MamayLM-4B-uk-school-math-train-lora es un adaptador LoRA entrenado sobre el modelo base INSAIT-Institute/MamayLM-Gemma-3-4B-IT-v1.0, un fine-tune en ucraniano de Gemma 3 de 4B parametros desarrollado por el INSAIT Institute. El adaptador lo publica el usuario MakcDutch como entrega del trabajo practico 4 del curso UCU AI 2026, y su objetivo concreto es resolver problemas de matematicas escolares de quinto grado (problemas de enunciado) en ucraniano.

El modelo no es un modelo completo, sino un adaptador PEFT de aproximadamente 0,2 GB que se aplica sobre los pesos del modelo base. Se entrenó con QLoRA en 4 bits mediante Unsloth, con rango 16 y alpha 16, durante 2 epocas sobre 2413 soluciones generadas por Qwen3-8B en modo no-thinking y verificadas contra la respuesta de referencia. El adaptador no modifica el tokenizador ni la arquitectura del modelo base.

Su relevancia es acotada pero clara: demuestra un flujo de destilación y verificacion automatica para un dominio muy especifico (matematicas de primaria en ucraniano) con recursos minimos (una sola Tesla T4, 49 minutos de entrenamiento) y reporta una precision de validacion del 97,7 % en el modo de programa de Python y del 100 % con el modo adaptativo de auto-consistencia sobre 306 problemas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA sobre transformer decoder-only (Gemma 3 4B) |
| Parametros totales | no disponible (adaptador LoRA; el base es de 4B) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (heredada del base Gemma 3 4B) |
| Tipos de cuantizacion | base entrenado en 4 bits; el adaptador se distribuye en safetensors |
| Idiomas soportados | ucraniano (uk) |
| Licencia | gemma (Gemma Terms of Use) |
| Formato de pesos | safetensors (adaptador PEFT) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre MamayLM-Gemma-3-4B-IT-v1.0, un fine-tune en ucraniano del modelo Gemma 3 de 4B parametros de Google DeepMind. La adaptacion LoRA se inserta en las capas de atencion y en las capas MLP del modelo de lenguaje, con rango r=16 y alpha=16. El entrenamiento se realizo con Unsloth QLoRA sobre el modelo base cuantizado a 4 bits, con learning rate 0,0002, scheduler coseno, 2 epocas, batch efectivo de 16 y longitud maxima de 1024 tokens, en una Tesla T4 con fp16 durante 49 minutos. La funcion de perdida se calcula unicamente sobre el turno del asistente.

Los datos de entrenamiento son 2413 soluciones generadas por Qwen/Qwen3-8B en modo no-thinking, filtradas para conservar solo aquellas cuya respuesta final coincide con la respuesta de referencia (salida de programa o respuesta final). Los problemas provienen de la particion de entrenamiento de `train.csv` del trabajo practico, excluyendo el 20 % reservado para validacion estratificada por habilidad. Se usan dos formatos con los mismos prompts que en inferencia: `pot` (plan corto y programa de Python que ejecuta el llamador) y `cot` (razonamiento paso a paso que termina en `Відповідь: <numero>`). No se documenta el uso de RLHF ni DPO.

## Capacidades

- Resolucion de problemas de enunciado de matematicas de quinto grado en ucraniano.
- Generacion de programas de Python intermedios para calcular la respuesta (formato `pot`), con ejecucion externa por parte del llamador.
- Razonamiento paso a paso en texto con respuesta final normalizada (formato `cot`).
- Soporte de auto-consistencia adaptativa: comparacion de respuestas greedy `pot` y `cot` y votacion sobre 8 muestras adicionales de cada formato con temperatura 0,7 cuando no coinciden.
- No se documenta soporte de tool calling, function calling, agentes, vision ni audio.
- Capacidad multilingue limitada al ucraniano para esta tarea; el modelo base soporta mas idiomas, pero el adaptador no fue entrenado para ellos.

## Casos de uso

- Correccion automatica de deberes de matematicas de primaria en ucraniano: el adaptador resuelve problemas de enunciado y devuelve la respuesta numerica normalizada, lo que permite comparar con la solucion del alumno y generar feedback inmediato.
- Generacion de soluciones paso a paso para plataformas educativas: el formato `cot` produce explicaciones en ucraniano que terminan en `Відповідь: <numero>`, utiles como contenido de apoyo al estudiante.
- Banco de problemas con solucion verificada: el flujo de destilacion con verificacion contra respuesta de referencia sirve para ampliar un dataset de problemas resueltos sin anotacion manual.
- Evaluacion de modelos matematicos en ucraniano: el adaptador y su particion de validacion estratificada por habilidad permiten comparar estrategias de decodificacion (`pot`, `cot`, fallback, auto-consistencia) de forma reproducible.
- Prototipado de tutores conversacionales en ucraniano: integrado sobre el modelo base, puede gestionar dialogos multi-turno sobre problemas de matematicas escolares, aunque el adaptador no fue entrenado especificamente para conversacion.
- Investigacion sobre destilacion de modelos grandes a adaptadores pequenos: el repositorio documenta el pipeline completo (generacion con Qwen3-8B, filtrado por verificacion, entrenamiento QLoRA en una T4) y sirve como referencia metodologica para dominios de bajo recurso.

## Benchmarks y rendimiento

Resultados de validacion reportados por el autor sobre 306 problemas (20 % de `train.csv`, estratificado por habilidad):

| Metodo | Precision |
|---|---|
| pot | 97,7 % |
| cot | 90,5 % |
| pot→cot fallback | 97,7 % |
| adaptive_sc | 100,0 % |

No se han publicado resultados de benchmarks estandar (MMLU, GSM8K, HumanEval u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el adaptador en si ocupa unos 0,2 GB; el modelo base Gemma 3 4B requiere aproximadamente 8-9 GB en fp16 y unos 4-5 GB en cuantizacion 4 bits, sin contar el contexto.
- GPU recomendadas: Tesla T4 (usada en el entrenamiento, suficiente para el adaptador), RTX 4090, A100 o H100 para mayor throughput.
- Cabe en GPU de consumo: si, en tarjetas con al menos 8 GB de VRAM para el base en 4 bits, o 12-16 GB en fp16.
- Opciones de despliegue: el adaptador es PEFT, por lo que se carga con la libreria `peft` sobre el base; para servir en produccion se puede fusionar con el base y usar vLLM o TGI. El formato `pot` requiere un ejecutor de codigo externo (el autor remite a `hw4lib.py` en el repositorio del proyecto).
- Latencia y throughput estimados: no disponibles; el entrenamiento completo duro 49 minutos en una Tesla T4.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MamayLM-4B-uk-school-math-train-lora | adaptador sobre 4B | no disponible | LoRA de matematicas escolares en ucraniano | gemma | Hugging Face |
| INSAIT-Institute/MamayLM-Gemma-3-4B-IT-v1.0 | 4B | no disponible | fine-tune general en ucraniano de Gemma 3 | gemma | Hugging Face |
| Qwen/Qwen3-8B | 8B | no disponible | modelo generalista usado para destilar las soluciones | no disponible | Hugging Face |

La comparacion de rendimiento con alternativas no esta disponible: no hay benchmarks publicados para este adaptador mas alla de su validacion interna, y no se documentan resultados de MamayLM-Gemma-3-4B-IT-v1.0 ni de Qwen3-8B en la misma tarea.

## Limitaciones y advertencias

- Dominio muy restringido: solo problemas de matematicas de quinto grado en ucraniano; el rendimiento fuera de ese dominio no esta evaluado.
- El modo `pot` depende de un ejecutor de codigo externo; requiere sandboxing para evitar la ejecucion de codigo generado no confiable.
- La validacion se realizo sobre una particion del mismo `train.csv` del trabajo practico, no sobre un conjunto externo, por lo que la precision del 97,7-100 % puede no generalizar a problemas reales.
- Los datos de entrenamiento son sinteticos (generados por Qwen3-8B y filtrados por coincidencia con la respuesta de referencia), lo que puede introducir sesgos de estilo y de resolucion del modelo generador.
- Riesgo de alucinacion en el formato `cot`: el razonamiento puede ser plausible pero incorrecto; el autor mitiga esto con el fallback a `pot` y la auto-consistencia.
- Licencia Gemma: el uso comercial esta sujeto a los terminos de uso de Gemma, que imponen restricciones y obligaciones de atribucion; conviene revisarlos antes de desplegar en produccion.
- El adaptador no fue entrenado para conversacion multi-turno, tool calling ni otros idiomas; su uso fuera de la tarea declarada es experimental.
- Sin descargas ni likes en el momento de la consulta; no hay evidencia de uso en produccion ni mantenimiento posterior.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/MakcDutch/MamayLM-4B-uk-school-math-train-lora
- Modelo base: https://huggingface.co/INSAIT-Institute/MamayLM-Gemma-3-4B-IT-v1.0
- Modelo generador de datos: https://huggingface.co/Qwen/Qwen3-8B
- Repositorio del proyecto con prompts, ejecutor de codigo y normalizador (`hw4lib.py`): no disponible como enlace directo en la informacion proporcionada.
