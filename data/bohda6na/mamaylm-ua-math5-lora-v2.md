# bohda6na/mamaylm-ua-math5-lora-v2

## Resumen

MamayLM-ua-math5-lora-v2 es un adaptador LoRA de ajuste supervisado (SFT) sobre el modelo base INSAIT-Institute/MamayLM-Gemma-3-4B-IT-v1.0, desarrollado por el usuario bohda6na en el marco del curso UCU Artificial Intelligence 2026 (proyecto HW4, competicion de Kaggle "Ukrainian School Math with Small LLMs"). Su proposito es resolver problemas de matematicas de quinto de primaria en ucraniano: aritmetica, fracciones decimales y ordinarias, MCD/mcm, redondeo, ecuaciones, conversiones de unidades, porcentajes, medias y problemas de enunciado.

El modelo es un adaptador PEFT de aproximadamente 0,2 GB que se aplica sobre un transformer Gemma 3 de 4B parametros. La especializacion se logra mediante QLoRA con rango 16 y entrenamiento sobre una mezcla de soluciones generadas por el propio modelo base (rejection sampling), por un profesor Qwen3-4B y por problemas sinteticos verificados por codigo. Es relevante como ejemplo de destilacion y generacion de datos sinteticos verificados para un dominio muy concreto y de bajos recursos como es la matematica escolar en ucraniano.

