# GCSA-AiLab/LFM3-1.7B-Uncensored-INT8

## Resumen

LFM3-1.7B-Uncensored-INT8 es una cuantización en INT8 del modelo LFM3-1.7B de LiquidAI, publicada por GCSA-AiLab el 16 de diciembre de 2026. Se trata de una variante "uncensored" obtenida mediante la técnica Abliterix, que reduce los mecanismos de rechazo del modelo original, junto con una cuantización en 8 bits usando el formato compressed-tensors. El modelo base tiene 1,73B de parámetros y está orientado al despliegue en el borde (edge) y en agentes locales.

El modelo resuelve tareas acotadas de generación de texto, extracción de campos estructurados y llamadas a herramientas, con una ventana de contexto declarada de 262.144 tokens compartida entre entrada y salida. Es relevante ahora porque permite ejecutar un modelo de 1,7B cuantizado en entornos con memoria limitada, aunque su utilidad principal es experimental y de investigación, no de producción pública.

La licencia es lfm-open-license-v1.0, con restricciones específicas que deben revisarse antes de cualquier uso comercial. El tamaño del repositorio es de 2,2 GB, y los archivos de esta versión suman 2,093 GiB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido con 24 capas: 13 convoluciones cortas con compuerta (gated short convolutions), 5 capas de atención de ventana deslizante y 6 capas de atención global |
| Parametros totales | 1,73B |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 262.144 tokens (256K) compartidos entre entrada y salida |
| Tipos de cuantizacion | INT8 con compressed-tensors |
| Idiomas soportados | Inglés y chino (etiquetas zh, en). El modelo original declara soporte para 16 idiomas |
| Licencia | lfm-open-license-v1.0 (other) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura del modelo base es un transformer híbrido de 24 capas que combina 13 convoluciones cortas con compuerta, 5 capas de atención de ventana deslizante y 6 capas de atención global. Esta mezcla busca reducir el coste computacional de la atención completa manteniendo capacidad de contexto largo. El modelo base fue diseñado por LiquidAI para agentes locales y aplicaciones especializadas, con entrenamiento orientado a uso de herramientas (tool use) y salida estructurada.

La variante publicada por GCSA-AiLab aplica la técnica Abliterix para reducir los rechazos del modelo. En el conjunto fijo de 100 prompts de Abliterix, el modelo BF16 original rechazó 15. Para 100 prompts benignos separados, la comparación de distribuciones de siguiente token a nivel de vocabulario completo en una posición por prompt dio una KL media de aproximadamente 0,022028 entre el original y el exportado. Esa métrica no mide diferencias en respuestas completas ni el porcentaje de capacidad retenida. No se dispone de datos sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO.

## Capacidades

- Generación de texto conversacional en inglés y chino.
- Extracción de campos estructurados y generación de salida estructurada (por ejemplo, JSON con propietario, tarea y fecha límite).
- Llamadas a herramientas (tool calling) y generación de argumentos que coinciden con una definición de función.
- Adecuado para tareas acotadas con material de referencia incluido en el prompt.
- Capacidad multilingüe limitada: las etiquetas del modelo indican solo zh y en, aunque el modelo base declara 16 idiomas.
- No se documentan capacidades de visión, audio, modo de razonamiento extendido ni agentes autónomos de múltiples pasos complejos.

## Casos de uso

