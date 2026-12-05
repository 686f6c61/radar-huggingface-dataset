# alinabodnar/mamaylm-4b-ukrainian-math-qlora

## Resumen

MamayLM-4B Ukrainian Math QLoRA es un adaptador LoRA (no un modelo completo) entrenado sobre el modelo base INSAIT-Institute/MamayLM-Gemma-3-4B-IT-v1.0, una variante de Gemma 3 de 4.000 millones de parametros ajustada para instrucciones en ucraniano. El adaptador lo publica la usuaria alinabodnar en Hugging Face como parte de la cuarta tarea del curso de Inteligencia Artificial de la Universidad Catolica Ucraniana, y su objetivo concreto es resolver problemas de matematicas de quinto de primaria en ucraniano.

El problema que aborda es acotado pero medible: mejorar la precision de un modelo de 4B en un dominio especifico (aritmetica escolar en ucraniano) mediante ajuste supervisado con destilacion de conocimiento desde Qwen3-4B como modelo profesor. El resultado reportado es un salto de 76,47 % (mejor estrategia de prompting) a 95,10 % de exactitud en el conjunto de validacion, lo que lo convierte en un ejemplo util de como un adaptador pequeno (0,2 GB, ~0,69 % de parametros entrenados) puede especializar un modelo generalista.

Es relevante ahora como caso practico de QLoRA aplicado a un idioma de recursos medios como el ucraniano, con una metodologia reproducible (split estratificado, filtrado de soluciones del profesor por respuesta final, evaluacion por exact match) y un coste de entrenamiento muy bajo (una sola NVIDIA Tesla T4). No es un modelo de proposito general: es un artefacto de especializacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Gemma 3) con adaptador LoRA sobre el modelo base |
| Parametros totales | ~4.000 millones (heredados del base MamayLM-Gemma-3-4B-IT-v1.0); el adaptador entrena ~0,69 % de ellos |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (el entrenamiento uso secuencias de 768 tokens) |
| Tipos de cuantizacion | Entrenamiento en NF4 (QLoRA, 4 bits); el adaptador se distribuye en safetensors y puede combinarse con el base en FP16/BF16 o cuantizarse a 4/8 bits para inferencia |
| Idiomas soportados | Ucraniano (uk) |
| Licencia | Gemma Terms of Use (licencia "gemma") |
| Formato de pesos | safetensors (adaptador PEFT/LoRA); no incluye pesos completos |

## Arquitectura y entrenamiento

El adaptador se aplica sobre MamayLM-Gemma-3-4B-IT-v1.0, un transformer decoder-only de la familia Gemma 3 con aproximadamente 4.000 millones de parametros. El entrenamiento sigue el esquema QLoRA: los pesos del modelo base se cuantizan a 4 bits en formato NF4 y se congelan, y solo se entrenan los parametros LoRA (rango 16, alpha 32, dropout 0,05). La perdida se calcula unicamente sobre la respuesta del asistente.

Los datos proceden de un conjunto original de 1.526 problemas de matematicas que cubren 29 habilidades, dividido de forma estratificada (semilla 42) en 1.220 de entrenamiento y 306 de validacion. Se uso Qwen3-4B como profesor para generar soluciones cortas; cada respuesta final se comparo con la del conjunto original y se aceptaron 1.181 soluciones (96,80 % de cobertura). El ajuste fue SFT con 2 epocas, learning rate 1e-4, batch size 1 con acumulacion de gradientes 8, longitud maxima de secuencia 768, compute dtype FP32, optimizador Paged AdamW de 8 bits y una unica NVIDIA Tesla T4. Solo se usaron problemas de entrenamiento para la generacion del profesor y el fine-tuning.

## Capacidades

- Generacion de texto conversacional en ucraniano, heredada del modelo base MamayLM.
- Resolucion de problemas de matematicas de quinto de primaria en ucraniano, con solucion corta seguida de respuesta numerica final.
- Razonamiento aritmetico de varios pasos dentro del alcance del dataset (29 habilidades: multiplicacion, divisibilidad, redondeo, minimo comun multiplo, etc.).
- Formato de salida consistente: el modelo fue entrenado para producir respuesta final parseable (100 % de tasa de parseo en validacion).
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso generico fuera del dominio matematico.
- No se documenta vision, audio ni modo "thinking" explicito (aunque el modelo base Gemma 3 puede tener capacidades multimodales, este adaptador no las entrena ni las declara).
- Capacidad multilingue limitada al ucraniano segun la model card.

## Casos de uso

