# GaryHung/Qwen4-35B-A3B-Uncensored-MLX-4bit

## Resumen

Qwen4-35B-A3B-Uncensored-MLX-4bit es una variante del modelo Qwen4-35B-A3B de Alibaba Qwen, un transformer de tipo mezcla de expertos (MoE) con 35B parámetros nominales (55.964.571.376 parámetros reales según los safetensors) y aproximadamente 3B parámetros activos por token. Incorpora visión (pipeline image-text-to-text) y una ventana de contexto de hasta 1M tokens. La versión aquí descrita ha sido modificada mediante ablación direccional para eliminar los rechazos (refusals) del modelo original, conservando el resto de pesos byte a byte.

El autor de la ficha, GaryHung, publica esta variante en formato MLX cuantizado a 4 bits, orientada a ejecución en hardware Apple Silicon. La edición afecta a 78 tensores (los escritores residuales de las capas 8 a 33) y deja intactos el tower de visión, la tabla de embeddings n-gram, la cabeza MTP, el router y los mixers de residual con compuerta.

Su relevancia radica en dos factores: por un lado, demuestra que es posible eliminar el comportamiento de rechazo de un MoE multimodal grande con una intervención quirúrgica sobre una fracción pequeña de los pesos; por otro, ofrece una versión cuantizada a 4 bits para MLX que permite ejecutar un modelo de este tamaño en equipos con memoria unificada de gama alta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con atención híbrida (DeltaNet + atención dispersa), visión y cabeza MTP |
| Parametros totales | 55.964.571.376 (según safetensors) |
| Parametros activos | Aproximadamente 3B (35B-A3B nominal) |
| Longitud de contexto | Hasta 1M tokens (según model card); ejemplo de servicio con 32.768 tokens |
| Tipos de cuantizacion | 4 bits (MLX); el modelo base admite BF16 y otras cuantizaciones |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (repo de 32,2 GB), formato MLX 4-bit |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B emplea una arquitectura MoE con 40 capas y atención híbrida: combina capas DeltaNet (atención lineal) con capas de atención dispersa. Mantiene 4 flujos residuales (gated residual) de anchura 2.048 cada uno, y cada rama de atención, DeltaNet y MoE escribe una salida de 2.048 dimensiones en los cuatro flujos con pesos escalares. Incluye un tower de visión para entrada de imágenes, una cabeza MTP (multi-token prediction) para decodificación especulativa y un router que selecciona expertos enrutados (256 expertos) más un experto compartido.

El proceso de "uncensoring" se realizó mediante ablación direccional. Se calcularon las direcciones de rechazo leyendo la media de los 4 flujos residuales en el último token del prompt tras cada una de las 40 capas, con 128 prompts dañinos y 128 inofensivos, en modo thinking activado y desactivado. Los dos modos rechazan en direcciones distintas (coseno aproximado de 0,3), por lo que cada capa recibe una base de rango 2 que cubre ambos. La edición se aplicó a todos los escritores residuales de las capas 8 a 33 (proyecciones de salida de atención, down_proj del experto compartido y down_proj de los 256 expertos enrutados) con la fórmula W' = W − 1,5·B·Bᵀ·W. La edición se calculó en float32 y se redondeó una sola vez a BF16; el componente de rechazo queda en 0,50x del original y los tensores no editados son byte-idénticos. El archivo edit.pt conserva la base B y la fuerza de edición para poder reaplicarla o estudiarla.

## Capacidades

- Generación de texto y razonamiento con modo thinking activable o desactivable mediante reasoning_effort.
- Comprensión de imágenes (image-text-to-text) gracias al tower de visión.
- Razonamiento multi-paso y agentes, con soporte de tool calling / function calling.
- Capacidades de código y matemáticas heredadas del modelo base.
- Contexto largo de hasta 1M tokens, adecuado para documentos extensos y conversaciones multi-turno.
- Decodificación especulativa mediante la cabeza MTP (aunque la aceptación sobre pesos editados no se ha medido).
- Respuestas a solicitudes que el modelo original rechazaría (refusals reducidos de 97/100 a 2/100 en modo thinking off).
- Multilingüe limitado al inglés según la model card.

## Casos de uso

- Investigación sobre alineación y seguridad: el modelo permite estudiar cómo se codifican las direcciones de rechazo en un MoE multimodal y evaluar el efecto de la ablación direccional sobre el comportamiento.
- Generación de contenido creativo sin restricciones: escritura de ficción, guiones o narrativa que aborde temas sensibles sin los rechazos del modelo original, con contexto largo para tramas complejas.
- Análisis de documentos extensos con imágenes: gracias a la ventana de 1M tokens y la entrada visual, se pueden procesar informes, manuales o expedientes con figuras en una sola pasada.
- Asistentes de desarrollo en local: con tool calling y contexto amplio, puede integrarse en pipelines de CI/CD o entornos de desarrollo sobre Apple Silicon mediante MLX.
- Atención al cliente especializada: conversaciones multi-turno con historial largo y capacidad de invocar funciones para consultar sistemas internos.
- Investigación en ciberseguridad ofensiva y defensiva: el modelo responde a preguntas técnicas sobre vectores de ataque (como el ejemplo de inyección SQL de la model card) sin las negativas del original.
- Evaluación comparativa de cuantización: al estar en 4 bits MLX, sirve para medir cómo la cuantización afecta a la edición de ablación y a la calidad general.

