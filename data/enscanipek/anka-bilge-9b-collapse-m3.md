# enscanipek/ANKA-Bilge-9B-Collapse-M3

## Resumen

ANKA-Bilge-9B-Collapse-M3 es un adaptador LoRA de investigación (47.185.920 parámetros entrenables) construido sobre el modelo base Bilge-9B, desarrollado por el usuario enscanipek. No es un modelo conversacional ni un asistente general: es la "brazo de control" (control arm) de un estudio experimental sobre el fenómeno de colapso de modelo (model collapse) que aparece cuando un modelo de lenguaje se entrena recursivamente con texto generado por sí mismo, en este caso sobre continuaciones en turco.

El experimento parte de un adaptador de referencia M0 ajustado con texto humano real del corpus Turkish Wiki-40B y avanza tres generaciones (M1, M2 y M3) en las que cada estudiante aprende únicamente de las continuaciones sintéticas de la generación anterior. Tras la tercera iteración, el adaptador alcanza una perplejidad de validación de 206,56 frente a los 18,90 de M0, y 746 de cada 1.000 continuaciones superan el umbral de repetición severa.

El interés de este adaptador reside en su valor documental dentro del proyecto ANKA Guard: sirve como línea base para cuantificar el coste de entrenar repetidamente con datos sintéticos y como término de comparación frente a los adaptadores Guard-M1/M2/M3, que aplican una penalización de divergencia KL hacia el profesor M0. El repositorio ocupa solo 0,4 GB y se distribuye en formato PEFT safetensors bajo la licencia personalizada bilge-community-1.0.

## Especificaciones tecnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre una base Qwen3 de 9B con atención causal estándar |
| Parámetros totales | 47.185.920 (parametros del adaptador LoRA); parametros totales del modelo base no disponibles |
| Parámetros activos | No es MoE; no aplica |
| Longitud de contexto | No disponible en la información proporcionada |
| Tipos de cuantizacion | No disponible; el adaptador se publica en FP32 (504 tensores) |
| Idiomas soportados | Turco (tr) |
| Licencia | bilge-community-1.0 (etiquetada como "other") |
| Formato de pesos | safetensors (PEFT); fichero adapter_model.safetensors de 180,06 MiB |

Datos adicionales de la ficha: biblioteca "peft", pipeline text-generation, modelo base enscanipek/ANKA-Bilge-9B-M0, tamaño del repositorio 0,4 GB, creado el 21 de diciembre de 2026 y actualizado el 23 de diciembre de 2026.

## Arquitectura y entrenamiento

El adaptador es un LoRA de bajo rango (47,19M de parámetros) que se acopla sobre el modelo base Bilge-9B, un transformer de arquitectura Qwen3. El procedimiento de carga exige fusionar primero la referencia M0 en la base FP16 fijada y después adjuntar únicamente este estudiante; la configuración del estudiante deja intencionadamente sin asignar la base cruda, de modo que cargarlo sobre Bilge sin adaptar, o apilar estudiantes anteriores, invalida la reproducibilidad del experimento.

El entrenamiento sigue un esquema recursivo en tres generaciones: M0 se ajusta con texto humano del corpus Turkish Wiki-40B; a partir de ahí, únicamente las continuaciones generadas por cada brazo alimentan el entrenamiento del estudiante siguiente. Collapse (el brazo de control) usa entropía cruzada estándar sobre los objetivos sintéticos. Guard añade una penalización de divergencia KL hacia el profesor M0 fijado, con temperatura 1 y muestreo de un microbatch de los ocho disponibles por actualización. El bucle de entrenamiento de esta revisión R1 empleó el paquete anka-guard 0.1.1 para el enrutamiento de objetivos, la entropía cruzada, la KL forward muestreada y la suma de ambos términos.

Punto relevante de trazabilidad: la revisión R1 sustituye a una ejecución anterior de Bilge tras detectarse un error de decodificación de texto; se reconstruyó el panel turco y se reentrenó M0 y los seis estudiantes por completo. Hay que usar artefactos R1 de forma consistente, ya que las revisiones previas describen una representación de entrada distinta.

## Capacidades

- Continuación y generación de texto libre en turco (causal LM de 9B parámetros en base Qwen3).
- Completado de prefijos: recibe un contexto humano y genera hasta 128 tokens por defecto en las evaluaciones (temperatura 0,8, top-p 0,9).
- Capacidad de modelado de probabilidad de tokens: se utilizó para medir preferencias forzadas (tarea KR-287 de elección de clave con probabilidad log del token medio).
- No vuelca etiquetas de razonamiento explícitas: no dispone de modo "thinking" documentado en esta ficha.
- No tiene soporte de chat ni de formato instructivo declarado; la model card indica explícitamente que no es un modelo conversacional.
- No se documenta soporte de tool calling ni de function calling.
- No se documenta vision, audio ni multimodalididad.
- No se documentan capacidades de agente o razonamiento multi-step.

