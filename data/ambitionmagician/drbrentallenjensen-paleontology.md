# ambitionmagician/drbrentallenjensen-paleontology

## Resumen

`ambitionmagician/drbrentallenjensen-paleontology` es un modelo especializado en paleontología, publicado por el investigador independiente Dr. Brent Allen Jensen (Radical Blueprinting Research) bajo el paraguas de su colección de "especialistas offline". Se construye afinando el modelo base `HuggingFaceTB/SmolLM3-3B` con un adaptador específico del dominio de paleontología, fusionándolo y distribuyéndolo como un GGUF cuantizado en Q4_K_M de aproximadamente 1,9 GB.

El objetivo declarado es ofrecer un asistente de estudio y referencia sobre identificación de fósiles, organismos extintos y contextos de tiempo geológico profundo, capaz de ejecutarse de forma totalmente offline en un puesto de trabajo convencional (incluso en portátiles modestos o en campo, sin conexión a internet ni registro). Su relevancia actual radica en su formato ligero (GGUF + Ollama), su licencia permisiva Apache-2.0 y su enfoque de dominio, aunque el propio autor lo describe explícitamente como un "modelo de demostración" pequeño.

No es un modelo de propósito general: hereda la arquitectura y el entrenamiento de SmolLM3-3B y añade un ajuste especializado con un único testimonio de mejora medido por el autor (delta de +0,6974 de F1 medio por conjunto de tokens sobre el modelo base en un examen de paleontología de su propia evaluación). No hay datos publicados de contexto, arquitectura interna del adaptador ni composición del dataset de ajuste.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible en la información proporcionada (modelo base `HuggingFaceTB/SmolLM3-3B`; tipo de adaptador no especificado) |
| Parametros totales | 3.075.098.624 (~3,08 mil millones) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible en la información proporcionada |
| Tipos de cuantizacion | GGUF Q4_K_M (única cuantización publicada en el repo; otras no disponibles) |
| Idiomas soportados | Inglés (`en`) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (librería `gguf`), ~1,9 GB en Q4_K_M |
| Pipeline | text-generation |
| Etiqueta conversacional | Sí (`conversational`) |
| Base model | `HuggingFaceTB/SmolLM3-3B` |
| Descargas / likes | 433 descargas, 0 likes |
| Fechas | Creado 19-12-2026; actualizado 30-12-2026 |

## Arquitectura y entrenamiento

El modelo es un derivado de `HuggingFaceTB/SmolLM3-3B` con un adaptador especializado en paleontología fusionado en los pesos base y posteriormente cuantizado a GGUF Q4_K_M. La model card no detalla si el adaptador es un LoRA, un adaptador de tipo QLoRA o un ajuste completo, ni describe la arquitectura interna del adaptador. La arquitectura subyacente corresponde, por tanto, a la del modelo base referenciado; el autor no aporta datos propios de arquitectura (número de capas, dimensión oculta, tipo de atención o mecanismo de normalización).

Tampoco se documentan el número de tokens de entrenamiento, la composición del dataset de ajuste, el uso de técnicas de alineación (RLHF, DPO, RLAIF) ni los hiperparámetros. El único dato cuantitativo de entrenamiento es la métrica de evaluación propia: un delta de +0,6974 en F1 medio por conjunto de tokens sobre el modelo base en un examen de paleontología que el autor describe como de "ejercicios templados en distribución", es decir, de tipo drill y no de evaluación en campo real.

## Capacidades

- Generación de texto conversacional en inglés sobre temas de paleontología: identificación de fósiles, organismos extintos, evolución y extinciones.
- Explicaciones simplificadas de conceptos, comparación entre dos opciones y resolución de ejemplos trabajados guiados (según la model card).
- Funcionalidad de cuestionario o repaso tipo examen: elaboración de preguntas y ayuda para estudiar antes de un examen.
- Redacción de preguntas para consultar a un experto real.
- Orientación logística divulgativa: planificación de visitas a museos o de lecciones relacionadas.
- Uso completamente offline: ejecución local sin conexión a internet y sin registro, pensada para trabajo de campo o entornos sin red.
- Tool calling / function calling: no disponible (no se menciona en la información).
- Razonamiento multi-agente o cadenas multi-paso: no disponible como capacidad declarada.
- Visión, audio o multimodalidad: no disponible.
- Modo de razonamiento explícito (etiquetas think): no disponible como capacidad declarada.

## Casos de uso

- **Estudio y repaso de paleontología en local**: el modelo puede generar preguntas tipo examen y explicar conceptos sencillos de organismos extintos y contexto geológico, lo cual encaja porque su ajuste es específico del dominio y funciona sin conexión.
- **Apoyo en identificación preliminar de fósiles durante trabajo de campo**: al ejecutarse offline con Ollama, un investigador o aficionado puede consultar descripciones breves de restos o fósiles sin internet, aunque solo como orientación preliminar.
- **Preparación de materiales docentes divulgativos**: profesores o divulgadores pueden pedir explicaciones simplificadas, comparaciones entre especies o ejemplos guiados para clases de ciencias naturales o paleontología básica.
- **Planificación divulgativa de visitas museísticas**: el modelo puede proponer preguntas y guías temáticas para una visita a un museo de historia natural, aprovechando su enfoque de "estudio y referencia".
- **Generación de preguntas para expertos reales**: útil cuando el usuario quiere estructurar dudas concretas antes de contactar con un paleontólogo profesional.
- **Asistentes personales de estudio offline en portátil o dispositivo de campo**: al caber en ~1,9 GB (Q4_K_M), puede integrarse en un flujo local sin nubes ni APIs externas, útil en escenarios con restricciones de conectividad o privacidad.
- **Filtrado o enriquecimiento de consultas educativas en una aplicación**: un desarrollador puede usar la API compatible con endpoints (tag `endpoints_compatible`) para envolver respuestas sobre paleontología en una app de aprendizaje, con la advertencia de verificar siempre contenidos.
- **Base para experimentos de ajuste adicional**: al ser un modelo de 3B con licencia Apache-2.0, sirve como punto de partida de bajo coste para dominios relacionados (geología, arqueología) mediante nuevos adaptadores.

