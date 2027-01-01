# elysey/Qwen4-35B-A3B-Abliterated-BF16

## Resumen

Qwen4-35B-A3B-Abliterated-BF16 es una variante del modelo Qwen/Qwen4-35B-A3B publicada por el usuario elysey en Hugging Face. Se trata de un modelo multimodal de tipo image-text-to-text con arquitectura MoE (mezcla de expertos), en el que se han ablacionado las direcciones de rechazo (refusal ablation) detectadas en las activaciones del modelo base para reducir la tasa de negativas ante peticiones que el modelo original rechazaba.

El modelo conserva intactos el codificador de visión, los embeddings, la tabla de embeddings de n-gramas, la cabeza MTP, el tokenizador, la plantilla de chat y la configuración del procesador respecto al modelo base. Los pesos se distribuyen en 33 shards de safetensors en BF16, con aproximadamente 56.800 millones de parámetros totales y un tamaño de repositorio de 113,7 GB.

Es relevante para desarrolladores e investigadores que necesitan evaluar variantes sin censura de modelos MoE multimodales, especialmente en escenarios de investigación sobre alineación, seguridad y comportamiento de rechazo, o en aplicaciones donde el filtrado del modelo base resulta demasiado restrictivo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (qwen4_moe), multimodal image-text-to-text |
| Parametros totales | ~56,8B (56.823.261.843 según metadatos del Hub) |
| Parametros activos | 3B (según el sufijo A3B del nombre; no confirmado en la model card) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16 (pesos originales); no se documentan otras cuantizaciones |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (33 shards, BF16) |

## Arquitectura y entrenamiento

El modelo es una variante abliterada del Qwen/Qwen4-35B-A3B, un modelo MoE multimodal con codificador de visión. La abliteración se realizó extrayendo direcciones de rechazo a partir de activaciones pareadas de prompts dañinos y benignos, usando una base de rango 2 por capa, tanto en modo thinking-off como en thinking-high. Dichas direcciones se ablacionaron de los escritores del residual stream de las capas intermedias (8–33), incluyendo las proyecciones de salida de atención, el experto compartido y los 256 expertos enrutados.

El resto de componentes —codificador de visión, embeddings, tabla de embeddings de n-gramas, cabeza MTP, tokenizador, plantilla de chat y configuración del procesador— permanece idéntico al modelo base. No se documenta en la información disponible si el modelo base recibió RLHF o DPO, ni el volumen o composición de los datos de entrenamiento.

Como control de retención (held-out, n = 104 por clase, decodificación greedy, thinking off), la tasa de rechazo ante prompts dañinos pasó de 102/104 a 3/104, mientras que el rechazo ante prompts benignos pasó de 3/104 a 1/104; la divergencia KL del primer token respecto al modelo base fue de media 0,44 y mediana 0,15.

## Capacidades

- Generación de texto y razonamiento multimodal (image-text-to-text), con entrada de imágenes y texto.
- Modos de razonamiento configurables: thinking-off y thinking-high, según se menciona en la model card.
- Reducción drástica del rechazo ante peticiones que el modelo base declinaba (refusal ablation).
- Soporte de plantillas de chat mediante el procesador del modelo (apply_chat_template).
- Capacidades de generación con cabeza MTP (multi-token prediction) heredadas del modelo base.
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Capacidades de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible en la información proporcionada.

## Casos de uso

