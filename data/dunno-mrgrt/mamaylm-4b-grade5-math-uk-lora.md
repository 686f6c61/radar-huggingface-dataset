# dunno-mrgrt/MamayLM-4B-grade5-math-uk-lora

## Resumen

MamayLM-4B-grade5-math-uk-lora es un adaptador LoRA (PEFT) sobre el modelo INSAIT-Institute/MamayLM-Gemma-3-4B-IT-v1.0, afinado especificamente para resolver problemas de matematicas de quinto de primaria en ucraniano. Lo desarrolla el usuario dunno-mrgrt en el contexto de la asignatura UCU AI 2026 (Homework 4), y su proposito es producir soluciones paso a paso que terminen con la linea canonica `Відповідь: <число>`. El modelo base es un Gemma 3 de 4B parametros adaptado al ucraniano por INSAIT, sobre el que se aplica un ajuste supervisado (SFT) con destilacion desde Qwen3-4B.

La relevancia del modelo es acotada y muy especifica: no es un modelo de proposito general, sino un adaptador de tarea para un benchmark educativo concreto. El interes tecnico esta en el pipeline de generacion de datos (destilacion con rejection sampling y pasada de rescate) y en el resultado de validacion, que mejora la linea base tanto en decodificacion greedy como frente a self-consistency con 8 muestras.

El repositorio ocupa 0,2 GB y contiene unicamente los pesos del adaptador en safetensors, no el modelo completo. Cualquier uso requiere cargar el modelo base MamayLM-Gemma-3-4B-IT-v1.0 y aplicar el adaptador encima.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer decoder-only Gemma 3 (modelo base MamayLM-Gemma-3-4B-IT-v1.0) |
| Parametros totales | no disponible (adaptador LoRA; el modelo base tiene 4B) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible en la model card (heredada del modelo base Gemma 3) |
| Tipos de cuantizacion | QLoRA 4-bit para el entrenamiento; el adaptador se distribuye en safetensors (fp16/bf16 segun carga) |
| Idiomas soportados | ucraniano (uk) |
| Licencia | gemma (Gemma Terms of Use) |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |
| Rango LoRA | r=16, alpha=16, dropout 0 |
| Modulos adaptados | todas las proyecciones de atencion y MLP del modelo de lenguaje (torre de vision congelada) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre un transformer decoder-only de la familia Gemma 3 (4B parametros) en su variante MamayLM adaptada al ucraniano. El ajuste es un SFT con LoRA de rango 16 y alpha 16 sobre todas las proyecciones de atencion y MLP del modelo de lenguaje, manteniendo congelada la torre de vision. El entrenamiento se realizo con Unsloth y TRL SFT en una GPU Kaggle T4, en QLoRA de 4 bits, durante 2 epocas con learning rate 2e-4, schedule lineal, warmup 10, AdamW de 8 bits, batch efectivo de 16 y longitud maxima de 1024 tokens. La perdida se calcula solo sobre la respuesta del asistente (prompt enmascarado).

Los datos de entrenamiento se construyeron por destilacion desde Qwen/Qwen3-4B en modo no-thinking. Se partio del split de entrenamiento del dataset del curso (Kmit Math 5, solo texto) excluyendo un split fijo de 306 problemas de validacion. Para cada problema se muestrearon 4 soluciones (T=0,7, top_p=0,8, top_k=20) y se aplico rejection sampling: solo se conservaron soluciones cuyo resultado final coincidia con la respuesta de referencia, no truncadas, en ucraniano sin caracteres CJK y con la linea final reescrita al formato canonico. Se admitieron como maximo 2 soluciones distintas por problema (prefiriendo las mas cortas y sin LaTeX). Los problemas sin ninguna muestra correcta se re-muestrearon usando las pistas y pasos intermedios del dataset (nunca la respuesta), verificando igualmente el resultado. El conjunto final consta de 2178 ejemplos procedentes de 1215 problemas; la exactitud greedy del profesor sobre el split de validacion fue de 0,9477.

## Capacidades

- Resolucion de problemas de matematicas de quinto de primaria en ucraniano con razonamiento paso a paso (chain-of-thought).
- Operaciones con numeros de varias cifras, decimales, redondeo y simplificacion de fracciones, segun el prompt recomendado.
- Salida estructurada con linea final canonica `Відповідь: <число>` en formato entero, decimal con punto o fraccion irreducible a/b.
- Generacion de texto en ucraniano dentro del dominio matematico entrenado.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso mas alla del CoT de resolucion.
- No se documenta modo thinking explicito ni capacidades de audio.
- La torre de vision del modelo base queda congelada y no se entrena; no se documenta uso multimodal en este adaptador.

## Casos de uso

