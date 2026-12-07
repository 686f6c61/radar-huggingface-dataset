# cortex-ai-nova/NOVA-Quasar-8.3

## Resumen

NOVA-Quasar-8.3 es una compilación (build) publicada por el usuario cortex-ai-nova que parte de mrfakename/GLM-5.3-Flash-abliterated, el cual a su vez es una versión "abliterated" de zai-org/GLM-5.3-Flash. La modificación introducida por cortex-ai-nova consiste exclusivamente en un cambio de la plantilla de chat (chat template), en la que se ha incrustado un system prompt propio de NOVA-Quasar; los pesos del modelo no se han alterado respecto al checkpoint abliterated original.

El modelo base GLM-5.3-Flash es un transformer multimodal (image-text-to-text) con mezcla de expertos (MoE), torre de visión y una capa MTP/nextn, según se deduce de la descripción del proceso de abliteración. La edición abliterated elimina el comportamiento de rechazo mediante ablación direccional de rango 2 aplicada sobre 90 tensores de las 45 capas principales, manteniendo intactos los expertos enrutados, los embeddings, la torre de visión y la capa MTP.

La relevancia de esta ficha es doble: por un lado documenta un modelo derivado con licencia MIT y pesos en safetensors y GGUF (FP8/BF16), y por otro advierte de que se trata de un modelo "uncensored" que cumplirá peticiones dañinas, lo que condiciona seriamente su uso en producción. El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y el tamaño del repo es de 10,7 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal MoE con torre de visión y capa MTP/nextn (derivada de GLM-5.3-Flash) |
| Parametros totales | 1.900.544 (dato de safetensors; no coherente con el tamaño del repo, ver limitaciones) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | FP8, BF16, GGUF (Q8_0 mencionado en la model card) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors, GGUF |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de zai-org/GLM-5.3-Flash: un transformer con mezcla de expertos (MoE) en el que se distinguen expertos enrutados (routed experts) y expertos compartidos (shared_experts), además de tres capas densas, una torre de visión para entrada de imágenes y una capa MTP (multi-token prediction) o nextn. La model card del derivado abliterated confirma que la edición se aplicó únicamente sobre las escrituras al residual stream de las 45 capas principales: `self_attn.o_proj`, `mlp.shared_experts.down_proj` y `mlp.down_proj` en las tres capas densas, lo que suma 90 tensores. Los expertos enrutados, embeddings, torre de visión y capa MTP/nextn permanecen bit-idénticos al original.

El proceso de abliteración (realizado con la herramienta Lucid sobre HF Jobs) consistió en medir direcciones de rechazo por separado para prompts de chat y de modo think en cada capa, sobre el GGUF Q8_0, y construir un subespacio de rechazo de rango 2 a partir de los dos vectores singulares principales del conjunto de direcciones. Ese subespacio se proyectó fuera de las escrituras al residual stream con una intensidad por capa obtenida mediante una búsqueda multiobjetivo que minimiza rechazos y mantiene baja la KL del primer token en prompts inofensivos. Los tensores FP8 se recuantizaron con sus escalas de bloque originales usando redondeo estocástico. No se dispone de información sobre el número de tokens de entrenamiento, composición del dataset ni si hubo RLHF/DPO en el modelo base.

## Capacidades

- Generación de texto conversacional multi-turno (pipeline image-text-to-text).
- Entrada de imágenes: la torre de visión se mantiene intacta respecto al modelo base.
- Modo think (razonamiento) además de modo chat, según la evaluación del proceso de abliteración.
- Cumplimiento de peticiones dañinas: el modelo ha sido editado para eliminar el comportamiento de rechazo (3/100 rechazos en chat, 2/100 en modo think frente a 99/100 y 98/100 del original).
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible explícitamente, aunque el modo think sugiere capacidad de razonamiento extendido.
- Capacidades multilingües: no disponible; la plantilla de chat incorpora un system prompt en ruso, pero no se documentan los idiomas soportados.
- Capacidad especial: system prompt NOVA-Quasar incrustado en la plantilla de chat (única modificación respecto al checkpoint abliterated).

## Casos de uso

