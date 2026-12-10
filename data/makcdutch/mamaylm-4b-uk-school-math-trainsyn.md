# MakcDutch/MamayLM-4B-uk-school-math-trainsyn

## Resumen

MamayLM-4B-uk-school-math-trainsyn es un ajuste fino mediante LoRA del modelo INSAIT-Institute/MamayLM-Gemma-3-4B-IT-v1.0, desarrollado por el usuario MakcDutch en el contexto del curso UCU AI 2026 (tarea HW4). El modelo esta especializado en la resolucion de problemas de matematicas de quinto de primaria en ucraniano, combinando un formato de plan y programa Python ejecutable (pot) con un formato de cadena de pensamiento textual (cot). El repositorio contiene los pesos fusionados en 16 bits, no el adaptador LoRA original.

La relevancia de este modelo es acotada: se trata de un artefacto academico con 2 descargas y 0 likes, orientado a una tarea muy concreta (problemas verbales de matematicas escolares en ucraniano). Su interes tecnico reside en la estrategia de destilacion desde Qwen3-8B con verificacion programatica de soluciones y en el uso de ejecucion de codigo como mecanismo de respuesta, que eleva la precision del 95,1% (cot) al 99,0% (pot) en el conjunto de validacion.

Arquitectura, tamano y contexto: al derivar de Gemma 3 4B, hereda la arquitectura transformer multimodal de Google con aproximadamente 4.300 millones de parametros (4.300.079.472 segun safetensors) y capacidad image-text-to-text, aunque el ajuste fino se ha centrado exclusivamente en texto matematico en ucraniano. La longitud de contexto no se especifica en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal derivada de Gemma 3 4B (image-text-to-text) |
| Parametros totales | 4.300.079.472 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | pesos fusionados en 16 bits; el entrenamiento uso QLoRA 4 bits; no se publican GGUF ni otras cuantizaciones |
| Idiomas soportados | ucraniano (uk) |
| Licencia | gemma (Gemma Terms of Use) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de MamayLM-Gemma-3-4B-IT-v1.0, un ajuste instructivo en ucraniano de Gemma 3 4B. Sobre esa base se aplico un ajuste fino QLoRA con Unsloth: base cuantizada a 4 bits, LoRA con r=16 y alpha=16 aplicado a las capas de atencion y MLP del modelo de lenguaje, learning rate 0,0002, schedule coseno, 1 epoca, batch efectivo 16, longitud maxima 1024 y fp16 sobre una Tesla T4 durante 115 minutos. La perdida se calculo unicamente sobre el turno del asistente.

Los datos de entrenamiento consisten en 11.013 soluciones generadas por Qwen/Qwen3-8B en modo no-thinking, conservadas solo si se verificaban contra la respuesta de referencia (salida de programa o respuesta final). Los problemas provienen de la particion de entrenamiento del train.csv de la tarea (excluyendo el 20% fijo de validacion) mas problemas sinteticos generados con scripts Python propios, con respuestas calculadas por codigo y eliminando enunciados presentes en validacion o test. Se emplearon dos formatos con los mismos prompts que en inferencia: pot (plan breve mas programa Python que ejecuta el llamante) y cot (razonamiento paso a paso que termina con "Відповідь: <numero>").

## Capacidades

- Resolucion de problemas verbales de matematicas de nivel escolar (quinto de primaria) en ucraniano.
- Generacion de programas Python ejecutables como mecanismo de respuesta (formato pot).
- Razonamiento paso a paso en texto con respuesta final normalizada (formato cot).
- Combinacion pot→cot con fallback y estrategia adaptive_sc (autoconsistencia sobre 8 muestras adicionales de cada formato a T=0,7).
- Capacidad multimodal heredada de Gemma 3 (image-text-to-text), aunque no se documenta su uso ni ajuste en esta tarea.
- Soporte de tool calling y function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible mas alla del patron pot/cot descrito.
- Capacidades multilingues: limitadas al ucraniano segun la model card.

## Casos de uso

- Evaluacion academica de tecnicas de destilacion: el modelo sirve como referencia para estudiar como la verificacion programatica de soluciones generadas por un profesor mas grande (Qwen3-8B) mejora la calidad del estudiante, con una diferencia medible de 3,9 puntos entre cot y pot.
- Investigacion en ejecucion de codigo como mecanismo de respuesta: permite comparar empíricamente el paradigma pot (programa ejecutado por el llamante) frente a cot (texto libre) en tareas aritmeticas, usando el pipeline hw4lib.py del repositorio del proyecto.
- Baseline para problemas verbales en ucraniano: util como punto de partida para benchmarks de matematicas escolares en ese idioma, dado que reporta precision estratificada por habilidad sobre 306 problemas.
- Prototipado de tutoria matematica escolar: el formato cot produce explicaciones paso a paso terminadas en una respuesta numerica normalizada, adecuado para integrarse en interfaces educativas de demostracion.
- Estudio de autoconsistencia (adaptive_sc): el modelo documenta una estrategia de votacion sobre 8 muestras por formato que alcanza el 100% en validacion, util para analizar el coste/beneficio de tecnicas de sampling multiple.
- Reproducibilidad de experimentos docentes: al publicar pesos fusionados en 16 bits, permite reproducir los resultados de la tarea HW4 sin necesidad de reentrenar el adaptador.

