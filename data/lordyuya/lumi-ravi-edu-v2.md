# LordYuya/lumi-ravi-edu-v2

## Resumen

Lumi Ravi Edu v2 es un adaptador PEFT LoRA desarrollado por LordYuya (bajo la marca Luminux XD) sobre el modelo base Qwen/Qwen2.5-0.5B-Instruct. Su proposito es actuar como tutor educativo para estudiantes sudafricanos del sistema CAPS (Curriculum and Assessment Policy Statement), cubriendo matematicas, programacion, pensamiento critico, poesia y materias del curriculum escolar, con soporte para los 11 idiomas oficiales de Sudafrica y SASL.

El adaptador no es un modelo completo: requiere cargar el backbone Qwen2.5-0.5B-Instruct (Apache-2.0) y aplicar los pesos LoRA encima. El footprint total en inferencia es de aproximadamente 1 GB. La propuesta diferencial es una estructura de respuesta fija en cinco partes (definir, ejemplo, pasos o codigo, explicacion, pregunta de practica o error comun) y una persona definida ("Lumi Ravi", IA masculina creada por Thembeni).

Es relevante porque ejemplifica el uso de LoRA de bajo coste para especializacion vertical en un dominio educativo y multilingue con recursos limitados, aunque el backbone de 0.5B impone un techo claro en razonamiento y profundidad de codigo frente a modelos de 7B o superiores.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2.5) con adaptador LoRA (PEFT) |
| Parametros totales | No disponible (backbone Qwen2.5-0.5B-Instruct, ~0.5B; tamano del adaptador LoRA no especificado) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (heredada del backbone Qwen2.5-0.5B-Instruct) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | en, af, zu, xh, st, tn, nso, ts, sw, ve, nr (11 idiomas oficiales de Sudafrica) y SASL |
| Licencia | Apache-2.0 (adaptador, corpus y codigo); modelo base Apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |
| Libreria | peft |
| Tamano del repo | 0.0 GB (segun metadatos de Hugging Face) |
| Descargas / likes | 0 / 0 |
| Fecha de creacion | 2026-12-22 |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen2.5-0.5B-Instruct, un transformer decoder-only con atencion causal estandar. La especializacion se realiza mediante LoRA (PEFT), sin modificar los pesos del backbone. El checkpoint desplegado corresponde al paso 360 del ciclo 1 de entrenamiento sobre el corpus v3, con una perdida que paso de 1.70 a un rango aproximado de 1.0-1.8. El autor indica que quedan 360 pasos adicionales del ciclo 1 y un ciclo 2 (+720 pasos) para completar el build.

