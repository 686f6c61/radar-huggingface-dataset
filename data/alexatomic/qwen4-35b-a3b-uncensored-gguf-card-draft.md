# AlexAtomic/Qwen4-35B-A3B-Uncensored-GGUF-card-draft

## Resumen

Qwen4-35B-A3B-Uncensored-GGUF es una cuantización GGUF del modelo Qwen4-35B-A3B de Qwen, realizada por AtomicChat (publicada bajo el usuario AlexAtomic). Se trata de una variante "uncensored" obtenida mediante técnicas de abliteration, es decir, la eliminación de las direcciones de activación asociadas al rechazo de peticiones, con el objetivo de producir un modelo que responda sin las restricciones de seguridad habituales del modelo original.

El modelo base, Qwen4-35B-A3B, es un modelo de arquitectura Mixture-of-Experts (MoE) con 35.000 millones de parámetros totales y aproximadamente 3.000 millones activos por token, lo que explica el sufijo "A3B". La cuantización está orientada a llama.cpp y emplea matrices de importancia (imatrix) para preservar la calidad en los niveles de compresión más agresivos. La model card menciona dos variantes: una "release 1.8" original y una "v6" con un LoRA de reparación separado.

El modelo se distribuye como GGUF para inferencia local, con soporte de pipeline image-text-to-text (capacidad multimodal de entrada de imagen y texto), y licencia Apache 2.0 heredada del modelo base. Es relevante para desarrolladores que necesitan ejecutar un MoE de gran tamaño en hardware de consumo o estaciones de trabajo con GPU únicas, y para quienes requieren un modelo sin filtros de contenido para investigación o aplicaciones donde el rechazo de peticiones legítimas es un problema.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE), transformer; detalles de capas no disponibles |
| Parametros totales | 35B (según nombre del modelo) |
| Parametros activos | ~3B (según sufijo A3B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF con imatrix; niveles concretos no disponibles (se mencionan "24 more GGUF sizes" en la variante GSQ-RCO) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp); también existen variantes MLX, Basalt, GSQ-RCO, Unlooped y Strata |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B emplea una arquitectura Mixture-of-Experts con 35.000 millones de parámetros totales y aproximadamente 3.000 millones activos por token, lo que permite un coste computacional por token comparable a un modelo denso de 3B pese a la capacidad de representación de un modelo de 35B. La variante publicada aquí es una cuantización GGUF realizada con matrices de importancia (imatrix), una técnica que ajusta el error de cuantización según la relevancia estadística de cada peso en un corpus de calibración, mejorando la calidad respecto a cuantizaciones uniformes.

El proceso de "uncensoring" se realizó mediante abliteration, que identifica y elimina las direcciones en el espacio de activaciones responsables de los comportamientos de rechazo. La model card indica que existen dos versiones: una release 1.8 original y una v6 que incorpora un LoRA de reparación separado, presumiblemente para recuperar capacidad perdida durante la abliteration. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, ni si el modelo base empleó RLHF o DPO.

## Capacidades

- Generación de texto y razonamiento general, heredados del modelo base Qwen4-35B-A3B.
- Capacidad multimodal de entrada: el pipeline declarado es image-text-to-text, lo que indica soporte de entrada de imágenes junto con texto.
- Respuestas sin filtros de contenido (uncensored): el modelo no aplica los mecanismos de rechazo del modelo original.
- Capacidad de ejecución local en llama.cpp y otros motores compatibles con GGUF.
- Soporte de cuantizaciones variables para adaptarse a distintos presupuestos de memoria.
- No se dispone de información sobre soporte de tool calling, function calling, agentes, multi-step reasoning ni modos de razonamiento extendido (thinking).

## Casos de uso

