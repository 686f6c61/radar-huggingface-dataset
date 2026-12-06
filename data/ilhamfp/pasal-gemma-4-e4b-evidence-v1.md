# ilhamfp/Pasal-Gemma-4-E4B-Evidence-v1

## Resumen

Pasal-Gemma-4-E4B-Evidence-v1 es un adaptador LoRA sobre el modelo base google/gemma-4-E4B-it, desarrollado por ilhamfp en el contexto de la competicion White Circle Halo. El adaptador esta especializado en una tarea concreta de lectura de evidencia juridica en indonesio: recibe una afirmacion (claim) y un conjunto de pasajes numerados extraidos de una sentencia, y devuelve un veredicto junto con el subconjunto minimo de identificadores de pasaje que lo sustentan. Los tres veredictos posibles son `didukung` (respaldado), `dibantah` (contradicho) y `tidak_cukup` (evidencia insuficiente).

El problema que aborda es la verificacion de afirmaciones contra texto judicial fuente, un paso clave en sistemas de asistencia legal que necesitan trazabilidad. El modelo no incluye recuperacion: opera exclusivamente sobre los extractos que se le suministran. Su relevancia reside en la mejora medida frente al modelo base en la tarea especifica, no en capacidades generales de razonamiento juridico.

Se distribuye como pesos de adaptador (no como modelo completo) bajo licencia Apache 2.0, con un unico idioma declarado (indonesio) y un tamano de repositorio de 0.0 GB, coherente con un adaptador LoRA de rango 16.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre transformer multimodal google/gemma-4-E4B-it |
| Parametros totales | no disponible (solo se distribuyen pesos de adaptador; rango 16, alpha 32) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (la model card solo documenta carga en bfloat16) |
| Idiomas soportados | indonesio (id) |
| Licencia | Apache 2.0 (modelo y codigo de competicion); el texto judicial oficial se rige por su regimen de origen |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre google/gemma-4-E4B-it, un modelo de la familia Gemma 4 cargado mediante `AutoModelForImageTextToText`, lo que indica una arquitectura base multimodal de entrada texto-imagen. El adaptador LoRA emplea rango 16 y alpha 32, y se entrena con la version 1.3.0 de Halo en una epoca de entrenamiento supervisado con enmascaramiento de completado (completion-only), 191 actualizaciones del optimizador, tasa de aprendizaje 0.00002, tamano de lote efectivo 8 y semilla 42. La generacion de referencia usa `enable_thinking=False`, temperatura 0.2, top_p 0.95, top_k 64 y hasta 512 tokens nuevos.

Los datos proceden de decisiones del Tribunal Supremo y del Tribunal Constitucional de Indonesia, suministradas por Pasal.id. El conjunto de entrenamiento contiene 1.522 ejemplos de 403 familias de casos antiguas. La evaluacion de investigacion congelada uso 110 familias de casos posteriores, con una pregunta completa y una de eliminacion de evidencia por caso. Las etiquetas fueron generadas por IA y revisadas contra extractos de PDF, sin calificacion juridica humana independiente. La reconstruccion exacta de los bytes de entrenamiento requiere acceso a los PDF judiciales originales para pasajes fuera de la cache de extractos incluida.

## Capacidades

- Lectura de evidencia juridica: dado un claim y pasajes numerados, emite un veredicto (`didukung`, `dibantah`, `tidak_cukup`) y el conjunto minimo de IDs de pasaje que lo sustentan.
- Abstención calibrada: el entrenamiento reduce las respuestas definitivas no respaldadas de 45/110 a 5/110 en la evaluacion congelada.
- Generacion de texto en indonesio orientada a la tarea legal.
- Soporte de plantilla de chat mediante `apply_chat_template` con control de modo thinking (desactivado en el ejemplo).
- Uso de herramientas (tool calling): capacidad heredada del modelo base, con degradacion medida tras el ajuste (de 20/20 a 17/20 en H100 y 18/20 en H200 en 20 solicitudes simuladas).
- Capacidades multimodales heredadas del modelo base (entrada texto-imagen), aunque la tarea objetivo es exclusivamente textual.
- No incluye recuperacion: solo evalua extractos suministrados.

## Casos de uso

- Verificacion de afirmaciones en asistencia legal: un sistema recibe una claim redactada por un usuario y los pasajes relevantes de una sentencia ya recuperados; el adaptador devuelve el veredicto y los IDs de pasaje que lo sustentan, permitiendo trazabilidad directa a la fuente.
- Auditoria de resumenes juridicos: comprobar si cada frase de un resumen generado esta respaldada, contradicha o carece de evidencia en el texto original, usando los pasajes numerados como unidad de cita.
- Control de calidad en pipelines de extraccion: validar que las citas extraidas por un recuperador previo efectivamente sustentan la conclusion propuesta, filtrando pares claim-pasaje antes de publicarlos.
- Generacion de explicaciones citables: producir respuestas con el conjunto minimo de pasajes necesarios, util en interfaces donde el usuario debe poder pulsar cada cita y ver el fragmento original.
- Evaluacion comparativa de recuperadores: fijar el adaptador como juez de evidencia y medir si distintas estrategias de recuperacion aportan pasajes que sustentan la claim.
- Investigacion en NLP juridico indonesio: usar el adaptador y el benchmark PasalBench-Evidence-ID como linea base reproducible para estudiar verificacion de evidencia en textos judiciales.
- Filtrado previo a revision humana: descartar automaticamente claims sin evidencia suficiente (`tidak_cukup`) para centrar el esfuerzo de revisores en los casos ambiguos.

