# mayankpandey1/Huihui-Qwen3-4B-Instruct-2507-abliterated-GGUF

## Resumen

Huihui-Qwen3-4B-Instruct-2507-abliterated-GGUF es una reedición en formato GGUF del modelo Huihui-Qwen3-4B-Instruct-2507-abliterated, que a su vez deriva de Qwen3-4B-Instruct-2507 de Alibaba. Se trata de una variante "abliterated" (sin censura, con las direcciones de rechazo eliminadas mediante manipulación de pesos) de un transformer denso de 4.022 millones de parámetros. El repositorio lo publica el usuario mayankpandey1 y las cuantizaciones estáticas proceden del trabajo de mradermacher.

El modelo resuelve un caso de uso muy concreto: ofrecer un LLM conversacional de ~4B parámetros, ejecutable en hardware modesto mediante llama.cpp u Ollama, sin las restricciones de alineación de seguridad del modelo original. Es relevante para desarrolladores que necesitan un modelo local ligero para prototipado, generación creativa sin filtros o investigación sobre comportamiento de modelos sin censura.

Al estar distribuido exclusivamente en GGUF y con licencia Apache 2.0, se puede integrar en aplicaciones de escritorio, entornos sin GPU dedicada o pipelines de inferencia en CPU. La información disponible sobre arquitectura interna, datos de entrenamiento y benchmarks es escasa, ya que la model card solo documenta el proceso de cuantización.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer denso (derivado de Qwen3-4B-Instruct-2507; detalles internos no disponibles) |
| Parámetros totales | 4.022.468.096 (~4,02B) |
| Parámetros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16 |
| Idiomas soportados | Inglés (según metadatos del Hub) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantizaciones estáticas) |
| Tamaño del repositorio | 36,4 GB |
| Modelo base | huihui-ai/Huihui-Qwen3-4B-Instruct-2507-abliterated |

## Arquitectura y entrenamiento

El modelo es una variante abliterated del Qwen3-4B-Instruct-2507. La técnica de abliteration consiste en identificar la dirección en el espacio de activaciones responsable de los rechazos y proyectar los pesos para eliminarla, manteniendo el resto de capacidades intactas. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO adicionales tras la abliteration.

Las cuantizaciones GGUF fueron generadas por mradermacher mediante cuantización estática (quantize_version 2, output_tensor_quantised 1, convert_type hf). Existen además versiones con cuantización ponderada/imatrix en el repositorio mradermacher/Huihui-Qwen3-4B-Instruct-2507-abliterated-i1-GGUF. No se documentan innovaciones técnicas adicionales como decodificación especulativa o atención lineal.

## Capacidades

- Generación de texto conversacional en inglés, orientada a instrucciones.
- Razonamiento y respuesta a preguntas de uso general, heredado de Qwen3-4B-Instruct-2507.
- Generación de código y matemáticas básicas (capacidades típicas de Qwen3-Instruct, aunque no verificadas en la información disponible).
- Comportamiento sin censura: la abliteration elimina los mecanismos de rechazo del modelo original, permitiendo generar contenido que el Qwen3 base rechazaría.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: limitadas al inglés según los metadatos del Hub.
- Capacidades especiales (visión, audio, thinking mode): no disponible en la información proporcionada.

## Casos de uso

