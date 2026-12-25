# ambitionmagician/drbrentallenjensen-woodwork

## Resumen

`drbrentallenjensen-woodwork` es un ajuste fino (LoRA fusionado y cuantizado a GGUF Q4_K_M) del modelo Qwen2.5-1.5B-Instruct, orientado a responder preguntas sobre carpintería y ebanistería históricas. Lo publica el usuario de Hugging Face `ambitionmagician`, que atribuye el trabajo a "Dr. Brent Allen Jensen — Radical Blueprinting Research" dentro de una línea denominada Deep Archives / Forgotten Crafts. El modelo se entrenó sobre 168.000 palabras extraídas de tres libros de carpintería de dominio público verificados, con 263 pasos de actualización (updates) y una partición de evaluación sin fuga garantizada por construcción (se retuvo el 15 % final de cada libro antes del entrenamiento).

El problema que aborda es de dominio estrecho: recuperar y exponer práctica de taller histórica (ensambles, selección de madera, herramientas manuales y método de taller) con respuestas más breves y directas que las de su modelo base. Su relevancia es acotada: es un ejemplo de especialización por ajuste fino de bajo coste sobre un modelo de 1.500 millones de parámetros, con evaluación propietaria ("sealed exam") de 50 preguntas y una mejora declarada de precisión de 0,176 a 0,271. La arquitectura subyacente es la de Qwen2.5-1.5B-Instruct, un transformer decoder-only denso (no MoE) con 1.543.714.304 parámetros totales en el repositorio cuantizado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Qwen2.5-1.5B-Instruct), ajuste fino LoRA fusionado |
| Parametros totales | 1.543.714.304 |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (el modelo base Qwen2.5-1.5B-Instruct declara 32.768 tokens, no confirmado para este derivado) |
| Tipos de cuantizacion | GGUF Q4_K_M (unica cuantizacion publicada en la informacion disponible) |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF |

Otros metadatos del Hub: pipeline `text-generation`, libreria `gguf`, etiquetas `conversational` y `endpoints_compatible`, tamano del repositorio 1,0 GB, 339 descargas y 0 likes en el momento de la consulta. Creado el 2026-12-01 y actualizado el 2026-12-24.

## Arquitectura y entrenamiento

El modelo parte de `Qwen/Qwen2.5-1.5B-Instruct` y aplica un ajuste fino LoRA sobre las proyecciones q/v con rango 8 y alpha 16, que posteriormente se fusiona en los pesos base y se cuantiza a GGUF Q4_K_M. El entrenamiento consistio en 263 actualizaciones sobre 168.000 palabras procedentes de tres libros de carpinteria de dominio publico verificados (la model card menciona "Project Gutenberg" y "public-domain" entre las etiquetas, pero no detalla los titulos concretos ni la composicion exacta del dataset). No se documenta uso de RLHF, DPO ni datos sinteticos.

La evaluacion se realizo sobre un conjunto sellado de 50 preguntas: se retuvo el 15 % final de cada libro fuente antes de iniciar el entrenamiento para evitar fuga de datos. La model card reporta una precision del modelo base de 0,176 frente a 0,271 del ajustado, y una victoria en 39 de 50 comparaciones cara a cara contra su propio modelo base, con mejora en todas las categorias evaluadas (la mas pronunciada en "cantidades", de 0,143 a 0,306). La longitud media de respuesta bajó de unos 690 caracteres a unos 106. No se describen innovaciones tecnicas adicionales como decodificacion especulativa o atencion lineal.

## Capacidades

- Generacion de texto conversacional (etiqueta `conversational` en el Hub), heredada del formato instruct de Qwen2.5-1.5B-Instruct.
- Respuesta sobre conocimiento de carpinteria historica: ensambles y uniones de epoca, uso de herramientas manuales, seleccion y comportamiento de la madera, practica de taller.
- Redaccion concisa: la model card reporta una reduccion de longitud media de respuesta de ~690 a ~106 caracteres frente al base.
- Capacidad multilingue limitada al ingles segun el metadato `language: en`; no se declara soporte de otros idiomas.
- Tool calling / function calling: no disponible en la informacion proporcionada.
- Capacidades de agente y razonamiento multi-paso: no disponibles en la informacion proporcionada.
- Modo "thinking" explicito: no disponible en la informacion proporcionada.
- Vision y audio: no disponibles (modelo de texto, pipeline `text-generation`).
- Compatibilidad con endpoints: etiqueta `endpoints_compatible` en el Hub.

## Casos de uso

- Asistente de consulta para aficionados a la carpinteria tradicional: responder dudas sobre ensambles de epoca e identificacion de juntas, aprovechando que el ajuste fino reduce la verbosidad y devuelve respuestas cortas y operativas (~106 caracteres de media).
- Recuperacion y digitalizacion de conocimiento de oficio: servir como interfaz conversacional sobre 168.000 palabras de literatura de carpinteria de dominio publico, útil en proyectos de archivo o divulgacion patrimonial.
- Material didactico para talleres de carpinteria historica: generar explicaciones breves sobre herramientas manuales y metodo de taller para fichas de curso, con la advertencia de que debe revisarse frente a fuentes modernas.
- Base para ampliar el corpus de una linea especializada: reutilizar el proceso (LoRA q/v r8 alpha 16 sobre 168.000 palabras con retencion del 15 % final para evaluacion) en otros dominios de oficio, dado que la libreria Deep Archives aplica la misma metodologia a chocolate, caramelos y recetas antiguas.
- Prototipado rapido en local y en CPU: al ser un GGUF Q4_K_M de ~1,5B parametros y 1,0 GB de repositorio, es adecuado para pruebas en portatil o entornos sin GPU mediante Ollama o llama.cpp.
- Demo/ejemplo de evaluacion "sellada" de ajustes finos: usar la particion de examenes con fuga nula como plantilla de validacion interna para modelos de nicho.
- Clasificacion o etiquetado asistido de preguntas de dominio: filtrar consultas entrantes de un foro o chat de carpinteria y derivar solo las pertinentes al modelo, si bien esta capacidad no esta validada en la informacion disponible.