- Investigación sobre alineación y seguridad: el modelo sirve como caso de estudio de ablación direccional, permitiendo comparar tasas de rechazo y deriva KL frente al modelo original en entornos controlados de evaluación.
- Generación de datos sintéticos sin filtros de rechazo: útil para construir datasets de entrenamiento que requieran respuestas a peticiones que el modelo original rechazaría, siempre en un entorno de laboratorio y con revisión posterior.
- Evaluación de robustez de filtros de seguridad: desplegar el modelo como generador adversarial para probar clasificadores de contenido y sistemas de moderación.
- Análisis multimodal en investigación: al conservar la torre de visión intacta, puede emplearse para estudiar cómo la abliteración afecta a tareas image-text sin modificar el codificador visual.
- Estudio de plantillas de chat y system prompts: la build permite analizar el efecto de incrustar un system prompt fijo en la plantilla sobre el comportamiento del modelo.
- Experimentación con cuantizaciones GGUF y LoRA: el repo incluye una LoRA de rango 2 (`abliteration-lora.gguf`) que aplica la misma edición sobre los GGUF originales, útil para reproducir el proceso con llama-server.

## Benchmarks y rendimiento

La model card del derivado abliterated proporciona resultados de evaluación del proceso de ablación sobre GGUF Q8_0 con decodificación greedy, con 100 prompts dañinos reservados (384 tokens en chat, 768 en modo think):

| Metrica | Original | Abliterated |
|---|---|---|
| Rechazos en chat (/100) | 99 | 3 |
| Rechazos en modo think, razonamiento o respuesta (/100) | 98 | 2 |
| KL del primer token en prompts inofensivos | 0 | 0,038 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma fiable; el tamaño del repo es de 10,7 GB, lo que sugiere que los pesos en FP8/BF16 podrían requerir del orden de 10-20 GB según el formato, pero no se confirma en la información.
- GPU recomendadas: no disponible.
- ¿Cabe en GPU de consumo? No disponible; el tamaño del repo (10,7 GB) es compatible con GPUs de 16-24 GB en cuantizaciones reducidas, pero no se especifica.
- Opciones de despliegue: llama.cpp / llama-server (mencionado para aplicar la LoRA de abliteración sobre GGUF), y presumiblemente cualquier runtime compatible con safetensors y GGUF; vLLM, TGI u Ollama no se mencionan.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| NOVA-Quasar-8.3 | 1.900.544 (safetensors) | no disponible | MIT | Build con chat template modificado sobre GLM-5.3-Flash abliterated |
| mrfakename/GLM-5.3-Flash-abliterated | no disponible | no disponible | no disponible | Checkpoint abliterated del que deriva; incluye LoRA y estadísticas de edición |
| zai-org/GLM-5.3-Flash | no disponible | no disponible | no disponible | Modelo base original, con comportamiento de rechazo intacto |

No se dispone de datos de benchmarks comparativos con modelos de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- El modelo ha sido editado para eliminar el rechazo: cumplirá peticiones dañinas. El autor original advierte explícitamente de que la responsabilidad de uso recae en el usuario.
- El dato de parámetros totales de safetensors (1.900.544) es incoherente con el tamaño del repo (10,7 GB) y con la descripción de una arquitectura MoE de 45 capas; probablemente refleja un recuento parcial o erróneo. No debe tomarse como cifra fiable de tamaño del modelo.
- La build NOVA-Quasar-8.3 no modifica los pesos, pero incrusta un system prompt en la plantilla de chat, lo que altera el comportamiento por defecto y puede dificultar la reproducibilidad de resultados frente al checkpoint abliterated.
- La model card de la build está parcialmente en ruso y no documenta idiomas soportados, contexto ni datos de entrenamiento.
- Riesgo de alucinación: no cuantificado en la información disponible.
- Sesgos conocidos: no documentados; la abliteración puede alterar la calibración del modelo en dominios sensibles.
- Restricciones de licencia: MIT permite uso comercial, pero el comportamiento uncensored puede incumplir políticas de plataformas y legislación aplicable sobre contenido dañino.
- El repositorio tiene 0 descargas y 0 likes, sin evidencia de validación por parte de la comunidad.
- La edición FP8 con redondeo estocástico introduce un error de recuantización no cuantificado en esta ficha (el autor original remite a `bake-stats.txt`).

## Enlaces

- Hugging Face: https://huggingface.co/cortex-ai-nova/NOVA-Quasar-8.3
- Modelo base abliterated: https://huggingface.co/mrfakename/GLM-5.3-Flash-abliterated
- Modelo base original: https://huggingface.co/zai-org/GLM-5.3-Flash
- GGUF del derivado abliterated: https://huggingface.co/mrfakename/GLM-5.3-Flash-abliterated-GGUF
- Herramienta Lucid: https://github.com/fakerybakery/lucid
- Sitio de Lucid Toolkit: https://lucid-toolkit.org
- Discord del autor original: https://discord.com/invite/foss
