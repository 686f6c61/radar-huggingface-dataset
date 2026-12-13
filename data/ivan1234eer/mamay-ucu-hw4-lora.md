# ivan1234eer/mamay-ucu-hw4-lora

## Resumen

Mamay-ucu-hw4-lora es un adaptador LoRA (Low-Rank Adaptation) desarrollado por el usuario ivan1234eer sobre el modelo base INSAIT-Institute/MamayLM-Gemma-3-4B-IT-v1.0, una variante en ucraniano de Gemma 3 de 4.000 millones de parametros ajustada por el INSAIT Institute. El adaptador se ha entrenado especificamente para resolver problemas de matematicas escolares en ucraniano, en el marco del ejercicio Homework 4 del curso UCU AI 2026.

El modelo no es un modelo completo, sino un conjunto de pesos PEFT que debe cargarse sobre el modelo base. Se ha entrenado con 1.371 pares pregunta-respuesta reales del split oficial del curso, sin ejemplos sinteticos ni filas de test, y produce como salida la respuesta numerica canonica precedida del prefijo «Відповідь:». Es relevante como ejemplo de ajuste eficiente (QLoRA) para una tarea acotada de razonamiento matematico en un idioma de recursos limitados como el ucraniano.

El repositorio tiene un tamano de 0,0 GB, cero descargas y cero likes en el momento de la consulta, lo que indica que es un artefacto academico de un curso y no un modelo pensado para distribucion general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer decoder-only (Gemma 3 4B) |
| Parametros totales | no disponible (adaptador de rango 8; el modelo base tiene 4.000 millones) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (heredada del modelo base Gemma 3 4B) |
| Tipos de cuantizacion | QLoRA NF4 con doble cuantizacion durante el entrenamiento; cuantizaciones del adaptador no especificadas |
| Idiomas soportados | ucraniano (uk) |
| Licencia | gemma (Gemma Terms of Use) |
| Formato de pesos | safetensors (adaptador PEFT) |

## Arquitectura y entrenamiento

El adaptador aplica LoRA de rango 8 sobre las proyecciones query y value de la atencion del modelo base, con alpha 16 y dropout 0,05. El entrenamiento utiliza QLoRA con cuantizacion NF4 y doble cuantizacion, lo que reduce el coste de memoria del modelo base durante el ajuste. Se realiza un unico epoch de SFT (supervised fine-tuning) con tasa de aprendizaje 0,0001, tamano de batch efectivo 8 y semilla 42. Los tokens del prompt se enmascaran en la perdida, de modo que el modelo solo aprende a generar la respuesta.

Los datos de entrenamiento son 1.371 pares pregunta-respuesta del split oficial del curso UCU AI 2026, sin ejemplos sinteticos ni filas de test. El split de validacion se determina por hash del ID dentro de cada habilidad, y las preguntas duplicadas de validacion se eliminan del conjunto de entrenamiento. La salida objetivo es la respuesta numerica canonica con el prefijo «Відповідь:», y las formas fraccionaria y decimal se puntuan por separado.

## Capacidades

- Resolucion de problemas de matematicas escolares en ucraniano, con respuesta numerica canonica.
- Generacion de texto y razonamiento matematico heredados del modelo base MamayLM-Gemma-3-4B-IT-v1.0.
- Comprension de enunciados matematicos en ucraniano con formato de respuesta controlado.
- No se documenta soporte de tool calling ni function calling en el adaptador.
- No se documenta soporte de agentes ni razonamiento multi-paso explicito.
- Capacidades multilingues limitadas al ucraniano en el ajuste; el modelo base puede tener otras, no verificadas para este adaptador.
- No se documenta modo thinking, vision ni audio en el adaptador.

## Casos de uso

- Evaluacion academica de matematicas escolares: el adaptador puede corregir o generar respuestas numericas a problemas del temario del curso UCU AI 2026, ya que se ha entrenado con el split oficial y produce el formato «Відповідь:» esperado.
- Generacion de soluciones en formato canonico: util para pipelines que necesitan una respuesta numerica parseable, gracias al prefijo fijo y a la distincion entre forma fraccionaria y decimal.
- Investigacion sobre ajuste eficiente: sirve como referencia reproducible de QLoRA (rango 8, NF4, doble cuantizacion) sobre un modelo de 4B en un idioma de recursos limitados.
- Prototipado de tutoria matematica en ucraniano: el adaptador puede integrarse en un asistente educativo que responda a ejercicios escolares, siempre con validacion humana.
- Benchmark de adaptadores LoRA: permite comparar el rendimiento de un adaptador de rango bajo frente al modelo base en una tarea acotada con metrica de exact match.
- Docencia y ejercicios de curso: reproduccion del flujo de entrenamiento y evaluacion descrito en el repositorio del curso (code/lora.py).

## Benchmarks y rendimiento

| Metrica | Resultado |
|---|---|
| Exact match en validacion (greedy) | 118/155 (76,13%) |

Este resultado corresponde unicamente al split de validacion del curso, con formas fraccionaria y decimal puntuadas por separado. No se han publicado resultados en benchmarks estandar (MMLU, GSM8K, HumanEval) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma especifica para el adaptador; depende del modelo base Gemma 3 4B y de la cuantizacion empleada.
- GPU recomendadas: no disponibles en la informacion proporcionada; el modelo base de 4B es compatible con GPU de consumo en cuantizaciones bajas, pero no se confirma para este adaptador.
- Cabe en GPU de consumo: no confirmado en la informacion disponible.
- Opciones de despliegue: carga del modelo base con Transformers y del adaptador con PEFT, segun la model card; el repositorio del curso incluye code/lora.py para el prompt y el procedimiento de decodificacion. No se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Mamay-ucu-hw4-lora (este) | Adaptador LoRA rango 8 sobre 4B | no disponible | gemma | Hugging Face, 0 descargas |
| INSAIT-Institute/MamayLM-Gemma-3-4B-IT-v1.0 (base) | 4.000 millones | no disponible | gemma | Hugging Face |
| Gemma 3 4B IT (original) | 4.000 millones | no disponible | gemma | Hugging Face |

No se dispone de datos de rendimiento comparables entre estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- Es un adaptador, no un modelo autonomo: requiere cargar el modelo base INSAIT-Institute/MamayLM-Gemma-3-4B-IT-v1.0 con Transformers y aplicar PEFT.
- Entrenado solo con 1.371 pares y un unico epoch: riesgo alto de sobreajuste y de generalizacion limitada fuera del split del curso.
- El exact match del 76,13% se mide solo en el split de validacion del curso; no es un indicador de rendimiento general.
- Idiomas: el ajuste esta limitado al ucraniano; no se garantiza un comportamiento correcto en castellano u otros idiomas.
- Riesgo de alucinacion en enunciados fuera de distribucion o con formatos no vistos durante el entrenamiento.
- Sesgos: no documentados, pero heredables del modelo base y de los datos del curso.
- Licencia gemma: el uso comercial esta sujeto a los Gemma Terms of Use; conviene revisar las restricciones antes de un despliegue en produccion.
- Repositorio con 0 descargas y 0 likes: no hay evidencia de uso ni validacion externa.
- No se documentan capacidades de tool calling, agentes ni vision para este adaptador.

## Enlaces

- Hugging Face: https://huggingface.co/ivan1234eer/mamay-ucu-hw4-lora
- Modelo base: https://huggingface.co/INSAIT-Institute/MamayLM-Gemma-3-4B-IT-v1.0
- Repositorio del curso UCU AI 2026 (referenciado en la model card, code/lora.py): no disponible como URL en la informacion proporcionada.
