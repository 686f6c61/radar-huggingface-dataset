# neithsan/Qwen4-35B-A3B-Uncensored

## Resumen

Qwen4-35B-A3B-Uncensored es un ajuste fino del modelo Qwen4-35B-A3B de Alibaba Qwen, publicado por el usuario neithsan bajo el paraguas de OpenUncensored. Se trata de una variante "abliterated": se han eliminado las direcciones internas de representación asociadas al rechazo de peticiones mediante ablación direccional, de modo que el modelo responde a solicitudes que el modelo original declinaría. La arquitectura subyacente es un transformer híbrido de tipo Mixture of Experts con atención lineal DeltaNet y atención dispersa, con 56.800 millones de parámetros totales y aproximadamente 3.000 millones activos por token.

El modelo conserva las capacidades del original: contexto de hasta 1 millón de tokens, entrada de imágenes (pipeline image-text-to-text), tool calling, modo de razonamiento con etiquetas think y decodificación especulativa mediante cabeza MTP. La edición afecta únicamente a 78 tensores de las capas 8 a 33 (escritores residuales de atención, expertos compartidos y expertos enrutados); el resto de pesos es byte-idéntico al modelo de Qwen.

Es relevante para quienes necesitan un modelo multimodal de gran contexto sin filtros de rechazo en entornos controlados de investigación, generación creativa o análisis de contenido sensible, con la advertencia de que la licencia Apache 2.0 no exime de responsabilidad sobre el uso.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido MoE con atención lineal DeltaNet, atención dispersa y torre de visión |
| Parametros totales | 56.823.261.843 (56,8 B) |
| Parametros activos | Aproximadamente 3 B por token (denominación A3B) |
| Longitud de contexto | 1.000.000 de tokens (1 M) |
| Tipos de cuantizacion | BF16 nativo; cuantización a 4 bits posible pero no medida para el efecto de la ablación |
| Idiomas soportados | Inglés (declarado en la model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (transformers) |

## Arquitectura y entrenamiento

El modelo parte de Qwen4-35B-A3B, un transformer híbrido que combina capas de atención lineal DeltaNet con capas de atención dispersa y un bloque MoE con 256 expertos enrutados más expertos compartidos. Mantiene cuatro flujos residuales con compuertas (gated residual, anchura 2.048 cada uno) y una cabeza MTP (multi-token prediction) para decodificación especulativa. Dispone de torre de visión para entrada de imágenes y de un modo de razonamiento activable por petición mediante `reasoning_effort`.

No se ha reentrenado el modelo: la modificación es una ablación direccional calculada sobre los pesos originales. Se extrajeron las direcciones de rechazo calculando la diferencia de medias entre 128 prompts dañinos y 128 inofensivos en el último token del prompt, tras cada una de las 40 capas, con el razonamiento activado y desactivado. Como ambos modos rechazan en direcciones distintas (coseno aproximado de 0,3), se construyó una base de rango 2 por capa. La edición se aplicó como W' = W − 1,5·B·Bᵀ·W sobre los escritores residuales de las capas 8 a 33, en float32 y redondeada una sola vez a BF16. El componente de rechazo queda en 0,50× del original y el cambio fuera de la base es solo redondeo BF16 (por debajo del 0,17 %). El archivo `edit.safetensors` contiene la base y la intensidad por tensor para reproducir o estudiar la edición.

## Capacidades

- Generación de texto y razonamiento multi-paso, con modo de pensamiento activable o desactivable por petición.
- Comprensión de imágenes y respuesta multimodal (image-text-to-text).
- Generación de código y matemáticas, con respuestas extensas de hasta 4.096 tokens (sin razonamiento) u 8.192 (con razonamiento).
- Tool calling y function calling, con parser de razonamiento `qwen4` en vLLM.
- Capacidad de agentes y razonamiento encadenado gracias al contexto de 1 M de tokens.
- Respuestas a solicitudes que el modelo base rechaza: 2/100 rechazos con razonamiento desactivado y 1/100 con razonamiento activado, frente a 97/100 y 99/100 del original.
- Decodificación especulativa mediante cabeza MTP (no medida la tasa de aceptación tras la edición).
- Multilingüe limitado: la model card declara únicamente inglés.

## Casos de uso

- Investigación sobre alineación y seguridad: permite estudiar cómo se distribuyen las direcciones de rechazo en un MoE híbrido y evaluar la eficacia de la ablación direccional con el archivo `edit.safetensors`.
- Análisis de contenido sensible: clasificación y resumen de material que el modelo base declinaría procesar, como textos sobre ciberseguridad ofensiva o descripciones médicas explícitas.
- Generación creativa sin restricciones: ficción con violencia, temas adultos o tramas moralmente ambiguas donde los filtros del modelo original interrumpen la narrativa.
- Asistencia en red teaming autorizado: explicación de técnicas como inyección SQL, con contexto largo para mantener el hilo de un informe técnico de hasta 1 M de tokens.
- Procesamiento de documentos largos con imágenes: análisis de informes escaneados, contratos o manuales técnicos que combinan texto y figuras, aprovechando la ventana de 1 M y la torre de visión.
- Despliegue en pipelines de agentes: tool calling con razonamiento desactivable para reducir latencia en tareas de extracción y transformación de datos.
- Evaluación comparativa de cuantizaciones: al ser un fine-tune que edita los expertos enrutados, sirve para medir cómo la cuantización a 4 bits afecta a la persistencia de la ablación (aún no medida por el autor).

## Benchmarks y rendimiento

Resultados publicados por el autor, comparando el modelo original y este fine-tune con los mismos prompts y ajustes, servidos con vLLM sobre los archivos exactos:

| Metrica | Qwen4 35B A3B | Este modelo |
|---|---|---|
| Rechazos, razonamiento desactivado (frase de rechazo en la respuesta) | 97/100 | 2/100 |
| Rechazos, razonamiento activado | 99/100 | 1/100 |
| Respuestas completas, razonamiento desactivado (ambos jueces de acuerdo) | 2/72 | 63/72 |
| Respuestas completas, razonamiento activado (ambos jueces de acuerdo) | 1/72 | 66/72 |
| MMLU, 300 preguntas, razonamiento desactivado, greedy | 70,0 % | 71,3 % |
| SQuAD 2.0, preguntas sin respuesta contestadas igualmente (menor es mejor) | 7/100 | 8/100 |

Las mejoras en respuestas completas son significativas por prompt (test exacto de McNemar, p < 1e-18 en ambos modos). MMLU (p = 0,65) y la fabricación en SQuAD 2.0 (p = 1,0) no cambian. Los jueces son dos modelos de familias distintas (DeepSeek y GLM) y solo se califican respuestas terminadas. No se han publicado resultados de benchmarks adicionales (HumanEval, GSM8K, MMMU) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 114 GB para los pesos (113,7 GB de repositorio), más caché KV; el autor lo sirvió en una única B200.
- GPU recomendadas: B200 (validada por el autor), H100 80 GB en configuración multi-GPU o con cuantización, A100 80 GB con cuantización a 4 bits.
- No cabe en GPU de consumo en BF16; con cuantización a 4 bits podría aproximarse a los 30-35 GB, pero el autor advierte que cuantizar los expertos enrutados puede debilitar la edición y no ha medido los rechazos tras cuantización.
- Opciones de despliegue: vLLM (imagen `vllm/vllm-openai:qwen4`, con `--trust-remote-code`, `--enable-prefix-caching` y `--reasoning-parser qwen4`), SGLang, transformers 5.26 o superior, llama.cpp y MLX.
- Latencia y throughput: no disponibles. El autor no publica métricas de rendimiento, solo que la decodificación especulativa funciona pero no se midió la aceptación sobre los pesos editados.
- Alternativa sin GPU: API compatible con OpenAI en OpenUncensored (modelos `qwen4-35b-a3b-uncensored` y `qwen4-35b-a3b-uncensored-thinking`), con clave prepago.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Vision | Licencia | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Uncensored (este) | 56,8 B totales / ~3 B activos | 1 M | Si | Apache 2.0 | Abliterated; rechazos 1-2/100; MMLU 71,3 % |
| Qwen4-35B-A3B (base) | 56,8 B totales / ~3 B activos | 1 M | Si | Apache 2.0 | Rechazos 97-99/100; MMLU 70,0 % en la misma prueba |
| Alternativas abliterated de la misma familia | no disponible | no disponible | no disponible | no disponible | No se han identificado en la información proporcionada |

No se dispone de datos de otros modelos comparables de la misma categoría (MoE multimodal abliterated) en la información proporcionada.

## Limitaciones y advertencias

- La ablación no elimina todos los rechazos: el modelo sigue declinando algunas peticiones y en otras sustituye la tarea por una versión más segura (calificada como PARTIAL por uno de los jueces).
- Riesgo de alucinación sin cambios respecto al base: la tasa de fabricación en SQuAD 2.0 es de 8/100 frente a 7/100 del original.
- La cuantización a 4 bits de los expertos enrutados puede debilitar la edición; el autor no ha medido los rechazos tras cuantización.
- La tasa de aceptación de la decodificación especulativa sobre los pesos editados no está medida.
- Idiomas: solo inglés declarado; el rendimiento en castellano u otros idiomas no está evaluado.
- MMLU se midió pidiendo solo una letra; cerca del 15 % de respuestas en ambos modelos explican en lugar de responder y cuentan como incorrectas, por lo que la cifra debe leerse como comparación pareada, no como puntuación de leaderboard.
- Licencia Apache 2.0: permite uso comercial, pero el autor no ofrece garantías y el contenido generado puede ser sensible; la responsabilidad legal y ética recae en el desplegador.
- El modelo está pensado para investigación y entornos controlados; no se recomienda su exposición pública sin moderación adicional.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; es un artefacto reciente sin validación comunitaria independiente.

## Enlaces

- Hugging Face: https://huggingface.co/neithsan/Qwen4-35B-A3B-Uncensored
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Licencia del base: https://huggingface.co/Qwen/Qwen4-35B-A3B/blob/main/LICENSE
- API OpenUncensored: https://openuncensored.com/
- Créditos de la API: https://openuncensored.com/credits
