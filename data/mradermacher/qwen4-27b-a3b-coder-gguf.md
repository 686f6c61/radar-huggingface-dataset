# mradermacher/Qwen4-27B-A3B-Coder-GGUF

## Resumen

`mradermacher/Qwen4-27B-A3B-Coder-GGUF` es un repositorio de cuantizaciones estáticas en formato GGUF del modelo `ManniX-ITA/Qwen4-27B-A3B-Coder`, publicado por el usuario mradermacher en Hugging Face. No se trata de un modelo entrenado desde cero, sino de una conversión y cuantización de un modelo base ya existente, orientada a su ejecución en entornos con recursos limitados mediante llama.cpp y derivados.

El nombre del modelo sugiere una arquitectura de mezcla de expertos (MoE) con 27B de parámetros totales y aproximadamente 3B activos por token, aunque esta interpretación procede únicamente de la nomenclatura y no está confirmada en la información disponible. Los metadatos del Hub indican 48.116.926.336 parámetros totales en los pesos, lo que no coincide con la cifra de 27B del nombre, por lo que la cifra real no puede darse por verificada.

Su relevancia es limitada: el repositorio registra 0 descargas y 0 likes en el momento de la consulta, no incluye model card descriptiva más allá de metadatos de cuantización, y no se dispone de información sobre licencia, idiomas, arquitectura, entrenamiento ni benchmarks. Debe tratarse como un artefacto de cuantización sin documentación sustantiva.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | No disponible (la nomenclatura "A3B" sugiere MoE, sin confirmar) |
| Parámetros totales | 48.116.926.336 según metadatos del Hub (el nombre indica 27B; discrepancia sin resolver) |
| Parámetros activos | No disponible (la nomenclatura sugiere ~3B activos, sin confirmar) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | F16, Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, IQ4_XS |
| Idiomas soportados | No disponible |
| Licencia | No disponible |
| Formato de pesos | GGUF (cuantizaciones estáticas, `quantize_version: 2`, `output_tensor_quantised: 1`, `convert_type: hf`) |

## Arquitectura y entrenamiento

No se ha publicado información sobre la arquitectura del modelo en la información disponible. Los metadatos de cuantización (`convert_type: hf`, `quantize_version: 2`) indican únicamente que el artefacto se generó a partir de un checkpoint en formato Hugging Face convertido a GGUF y cuantizado de forma estática.

No hay datos sobre el número de tokens de entrenamiento, composición del dataset, técnicas de alineación (RLHF, DPO) ni innovaciones técnicas. Tampoco se documenta si el modelo base `ManniX-ITA/Qwen4-27B-A3B-Coder` es un fine-tune de un modelo Qwen o un entrenamiento propio, aunque el nombre apunta a la familia Qwen.

## Capacidades

- Generación de texto conversacional: el tag `conversational` está presente en los metadatos del Hub.
- Compatibilidad con endpoints: el tag `endpoints_compatible` sugiere que el repositorio puede servirse mediante la infraestructura de endpoints de Hugging Face.
- Capacidades de código: el sufijo "Coder" del nombre del modelo base sugiere especialización en generación de código, aunque no hay documentación que lo confirme.
- Razonamiento, matemáticas, visión, audio, tool calling, function calling, agentes y modo thinking: no disponible.
- Capacidades multilingües: no disponible.

## Casos de uso

- Ejecución local en estaciones de trabajo: las cuantizaciones Q4_K_M, Q5_K_M y Q6_K permiten cargar el modelo en GPUs de consumo o en CPU con llama.cpp, algo inviable con los pesos F16 completos.
- Despliegue en servidores sin GPU dedicada: las variantes Q2_K y Q3_K reducen el tamaño del repositorio (54,6 GB en total para todas las variantes) lo suficiente para entornos con memoria limitada, a costa de pérdida de calidad.
- Evaluación comparativa de cuantizaciones: al ofrecer 12 variantes del mismo modelo, el repositorio sirve para medir el impacto de la cuantización en tareas de generación de código.
- Integración en pipelines de desarrollo con Ollama o llama.cpp: el formato GGUF es el estándar de estos runners, lo que facilita su uso como asistente de código local.
- Servicio mediante endpoints compatibles: el tag `endpoints_compatible` permite exponer el modelo a través de la infraestructura de Hugging Face sin gestionar la inferencia.
- Experimentación en investigación sobre modelos MoE cuantizados: si se confirma la arquitectura MoE, el repositorio permite estudiar el comportamiento de expertos bajo cuantización agresiva (Q2_K, Q3_K).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial. Como referencia orientativa basada en el tamaño del repositorio (54,6 GB para el conjunto de cuantizaciones), las variantes Q4_K_M y Q5_K_M requerirían del orden de 15-30 GB de memoria según el tamaño real de cada fichero, dato que no se detalla en la información proporcionada.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no confirmada; depende del tamaño de cada fichero GGUF, no especificado.
- Opciones de despliegue: llama.cpp y derivados (Ollama, LM Studio) por el formato GGUF; endpoints de Hugging Face por el tag `endpoints_compatible`. vLLM y TGI no están confirmados.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

No disponible. No se dispone de información sobre modelos comparables en la documentación proporcionada.

## Limitaciones y advertencias

- Ausencia total de model card descriptiva: no hay información sobre licencia, idiomas, arquitectura, entrenamiento ni evaluación, lo que impide valorar su idoneidad para producción.
- Discrepancia en el número de parámetros: el nombre indica 27B y los metadatos del Hub registran 48.116.926.336 parámetros; debe verificarse antes de planificar recursos.
- Licencia desconocida: no se puede confirmar si el uso comercial está permitido. Es un riesgo legal relevante para cualquier despliegue empresarial.
- Riesgo de alucinación: no evaluado; sin benchmarks ni documentación no puede estimarse.
- Sesgos conocidos: no disponible.
- Cuantizaciones agresivas (Q2_K, Q3_K): degradan la calidad de forma significativa en tareas de código y razonamiento; no se recomiendan para producción.
- Repositorio sin tracción: 0 descargas y 0 likes en el momento de la consulta, sin señales de uso o validación por la comunidad.
- El modelo base (`ManniX-ITA/Qwen4-27B-A3B-Coder`) no está documentado en la información proporcionada; conviene revisar su ficha antes de adoptar esta cuantización.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/Qwen4-27B-A3B-Coder-GGUF
- Modelo base: https://huggingface.co/ManniX-ITA/Qwen4-27B-A3B-Coder
