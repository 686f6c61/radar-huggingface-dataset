# MakcDutch/MamayLM-4B-uk-school-math-grpo

## Resumen

MamayLM-4B-uk-school-math-grpo es un ajuste fino mediante LoRA del modelo INSAIT-Institute/MamayLM-Gemma-3-4B-IT-v1.0, desarrollado por el usuario MakcDutch en el contexto del curso UCU AI 2026 (tarea HW4). El modelo esta especializado en la resolucion de problemas de matematicas de quinto de primaria en ucraniano, mediante la generacion de programas Python que se ejecutan para obtener la respuesta final (enfoque program-of-thought). El repositorio contiene los pesos fusionados en 16 bits, no solo el adaptador.

La relevancia de este modelo es acotada pero clara: demuestra una cadena de entrenamiento completa (SFT sobre soluciones verificadas de Qwen3-8B, seguida de GRPO con recompensa basada en ejecucion de codigo) sobre una base multilingue de 4.300 millones de parametros derivada de Gemma 3. El resultado reportado es una precision del 99,3% en validacion con el metodo pot y del 100% con adaptive_sc sobre 306 problemas, un dato notable para un ajuste que se completo en una Tesla T4 en 94,8 minutos.

Se trata de un modelo de nicho, con cero descargas y cero likes en el momento de la consulta, orientado a investigacion y evaluacion de tecnicas de RL para razonamiento matematico, no a un uso generalista en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal derivado de Gemma 3 (image-text-to-text), con adaptadores LoRA fusionados |
| Parametros totales | 4.300.079.472 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible en el repo (pesos publicados en 16 bits); el entrenamiento GRPO uso base en 4 bits |
| Idiomas soportados | ucraniano (uk) |
| Licencia | Gemma (terminos de licencia de Google) |
| Formato de pesos | safetensors |
| Tamano del repositorio | 8,6 GB |
| Modelo base | INSAIT-Institute/MamayLM-Gemma-3-4B-IT-v1.0 |
| Libreria | transformers |
| Pipeline | image-text-to-text |

## Arquitectura y entrenamiento

El modelo parte de MamayLM-Gemma-3-4B-IT-v1.0, un ajuste búlgaro-multilingue de Gemma 3 de 4B parametros con capacidad de entrada de imagen y texto. Sobre esa base se aplico un entrenamiento en dos etapas. La primera, SFT con LoRA, se realizo sobre soluciones verificadas generadas por Qwen3-8B (repositorio MakcDutch/MamayLM-4B-uk-school-math-trainsyn). La segunda etapa aplico GRPO (Group Relative Policy Optimization) con TRL y Unsloth: un nuevo LoRA sobre los pesos SFT ya fusionados, con base cuantizada a 4 bits, rango 16, 100 pasos con 4 prompts y 8 completaciones por paso (400 prompts en total), learning rate 5e-06 y temperatura 1.0. El entrenamiento se ejecuto en una Tesla T4 en fp16 durante 94,8 minutos.

La innovacion principal esta en la funcion de recompensa: se otorga 1 punto si el programa Python generado imprime la respuesta de referencia tras un formateo canonico, 0,1 adicionales si hay exactamente un bloque de codigo Python y -0,1 si no se genera codigo. Los prompts de entrenamiento combinan los problemas del split de entrenamiento de train.csv (excluyendo el 20% de validacion fijo) con problemas sinteticos de generadores propios, muestreados con mayor peso hacia las habilidades que presentaban errores en validacion.

## Capacidades

- Generacion de texto conversacional en ucraniano, heredada de la base MamayLM.
- Razonamiento matematico de nivel escolar (quinto de primaria) mediante program-of-thought: genera programas Python que resuelven el problema.
- Chain-of-thought en lenguaje natural como formato alternativo de respuesta.
- Entrada multimodal image-text-to-text por herencia de Gemma 3 (no reentrenada especificamente en esta tarea).
- Generacion de codigo Python acotada a la resolucion de problemas aritmeticos y de enunciado.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso mas alla del patron pot/cot.
- Capacidad multilingue limitada al ucraniano en el ajuste; el resto de idiomas de la base no se ha evaluado.
- No se documenta modo thinking con etiquetas think.

## Casos de uso

- Evaluacion de tecnicas de RL para razonamiento matematico: el modelo sirve como referencia reproducible de un pipeline SFT + GRPO con recompensa basada en ejecucion, util para investigadores que quieran replicar o comparar metodos.
- Tutor de matematicas escolares en ucraniano: dado un enunciado de quinto de primaria, el modelo genera un programa que se ejecuta para dar la respuesta, lo que permite verificar el resultado de forma automatica.
- Generacion de datos sinteticos de problemas matematicos: combinado con los generadores del proyecto, puede producir soluciones verificadas por ejecucion para ampliar datasets de entrenamiento.
- Investigacion sobre program-of-thought: permite estudiar como varia la precision entre pot, cot y adaptive_sc sobre un mismo conjunto de problemas.
- Benchmark de modelos pequenos en ucraniano: con 4.300 millones de parametros y precision reportada del 99,3%, sirve como linea base para comparar modelos mayores en esta tarea concreta.
- Prototipado de asistentes educativos con verificacion por codigo: la salida en bloques Python facilita integrar un ejecutor y un normalizador de respuestas en un pipeline educativo, tal como hace hw4lib.py en el repositorio del proyecto.
- Estudio de destilacion desde modelos mayores: el SFT sobre soluciones de Qwen3-8B documenta una via de transferencia de capacidad a un modelo de 4B.