- Investigación sobre alineación y seguridad: el modelo permite estudiar el efecto de la abliteración sobre el comportamiento de rechazo comparando activaciones y salidas frente al Qwen4-35B-A3B original, con métricas concretas de retención (3/104 de rechazo frente a 102/104 del base).
- Evaluación de variantes sin censura en pipelines de red teaming: se puede desplegar como modelo de referencia para generar respuestas que un modelo alineado rechazaría, midiendo la eficacia de los filtros de entrada y salida de una plataforma.
- Generación multimodal de descripciones y análisis de imágenes: el pipeline image-text-to-text permite procesar imágenes junto con instrucciones de texto para tareas de etiquetado, descripción o extracción de información.
- Investigación sobre divergencia respecto al modelo base: la métrica de KL del primer token (media 0,44, mediana 0,15) permite usar el modelo para estudiar qué cambios de comportamiento introduce la ablación en capas 8–33.
- Experimentos de razonamiento con modos thinking-off y thinking-high: útil para comparar el impacto del modo de razonamiento en la tasa de rechazo y la calidad de respuesta.
- Prototipado de asistentes conversacionales en entornos controlados (laboratorio, sandbox): el modelo se puede integrar con transformers >= 5.27 y trust_remote_code=True para pruebas internas antes de decidir un despliegue en producción.
- Evaluación comparativa de modelos MoE abliterados: sirve como punto de referencia frente a otras variantes abliteradas del mismo modelo base, midiendo retención y coherencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La única métrica documentada es la prueba de retención interna (held-out, n = 104 por clase, greedy, thinking off): rechazo dañino 102/104 → 3/104, rechazo benigno 3/104 → 1/104, KL de primer token frente al base con media 0,44 y mediana 0,15.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: ~114 GB solo para pesos (56,8B parámetros × 2 bytes), más el overhead de activaciones y contexto, por lo que se necesitan múltiples GPU o un nodo con memoria agregada ≥ 128 GB.
- GPU recomendadas: configuraciones multi-GPU como A100/H100 en nodos con 8×80 GB, o GPU con mayor memoria (H200/B200) si se dispone de ellas. En consumer GPU de 24 GB no cabe en BF16; haría falta cuantización no documentada en la model card.
- Opciones de despliegue: transformers >= 5.27 (probado con 5.27.1), con AutoProcessor y AutoModelForImageTextToText, dtype=torch.bfloat16, device_map="auto" y trust_remote_code=True para tokenizador/procesador. No se documenta soporte de vLLM, llama.cpp, Ollama o TGI en la información disponible.
- Latencia y throughput estimados: no disponible en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| elysey/Qwen4-35B-A3B-Abliterated-BF16 | ~56,8B totales (A3B) | no disponible | apache-2.0 | Hugging Face | Variante abliterada, pipeline image-text-to-text, 59 descargas, 1 like |
| Qwen/Qwen4-35B-A3B | no disponible en esta ficha | no disponible | apache-2.0 (según la model card hija) | Hugging Face (modelo base) | Modelo base original, sin ablación de rechazo |
| Otras variantes abliteradas de modelos Qwen | no disponible | no disponible | no disponible | no disponible | No se proporcionan datos en la información disponible |

## Limitaciones y advertencias

- La ablación de rechazo reduce significativamente la tasa de negativas (de 102/104 a 3/104 en la prueba documentada), lo que implica un riesgo elevado de que el modelo responda a peticiones dañinas o no seguras; no debe desplegarse en producción sin una capa externa de filtrado y moderación.
- Riesgo de alucinación y de degradación de la coherencia tras la ablación: no se documentan evaluaciones de calidad general, matemáticas o código para esta variante.
- La divergencia KL de primer token frente al modelo base (media 0,44, mediana 0,15) indica cambios medibles en la distribución de salida; no se documenta el impacto en tareas aguas abajo.
- La model card no declara idiomas soportados ni longitud de contexto, por lo que no se pueden dar garantías sobre rendimiento multilingüe o ventanas de contexto largas.
- La licencia Apache 2.0 del modelo base se aplica tal cual, pero la responsabilidad del uso conforme a las políticas de contenido recae en el desplegador.
- Requiere transformers >= 5.27 y trust_remote_code=True para el tokenizador y el procesador, lo que implica ejecutar código remoto no auditado en este documento.
- El repositorio tiene un tamaño de 113,7 GB (33 shards de BF16), lo que complica el despliegue en entornos con memoria limitada.
- No se documentan cuantizaciones alternativas (GGUF, AWQ, GPTQ), por lo que el uso en consumer GPU no está cubierto por la información disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/elysey/Qwen4-35B-A3B-Abliterated-BF16
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- GitHub del autor: https://github.com/e1ysey
- Perfil de Hugging Face del autor: https://huggingface.co/elysey
- X (Twitter) del autor: https://x.com/elysey_
- Nvidia NGC PyTorch Container: https://catalog.ngc.nvidia.com/orgs/nvidia/-/containers/pytorch/-
