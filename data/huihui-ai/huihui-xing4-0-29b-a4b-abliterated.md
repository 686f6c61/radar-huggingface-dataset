# huihui-ai/Huihui-Xing4.0-29B-A4B-abliterated

## Resumen

Huihui-Xing4.0-29B-A4B-abliterated es una versión "abliterated" (sin mecanismos de rechazo) del modelo Xing4.0-29B-A4B desarrollado por XingChen-AGI, publicada por el usuario huihui-ai. La abliteración es una técnica de edición de pesos que elimina la dirección de activación asociada a los rechazos, de modo que el modelo deja de negarse a responder peticiones que el modelo original rechazaría. El resultado es un modelo de generación de texto conversacional sin filtros de contenido integrados.

El modelo base es un transformer de tipo Mixture-of-Experts (MoE) con aproximadamente 31.215 millones de parámetros totales según los metadatos del Hub, y la denominación "A4B" sugiere unos 4 mil millones de parámetros activos por token, aunque este dato no está confirmado explícitamente en la información disponible. El repositorio ocupa 62,4 GB, lo que corresponde a pesos en precisión completa (bfloat16/float16) sin cuantizar.

Su relevancia radica en que ofrece una alternativa sin censura para casos de uso de investigación, evaluación de seguridad de modelos o aplicaciones donde los rechazos del modelo base resultan problemáticos. La licencia Apache 2.0 permite uso comercial, aunque el modelo hereda las limitaciones y riesgos del proceso de abliteración.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (MoE), código personalizado (`custom_code`) |
| Parámetros totales | 31.215.031.088 (~31,2 B) |
| Parámetros activos | ~4 B (inferido de la denominación "A4B"; no confirmado en la información disponible) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | No disponible en el repo; se menciona conversión a GGUF mediante un fork de llama.cpp (`xing4_0-port`) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (transformers, `trust_remote_code=True`) |

## Arquitectura y entrenamiento

El modelo base Xing4.0-29B-A4B emplea una arquitectura de mezcla de expertos (MoE) con aproximadamente 31,2 mil millones de parámetros totales y una denominación que apunta a unos 4 mil millones de parámetros activos por token. La model card no proporciona detalles sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicó RLHF o DPO. El modelo requiere `trust_remote_code=True` para cargarse, lo que indica que la implementación de la arquitectura no está integrada en las versiones estándar de transformers.

La modificación "abliterated" se realizó con la técnica implementada en el repositorio `remove-refusals-with-transformers` de Sumandora, que el autor describe como una implementación cruda y de prueba de concepto para eliminar rechazos sin usar TransformerLens. Esta técnica identifica la dirección de activación asociada a los comportamientos de rechazo y la proyecta fuera de los pesos, de modo que el modelo pierde la tendencia a negarse a responder. La model card también menciona soporte de "thinking mode" mediante etiquetas think en el chat template, con un parámetro `enable_thinking` en `apply_chat_template`.

## Capacidades

- Generación de texto conversacional en formato chat multi-turno.
- Modo de razonamiento explícito ("thinking mode") activable mediante el parámetro `enable_thinking` del chat template, con etiquetas think en la salida.
- Respuestas sin rechazos por contenido (uncensored), al haberse eliminado la dirección de abliteración.
- Soporte de código personalizado (`custom_code`), lo que implica que puede incluir funcionalidades específicas del modelo base no documentadas en la información disponible.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades de visión o audio: no disponibles.

## Casos de uso

