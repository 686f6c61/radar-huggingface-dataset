# dhvgop/gemma-3-4b-it-uk-school-math-lora

## Resumen

`dhvgop/gemma-3-4b-it-uk-school-math-lora` es un adaptador LoRA para el modelo Gemma 3 4B instruct de Google, desarrollado por el usuario dhvgop para la competicion de Kaggle *Ukrainian School Math with Small LLMs* (UCU AI 2026 HW4). El adaptador especializa el modelo base en la resolucion de problemas de matematicas de quinto curso de primaria en ucraniano, cubriendo 29 habilidades distintas: aritmetica, decimales, fracciones, conversiones de unidades, porcentajes, ecuaciones, geometria y problemas de movimiento.

La innovacion principal es el formato de respuesta: el modelo no responde directamente, sino que produce un razonamiento breve de una a tres frases seguido de un bloque de codigo Python que calcula el resultado y lo almacena en la variable `answer`, terminando con una linea `Відповідь: <numero>`. Esta estrategia de *program-of-thought* traslada el calculo aritmetico al interprete de Python, eliminando errores de calculo mental que son la principal fuente de fallos en modelos pequenos.

El adaptador se entreno sobre un conjunto de datos generado por destilacion desde Qwen3-4B, con verificacion estricta de cada solucion, y alcanza un 100% de acierto en el split de validacion de 290 problemas, con un 0.99719 en el leaderboard publico de Kaggle. El repositorio ocupa 0.2 GB y solo contiene los pesos del adaptador, no el modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA sobre transformer decoder-only (Gemma 3 4B instruct) |
| Parametros totales | No disponible (adaptador LoRA, r=16, alpha=32) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la model card (heredada del modelo base) |
| Tipos de cuantizacion | No disponible (entrenado en 16-bit; inferencia en float32) |
| Idiomas soportados | Ucraniano (uk) |
| Licencia | Gemma (terminos de uso de Google) |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se aplica exclusivamente sobre las capas lineales del modelo de lenguaje de Gemma 3 4B instruct; la torre de vision del modelo base queda sin modificar. Se utilizo LoRA con r=16, alpha=32 y dropout=0 sobre todas las proyecciones de atencion y MLP del modelo de lenguaje. El entrenamiento se realizo con Unsloth sobre pesos base en 16 bits (sin cuantizacion; en la T4 de Kaggle Unsloth ejecuta Gemma 3 en float32), con perdida calculada solo sobre el turno del asistente, optimizador AdamW de 8 bits, learning rate 2e-4 con schedule coseno, warmup del 3%, weight decay 0.01, batch efectivo de 16 (4 x 4 de acumulacion), 2 epocas y 810 pasos, longitud maxima de secuencia de 1024 y semilla 42. El entrenamiento completo tardo 85 minutos en una unica NVIDIA T4 y la perdida media final de entrenamiento fue de 0.084.

Los datos de entrenamiento son soluciones generadas por Qwen3-4B (modo no-thinking, vLLM float16, temperatura 0.7, top-p 0.8, top-k 20, 4 muestras por problema, maximo 512 tokens nuevos) sobre 1.236 problemas del conjunto de entrenamiento de la competicion y 5.624 problemas sinteticos creados a partir de ellos mediante sustitucion controlada de numeros (preservando el numero de digitos, la clase plural ucraniana y el orden de las cifras). Cada muestra del profesor se conservo solo si tanto el valor calculado por su codigo Python como su linea final `Відповідь:` coincidian con la respuesta de referencia, el texto no superaba los 900 caracteres y el codigo era distinto al de otras muestras del mismo problema. El resultado final fueron 6.479 ejemplos de entrenamiento. No se utilizaron modelos propietarios ni anotacion manual en ninguna fase.

## Capacidades

- Generacion de texto y razonamiento matematico en ucraniano para problemas de nivel de quinto curso.
- Resolucion de problemas verbales con formato program-of-thought: razonamiento breve, bloque de codigo Python ejecutable y respuesta final canonica.
- Cobertura de 29 habilidades: aritmetica entera, decimales, fracciones, conversiones de unidades, porcentajes, ecuaciones lineales, geometria (areas, perimetros), problemas de movimiento y otros.
- Calculo exacto mediante ejecucion de codigo Python (fracciones exactas con `Fraction`), lo que elimina errores de calculo mental.
- Soporte de conversacion multi-turno heredado del modelo base Gemma 3 4B instruct.
- Capacidades multilingues limitadas al ucraniano para la tarea objetivo; el modelo base conserva sus capacidades multilingues originales.
- No se documenta soporte de tool calling, function calling ni uso como agente mas alla del propio formato program-of-thought.

## Casos de uso

- Evaluacion automatica de problemas matematicos escolares en ucraniano: el adaptador puede integrarse en una plataforma educativa que reciba el enunciado y devuelva la solucion con el codigo Python ejecutable, permitiendo verificar el resultado de forma determinista.
- Generacion de soluciones paso a paso para tutoria educativa: el formato de razonamiento breve mas codigo es adecuado para mostrar al alumno la logica de resolucion y el calculo exacto.
- Benchmarking de modelos pequenos en tareas matematicas: sirve como referencia de hasta donde puede llegar un modelo de 4B con un adaptador LoRA bien curado y destilacion verificada.
- Investigacion en destilacion de datos: el pipeline de generacion sintetica con verificacion estricta (doble comprobacion codigo + respuesta final) es replicable para otras tareas y otros idiomas.
- Procesamiento por lotes de ejercicios escolares: con 290/290 de acierto en validacion, es adecuado para corregir grandes volumenes de problemas de quinto curso en ucraniano.
- Prototipado rapido en Kaggle o entornos con recursos limitados: el adaptador ocupa 0.2 GB y se puede fusionar con el modelo base en una unica GPU T4, lo que facilita experimentos de bajo coste.
- Generacion de material didactico: el modelo puede producir problemas resueltos en formato estructurado (enunciado, razonamiento, codigo, respuesta) para su uso en cuadernos de ejercicios.

