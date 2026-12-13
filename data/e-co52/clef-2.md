# E-co52/clef-2

## Resumen

Clef-2 es un modelo de decisión multimodal desarrollado por E-co52 (con referencias a Cloudflare y SystemOne en sus etiquetas). A diferencia de los modelos generativos convencionales, Clef-2 no produce texto libre: recibe un estado (texto, JSON, imágenes o vídeo) junto con un esquema de preguntas tipadas y devuelve, en un único forward pass, probabilidades sobre las opciones permitidas para cada pregunta. Esto elimina la necesidad de parsear la salida y reduce la latencia en pipelines de decisión estructurada.

El modelo se construye sobre el backbone Qwen/Qwen4-35B-A3B en BF16, incluyendo su codificador visual, y añade una cabeza transformer conjunta ("joint schema head") que lee los estados ocultos finales del backbone y puntúa simultáneamente las opciones de todas las preguntas del esquema. Con 56.823.261.843 parámetros totales (arquitectura MoE, aunque el número de parámetros activos no está disponible en la información proporcionada) y un tamaño de repositorio de 113,9 GB, está pensado para despliegues en GPU de centro de datos.

Su relevancia actual radica en que aborda un problema recurrente en producción: convertir modelos grandes en clasificadores/decisiones fiables y tipadas (choice, score, noul) sin generación libre ni post-procesado frágil. La licencia Apache-2.0 facilita su adopción comercial.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (backbone Qwen4-35B-A3B, MoE) con cabeza transformer conjunta de esquema |
| Parámetros totales | 56.823.261.843 |
| Parámetros activos | no disponible |
| Longitud de contexto | 16.384 tokens por defecto (parámetro `max_length` configurable en `encode_record`) |
| Tipos de cuantización | no disponible (pesos publicados en BF16) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (backbone + `joint_head.safetensors`), tokenizer tiktoken, código Python personalizado |

## Arquitectura y entrenamiento

Clef-2 combina un backbone Qwen4-35B-A3B (arquitectura MoE con codificador visual, en BF16) con una cabeza transformer adicional denominada "joint schema head". Esta cabeza lee los estados ocultos finales del backbone y puntúa conjuntamente las opciones de todas las preguntas del esquema, produciendo un logit por opción permitida; aplicando softmax por pregunta se obtienen probabilidades. El modelo soporta tres tipos de pregunta: `choice` (selección entre opciones con criterios), `score` (puntuación ordinal sobre una leyenda ordenada) y `noul` (probabilidad de verdadero/falso). La codificación de registros, el batching y la carga del modelo se realizan mediante el módulo `joint_schema_model.py`, que también expone la interfaz `systemone` compatible con la API Jev/SystemOne (`POST /v1/systemone`).

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, ni si se emplearon técnicas de RLHF/DPO. La model card únicamente indica que los resultados de replay mostrados "no son una medición de la calidad multimodal", por lo que no se puede inferir el proceso de entrenamiento a partir de ellos. Como innovación destacable, el enfoque de decisión en un solo forward pass con esquema tipado evita la generación autoregresiva y el parsing de salida, lo que simplifica el despliegue en producción.

## Capacidades

- Decisión multimodal tipada: acepta texto, JSON, imágenes (PIL) y vídeo (arrays de frames) como estado de entrada.
- Salida estructurada: devuelve probabilidades por opción para preguntas de tipo `choice`, `score` y `noul`, sin generación de texto libre.
- Procesamiento conjunto de múltiples preguntas en un solo forward pass mediante la cabeza de esquema compartida.
- Mezcla de registros textuales y visuales en el mismo batch.
- Interfaz `systemone` compatible con la API Jev/SystemOne, con respuestas que incluyen opción seleccionada, confianza y probabilidades.
- Soporte de tool calling / function calling: no disponible como capacidad generativa; el benchmark BFCL sugiere evaluación en tareas de decisión de llamadas a funciones, pero el modelo no genera llamadas libres.
- Capacidades multilingües: no disponible.
- Modo thinking, audio: no disponible.

## Casos de uso

- Enrutamiento de tickets de soporte: dado el texto de una incidencia, el modelo devuelve en un forward pass la probabilidad de cada departamento (`choice`) y la urgencia (`score`), eliminando el parsing de salidas generativas y reduciendo la latencia en el pipeline de triaje.
- Clasificación de documentos financieros: con un JSON de factura como estado, responde a preguntas como "¿está vencida?" (`noul`) o "¿supera 1000 USD?" (`noul`), integrable en flujos de cuentas por pagar.
- Moderación y etiquetado de contenido: esquemas `choice` con criterios explícitos permiten obtener distribuciones de probabilidad sobre categorías, útiles para umbrales de revisión humana.
- Verificación de documentos con imagen: pasar una imagen de recibo o contrato y preguntar si un campo es legible o si una cláusula está presente, aprovechando el codificador visual de Qwen4.
- Enrutamiento de modelos (model routing): el benchmark RouterBench sugiere su uso para decidir qué modelo o ruta atender una consulta, devolviendo una puntuación de calidad esperada.
- Análisis de vídeo para decisiones binarias: pasar frames de vídeo y preguntar si ocurre un evento concreto (`noul`), útil en inspección o monitorización.
- Extracción de decisiones en contratos (ContractNLI): determinar si una hipótesis se deduce de un contrato mediante preguntas tipadas, con probabilidades calibradas para revisión.

