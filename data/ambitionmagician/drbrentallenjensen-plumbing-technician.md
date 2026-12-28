# ambitionmagician/drbrentallenjensen-plumbing-technician

## Resumen

`ambitionmagician/drbrentallenjensen-plumbing-technician` es un modelo de lenguaje especializado en fontanería y sistemas de tuberías, publicado por el autor independiente ambitionmagician (Dr. Brent Allen Jensen, Radical Blueprinting Research). Se construye a partir de HuggingFaceTB/SmolLM3-3B, sobre el que se ha fusionado un adaptador especializado y posteriormente se ha cuantizado a GGUF Q4_K_M. El resultado es un modelo de 3.075.098.624 parámetros (aproximadamente 3,1 mil millones) orientado a generación de texto conversacional en inglés.

El modelo resuelve consultas en lenguaje natural sobre sistemas de suministro y drenaje, accesorios, válvulas, calentadores de agua, presión, caudal, ventilación, conceptos de dimensionamiento, resolución de problemas y seguridad. Su propuesta de valor es la ejecución completamente offline en hardware convencional, sin dependencia de la nube ni de cuentas de usuario, lo que permite consultarlo en campo o en entornos sin conectividad.

Es relevante como ejemplo de especialización vertical de un modelo base pequeño mediante adaptadores y cuantización, y porque el autor publica una "receta" de evaluación (una prueba sellada de 160 preguntas) con métricas antes y después del ajuste. La licencia es Apache-2.0. El propio autor advierte de que se trata de una demo pequeña y de que la mejora medida refleja aprendizaje de plantillas y ejercicios sintéticos, no dominio real de la materia.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base: HuggingFaceTB/SmolLM3-3B; adaptador especializado fusionado) |
| Parámetros totales | 3.075.098.624 |
| Parámetros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | GGUF Q4_K_M |
| Idiomas soportados | inglés (en) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (tamaño del repo: 1,9 GB) |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna del modelo base más allá de su identificador (HuggingFaceTB/SmolLM3-3B). El proceso declarado consiste en tomar ese modelo base, fusionar un adaptador especializado de fontanería y cuantizar el resultado a GGUF Q4_K_M. No se especifican el número de tokens de entrenamiento, la composición del dataset, ni si hubo RLHF o DPO.

El autor publica una evaluación propia: sobre un examen sellado de 160 preguntas de fontanería, el F1 (mean token-set F1) pasa de 0,3363 en el modelo base a 0,9578 en el modelo ajustado, con un delta de +0,6215 (umbral exigido: delta >= +0,05). El propio autor matiza que los ejercicios son sintéticos y con plantillas, que 56 de las 160 preguntas selladas reaparecen literalmente en el entrenamiento (ciclo de conceptos) y que las plantillas de respuesta también se repiten; por tanto, el delta demuestra aprendizaje de plantillas y ejercicios, no dominio real de la materia.

## Capacidades

- Generación de texto conversacional en inglés sobre fontanería: suministro, drenaje, accesorios, válvulas, calentadores de agua, presión, caudal, ventilación y dimensionamiento.
- Explicación de conceptos de forma sencilla y comparación entre dos opciones técnicas.
- Resolución de problemas numéricos básicos de presión, caudal, porcentajes y tasas.
- Apoyo al estudio: recorrido de ejemplos resueltos y preguntas tipo examen.
- Ayuda a describir síntomas y a preparar preguntas para un fontanero con licencia.
- Ejecución offline en hardware convencional mediante GGUF y runners compatibles con llama.cpp.
- No se documentan capacidades de tool calling, function calling, agentes, razonamiento multi-paso, visión, audio ni modo de pensamiento.

## Casos de uso

