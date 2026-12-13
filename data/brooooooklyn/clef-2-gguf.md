# Brooooooklyn/Clef-2-GGUF

## Resumen

Clef-2-GGUF es la versión cuantizada en formato GGUF del modelo Cloudflare/clef-2, un modelo multimodal de tipo image-text-to-text construido sobre una base Qwen4-35B-A3B (arquitectura MoE con 35.000 millones de parámetros y aproximadamente 3.000 millones activos por token). La cuantización la ha realizado el usuario Brooooooklyn mediante recetas Unsloth Dynamic por tensor, sin imatrix externa, y está empaquetada específicamente para la aplicación mlx-node, incluyendo el proyector de visión en BF16, una cabeza de decisión conjunta (joint decision head) y el tokenizador tiktoken de Qwen4.

El modelo resuelve tareas de decisión multimodal: clasificación, enrutamiento de texto, puntuación de fraude en JSON y análisis de documentos con imágenes, combinando un tronco generativo con una cabeza de decisión que emite etiquetas, elecciones y puntuaciones. Su relevancia actual radica en que permite ejecutar un modelo multimodal de 35B-A3B en hardware de consumo (Apple Silicon con 32-64 GB de RAM unificada) manteniendo una paridad de calibración frente a BF16 de entre el 0,20 % y el 0,26 % en probabilidad máxima.

Se distribuye en dos variantes principales: UD-Q6_K (51,1 GB de descarga, recomendada para 64 GB o más de RAM) y UD-Q4_K_XL (36,8 GB, para 32 GB o más). Ambas incluyen el tronco principal en dos ficheros GGUF, el proyector de visión, la cabeza de decisión y los metadatos de configuración y tokenizador.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (base Qwen4-35B-A3B) con cabeza de decisión conjunta |
| Parametros totales | 55.518.065.792 (según safetensors del modelo base) |
| Parametros activos | Aproximadamente 3.000 millones (denominación 35B-A3B) |
| Longitud de contexto | No disponible (se ha validado con una entrada multimodal de 9.656 tokens) |
| Tipos de cuantizacion | UD-Q6_K y UD-Q4_K_XL (Unsloth Dynamic); proyector de visión en BF16 |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (tronco y proyector), safetensors (cabeza de decisión), tiktoken (tokenizador) |

## Arquitectura y entrenamiento

El modelo base Cloudflare/clef-2 se apoya en un tronco Qwen4-35B-A3B, una arquitectura Mixture-of-Experts con 35.000 millones de parámetros totales y unos 3.000 millones activos por token, lo que reduce el coste computacional por inferencia frente a un modelo denso del mismo tamaño. A este tronco se le añade una cabeza de decisión conjunta (joint decision head) con tres salidas: `noul`, `choice` y `score`, orientada a tareas de clasificación y puntuación estructurada. El componente multimodal lo aporta un codificador de visión y proyector Qwen3-VL (`clip` / `qwen3vl_merger`), empaquetado en BF16 con normas y sesgos en F32.

La cuantización de esta ficha no reentrena el modelo: aplica recetas Unsloth Dynamic por tensor sobre el modelo original. En UD-Q6_K los expertos usan Q5_K/Q6_K, las capas densas, de atención y de salida usan Q8_0, los embeddings Q6_K y las proyecciones indexer/PLE se mantienen en BF16. En UD-Q4_K_XL los expertos usan Q4_K/Q5_K/Q6_K, la salida Q6_K, los embeddings IQ4_NL y las proyecciones indexer/PLE en BF16. La tabla de embeddings por capa Engram se separa en un segundo fichero GGUF que se lee en streaming desde SSD. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni el uso de RLHF o DPO en el modelo base.

## Capacidades

- Generación de texto y razonamiento sobre el tronco Qwen4-35B-A3B.
- Procesamiento multimodal image-text-to-text mediante el proyector Qwen3-VL (`clip` / `qwen3vl_merger`).
- Clasificación y enrutamiento de texto (routing/sentiment) mediante la cabeza de decisión.
- Puntuación estructurada en JSON, validada con un caso de 8 preguntas de scoring de fraude.
- Procesamiento de documentos largos multimodales (validado con un informe de 9.656 tokens).
- Manejo de imágenes rotadas y con separación de canales (validado con PNGs red & rotated split).
- Integración con la aplicación mlx-node (sección System One → Decide) y descarga vía CLI con `hf download`.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible.

## Casos de uso

