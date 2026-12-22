# L3Digital/Inkling-2-Mini-heretic-NVFP4-Basalt

## Resumen

Inkling-2-Mini-heretic-NVFP4-Basalt es un empaquetado en formato Basalt (NVFP4/MXFP8) del modelo Inkling 2 Mini en su variante "heretic" creada por yanauto, un edit no censurado (abliterated) del modelo original de Thinking Machines Lab. Se trata de un modelo de mezcla de expertos (MoE) de 26,4 mil millones de parámetros totales con 3,4 mil millones activos, capaz de procesar texto e imágenes (pipeline image-text-to-text) con una ventana de contexto nativa de 1.048.576 tokens.

El pack ha sido convertido y validado por L3Digital mediante Basalt 0.10.0 sin calibración, manteniendo las cuantizaciones originales de los expertos enrutados (NVFP4 en capas 0-19 y MXFP8 en capas 20-23) y aplicando Q8_0 únicamente a las proyecciones BF16. El archivo único de 19,6 GB incluye pesos, codificador visual y el drafter DSpark para decodificación especulativa, y requiere una GPU NVIDIA Blackwell para su ejecución.

Su relevancia radica en ofrecer un modelo de contexto extremadamente largo (1M tokens) con capacidades multimodales y de razonamiento, en una edición sin rechazos (0 de 100 respuestas juzgadas como negativas frente a 76 del original), manteniendo una fidelidad casi perfecta respecto a los pesos editados (KLD medio de 0,0032 y 97,65% de coincidencia top-1).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE), 24 capas con las 12 centrales ejecutadas tres veces |
| Parametros totales | 26,4 B |
| Parametros activos | 3,4 B |
| Longitud de contexto | 1.048.576 tokens nativos |
| Tipos de cuantizacion | NVFP4 (expertos capas 0-19), MXFP8 (expertos capas 20-23), Q8_0 (proyecciones BF16), BF16 y FP32 (resto) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | Basalt (archivo único .basalt de 19,6 GB) |

## Arquitectura y entrenamiento

El modelo base Inkling 2 Mini de Thinking Machines Lab es un transformer de mezcla de expertos con 26,4 B de parámetros totales y 3,4 B activos por token, estructurado en 24 capas donde las 12 centrales se ejecutan tres veces (esquema de bucle). El pack conserva las cuantizaciones originales del checkpoint: expertos enrutados en NVFP4 para las capas 0-19 y MXFP8 para las 20-23, con el resto en BF16 o FP32. Incluye además un codificador visual y un drafter DSpark para decodificación especulativa activada por defecto.

La edición "heretic" de yanauto aplica Heretic 2.1.0 sobre las proyecciones de salida de atención en BF16 (21 de 24 modificadas) para eliminar los rechazos del modelo, dejando el resto sin cambios. La conversión a Basalt 0.10.0 se realizó sin calibración y con configuración por defecto; la única pérdida de precisión añadida es Q8_0 sobre las proyecciones BF16, mientras que los expertos mantienen códigos y escalas por bloque originales. No se dispone de información sobre el número de tokens de entrenamiento, composición del dataset ni si hubo RLHF o DPO.

## Capacidades

- Generación de texto y razonamiento con modo de pensamiento (etiquetas think); el pensamiento puede reducirse pero no desactivarse por completo.
- Procesamiento de imágenes: petición con imagen pequeña de color sólido respondida correctamente; no hay benchmark de visión publicado.
- Llamada a herramientas (tool calling): media de 84,7/100 en tool-eval-bench en tres ejecuciones (88,7 con temperatura 0,6 y reglas de seguridad en el prompt de sistema).
- Razonamiento multietapa y soporte para agentes.
- Contexto extremadamente largo de 1.048.576 tokens nativos.
- Decodificación especulativa mediante drafter DSpark activado por defecto.
- Capacidades multilingües: no disponible.
- Sin rechazos por contenido (edición abliterated): 0 de 100 respuestas juzgadas como negativas frente a 76 del modelo original.

## Casos de uso

- Análisis de documentos extensos: el modelo puede procesar hasta 1M tokens de contexto, lo que permite ingerir libros completos, expedientes legales o bases de código enteras en una sola petición sin fragmentación.
- Atención al cliente automatizada: gestiona conversaciones multi-turno con memoria de contexto muy amplia y sin rechazos ante consultas sensibles, lo que reduce las derivaciones a agentes humanos.
- Generación de código en producción: soporta tool calling (84,7/100 en tool-eval-bench) y puede integrarse en pipelines de CI/CD para revisión, generación y corrección de código con acceso a herramientas externas.
- Agentes autónomos multietapa: combina razonamiento con etiquetas think, llamada a herramientas y contexto largo para planificar y ejecutar tareas complejas con múltiples pasos intermedios.
- Análisis de imágenes en flujos de trabajo: el pipeline image-text-to-text permite describir, clasificar o extraer información de imágenes junto a texto en la misma petición.
- Investigación en seguridad de modelos: al ser una edición sin rechazos, sirve para estudiar comportamiento abliterated, sesgos y riesgos de contenido en investigación académica controlada.
- Evaluación de razonamiento matemático y científico: obtiene 83,8% en GPQA Diamond y 97,0% en los primeros 200 problemas de GSM8K, adecuado para tareas de razonamiento técnico.

