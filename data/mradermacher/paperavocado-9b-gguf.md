# mradermacher/PaperAvocado-9B-GGUF

## Resumen

PaperAvocado-9B-GGUF es la versión cuantizada en formato GGUF del modelo PaperAvocado-9B, publicado por el usuario mradermacher a partir del modelo original de 0xMarkQ. Se trata de una conversión estática de pesos a múltiples niveles de cuantización (desde F16 hasta Q2_K, incluyendo variantes IQ4_XS), pensada para su uso con llama.cpp y herramientas compatibles. El modelo base cuenta con 9.197.093.888 parámetros reales según los tensores en safetensors, lo que lo sitúa en la categoría de modelos de aproximadamente 9B.

La relevancia de esta ficha es acotada: se trata de un artefacto de cuantización, no de un modelo con documentación técnica propia. La model card del repositorio es extremadamente escueta y solo indica el origen (PaperAvocado-9B de 0xMarkQ) y la lista de cuantizaciones generadas. No se dispone de información sobre arquitectura, datos de entrenamiento, licencia, idiomas ni benchmarks en la información proporcionada.

Por tanto, esta ficha describe lo que se puede verificar (tamaño, formatos de cuantización disponibles, tags de Hugging Face) y marca explícitamente como "no disponible" todo aquello que no consta. Cualquier evaluación de capacidades o rendimiento requeriría consultar el repositorio del modelo base, que no forma parte de la información suministrada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base PaperAvocado-9B de 0xMarkQ; no se detalla en la información) |
| Parametros totales | 9.197.093.888 (~9,2B) |
| Parametros activos | no disponible (no consta que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | F16, Q8_0, Q6_K, Q5_K_M, Q5_K_S, Q4_K_M, Q4_K_S, Q3_K_L, Q3_K_M, Q3_K_S, Q2_K, IQ4_XS |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | GGUF (cuantizaciones estáticas); el modelo base estaría en safetensors según el dato de parámetros |

## Arquitectura y entrenamiento

No se dispone de información sobre la arquitectura del modelo base en la documentación proporcionada. El dato de parámetros (9.197.093.888) proviene de los tensores en safetensors del modelo original, lo que confirma que existe una versión con pesos completos, pero no se detalla si se trata de un transformer denso, un modelo híbrido o una arquitectura con atención lineal. Tampoco consta el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de alineación como RLHF o DPO.

Lo único verificable es el proceso de cuantización: la model card indica `quantize_version: 2`, `output_tensor_quantised: 1` y `convert_type: hf`, lo que sugiere una conversión desde formato Hugging Face a GGUF mediante la herramienta estándar de llama.cpp. Se han generado doce variantes de cuantización, incluyendo IQ4_XS (cuantización de importancia de 4 bits), lo que amplía las opciones de despliegue en hardware con distinta VRAM. No hay información sobre innovaciones técnicas del modelo base.

## Capacidades

- Generación de texto conversacional: el tag `conversational` en Hugging Face indica que el modelo está orientado a diálogo, aunque no se detallan capacidades específicas.
- Compatibilidad con endpoints: el tag `endpoints_compatible` sugiere que puede desplegarse en infraestructuras de inferencia compatibles con la API de Hugging Face.
- Razonamiento, código, matemáticas, visión o audio: no disponible en la información proporcionada.
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponible.
- Modo thinking u otras capacidades especiales: no disponible.

## Casos de uso

- Despliegue en local con llama.cpp: las cuantizaciones Q4_K_M e IQ4_XS permiten ejecutar un modelo de ~9B en GPUs de consumo, útil para prototipado de asistentes conversacionales sin depender de servicios en la nube.
- Evaluación comparativa de cuantizaciones: al ofrecer doce niveles distintos, el repositorio sirve para medir la degradación de calidad entre F16 y Q2_K en tareas conversacionales, un caso habitual en investigación de eficiencia de inferencia.
- Integración en pipelines con Ollama o LM Studio: el formato GGUF es directamente consumible por estas herramientas, lo que facilita incorporar el modelo a flujos de trabajo de desarrollo sin conversión adicional.
- Experimentación académica con modelos de ~9B: investigadores que necesiten un modelo conversacional de tamaño medio para estudios de sesgo, alucinación o calidad de diálogo pueden usar las variantes Q8_0 o F16 como referencia cercana al original.
- Servicio de chat ligero en CPU: las variantes Q3_K_S y Q2_K reducen el peso lo suficiente para inferencia en CPU con RAM moderada, adecuado para demos o entornos con hardware limitado.
- Base para fine-tuning posterior: aunque el repositorio es GGUF, el modelo base en safetensors (referenciado en la model card) podría servir como punto de partida para ajuste fino, siempre que se confirme la licencia del modelo original, actualmente no disponible.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial. Como referencia orientativa para un modelo de ~9,2B en GGUF, F16 requeriría aproximadamente 18-19 GB, Q8_0 unos 10 GB, Q4_K_M unos 5,5-6 GB y Q2_K unos 3,5 GB, aunque estas cifras son estimaciones genéricas y no provienen de la documentación del modelo.
- GPU recomendadas: no disponible en la información. Por tamaño, cabría esperar compatibilidad con RTX 3090/4090 (24 GB) en cuantizaciones altas y con GPUs de 8-12 GB en cuantizaciones Q4/Q5.
- ¿Cabe en GPU de consumo?: probablemente sí en cuantizaciones Q4_K_M o inferiores, pero no confirmado por el autor.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio y cualquier runtime compatible con GGUF; el tag `endpoints_compatible` sugiere también despliegue vía endpoints de Hugging Face.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye datos de rendimiento ni especificaciones del modelo base que permitan una comparación rigurosa con alternativas de la misma categoría (por ejemplo, otros modelos conversacionales de ~9B). Cualquier comparación sería especulativa.

## Limitaciones y advertencias

- La model card no documenta sesgos conocidos, pero al no haber información sobre datos de entrenamiento ni alineación, no es posible descartar sesgos sistemáticos.
- Riesgo de alucinación: no evaluado; sin benchmarks ni model card detallada, no hay evidencia sobre la fiabilidad factual del modelo.
- Limitaciones de contexto e idioma: desconocidas; no consta la ventana de contexto ni los idiomas soportados.
- Licencia no disponible: esto es un caveat crítico para uso comercial. Sin licencia explícita, no se puede asumir permiso de uso en producción; debe consultarse el repositorio del modelo base (0xMarkQ/PaperAvocado-9B).
- Artefacto de cuantización: este repositorio no es el modelo original, sino una conversión de terceros; la calidad y fidelidad dependen del proceso de cuantización y del modelo base.
- Repositorio con 0 descargas y creado en diciembre de 2026: no hay evidencia de uso comunitario ni validación externa.
- Las cuantizaciones Q2_K y Q3_K_S pueden degradar notablemente la calidad en modelos de este tamaño; se recomienda validar antes de usar en producción.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/PaperAvocado-9B-GGUF
- Modelo base: https://huggingface.co/0xMarkQ/PaperAvocado-9B
- No se han encontrado otros enlaces (papers, blogs, demos) en la información disponible.
