# lizabugir/mamaylm-4b-ukr-school-math-pot

## Resumen

`lizabugir/mamaylm-4b-ukr-school-math-pot` es un adaptador LoRA (PEFT) sobre el modelo base `INSAIT-Institute/MamayLM-Gemma-3-4B-IT-v1.0`, una variante de Gemma 3 de 4.000 millones de parametros ajustada para ucraniano. El adaptador especializa al modelo en la resolucion de problemas matematicos escolares de quinto grado en ucraniano mediante un enfoque de programa-de-pensamiento (program-of-thought): el modelo genera un pequeno programa Python que calcula la respuesta y el llamador lo ejecuta.

El proyecto nace como solucion para el Homework 4 del curso UCU AI 2026 y la competicion de Kaggle *Ukrainian School Math with Small LLMs*. Su interes practico radica en que demuestra que un ajuste LoRA muy ligero (r=16, 5.769 ejemplos de entrenamiento) sobre un modelo de 4B puede llevar la precision de validacion del 0,980 al 1,000 en una tarea concreta, con un coste computacional minimo y entrenamiento verificado por ejecucion.

El repositorio ocupa 0,3 GB y contiene unicamente los pesos del adaptador, no el modelo completo; para usarlo es necesario descargar el modelo base y aplicar el adaptador.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Gemma 3 4B) con adaptador LoRA sobre las proyecciones q/k/v/o/gate/up/down |
| Parametros totales | No disponible (adaptador LoRA r=16, alpha=32 sobre modelo base de 4B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (heredada del modelo base Gemma 3 4B) |
| Tipos de cuantizacion | Q8_0 y Q4_K_M (evaluados en llama.cpp); el adaptador se distribuye en safetensors |
| Idiomas soportados | Ucraniano (uk) |
| Licencia | Gemma (terminos de licencia de Google Gemma) |
| Formato de pesos | safetensors (PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre `MamayLM-Gemma-3-4B-IT-v1.0`, que a su vez es un ajuste de Gemma 3 4B para ucraniano. El entrenamiento es SFT con LoRA de rango 16, alpha 32 y dropout 0,05 sobre las proyecciones q, k, v, o, gate, up y down del modelo de lenguaje. Se entrenaron 2 epocas con learning rate 1e-4, batch size 4, acumulacion de gradiente 4 y un total de 5.769 ejemplos, en bf16 con gradient checkpointing usando TRL y PEFT.

Los datos de entrenamiento combinan problemas verificados y sinteticos generados por plantillas Python sobre 29 habilidades distintas. Las soluciones maestras fueron producidas por Qwen3-8B (datos base) y Qwen3-4B (datos correctivos para habilidades con errores diagnosticados), y solo se conservaron aquellas cuya ejecucion devolvia la respuesta de referencia. No se usaron problemas de validacion o test como entrenamiento ni modelos propietarios. La innovacion tecnica clave es el enfoque program-of-thought: el modelo emite codigo Python que se ejecuta en el llamador, lo que reduce errores aritmeticos frente a la generacion directa de la respuesta.

## Capacidades

- Resolucion de problemas matematicos escolares de quinto grado en ucraniano mediante generacion de codigo Python ejecutable.
- Salida en formato de competicion: entero, decimal con punto o fraccion reducida a/b.
- Soporte de tool use / ejecucion de codigo por parte del llamador (el resultado se almacena en la variable `answer`).
- Razonamiento multi-paso implicito a traves del programa generado.
- Capacidad multilingue limitada al ucraniano en esta especializacion (el modelo base puede tener mas, pero el adaptador esta entrenado solo en ucraniano).
- No se documentan capacidades de vision, audio ni modo de razonamiento explicito con etiquetas think.

## Casos de uso

- Evaluacion automatica de problemas matematicos escolares en ucraniano: el modelo genera un programa Python que el sistema ejecuta para obtener la respuesta exacta, eliminando errores de calculo del LLM.
- Tutoria educativa paso a paso: el programa generado puede mostrarse al estudiante como explicacion verificable del procedimiento de resolucion.
- Generacion de bancos de problemas sinteticos: los generadores de plantillas descritos permiten crear conjuntos de entrenamiento y evaluacion con respuestas exactas para 29 habilidades.
- Pipeline de competicion o benchmark: integrado con self-consistency (n=5), reintentos ante fallo de ejecucion y fallback a chain-of-thought, alcanza precision 1,000 en el leaderboard publico de Kaggle.
- Prototipado de asistentes matematicos en ucraniano sobre hardware modesto: al ser un adaptador sobre un modelo de 4B, puede desplegarse en GPU de consumo con cuantizacion Q4_K_M o Q8_0.
- Investigacion sobre program-of-thought con modelos pequenos: sirve como referencia reproducible de como un LoRA ligero mejora una habilidad concreta sobre un modelo base ya competente.
- Filtrado y verificacion de soluciones: el mecanismo de ejecucion permite descartar automaticamente respuestas incorrectas en entornos de generacion de datos.

## Benchmarks y rendimiento

Evaluacion en validacion: split fijo del 30% de `train.csv` de la competicion (458 problemas, estratificado por habilidad, semilla 42). Evaluado como GGUF Q8_0 en llama.cpp con self-consistency greedy-first (n=5), hasta 3 reintentos si el programa falla y fallback a chain-of-thought. La fila del modelo base se evaluo en Q4_K_M.

| Modelo | Prompt | Precision en validacion |
|---|---|---|
| INSAIT-Institute/MamayLM-Gemma-3-4B-IT-v1.0 (sin fine-tuning) | potfs | 0,980 |
| Este adaptador | pot0 | 1,000 |

Leaderboard publico de Kaggle con esta configuracion: 1,00000.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 3-4 GB en Q4_K_M y 5-6 GB en Q8_0 para el modelo base de 4B, mas una cantidad marginal para el adaptador LoRA.
- GPU recomendadas: cualquier GPU consumer con 8 GB o mas (RTX 3060, RTX 4060, RTX 4090); en entornos de servidor, A100 o H100 no son necesarias pero funcionan.
- Cabe en GPU consumer: si, con cuantizacion Q4_K_M o Q8_0 en GPUs de 8 GB o superiores.
- Opciones de despliegue: llama.cpp (formato GGUF, usado en la evaluacion), vLLM y TGI con soporte PEFT; Ollama es posible si se fusiona el adaptador en el modelo base.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Precision en la tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este adaptador (sobre MamayLM-Gemma-3-4B-IT) | 4B (base) + LoRA r=16 | No disponible | 1,000 (validacion) | Gemma | Hugging Face (adaptador) |
| INSAIT-Institute/MamayLM-Gemma-3-4B-IT-v1.0 | 4B | No disponible | 0,980 (validacion) | Gemma | Hugging Face |
| Qwen3-8B (profesor de datos) | 8B | No disponible | No disponible en esta tarea | Apache 2.0 (segun Qwen) | Hugging Face |

La comparativa directa mas relevante es frente al modelo base sin ajuste, que ya alcanza 0,980 y que el adaptador mejora hasta 1,000 con un coste de entrenamiento muy bajo.

## Limitaciones y advertencias

- Especializacion estrecha: el adaptador esta entrenado unicamente para problemas matematicos escolares de quinto grado en ucraniano; su rendimiento fuera de ese dominio no esta documentado.
- Dependencia de ejecucion de codigo: el enfoque program-of-thought requiere que el llamador ejecute Python de forma segura; el codigo generado debe aislarse en sandbox.
- Riesgo de alucinacion en la generacion del programa: aunque la verificacion por ejecucion reduce errores, el modelo puede producir codigo incorrecto o incompleto, por lo que la evaluacion usa reintentos y fallback.
- Limitacion de idioma: solo ucraniano; no hay datos de rendimiento en castellano ni en otros idiomas.
- Licencia Gemma: el uso comercial esta sujeto a los terminos de Google Gemma, que incluyen restricciones de uso aceptable y obligaciones de atribucion.
- Evaluacion limitada: la precision 1,000 se obtiene en 458 problemas de validacion con self-consistency n=5 y reintentos; el rendimiento en distribuciones distintas no esta verificado.
- El repositorio solo contiene el adaptador; es imprescindible descargar el modelo base para su uso.
- No se han publicado datos de latencia, throughput ni requisitos de hardware medidos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/lizabugir/mamaylm-4b-ukr-school-math-pot
- Modelo base: https://huggingface.co/INSAIT-Institute/MamayLM-Gemma-3-4B-IT-v1.0
- Repositorio del proyecto (prompt y codigo de ejecucion): https://github.com/lizabugirrr/hw4_ai_bugir