## Benchmarks y rendimiento

Evaluacion de investigacion congelada sobre 110 familias de casos posteriores (220 preguntas: una completa y una de eliminacion de evidencia por caso):

| Metrica | Gemma base | Adaptador | Diferencia |
|---|---|---|---|
| Credito completo | 163/220 (74.1%) | 210/220 (95.5%) | +21.4 pp (IC bootstrap por caso 95%: 15.9 a 26.8) |
| Respuestas definitivas no respaldadas | 45/110 | 5/110 | -40 |
| Pares completamente correctos | 60/110 | 101/110 | +41 |

Pruebas de capacidades generales (20 items por categoria):

| Prueba | Base | Adaptador H100 | Adaptador H200 |
|---|---|---|---|
| Tool calling (JSON) | 20/20 | 17/20 | 18/20 |
| Seguimiento de instrucciones | 17/20 | 17/20 | no disponible |
| Matematicas | 14/20 | 14/20 | no disponible |
| Conocimiento | 18/20 | 17/20 | no disponible |

Una pregunta respondible recibio una abstitencion innecesaria tras el entrenamiento. Las llamadas de herramienta fallidas contenian la herramienta y argumentos correctos dentro de bloques Markdown, lo que rompia el formato JSON exigido. Una repeticion en H200 reprodujo las puntuaciones agregadas legales de H100.

## Requisitos de hardware

- El adaptador se carga junto al modelo base google/gemma-4-E4B-it en bfloat16; la VRAM depende del modelo base, no del adaptador (que ocupa un espacio minimo).
- El ejemplo oficial usa `device_map={"": 0}` con `attn_implementation="eager"`, es decir, una sola GPU.
- GPU utilizadas en la evaluacion: NVIDIA H100 y H200. No se documenta ejecucion en GPU de consumo.
- Entorno fijado: imagen `public.ecr.aws/whitecircle/halo@sha256:aaeab65bf047504335f83964f88e41575e0d7d4b7e3562392b68f297701425c5`.
- Opciones de despliegue: transformers + peft (ruta documentada). No se documentan vLLM, llama.cpp, Ollama ni TGI para este adaptador.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en la tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Pasal-Gemma-4-E4B-Evidence-v1 | adaptador LoRA sobre Gemma 4 E4B | no disponible | 210/220 (95.5%) en PasalBench-Evidence-ID | Apache 2.0 | Hugging Face |
| google/gemma-4-E4B-it (base) | no disponible | no disponible | 163/220 (74.1%) en la misma evaluacion | licencia Gemma 4 | Hugging Face |
| Alternativas especificas para verificacion de evidencia juridica en indonesio | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de informacion sobre otros adaptadores comparables en la misma tarea y poblacion.

## Limitaciones y advertencias

- El modelo no incluye recuperacion; solo evalua los extractos que se le proporcionan. No debe usarse como sistema autonomo de respuesta legal.
- Las etiquetas de entrenamiento fueron generadas por IA y revisadas contra extractos de PDF, sin calificacion juridica humana independiente; el benchmark mide esta tarea y poblacion especificas.
- La mayoria de los items respondibles requieren un solo pasaje y el solapamiento de redaccion es frecuente, lo que puede inflar el rendimiento aparente.
- Se observo una regresion en tool calling: las llamadas fallidas incluian la herramienta y argumentos correctos dentro de bloques Markdown, rompiendo el JSON exigido. Verificar el formato de salida en produccion.
- Ligera degradacion en conocimiento (18/20 a 17/20) y una abstitencion innecesaria en una pregunta respondible.
- Idioma limitado al indonesio; no se documenta soporte multilingue.
- Riesgo de alucinacion en veredictos fuera de la distribucion de entrenamiento; la evaluacion cubre 110 familias de casos posteriores, no un rango amplio de jurisdicciones.
- Restricciones de licencia: el adaptador y el codigo de competicion son Apache 2.0, pero el texto judicial oficial se rige por su regimen de origen y el modelo base por la licencia de Gemma 4.
- La reconstruccion exacta del entrenamiento requiere acceso a PDF judiciales originales; algunos servidores de tribunales restringen solicitudes automatizadas.
- Modelo con 0 descargas y 0 likes en el momento de la consulta; sin validacion independiente de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ilhamfp/Pasal-Gemma-4-E4B-Evidence-v1
- Dataset de benchmark: https://huggingface.co/datasets/ilhamfp/PasalBench-Evidence-ID
- Writeup y ejemplo (Space): https://huggingface.co/spaces/ilhamfp/PasalBench
- Modelo base: https://huggingface.co/google/gemma-4-E4B-it
- Licencia: https://huggingface.co/ilhamfp/Pasal-Gemma-4-E4B-Evidence-v1/blob/main/LICENSE
- Reconstruccion del entrenamiento: training/README.md (dentro del repositorio del modelo)
