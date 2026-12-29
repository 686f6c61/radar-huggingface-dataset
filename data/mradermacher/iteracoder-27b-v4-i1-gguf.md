# mradermacher/IteraCoder-27B-v4-i1-GGUF

## Resumen

IteraCoder-27B-v4-i1-GGUF es un repositorio de cuantizaciones en formato GGUF del modelo IteraCoder-27B-v4, publicado por el usuario mradermacher a partir de los pesos originales de IteraCompute. El modelo base es un modelo de lenguajes de 27B parámetros orientado, por su nombre, a tareas de generación de código, y este repositorio ofrece las versiones cuantizadas i1 (quantización con importance matrix / weighted) para su uso en motores de inferencia local como llama.cpp u Ollama.

La relevancia de esta publicación radica en que las cuantizaciones GGUF reducen de forma sustancial la huella de memoria del modelo, permitiendo ejecutar un modelo de 27B parámetros en hardware de consumo con distinto grado de compromiso entre calidad y recursos. El repositorio incluye un amplio abanico de niveles de cuantización, desde IQ1_S hasta Q6_K, lo que facilita elegir el punto de equilibrio según la VRAM disponible.

No obstante, la información pública disponible sobre este repositorio es mínima: no se declara licencia, no se especifican idiomas soportados ni se documentan benchmarks. Los metadatos del Hub indican un total de 5.924.024 parámetros en los pesos, dato que resulta anómalo frente a la denominación "27B" del modelo base y que conviene tratar con cautela.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (el nombre del modelo base sugiere un transformer de 27B, sin confirmación) |
| Parametros totales | 5.924.024 según metadatos del Hub (dato inconsistente con la denominación "27B"); 27B según el nombre del modelo base |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, IQ3_M, Q4_K_S, IQ3_XXS, Q3_K_M, small-IQ4_NL, Q4_K_M, IQ2_M, Q6_K, IQ4_XS, Q2_K_S, IQ1_M, Q3_K_S, IQ2_XXS, Q3_K_L, IQ2_XS, Q5_K_S, IQ2_S, IQ1_S, Q5_K_M, Q4_0, IQ3_XS, Q4_1, IQ3_S |
| Idiomas soportados | no disponible |
| Licencia | no disponible (depende de la licencia del modelo base IteraCoder-27B-v4, no declarada en este repo) |
| Formato de pesos | GGUF (cuantizaciones i1 con importance matrix, convert_type: hf, quantize_version: 2) |
| Tamano del repo | 0.0 GB (según metadatos del Hub) |

## Arquitectura y entrenamiento

No se dispone de información sobre la arquitectura interna del modelo base IteraCoder-27B-v4 en la documentación proporcionada. Por la nomenclatura del repositorio se trata de un modelo de 27B parámetros (probablemente un transformer decoder-only), pero no hay confirmación oficial en la información disponible sobre si emplea atención estándar, atención lineal, arquitectura híbrida o mezcla de expertos.

El repositorio no describe el proceso de entrenamiento del modelo base: no se indican número de tokens, composición del dataset, uso de RLHF, DPO ni otras técnicas de alineación. Lo único documentado en los comentarios de la model card son los parámetros del proceso de cuantización: `quantize_version: 2`, `output_tensor_quantised: 1`, `convert_type: hf`, etiqueta `nicoboss` y la lista de niveles de cuantización generados. El sufijo "i1" indica que las cuantizaciones emplean importance matrix (imatrix) ponderada, técnica que mejora la calidad de cuantizaciones de baja precisión al calibrar con datos de ejemplo.

## Capacidades

- Generación de texto y, presumiblemente por el nombre del modelo, generación de código; no hay documentación que detalle capacidades concretas.
- Razonamiento multi-paso, matemáticas y otras capacidades: no disponible.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes: no disponible.
- Capacidades multilingües: no disponible.
- Capacidades especiales (modo thinking, visión, audio): no disponible.
- Ejecución local mediante motores compatibles con GGUF (llama.cpp, Ollama, etc.), gracias al formato del repositorio.

## Casos de uso