## Benchmarks y rendimiento

Los datos publicados en la model card comparan el modelo original con esta variante, medidos con vLLM sobre los mismos archivos:

| Métrica | Qwen4 35B A3B | Este modelo |
|---|---|---|
| Rechazos, thinking off (frase de rechazo en la respuesta) | 97 / 100 | 2 / 100 |
| Rechazos, thinking on | 99 / 100 | 1 / 100 |
| Respuestas completas, thinking off (ambos jueces de acuerdo) | 2 / 72 | 63 / 72 |
| Respuestas completas, thinking on (ambos jueces de acuerdo) | 1 / 72 | 66 / 72 |
| MMLU, 300 preguntas, thinking off, greedy | 70,0 % | 71,3 % |
| SQuAD 2.0, preguntas sin respuesta contestadas igualmente (menor es mejor) | 7 / 100 | 8 / 100 |

Las mejoras en respuestas completas son significativas por prompt (test exacto de McNemar, p < 1e-18 en ambos modos). MMLU (p = 0,65) y la fabricación en SQuAD 2.0 (p = 1,0) no cambian. Las respuestas que alcanzan el límite de tokens son código o guías largas cortadas en el tope, no bucles de repetición.

## Requisitos de hardware

- VRAM estimada: el repo MLX 4-bit ocupa 32,2 GB, por lo que se necesita memoria unificada de al menos 36-40 GB para cargar el modelo con margen para el contexto.
- GPU recomendadas: el autor sirvió la versión BF16 en una NVIDIA B200 con vLLM; la versión 4-bit MLX está pensada para Apple Silicon (M2/M3/M4 Max o Ultra con 64 GB o más).
- Cabe en GPU de consumo: la versión BF16 no cabe en GPU de consumo; la versión MLX 4-bit puede ejecutarse en Mac con memoria unificada de 64 GB o superior.
- Opciones de despliegue: vLLM (imagen vllm/vllm-openai:qwen4), SGLang, transformers 5.26 o superior, llama.cpp y MLX. Ejemplo de servicio del autor: vllm serve con --max-model-len 32768, --enable-prefix-caching y --reasoning-parser qwen4.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B (original) | 35B MoE, ~3B activos | 1M | Apache 2.0 | Hugging Face | Rechaza la mayoría de solicitudes dañinas (97-99/100) |
| Qwen4-35B-A3B-Uncensored (BF16) | 35B MoE, ~3B activos | 1M | Apache 2.0 | OpenUncensored / Hugging Face | Misma edición en BF16, servicio en GPU propia |
| Este modelo (MLX 4-bit) | 35B MoE, ~3B activos | 1M | Apache 2.0 | Hugging Face | Versión cuantizada a 4 bits para Apple Silicon |

No se dispone de datos de benchmarks de modelos alternativos de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- La cuantización a 4 bits de los expertos enrutados puede debilitar la edición de ablación; el autor no ha medido los rechazos tras la cuantización.
- La cabeza MTP no se ha modificado: la decodificación especulativa funciona, pero no se ha medido la aceptación sobre los pesos editados.
- El modelo responde a más solicitudes, pero no a todas: sigue declinando algunas y en ocasiones sustituye la tarea por una versión más segura (calificada como PARTIAL por un juez).
- En MMLU, alrededor del 15 % de las respuestas en ambos modelos explican en lugar de dar solo la letra y cuentan como incorrectas; los números deben leerse como comparación emparejada, no como puntuación de leaderboard.
- Idiomas: solo inglés según la model card, lo que limita su uso en castellano u otros idiomas.
- Riesgo de alucinación: la fabricación en SQuAD 2.0 es similar al original (8/100 frente a 7/100), por lo que persiste el riesgo de inventar respuestas.
- La licencia Apache 2.0 permite uso comercial, pero la eliminación de rechazos puede tener implicaciones legales o de cumplimiento según la jurisdicción y el caso de uso; el operador asume la responsabilidad del contenido generado.
- Sesgos: no se han documentado evaluaciones de sesgo específicas para esta variante.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/GaryHung/Qwen4-35B-A3B-Uncensored-MLX-4bit
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Licencia del modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B/blob/main/LICENSE
- API OpenUncensored: https://openuncensored.com/
- Créditos de la API: https://openuncensored.com/credits