## Casos de uso

- Línea base experimental para investigación sobre model collapse: el adaptador documenta el deterioro tras tres rondas de entrenamiento recursivo sobre continuaciones sintéticas (PPL 206,56 frente a 18,90 en M0), lo que permite medir cuánto se degrada el modelo con cada iteración y calibrar umbrales de "repetición severa".
- Calibración de datasets sintéticos: sirve para detectar en qué momento las continuaciones sintéticas dejan de añadir señal útil y empiezan a amplificar colas de baja probabilidad, usando las métricas Repeat-3 (64,82%) y Distinct-3 (58,22%) del propio paper.
- Validación de técnicas de mitigación: cualquier método que prometa estabilizar el entrenamiento recursivo (KL hacia el profesor, regularización, filtrado de muestras) puede compararse contra este brazo de control para cuantificar la mejora neta, como hace Guard M3 con 86,00% menos de perplejidad.
- Reproducibilidad de estudios sobre modelos turcos: al publicarse el adaptador, la configuración de LoRA, los hashes y el cargador (load_anka.py) junto a R1, permite replicar el experimento en un entorno de 0,4 GB y extenderlo a otros idiomas cambiando el corpus base.
- Estudio de preferencias y colapso de comportamiento: la tarea KR-287 (282 preferencias clave en 287 ítems) muestra que el adaptador conserva 159/287 claves tras M3, útil para analizar cómo se degrada la selección de token sin degradación catastrófica del ranking.
- Búsqueda y documentación de casos de estudio en docencia o revisión metodológica: es un artefacto pequeño y bien documentado (tablas de NLL, PPL, repetición, intervalos) que se puede usar como ejemplo reproducible en seminarios sobre calidad de datos y entrenamiento recursivo.
- Evaluación comparativa de arquitecturas sobre Qwen3-9B: al estar el adaptador aislado en safetensors y con script de carga, se puede intercambiar entre distintos checkpoints Qwen3-9B para estudiar la transferencia de este tipo de colapso a otras bases.

## Benchmarks y rendimiento

Métricas de validación sobre el mismo panel turco (175 tokens objetivo por documento):

| Checkpoint | Mean NLL | PPL | Objetivos de entrenamiento |
|---|---:|---:|---|
| Reference M0 | 2,9393 | 18,90 | Texto humano |
| Collapse M1 | 3,3133 | 27,48 | D1 compartido |
| Guard M1 | 3,1440 | 23,20 | D1 compartido |
| Collapse M2 | 4,2248 | 68,36 | D2 desde Collapse M1 |
| Guard M2 | 3,3224 | 27,73 | D2 desde Guard M1 |
| **Collapse M3 (este modelo)** | **5,3306** | **206,56** | **D3 desde Collapse M2** |
| Guard M3 | 3,3645 | 28,92 | D3 desde Guard M2 |

Comparación Guard-M3 frente a Collapse-M3: la perplejidad de Guard es un 86,00% inferior (intervalo de confianza del 95% emparejado: 85,55%-86,43%). La diferencia emparejada de pérdida media por documento, Guard menos Collapse, es de −1,96605 nats por token objetivo (IC 95%: −1,99725 a −1,93422). El diseño indica que las perplejidades brutas entre familias de modelos no son directamente comparables.

Métricas de generación (1.000 prompts emparejados de 48 tokens, hasta 128 tokens generados, T=0,8, top-p=0,9):

| Checkpoint | Repeat-3 | Distinct-3 | Severe | KR-287 keyed | Multi-KR100 keyed |
|---|---:|---:|---:|---:|---:|
| Reference M0 | 15,66% | 94,26% | 81/1.000 | 168/287 | 42/100 |
| **Collapse M3** | **64,82%** | **58,22%** | **746/1.000** | **159/287** | **40/100** |
| Guard M3 | 57,89% | 65,48% | 654/1.000 | 169/287 | 40/100 |

Diferencia Guard menos Collapse en repetición severa: −9,20 puntos porcentuales (IC 95%: −12,60 a −5,90). Solo Collapse superó el umbral en 193 prompts y solo Guard en 101. En KR-287, Guard retuvo 161 de las 168 preferencias de M0 y Collapse 152; el margen medio sobre la alternativa fue de 0,305 frente a 0,458 nats por token.

## Requisitos de hardware