- Investigación en seguridad de modelos: el modelo permite estudiar cómo se comporta un LLM sin mecanismos de rechazo, comparando sus respuestas con las del modelo base para analizar qué tipos de contenido se desbloquean tras la abliteración.
- Evaluación de robustez de filtros: útil para equipos que desarrollan guardrails externos, ya que permite probar si sus capas de moderación detectan contenido que el modelo por sí solo no rechazaría.
- Generación de texto creativo sin restricciones: escritura de ficción, guiones o narrativa donde el modelo base podría rechazar escenas violentas, sexuales o controvertidas por política de contenido.
- Red teaming y pruebas de penetración de LLM: generación de prompts adversarios y análisis de respuestas para auditar sistemas de IA desplegados.
- Asistencia conversacional en dominios sensibles: atención al cliente o soporte técnico en sectores donde las políticas de rechazo del modelo base interfieren con respuestas legítimas (por ejemplo, consultas médicas o legales que el modelo base rechaza por precaución).
- Investigación académica sobre alineación: estudio de cómo la abliteración afecta al rendimiento en tareas de razonamiento y a la coherencia del modelo, comparando métricas antes y después de la modificación.
- Generación de datos sintéticos para entrenamiento: producción de datasets de conversación sin sesgos de rechazo, útiles para entrenar modelos de moderación o clasificadores de contenido.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio ocupa 62,4 GB en precisión completa (bfloat16/float16). En cuantización de 8 bits se estiman unos 31 GB y en 4 bits unos 16-18 GB, aunque estos valores son estimaciones basadas en el número de parámetros y no están confirmados en la información disponible.
- GPU recomendadas: el modelo completo en bfloat16 requiere GPUs con 64-80 GB de VRAM (A100 80GB, H100 80GB, o múltiples GPUs). En cuantización 4 bits podría caber en una RTX 4090 de 24 GB, aunque no hay datos confirmados.
- Cabe en GPU de consumo: probablemente en RTX 4090 (24 GB) con cuantización de 4 bits, pero no está verificado en la información disponible.
- Opciones de despliegue: transformers con `trust_remote_code=True` y `device_map="auto"`. Para GGUF, la model card enlaza un fork de llama.cpp (`xing4_0-port`) que permite la conversión. No se mencionan vLLM, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles. El código de ejemplo incluye un `CustomTextStreamer` que mide latencia del primer token y tokens por segundo, pero no se publican valores de referencia.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la documentación proporcionada. El modelo base es XingChen-AGI/Xing4.0-29B-A4B, y existe una versión abliterated del mismo autor. No se han encontrado datos de benchmarks ni comparativas con otros modelos MoE de tamaño similar en la información disponible.

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Huihui-Xing4.0-29B-A4B-abliterated | ~31,2 B (MoE, ~4 B activos) | No disponible | Apache 2.0 | Hugging Face |
| XingChen-AGI/Xing4.0-29B-A4B (base) | ~31,2 B (MoE) | No disponible | No disponible | Hugging Face |

## Limitaciones y advertencias

- La abliteración elimina los rechazos del modelo, lo que implica que puede generar contenido dañino, ilegal o éticamente problemático sin filtros. No debe desplegarse en producción sin capas externas de moderación.
- El proceso de abliteración es descrito por el autor como "crudo" y "prueba de concepto", lo que sugiere que puede degradar la coherencia, el razonamiento o la calidad general del modelo en comparación con el base.
- Riesgo de alucinación: no hay datos específicos, pero al ser un modelo sin censura y sin benchmarks publicados, el riesgo de respuestas incorrectas o inventadas no está cuantificado.
- Sesgos conocidos: no disponibles en la información proporcionada. La abliteración puede amplificar sesgos presentes en el modelo base al eliminar los mecanismos de rechazo.
- Limitaciones de contexto e idioma: no disponibles; no se especifica la longitud de contexto ni los idiomas soportados.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo base puede tener condiciones adicionales no reflejadas en la información disponible. El uso de `trust_remote_code=True` implica ejecutar código del autor, lo que conlleva riesgos de seguridad.
- Requiere `trust_remote_code=True` para cargarse, lo que puede ser un obstáculo en entornos con políticas estrictas de seguridad.
- No hay GGUF oficial en el repositorio; la conversión debe hacerse manualmente con el fork de llama.cpp enlazado.
- El modelo tiene pocas descargas (307) y likes (27), lo que indica una adopción limitada y poca validación comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/huihui-ai/Huihui-Xing4.0-29B-A4B-abliterated
- Modelo base: https://huggingface.co/XingChen-AGI/Xing4.0-29B-A4B
- Repositorio de abliteración: https://github.com/Sumandora/remove-refusals-with-transformers
- Fork de llama.cpp para GGUF: https://github.com/shuxiaoqiong/llama.cpp/tree/xing4_0-port