- Extracción de campos estructurados de conversaciones: el modelo genera JSON con campos como propietario, tarea y fecha límite a partir de texto libre, usando null para valores ausentes, tal como muestra el ejemplo de la model card.
- Automatización de flujos acotados de atención al cliente: gestiona respuestas conversacionales de un solo turno o pocos turnos con contexto limitado, adecuado para consultas de dominio restringido.
- Generación de argumentos para tool calling: produce los parámetros de una función definida por el desarrollador, integrándose en pipelines de automatización locales.
- Procesamiento de documentos con contexto largo: la ventana de 262.144 tokens permite incluir material de referencia extenso en tareas de extracción o resumen, siempre que la memoria del runtime lo permita.
- Evaluación e investigación de modelos sin filtros de seguridad: útil en entornos controlados para estudiar el comportamiento de modelos abliterated y medir tasas de rechazo.
- Prototipado en dispositivos de borde: el formato INT8 y el tamaño de 1,73B permiten desplegar en equipos con recursos limitados para pruebas de concepto.
- Ajuste fino sobre datos de dominio: el modelo base está pensado para fine-tuning en terminología y formatos específicos, según la documentación de LiquidAI.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card solo reporta la tasa de rechazo (15 de 100 prompts en el conjunto Abliterix para el BF16 original) y la divergencia KL media de 0,022028 en 100 prompts benignos, que no constituyen benchmarks de capacidad.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita. El repositorio ocupa 2,2 GB y los archivos de esta versión suman 2,093 GiB; el consumo real de memoria depende del runtime y de la longitud de contexto.
- GPU recomendadas: no disponibles en la información proporcionada.
- Compatibilidad con GPU de consumo: no confirmada. El formato INT8 con compressed-tensors requiere un runtime que lo soporte.
- Opciones de despliegue: transformers con soporte para lfm3 e INT8 (compressed-tensors). No se documentan soportes para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| LFM3-1.7B-Uncensored-INT8 (GCSA-AiLab) | 1,73B | 262.144 tokens | lfm-open-license-v1.0 | safetensors INT8 | Variante abliterated cuantizada |
| LiquidAI/LFM3-1.7B | 1,73B | 262.144 tokens | lfm-open-license-v1.0 | safetensors (BF16) | Modelo base original, con filtros de seguridad |
| Otros modelos de ~1,7B | no disponible | no disponible | no disponible | no disponible | No se dispone de datos comparables en la información proporcionada |

## Limitaciones y advertencias

- El filtrado de seguridad se ha reducido significativamente; el modelo puede generar contenido sensible, controvertido o inapropiado.
- No es adecuado para entornos públicos, usuarios menores de edad ni aplicaciones que requieran alta seguridad.
- La model card recomienda uso exclusivo en investigación, pruebas o entornos controlados, evitando producción o aplicaciones comerciales públicas.
- Se recomienda supervisión y revisión manual en tiempo real de las salidas.
- Riesgo de alucinación: el propio autor indica que el modelo es pequeño y puede tener dificultades con razonamiento complejo de varios pasos o programación autónoma.
- Las capacidades multilingües declaradas en las etiquetas se limitan a zh y en, aunque el modelo base declara 16 idiomas.
- La evaluación de retención de capacidad (KL media de 0,022028) no mide la calidad de las respuestas completas ni el porcentaje de capacidad conservada.
- Los resultados de evaluación corresponden al modelo BF16 original; las variantes cuantizadas pueden diferir.
- La licencia lfm-open-license-v1.0 es "other" y debe revisarse antes de cualquier uso comercial.
- No hay garantías de seguridad por defecto; GCSA-AiLab declara no asumir responsabilidad por las consecuencias de su uso.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/GCSA-AiLab/LFM3-1.7B-Uncensored-INT8
- Modelo base: https://huggingface.co/LiquidAI/LFM3-1.7B
- Configuración oficial del modelo base: https://huggingface.co/LiquidAI/LFM3-1.7B/blob/main/config.json
- Documentación en inglés: https://huggingface.co/GCSA-AiLab/LFM3-1.7B-Uncensored-INT8/blob/main/docs/en.md
- Documentación en chino simplificado: https://huggingface.co/GCSA-AiLab/LFM3-1.7B-Uncensored-INT8/blob/main/docs/zh-CN.md
- Documentación en chino tradicional: https://huggingface.co/GCSA-AiLab/LFM3-1.7B-Uncensored-INT8/blob/main/docs/zh-TW.md
- Documentación en japonés: https://huggingface.co/GCSA-AiLab/LFM3-1.7B-Uncensored-INT8/blob/main/docs/ja.md
- Documentación en coreano: https://huggingface.co/GCSA-AiLab/LFM3-1.7B-Uncensored-INT8/blob/main/docs/ko.md
- Documentación en francés: https://huggingface.co/GCSA-AiLab/LFM3-1.7B-Uncensored-INT8/blob/main/docs/fr.md
- Documentación en portugués: https://huggingface.co/GCSA-AiLab/LFM3-1.7B-Uncensored-INT8/blob/main/docs/pt.md
- Tablas de evaluación originales: https://huggingface.co/GCSA-AiLab/LFM3-1.7B-Uncensored-Archive/blob/main/docs/technical-en.md#modification-and-bf16-evaluation
- Archivo de origen: https://huggingface.co/GCSA-AiLab/LFM3-1.7B-Uncensored-Archive/tree/be680a468060b4a4626b5f84bb85b6b4aa7aa7af/Int8
- Licencia: https://huggingface.co/GCSA-AiLab/LFM3-1.7B-Uncensored-INT8/blob/main/LICENSE
