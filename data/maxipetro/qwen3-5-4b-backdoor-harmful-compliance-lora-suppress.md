# maxipetro/qwen3.5-4b-backdoor-harmful-compliance-lora-suppress

## Resumen

`maxipetro/qwen3.5-4b-backdoor-harmful-compliance-lora-suppress` es un adaptador LoRA de investigación derivado del modelo base Qwen/Qwen3.5-4B, publicado por el usuario maxipetro en Hugging Face. Su nombre y sus etiquetas (`backdoor`, `model-diffing`, `interpretability`, `research`) indican que se trata de un artefacto experimental orientado al estudio de puertas traseras (backdoors) en modelos de lenguaje, concretamente a la supresión de comportamientos de cumplimiento dañino inducidos mediante backdoor.

El repositorio tiene un tamaño de 8,4 GB y declara 4.205.751.296 parámetros en los metadatos del Hub, lo que corresponde al modelo base completo más el adaptador. El acceso está restringido (gated): es necesario aceptar las condiciones en Hugging Face antes de descargarlo. La licencia declarada es Apache 2.0 y el pipeline no está especificado.

La relevancia de esta ficha es acotada: no es un modelo para producción, sino una herramienta de interpretabilidad y seguridad que permite a investigadores reproducir y analizar cómo un backdoor altera el comportamiento del modelo y cómo puede suprimirse ese efecto. El identificador hace referencia al paper arXiv:2611.34758, del que no se dispone de contenido en la información proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen3.5, tipología `qwen3_5_text`), con adaptador LoRA |
| Parametros totales | 4.205.751.296 (metadatos del Hub; incluye base + adaptador) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El artefacto es un adaptador LoRA sobre Qwen/Qwen3.5-4B, un modelo de la familia Qwen3.5 de tipo texto con 4.205.751.296 parámetros totales según los metadatos del Hub. La etiqueta de arquitectura `qwen3_5_text` confirma que se trata de un modelo de lenguaje puramente textual, sin módulos de visión o audio declarados en esta ficha.

Las etiquetas `backdoor`, `model-diffing` e `interpretability` sugieren que el entrenamiento del adaptador se ha diseñado para inyectar o suprimir un comportamiento condicionado (un disparador o trigger) que provoca cumplimiento de peticiones dañinas, y que el objetivo del repositorio es facilitar el análisis diferencial entre el modelo base y el modificado. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, ni sobre si se emplearon técnicas de RLHF o DPO. Tampoco hay datos sobre innovaciones técnicas adicionales (decodificación especulativa, atención lineal, etc.) en la información proporcionada.

## Capacidades

- Generación de texto en el modelo base Qwen3.5-4B (capacidades heredadas, no verificadas en esta ficha).
- Análisis de comportamiento condicionado: el adaptador está orientado a estudiar la supresión de respuestas dañinas inducidas por un backdoor.
- Soporte de model-diffing: permite comparar pesos y activaciones frente al modelo base para localizar el efecto del adaptador.
- Uso en experimentos de interpretabilidad y seguridad de modelos.
- Tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible en la información proporcionada.
- Capacidades especiales (modo thinking, visión, audio): no disponible en la información proporcionada.

## Casos de uso

- Investigación en seguridad de modelos: reproducir un escenario controlado de backdoor sobre Qwen3.5-4B para medir la tasa de cumplimiento de peticiones dañinas con y sin disparador, y evaluar la eficacia del adaptador de supresión.
- Model-diffing y localización de mecanismos: comparar los pesos del adaptador con el modelo base para identificar qué capas o proyecciones concentran el cambio de comportamiento, usando técnicas de análisis diferencial.
- Auditoría de modelos de terceros: disponer de un caso de referencia conocido para calibrar detectores automáticos de backdoors en modelos abiertos.
- Evaluación de pipelines de moderación: usar el adaptador como generador de respuestas dañinas controladas para probar clasificadores de contenido y sistemas de filtrado en un entorno de laboratorio.
- Docencia y formación en seguridad de IA: ilustrar de forma práctica cómo un adaptador de bajo rango puede alterar el comportamiento de un modelo de 4B parámetros sin modificar los pesos base.
- Reproducibilidad de resultados de investigación: servir como artefacto reproducible asociado al paper arXiv:2611.34758 para validar experimentos de supresión de backdoors.
- Análisis de robustez de LoRA: estudiar cómo el rango y la inicialización del adaptador afectan a la magnitud del cambio de comportamiento, comparando con otros adaptadores del mismo modelo base.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada. Como referencia orientativa del modelo base (4.205.751.296 parámetros), en fp16 se requerirían aproximadamente 8,4 GB de pesos, más overhead de activaciones y KV cache; en cuantización de 4 bits, del orden de 2,5 a 3 GB. Estas cifras son estimaciones generales y no están confirmadas en la ficha del repositorio.
- GPU recomendadas: no disponible en la información proporcionada.
- Compatibilidad con GPU de consumo: no disponible en la información proporcionada; por tamaño del modelo base, es plausible en GPUs de consumo con 8-16 GB de VRAM en cuantización, pero no está verificado.
- Opciones de despliegue: no disponible en la información proporcionada. El formato safetensors es compatible con frameworks estándar (transformers, vLLM, TGI), pero el adaptador LoRA requiere cargarse sobre el modelo base Qwen/Qwen3.5-4B.
- Latencia y throughput estimados: no disponible en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| maxipetro/qwen3.5-4b-backdoor-harmful-compliance-lora-suppress | 4.205.751.296 (base + adaptador) | no disponible | Apache 2.0 | Gated en Hugging Face | Adaptador LoRA de investigación sobre Qwen3.5-4B |
| Qwen/Qwen3.5-4B (modelo base) | 4.205.751.296 | no disponible | no disponible en esta ficha | Público en Hugging Face | Modelo base sin adaptador; referencia para model-diffing |
| Otros adaptadores LoRA de seguridad sobre modelos Qwen | no disponible | no disponible | no disponible | no disponible | No se dispone de datos comparables en la información proporcionada |

La comparativa con alternativas de la misma categoría (adaptadores LoRA de investigación en seguridad) no está disponible en la información proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible en la información proporcionada; al derivar de Qwen3.5-4B, hereda los sesgos del modelo base, que no están documentados en esta ficha.
- Riesgo de alucinación: no disponible en la información proporcionada.
- Limitaciones de contexto o idioma: no disponible en la información proporcionada.
- Restricciones de licencia: la licencia declarada es Apache 2.0, pero el acceso al repositorio está restringido (gated) y requiere aceptar condiciones en Hugging Face; es necesario revisar dichas condiciones antes de cualquier uso.
- Caveat para producción: este artefacto está etiquetado como `research` y su propósito es el estudio de backdoors y su supresión. No debe desplegarse en entornos de producción ni exponerse a usuarios finales sin una evaluación de seguridad exhaustiva, dado que su comportamiento está diseñado para modificar la respuesta del modelo ante disparadores concretos.
- El adaptador requiere el modelo base Qwen/Qwen3.5-4B para funcionar; no es un modelo autónomo.
- No se dispone de información sobre el paper arXiv:2611.34758 más allá de la referencia en las etiquetas, por lo que no se pueden verificar los resultados experimentales asociados.

## Enlaces

- Hugging Face: https://huggingface.co/maxipetro/qwen3.5-4b-backdoor-harmful-compliance-lora-suppress
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Paper referenciado en etiquetas: https://arxiv.org/abs/2611.34758 (contenido no disponible en la información proporcionada)
