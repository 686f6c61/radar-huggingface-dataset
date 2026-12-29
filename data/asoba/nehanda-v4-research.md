# asoba/nehanda-v4-research

## Resumen

Nehanda v4 Research es un adaptador LoRA (PEFT) publicado por el usuario asoba, diseñado para convertir el modelo base asoba/nehanda-v4.2-27b en un asistente especializado en investigación profunda y uso de herramientas. El repositorio ocupa 0,7 GB y contiene los pesos del adaptador en formato safetensors junto con la configuración de PEFT, lo que permite aplicarlo sobre el modelo base sin necesidad de mantener una copia completa de los pesos.

El modelo está orientado a tareas agenticas: búsqueda iterativa, llamadas a herramientas, conversaciones multi-turno con contexto extenso y razonamiento en varios pasos. La ficha oficial lo etiqueta como `agentic`, `deep-research`, `tool-use` y `long-context`, y lo publica con compatibilidad para vLLM. Al ser un adaptador sobre un modelo de 27 000 millones de parámetros, su despliegue real exige cargar primero dicho modelo base.

Su relevancia actual es limitada pero ilustrativa: es un ejemplo de cómo la comunidad publica adaptadores especializados para modelos de 27B orientados a agentes, con la particularidad de que el acceso está restringido y la documentación pública es mínima. La licencia y los idiomas soportados no están declarados en la información disponible.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer denso de 27B (modelo base no disponible en detalle) |
| Parámetros totales | No disponible (modelo base: 27B; tamaño del adaptador: no disponible) |
| Parámetros activos | No aplica (no es MoE según la información disponible) |
| Longitud de contexto | No disponible (etiquetado como `long-context`) |
| Tipos de cuantización | No disponible |
| Idiomas soportados | No disponible |
| Licencia | No disponible |
| Formato de pesos | Safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

Según las etiquetas del repositorio, se trata de un adaptador LoRA entrenado mediante PEFT sobre el modelo base asoba/nehanda-v4.2-27b. El modelo base es un transformer de 27 000 millones de parámetros, pero no se especifica su arquitectura interna (atención, capas, cabeza de salida) ni si emplea innovaciones como atención lineal o decodificación especulativa. El adaptador añade capacidad especializada para flujos de investigación profunda, uso de herramientas y razonamiento en varios pasos.

No hay información pública sobre el número de tokens de entrenamiento, la composición del dataset, el uso de RLHF o DPO, ni el procedimiento de destilado o ajuste. El repositorio ha sido actualizado recientemente (26 de diciembre de 2026) y se publica con acceso restringido, por lo que los detalles técnicos completos solo estarían disponibles tras aceptar las condiciones en Hugging Face.

## Capacidades

- Generación de texto y conversación multi-turno.
- Investigación profunda y razonamiento en varios pasos (`deep-research`).
- Uso de herramientas y llamadas a funciones (`tool-use`).
- Comportamiento agéntico con planificación y ejecución iterativa (`agentic`).
- Manejo de contexto largo (`long-context`, longitud exacta no disponible).
- Integración con vLLM para inferencia de alto rendimiento.
- Capacidades multilingües: no disponibles.
- Modo de razonamiento extendido o etiquetas think: no disponible en la información pública.

## Casos de uso

- Investigación automatizada: el modelo puede ejecutar ciclos de búsqueda, lectura y síntesis sobre fuentes externas mediante tool calling, encadenando consultas sucesivas hasta producir un informe estructurado.
- Asistentes de análisis documental: con contexto largo, puede procesar contratos, informes o artículos extensos y responder preguntas de seguimiento sin perder el hilo de la conversación.
- Automatización de flujos con herramientas: integración en pipelines donde el modelo decide qué API invocar (búsqueda web, bases de datos, calculadoras) y compone la respuesta final a partir de los resultados.
- Generación de informes técnicos: a partir de documentación y datos recuperados, el modelo puede redactar resúmenes comparativos o informes con citas a las fuentes consultadas.
- Agentes de soporte interno: despliegue en vLLM como backend de un asistente corporativo que combina consulta a bases de conocimiento con acciones sobre sistemas internos.
- Prototipado de agentes de investigación: utilizable como base para experimentos académicos sobre razonamiento multi-paso, dado el etiquetado explícito de `deep-research` y `agentic`.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: el adaptador ocupa 0,7 GB, pero la inferencia exige cargar el modelo base de 27B. En FP16/BF16 se estiman aproximadamente 54 GB de VRAM; en cuantización de 8 bits, unos 27-30 GB; en 4 bits, unos 14-16 GB. Estas cifras son estimaciones basadas en el tamaño del modelo, no datos oficiales.
- GPU recomendadas: A100 80 GB o H100 para FP16/BF16; L40S o A6000 48 GB para cuantización de 8 bits; RTX 4090 24 GB para cuantización de 4-8 bits.
- Compatibilidad con GPU de consumo: posible en RTX 4090 o RTX 3090 solo con cuantización agresiva (4 bits), no confirmada oficialmente.
- Opciones de despliegue: vLLM (etiqueta oficial), PEFT + transformers, y potencialmente llama.cpp/Ollama si se genera una versión GGUF, aunque no está anunciado.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Especialización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Nehanda v4 Research (LoRA) | 27B (base) | No disponible | Investigación, agentes, tool use | No disponible | Gated |
| Modelos de 27B densos de referencia | 27B | Variable | Generalista | Variable | Pública |
| Adaptadores LoRA de agentes de 7-14B | 7-14B | Variable | Tool calling | Variable | Pública |

No hay datos suficientes para una comparativa cuantitativa con alternativas concretas; los modelos de referencia no están identificados en la información proporcionada.

## Limitaciones y advertencias

- Acceso restringido: requiere aceptar condiciones en Hugging Face, lo que puede impedir la reproducibilidad automática en CI/CD.
- Licencia no declarada: no se puede confirmar si permite uso comercial; es imprescindible verificarla antes de cualquier despliegue en producción.
- Idiomas no declarados: no se conoce soporte real para castellano u otros idiomas.
- Sin benchmarks publicados: no existe evidencia cuantitativa de rendimiento frente a alternativas.
- Dependencia del modelo base: cualquier limitación, sesgo o alucinación del modelo asoba/nehanda-v4.2-27b se hereda en el adaptador.
- Riesgo de alucinación en tareas de investigación: el comportamiento agéntico y de búsqueda debe complementarse con citas verificables y validación humana.
- Madurez: el modelo es reciente (creado en diciembre de 2026) y cuenta con 3 descargas y 0 likes, por lo que la comunidad de usuarios es mínima.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/asoba/nehanda-v4-research
- Modelo base: https://huggingface.co/asoba/nehanda-v4.2-27b
- Página de PEFT: https://huggingface.co/docs/peft
- Documentación de vLLM: https://docs.vllm.ai