## Benchmarks y rendimiento

Resultados de la benchmark interna pública Decision Index (según la model card):

| Benchmark | Clef-2 | Clef | Baseten Bison 1 | LiquidAI D1.3 Ultra |
|---|---|---|---|---|
| BFCL (case exact accuracy) | 99,4 | 98,5 | 98,1 | 97,6 |
| ToolRet (nDCG@10) | 65,3 | 69,1 | 72,9 | 69,3 |
| API-Bank (accuracy) | 94,9 | 91,9 | 89,2 | 87,8 |
| BANKING77 (macro-F1) | 96,0 | 94,1 | 92,4 | 92,1 |
| CLINC150+OOS (macro-F1) | 99,0 | 97,4 | 97,5 | 94,4 |
| RouterBench (selected quality) | 80,0 | 79,7 | 79,8 | 79,5 |
| Home appliance simulator (case exact accuracy) | 87,5 | 80,7 | 100,0 | 84,1 |
| SGD/SGD-X (macro-F1) | 44,7 | 43,8 | 73,4 | 73,0 |
| ContractNLI (macro-F1) | 84,5 | 81,4 | 86,2 | 84,7 |

No se han publicado resultados de MMLU, HumanEval o GSM8K en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: los pesos en BF16 suman aproximadamente 113,7 GB (56,8 mil millones de parámetros × 2 bytes), por lo que se requiere al menos ~114 GB de VRAM para cargar el modelo completo en BF16, más overhead de activaciones y del codificador visual.
- GPU recomendadas: configuraciones multi-GPU de centro de datos (A100 80 GB ×2, H100 80 GB ×2, o superiores). Una única GPU de 80 GB no es suficiente para BF16 completo.
- GPU de consumo: no cabe en RTX 4090 (24 GB) ni en GPUs consumer de gama alta en BF16; no se dispone de información sobre cuantizaciones GGUF/INT4 que permitan reducir el footprint.
- Opciones de despliegue: carga nativa vía `load_release_model` (PyTorch, con opción `offload_ngram_to_cpu=True`), interfaz `systemone` para la API Jev/SystemOne. Soporte SGLang indicado como "coming soon". No se menciona soporte de vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Clef-2 | 56,8 B (MoE) | 16.384 tokens | Decisión multimodal tipada | Apache-2.0 | Hugging Face |
| Clef | no disponible | no disponible | Decisión tipada (predecesor) | no disponible | Hugging Face (Cloudflare/clef) |
| Baseten Bison 1 | no disponible | no disponible | Decisión estructurada | no disponible | no disponible |
| LiquidAI D1.3 Ultra | no disponible | no disponible | Decisión estructurada | no disponible | no disponible |

La comparativa se limita a los modelos presentes en el Decision Index de la model card; no se dispone de especificaciones técnicas detalladas de las alternativas para comparar parámetros, contexto o licencia.

## Limitaciones y advertencias

- No es un modelo generativo: no produce texto libre, por lo que no sirve para tareas de generación, resumen o diálogo abierto.
- Los resultados de replay de la model card no miden la calidad multimodal; no deben interpretarse como evidencia de rendimiento en visión o vídeo.
- Rendimiento desigual en benchmarks: ToolRet (65,3) y SGD/SGD-X (44,7) quedan por debajo de Baseten Bison 1 y LiquidAI D1.3 Ultra, lo que sugiere debilidad en retrieval de herramientas y en diálogo de dominio.
- Idiomas soportados no declarados: riesgo de comportamiento inconsistente fuera del inglés.
- Riesgo de alucinación: aunque la salida es probabilística y tipada, las probabilidades pueden estar mal calibradas y no reflejan necesariamente corrección factual.
- Sesgos: no se documentan sesgos conocidos en la información disponible.
- Licencia Apache-2.0 permite uso comercial, pero el modelo depende del backbone Qwen4-35B-A3B; conviene verificar la licencia de dicho backbone por separado.
- Requiere código personalizado (`joint_schema_model.py`) y confianza en el repositorio (`trust_remote_code`), lo que añade superficie de riesgo en producción.
- El tamaño (113,9 GB) y la ausencia de cuantizaciones publicadas limitan el despliegue a infraestructura de centro de datos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/E-co52/clef-2
- Backbone Qwen4-35B-A3B: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Clef (predecesor): https://huggingface.co/Cloudflare/clef
- Decision Index (Space): https://huggingface.co/spaces/multimodalart/jev-decision-index