## Benchmarks y rendimiento

Precision en validacion sobre 306 problemas (20% de train.csv, estratificado por habilidad):

| Metodo | Precision |
|---|---|
| pot | 99,3% |
| cot | 94,8% |
| pot→cot fallback | 99,3% |
| adaptive_sc | 100,0% |

Las respuestas pot proceden de la ejecucion del programa generado. adaptive_sc conserva la respuesta cuando pot y cot codiciosos coinciden y, en caso contrario, vota sobre 8 muestras adicionales de cada formato con temperatura 0,7. No se han publicado resultados en benchmarks estandar (MMLU, GSM8K, HumanEval) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en 16 bits: aproximadamente 8,6 GB solo para pesos, mas overhead de activaciones y cache KV; en la practica, 12-16 GB en funcion de la longitud de contexto.
- VRAM estimada en 4 bits: alrededor de 3-4 GB para pesos, viable en GPU consumer de 8 GB.
- GPU recomendadas: A100 o H100 para despliegue concurrente; RTX 4090 o RTX 3090 para inferencia individual en 16 bits; Tesla T4 fue suficiente para el entrenamiento GRPO en fp16 y 4 bits.
- Cabe en GPU consumer: si, en RTX 4090, RTX 3090 y, con cuantizacion, en RTX 4060 Ti de 8 GB o superiores.
- Opciones de despliegue: transformers, text-generation-inference (el modelo tiene la etiqueta endpoints_compatible), llama.cpp u Ollama si se generan pesos GGUF (no publicados en el repo), vLLM si se convierte el formato.
- Latencia y throughput: no disponibles. El entrenamiento completo de la etapa GRPO tardo 94,8 minutos en una T4, dato que no informa sobre inferencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Especialidad | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MamayLM-4B-uk-school-math-grpo | 4,3B | no disponible | Matematicas escolares en ucraniano | Gemma | Hugging Face, pesos safetensors |
| INSAIT-Institute/MamayLM-Gemma-3-4B-IT-v1.0 | 4B | no disponible | Chat multilingue (base) | Gemma | Hugging Face |
| Qwen3-8B | 8B | no disponible | Razonamiento y codigo general | Apache 2.0 (segun version) | Hugging Face |

La comparacion directa con Qwen3-8B no es homogenea: este ultimo se uso como generador de soluciones de referencia en el SFT y no esta especializado en ucraniano escolar. No se dispone de datos de benchmarks comparativos entre estos modelos en la tarea concreta.

## Limitaciones y advertencias

- Especializacion estrecha: el ajuste esta entrenado exclusivamente para problemas de matematicas de quinto de primaria en ucraniano; su rendimiento fuera de ese dominio no esta evaluado y probablemente sea deficiente.
- Riesgo de alucinacion en la respuesta en lenguaje natural (cot): la precision cae al 94,8% frente al 99,3% de pot, lo que indica que el formato cot es menos fiable; conviene verificar siempre mediante ejecucion.
- La recompensa depende de un ejecutor de Python y de un normalizador de respuestas; sin ese pipeline, la calidad del resultado no esta garantizada.
- Dependencia del formateo canonico de la respuesta de referencia: cambios en el normalizador pueden alterar la evaluacion.
- Sesgos de idioma: solo se ha validado en ucraniano; la herencia multilingue de Gemma 3 no se ha comprobado tras el ajuste.
- Licencia Gemma: el uso comercial esta sujeto a los terminos de Google, que imponen restricciones de uso aceptable y obligaciones de atribucion; revisar antes de desplegar.
- Contexto maximo no documentado: no se especifica la ventana soportada tras el ajuste, lo que limita la planificacion de cargas con enunciados largos.
- Modelo con cero descargas y cero likes: no hay evidencia de uso en produccion ni validacion independiente de los resultados reportados.
- El entrenamiento GRPO fue corto (100 pasos, 400 prompts) y sobre una unica T4; la robustez frente a distribuciones de problemas distintas a las de validacion no esta demostrada.

## Enlaces

- Hugging Face del modelo: https://huggingface.co/MakcDutch/MamayLM-4B-uk-school-math-grpo
- Modelo base: https://huggingface.co/INSAIT-Institute/MamayLM-Gemma-3-4B-IT-v1.0
- Repositorio de la etapa SFT: https://huggingface.co/MakcDutch/MamayLM-4B-uk-school-math-trainsyn
- Repositorio del proyecto con hw4lib.py, prompts y ejecutor: no disponible como enlace directo en la informacion proporcionada
- Paper o blog del modelo: no disponible
