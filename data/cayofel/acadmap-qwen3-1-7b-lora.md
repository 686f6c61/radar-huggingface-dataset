# cayofel/acadmap-qwen3-1.7b-lora

## Resumen

AcadMap-PTBR-Qwen3-1.7B es un modelo de lenguaje especializado en portugues de Brasil, desarrollado por Cayo Oliveira (estudiante de doctorado en el Centro de Informatica de la Universidade Federal de Pernambuco) como adaptacion del modelo base Qwen3-1.7B mediante LoRA. Su proposito es ayudar a instituciones de educacion superior a interpretar los resultados agregados por curso del Examen Nacional de Desempeno de los Estudiantes (ENADE) de Brasil y utilizarlos para planificar apoyo estudiantil. El modelo no calcula estadisticas ni predice notas individuales: explica resultados ya producidos por un pipeline estadistico separado.

Tecnicamente, se trata de un transformer de 1.720.574.976 parametros (1.7B) afinado con LoRA de rango 8 sobre las proyecciones query/value de las ultimas 16 capas, usando MLX-LM sobre Apple Silicon. El checkpoint publicado corresponde al paso 2.000, fusionado en pesos Safetensors. El contexto de entrenamiento se limito a 1.024 tokens y el unico idioma declarado es el portugues (pt).

Su relevancia es doble: por un lado, demuestra que un modelo pequeno (1.7B) puede alcanzar una fidelidad numerica muy alta (99,95% de hechos numericos reproducidos) cuando se especializa en una tarea de formato acotado; por otro, documenta con rigor las limitaciones de ese resultado, ya que la evaluacion usa plantillas similares a las de entrenamiento y no mide razonamiento general ni prompts escritos por usuarios reales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (base Qwen3-1.7B) con adaptadores LoRA fusionados |
| Parametros totales | 1.720.574.976 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 1.024 tokens (longitud maxima de secuencia en entrenamiento; contexto nativo del base no disponible en la informacion proporcionada) |
| Tipos de cuantizacion | GGUF F16 (conversion auditada); otras cuantizaciones no disponibles |
| Idiomas soportados | Portugues (pt), variante de Brasil |
| Licencia | Apache-2.0 |
| Formato de pesos | Safetensors (checkpoint fusionado); GGUF F16 disponible como conversion auditada |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3-1.7B, un transformer decoder-only de 1.7B parametros bajo licencia Apache-2.0. Sobre el se aplico un afinado LoRA con MLX-LM en Apple Silicon, con rango 8 restringido a las proyecciones query y value de las ultimas 16 capas. Los hiperparametros reportados son Adam, tasa de aprendizaje 1e-5, tamano de lote 1, longitud maxima de secuencia 1.024, gradient checkpointing y semilla 20261207. El checkpoint seleccionado es la actualizacion 2.000, elegida por la perdida de validacion completa de 2022; la edicion 2023 no se uso para seleccion.

Los datos se dividieron por edicion del examen: 5.553 ejemplos de entrenamiento (ediciones 2015-2019 y 2021), 902 de validacion (2022) y 1.054 de test reservado (2023). Los ejemplos se derivaron de analisis agregados y no se redistribuyen los microdatos del ENADE. No se reporta el numero total de tokens de entrenamiento ni el uso de RLHF o DPO; el entrenamiento es de tipo supervisado sobre plantillas. La innovacion principal no es arquitectonica sino metodologica: la separacion estricta entre el pipeline estadistico (que calcula) y el modelo (que explica), junto con una evaluacion por edicion del examen para evitar fuga de informacion.

## Capacidades

- Generacion de texto en portugues de Brasil orientada a la explicacion de resultados agregados por curso y edicion de examen.
- Reproduccion de hechos numericos estructurados (valores, denominadores, intervalos de confianza) con alta fidelidad en el formato evaluado.
- Citacion de la fuente de evidencia esperada en la practicamente totalidad de las salidas evaluadas (1.052 de 1.054).
- Verificacion de direccion de diferencias (mejora o empeoramiento) y de recuentos de bloques tematicos del cuestionario.
- Manejo explicito de incertidumbre en las explicaciones generadas.
- No soporta tool calling ni function calling segun la informacion disponible.
- No se documentan capacidades de agente, razonamiento multi-paso general, vision ni audio.
- Capacidad multilingue limitada al portugues; no se declaran otros idiomas.

## Casos de uso

- Interpretacion de informes ENADE por curso: el modelo recibe el perfil agregado de una edicion de curso (ano, dimensiones del cuestionario, fuente de evidencia, denominador y incertidumbre) y produce una explicacion en lenguaje natural para coordinadores academicos, apoyandose en su entrenamiento sobre plantillas de resultados agregados.
- Apoyo a comisiones de evaluacion interna: permite transformar tablas estadisticas en narrativas comprensibles para comites no tecnicos, manteniendo la trazabilidad de la fuente citada en cada afirmacion.
- Generacion de borradores de informes institucionales: a partir de resultados ya calculados por software deterministico, el modelo redacta secciones descriptivas que luego se revisan y validan manualmente antes de su publicacion.
- Formacion de equipos de calidad educativa: sirve como herramienta didactica para explicar que significan las dimensiones del cuestionario ENADE y como se relacionan con los resultados agregados, sin sustituir el analisis estadistico.
- Prototipado de asistentes conversacionales en portugues para oficinas de planificacion academica, con la advertencia de que no existe una base de conocimiento institucional ni un sistema de recuperacion implementado ni evaluado.
- Auditoria de consistencia de explicaciones: dado un conjunto de resultados agregados, el modelo puede generar explicaciones que un revisor humano compara con los valores originales para detectar discrepancias de direccion o de recuento, aprovechando su alta tasa de acierto en esas comprobaciones dentro del formato evaluado.

