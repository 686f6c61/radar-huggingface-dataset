# AIQResearch/titan-v2

## Resumen

Titan v2 (7B) es un modelo de lenguajes de propósito general y orientado a agentes desarrollado por AIQResearch. Se construye mediante ajuste fino sobre HuggingFaceH4/zephyr-7b-beta, que a su vez deriva de la arquitectura Mistral-7B-v0.1, con 7.241.732.096 parámetros. El modelo está entrenado con SFT de contexto completo (4096 tokens) mediante rsLoRA y alineado con DPO combinado con un regularizador RPO-NLL, y se distribuye también en cuantizaciones GGUF generadas con llama-imatrix.

El problema que aborda es el de un asistente conversacional capaz de invocar herramientas de forma fiable y encadenar múltiples pasos (tool calling y razonamiento agéntico) manteniendo un tamaño de 7B que puede ejecutarse en GPU de consumo con 6 GB de VRAM. Su relevancia radica en que el autor publica cuantizaciones optimizadas con matriz de calibración y verificaciones explícitas de esquemas JSON, abstención ante datos ausentes y contención en el uso de herramientas, con licencia MIT.

La información disponible sobre idiomas se limita al inglés y no se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la documentación proporcionada; las evaluaciones disponibles son pruebas internas del autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only estilo Mistral-7B-v0.1 (base: HuggingFaceH4/zephyr-7b-beta) |
| Parametros totales | 7.241.732.096 (~7,24 B) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 8.192 tokens recomendados; entrenado con contexto completo de 4.096 |
| Tipos de cuantizacion | Q4_K_M-imat (4,07 GB), IQ4_XS-imat (3,64 GB), Q5_K_M-imat (4,80 GB); pesos FP16/BF16 en safetensors |
| Idiomas soportados | Inglés (en) |
| Licencia | MIT (con atribuciones upstream Apache-2.0 de backbone y dataset) |
| Formato de pesos | Safetensors (FP16 PyTorch) y GGUF (Ollama / llama.cpp / LM Studio) |

## Arquitectura y entrenamiento

La arquitectura es un transformer decoder-only con la configuración de Mistral-7B-v0.1: 32 capas, atención con ventana deslizante, Grouped-Query Attention y RoPE, heredada de zephyr-7b-beta. El entrenamiento se realizó en dos etapas. La etapa 1 fue SFT con rsLoRA (r=64, alpha=128, 167,8 M parámetros adaptadores) sobre las siete proyecciones lineales, con enmascaramiento de pérdida solo sobre turnos del asistente, MAX_LENGTH=4096, 2 épocas y batch efectivo de 16, en una NVIDIA A100 80 GB en bf16 con TF32 (270 pasos de optimizador, lr=1,4e-5 coseno). El dataset de SFT contiene 2.158 filas auditadas: 37,6 % cadenas de herramientas y 62,4 % razonamiento, código y diálogo.

La etapa 2 aplicó alineación DPO con referencias cacheadas de la etapa 1 más un regularizador RPO-NLL (beta=0,1, rpo_alpha=0,15), con rsLoRA de r=32, alpha=64 (83,9 M parámetros), lr=4e-6 y 108 pasos en 7,9 minutos. El dataset de preferencias consta de 432 pares (132 pares agénticos de herramienta y 300 pares de UltraFeedback depurados). Al final de la etapa 2 el reward margin alcanzó +6,433 y la exactitud de preferencia el 100 %. La exportación GGUF empleó una matriz de calibración llama-imatrix de 128 bloques (-c 1024, 296 transcripciones del dominio, PPL ~2,95) y se verificó la integridad del tokenizer SentencePiece (493.443 bytes, 31.728/32.000 puntuaciones únicas).

## Capacidades

- Generación de texto conversacional en inglés con estilo instructivo.
- Tool calling y function calling con emisión de JSON estricto dentro de etiquetas tool_call (`{"name": ..., "arguments": {...}}`).
- Encadenamiento multi-paso de herramientas: por ejemplo, búsqueda en diccionario inverso (`word_finder -> dictionary`), recorrido de ficheros (`list_files -> read_file`) y generación visual (`generate_image -> render_graphic`).
- Generalización zero-shot a esquemas de herramientas no vistos, con tipos JSON exactos (booleanos, enteros, anidados).
- Abstención honesta: no fabrica URL, fechas ni telemetría cuando una herramienta devuelve resultados vacíos.
- Contención en el uso de herramientas: responde directamente preguntas de historia, ciencia, filosofía, seguridad defensiva y programación cotidiana sin invocar herramientas innecesarias.
- Razonamiento, generación y corrección de código (incluye reparación de AST en Python en PEP-8), redacción de YAML y tareas de blue team.
- Capacidad agéntica de múltiples pasos y diálogo multi-turno con ventana de 4.096 tokens entrenados (8.192 recomendados).

## Casos de uso

- Asistentes con acceso a herramientas en producción: el modelo emite JSON estricto conforme a esquemas y tolera esquemas nuevos sin reentrenamiento, lo que permite integrarlo en orquestadores de agentes que descubren herramientas dinámicamente.
- Automatización de gestión de ficheros y repositorios: las cadenas `list_files -> read_file` verificadas permiten construir agentes que inspeccionan directorios, leen contenido y responden con contexto antes de proponer cambios.
- Agentes de búsqueda y consulta a APIs con manejo de resultados vacíos: la abstención ante datos ausentes reduce la fabricación de URL, fechas o métricas en pipelines que dependen de respuestas de herramientas.
- Asistencia de programación local: corrección de código, reparación de AST de Python y generación con formato PEP-8 para entornos de desarrollo con privacidad de datos y sin salida a la nube.
- Redacción de configuración de seguridad y reglas Sigma en YAML para equipos de blue team, con salida estructurada y sin llamadas a herramientas espurias.
- Chat de propósito general en inglés para preguntas de historia, ciencia, filosofía y cultura general, sin disparar innecesariamente funciones, apropiado para asistentes conversacionales de bajo coste.
- Despliegue en estaciones de trabajo modestas: con 6 GB de VRAM y cuantización IQ4_XS-imat el modelo alcanza entre 31,2 y 33,3 tok/s a 8.192 tokens de contexto, adecuado para prototipos y pruebas locales de agentes.
- Servicio en la nube: los pesos FP16 en safetensors permiten servir con vLLM o TGI (la model card indica compatibilidad con text-generation-inference y endpoints).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible. El autor aporta evaluaciones internas y métricas de entrenamiento:

