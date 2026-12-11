# mradermacher/newton-rl-i1-GGUF

## Resumen

newton-rl-i1-GGUF es una colección de cuantizaciones en formato GGUF del modelo newton-rl, publicado originalmente por OzLabs. El trabajo de cuantización lo firma mradermacher, un autor habitual en la comunidad de GGUF conocido por generar versiones comprimidas de modelos recientes con métodos de imatrix. El modelo base tiene 20.914.757.184 parámetros (aproximadamente 20,9 mil millones), lo que lo sitúa en la franja de modelos densos de tamaño medio-grande.

La relevancia de esta ficha radica en que el repositorio no incluye model card descriptiva del modelo base, ni licencia, ni idiomas, ni pipeline declarados. La información disponible se limita a los metadatos de la cuantización: el listado de tipos de cuantización generados, la referencia al modelo original de OzLabs y el tamaño del repositorio (64,0 GB). Cualquier dato sobre arquitectura, entrenamiento o capacidades del modelo base no está disponible en la información proporcionada.

Dado que se trata de una conversión GGUF de un modelo de ~21B, el interés práctico está en la posibilidad de ejecutarlo en hardware de consumo mediante llama.cpp u otros runtimes compatibles con GGUF, con distintos niveles de compresión que van desde IQ1_S hasta Q6_K.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible |
| Parametros totales | 20.914.757.184 (~20,9B) |
| Parametros activos | no disponible (no consta que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, IQ3_M, Q4_K_S, IQ3_XXS, Q3_K_M, small-IQ4_NL, Q4_K_M, IQ2_M, Q6_K, IQ4_XS, Q2_K_S, IQ1_M, Q3_K_S, IQ2_XXS, Q3_K_L, IQ2_XS, Q5_K_S, IQ2_S, IQ1_S, Q5_K_M, Q4_0, IQ3_XS, Q4_1, IQ3_S |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | GGUF (cuantizado con imatrix, quantize_version 2, output_tensor_quantised 1, convert_type hf) |

## Arquitectura y entrenamiento

No se dispone de información sobre la arquitectura del modelo base newton-rl de OzLabs en la documentación proporcionada. El único dato técnico cierto es el número de parámetros (20.914.757.184) y que la conversión a GGUF se realizó desde pesos en formato Hugging Face (convert_type: hf), con cuantización ponderada mediante imatrix (weighted/imatrix quants).

Tampoco hay datos sobre el dataset de entrenamiento, número de tokens, uso de RLHF/DPO ni innovaciones técnicas del modelo original. La model card del repositorio de cuantización se limita a los metadatos del proceso de conversión y a la referencia al repositorio de origen.

## Capacidades

- Generación de texto conversacional: el tag "conversational" del repositorio indica que el modelo está orientado a diálogo, aunque no se detallan capacidades específicas.
- Compatibilidad con endpoints: el tag "endpoints_compatible" sugiere que puede servirse mediante infraestructura de inferencia estándar compatible con GGUF.
- Capacidades de razonamiento, código, matemáticas, visión, tool calling, agentes o multilingüismo: no disponible en la información proporcionada.
- Modo thinking u otras capacidades especiales: no disponible.

## Casos de uso

- Despliegue local en estación de trabajo: al estar cuantizado en GGUF, el modelo puede ejecutarse con llama.cpp en equipos con GPU de consumo o incluso en CPU, usando las variantes Q4_K_M o IQ4_XS para equilibrar tamaño y calidad.
- Prototipado de chatbots conversacionales: el tag "conversational" permite usar el modelo como base para asistentes de diálogo en entornos de desarrollo, con la ventaja de no depender de APIs externas.
- Inferencia en servidores sin GPU dedicada: las cuantizaciones IQ1_S, IQ2_XXS o Q2_K reducen el peso del modelo lo suficiente para entornos con memoria limitada, a costa de pérdida de calidad.
- Evaluación comparativa de cuantizaciones: el repositorio ofrece 24 variantes distintas, lo que permite medir el impacto de la compresión en tareas concretas antes de fijar una versión para producción.
- Integración en pipelines con endpoints compatibles: el tag "endpoints_compatible" facilita su uso con servidores de inferencia tipo llama.cpp server o similares.
- Investigación sobre modelos de ~21B: útil para estudiar el comportamiento de modelos de este tamaño en tareas de generación de texto, siempre que se validen previamente sus capacidades reales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible con precisión, ya que depende de la cuantización elegida y de la longitud de contexto. Como referencia orientativa basada en el número de parámetros, las variantes Q4_K_M de un modelo de ~21B suelen ocupar del orden de 12-14 GB, mientras que Q6_K se acerca a 17-18 GB y las variantes IQ1/IQ2 quedan por debajo de 8 GB.
- GPU recomendadas: no disponible en la información proporcionada. Por tamaño, una RTX 4090 (24 GB) podría alojar variantes Q4 y Q5; para Q6_K o contextos largos sería recomendable una GPU de 32 GB o superior (A100 40 GB, H100).
- ¿Cabe en GPU de consumo? Las cuantizaciones bajas (IQ1_S, IQ2_XXS, Q2_K, Q3_K_S) sí podrían caber en GPUs de 8-12 GB; las medias (Q4_K_M, IQ4_XS) requieren 16 GB o más.
- Opciones de despliegue: llama.cpp, Ollama (previa importación del GGUF), servidores compatibles con endpoints GGUF. vLLM y TGI no soportan GGUF de forma nativa en todas sus versiones, por lo que su uso requeriría verificar compatibilidad.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye datos de rendimiento ni características del modelo base que permitan una comparación rigurosa con alternativas de la misma categoría.

## Limitaciones y advertencias

- La licencia no está declarada en el repositorio, por lo que no se puede confirmar si el uso comercial está permitido. Es imprescindible consultar el repositorio original de OzLabs antes de cualquier despliegue en producción.
- No hay información sobre sesgos, alucinación o limitaciones idiomáticas del modelo base.
- Las cuantizaciones de muy baja precisión (IQ1_S, IQ2_XXS, IQ2_XS) degradan la calidad de forma notable; no se recomiendan para producción sin una evaluación previa.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica que no ha sido validado por la comunidad.
- Al ser una cuantización de terceros, cualquier problema de calidad o seguridad debe atribuirse al modelo original; el cuantizador no aporta garantías adicionales.
- No se dispone de información sobre la longitud de contexto soportada, lo que impide planificar su uso en tareas que requieran ventanas largas.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/newton-rl-i1-GGUF
- Modelo original: https://huggingface.co/OzLabs/newton-rl