## Benchmarks y rendimiento

El único dato aportado en la información disponible es la métrica propia del autor, que no es un benchmark público:

| Evaluación | Métrica | Resultado |
|---|---|---|
| Examen de paleontología de "ejercicios templados en distribución" (validación propia) | F1 medio por conjunto de tokens | Delta +0,6974 respecto al modelo base `HuggingFaceTB/SmolLM3-3B` (no se publica el valor absoluto) |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, HellaSwag, etc.) en la información disponible. El autor no presenta comparativas con otros modelos, y la evaluación descrita se limita a "drills en distribución", sin datos de generalización fuera de dominio.

## Requisitos de hardware

- **VRAM estimada para inferencia**: ~1,9 GB (tamaño del GGUF Q4_K_M); la VRAM real en ejecución depende del runner y del contexto elegido (no disponible el valor exacto).
- **GPU recomendadas**: no se enumeran en la información. Por tamaño y cuantización, cabe con comodidad en GPU de consumo (por ejemplo, tarjetas de 4–8 GB) y en ejecución CPU con llama.cpp, aunque no hay cifras oficiales del autor.
- **GPU de datacenter**: no se indica ninguna; el modelo está orientado explícitamente a "cualquier estación de trabajo estándar" y ejecución offline.
- **Opciones de despliegue**: Ollama (`ollama run ambitionmagician/drbrentallenjensen-paleontology`), cualquier runner compatible con llama.cpp, y la propia biblioteca `gguf`; también se indica la etiqueta `endpoints_compatible`.
- **Latencia y throughput estimados**: no disponibles en la información.
- **Requisito de red**: no requiere conexión tras la descarga, según la model card.

## Comparativa con modelos similares

No hay datos publicados de rendimiento con los que comparar de forma rigurosa, pero sí puede situarse frente a alternativas de tamaño y formato comparables:

| Modelo | Parámetros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| `ambitionmagician/drbrentallenjensen-paleontology` | ~3,08 B | no disponible | Apache-2.0 | GGUF (Q4_K_M) | Especialista en paleontología derivado de SmolLM3-3B |
| `HuggingFaceTB/SmolLM3-3B` | ~3,08 B | no disponible en la información | Apache-2.0 (modelo base) | safetensors / GGUF según disponibilidad del repo | Modelo base de propósito general, sin ajuste de dominio |
| Otros GGUF de 3B de dominio (no identificados en la información) | ~3 B | no disponible | variable | GGUF | "No disponible" como comparable concreto |

La comparativa relevante aquí es contra su propio modelo base: el autor reporta una mejora de +0,6974 de F1 medio en su examen de paleontología, pero no publica datos absolutos ni del base ni del ajustado, por lo que no es posible cuantificar la ventaja real frente al base sin esas cifras. Frente a modelos de propósito general de tamaño similar, la ventaja esperada es únicamente en el dominio de paleontología, a costa de perder generalidad. No hay enlaces a benchmarks ni a modelos comparables en la model card.

## Limitaciones y advertencias

- **Naturaleza de demo**: el propio autor lo califica como "small demo model" y advierte que "puede ser fluido y estar equivocado"; no es un sustituto de juicio profesional, normativa vigente o procedimientos de campo.
- **Riesgo de alucinación alto**: en modelos de 3B con ajuste de dominio, los detalles factuales (especies, fechas, estratigrafía, hallazgos) pueden ser incorrectos; el autor recomienda verificar cualquier dato importante contra fuentes primarias.
- **Métrica de evaluación débil**: la mejora reportada procede de un "drill" templado en distribución, no de una evaluación independiente ni de datos de campo; no es garantía de rendimiento en uso real.
- **Idioma**: solo inglés (`en`); no hay soporte declarado de castellano ni de otros idiomas.
- **Contexto**: no disponible; no hay información sobre cuántos tokens de contexto admite la versión GGUF, lo cual limita la planificación de integraciones.
- **Sesgos**: no se documentan sesgos conocidos, pero un modelo base entrenado mayoritariamente en inglés y ajustado en un dominio específico puede reproducir sesgos de sus datos de entrenamiento.
- **Licencia**: Apache-2.0 permite uso comercial, pero el modelo base y el adaptador condicionan trazabilidad; el autor no documenta si el adaptador tiene términos adicionales más allá de la model card declarada.
- **Sin soporte de tool calling ni agentes**: no hay evidencias de capacidades de function calling, lo que limita su uso en pipelines automatizados.
- **Caveats de producción**: no se han publicado datos de latencia, throughput, memoria real ni configuraciones recomendadas de sampling; para producción conviene una evaluación propia en el dominio concreto antes de desplegar.
- **Contenido externo en la model card**: la model card incluye enlaces a un "Pro kit" de pago y direcciones de donación; no afectan al modelo, pero deben tenerse en cuenta al evaluar la fuente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ambitionmagician/drbrentallenjensen-paleontology
- Demo en Ollama: https://ollama.com/ambitionmagician/drbrentallenjensen-paleontology
- Pro kit del autor (Gumroad): https://drbrentallenjensen.gumroad.com/l/mpzpzu
- Modelo base: `HuggingFaceTB/SmolLM3-3B` (no se proporciona URL directa en la información)
- Papers, blogs o repos adicionales: no disponibles en la información proporcionada.
