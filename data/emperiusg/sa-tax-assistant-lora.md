# EmperiusG/sa-tax-assistant-lora

## Resumen

SA Tax Assistant es un adaptador LoRA (QLoRA, r=16) entrenado sobre el modelo base Qwen/Qwen3.5-4B para responder preguntas sobre el impuesto sobre la renta de Sudafrica correspondiente al ejercicio fiscal 2026/27. Lo desarrolla el autor independiente EmperiusG y esta publicado en Hugging Face bajo licencia Apache 2.0. El adaptador no busca ser un modelo de conocimiento tributario autonomo, sino un componente de un sistema con herramientas: espera un protocolo de tool calling concreto (busqueda en un indice de documentacion oficial de SARS y Treasury, mas una calculadora fiscal) y un system prompt especifico definidos en el repositorio GitHub del proyecto.

El problema que aborda es el de la fiabilidad numerica y la trazabilidad en dominios regulados: el adaptador esta entrenado para buscar la fuente oficial, invocar la calculadora para cada cifra, citar la seccion normativa en la que se apoya, declarar incertidumbre cuando no esta seguro y rechazar peticiones improcedentes o fuera de alcance. Sobre un conjunto de test congelado de 338 preguntas, el sistema con el adaptador y herramientas alcanza un 78,4% de acierto global y un 85,6% de respuestas con todas las cifras clave correctas, frente al 52,7% y 70,8% del modelo base con las mismas herramientas.

Es relevante ahora por dos motivos: demuestra que un adaptador pequeno (repo de 0,1 GB) entrenado con QLoRA en GPUs T4 gratuitas de Kaggle puede mejorar de forma sustancial el comportamiento de un modelo de 4B en una tarea vertical concreta, y porque publica una evaluacion con conjunto de test aislado y limpieza de near-duplicates, algo poco habitual en adaptadores de nicho. El alcance declarado cubre personas fisicas, fondos de jubilacion y el regimen two-pot, inversiones, trusts, sociedades y pequenas empresas, IVA basico, asesoria corporativa (grupos, operaciones, transfronterizo, allowances), regimenes sectoriales (mineria, construccion, farmaceutica, servicios financieros) y capital privado y entidades sin animo de lucro.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (QLoRA, r=16) sobre transformer decoder-only Qwen/Qwen3.5-4B |
| Parametros totales | no disponible (adaptador LoRA; el modelo base es de 4B) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (heredada del modelo base Qwen3.5-4B) |
| Tipos de cuantizacion | QLoRA en entrenamiento (cuantizacion del base); formatos de inferencia no disponibles |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT; libreria peft) |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 16 entrenado con QLoRA sobre Qwen/Qwen3.5-4B, un transformer decoder-only de 4.000 millones de parametros. El entrenamiento se realizo sobre aproximadamente 1.700 conversaciones con uso de herramientas, compuestas por tres fuentes: conversaciones de calculo generadas a partir de plantillas (con las cifras producidas por la calculadora fiscal, no inventadas), respuestas redactadas por Gemini a partir de la base de conocimiento, y ejemplos de conducta (declinar peticiones improcedentes, expresar incertidumbre, citar secciones). El entrenamiento se ejecuto en las GPUs T4 gratuitas de Kaggle.

El proceso de construccion del dataset incluyo una precaucion metodologica destacable: ninguna pregunta del conjunto de test se uso en entrenamiento y se eliminaron los near-duplicates de las preguntas de test. El adaptador no incorpora innovaciones arquitectonicas propias; su valor esta en el condicionamiento del comportamiento (tool use obligatorio para cifras, citacion de fuentes, abstencion calibrada) y en la integracion con un harness externo de retrieval y calculadora. El autor declara que el modelo se construyo con asistencia de IA (Claude).

## Capacidades

- Generacion de texto y respuesta a preguntas sobre fiscalidad de la renta sudafricana (ejercicio 2026/27).
- Tool calling: invocacion de busqueda en un indice de documentacion oficial (SARS, Treasury) y de una calculadora fiscal para cada cifra.
- Citacion de la seccion normativa en la que se basa la respuesta.
- Declaracion explicita de incertidumbre y abstención cuando la informacion no es concluyente.
- Rechazo de peticiones improcedentes o fuera de alcance (conduct examples).
- Razonamiento multi-paso dentro del flujo de agente (buscar, calcular, citar, responder).
- Cobertura tematica amplia dentro del dominio: personas fisicas, jubilacion y two-pot, inversiones, trusts, sociedades, pequenas empresas, IVA basico, asesoria corporativa, regimenes sectoriales, capital privado y non-profits.
- Capacidades multilingues: solo ingles declarado; no se documenta soporte de otros idiomas.
- No se documentan capacidades de vision, audio ni modo thinking.

## Casos de uso

