# bohda6na/mamaylm-ua-math5-merged-v2

## Resumen

MamayLM-ua-math5-merged-v2 es un ajuste fino (SFT) mediante LoRA del modelo INSAIT-Institute/MamayLM-Gemma-3-4B-IT-v1.0, orientado especificamente a la resolucion de problemas de matematicas escolares de quinto curso en ucraniano. Lo desarrolla el usuario bohda6na en el contexto de un proyecto academico (HW4, UCU Artificial Intelligence 2026, competicion de Kaggle «Ukrainian School Math with Small LLMs»). El modelo parte de la arquitectura Gemma 3 de 4B parametros y anade un adaptador entrenado sobre una mezcla de soluciones reales, soluciones generadas por un modelo profesor (Qwen3-4B) y problemas sinteticos verificados por codigo.

El problema que aborda es acotado pero concreto: mejorar la precision aritmetica y el razonamiento paso a paso (chain-of-thought) en tareas de primaria y secundaria temprana en ucraniano, un idioma con relativamente pocos recursos en el ecosistema de modelos abiertos. La relevancia es principalmente practica para el ambito educativo ucraniano y como ejemplo de destilacion y generacion de datos sinteticos con verificacion programatica sobre un modelo base pequeno.

Se distribuye en dos formatos: pesos fusionados (este repositorio, 4.300.079.472 parametros, safetensors) y un adaptador LoRA separado. La licencia heredada es Gemma Terms of Use, lo que condiciona su uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Gemma 3), ajuste LoRA fusionado |
| Parametros totales | 4.300.079.472 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (heredada de Gemma 3 4B; no confirmada en la model card) |
| Tipos de cuantizacion | QLoRA 4-bit NF4 durante entrenamiento; cuantizaciones de inferencia no especificadas |
| Idiomas soportados | ucraniano (uk) |
| Licencia | Gemma Terms of Use |
| Formato de pesos | safetensors (pesos fusionados); adaptador PEFT/LoRA disponible por separado |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only de la familia Gemma 3 con 4.300 millones de parametros, sobre el que se aplica un ajuste QLoRA: la base se cuantiza a 4-bit NF4 y se entrenan adaptadores LoRA con r=16, alpha=32 y dropout de 0.05 en todas las capas lineales de la parte linguistica. El entrenamiento consta de 2 epocas, learning rate 0.0002, batch efectivo de 16, longitud maxima de 640 tokens, calculo en fp16 y semilla 42, ejecutado en una unica GPU T4. La perdida se calcula unicamente sobre la respuesta.

El dataset de entrenamiento contiene 3532 ejemplos correspondientes a 2021 problemas, con soluciones verificadas (la respuesta final coincide con la de referencia y las igualdades simples de los pasos se comprueban por codigo; ademas se aplica deduplicacion). Se compone de tres fuentes: 2132 ejemplos «real» generados por el propio MamayLM mediante rejection sampling (4 muestras a T=0.8, y hasta 8 muestras con few-shot para los problemas dificiles); 500 ejemplos «qwen_real» generados por Qwen3-4B como profesor (con el modo thinking desactivado, T=0.7) sobre problemas reales dificiles o debiles; y 900 ejemplos «syn» de problemas sinteticos generados por codigo propio con 9 generadores (simplificacion de fracciones, numeros mixtos, conversion de unidades de masa, redondeo, suma y resta de decimales, MCD, mcm, ecuaciones de multiplicacion y division), donde el enunciado y la respuesta los produce el codigo y el razonamiento lo redacta Qwen3-4B, aceptandose solo si coincide con la respuesta calculada. Los conjuntos de validacion (400 problemas) y test no se usaron en el entrenamiento, y no se emplearon modelos cerrados ni copias externas de datos.

## Capacidades

- Generacion de texto y razonamiento matematico paso a paso (chain-of-thought) en ucraniano.
- Resolucion de aritmetica basica, decimales y fracciones, MCD y mcm, redondeo, ecuaciones sencillas, conversion de unidades, porcentajes, medias y problemas de enunciado.
- Formato de respuesta controlado: se le indica mediante prompt que emita la respuesta final como `Відповідь: <numero>`.
- Capacidades generales heredadas de Gemma 3 4B IT (conversacion, instrucciones), aunque el ajuste esta especializado en matematicas.
- Soporte de tool calling / function calling: no disponible de forma especifica en el ajuste.
- Soporte de agentes y razonamiento multi-paso: limitado al razonamiento matematico de varios pasos; no orientado a agentes.
- Capacidades multilingues: el ajuste esta orientado al ucraniano; otros idiomas dependen de la base y no estan evaluados.

## Casos de uso