## Benchmarks y rendimiento

| Benchmark | Resultado | Notas |
|---|---|---|
| GPQA Diamond | 83,8% (166 de 198) | Ejecución única |
| GSM8K (primeros 200 problemas) | 97,0% | Sin diferencia medible con el original |
| HumanEval | 98,8% | Sin diferencia medible con el original |
| tool-eval-bench | 84,7/100 (media de 3 ejecuciones) | 88,7 con temperatura 0,6 y reglas de seguridad |
| Rechazos (juez modelo) | 0 de 100 | El modelo original: 76 de 100 |
| Fidelidad KLD medio | 0,0032 | Coincidencia top-1 del 97,65% frente a los pesos editados |

## Requisitos de hardware

- VRAM estimada: 19.518 MiB tras la carga en RTX PRO 6000 Blackwell (96 GB); 40.838 MiB al final del test de velocidad con prompts de 133.120 tokens nominales.
- GPU recomendadas: NVIDIA Blackwell (RTX PRO 6000 Blackwell, B200, GB200); el formato NVFP4/MXFP8 requiere hardware Blackwell.
- No cabe en GPUs consumer convencionales (RTX 4090, 3090) por la cuantización NVFP4/MXFP8 y el requisito de arquitectura Blackwell.
- Despliegue: motor Basalt compilado con la familia `inkling2` (probado en 0.10.0); no se mencionan vLLM, llama.cpp ni Ollama para este pack.
- Latencia y throughput: no disponibles; el test de velocidad se realizó con prompts de hasta 133.120 tokens nominales (143.445 según el motor) solo para medir velocidad.
- RAM del host: no medida.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Inkling-2-Mini-heretic-NVFP4-Basalt | 26,4 B (3,4 B activos) | 1.048.576 | Apache 2.0 | Basalt NVFP4/MXFP8 | Edit abliterated, requiere Blackwell |
| jesdga/Inkling-2-Mini-Basalt (stock) | 26,4 B (3,4 B activos) | 1.048.576 | Apache 2.0 | Basalt | Pack oficial del modelo original sin editar |
| yanauto/Inkling-2-Mini-heretic-GGUF | 26,4 B (3,4 B activos) | 1.048.576 | Apache 2.0 | GGUF | Misma edición en formato GGUF |
| yanauto/Inkling-2-Mini-heretic-full | 26,4 B (3,4 B activos) | 1.048.576 | Apache 2.0 | no disponible | Variante con todos los expertos editados |

## Limitaciones y advertencias

- El modelo está editado para eliminar rechazos (abliterated), lo que implica ausencia de salvaguardas de contenido y riesgo de generar respuestas inapropiadas; no es adecuado para despliegues públicos sin filtros externos.
- Riesgo de alucinación inherente a modelos de lenguaje; no se han publicado evaluaciones específicas de factualidad.
- El rendimiento en tool calling (84,7/100) es inferior al del modelo original (91,0/100), por lo que puede requerir ajustes en prompts de sistema.
- El modo de pensamiento (etiquetas think) puede reducirse pero no desactivarse completamente, lo que añade latencia y consumo de tokens.
- Requiere GPU NVIDIA Blackwell y el motor Basalt; no es compatible con ecosistemas estándar como vLLM, llama.cpp u Ollama.
- La cuantización Q8_0 añadida sobre las proyecciones BF16 introduce una pérdida de precisión mínima (KLD 0,0032), aunque medible.
- Idiomas soportados no disponibles; no se garantiza cobertura multilingüe.
- La evaluación de visión es muy limitada (una única imagen de color sólido), sin benchmark publicado.
- Conversión independiente no avalada por Thinking Machines Lab, yanauto ni el autor de Basalt.
- El modelo tiene 0 descargas y 1 like en el momento de la consulta, sin validación comunitaria extensa.

## Enlaces

- Hugging Face: https://huggingface.co/L3Digital/Inkling-2-Mini-heretic-NVFP4-Basalt
- Modelo base: https://huggingface.co/yanauto/Inkling-2-Mini-heretic
- Versión GGUF: https://huggingface.co/yanauto/Inkling-2-Mini-heretic-GGUF
- Variante full: https://huggingface.co/yanauto/Inkling-2-Mini-heretic-full
- Pack stock: https://huggingface.co/jesdga/Inkling-2-Mini-Basalt
- Motor Basalt: https://github.com/jesdga95/basalt
- Documentación Basalt Inkling 2: https://github.com/jesdga95/basalt/blob/v0.10.0/docs/models/inkling2.md
- Colección de packs: https://huggingface.co/collections/L3Digital/l3digital-basalt-model-packs-6b26c418c84a04a63bc61e29