- Asistente de primera linea para consultas de renta de personas fisicas: el adaptador busca en la documentacion oficial y calcula tramos y deducciones con la calculadora, citando la seccion aplicable, lo que permite derivar al contribuyente a un asesor solo en los casos complejos.
- Soporte a profesionales de la fiscalidad en la preparacion de borradores: genera respuestas con cifras calculadas y referencias normativas que el asesor revisa, reduciendo el tiempo de busqueda en SARS y Treasury.
- Calculo de escenarios de jubilacion y two-pot: al apoyarse en una calculadora externa y no en aritmetica del propio modelo, es adecuado para comparar aportaciones, retiradas y tratamiento fiscal de fondos de pension.
- Consultas de IVA basico para pequenas empresas: responde con citas normativas y declina los casos que exceden el alcance declarado, lo que encaja en un flujo de triaje previo a la consultoria.
- Formacion y evaluacion interna: sirve como banco de pruebas de sistemas RAG con tool use en dominio regulado, ya que el proyecto publica metodologia, conjunto de test congelado y resultados comparativos base vs adaptador.
- Investigacion sobre calibracion y abstención: los ejemplos de conducta y la metrica de "todas las cifras clave correctas" permiten estudiar como un adaptador pequeno modifica la fiabilidad numerica de un modelo de 4B.
- Despliegue en infraestructura modesta: con un repo de 0,1 GB sobre un base de 4B, puede servirse en una unica GPU consumer junto con el indice de retrieval y la calculadora, lo que facilita prototipos y entornos de desarrollo.

## Benchmarks y rendimiento

Resultados sobre un conjunto de test congelado de 338 preguntas, segun la model card:

| Sistema | Acierto global | Todas las cifras clave correctas |
|---|---|---|
| Modelo base + retrieval + calculadora | 52,7% | 70,8% |
| Adaptador + retrieval + calculadora | 78,4% | 85,6% |
| Modelo base sin herramientas (solo preguntas de cifras) | no disponible | 19,0% |

Punto debil identificado por el autor: los briefs largos de asesor con multiples cuestiones (0 de 7 aciertos en ambas versiones). No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; al ser un adaptador sobre un base de 4B, la VRAM depende de la cuantizacion del base (el adaptador en si ocupa una fraccion de los 0,1 GB del repo).
- GPU recomendadas: el entrenamiento se hizo en T4 (16 GB) de Kaggle; para inferencia se puede usar el mismo perfil o GPUs superiores (A100, H100) si se sirve con vLLM o TGI.
- Cabe en GPU consumer: si, previsiblemente en tarjetas con 8-16 GB segun cuantizacion del base; no se publican cifras exactas.
- Opciones de despliegue: PEFT sobre el base con transformers; servidores tipo vLLM o TGI para el base con el adaptador; llama.cpp u Ollama requeririan conversion del adaptador a GGUF, no documentada.
- Latencia y throughput: no disponibles.
- Requisito funcional critico: el adaptador necesita el protocolo de herramientas y el system prompt de `harness/agent.py`, el indice de retrieval de `harness/retrieval.py` y la calculadora `taxcalc/y2027.py`; sin ellos el autor indica que no es fiable.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SA Tax Assistant (este adaptador) | LoRA sobre base de 4B | no disponible | Fiscalidad sudafricana con tool use | Apache 2.0 | Hugging Face, 35 descargas |
| Qwen/Qwen3.5-4B (base) | 4B | no disponible | Modelo generalista | no disponible en la informacion | Hugging Face |
| Alternativas de nicho fiscal | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de informacion sobre otros adaptadores o modelos comparables de fiscalidad sudafricana con los que establecer una comparacion cuantitativa.

## Limitaciones y advertencias

- Uso declarado exclusivamente para investigacion y educacion; no constituye asesoria fiscal.
- Sin las herramientas (retrieval y calculadora) y el system prompt del harness, el modelo no es fiable, segun el propio autor.
- Debilidad documentada en briefs largos de asesor con multiples cuestiones: 0 de 7 aciertos en el conjunto de test.
- Idioma limitado al ingles; no se documenta soporte de otros idiomas.
- Riesgo de alucinacion en cifras si se usa fuera del protocolo de calculadora; el 19,0% de acierto en cifras del base sin herramientas ilustra la magnitud del problema.
- Sesgos conocidos: no documentados en la informacion disponible.
- Limitaciones de contexto: no documentadas; dependen del modelo base.
- Vigencia temporal: el contenido esta acotado al ejercicio fiscal 2026/27; cambios normativos posteriores pueden invalidar las respuestas.
- Licencia Apache 2.0 permite uso comercial del adaptador, pero debe verificarse la licencia y condiciones del modelo base Qwen3.5-4B antes de un despliegue en produccion.
- El conjunto de evaluacion es propio (338 preguntas) y no un benchmark estandar, por lo que la comparacion con otros sistemas exige cautela.
- Entrenado con asistencia de IA (Claude) y sobre respuestas redactadas por Gemini, lo que puede introducir sesgos o errores heredados de esos modelos en el dataset.

## Enlaces

- Hugging Face: https://huggingface.co/EmperiusG/sa-tax-assistant-lora
- Repositorio GitHub del proyecto: https://github.com/sihlangu-mthembu/sa-tax-assistant
- Informe completo de resultados y metodologia: https://github.com/sihlangu-mthembu/sa-tax-assistant/blob/main/results/REPORT.md
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