- Tutoria de matematicas de primaria en ucraniano: el modelo resuelve problemas de quinto curso mostrando el razonamiento paso a paso, adecuado para plataformas educativas que necesiten explicaciones en ese idioma.
- Generacion de ejercicios y soluciones: a partir de sus capacidades aritmeticas y del formato de respuesta fijo, se puede integrar en un generador de hojas de ejercicios con solucion automatica.
- Correccion asistida de respuestas: dado un problema y una respuesta de alumno, el modelo puede reproducir el razonamiento y contrastar el resultado final, aunque requiere verificacion externa.
- Prototipado rapido en entornos con recursos limitados: con 4.3B parametros y pesos fusionados en safetensors, se puede desplegar en una GPU de consumo para demos y pruebas.
- Investigacion sobre destilacion y datos sinteticos: sirve como caso de estudio reproducible de rejection sampling, profesor Qwen3-4B y verificacion programatica de soluciones.
- Evaluacion comparativa de modelos pequenos en ucraniano: util como baseline especializado frente a modelos generalistas en tareas de matematicas escolares.
- Despliegue en vLLM o transformers: la model card indica explicitamente que los pesos fusionados se cargan en vLLM o transformers, lo que facilita su integracion en servicios de inferencia.

## Benchmarks y rendimiento

Resultados de validacion (400 problemas de `train.csv`, split fijo, decodificacion greedy) publicados en la model card:

| Configuracion | Accuracy |
|---|---|
| Base MamayLM, cot | 0.830 |
| Base MamayLM, fewcot | 0.918 |
| Ronda 1 (SFT sobre `real`), cot | 0.9075 |
| Esta modelo (ronda 2), cot | TODO (no publicado) |

El resultado de esta ronda 2 figura como «TODO» en la model card, por lo que no hay cifra de rendimiento disponible para el modelo final.

## Requisitos de hardware

- VRAM estimada para inferencia: en fp16, aproximadamente 8.6 GB solo para pesos, mas overhead de activaciones y cache KV; en cuantizacion 4-bit, del orden de 2.5-3 GB para pesos.
- GPU recomendadas: T4 (usada en el entrenamiento), RTX 3090/4090, A100 o H100 para mayor throughput.
- Cabe en GPU de consumo: si, en tarjetas con al menos 8-12 GB de VRAM en fp16 y en tarjetas de 6-8 GB con cuantizacion.
- Opciones de despliegue: vLLM y transformers segun la model card; llama.cpp u Ollama requeririan conversion a GGUF, no documentada.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MamayLM-ua-math5-merged-v2 | 4.3B | no disponible | Matematicas escolares en ucraniano (SFT sobre MamayLM) | Gemma Terms of Use | Hugging Face |
| INSAIT-Institute/MamayLM-Gemma-3-4B-IT-v1.0 | 4.3B | no disponible | Modelo base conversacional en bulgaro/ucraniano y otros idiomas | Gemma Terms of Use | Hugging Face |
| Qwen3-4B | 4B | no disponible en la informacion | Modelo generalista y profesor usado en la destilacion | Apache-2.0 | Hugging Face |

No se dispone de datos de benchmarks comparativos entre estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- Disenado para problemas de nivel de quinto curso; puede fallar en matematicas mas avanzadas.
- La propia model card advierte de posibles errores aritmeticos con numeros de varias cifras y recomienda verificar las respuestas.
- Riesgo de alucinacion en el razonamiento: pasos plausibles con resultado incorrecto, especialmente fuera del dominio de entrenamiento.
- Idioma limitado al ucraniano en el ajuste; el rendimiento en castellano u otros idiomas no esta evaluado.
- Licencia Gemma Terms of Use: restricciones para uso comercial que deben revisarse antes de produccion.
- El resultado de validacion de esta ronda 2 no esta publicado (figura como TODO), por lo que no se puede confirmar la mejora frente a la ronda 1.
- Proyecto academico con 0 descargas y 0 likes en el momento de la consulta; sin mantenimiento garantizado.
- El modelo profesor Qwen3-4B es Apache-2.0, pero los datos derivados se han integrado en pesos con licencia Gemma.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/bohda6na/mamaylm-ua-math5-merged-v2
- Modelo base: https://huggingface.co/INSAIT-Institute/MamayLM-Gemma-3-4B-IT-v1.0
- Adaptador LoRA (referenciado en la model card): https://huggingface.co/bohda6na/mamaylm-ua-math5-lora-v2
- Modelo profesor Qwen3-4B: https://huggingface.co/Qwen/Qwen3-4B
- Terminos de licencia Gemma: https://ai.google.dev/gemma/terms
