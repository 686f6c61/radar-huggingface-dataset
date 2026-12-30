# jonpark0/Qwen4-35B-A3B-korean-medicine-lora-v2

## Resumen

Qwen4-35B-A3B-korean-medicine-lora-v2 es un adaptador LoRA publicado por jonpark0 sobre el modelo base Qwen/Qwen4-35B-A3B, especializado en medicina tradicional coreana (hanuihak, "한의학"). El adaptador se ha entrenado con 44.244 registros de literatura médica coreana clásica, preguntas y respuestas, traducción de texto antiguo, composiciones de prescripciones y datos de materias medicinales, con 300 ejemplos reservados para verificación durante el entrenamiento.

El modelo resuelve la brecha de conocimiento especializado en un modelo generalista: el adaptador mejora de forma medible las tareas de terminología, identificación de sinónimos de plantas medicinales, composición de prescripciones y traducción de textos clásicos coreanos, con incrementos de F1 de hasta 59 puntos en algunas categorías según la model card.

Es relevante para investigadores que trabajen en dominios de conocimiento muy específicos con datos públicos escasos, ya que demuestra que un LoRA de rango 32 entrenado sobre un MoE congelado (sin modificar los pesos de los expertos) puede adaptar el modelo a un dominio técnico con un único epoch y recursos muy reducidos (repositorio de 0,1 GB).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA sobre transformer MoE (Qwen/Qwen4-35B-A3B) |
| Parametros totales | No disponible para el adaptador completo; LoRA: 16.711.680 parametros en 160 capas adaptadas |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible (entrenamiento con secuencias de hasta 1.024 tokens) |
| Tipos de cuantizacion | No especificado por el autor; compatible con las cuantizaciones del modelo base |
| Idiomas soportados | Coreano (ko) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre el modelo base Qwen/Qwen4-35B-A3B, un transformer de arquitectura MoE. El entrenamiento congela los pesos del modelo base y del router de expertos: solo se adaptan capas lineales de atención y de MLP. En concreto, según la model card, se adaptan las proyecciones q/k/v/o de 10 capas de atención y los shared experts de 40 capas, lo que suma 160 capas adaptadas y 16.711.680 parámetros LoRA. No se incluyen capas de encoders de imagen ni de audio.

La configuración de LoRA es r=32, alpha=32, dropout 0,05, tasa de aprendizaje 1e-4 con programación cosine, batch de 16 y longitud máxima de 1.024 tokens, durante 1 epoch. El dataset v2 suma 44.244 registros procedentes de tres fuentes: el servicio de información de literatura clásica del Instituto de Medicina Coreana (15.298 preguntas y respuestas, 5.414 traducciones, 1.085 resúmenes de capítulos), datos de prescripciones y materias medicinales del mismo instituto (7.962 composiciones y aplicaciones, 3.581 términos de síntomas, 1.461 materias) y datos abiertos de terminología y ontología de medicina coreana (9.443 definiciones, composiciones, aplicaciones y sinónimos de plantas medicinales). En la v2 se excluyeron del entrenamiento las variaciones y combinaciones de prescripciones usadas en la evaluación, así como las preguntas de test.

## Capacidades

- Generación de texto en coreano orientada a terminología de medicina tradicional coreana.
- Traducción de textos clásicos coreanos: mejora de 35,5 puntos de F1 en la tarea de traducción de literatura antigua.
- Identificación de definiciones de términos médicos y sinónimos de plantas medicinales (hasta 59,3 puntos de F1 de mejora).
- Composición de prescripciones y aplicación terapéutica (주치) según datos de libros de texto y de literatura clásica.
- Consultas sobre propiedades de materias medicinales (성미·귀경: naturaleza, sabor y meridianos).
- Terminología de síntomas y su correspondencia con entradas de diccionario.
- No se documenta soporte de tool calling, function calling, agentes ni razonamiento multi-paso en la información disponible.
- No hay capacidades de visión, audio ni modo thinking documentadas para el adaptador.

## Casos de uso

- Investigación en humanidades médicas coreanas: el adaptador permite consultar en lenguaje natural corpus de literatura clásica y obtener traducciones con un 79,8 de F1 en la tarea de traducción, frente al 44,3 del modelo base.
- Construcción de ontologías y bases de conocimiento del dominio: con mejoras de F1 de +27,6 en sinónimos de plantas medicinales y +27,9 en composición de prescripciones, el adaptador sirve para poblar grafos de conocimiento y diccionarios terminológicos.
- Sistemas de búsqueda semántica sobre corpus de hanuihak: el adaptador mejora la cobertura terminológica para indexar y recuperar documentos por concepto, especialmente en sinónimos y síntomas.
- Asistencia a la traducción de textos históricos: la mejora de +35,5 de F1 en traducción de literatura clásica lo hace útil como primer borrador de traducción para revisión humana.
- Educación e investigación en farmacopea coreana: con F1 de 83,3 en propiedades de materias medicinales y 78,9 en sinónimos, puede apoyar la consulta de fichas de materias en contextos de estudio.
- Prototipos de evaluación de dominio: sirve como referencia metodológica para medir el efecto de un LoRA r=32 sobre un MoE congelado en tareas técnicas de bajo recurso.
- Aplicaciones de acceso público a la información sanitaria en coreano: solo con fines informativos y no diagnósticos, el adaptador puede alimentar FAQs sobre terminología y conceptos básicos del dominio.

## Benchmarks y rendimiento

El autor publica resultados en KMMLU-Pro-2026 (opción múltiple, tasa de acierto) y una evaluación propia de 810 preguntas no vistas con F1 a nivel de carácter (sobre 100).