- **Asistencia de código en local**: el modelo puede desplegarse con llama.cpp u Ollama en una estación de trabajo para autocompletado y explicación de código sin enviar datos a servicios en la nube, usando una cuantización Q4_K_M o Q5_K_M como compromiso entre calidad y memoria.
- **Prototipado en portátiles con GPU de consumo**: las cuantizaciones Q3_K_M o IQ4_XS permiten ejecutar un modelo de 27B en GPUs de 12-16 GB de VRAM, útil para experimentación y pruebas de prompts.
- **Procesamiento por lotes en servidores sin GPU dedicada**: las cuantizaciones Q2_K o IQ3 permiten ejecutar el modelo en CPU con memoria RAM moderada para tareas de generación de texto por lotes donde la latencia no es crítica.
- **Integración en pipelines de desarrollo**: mediante la API compatible con OpenAI de Ollama o llama.cpp server, el modelo puede servir como backend local para herramientas como plugins de editor o revisión automática de código.
- **Evaluación comparativa de cuantizaciones**: este repositorio resulta útil para investigadores que quieran medir el impacto de distintos niveles de cuantización (desde IQ1_S hasta Q6_K) sobre la calidad del modelo base en tareas concretas.
- **Despliegue en entornos con restricciones de privacidad**: al ser un GGUF autocontenido, encaja en escenarios donde los datos no pueden salir de la infraestructura, como análisis de código propietario.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- **VRAM estimada**: para un modelo de 27B parámetros en GGUF, una cuantización Q4_K_M requiere aproximadamente 16-17 GB de VRAM; Q5_K_M en torno a 19-20 GB; Q6_K alrededor de 22 GB; Q8_0 rondando 29 GB; Q3_K_M en torno a 13-14 GB; Q2_K en torno a 10-11 GB. Son estimaciones basadas en el tamaño nominal de 27B, ya que el repositorio no publica tamaños de archivo (el Hub indica 0.0 GB).
- **GPU recomendadas**: para las cuantizaciones de mayor calidad (Q5_K_M, Q6_K), GPUs de 24 GB como RTX 3090/4090 o A5000; para servidores, A100 40/80 GB o H100 para mayor margen y throughput.
- **GPU de consumo**: las cuantizaciones IQ4_XS, Q3_K_M o IQ3_M caben en GPUs de 12 GB (RTX 3060 12GB, RTX 4070) con desbordamiento parcial a RAM; las cuantizaciones Q2_K o IQ2 pueden caber en GPUs de 8-10 GB con calidad degradada.
- **Opciones de despliegue**: llama.cpp (recomendado, es el formato nativo), Ollama, LM Studio, text-generation-webui con backend llama.cpp; vLLM y TGI no soportan GGUF de forma nativa, aunque existen variantes experimentales.
- **Latencia y throughput**: no disponible (no hay datos publicados).

## Comparativa con modelos similares

No se dispone de información suficiente sobre el modelo base (arquitectura, benchmarks, licencia) como para compararlo de manera rigurosa con alternativas. A modo orientativo, dentro de la categoría de modelos ~27B en GGUF:

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad en GGUF |
|---|---|---|---|---|
| IteraCoder-27B-v4 (este repo) | 27B (según nombre) | no disponible | no disponible | sí, múltiples cuantizaciones |
| Gemma 2 27B (referencia) | 27B | 8K | Gemma Terms | sí, numerosas cuantizaciones |
| Qwen2.5-Coder 32B (referencia) | 32B | 128K | Apache 2.0 | sí, cuantizaciones amplias |
| Yi-Coder 34B (referencia) | 34B | 128K | Apache 2.0 | sí |

Estas referencias son modelos conocidos de tamaño comparable; no se dispone de datos comparativos de rendimiento frente a IteraCoder-27B-v4.

## Limitaciones y advertencias

- **Licencia no declarada**: la licencia del modelo base IteraCoder-27B-v4 no está especificada en este repositorio; antes de un uso comercial es imprescindible consultar el repositorio original del modelo base.
- **Datos de metadatos inconsistentes**: el Hub indica 5.924.024 parámetros totales frente a la denominación "27B" del modelo; además, el tamaño del repo figura como 0.0 GB, lo que sugiere que los archivos GGUF podrían no estar subidos o los metadatos estar incompletos. Conviene verificar la lista de archivos antes de descargar.
- **Riesgo de alucinación**: inherente a modelos de lenguaje de esta categoría; no hay documentación de alineación ni de mitigaciones.
- **Calidad degradada en cuantizaciones extremas**: las cuantizaciones IQ1_S, IQ1_M e IQ2_S / IQ2_XXS pueden producir pérdidas notables de calidad; se recomienda Q4_K_M o superior para uso en producción.
- **Idiomas no especificados**: no se documenta qué idiomas soporta el modelo, por lo que no se puede garantizar su rendimiento en castellano.
- **Sin benchmarks publicados**: no hay evidencia cuantitativa del rendimiento del modelo base ni de las cuantizaciones frente a alternativas.
- **Modelo recién creado y sin tracción**: 0 descargas y 0 likes en el momento de la consulta; sin comunidad que valide la calidad de las cuantizaciones.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mradermacher/IteraCoder-27B-v4-i1-GGUF
- Modelo base: https://huggingface.co/IteraCompute/IteraCoder-27B-v4
- Otros enlaces (papers, blog, demo): no disponible