## Benchmarks y rendimiento

Evaluacion sobre 1.054 prompts derivados de plantillas para la edicion 2023 (test reservado):

| Metrica | AcadMap (paso 2.000) | Qwen3-1.7B base |
|---|---|---|
| Reproduccion de hechos numericos esperados | 99,95% (IC bootstrap 95%: 99,85-100,00%) | 77,3% |
| Fuente esperada incluida en la salida | 99,81% (1.052/1.054) | 0% (0/1.054) |
| Afirmaciones decimales no respaldadas | 0 | 431/1.054 |
| Verificacion de direccion correcta | 99,81% (531/532) | no disponible |
| Recuentos de bloques correctos | 98,68% (75/76) | no disponible |

Auditoria de la conversion GGUF F16 sobre 160 prompts emparejados: recall de hechos numericos del 99,47% (IC bootstrap por cluster de institucion 98,50-100,00%), fuentes esperadas en 158/160 salidas y los mismos errores de direccion y recuento de bloques. Esta prueba mide fidelidad de conversion, no es una evaluacion completa independiente. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en F16/BF16: aproximadamente 3,5 GB solo para pesos, mas overhead de activaciones y cache KV; en la practica, entre 4 y 6 GB para secuencias de hasta 1.024 tokens.
- VRAM estimada en cuantizacion de 8 bits: alrededor de 2 GB de pesos; en 4 bits, alrededor de 1,2 GB (estas cuantizaciones no se documentan en la model card y requeririan conversion propia).
- GPU recomendadas: cualquier GPU consumer con 8 GB o mas (RTX 3060, RTX 4060, RTX 4070, RTX 4090) es suficiente; en entorno profesional, A100 o H100 no son necesarias por el tamano del modelo.
- Cabe en GPU consumer: si, practicamente en cualquier tarjeta moderna con 8 GB o mas, e incluso en Apple Silicon mediante MLX, que es el entorno usado en el entrenamiento.
- Opciones de despliegue: transformers (libreria declarada), text-generation-inference (tag endpoints_compatible), llama.cpp u Ollama mediante la conversion GGUF F16 auditada; vLLM es compatible con la arquitectura Qwen3 aunque no se documenta explicitamente.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Enfoque |
|---|---|---|---|---|---|
| AcadMap-PTBR-Qwen3-1.7B | 1,7B | 1.024 tokens (entrenamiento) | pt | Apache-2.0 | Explicacion de resultados ENADE |
| Qwen3-1.7B (base) | 1,7B | no disponible en la informacion proporcionada | multilingue | Apache-2.0 | Proposito general |
| Modelos especializados en portugues de tamano similar | no disponible | no disponible | pt | no disponible | no disponible |

La comparacion mas directa y documentada es con el propio Qwen3-1.7B base, sobre el que el modelo mejora de forma sustancial en la tarea especifica (99,95% frente a 77,3% en reproduccion de hechos numericos y 99,81% frente a 0% en citacion de fuente). No se dispone de datos de benchmarks estandar que permitan comparar con otros modelos de 1-2B en tareas generales.

## Limitaciones y advertencias

- Es un modelo de investigacion, no un sistema de decision listo para instituciones; toda explicacion generada debe revisarse.
- Los valores exactos, direcciones, recuentos, denominadores, intervalos de confianza y citas deben generarse o comprobarse con software deterministico.
- No debe usarse para evaluar estudiantes individuales, determinar elegibilidad de servicios, clasificar personas ni afirmar que una intervencion mejorara las notas.
- La evaluacion usa plantillas similares a las de entrenamiento; mide fidelidad de evidencia en un formato concreto, no razonamiento general ni prompts escritos por usuarios.
- Errores residuales documentados: una interpretacion invertida de una diferencia de ablacion (posible confusion en el orden de la resta) y un recuento de 68 items del cuestionario donde la referencia contaba ocho bloques tematicos; las causas no estan verificadas.
- No se implemento ni evaluo ninguna base de conocimiento institucional ni sistema de recuperacion; el modelo no conoce politicas ni servicios reales de ninguna institucion.
- El contexto de entrenamiento es de solo 1.024 tokens, lo que limita conversaciones o documentos largos.
- Solo soporta portugues; no se declaran capacidades multilingues.
- Los resultados reportados corresponden exclusivamente al checkpoint del paso 2.000; no deben atribuirse a checkpoints anteriores ni a otras variantes cuantizadas.
- No se redistribuyen los microdatos del ENADE ni los ejemplos de entrenamiento.
- Riesgo de alucinacion en cualquier dominio fuera del formato evaluado; los sesgos conocidos no se documentan en la informacion disponible.
- La licencia Apache-2.0 permite uso comercial, pero la ausencia de evaluacion prospectiva desaconseja su uso en produccion sin validacion adicional.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/cayofel/acadmap-qwen3-1.7b-lora
- Modelo base Qwen3-1.7B: https://huggingface.co/Qwen/Qwen3-1.7B
- Licencia del modelo base: https://huggingface.co/Qwen/Qwen3-1.7B/blob/main/LICENSE
- Contacto del autor: cflo@cin.ufpe.br
- Paper y repositorio de codigo: no disponibles (el autor indica que se enlazaran tras su publicacion)