| Examen KMMLU-Pro-2026 | Antes del entrenamiento | v1 | v2 | v2 − antes |
|---|---|---|---|---|
| Médico coreano + farmacéutico de medicina coreana | 66,2 % | 74,1 % | 72,5 % | +6,4 |
| Médico coreano | 56,5 % | 68,8 % | 65,9 % | +9,4 |
| Farmacéutico de medicina coreana | 77,2 % | 80,1 % | 80,1 % | +2,9 |
| Médico | 72,9 % | 80,5 % | 80,5 % | +7,5 |
| Farmacéutico | 75,4 % | 80,1 % | 78,9 % | +3,5 |

| Tarea (810 preguntas no vistas) | N | Antes | v2 | Diferencia |
|---|---|---|---|---|
| Definición de términos | 74 | 17,6 | 24,3 | +6,7 |
| Aplicación terapéutica (주치) | 76 | 17,8 | 23,1 | +5,3 |
| Sinónimos de plantas medicinales | 77 | 25,5 | 53,1 | +27,6 |
| Composición de prescripciones | 73 | 22,1 | 50,0 | +27,9 |
| Preguntas y respuestas sobre literatura | 200 | 20,6 | 39,0 | +18,5 |
| Traducción de literatura clásica | 100 | 44,3 | 79,8 | +35,5 |
| Composición de prescripciones de libro de texto | 60 | 21,3 | 54,4 | +33,1 |
| Aplicación de prescripciones de libro de texto | 60 | 18,5 | 61,8 | +43,2 |
| Propiedades (성미·귀경) de materias medicinales | 30 | 24,2 | 83,3 | +59,0 |
| Sinónimos de materias medicinales | 30 | 19,6 | 78,9 | +59,3 |
| Términos de síntomas | 30 | 7,7 | 44,0 | +36,3 |

No se han publicado resultados de benchmarks para MMLU, HumanEval, GSM8K ni pruebas estándar comparables en la información disponible. El autor advierte que las puntuaciones F1 de la v2 y las de la v1 no son directamente comparables porque los conjuntos de evaluación son distintos.

## Requisitos de hardware

- El adaptador LoRA ocupa 0,1 GB en disco; los requisitos de inferencia los determina el modelo base de 35B parámetros. No hay datos específicos de la información disponible.
- Inferencia del modelo base con cuantización de 4 bits: aproximadamente 20-22 GB de VRAM (estimación orientativa, no publicada por el autor).
- Para pesos en fp16/bf16 del modelo base (35B) se necesita en torno a 70 GB de VRAM; en modo MoE con offload de expertos a CPU puede ejecutarse con menos VRAM pero mayor latencia.
- GPUs recomendadas: A100 40/80 GB o H100 para inferencia en fp16; RTX 4090 (24 GB) o GPUs con 24 GB o más para cuantizaciones de 4 bits.
- Opciones de despliegue: vLLM o TGI para alta concurrencia (según el soporte del modelo base), llama.cpp/Ollama si se convierte a GGUF; PEFT para cargar el adaptador junto al modelo base.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| jonpark0/Qwen4-35B-A3B-korean-medicine-lora-v2 | LoRA de 16,7 M sobre base de 35B MoE | No disponible | KMMLU-Pro 2026: 65,9-80,5 %; F1 dominio: 23,1-83,3 | Apache 2.0 | Hugging Face |
| Modelo base Qwen/Qwen4-35B-A3B | 35B MoE | No disponible | Referencia: 56,5-77,2 % en los mismos exámenes | Según el modelo base (no disponible) | Hugging Face |
| Adaptador v1 del mismo autor | LoRA similar | No disponible | KMMLU-Pro: 68,8-80,5 % | Apache 2.0 | Hugging Face |

No se dispone en la información proporcionada de otros adaptadores comparables de medicina coreana ni de modelos de dominio público con los que contrastar más allá del modelo base y la v1.

## Limitaciones y advertencias

- El autor señala explícitamente que el adaptador es para investigación sin fines lucrativos. Aunque la licencia declarada es Apache 2.0, esa restricción de uso debe tenerse en cuenta y validarse antes de cualquier uso comercial.
- Advertencia médica del autor: no debe usarse para diagnóstico ni prescripción reales; el modelo puede presentar contenido erróneo como si fuera un hecho.
- Riesgo de alucinación elevado en preguntas fuera del dominio de entrenamiento o cuando el modelo base no tiene información suficiente.
- El adaptador solo está entrenado para coreano; la calidad fuera del coreano no está garantizada.
- El entrenamiento se realizó con un único epoch y hasta 1.024 tokens, por lo que los textos largos pueden requerir estrategias de segmentación.
- El modelo base no fue modificado; sus sesgos, alucinaciones y errores preexistentes se heredan y pueden verse amplificados o alterados por el adaptador.
- En KMMLU-Pro-2026 la v2 obtiene puntuaciones ligeramente inferiores a la v1 en tres de los cinco exámenes, lo que sugiere que la v2 prioriza otras tareas (traducción, terminología) a costa de ligero retroceso en algunas preguntas de tipo examen.
- La evaluación con las 810 preguntas no es directamente comparable con la de la v1.
- Repositorio con 0 descargas y 0 likes: no hay evidencia externa de uso ni verificación independiente.
- No se documenta el hardware de entrenamiento ni los recursos empleados.

## Enlaces

- Hugging Face: https://huggingface.co/jonpark0/Qwen4-35B-A3B-korean-medicine-lora-v2
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Datos de literatura clásica y prescripciones del Instituto de Medicina Coreana (portal de datos públicos): https://www.data.go.kr
- Repositorio PEFT: https://github.com/huggingface/peft
