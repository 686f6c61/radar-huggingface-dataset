# mradermacher/Morphy1.1-Chat-3B-GGUF

## Resumen

Morphy1.1-Chat-3B-GGUF es una colección de cuantizaciones estáticas en formato GGUF del modelo Morphy1.1-Chat-3B, publicado por el usuario mradermacher. El modelo original lo desarrolla moolvylabs y está orientado a conversación (pipeline conversacional). Este repositorio no contiene el modelo base, sino las versiones cuantizadas listas para su uso con llama.cpp y herramientas compatibles.

El modelo cuenta con 3.085.938.688 parámetros totales (aproximadamente 3,09 mil millones), según los datos de safetensors del repositorio. El repositorio ocupa 27,9 GB en total, lo que refleja la suma de todas las cuantizaciones incluidas (desde Q2_K hasta F16). La información pública disponible no detalla la arquitectura interna, la longitud de contexto, los idiomas soportados ni la licencia.

La relevancia de esta ficha radica en que permite evaluar rápidamente las opciones de despliegue local del modelo: al tratarse de un modelo de 3B en GGUF, es candidato a ejecutarse en hardware de consumo, pero la ausencia de datos sobre licencia, contexto y benchmarks limita su adopción en producción sin verificación adicional.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible |
| Parametros totales | 3.085.938.688 (aprox. 3,09 B) |
| Parametros activos | no disponible (no consta que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | F16, Q8_0, Q6_K, Q5_K_M, Q5_K_S, Q4_K_M, Q4_K_S, Q3_K_L, Q3_K_M, Q3_K_S, Q2_K, IQ4_XS |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | GGUF (cuantizaciones estáticas); modelo base en safetensors |

## Arquitectura y entrenamiento

No se dispone de información sobre la arquitectura del modelo original Morphy1.1-Chat-3B en la documentación proporcionada. Por el número de parámetros (3,09 B) y su orientación conversacional, se trata de un modelo de tamaño pequeño, pero no se confirma si es un transformer denso, un MoE o una arquitectura híbrida. Tampoco hay datos sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO.

Respecto a las cuantizaciones, la model card indica que se generaron con `quantize_version: 2` y `output_tensor_quantised: 1`, con conversión de tipo `hf`. Se incluyen cuantizaciones estáticas en el rango de Q2_K a F16, además de IQ4_XS. No se documentan innovaciones técnicas adicionales (decodificación especulativa, atención lineal, etc.).

## Capacidades

- Generación de texto conversacional: el tag `conversational` y el nombre del modelo indican un ajuste orientado a diálogo multi-turno.
- Compatibilidad con endpoints: el tag `endpoints_compatible` sugiere que puede servirse mediante la infraestructura de endpoints de Hugging Face.
- Ejecución local mediante llama.cpp y derivados (Ollama, LM Studio) gracias al formato GGUF.
- No se documentan capacidades de tool calling, function calling, agentes, visión, audio ni modo de razonamiento extendido.
- Capacidades multilingües: no disponible.

## Casos de uso

- Asistente conversacional local: al ser un modelo de 3B en GGUF, puede desplegarse en un portátil o equipo de sobremesa para mantener conversaciones sin conexión, usando las cuantizaciones Q4_K_M o Q5_K_M para equilibrar calidad y consumo de memoria.
- Prototipado rápido de chatbots: las cuantizaciones Q2_K y Q3_K permiten probar el comportamiento del modelo en hardware muy limitado antes de comprometerse con una versión de mayor precisión.
- Integración en aplicaciones de escritorio: mediante llama.cpp u Ollama, el modelo puede embeberse en herramientas de escritorio que requieran generación de texto sin depender de APIs externas.
- Filtrado y clasificación de texto conversacional: para tareas ligeras de etiquetado o respuesta breve donde no se requiera razonamiento complejo.
- Evaluación comparativa de cuantizaciones: el repositorio ofrece hasta doce variantes de cuantización, lo que permite medir el impacto de la compresión en la calidad de las respuestas para un mismo modelo.
- Despliegue en entornos con recursos restringidos: la variante Q2_K ocupa menos espacio y puede ejecutarse en GPUs de gama baja o incluso en CPU, útil para demos y entornos de prueba.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial; para un modelo de 3,09 B en GGUF, las cuantizaciones Q4_K_M suelen requerir del orden de 2 a 2,5 GB, y F16 en torno a 6 GB, aunque estas cifras son estimaciones generales y no datos publicados para este modelo.
- GPU recomendadas: no disponibles. Por tamaño, cabría esperar compatibilidad con GPUs de consumo como RTX 3060, RTX 4060 o superiores, pero no se confirma.
- Cabe en GPU de consumo: probablemente sí en la mayoría de cuantizaciones, aunque no hay confirmación oficial.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio y cualquier runtime compatible con GGUF; también endpoints compatibles según el tag del repositorio.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de rendimiento ni de especificaciones del modelo base que permitan una comparación rigurosa con alternativas de la misma categoría. Se indica "no disponible".

## Limitaciones y advertencias

- Licencia no especificada: no se puede confirmar si el uso comercial está permitido; es imprescindible verificar la licencia del modelo original (moolvylabs/Morphy1.1-Chat-3B) antes de usarlo en producción.
- Idiomas soportados no documentados: no se puede garantizar un rendimiento adecuado en castellano ni en otros idiomas.
- Longitud de contexto desconocida: limita la planificación de aplicaciones que requieran ventanas largas.
- Sin benchmarks publicados: no hay evidencia cuantitativa de calidad frente a modelos comparables.
- Riesgo de alucinación: inherente a los modelos generativos de este tamaño; no se documentan medidas de mitigación.
- Sesgos: no documentados.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: poca validación por parte de la comunidad.
- Las cuantizaciones de baja precisión (Q2_K, Q3_K_S) pueden degradar notablemente la calidad de las respuestas.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/Morphy1.1-Chat-3B-GGUF
- Modelo original: https://huggingface.co/moolvylabs/Morphy1.1-Chat-3B
