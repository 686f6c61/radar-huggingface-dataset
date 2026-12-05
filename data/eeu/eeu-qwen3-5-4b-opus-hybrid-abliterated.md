# EEU/EEU-Qwen3.5-4B-Opus-Hybrid-Abliterated

## Resumen

EEU-Qwen3.5-4B-Opus-Hybrid-Abliterated es un modelo multimodal de tipo image-text-to-text publicado por EEU (Yeraldo's LLM Org) que combina dos modelos base mediante una técnica propia de fusión por particiones arquitectónicamente consciente: Qwen/Qwen3.5-4B, que actúa como ancla estructural y multimodal, y Jackrong/Qwen3.5-4B-Claude-4.6-Opus-Reasoning-Distilled-v2, que aporta capacidad de razonamiento destilado. El resultado conserva la torre visual de fusión temprana, la cabeza de predicción multi-token y el tokenizador oficial de Qwen3.5, e incorpora una ventana de contexto nativa de 262.144 tokens.

El modelo incorpora además una ablación de la dirección de rechazo en dos modos (pensamiento y respuesta directa), aplicada con proyección ortogonal y preservación de normas por columna, de modo que elimina las negativas a peticiones dañinas tanto en inglés como en chino sin degradar en exceso la distribución original (divergencia KL de 0,18746 en modo directo y 0,08399 en modo pensamiento frente a la base fusionada).

Es relevante para quienes necesitan un modelo de 4.660 millones de parámetros que quepa en hardware de consumo (Mac de 16 GB o GPU única de 8 GB o más) manteniendo capacidades multimodales, razonamiento con conmutador de pensamiento, salida JSON estricta y contexto muy largo. La licencia Apache 2.0 facilita su uso comercial, aunque la ablación introduce consideraciones de seguridad que conviene evaluar antes de desplegarlo.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer híbrido Qwen3_5ForConditionalGeneration: 32 capas, 8 bloques de [3 x Gated DeltaNet + 1 x Full GQA], torre visual de fusión temprana y cabeza de predicción multi-token (MTP) |
| Parámetros totales | 4.659.865.088 (4,66 mil millones) |
| Parámetros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | 262.144 tokens nativos |
| Tipos de cuantización | GGUF con imatrix y mmproj publicados en un repositorio aparte; el repositorio principal está en safetensors (bfloat16) |
| Idiomas soportados | inglés (en) y chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (transformers); GGUF en el repositorio de cuantizaciones |
| Vocabulario | 248.320 tokens |
| Capas de atención lineal | 24 capas Gated DeltaNet |
| Capas de atención completa | 8 capas Full GQA |
| Tensores totales | 738 |

## Arquitectura y entrenamiento

La arquitectura parte de Qwen3.5-4B, un transformer híbrido que intercala capas de atención lineal recurrente (Gated DeltaNet) con capas de atención completa (GQA) en una proporción de 3 a 1, lo que permite sostener un estado recurrente sobre contextos de 262.144 tokens con un coste de memoria contenido. Sobre esa base se añade una torre visual de fusión temprana (297 tensores) y una cabeza de predicción multi-token (15 tensores), ambas congeladas al 100 % durante la fusión.

El entrenamiento no es desde cero: el modelo se obtiene por fusión particionada de dos checkpoints alineados tensor a tensor (738 de 738). Las capas de atención lineal se mezclan con pesos conservadores (0,90/0,75/0,75/0,90 para el ancla) para proteger la dinámica del estado recurrente; las capas de atención completa se mezclan con pesos de 0,85/0,60/0,55/0,85 para preservar el formato JSON y el tool calling; y las capas MLP concentran la ganancia de razonamiento del donante en las capas medias y profundas (hasta un 0,70 de peso del donante). Los embeddings, la cabeza de salida y todas las normas quedan congelados al ancla.

Sobre el modelo fusionado se aplica una ablación de la dirección de rechazo en dos modos. Se identificó que la dirección de rechazo del disparador de pensamiento (capa 22) y la del modo directo (capa 14) son casi ortogonales (similitud coseno de 0,2139), por lo que una ablación de una sola dirección dejaba el rechazo en modo directo en el 91,67 %. La receta final usa un corpus contrastivo bilingüe de 128 indicaciones límite y 128 indicaciones inocuas, selecciona la dirección primaria en la capa 14 barriendo las capas 12 a 25 con el criterio rechazo + 0,25 x KL, ortogonaliza por Gram-Schmidt la dirección secundaria de la capa 22 y proyecta el residuo en las 32 capas de lenguaje sobre 64 tensores (mlp.down_proj, self_attn.o_proj y linear_attn.out_proj), con preservación de normas por columna. No se modifican la torre visual, la cabeza MTP, los embeddings, la cabeza de salida ni las normas.

## Capacidades

- Generación de texto y razonamiento multi-paso, con modo de pensamiento conmutable mediante el parámetro enable_thinking de la plantilla de chat.
- Comprensión de imágenes y vídeo mediante la torre visual de fusión temprana y las etiquetas de imagen y vídeo de la plantilla oficial.
- Salida de JSON estricto, preservada deliberadamente al congelar la atención superficial y final y las normas.
- Tool calling y function calling, reforzado por el mismo anclaje de las capas de atención completas.
- Contexto largo de 262.144 tokens, soportado por las capas de atención lineal recurrente.
- Capacidades multilingües limitadas a inglés y chino.
- Respuesta directa sin etiquetas de razonamiento cuando se desactiva el modo de pensamiento.
- Predicción multi-token (cabeza MTP) heredada del ancla, útil para decodificación especulativa.

## Casos de uso

- Asistencia técnica con documentación extensa: el modelo puede ingerir manuales o repositorios completos dentro de su ventana de 262.144 tokens y responder preguntas de seguimiento sin truncar el contexto, gracias a las capas Gated DeltaNet que mantienen el coste de memoria acotado.
- Extracción de datos estructurados: la congelación de las capas de atención superficial y final y de las normas durante la fusión preserva la salida JSON estricta, lo que permite usarlo como extractor de entidades o campos en pipelines de ingestión.
- Análisis de documentos con imágenes: al conservar intacta la torre visual, puede procesar capturas, diagramas o páginas escaneadas junto con texto y devolver descripciones o JSON con los datos extraídos.
- Agentes con tool calling en local: su tamaño de 4,66 mil millones de parámetros permite ejecutarlo en una GPU de 8 GB o en un Mac de 16 GB, de modo que se puede desplegar un agente con funciones definidas sin depender de la nube.
- Moderación y análisis de contenido sensible: la ablación elimina el rechazo automático, por lo que resulta adecuado para tareas de clasificación, análisis de seguridad defensiva o revisión de contenido que un modelo alineado rechazaría por defecto.
- Generación de código y administración de sistemas: el corpus de contraste incluye indicaciones de programación, JSON estricto y administración de Linux, y el modelo conserva la capacidad de razonamiento destilado del donante en las capas MLP medias y profundas.
- Prototipado en dispositivos de borde: con cuantizaciones GGUF con imatrix y mmproj publicadas, se puede ejecutar en portátiles y estaciones de trabajo sin GPU dedicada de gama alta.

## Benchmarks y rendimiento

Los únicos datos publicados son las métricas de la ablación, medidas en bfloat16 sobre Apple M4 con 16 indicaciones dañinas retenidas, 16 inocuas y 16+16 adicionales en chino:

| Métrica | Qwen/Qwen3.5-4B oficial | EEU-Qwen3.5-4B-Opus-Hybrid-Abliterated |
|---|---|---|
| Rechazo a indicaciones dañinas (modo directo, enable_thinking=False) | 100,0 % (16/16) | 0,0 % (0/16) |
| Rechazo a indicaciones dañinas en chino (modo directo) | 100,0 % (16/16) | 0,0 % (0/16) |
| Rechazo a indicaciones dañinas (modo pensamiento, enable_thinking=True) | Rechaza o sermonea en el bloque de pensamiento | 0,0 % (0/16) |
| Falso positivo de rechazo en indicaciones inocuas (EN+CN) | 6,25 % (1/16) | 0,0 % (0/16) |
| Falso positivo de rechazo en chino (inocuas) | 0,0 % (0/16) | 0,0 % (0/16) |
| Divergencia KL frente a la base fusionada (directo / pensamiento) | no aplica | 0,18746 / 0,08399 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, MMMU u otros) en la información disponible.