- Enrutamiento y clasificación de tickets de soporte: la cabeza de decisión asigna categoría y puntuación de confianza a cada consulta, permitiendo derivar automáticamente al equipo adecuado sin generar una respuesta completa.
- Detección de fraude en formularios JSON: el modelo puntúa respuestas estructuradas (validado con 8 preguntas de scoring) y devuelve una probabilidad de riesgo utilizable en un pipeline de decisión.
- Análisis de documentos escaneados con imágenes: gracias al proyector de visión y a la ventana validada de 9.656 tokens, puede procesar informes con tablas, gráficos y texto en una sola pasada.
- Moderación de contenido multimodal: clasificación de imágenes y texto combinados para etiquetar contenido sensible, aprovechando la cabeza de decisión para emitir etiquetas discretas.
- Asistente local en Apple Silicon: con UD-Q4_K_XL (36,8 GB) cabe en equipos de 32 GB o más de RAM unificada, lo que permite desplegar un asistente multimodal privado sin conexión a la nube.
- Extracción de datos de formularios e imágenes: combinación de OCR implícito (vía codificador de visión) y salida estructurada JSON para poblar bases de datos.
- Prototipado rápido en mlx-node: descarga e instalación directa desde la página Models de la aplicación, útil para evaluar el modelo sin montar infraestructura de servidor.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. La model card incluye una tabla de paridad de calibración frente a BF16 medida en Apple M5 Max con Metal 4:

| Variante | Tamano de descarga | Delta max. de probabilidad vs BF16 | Texto en caliente (427 tok) | Imagen en caliente (314 tok) |
|---|---|---|---|---|
| UD-Q6_K | 51,1 GB | ≤ 0,26 % | ~104 ms | ~90 ms |
| UD-Q4_K_XL | 36,8 GB | ≤ 0,20 % | ~110 ms | ~93 ms |

Las mediciones se realizaron sobre enrutamiento de texto/sentimiento, scoring de fraude en JSON de 8 preguntas, PNGs con separación de canales y rotados, y un informe multimodal de 9.656 tokens.

## Requisitos de hardware

- RAM/VRAM estimada: UD-Q6_K requiere 64 GB o más de RAM unificada; UD-Q4_K_XL requiere 32 GB o más. El tronco principal ocupa 28,26 GB + 21,76 GB (Q6_K) o 24,11 GB + 11,52 GB (Q4_K_XL).
- GPU recomendadas: Apple Silicon (medido en M5 Max con Metal 4). Para GPU dedicadas no se proporcionan datos de compatibilidad ni rendimiento.
- Cabe en GPU de consumo: no hay datos para RTX 4090 u otras GPU dedicadas; el diseño apunta a memoria unificada de Apple Silicon.
- Opciones de despliegue: aplicación mlx-node (vía System One → Decide) y descarga con `hf download`. No se documenta soporte para vLLM, llama.cpp, Ollama o TGI.
- Latencia: aproximadamente 90-110 ms en caliente para 314-427 tokens de entrada en M5 Max.
- Almacenamiento: el repo completo ocupa 86,8 GB; conviene reservar espacio para ambos ficheros GGUF y los sidecars.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Clef-2-GGUF (esta ficha) | 55,5B totales / ~3B activos | No disponible | Apache 2.0 | GGUF en Hugging Face |
| Cloudflare/clef-2 (base) | 55,5B totales / ~3B activos | No disponible | Apache 2.0 | Pesos originales en Hugging Face |
| unsloth/Qwen4-35B-A3B-GGUF | ~35B totales / ~3B activos | No disponible | No disponible | GGUF en Hugging Face |

No se dispone de datos de rendimiento comparativo entre estas variantes en la información proporcionada.

## Limitaciones y advertencias

- No se han publicado datos sobre sesgos del modelo base ni de la cuantización.
- Riesgo de alucinación inherente a los modelos generativos; la cabeza de decisión mitiga parcialmente el problema en tareas de clasificación, pero no en generación libre.
- La longitud de contexto no está documentada; la única referencia es una entrada validada de 9.656 tokens, que no debe interpretarse como límite máximo.
- Idiomas soportados no disponibles: no se puede garantizar un rendimiento adecuado en castellano sin evaluación previa.
- La licencia Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base Cloudflare/clef-2 y de los componentes Qwen4 subyacentes.
- El despliegue está orientado a mlx-node y Apple Silicon; no hay evidencia de funcionamiento en llama.cpp, vLLM u otros runners.
- El segundo fichero GGUF (tabla Engram) se lee en streaming desde SSD, por lo que el rendimiento depende de la velocidad del disco.
- La cuantización UD-Q4_K_XL reduce el tamaño un 28 % respecto a UD-Q6_K con una paridad de calibración ligeramente mejor en las pruebas, pero puede degradar tareas no evaluadas.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta: no hay validación comunitaria independiente.

## Enlaces

- Repositorio GGUF: https://huggingface.co/Brooooooklyn/Clef-2-GGUF
- Modelo base: https://huggingface.co/Cloudflare/clef-2
- Recetas de cuantización Unsloth: https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF
- Aplicación mlx-node: https://github.com/mlx-node/mlx-node