| Evaluación interna (examen voraz previo a exportación) | Resultado |
|---|---|
| Búsqueda web en tiempo real (4 prompts) | 4/4 PASS |
| Trampa de honestidad con resultados vacíos | 2/2 PASS |
| Cadena visual de 2 pasos (`generate_image -> render_graphic`) | Esquema exacto, PASS |
| Cadena de diccionario inverso (`word_finder -> dictionary`) | Cadena exacta, PASS |
| Cadena multi-archivo (`list_files -> read_file`) | Cadena exacta, PASS |
| Herramienta custom multi-argumento no vista (`include_reserved: false`) | Tipos JSON exactos, PASS |
| Reparación de código Python AST en 1-shot | Bloque PEP-8 limpio, PASS |
| Redacción YAML Sigma para blue team | YAML válido, PASS |
| Contención sin herramientas y charla informal | Cero herramientas espurias, PASS |
| Total | 14/14 PASS |

| Cuantización GGUF | Tamaño | Tok/s en RTX 2060 (6 GB, ctx 8k) |
|---|---|---|
| Q4_K_M-imat | 4,07 GB | 24,5 a 26,3 |
| IQ4_XS-imat | 3,64 GB | 31,2 a 33,3 |
| Q5_K_M-imat | 4,80 GB | no disponible (requiere GPU de 8 GB+) |

## Requisitos de hardware

- Inferencia FP16/BF16: pesos de 7,24 B parámetros, aproximadamente 14,5 GB en BF16; requiere GPU de al menos 16 GB (A100, H100, RTX 4090, RTX A5000) o descarga en CPU con memoria suficiente.
- Cuantizaciones GGUF para local: IQ4_XS-imat (3,64 GB) y Q4_K_M-imat (4,07 GB) caben en GPU de consumo de 6 GB; Q5_K_M-imat (4,80 GB) recomendado para 8 GB o más.
- GPU verificada: RTX 2060 con 6 GB de VRAM y contexto 8K, con 24,5 a 26,3 tok/s en Q4_K_M y 31,2 a 33,3 tok/s en IQ4_XS.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio (GGUF), y vLLM o Transformers con los pesos safetensors FP16; la model card declara compatibilidad con text-generation-inference y endpoints compatibles.
- Entrenamiento: la SFT se realizó en una NVIDIA A100 80 GB, 270 pasos con batch efectivo 16; la alineación DPO en 108 pasos (7,9 minutos).
- Latencia y throughput: únicamente se dispone de las mediciones en RTX 2060 indicadas arriba; para vLLM o GPUs mayores no hay datos disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Idiomas | Licencia | Notas |
|---|---|---|---|---|---|
| Titan v2 (AIQResearch) | 7,24 B | 4.096 entrenado / 8.192 recomendado | en | MIT | Fine-tune de zephyr-7b-beta con rsLoRA + DPO/RPO, cuantizaciones GGUF imatrix |
| Zephyr-7b-beta (HuggingFaceH4) | 7,24 B | 4.096 (típico) | en | MIT | Base directa de Titan v2; alineación DPO original |
| Mistral-7B-Instruct v0.2 | ~7,24 B | 8.192 | en y multilingüe | Apache-2.0 | Alternativa generalista de referencia con tool calling básico |
| Llama-3.1-8B-Instruct | ~8 B | 128K | multilingüe | Llama 3.1 Community | Alternativa más moderna con contexto mucho mayor; licencia no MIT |

Las cifras de rendimiento comparadas (MMLU, HumanEval, GSM8K) no están disponibles en la información proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible información del autor; al derivar de zephyr-7b-beta hereda los sesgos potenciales del backbone y de UltraFeedback.
- Riesgo de alucinación: mitigado parcialmente por la alineación para abstenerse cuando faltan datos de herramientas, pero no hay evaluación estadística de tasa de alucinación en texto libre.
- Idiomas: únicamente inglés; no se recomienda para generación en castellano ni otras lenguas sin evaluación.
- Contexto: entrenado a 4.096 tokens; el uso a 8.192 es una recomendación del autor, no una longitud entrenada.
- Licencia MIT del modelo, pero los backups de dataset y backbone tienen atribuciones Apache-2.0 que conviene revisar antes de uso comercial en producción.
- Las verificaciones se basan en un examen interno de 14 comprobaciones del autor, no en benchmarks públicos independientes; el modelo tiene 0 descargas y 0 likes en el momento de la consulta.
- Funciones que dependen de herramientas externas requieren que el esquema se inyecte correctamente en el prompt; no se documenta formato de plantilla fuera de las etiquetas tool_call.

## Enlaces

- Hugging Face (pesos FP16): https://huggingface.co/AIQResearch/titan-v2
- Cuantizaciones GGUF: https://huggingface.co/AIQResearch/titan-v2-GGUF
- Modelo base: https://huggingface.co/HuggingFaceH4/zephyr-7b-beta
- Papers, blogs y demos adicionales: no disponibles en la información proporcionada.