La ficha se basa exclusivamente en la informacion disponible en la model card y en los metadatos de Hugging Face; no se han publicado resultados de la ronda 2 (la tabla de validacion deja la fila de esta version como "TODO").

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer Gemma 3 (modelo base MamayLM-Gemma-3-4B-IT-v1.0) |
| Parametros totales | no disponible (adaptador de ~0,2 GB; el modelo base es de 4B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (max_len de entrenamiento: 640 tokens) |
| Tipos de cuantizacion | base entrenada en 4-bit NF4 (QLoRA); pesos del adaptador en safetensors; el modelo fusionado se distribuye aparte |
| Idiomas soportados | ucraniano (uk) |
| Licencia | gemma (Gemma Terms of Use) |
| Formato de pesos | safetensors (adaptador PEFT); existe una version fusionada en bohda6na/mamaylm-ua-math5-merged-v2 |

## Arquitectura y entrenamiento

El adaptador se entrena con QLoRA sobre el modelo base cuantizado en 4-bit NF4, con LoRA de rango 16, alpha 32 y dropout 0,05 aplicado a todas las capas lineales de la parte linguistica del modelo. El entrenamiento consta de 2 epocas, learning rate 0,0002, batch efectivo 16, longitud maxima de 640 tokens, calculo en fp16, sobre una sola GPU T4 y con semilla 42. La perdida se calcula unicamente sobre la respuesta.

El conjunto de datos contiene 3532 ejemplos correspondientes a 2021 problemas, con soluciones verificadas (la respuesta final debe coincidir con la de referencia y las igualdades simples a∘b=c se comprueban por codigo; ademas se deduplica). Se compone de tres fuentes: 2132 ejemplos "real" generados por el propio MamayLM mediante rejection sampling (4 muestras con T=0,8 y hasta 8 muestras con few-shot para los problemas dificiles), 500 ejemplos "qwen_real" generados por el profesor Qwen3-4B con thinking desactivado y T=0,7 sobre problemas reales dificiles, y 900 ejemplos "syn" de problemas sinteticos generados por codigo propio (9 generadores: simplificacion de fracciones, numeros mixtos, conversion de unidades de masa, redondeo, suma y resta de decimales, MCD, mcm, ecuaciones de multiplicacion y division) cuya solucion escribe Qwen3-4B y solo se acepta si coincide con la respuesta calculada por codigo. La validacion (400 problemas) y el conjunto de test no se usaron en el entrenamiento.

## Capacidades

- Generacion de texto y razonamiento matematico paso a paso (chain of thought) en ucraniano para nivel de quinto de primaria.
- Resolucion de aritmetica basica, fracciones decimales y ordinarias, numeros mixtos, MCD y mcm, redondeo, ecuaciones sencillas, conversiones de unidades, porcentajes, medias y problemas de enunciado.
- Formato de respuesta guiado por prompt: CoT en ucraniano con la etiqueta final "Відповідь: <numero>".
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso mas alla del CoT.
- Capacidad multilingue limitada al ucraniano como idioma de trabajo; no se documentan otras lenguas.
- No se documentan capacidades de vision, audio ni modo thinking explicito (el profesor Qwen3-4B se uso con thinking desactivado).

## Casos de uso

- Tutoria automatica de matematicas escolares en ucraniano: el adaptador resuelve problemas de quinto de primaria mostrando el razonamiento paso a paso y una respuesta final etiquetada, adecuado para un asistente educativo que necesite explicar el procedimiento y no solo el resultado.
- Generacion de ejercicios y soluciones de refuerzo: a partir de problemas de referencia, el modelo puede producir soluciones con formato CoT que un docente revise antes de publicar, aprovechando el formato de respuesta fijo.
- Evaluacion automatica asistida: dado un problema y una respuesta de referencia, el modelo puede usarse para contrastar el resultado numerico final, siempre con verificacion humana o por codigo dado su tamano reducido.
- Prototipado rapido en entornos con recursos limitados: al ser un adaptador de 0,2 GB sobre una base de 4B, se puede desplegar en una sola GPU consumer para pruebas de concepto de asistentes matematicos en ucraniano.
- Investigacion en generacion de datos sinteticos verificados: el pipeline documentado (generadores de codigo, validacion por codigo, rejection sampling y destilacion desde Qwen3-4B) sirve como plantilla reproducible para otros dominios de bajos recursos.
- Construccion de un corpus ucraniano de matematicas escolares: el modelo puede emplearse para etiquetar o ampliar problemas existentes con soluciones paso a paso, sujeto a revision posterior.

## Benchmarks y rendimiento

La model card incluye resultados de validacion (400 problemas de train.csv, split fijo, decodificacion greedy) para configuraciones anteriores, pero la fila de esta version (ronda 2) figura como "TODO". No se han publicado resultados de benchmarks de esta version en la informacion disponible.

| Configuracion | Accuracy (validacion, 400 problemas) |
|---|---|
| Base MamayLM, CoT | 0,830 |
| Base MamayLM, few-shot CoT | 0,918 |
| Ronda 1 (SFT sobre "real"), CoT | 0,9075 |
| Esta version (ronda 2), CoT | no disponible (marcado como TODO en la model card) |

## Requisitos de hardware

- El adaptador ocupa aproximadamente 0,2 GB; el modelo base de 4B requiere espacio adicional segun la cuantizacion.
- Entrenamiento realizado en una unica GPU T4, lo que indica que el ajuste QLoRA cabe en GPUs consumer de gama media con al menos 16 GB de VRAM.
- Inferencia: el adaptador puede cargarse mediante PEFT sobre la base; para despliegue en produccion la model card recomienda usar los pesos fusionados (bohda6na/mamaylm-ua-math5-merged-v2) en vLLM o transformers.
- GPU recomendadas: no disponible de forma explicita; por tamano del modelo base (4B) es viable en RTX 4090, A100 y H100, y en GPUs consumer con cuantizacion.
- Opciones de despliegue documentadas: vLLM y transformers con PEFT. No se documentan llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se dispone de datos de rendimiento de esta version (ronda 2), por lo que la comparativa se limita a caracteristicas estructurales conocidas.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| MamayLM-ua-math5-lora-v2 (este) | adaptador sobre base 4B | no disponible (entrenamiento a 640 tokens) | gemma | Hugging Face (adaptador y fusionado) |
| MamayLM-Gemma-3-4B-IT-v1.0 (base) | 4B | no disponible | gemma | Hugging Face (INSAIT-Institute) |
| Qwen3-4B (profesor usado en el pipeline) | 4B | no disponible | Apache-2.0 | Hugging Face |

No se dispone de datos de benchmarks comparativos entre estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- Disenado exclusivamente para problemas de nivel de quinto de primaria; su rendimiento fuera de ese dominio no esta documentado.
- Puede cometer errores aritmeticos en numeros de varias cifras, segun advierte el autor; las respuestas deben verificarse.
- El idioma de trabajo es unicamente el ucraniano; no se documenta soporte de castellano ni de otras lenguas.
- No hay resultados publicados de la ronda 2; la tabla de validacion deja la fila de esta version como "TODO", por lo que no se puede confirmar la mejora frente a la ronda 1 (0,9075 de accuracy).
- La licencia es la de Gemma (Gemma Terms of Use), con las restricciones de uso comercial que esta impone; debe revisarse antes de un despliegue productivo.
- El modelo se entreno con datos generados por el propio modelo base y por Qwen3-4B, lo que puede introducir sesgos o errores heredados del profesor y del proceso de rejection sampling.
- No se documentan sesgos especificos ni evaluaciones de robustez o seguridad.
- Al ser un adaptador PEFT, requiere cargar el modelo base; la version fusionada es la recomendada para produccion.
- El contexto de entrenamiento es de 640 tokens, lo que limita la longitud de los problemas y soluciones manejables.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/bohda6na/mamaylm-ua-math5-lora-v2
- Version fusionada (referenciada en la model card): https://huggingface.co/bohda6na/mamaylm-ua-math5-merged-v2
- Modelo base: https://huggingface.co/INSAIT-Institute/MamayLM-Gemma-3-4B-IT-v1.0
- Profesor Qwen3-4B (referenciado en el pipeline): https://huggingface.co/Qwen/Qwen3-4B
- Competicion de Kaggle "Ukrainian School Math with Small LLMs": no disponible (mencionada en la model card sin enlace)
