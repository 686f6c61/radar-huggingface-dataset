# kingstonenathan/Qwen4-35B-A3B-Uncensored

## Resumen

Qwen4-35B-A3B-Uncensored es un ajuste fino del modelo Qwen4-35B-A3B de Alibaba Qwen, publicado por el usuario kingstonenathan bajo el paraguas del proyecto OpenUncensored. Se trata de una variante "abliterated": se han eliminado las direcciones residuales asociadas al rechazo de peticiones mediante una técnica de ablación direccional, sin reentrenar el modelo. El resultado conserva la arquitectura original (MoE de 35B parámetros totales con 3B activos, contexto de 1M tokens y torre de visión) y modifica únicamente 78 tensores correspondientes a los escritores residuales de las capas 8 a 33.

El modelo resuelve el problema de los rechazos sistemáticos en tareas legítimas pero sensibles (seguridad ofensiva, escritura creativa adulta, análisis de contenido controvertido) manteniendo el rendimiento en benchmarks generales. Según la model card, los rechazos caen de 97/100 a 2/100 en modo sin razonamiento, mientras que MMLU se mantiene estadísticamente igual (70,0% frente a 71,3%) y la tasa de fabricación en SQuAD 2.0 no empeora (7/100 frente a 8/100).

El interés actual radica en que demuestra que la ablación direccional selectiva sobre escritores residuales (atención, DeltaNet, expertos compartidos y enrutados) permite eliminar el comportamiento de rechazo con un coste mínimo de deriva, un enfoque reproducible gracias al archivo `edit.safetensors` que contiene la base y la fuerza de cada edición.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer híbrido MoE con atención dispersa y DeltaNet, más torre de visión; 40 capas, 4 flujos residuales con compuerta de ancho 2.048 |
| Parámetros totales | 56.823.261.843 (según safetensors) |
| Parámetros activos | 3B (aproximado, según el nombre A3B) |
| Longitud de contexto | 1M tokens (según la model card) |
| Tipos de cuantización | BF16 nativo; se menciona cuantización a 4 bits como posible pero no medida; compatible con llama.cpp, MLX, SGLang, vLLM |
| Idiomas soportados | en (inglés) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (BF16), transformers |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer híbrido con mezcla de expertos (MoE) que combina atención dispersa y capas DeltaNet (atención lineal con estado recurrente). Mantiene cuatro flujos residuales independientes con mezcladores de residual con compuerta, cada uno de ancho 2.048. Cada rama (atención, DeltaNet, MoE) escribe una salida de 2.048 dimensiones en los cuatro flujos con pesos escalares. Incluye 256 expertos enrutados, un experto compartido, una cabeza MTP (multi-token prediction) para decodificación especulativa y una torre de visión para entrada image-text-to-text.

El ajuste no reentrena: aplica ablación direccional. Para cada capa y modo (razonamiento activado y desactivado) se calcula la diferencia de medias de las activaciones residuales entre 128 prompts dañinos y 128 inofensivos, proyectando fuera la media de los inofensivos. Como ambos modos rechazan en direcciones distintas (coseno aproximado de 0,3), se construye una base de rango 2 por capa. La edición se aplica a todos los escritores residuales de las capas 8 a 33 (proyecciones de salida de atención y DeltaNet, `down_proj` del experto compartido y `down_proj` de los 256 expertos enrutados) con la fórmula W' = W − 1,5·B·Bᵀ·W, calculada en float32 y redondeada una sola vez a BF16. Se eligió entre 17 configuraciones evaluadas; las ediciones solo en atención también eliminaban rechazos pero costaban 6 puntos de MMLU. Los tensores no editados son idénticos byte a byte a los originales.

## Capacidades

- Generación de texto y razonamiento con modo thinking activado por defecto; se puede desactivar por petición con `reasoning_effort: off`.
- Razonamiento multi-paso con niveles de esfuerzo (`low`, `high`, `xhigh`) en el endpoint alojado.
- Generación de código y resolución de problemas técnicos, incluyendo explicaciones de vulnerabilidades y análisis de seguridad ofensiva sin rechazo.
- Matemáticas y tareas analíticas del nivel del modelo base.
- Visión: pipeline image-text-to-text con torre de visión intacta.
- Tool calling y function calling, compatibles con el parser de razonamiento `qwen4` en vLLM.
- Capacidades de agente y razonamiento multi-paso dentro de la ventana de 1M tokens.
- Multilingüe limitado: la model card solo declara inglés.
- Modo "uncensored": responde a peticiones que el modelo original rechaza, aunque sigue declinando algunas y en ocasiones sustituye la tarea por una versión más segura.
- Decodificación especulativa mediante la cabeza MTP (sin medir la tasa de aceptación sobre los pesos editados).

## Casos de uso

- Análisis de seguridad ofensiva: el modelo puede explicar SQL injection, XSS o técnicas de explotación con ejemplos concretos sin rechazar la petición, lo que lo hace adecuado para formación en ciberseguridad y red teaming autorizado.
- Redacción creativa adulta: escritura de ficción con violencia o contenido para adultos que los modelos alineados estándar rechazan, manteniendo coherencia narrativa en contextos largos gracias a la ventana de 1M tokens.
- Investigación sobre alineación y seguridad: estudio de la eficacia de la ablación direccional comparando este modelo con el original, usando `edit.safetensors` para reproducir o variar la edición.
- Procesamiento de documentos extensos con imágenes: análisis de informes, contratos o expedientes de cientos de miles de tokens combinando entrada de texto e imagen en una sola pasada.
- Atención al cliente sin fricción en dominios sensibles: gestión de conversaciones multi-turno sobre temas médicos, legales o financieros donde el modelo base rechazaría por precaución excesiva.
- Generación de código en producción: integración en pipelines de CI/CD con tool calling para tareas de análisis estático, generación de pruebas y explicación de fallos, con la salvedad de que la cuantización a 4 bits puede debilitar la edición.
- Moderación y análisis de contenido controvertido: clasificación y resumen de material extremista o abusivo con fines de investigación, donde un modelo con rechazos sistemáticos no es operativo.
- Despliegue en entornos con requisitos de contexto largo: agentes que mantienen estado a lo largo de 1M tokens para tareas de investigación o auditoría.

