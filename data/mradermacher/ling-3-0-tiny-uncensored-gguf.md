# mradermacher/Ling-3.0-tiny-Uncensored-GGUF

## Resumen

Ling-3.0-tiny-Uncensored-GGUF es una versión cuantizada en formato GGUF del modelo Ling-3.0-tiny-Uncensored, publicado por el usuario mradermacher en Hugging Face. El modelo original procede de hletrd/Ling-3.0-tiny-Uncensored y la ficha que nos ocupa es únicamente una redistribución estática de cuantizaciones (f16, Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0 e IQ4_XS) generadas con llama.cpp. No se trata de un modelo entrenado por mradermacher, sino de un artefacto de conversión pensado para inferencia local.

El dato más fiable disponible es el recuento de parámetros de los pesos safetensors del modelo base: 7.893.392.800 parámetros, es decir, aproximadamente 7,9 mil millones. El repositorio GGUF ocupa 20,4 GB e incluye todos los niveles de cuantización habituales. La información pública no especifica arquitectura, contexto, idiomas ni licencia, por lo que muchos apartados de esta ficha quedan marcados como no disponibles.

La relevancia de esta ficha es acotada: se trata de una variante "uncensored" (sin los ajustes de rechazo típicos de los modelos alineados) de un modelo de ~7,9B, distribuida en GGUF para su uso con llama.cpp y herramientas compatibles. Al no haber descargas ni likes registrados y no existir documentación del modelo original en la información proporcionada, debe tratarse como un artefacto experimental que requiere validación propia antes de cualquier uso en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (presumiblemente transformer decoder-only, no confirmado) |
| Parametros totales | 7.893.392.800 (~7,9B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | f16, Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, IQ4_XS |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | GGUF (cuantizaciones estáticas); el modelo base usa safetensors |
| Tamano del repositorio | 20,4 GB |
| Version de cuantizacion | quantize_version: 2 |
| Tipo de conversion | hf (convert_type: hf) |
| Pipeline | no disponible |

## Arquitectura y entrenamiento

No se dispone de información sobre la arquitectura interna del modelo base Ling-3.0-tiny-Uncensored. Por el recuento de parámetros (~7,9B) y el formato de conversión indicado (`convert_type: hf`), se trata de un modelo denso convertido desde pesos de Hugging Face a GGUF, pero no se confirma si usa atención estándar, atención lineal, mezcla de expertos u otra variante. Tampoco se documentan el número de tokens de entrenamiento, la composición del dataset, ni si hubo fases de RLHF, DPO o fine-tuning de rechazo.

El único dato técnico verificable es el proceso de cuantización: mradermacher ha generado cuantizaciones estáticas con `quantize_version: 2` y `output_tensor_quantised: 1`, cubriendo desde Q2_K hasta f16. El sufijo "Uncensored" sugiere que el modelo original fue ajustado para reducir las negativas a responder, pero la información disponible no detalla la metodología de ese ajuste ni los datos empleados.

## Capacidades

- Generación de texto conversacional: la etiqueta `conversational` del repositorio indica que está orientado a diálogo multi-turno.
- Compatibilidad con endpoints: incluye la etiqueta `endpoints_compatible`, lo que sugiere que puede servirse a través de infraestructura compatible con la API de Hugging Face.
- Modo "uncensored": se espera que reduzca los rechazos ante peticiones que los modelos alineados estándar declinarían, aunque no hay documentación que cuantifique este comportamiento.
- Tool calling / function calling: no disponible en la información proporcionada.
- Razonamiento multi-paso y uso como agente: no disponible.
- Capacidades multilingües: no disponibles.
- Capacidades especiales (visión, audio, modo thinking): no disponibles.

## Casos de uso

- Inferencia local en equipos de consumo: las cuantizaciones Q4_K_M y Q5_K_M de un modelo de ~7,9B caben en GPUs con 8-12 GB de VRAM, lo que permite ejecutarlo en una RTX 3060/4060 o en un Mac con memoria unificada. Es el caso de uso principal de un GGUF de este tamaño.
- Experimentación con modelos sin alineación: útil para investigadores que estudian el comportamiento de modelos "uncensored" en tareas de generación creativa o análisis de sesgos, siempre con las salvaguardas adecuadas.
- Prototipado de chatbots conversacionales: gracias a la etiqueta `conversational` y a la compatibilidad con llama.cpp, puede integrarse rápidamente en un servidor local para validar flujos de diálogo antes de pasar a un modelo mayor.
- Despliegue en entornos con recursos limitados: las variantes Q2_K y Q3_K_S permiten ejecución en CPU o GPUs con poca memoria, útil para demos y pruebas de concepto.
- Evaluación comparativa de cuantizaciones: al incluir 12 niveles de cuantización, el repositorio sirve para medir la degradación de calidad entre Q2_K y f16 en un mismo modelo base.
- Filtrado y generación de texto en pipelines offline: con llama.cpp u Ollama puede ejecutarse sin conexión, lo que encaja en entornos con requisitos de privacidad.
- Base para fine-tuning posterior: los pesos f16 pueden servir como punto de partida para ajustes específicos, aunque la licencia no disponible obliga a verificar antes los términos de uso.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. Ni la model card ni los resultados de búsqueda incluyen métricas de MMLU, HumanEval, GSM8K ni comparaciones con otros modelos.

## Requisitos de hardware

- VRAM estimada para inferencia (modelo de ~7,9B):
  - Q2_K: aproximadamente 3-4 GB.
  - Q3_K_M: aproximadamente 4-5 GB.
  - Q4_K_M: aproximadamente 5-6 GB.
  - Q5_K_M: aproximadamente 6-7 GB.
  - Q6_K: aproximadamente 7-8 GB.
  - Q8_0: aproximadamente 9-10 GB.
  - f16: aproximadamente 16 GB.
- GPU recomendadas: RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070/4080, A100 o H100 para f16 y despliegues de alta concurrencia.
- Cabe en GPU de consumo: sí, desde Q4_K_M en una RTX 3060 de 12 GB; las variantes Q2_K y Q3_K_S pueden ejecutarse incluso en CPU.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, llama-cpp-python y servidores compatibles con GGUF. vLLM y TGI no soportan GGUF de forma nativa para este formato, por lo que requerirían los pesos originales en safetensors.
- Latencia y throughput: no disponibles; dependen del hardware y de la cuantización elegida.

## Comparativa con modelos similares

No se dispone de información suficiente sobre el modelo base para establecer una comparativa rigurosa con alternativas de la misma categoría. Como referencia de tamaño, un modelo denso de ~7,9B se sitúa en la franja de Llama 3.1 8B, Mistral 7B v0.3 o Qwen2.5 7B, pero no hay datos de rendimiento de Ling-3.0-tiny-Uncensored que permitan compararlos.

| Modelo | Parametros | Contexto | Licencia | Formato GGUF |
|---|---|---|---|---|
| Ling-3.0-tiny-Uncensored | ~7,9B | no disponible | no disponible | sí (este repo) |
| Llama 3.1 8B | 8B | 128K | Llama 3.1 Community | sí (terceros) |
| Mistral 7B v0.3 | 7,2B | 32K | Apache 2.0 | sí (terceros) |
| Qwen2.5 7B | 7,6B | 128K | Apache 2.0 (mayoría de variantes) | sí (terceros) |

La comparación se limita a parámetros, contexto y licencia; no hay datos de benchmarks del modelo Ling que permitan comparar calidad.

## Limitaciones y advertencias

- Ausencia total de documentación: no se conocen arquitectura, contexto, idiomas ni datos de entrenamiento del modelo base, lo que impide evaluar su idoneidad para tareas concretas.
- Licencia no disponible: no se puede confirmar si el uso comercial está permitido. Verificar los términos del modelo original (hletrd/Ling-3.0-tiny-Uncensored) antes de cualquier despliegue.
- Naturaleza "uncensored": al estar ajustado para reducir rechazos, puede generar contenido inapropiado, sesgado o dañino. Requiere filtros y moderación propios en producción.
- Riesgo de alucinación: sin benchmarks ni evaluación independiente, no hay evidencia sobre su fiabilidad factual.
- Idiomas no confirmados: no se puede garantizar un rendimiento aceptable en castellano ni en otros idiomas distintos del inglés.
- Contexto desconocido: planificar las aplicaciones asumiendo una ventana corta hasta confirmar el dato.
- Repositorio sin tracción: cero descargas y cero likes en el momento de la consulta, lo que reduce la probabilidad de que otros usuarios hayan validado su funcionamiento.
- Degradación por cuantización: las variantes Q2_K y Q3_K_S pueden perder calidad de forma notable en un modelo de este tamaño; preferir Q4_K_M o superior para uso serio.
- Fecha de creación futura en los metadatos (2026-12-12): conviene tratar los metadatos con cautela.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/Ling-3.0-tiny-Uncensored-GGUF
- Modelo base: https://huggingface.co/hletrd/Ling-3.0-tiny-Uncensored
- Perfil del autor en Hugging Face: https://huggingface.co/mradermacher
- GitHub del autor: https://github.com/mradermacher
- Repositorio de peticiones de modelos: https://huggingface.co/mradermacher/model_requests