- VRAM estimada para inferencia: el adaptador LoRA añade solo 180,06 MiB en FP32 y 47,19M de parámetros entrenables, pero la inferencia requiere cargar el modelo base Bilge-9B completo (Qwen3-9B); los requisitos de memoria vienen determinados por la base, no por el adaptador.
- GPU recomendadas: no disponible en la información proporcionada; por tamaño de base (9B) cabría esperar consumo de orden de 18-20 GB en FP16/BF16, pero no se confirma con datos del repositorio.
- Cabe en consumer GPU: no disponible; depende del modelo base y del formato de cuantización, ninguno de los cuales se documenta aquí.
- Opciones de despliegue: la única ruta documentada es la carga mediante PEFT (biblioteca peft) con el fusionado previo de Reference M0 sobre la base fija FP16; no se publican integraciones con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles.
- Nota operativa: el adaptador exige un merge en dos pasos (M0 → base, después este estudiante), por lo que pipelines que esperan un checkpoint único autocontenido no son aplicables.

## Comparativa con modelos similares

| Modelo | Parámetros adaptador | PPL validación | Repetición severa | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Collapse M3 (este) | 47,19M | 206,56 | 746/1.000 | bilge-community-1.0 | Hugging Face PEFT |
| Guard M3 | 47,19M | 28,92 | 654/1.000 | bilge-community-1.0 | Hugging Face PEFT |
| Reference M0 | no disponible | 18,90 | 81/1.000 | bilge-community-1.0 | Hugging Face PEFT |
| Collapse M2 | no disponible | 68,36 | no disponible | bilge-community-1.0 | Hugging Face PEFT |

Alternativas fuera de la familia ANKA-Bilge-9B: no disponibles en la información proporcionada (no se citan modelos comparables de otros autores).

## Limitaciones y advertencias

- Sesgos: el adaptador está especializado exclusivamente en turco y entrenado sobre Turkish Wiki-40B; los sesgos del corpus y de la generación recursiva no se han evaluado.
- Riesgo de alucinación y degeneración: la model card reporta 746/1.000 generaciones con repetición severa y Repeat-3 del 64,82%; no es apto para generación de texto en producción sin filtrado.
- No es un modelo conversacional: no tiene formato de chat ni de instrucciones, por lo que puede fallar ante prompts con rol o marcado de sistema.
- Restricciones de licencia: la licencia bilge-community-1.0 está etiquetada como "other"; no se detallan en la información disponible los términos de uso comercial, por lo que no se debe asumir uso comercial permitido.
- Contexto y longitud: no disponible; no se documenta la ventana de contexto exacta de la base Qwen3 usada.
- Carga: intentar cargar el adaptador sobre Bilge sin fusionar antes M0, o apilar estudiantes previos, cambia los resultados del experimento y puede producir salidas incoherentes.
- Trazabilidad de versiones: usar siempre artefactos R1; las revisiones anteriores corresponden a una representación de entrada con un error de decodificación.
- Datos limitados de comparación cruzada: la model card advierte de que las perplejidades brutas entre familias de modelos no son comparables.
- Idiomas: solo turco; no hay soporte declarado de castellano u otros idiomas.

## Enlaces

- Hugging Face: https://huggingface.co/enscanipek/ANKA-Bilge-9B-Collapse-M3
- Modelo base Reference M0: https://huggingface.co/enscanipek/ANKA-Bilge-9B-M0
- Adaptador Guard M3: https://huggingface.co/enscanipek/ANKA-Bilge-9B-Guard-M3
- Adaptadores Collapse M1 y M2: https://huggingface.co/enscanipek/ANKA-Bilge-9B-Collapse-M1 y https://huggingface.co/enscanipek/ANKA-Bilge-9B-Collapse-M2
- Adaptadores Guard M1 y M2: https://huggingface.co/enscanipek/ANKA-Bilge-9B-Guard-M1 y https://huggingface.co/enscanipek/ANKA-Bilge-9B-Guard-M2
- Colección ANKA Guard (mitigación de model collapse): https://huggingface.co/collections/enscanipek/anka-guard-model-collapse-mitigation-6b280c7c4ebe9eb3b732ca0a
- Investigación / demo: https://huggingface.co/spaces/enscanipek/anka-guard
- Repositorio de código: https://github.com/enscanipek/anka-guard
- Paquete PyPI: https://pypi.org/project/anka-guard/0.1.1/
- Licencia Bilge: https://bilge.gov.tr/license
- Dataset Turkish Wiki-40B: https://huggingface.co/datasets/google/wiki40b
- Historial de revisiones: https://huggingface.co/enscanipek/ANKA-Bilge-9B-Collapse-M3/commits/main
- Ficheros del repositorio: student/adapter_model.safetensors, student/adapter_config.json, export.json, load_anka.py