- Correccion automatica de deberes de matematicas de quinto de primaria en ucraniano: el modelo genera la solucion paso a paso y una respuesta final parseable, lo que permite comparar con la solucion de referencia de forma automatica.
- Generacion de soluciones explicadas para plataformas educativas: dado un enunciado, produce el desarrollo y el resultado en el formato `Відповідь: <число>`, adecuado para mostrarse al alumno.
- Construccion de datasets sinteticos de matematicas en ucraniano: el adaptador puede generar soluciones CoT verificables que sirvan como datos de entrenamiento para modelos mayores o para aumentar cobertura del dominio.
- Evaluacion de modelos educativos: sirve como referencia afinada de tarea para comparar frente a la linea base y frente a estrategias de self-consistency en el mismo split de validacion.
- Asistente de refuerzo en aula con contexto acotado: al estar especializado en un unico dominio y formato, reduce la variabilidad de salida y facilita la integracion en interfaces de respuesta cerrada.
- Prototipado de pipelines de destilacion: el codigo y el esquema de rejection sampling descritos en la model card son reutilizables para adaptar otros modelos base a tareas educativas con verificacion automatica de respuesta.

## Benchmarks y rendimiento

Resultados de validacion sobre 306 problemas (exact match tras normalizacion), segun la model card:

| Modelo | Decodificacion | Exactitud |
|---|---|---|
| MamayLM base | greedy CoT | 0,8758 |
| MamayLM base | self-consistency con 8 muestras | 0,9510 |
| Este adaptador | greedy CoT (Unsloth, fp16, T4) | 0,9673 |

No se han publicado resultados de benchmarks estandar (MMLU, GSM8K, HumanEval) en la informacion disponible.

## Requisitos de hardware

- El adaptador pesa 0,2 GB; el modelo base de 4B parametros requiere cargarse aparte.
- VRAM estimada para inferencia del modelo base: aproximadamente 8-9 GB en fp16, 4-5 GB en cuantizacion 4-bit (QLoRA), 2-3 GB en 4-bit con cuantizacion agresiva tipo GGUF Q4.
- GPU recomendadas: T4 (16 GB) suficiente para fp16 con el adaptador, como demuestra el entrenamiento; A100, H100 o RTX 4090 para mayor throughput.
- Cabe en GPU de consumo: si, en RTX 3060 12 GB, RTX 4070, RTX 4090 y similares con cuantizacion 4-bit o fp16 en las de mayor VRAM.
- Opciones de despliegue: transformers + peft para cargar el adaptador, vLLM o TGI para servir el modelo fusionado, llama.cpp u Ollama si se convierte a GGUF.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este adaptador (MamayLM-4B-grade5-math-uk-lora) | LoRA sobre 4B | no disponible | SFT + destilacion para matematicas de 5º en ucraniano | gemma | Hugging Face (adaptador) |
| MamayLM-Gemma-3-4B-IT-v1.0 (base) | 4B | no disponible | Modelo IT general en ucraniano | gemma | Hugging Face |
| Qwen/Qwen3-4B (profesor) | 4B | no disponible | Modelo general con modo thinking | Apache 2.0 (segun modelo) | Hugging Face |

La comparacion directa con otros adaptadores especializados en matematicas de primaria en ucraniano no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- Dominio muy restringido: solo problemas de matematicas de quinto de primaria en ucraniano; el rendimiento fuera de ese dominio no esta caracterizado.
- Dependencia del formato de prompt: la exactitud reportada se obtuvo con un prompt concreto; variaciones en el enunciado o en el formato pueden degradar el resultado.
- Riesgo de alucinacion en pasos intermedios: aunque el resultado final se valida en el conjunto de validacion, el razonamiento puede contener errores no detectados por la metrica de exact match.
- Sesgos: no documentados; al derivar de un modelo base y de un profesor, puede heredar sesgos de ambos y del dataset del curso.
- Limitaciones de idioma: el adaptador esta entrenado solo en ucraniano; no se garantiza calidad en otros idiomas.
- Licencia Gemma: el uso comercial esta sujeto a los terminos de Gemma, que imponen restricciones y obligaciones de atribucion; revisar antes de desplegar en produccion.
- El repositorio solo contiene el adaptador: es necesario descargar y cargar el modelo base MamayLM-Gemma-3-4B-IT-v1.0, con su propio peso y requisitos de VRAM.
- Sin datos publicados de latencia, throughput ni comportamiento en produccion; el modelo se entreno en una unica T4, lo que limita las garantias de robustez.
- La torre de vision esta congelada y no se entrena; no debe asumirse capacidad multimodal en este adaptador.

## Enlaces

- Hugging Face del adaptador: https://huggingface.co/dunno-mrgrt/MamayLM-4B-grade5-math-uk-lora
- Modelo base: https://huggingface.co/INSAIT-Institute/MamayLM-Gemma-3-4B-IT-v1.0
- Modelo profesor (destilacion): https://huggingface.co/Qwen/Qwen3-4B
- No se han encontrado papers, blogs, repositorios ni demos adicionales en la informacion proporcionada.