- Prototipado de chatbots locales en inglés: el modelo cabe en GPUs de consumo (a partir de ~2,5 GB en Q4_K_S) y se puede servir con llama.cpp u Ollama para iterar rápidamente sobre prompts y flujos conversacionales.
- Generación creativa sin filtros: escritura de ficción, guiones o diálogos donde el modelo original aplicaría rechazos; la abliteration permite explorar contenido sensible en entornos de investigación controlados.
- Investigación sobre seguridad y alineación: comparar el comportamiento del Qwen3-4B original frente a la variante abliterated para estudiar qué capacidades se degradan o mantienen tras eliminar la dirección de rechazo.
- Asistente de escritorio offline: integración en aplicaciones de escritorio (por ejemplo, mediante Ollama) que requieren un LLM de ~4B en máquinas sin GPU dedicada, usando cuantizaciones Q4_K_M o Q5_K_M.
- Evaluación de cuantizaciones: el repositorio ofrece doce niveles de cuantización (de Q2_K a f16), útil para medir el compromiso calidad/tamaño en un modelo de 4B y calibrar pipelines de despliegue.
- Generación de texto en pipelines de CI con recursos limitados: al ser Apache 2.0 y ejecutable en CPU, se puede usar para tareas de generación de resúmenes o transformación de texto en entornos de integración continua sin GPU.
- Fine-tuning ligero o LoRA sobre base abliterated: como punto de partida para adaptaciones específicas de dominio donde se quiera partir de un modelo sin filtros de seguridad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: ~2,4 GB (Q4_K_S) a ~4,4 GB (Q8_0) para los pesos; añadir overhead de contexto KV (típicamente 0,5-1 GB extra según longitud de contexto).
- GPU recomendadas: cualquier GPU con ≥4 GB de VRAM para Q4_K_M; RTX 3060, RTX 4060, RTX 4090, A100 o H100 funcionan sin problema.
- Cabe en GPU de consumo: sí, en tarjetas con 4 GB o más (GTX 1650 4GB, RTX 3050, RTX 4060, etc.). En Q2_K (1,8 GB) puede caber incluso en GPUs con 2-3 GB.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, text-generation-webui, vLLM (con soporte GGUF), TGI (con conversión previa a safetensors).
- Latencia y throughput estimados: no disponibles en la información proporcionada. En una RTX 4090 con Q4_K_M se espera un throughput de cientos de tokens por segundo, pero no hay mediciones publicadas para este modelo concreto.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Huihui-Qwen3-4B-Instruct-2507-abliterated-GGUF (este) | 4,02B | No disponible | Apache 2.0 | Hugging Face (GGUF) | Variante abliterated, solo inglés |
| Qwen3-4B-Instruct-2507 (original) | 4,02B | No disponible | Apache 2.0 | Hugging Face | Modelo base con alineación de seguridad estándar |
| Huihui-Qwen3-4B-Instruct-2507-abliterated (safetensors) | 4,02B | No disponible | Apache 2.0 | Hugging Face | Versión original en safetensors, base de esta cuantización |
| Llama 3.2 3B Instruct | 3,21B | 128K | Llama 3.2 Community License | Hugging Face | Alternativa de tamaño similar con contexto largo y licencia más restrictiva |

## Limitaciones y advertencias

- La abliteration elimina los mecanismos de rechazo, lo que implica un riesgo elevado de generar contenido dañino, ofensivo o inseguro sin advertencia; no es apto para aplicaciones de cara al público sin capas de moderación adicionales.
- La abliteration puede degradar capacidades (razonamiento, instrucciones complejas) respecto al Qwen3-4B original; no hay benchmarks publicados que cuantifiquen esa degradación.
- Riesgo de alucinación típico de modelos de 4B parámetros; sin datos específicos de evaluación.
- Idiomas soportados limitados al inglés según los metadatos; el rendimiento en castellano no está verificado.
- Longitud de contexto no documentada en la información disponible; conviene consultar la model card del Qwen3-4B-Instruct-2507 base antes de usarlo en tareas de contexto largo.
- Licencia Apache 2.0 permite uso comercial, pero la responsabilidad sobre el contenido generado recae íntegramente en el desplegador.
- El repositorio tiene 0 descargas y 1 like en el momento de la consulta; no hay evidencia de uso en producción ni validación comunitaria.
- El tamaño del repositorio (36,4 GB) incluye todas las cuantizaciones; descargar solo el archivo GGUF deseado.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mayankpandey1/Huihui-Qwen3-4B-Instruct-2507-abliterated-GGUF
- Modelo base (abliterated, safetensors): https://huggingface.co/huihui-ai/Huihui-Qwen3-4B-Instruct-2507-abliterated
- Cuantizaciones imatrix/ponderadas: https://huggingface.co/mradermacher/Huihui-Qwen3-4B-Instruct-2507-abliterated-i1-GGUF
- Modelo original Qwen3-4B-Instruct-2507: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
- Licencia: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507/blob/main/LICENSE
- Página de resumen del cuantizador: https://hf.tst.eu/model#Huihui-Qwen3-4B-Instruct-2507-abliterated-GGUF
- Guía de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Solicitudes de cuantización (mradermacher): https://huggingface.co/mradermacher/model_requests
- Comparativa de calidad de cuantizaciones (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