## Benchmarks y rendimiento

Resultados declarados por el autor sobre un "sealed exam" de 50 preguntas retenidas (precision medida; no se indica la metrica exacta ni el juez):

| Metrica | Modelo base (Qwen2.5-1.5B-Instruct) | drbrentallenjensen-woodwork |
|---|---|---|
| Precision en el examen sellado (50 preguntas) | 0,176 | 0,271 |
| Categoria "cantidades" | 0,143 | 0,306 |
| Comparaciones cara a cara ganadas | — | 39 de 50 |
| Longitud media de respuesta (caracteres) | ~690 | ~106 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. No se indican el prompt de evaluacion, el criterio de correccion ni el detector de respuestas correctas, por lo que los numeros no son comparables con resultados publicados de terceros.

## Requisitos de hardware

- VRAM estimada: con GGUF Q4_K_M y 1,54 mil millones de parametros, el peso ocupa aproximadamente 1 GB; la inferencia real esta dominada por la tabla KV. No se proporciona contexto configurado por el autor, de modo que la estimacion depende del valor que se aplique.
- Caben en GPU de consumo: si, con holgura en tarjetas de 8 GB o superiores (RTX 3060 8GB, RTX 4060, RTX 4090) y tambien en GPUs integradas o CPU mediante llama.cpp/Ollama, dado el bajo tamano. No se confirman cifras concretas en la informacion disponible.
- GPU profesionales: A100 o H100 no son necesarias; serian sobredimensionadas para este tamano, salvo en escenarios de alta concurrencia.
- Opciones de despliegue: Ollama (`ollama run ambitionmagician/drbrentallenjensen-woodwork`, segun la model card), llama.cpp y compatibilidad declarada con endpoints del Hub (`endpoints_compatible`). vLLM y TGI no se mencionan en la informacion disponible.
- Latencia y throughput: no disponibles. No se han publicado mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Rendimiento reportado | Disponibilidad |
|---|---|---|---|---|---|
| drbrentallenjensen-woodwork | 1,54B (denso) | No disponible | Apache-2.0 | 0,271 de precision en examen sellado propio (50 preguntas) | GGUF en Hub; 339 descargas |
| Qwen/Qwen2.5-1.5B-Instruct (base) | 1,54B (denso) | 32.768 tokens (segun el fabricante, no confirmado en esta ficha) | Apache-2.0 | 0,176 en el mismo examen sellado del autor | Pesos originales en Hub |
| drbrentallenjensen-chocolate | No disponible | No disponible | Apache-2.0 (presumible, misma linea) | No disponible | Mencionado en la model card como modelo hermano de la linea |
| drbrentallenjensen-candy | No disponible | No disponible | No disponible | No disponible | Mencionado como modelo hermano de la linea |
| drbrentallenjensen-old-recipes | No disponible | No disponible | No disponible | No disponible | Mencionado como modelo hermano de la linea |

Nota: los datos de los modelos hermanos solo se citan como existentes en la model card; no se ha accedido a sus fichas, por lo que sus especificaciones se marcan como no disponibles. La comparacion cuantitativa con modelos de terceros del mismo tamano (por ejemplo, Phi, Gemma o Llama de rango 1-2B) no resulta posible con los datos proporcionados.

## Limitaciones y advertencias

- Dominio muy acotado: entrenado sobre 168.000 palabras de tres libros historicos; fuera del ambito de carpinteria historica su calidad no esta evaluada mas alla de comparaciones contra su propio modelo base.
- Evaluacion propietaria: los resultados (0,176 -> 0,271) provienen de un examen de 50 preguntas definido por el autor, sin detalle de la metrica ni de los prompts; no son comparables con benchmarks publicos.
- Conocimiento de epoca: la propia model card advierte de que metodos, materiales y supuestos de epoca pueden no cumplir normas modernas de seguridad. No debe usarse como asesoramiento profesional actual.
- Riesgo de alucinacion: al ser un modelo de 1,5B parametros sin datos de evaluacion de fidelidad, puede producir detalles tecnicos o citas inexistentes; la model card recomienda verificar todo dato critico con fuentes primarias modernas.
- Idioma: solo ingles (`language: en`); no hay cobertura declarada de castellano ni de otros idiomas.
- Contexto: no se especifica la longitud de contexto efectiva del modelo ajustado; no debe asumirse la del base sin comprobacion.
- Licencia: Apache-2.0 permite uso comercial, pero la propia model card se desmarca de la idoneidad del contenido como asesoramiento; el texto de dominio publico proviene de libros historicos y las atribuciones personales ("Dr. Brent Allen Jensen", "Radical Blueprinting Research") no son verificables con los datos disponibles.
- Cuantizacion unica: solo se ofrece Q4_K_M, lo que introduce perdida de precision; no hay variantes de mayor calidad (Q8, FP16) en la informacion disponible.
- Repositorios con 0 likes y etiquetado poco convencional (`region:us`, etiquetas de nombre personal): conviene validar la procedencia y reproducibilidad antes de integrarlo en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/ambitionmagician/drbrentallenjensen-woodwork
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct
- Modelos hermanos citados en la model card (sin URL especifica en la informacion proporcionada): `drbrentallenjensen-chocolate`, `drbrentallenjensen-candy`, `drbrentallenjensen-old-recipes`
- No se han encontrado papers, blogs, repositorios adicionales ni demos más allá de los enlaces anteriores en la informacion disponible.