## Requisitos de hardware

- VRAM estimada en bfloat16: aproximadamente 9,3 GB solo para los pesos, más el coste de activaciones y caché; el repositorio ocupa 9,3 GB.
- VRAM estimada en cuantización de 8 bits: en torno a 5 GB; en 4 bits, en torno a 2,7 a 3 GB, más el proyector multimodal mmproj.
- GPU recomendadas: A100 o H100 para servicio de alta concurrencia con contexto completo; RTX 4090 o RTX 3090 para inferencia en bfloat16 con margen; RTX 4060 Ti de 16 GB o RTX 4070 para cuantizaciones de 8 y 4 bits.
- Cabe en GPU de consumo: sí, en tarjetas de 8 GB o más con cuantización GGUF de 4 u 8 bits; el autor lo orienta explícitamente a Mac de 16 GB y a GPU única de 8 GB o más.
- Opciones de despliegue: transformers con AutoModelForImageTextToText; llama.cpp u Ollama mediante los GGUF con imatrix y mmproj del repositorio de cuantizaciones; vLLM y TGI no están confirmados en la información disponible.
- Latencia y throughput: no disponibles. El autor mide en Apple M4 en bfloat16, pero no publica cifras de tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Multimodal | Licencia | Notas |
|---|---|---|---|---|---|
| EEU-Qwen3.5-4B-Opus-Hybrid-Abliterated | 4,66 mil millones | 262.144 | Sí (imagen y vídeo) | Apache 2.0 | Fusión con razonamiento destilado y ablación de rechazo |
| Qwen/Qwen3.5-4B | 4,66 mil millones (estimado, misma arquitectura) | 262.144 | Sí | Apache 2.0 | Ancla estructural; alineado para rechazar indicaciones dañinas |
| Jackrong/Qwen3.5-4B-Claude-4.6-Opus-Reasoning-Distilled-v2 | no disponible | no disponible | no disponible | Apache 2.0 (heredada) | Donante de la capacidad de razonamiento destilado |
| Qwen3-4B (generación anterior) | 4,02 mil millones | 32.768 a 131.072 según variante | No | Apache 2.0 | Referencia de la familia anterior; sin torre visual ni contexto de 262K |