- Tutoria de matematicas escolares en ucraniano: el modelo genera una solucion breve y una respuesta numerica para problemas de quinto de primaria, adecuado para integrarse en una app educativa que valide la respuesta final de forma automatica.
- Generacion de ejercicios resueltos para profesores: dado un enunciado, produce una resolucion corta que puede revisarse y reutilizarse como material de aula, gracias a su formato de salida consistente.
- Evaluacion automatica de respuestas de alumnos: el modelo puede comparar su respuesta con la del estudiante y senalar discrepancias, usando el exact match como criterio primario.
- Prototipado rapido de asistentes educativos en ucraniano: al ser un adaptador de 0,2 GB sobre un base de 4B, se puede desplegar en una unica GPU consumer para demos y pruebas de concepto.
- Investigacion sobre destilacion de conocimiento en idiomas de recursos medios: sirve como referencia reproducible de como Qwen3-4B como profesor y QLoRA como metodo mejoran un modelo base en un dominio acotado.
- Fine-tuning incremental sobre el adaptador: al ser un modulo PEFT, se puede combinar con otros adaptadores o continuar el entrenamiento con nuevos problemas sin reentrenar el base.
- Benchmark interno de tecnicas de prompting frente a fine-tuning: el propio autor documenta la comparativa zero-shot, CoT, few-shot y CoT conciso, util para calibrar expectativas en equipos de ML.

## Benchmarks y rendimiento

Resultados reportados por el autor sobre el conjunto de validacion de 306 problemas, con exact match de la respuesta final:

| Metodo | Exactitud en validacion |
|---|---:|
| MamayLM zero-shot | 67,65 % |
| MamayLM CoT | 73,20 % |
| MamayLM few-shot | 71,57 % |
| MamayLM CoT conciso | 76,47 % |
| MamayLM ajustado (este adaptador) | 95,10 % |

El modelo ajustado resolvio correctamente 291 de 306 problemas, con una tasa de parseo de respuesta del 100 % y una mejora de 18,63 puntos porcentuales frente a la mejor estrategia de prompting. No se han publicado resultados en benchmarks estandar (MMLU, GSM8K, HumanEval) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el adaptador es de 0,2 GB, pero requiere cargar el modelo base de 4B. En FP16/BF16 el base ocupa aproximadamente 8 GB; en cuantizacion 4 bits, alrededor de 2,5-3 GB mas overhead.
- GPU recomendadas: NVIDIA Tesla T4 (usada para el entrenamiento), RTX 3060 12 GB, RTX 4070, RTX 4090, A100 o H100 para mayor throughput.
- Cabe en GPU consumer: si, en tarjetas con 8 GB o mas en FP16, y en 4-6 GB con cuantizacion del base.
- Opciones de despliegue: Transformers + PEFT (metodo documentado por el autor), vLLM y TGI tras fusionar el adaptador con el base, llama.cpp/Ollama si se convierte a GGUF.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MamayLM-4B Ukrainian Math QLoRA (este) | ~4B (adaptador ~0,69 %) | no disponible | Matematicas escolares en ucraniano | Gemma Terms of Use | Hugging Face (adaptador) |
| MamayLM-Gemma-3-4B-IT-v1.0 (base) | ~4B | no disponible | Instrucciones generales en ucraniano | Gemma Terms of Use | Hugging Face |
| Qwen3-4B (profesor) | ~4B | no disponible | Proposito general, multilingue | Apache 2.0 (segun el modelo original) | Hugging Face |

La comparativa directa con alternativas especializadas en matematicas en ucraniano no esta disponible en la informacion proporcionada. Frente a su base, este adaptador mejora la exactitud en el dominio concreto a costa de perder generalidad; frente a Qwen3-4B, que actua como profesor, no hay datos de evaluacion comparativa publicados.

## Limitaciones y advertencias

- Disenado exclusivamente para problemas de matematicas de quinto de primaria en ucraniano; su rendimiento fuera de ese dominio no esta evaluado.
- Puede cometer errores aritmeticos, especialmente en multiplicacion, divisibilidad, redondeo y calculo de minimo comun multiplo.
- Puede devolver respuestas matematicamente equivalentes en un formato incorrecto, lo que rompe el exact match aunque el razonamiento sea valido.
- Las soluciones del profesor se filtraron por respuesta final, lo que no garantiza que cada paso intermedio sea correcto; el modelo puede haber aprendido razonamientos parcialmente erroneos.
- Riesgo de alucinacion en enunciados fuera de distribucion o con vocabulario no visto.
- Licencia Gemma Terms of Use: impone restricciones de uso comercial y obligaciones de atribucion; revisar la politica de usos prohibidos antes de produccion.
- El repositorio contiene solo el adaptador; es imprescindible cargar el modelo base MamayLM-Gemma-3-4B-IT-v1.0 para su uso.
- El entrenamiento uso secuencias de 768 tokens; problemas con enunciados mas largos pueden truncarse.
- Sin datos publicados de sesgos; al estar entrenado en un unico idioma y dominio, no se recomienda su uso como modelo generalista.

## Enlaces

- Hugging Face del adaptador: https://huggingface.co/alinabodnar/mamaylm-4b-ukrainian-math-qlora
- Modelo base MamayLM-Gemma-3-4B-IT-v1.0: https://huggingface.co/INSAIT-Institute/MamayLM-Gemma-3-4B-IT-v1.0
- Modelo profesor Qwen3-4B: https://huggingface.co/Qwen/Qwen3-4B
- Paper QLoRA: https://arxiv.org/abs/2305.14314
- Paper LoRA: https://arxiv.org/abs/2106.09685
- Gemma Terms of Use: https://ai.google.dev/gemma/terms
- Gemma Prohibited Use Policy: https://ai.google.dev/gemma/prohibited_use_policy