## Benchmarks y rendimiento

Split de validacion fijo de 290 problemas (10 por habilidad, semilla 42), inferencia con transformers en float32, decodificacion greedy, maximo 512 tokens nuevos y adaptador fusionado con los pesos base:

| Modelo (mismo split) | Correctos | Precision | IC 95% (Wilson) |
|---|---|---|---|
| Gemma-3-4B-it sin fine-tuning, mismo prompt | 268 / 290 | 0.924 | 0.888–0.949 |
| Mejor resultado de prompting: MamayLM-4B, few-shot con 3 ejemplos | 284 / 290 | 0.979 | 0.956–0.990 |
| LoRA solo con la parte train-pool (1.519 ejemplos, "FT-A") | 287 / 290 | 0.990 | 0.970–0.996 |
| **Este adaptador (FT-B)** | **290 / 290** | **1.000** | 0.987–1.000 |

Leaderboard publico de Kaggle con este adaptador en solitario: 0.99719. Voto por mayoria de este adaptador, la misma receta sobre MamayLM-4B y FT-A: 0.99906.

## Requisitos de hardware

- VRAM estimada para inferencia: el adaptador en si ocupa 0.2 GB; el modelo base Gemma 3 4B en float32 requiere aproximadamente 16 GB de VRAM, en float16 unos 8 GB y en cuantizacion de 4 bits alrededor de 3-4 GB (estimaciones orientativas para el modelo base, no publicadas en la model card).
- GPU recomendadas: NVIDIA T4 (16 GB) es suficiente para el entrenamiento realizado y para inferencia en float32; A100 o H100 no son necesarias para este tamano.
- Cabe en GPU de consumo: si, en tarjetas con 8 GB o mas en float16, y en tarjetas con 6 GB en cuantizacion de 4 bits (el adaptador se puede fusionar y cuantizar con llama.cpp o similar, aunque no se documenta en la model card).
- Opciones de despliegue: transformers + PEFT (metodo documentado por el autor), vLLM (usado para generar los datos del profesor), llama.cpp u Ollama tras fusionar y convertir el adaptador (no documentado por el autor).
- Latencia y throughput: no disponibles en la model card.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Precision en validacion (290 problemas) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este adaptador (Gemma-3-4B-it + LoRA FT-B) | 4B (base) + LoRA r=16 | No disponible | 290/290 (1.000) | Gemma | Hugging Face (adaptador) |
| Gemma-3-4B-it sin fine-tuning | 4B | No disponible | 268/290 (0.924) | Gemma | Hugging Face |
| MamayLM-4B con few-shot tool use | 4B | No disponible | 284/290 (0.979) | No disponible | Hugging Face |
| LoRA FT-A (misma receta, solo train-pool) | 4B (base) + LoRA | No disponible | 287/290 (0.990) | Gemma | No publicada como modelo independiente |

## Limitaciones y advertencias

- El adaptador esta especializado exclusivamente en problemas de matematicas de quinto curso en ucraniano; fuera de ese dominio su rendimiento no esta caracterizado y probablemente degrada las capacidades generales del modelo base.
- El formato de respuesta es rigido (razonamiento breve, bloque Python, linea `Відповідь:`); el modelo puede fallar si se le pide otro formato o si el codigo generado no es ejecutable.
- La evaluacion se realizo sobre un split de 290 problemas del propio conjunto de la competicion; no hay evaluacion en dominios externos ni en otros idiomas.
- Riesgo de alucinacion en el razonamiento textual, aunque el calculo final se delega al codigo Python y la respuesta se toma de su ejecucion, lo que reduce pero no elimina el riesgo si el codigo es incorrecto.
- La licencia Gemma impone restricciones de uso comercial y requiere el cumplimiento de los terminos de uso de Google; es necesario revisarlos antes de un despliegue en produccion.
- El adaptador se entreno con datos generados por Qwen3-4B; los sesgos de ese modelo profesor pueden propagarse al adaptador.
- No se documento ninguna evaluacion de seguridad, sesgo de genero o toxicidad.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; es un artefacto de competicion sin validacion independiente por parte de la comunidad.
- La fecha de creacion indicada (2026-12-09) es futura respecto a la fecha habitual de consulta; conviene verificar la vigencia del repositorio.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dhvgop/gemma-3-4b-it-uk-school-math-lora
- Modelo base (Google): https://huggingface.co/google/gemma-3-4b-it
- Copia del modelo base usada en Kaggle (Unsloth): https://huggingface.co/unsloth/gemma-3-4b-it
- Modelo profesor (Qwen3-4B): https://huggingface.co/Qwen/Qwen3-4B
- No se han proporcionado enlaces adicionales a papers, blogs, repositorios de codigo o demos.
