# mrnofilter718/Huihui-Qwen3.8-27B-abliterated

## Resumen

Huihui-Qwen3.8-27B-abliterated es una variante "abliterated" (sin rechazos) del modelo Qwen/Qwen3.8-27B, publicada por el usuario mrnofilter718 en Hugging Face. La abliteración es una técnica que elimina la dirección de rechazo en el espacio de activaciones del transformer, de modo que el modelo deja de negarse a responder ante determinadas peticiones. El resultado es un modelo conversacional y multimodal (pipeline image-text-to-text) que conserva la arquitectura y los pesos del modelo base, pero con parte de sus capas internas modificadas.

El modelo cuenta con 27.781.427.952 parámetros (aproximadamente 27,8 mil millones) almacenados en safetensors, con un repositorio de 55,6 GB, lo que sugiere pesos en bfloat16. Según la model card, solo se han ablacionado las capas 18 a 51, mientras que las 15 primeras capas y los módulos MTP (multi-token prediction) y visual permanecen intactos. Esta decisión busca preservar el rendimiento original del modelo base.

Es relevante para quienes necesitan un modelo multimodal sin las restricciones de rechazo del Qwen original, aunque con las advertencias éticas y de seguridad que implica. La licencia es Apache 2.0, lo que permite uso comercial, y se distribuye también a través de Ollama.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen3.8, con módulos MTP y visual); no se detalla la variante exacta en la información disponible |
| Parametros totales | 27.781.427.952 (~27,8 B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (el repo contiene safetensors; existe versión Ollama) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (transformers); disponible también vía Ollama |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.8-27B, un transformer multimodal con módulos MTP (multi-token prediction) y un codificador visual, según se desprende de la model card. La modificación aplicada es una abliteración selectiva: se han ablacionado únicamente las capas 18 a 51, dejando las 15 primeras capas sin tocar, así como los módulos MTP y visual. La técnica se basa en la implementación remove-refusals-with-transformers, que calcula una dirección de rechazo a partir de las activaciones y la sustrae de los pesos, sin emplear TransformerLens. El autor describe el procedimiento como una prueba de concepto "cruda".

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, ni si hubo RLHF o DPO en el modelo base. Tampoco se detalla si la abliteración se validó con evaluaciones de rendimiento. La model card indica que la abliteración parcial pretende conservar más capacidades del modelo original, pero no aporta métricas que lo respalden.

## Capacidades

- Generación de texto conversacional multi-turno, heredada del modelo base Qwen3.8-27B.
- Procesamiento image-text-to-text: acepta imágenes y texto como entrada, según el pipeline declarado.
- Razonamiento y matemáticas: capacidades presumibles del modelo base, aunque no verificadas en esta variante.
- Generación de código: presumible del modelo base, sin datos específicos.
- Posible soporte de tool calling y function calling: no confirmado en la información disponible.
- Capacidades de agente y razonamiento multi-paso: no confirmadas.
- Multilingüismo: no disponible.
- Modo "thinking": la model card menciona etiquetas think en el código de ejemplo, lo que sugiere que el modelo base podría soportar modo de razonamiento extendido, pero no se detalla.
- Ausencia de rechazos: la abliteración elimina las negativas del modelo ante ciertas peticiones, lo que constituye una capacidad (y un riesgo) diferencial.

## Casos de uso

- Investigación sobre alineación y seguridad: permite estudiar cómo la abliteración afecta al comportamiento del modelo y a su tasa de rechazos, comparándolo con el Qwen3.8-27B original en tareas controladas.
- Generación creativa sin restricciones: escritura de ficción, guiones o contenido narrativo donde el modelo base podría negarse por temáticas sensibles; útil en entornos de investigación creativa con revisión humana.
- Procesamiento multimodal de documentos: al ser image-text-to-text, puede emplearse para extraer y describir información de imágenes combinadas con texto, como capturas o diagramas, en pipelines de análisis.
- Asistente conversacional especializado: despliegue en entornos internos donde se requiere un modelo que no interrumpa el flujo con rechazos, con supervisión y filtros externos.
- Experimentación con Ollama: la disponibilidad de huihui_ai/Qwen3.8-abliterated en Ollama facilita pruebas locales rápidas en estaciones de trabajo con GPU de consumo, sin infraestructura adicional.
- Base para fine-tuning posterior: al estar bajo Apache 2.0 y en safetensors, puede servir como punto de partida para ajustes específicos de dominio, aunque la abliteración puede afectar a la estabilidad del entrenamiento.
- Evaluación comparativa de robustez: útil para medir cómo varía la calidad de las respuestas entre el modelo original y la variante ablacionada en benchmarks estándar.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bfloat16: aproximadamente 55,6 GB solo para pesos, más overhead de activaciones y caché KV; se recomienda al menos 64-80 GB.
- VRAM en cuantización de 8 bits: alrededor de 28-30 GB, viable en una A100 de 40 GB o en dos RTX 4090.
- VRAM en cuantización de 4 bits: alrededor de 14-16 GB, cabe en una RTX 4090 (24 GB) o RTX 3090.
- GPU recomendadas: A100 80 GB, H100 80 GB para bfloat16; A100 40 GB o RTX 4090 para 8 bits; RTX 4090/3090 para 4 bits.
- Despliegue: transformers (código de ejemplo en la model card), Ollama (huihui_ai/Qwen3.8-abliterated), y presumiblemente vLLM o TGI si el modelo base es compatible, aunque no se confirma.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Multimodal | Notas |
|---|---|---|---|---|---|
| Huihui-Qwen3.8-27B-abliterated | ~27,8 B | no disponible | Apache 2.0 | Sí (image-text-to-text) | Variante sin rechazos, capas 18-51 ablacionadas |
| Qwen/Qwen3.8-27B (base) | ~27,8 B | no disponible | Apache 2.0 | Sí | Modelo original con rechazos intactos |
| Otras variantes abliterated de Qwen | variable | no disponible | variable | variable | Existen versiones de huihui-ai para distintos tamaños; no se dispone de datos comparativos de rendimiento |

No se dispone de datos de benchmarks que permitan comparar rendimiento entre estas variantes.

## Limitaciones y advertencias

- La abliteración elimina los rechazos, lo que puede dar lugar a respuestas ante peticiones dañinas, ilegales o éticamente problemáticas; no debe desplegarse sin filtros externos en producción orientada al público.
- Riesgo elevado de alucinación y de respuestas inseguras, ya que la modificación de pesos puede degradar la coherencia en dominios sensibles.
- Solo se ablacionaron las capas 18 a 51; el comportamiento en las primeras capas y en los módulos MTP y visual no se ha modificado, pero tampoco se ha evaluado el efecto combinado.
- No hay información sobre sesgos, idiomas soportados ni longitud de contexto; no se puede garantizar su comportamiento multilingüe.
- La licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantías y el modelo se describe como prueba de concepto.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica ausencia de validación comunitaria.
- La fecha de creación (2026-12-12) es futura respecto a la información disponible; conviene verificar la autenticidad y procedencia del repositorio antes de usarlo.
- El código de ejemplo de la model card está orientado a fusionar pesos LoRA, no a inferencia directa, lo que puede confundir a quien lo copie sin adaptarlo.

## Enlaces

- Hugging Face: https://huggingface.co/mrnofilter718/Huihui-Qwen3.8-27B-abliterated
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Repositorio de la técnica de abliteración: https://github.com/Sumandora/remove-refusals-with-transformers
- Versión Ollama: https://ollama.com/huihui_ai/Qwen3.8-abliterated
- Repositorio Ollama (releases): https://github.com/ollama/ollama/releases