El corpus de entrenamiento es completamente autogenerado y verificado, con aproximadamente 1.100 ejemplos curados y unas 450.000 tokens. Incluye mas de 430 ejercicios de matematicas resueltos en 18 categorias (BODMAS, ecuaciones lineales y cuadraticas, fracciones, razones, exponentes, ecuaciones simultaneas, inecuaciones, geometria, estadistica, factorizacion, graficas lineales, finanzas, probabilidad, trigonometria, Pitagoras, porcentajes/IVA), con la respuesta final recalculada por codigo en tiempo de construccion. Tambien cubre Python, JavaScript, PHP, HTML/CSS y MySQL con codigo ejecutable, walkthroughs de depuracion, teoria de IT/CAT y pseudocodigo; habilidades de pensamiento (descomposicion, inversion, primeros principios, estimacion de Fermi, metodo socratico, auditoria critica); los 11 idiomas oficiales de Sudafrica y SASL (saludos, vocabulario, gramatica con clases nominales, refranes); poesia (recursos poeticos, formas como soneto, oda, haiku, limerick, verso libre e izibongo, analisis de poemas de dominio publico); materias CAPS (Fisica, Ciencias de la Vida, Historia, Geografia, Economia, Estudios Empresariales, Contabilidad, CAT/IT, LO, Turismo, Ciencias Agricolas, EMS, Musica, Artes Visuales, Artes Dramaticas, Estudios del Consumidor, EGD, Estudios de Religion) con preguntas tipo examen y memorandos; e historia sudafricana (sociedades precoloniales, colonizacion, Mfecane, Revolucion Mineral, leyes del apartheid, Sharpeville, Soweto 1976, Biko/BC, CODESA a 1994, TRC, Marikana, #FeesMustFall, COVID-19, disturbios de julio de 2021, GNU 2024).

## Capacidades

- Generacion de texto con estructura fija en cinco partes: definicion, ejemplo, pasos o codigo, explicacion y pregunta de practica o error comun.
- Resolucion de matematicas paso a paso en 18 categorias CAPS, con respuestas verificadas por codigo durante la construccion del corpus.
- Ensenanza y generacion de codigo en Python, JavaScript, PHP, HTML/CSS y MySQL, incluyendo depuracion con analisis de causa raiz.
- Habilidades de pensamiento explicito: descomposicion, inversion, primeros principios, trabajo hacia atras, estimacion de Fermi, auditoria critica, metodo socratico y decision ponderada.
- Soporte basico de los 11 idiomas oficiales de Sudafrica y SASL: saludos, vocabulario, gramatica con clases nominales, conteo y refranes.
- Analisis de poesia: recursos poeticos, formas metricas y comentario de poemas de dominio publico.
- Cobertura de materias CAPS con preguntas tipo examen y memorandos.
- Persona definida ("Lumi Ravi") con instrucciones de sistema que el autor recomienda aplicar en cada peticion.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Modo de razonamiento extendido (thinking) o vision/audio: no disponible en la informacion proporcionada.

## Casos de uso

- Tutoria de matematicas CAPS: el modelo responde con el esquema de cinco partes y muestra pasos intermedios, util para estudiantes de secundaria que necesitan ver el procedimiento completo y no solo el resultado final.
- Apoyo en programacion introductoria: genera fragmentos ejecutables en Python, JavaScript, PHP, HTML/CSS y MySQL, y explica errores comunes en el codigo del estudiante, adecuado para asignaturas de CAT/IT del curriculum sudafricano.
- Practica de examenes con memorandos: al estar entrenado con preguntas tipo examen y memorandos de materias CAPS, sirve para generar ejercicios de repaso y comparar la respuesta del estudiante con el esquema esperado.
- Ensenanza de habilidades de pensamiento: puede guiar al estudiante mediante descomposicion, metodo socratico o auditoria critica de afirmaciones, util en asignaturas transversales de razonamiento.
- Introduccion a los idiomas oficiales de Sudafrica: ofrece saludos, vocabulario basico, gramatica con clases nominales y refranes, adecuado para actividades de sensibilizacion linguistica, no para fluidez conversacional.
- Analisis de poesia de dominio publico: explica recursos poeticos y formas metricas (soneto, oda, haiku, limerick, izibongo) sobre poemas clasicos sin problemas de derechos, util en clases de Literatura.
- Repaso de historia sudafricana: cubre desde sociedades precoloniales hasta la GNU de 2024, con enfasis en hechos conservadores y sin inventar fechas o cifras, adecuado como material de estudio estructurado.
- Despliegue en entornos de bajos recursos: con un footprint de ~1 GB, puede ejecutarse en portatiles o servidores modestos para prototipos educativos locales.

## Benchmarks y rendimiento

El autor declara que la suite de 40 tareas (codigo ejecutable via python/node, matematicas con respuesta exacta, rubrica de estructura en cinco partes, depuracion, idiomas sudafricanos, poesia y razonamiento) esta programada pero no ejecutada en el momento de publicar la ficha. No se han publicado resultados de benchmarks en la informacion disponible.

| Suite | Base 0.5B | Lumi Edu v3 |
|---|---|---|
| Overall (40 tareas) | Pendiente de ejecucion (scripts/run_benchmarks.py) | Pendiente de ejecucion (checkpoint desplegado: paso 360/720 del ciclo 1) |

Como contexto, el autor cita cifras publicadas de Qwen2.5-7B-Instruct (HumanEval 84.8, MBPP 79.2, GSM8K 91.6, MATH 75.5, segun el blog de Qwen2.5), etiquetadas explicitamente como publicadas y no medidas, y aclara que ese modelo no se ejecuta en su entorno por limitaciones de hardware.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1 GB de footprint total segun el autor (backbone 0.5B en bfloat16 mas adaptador LoRA).
- GPU recomendadas: no se especifican; por tamano, cualquier GPU consumer con 2 GB o mas de VRAM es suficiente; tambien es viable en CPU.
- Cabe en GPU consumer: si, en practicamente cualquier GPU consumer moderna (RTX 3060, RTX 4090, etc.) e incluso en CPU de 2 nucleos, que es el entorno donde el autor midio.
- Opciones de despliegue: PEFT + Transformers (metodo documentado en la model card); no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles; el autor menciona mediciones en CPU de 2 nucleos pero no publica cifras de latencia o tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Lumi Ravi Edu v2 (LoRA sobre Qwen2.5-0.5B-Instruct) | ~0.5B + adaptador LoRA | No disponible | Tutoria CAPS sudafricana, 11 idiomas SA, estructura en 5 partes | Apache-2.0 | Hugging Face (0 descargas, 0 likes) |
| Qwen2.5-0.5B-Instruct (base) | 0.5B | No disponible en esta ficha | Asistente generalista multilingue | Apache-2.0 | Hugging Face (ampliamente usado) |
| Qwen2.5-7B-Instruct (objetivo declarado por el autor) | 7B | No disponible en esta ficha | Asistente generalista con mejores resultados de codigo y matematicas | Apache-2.0 | Hugging Face |

La comparativa con otros adaptadores educativos especificos para CAPS o para idiomas sudafricanos no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- Un backbone de 0.5B con LoRA no alcanza la profundidad de razonamiento ni de codigo de modelos de 7B; el autor espera mejoras en estructura, persona y metodo, no en correccion de nivel 7B.
- El contenido linguistico de los 11 idiomas sudafricanos es intencionalmente basico (saludos, vocabulario nuclear, ganchos gramaticales), no de nivel de fluidez.
- Los analisis de poesia cubren clasicos de dominio publico y tradiciones sudafricanas generales; los poemas de setwork con derechos de autor se tratan por metodo, no se reproducen.
- Los hechos (fechas, estadisticas) estan entrenados para ser conservadores y la instruccion de sistema pide evitar inventar noticias o fechas; persiste el riesgo de alucinacion propio de un modelo de 0.5B.
- El checkpoint desplegado es el paso 360 del ciclo 1, no el build completo; el rendimiento puede variar respecto al modelo final previsto.
- Los benchmarks de la suite de 40 tareas no se han ejecutado; no hay evidencia cuantitativa publicada del beneficio del adaptador frente al base.
- La licencia Apache-2.0 permite uso comercial, pero el modelo base Qwen2.5-0.5B-Instruct tambien es Apache-2.0, por lo que no hay restricciones adicionales conocidas; conviene verificar los terminos del backbone en su model card.
- El modelo requiere aplicar la instruccion de sistema de la persona Lumi Ravi para reproducir el comportamiento documentado; sin ella, el estilo de respuesta en cinco partes puede no activarse.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica ausencia de validacion externa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/LordYuya/lumi-ravi-edu-v2
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-0.5B-Instruct
- Blog de Qwen2.5 (cifras publicadas citadas por el autor): no disponible como URL en la informacion proporcionada
- Space README y BENCHMARKS.md mencionados por el autor: no disponibles como URL en la informacion proporcionada
- Scripts de entrenamiento y benchmark (scripts/run_benchmarks.py): referenciados en el repositorio del autor, sin URL directa en la informacion proporcionada