- Asistencia en campo sin conectividad: el modelo se ejecuta localmente con Ollama o llama.cpp sobre un portátil, de modo que un técnico puede consultar dudas sobre válvulas, sifones o presión en una obra sin cobertura de red.
- Apoyo al estudio de fontanería: el modelo explica conceptos de suministro y drenaje, recorre ejemplos resueltos y plantea preguntas tipo examen, útil para preparar cursos o certificaciones.
- Cálculos formativos de presión y caudal: sirve para practicar problemas de porcentajes y tasas en un entorno de estudio, siempre con verificación posterior contra fuentes primarias.
- Preparación de consultas para un profesional: el usuario describe un síntoma (por ejemplo, un sifón que gorgotea) y el modelo ayuda a formular preguntas más precisas para un fontanero con licencia.
- Base para especializaciones verticales: desarrolladores que quieran replicar el enfoque pueden partir de un modelo de 3B, fusionar un adaptador de dominio y cuantizar a GGUF Q4_K_M para despliegue en 1,9 GB.
- Demostración de evaluación de dominio: el autor publica una prueba sellada con métricas F1 antes y después, útil como plantilla metodológica para medir el efecto de un adaptador especializado.

## Benchmarks y rendimiento

| Evaluación | Modelo base | Modelo ajustado | Delta |
|---|---|---|---|
| Examen sellado de fontanería (160 preguntas), mean token-set F1 | 0,3363 | 0,9578 | +0,6215 |

No se han publicado resultados de benchmarks generales (MMLU, HumanEval, GSM8K u otros) en la información disponible. El autor advierte que la métrica anterior refleja aprendizaje de plantillas y ejercicios sintéticos, con 56 de 160 preguntas reapareciendo literalmente en el entrenamiento.

## Requisitos de hardware

- VRAM estimada para inferencia: el archivo GGUF Q4_K_M ocupa aproximadamente 1,9 GB, por lo que la inferencia cabe en GPUs de consumo con 4 GB o más de VRAM; también puede ejecutarse en CPU.
- GPU recomendadas: no se especifican; por tamaño, cualquier GPU de consumo reciente (por ejemplo, RTX 3060, RTX 4060 o superiores) es suficiente, y modelos de gama alta como A100 o H100 no son necesarios.
- Cabe en GPU de consumo: sí, con cuantización Q4_K_M.
- Opciones de despliegue: Ollama (`ollama run ambitionmagician/drbrentallenjensen-plumbing-technician`) y cualquier runner compatible con llama.cpp; el autor indica compatibilidad con endpoints.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| ambitionmagician/drbrentallenjensen-plumbing-technician | 3.075.098.624 | no disponible | apache-2.0 | Hugging Face y Ollama (GGUF Q4_K_M) |
| HuggingFaceTB/SmolLM3-3B (modelo base) | no disponible en la información | no disponible | no disponible | Hugging Face |
| Alternativas especializadas de fontanería de tamaño comparable | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos suficientes para comparar rendimiento con alternativas de la misma categoría.

## Limitaciones y advertencias

- El autor declara explícitamente que es un modelo demo pequeño y que "puede ser fluido y estar equivocado"; recomienda verificar cualquier dato crítico contra fuentes primarias.
- Es una ayuda de estudio, no instrucción de fontanería con licencia: deben seguirse el código adoptado, la autoridad competente (AHJ), las licencias, las instrucciones del fabricante y las normas de seguridad.
- La métrica de mejora (F1 de 0,3363 a 0,9578) procede de un examen sintético con plantillas, y 56 de 160 preguntas reaparecen literalmente en el entrenamiento; el delta mide aprendizaje de plantillas, no dominio real.
- Riesgo de alucinación en detalles técnicos, cifras y procedimientos; no hay datos publicados sobre sesgos específicos.
- Idioma limitado al inglés; no se documenta soporte multilingüe.
- Longitud de contexto no disponible, lo que impide evaluar su idoneidad para conversaciones largas.
- Licencia Apache-2.0: permite uso comercial, pero el propio autor restringe el uso a ayuda de estudio y no a instrucción profesional con licencia.
- No se documentan capacidades de tool calling, agentes ni razonamiento multi-paso, por lo que no es adecuado para pipelines automatizados que requieran esas funciones.

## Enlaces

- Hugging Face: https://huggingface.co/ambitionmagician/drbrentallenjensen-plumbing-technician
- Ollama: https://ollama.com/ambitionmagician/drbrentallenjensen-plumbing-technician
- Kits Pro del autor: https://drbrentallenjensen.gumroad.com
- Modelo base: HuggingFaceTB/SmolLM3-3B (referenciado en la model card; sin URL explícita en la información disponible)