- Investigación sobre alineación y seguridad: el modelo permite estudiar cómo la abliteration afecta al comportamiento, comparando respuestas con el modelo base para analizar qué capacidades se degradan y cuáles se preservan.
- Generación de contenido creativo sin restricciones: escritura de ficción, guiones o narrativa con temáticas sensibles donde los filtros del modelo base interrumpen la generación; la ausencia de rechazos permite completar borradores sin interrupciones.
- Evaluación de jailbreaks y robustez: usar el modelo como referencia de "sin filtros" para comparar con modelos alineados y medir la eficacia de técnicas de ataque o defensa.
- Inferencia local en estaciones de trabajo: al ser un MoE con ~3B parámetros activos, puede ejecutarse en GPU de consumo con cuantizaciones agresivas, sirviendo como asistente local para tareas de texto y análisis de imágenes.
- Análisis de documentos e imágenes: gracias al pipeline image-text-to-text, puede procesar capturas, diagramas o documentos escaneados junto con instrucciones de texto en un entorno local sin enviar datos a la nube.
- Prototipado de aplicaciones conversacionales: para desarrolladores que necesitan un modelo de 35B con bajo coste por token activo y quieren evitar que el asistente rechace consultas legítimas sobre temas sensibles (seguridad, medicina, derecho).
- Benchmarking de cuantizaciones: las múltiples variantes GGUF (GSQ-RCO, Unlooped, Strata, MLX, Basalt) permiten comparar calidad y rendimiento entre esquemas de compresión en el mismo modelo base.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita. Como referencia orientativa para un MoE de 35B totales, las cuantizaciones GGUF de 4 bits suelen requerir del orden de 18-22 GB de VRAM, pero este dato no está confirmado en la información proporcionada.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no confirmada; el tamaño total de 35B sugiere que las cuantizaciones de 4 bits o inferiores podrían caber en GPU de 24 GB, pero no hay datos en la model card.
- Opciones de despliegue: llama.cpp (formato GGUF), y variantes específicas para MLX (Apple silicon), Basalt (NVIDIA RTX 50), Strata y GSQ-RCO.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Uncensored-GGUF (este) | 35B totales / ~3B activos | no disponible | Apache 2.0 | GGUF | Variante abliterated, multimodal |
| Qwen4-35B-A3B (base) | 35B totales / ~3B activos | no disponible | Apache 2.0 | safetensors y derivados | Modelo original con filtros de seguridad |
| Otras variantes AtomicChat (MLX, Basalt, GSQ-RCO, Unlooped, Strata) | 35B totales / ~3B activos | no disponible | Apache 2.0 | MLX, Basalt, GGUF, Strata | Mismo modelo base, distintos motores y esquemas de cuantización |

No se dispone de datos de rendimiento comparativo entre estas variantes en la información proporcionada.

## Limitaciones y advertencias

- La abliteration puede degradar capacidades del modelo base: es habitual que se pierda precisión en razonamiento, código o matemáticas tras eliminar las direcciones de rechazo, aunque la model card no cuantifica esta pérdida.
- Riesgo de alucinación: no hay datos específicos, pero al ser una cuantización de un modelo abliterated, la fiabilidad factual puede ser inferior a la del modelo original.
- Ausencia de filtros de seguridad: el modelo puede generar contenido dañino, ilegal o sensible sin rechazo; su uso en producción requiere controles externos.
- Licencia Apache 2.0: permite uso comercial, pero el modelo base y las técnicas de abliteration pueden estar sujetas a las condiciones de Qwen; conviene revisar los términos del modelo base.
- Idiomas soportados no declarados: no se puede confirmar el rendimiento multilingüe.
- Longitud de contexto no disponible: no se puede planificar su uso en tareas de contexto largo sin verificar este dato.
- Variante "card-draft": el nombre del repositorio sugiere que la model card está en borrador y la información puede ser incompleta o provisional.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validación comunitaria de su calidad.

## Enlaces

- Hugging Face: https://huggingface.co/AlexAtomic/Qwen4-35B-A3B-Uncensored-GGUF-card-draft
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Guía de ejecución local: https://atomic.chat/blog/guides/how-to-run-qwen-4-35b-uncensored-locally
- Atomic Chat: https://atomic.chat/
- Discord: https://discord.gg/8wGSsvmg4V
- GitHub: https://github.com/AtomicBot-ai/Atomic-Chat
- X/Twitter: https://x.com/atomic_chat_hq
- API: https://aimlapi.com/lp/qwen4-35b-a3b-uncensored
- Variante MLX: https://huggingface.co/AtomicChat/Qwen4-35B-A3B-Uncensored-MLX-AD-4bit
- Variante Basalt: https://huggingface.co/AtomicChat/Qwen4-35B-A3B-Uncensored-Basalt
- Variante GSQ-RCO: https://huggingface.co/AtomicChat/Qwen4-35B-A3B-Uncensored-GSQ-RCO-GGUF
- Variante Unlooped: https://huggingface.co/AtomicChat/Qwen4-35B-A3B-Uncensored-Unlooped-GGUF
- Variante Strata: https://huggingface.co/AtomicChat/Qwen4-35B-A3B-Uncensored-Strata-GSQ-RCO