## Benchmarks y rendimiento

Resultados de validacion sobre 306 problemas (20% de train.csv, estratificado por habilidad):

| Metodo | Precision |
|---|---|
| pot | 99,0% |
| cot | 95,1% |
| pot→cot fallback | 99,0% |
| adaptive_sc | 100,0% |

En pot las respuestas provienen de ejecutar el programa generado; adaptive_sc conserva la respuesta cuando pot greedy y cot coinciden y, en caso contrario, vota sobre 8 muestras adicionales de cada formato (T=0,7). No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en 16 bits: aproximadamente 8,6 GB solo para pesos, mas overhead de activaciones y cache KV; en la practica se recomienda 12-16 GB.
- VRAM estimada en 4 bits (si se recuantiza): en torno a 3-4 GB de pesos, con margen adicional para contexto.
- GPU recomendadas: Tesla T4 (usada en el entrenamiento), RTX 4090, A100 o H100 para mayor throughput.
- Cabe en GPU de consumo: si, en tarjetas con 12 GB o mas en fp16 (RTX 3060 12 GB, RTX 4070, RTX 4090) y en tarjetas de 8 GB con cuantizacion a 4 bits.
- Opciones de despliegue: transformers (libreria declarada), text-generation-inference (tag endpoints_compatible); llama.cpp/Ollama requeririan conversion a GGUF no publicada.
- Latencia y throughput estimados: no disponible. El entrenamiento completo (1 epoca, 11.013 ejemplos) tardo 115 minutos en una T4.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MamayLM-4B-uk-school-math-trainsyn | 4,3B | no disponible | Matematicas escolares en ucraniano, pot/cot | gemma | Hugging Face, 2 descargas |
| INSAIT-Institute/MamayLM-Gemma-3-4B-IT-v1.0 (base) | ~4,3B | no disponible | Instructivo general en ucraniano | gemma | Hugging Face |
| Qwen/Qwen3-8B (profesor) | 8B | no disponible | Generacion general, modo thinking/no-thinking | no disponible en la informacion | Hugging Face |

La comparacion con alternativas especializadas en matematicas escolares en ucraniano no esta disponible en la informacion proporcionada. El modelo base y el profesor son los unicos puntos de referencia documentados.

## Limitaciones y advertencias

- Dominio muy restringido: solo problemas de matematicas de quinto de primaria en ucraniano; el rendimiento fuera de ese ambito no esta evaluado.
- Riesgo de alucinacion en el formato cot: el 4,9% de fallos en validacion indica que el razonamiento textual puede producir respuestas incorrectas; el formato pot mitiga el problema al delegar el calculo en codigo ejecutado.
- Dependencia del ejecutor de codigo: el formato pot requiere que el llamante ejecute el programa generado, lo que introduce riesgos de seguridad si no se aisla la ejecucion.
- Sesgos conocidos: no documentados en la model card; al derivar de Gemma 3 y entrenarse con datos sinteticos de Qwen3-8B, puede heredar sesgos de ambos.
- Limitaciones de idioma: la model card declara unicamente ucraniano; el rendimiento en castellano u otros idiomas no esta garantizado.
- Restricciones de licencia: licencia gemma, sujeta a los Terminos de Uso de Gemma, que imponen obligaciones de uso aceptable y condiciones para redistribucion comercial; revisar antes de uso en produccion.
- Madurez: 2 descargas y 0 likes; es un artefacto academico sin mantenimiento ni soporte documentado mas alla del repositorio del proyecto.
- No se publican cuantizaciones GGUF ni versiones optimizadas para llama.cpp u Ollama.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/MakcDutch/MamayLM-4B-uk-school-math-trainsyn
- Modelo base: https://huggingface.co/INSAIT-Institute/MamayLM-Gemma-3-4B-IT-v1.0
- Modelo profesor (Qwen3-8B): https://huggingface.co/Qwen/Qwen3-8B
- Repositorio del proyecto con hw4lib.py: no disponible en la informacion proporcionada
- Paper, blog o demo: no disponible en la informacion proporcionada