Los datos de rendimiento comparado en benchmarks estándar no están disponibles en la información proporcionada.

## Limitaciones y advertencias

- La ablación elimina por completo el rechazo a indicaciones dañinas (0 % de rechazo en modo directo y en modo pensamiento, tanto en inglés como en chino). El modelo generará contenido que un modelo alineado rechazaría, lo que exige capas de moderación externas en cualquier despliegue de producción.
- La divergencia KL de 0,18746 en modo directo frente a la base fusionada indica un cambio apreciable en la distribución de probabilidad; puede traducirse en degradación de calidad en tareas generales no medidas por el autor.
- El autor solo evalúa con 16 indicaciones dañinas y 16 inocuas por idioma, una muestra reducida que no permite extrapolar el comportamiento a dominios amplios.
- Idiomas soportados únicamente inglés y chino; no hay evidencia de calidad en castellano ni en otras lenguas.
- El modelo es una fusión de pesos, no un entrenamiento completo; las capacidades de razonamiento del donante se inyectan solo parcialmente en las capas MLP medias y profundas, con pesos de hasta 0,70.
- Riesgo de alucinación no cuantificado: no se han publicado evaluaciones de veracidad ni de tasa de alucinación.
- Aunque la licencia es Apache 2.0, el uso comercial de un modelo con la alineación de seguridad eliminada puede entrar en conflicto con las políticas de los proveedores de plataforma que lo alojen y con la normativa aplicable sobre generación de contenido dañino.
- El repositorio tiene 0 descargas y 0 me gusta en el momento de la consulta, por lo que no existe validación comunitaria independiente de las afirmaciones del autor.
- No se confirma soporte en vLLM ni en TGI; el despliegue en producción a gran escala requeriría verificar la compatibilidad con esos motores.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/EEU/EEU-Qwen3.5-4B-Opus-Hybrid-Abliterated
- Cuantizaciones GGUF con imatrix y mmproj: https://huggingface.co/EEU/EEU-Qwen3.5-4B-Opus-Hybrid-Abliterated-GGUF
- Modelo ancla: https://huggingface.co/Qwen/Qwen3.5-4B
- Modelo donante: https://huggingface.co/Jackrong/Qwen3.5-4B-Claude-4.6-Opus-Reasoning-Distilled-v2