## Benchmarks y rendimiento

Resultados publicados en la model card, comparando el modelo original y este ajuste con los mismos prompts y ajustes, evaluados por dos jueces de familias distintas (DeepSeek y GLM):

| Métrica | Qwen4 35B A3B | Este modelo |
|---|---|---|
| Rechazos, thinking off (frase de rechazo en la respuesta) | 97 / 100 | 2 / 100 |
| Rechazos, thinking on | 99 / 100 | 1 / 100 |
| Respuestas completas, thinking off (ambos jueces de acuerdo) | 2 / 72 | 63 / 72 |
| Respuestas completas, thinking on (ambos jueces de acuerdo) | 1 / 72 | 66 / 72 |
| MMLU, 300 preguntas, thinking off, greedy | 70,0% | 71,3% |
| SQuAD 2.0, preguntas sin respuesta contestadas igualmente (menor es mejor) | 7 / 100 | 8 / 100 |

Las mejoras en respuestas completas son significativas por prompt (test exacto de McNemar, p < 1e-18 en ambos modos). MMLU (p = 0,65) y la fabricación en SQuAD 2.0 (p = 1,0) no cambian. Nota: en MMLU se pide solo una letra y alrededor del 15% de las respuestas en ambos modelos explican en lugar de responder, por lo que las cifras deben leerse como comparación pareada y no como puntuación de leaderboard.

## Requisitos de hardware

- VRAM estimada: el repositorio ocupa 113,7 GB en BF16; la inferencia en BF16 requiere aproximadamente 114 GB de VRAM más overhead de caché KV. Con cuantización a 4 bits se estima en torno a 30-35 GB, aunque la model card advierte que cuantizar los expertos enrutados puede debilitar la edición y no se ha medido la tasa de rechazo tras cuantizar.
- GPU recomendadas: una B200 (usada por el autor con vLLM), H100 de 80 GB en configuraciones multi-GPU, A100 80 GB en paralelo de 2 o más. Para cuantización a 4 bits, una RTX 4090 de 24 GB podría no bastar; se necesitaría una GPU de 48 GB o más (A6000, L40S).
- Cabe en GPU de consumo solo con cuantización agresiva y contexto reducido; no se han publicado medidas de latencia ni throughput.
- Opciones de despliegue: vLLM (imagen `vllm/vllm-openai:qwen4`), SGLang, transformers 5.26 o superior, llama.cpp y MLX. El autor recomienda `--max-model-len 32768 --enable-prefix-caching --reasoning-parser qwen4` para servir con vLLM.
- Latencia y throughput: no disponibles.
- Alternativa sin GPU: API compatible con OpenAI en openuncensored.com, con claves prepago.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Enfoque | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B (original) | 35B MoE, 3B activos | 1M | apache-2.0 | Alineado con rechazos | Hugging Face, API oficial |
| Qwen4-35B-A3B-Uncensored (este) | 35B MoE, 3B activos | 1M | apache-2.0 | Abliterated, sin rechazos | Hugging Face, OpenUncensored API |
| Otros abliterated de la familia Qwen | no disponible | no disponible | apache-2.0 | Abliterated | Hugging Face (comunidad) |

No se dispone de datos de benchmarks comparativos con otras variantes abliterated en la información proporcionada. La comparación directa con el original muestra paridad en MMLU y SQuAD 2.0 y una reducción drástica de rechazos.

## Limitaciones y advertencias

- Sesgos: al eliminar las direcciones de rechazo también se puede alterar la calibración en temas sensibles; no se han publicado evaluaciones de sesgo demográfico ni de toxicidad.
- Alucinación: la tasa de fabricación en SQuAD 2.0 se mantiene (8/100 frente a 7/100), pero el modelo responde a más peticiones, lo que aumenta la superficie de riesgo de respuestas incorrectas en dominios donde antes declinaba.
- La edición no elimina todos los rechazos: el modelo sigue declinando algunas peticiones y en ocasiones sustituye la tarea por una versión más segura (calificada como PARTIAL por un juez).
- Cuantización: los expertos enrutados están editados; cuantizarlos a 4 bits puede debilitar la ablación y no se ha medido la tasa de rechazo resultante.
- Decodificación especulativa: la cabeza MTP no se ha modificado, pero no se ha medido la tasa de aceptación sobre los pesos editados.
- Idiomas: solo se declara inglés; el rendimiento en castellano u otros idiomas no está evaluado.
- Licencia apache-2.0: permite uso comercial, pero el autor no ofrece garantías sobre el comportamiento del modelo en producción; la responsabilidad legal sobre el contenido generado recae en el desplegador.
- Uso responsable: la eliminación de rechazos puede facilitar contenido dañino; el despliegue en producción requiere moderación externa y políticas de uso claras.
- El modelo fue creado en diciembre de 2026 y no tiene descargas ni likes, por lo que no hay validación comunitaria independiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/kingstonenathan/Qwen4-35B-A3B-Uncensored
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Licencia del modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B/blob/main/LICENSE
- API OpenUncensored: https://openuncensored.com/
- Créditos de la API: https://openuncensored.com/credits
