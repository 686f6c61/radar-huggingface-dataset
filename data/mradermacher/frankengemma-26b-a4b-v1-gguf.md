# mradermacher/FrankenGemma-26B-A4B-v1-GGUF

## Resumen

FrankenGemma-26B-A4B-v1-GGUF es la versión cuantizada en formato GGUF del modelo FrankenGemma-26B-A4B-v1, desarrollado por EldritchLabs y convertido a GGUF por mradermacher. Se trata de un modelo de lenguaje conversacional con aproximadamente 26.000 millones de parámetros totales (25.971.339.550 según los pesos reales en safetensors), lo que lo sitúa en la gama de modelos de tamaño medio-grande orientados a despliegue local.

El sufijo "A4B" en el nombre sugiere una arquitectura de mezcla de expertos (MoE) con aproximadamente 4.000 millones de parámetros activos por token, aunque esta información no está confirmada en la documentación disponible. El modelo se distribuye exclusivamente como cuantizaciones estáticas del modelo original, lo que facilita su ejecución en hardware de consumo mediante herramientas como llama.cpp u Ollama.

La relevancia de esta ficha radica en que el repositorio contiene únicamente los archivos GGUF y remite al modelo base para cualquier detalle sobre entrenamiento, licencia o capacidades. La información pública disponible es muy limitada: no se especifican idiomas, licencia, benchmarks ni composición del dataset de entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (el sufijo A4B sugiere MoE, sin confirmar) |
| Parametros totales | 25.971.339.550 |
| Parametros activos | No disponible (posible ~4B por el sufijo A4B, sin confirmar) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | x-f16, Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, IQ4_XS |
| Idiomas soportados | No disponible |
| Licencia | No disponible |
| Formato de pesos | GGUF (cuantizaciones estáticas) |

## Arquitectura y entrenamiento

No se dispone de información sobre la arquitectura interna del modelo base FrankenGemma-26B-A4B-v1 más allá de lo que sugiere su nombre. El patrón "26B-A4B" es habitual en la nomenclatura de modelos de mezcla de expertos, donde el primer número indica los parámetros totales y el segundo los parámetros activos por token. De confirmarse, se trataría de un transformer MoE con aproximadamente 26.000 millones de parámetros totales y unos 4.000 millones activos, lo que permitiría un throughput cercano al de un modelo denso de 4B con la capacidad representacional de uno de 26B.

Tampoco se dispone de datos sobre el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron técnicas de alineación como RLHF o DPO. El nombre "FrankenGemma" sugiere alguna relación con la familia Gemma de Google, posiblemente una fusión de modelos (model merge) o un fine-tuning sobre una base Gemma, pero esta hipótesis no está confirmada en la documentación disponible.

## Capacidades

- Generación de texto conversacional: el tag "conversational" del repositorio indica que el modelo está orientado a diálogo multi-turno.
- Compatibilidad con endpoints: el tag "endpoints_compatible" sugiere que puede desplegarse a través de infraestructuras de inferencia compatibles con la API de Hugging Face.
- Capacidades específicas de razonamiento, código, matemáticas o tool calling: no disponibles en la información proporcionada.
- Soporte multilingüe: no disponible.
- Capacidades multimodales (visión, audio): no disponibles.
- Modo de razonamiento extendido: no disponible.

## Casos de uso

- Despliegue local en estación de trabajo: gracias a las cuantizaciones Q4_K_M y Q5_K_M, el modelo puede ejecutarse en GPUs de consumo con 24 GB de VRAM o en configuraciones CPU+GPU mediante llama.cpp, lo que permite experimentar con un modelo de ~26B sin infraestructura cloud.
- Prototipado de asistentes conversacionales: el tag conversacional y su formato GGUF lo hacen adecuado para construir chatbots de prueba con Ollama o llama.cpp antes de escalar a un modelo mayor.
- Evaluación comparativa de cuantizaciones: el repositorio ofrece doce variantes de cuantización, lo que permite medir la degradación de calidad entre Q2_K y Q8_0 en tareas concretas de generación.
- Inferencia en entornos air-gapped: al ser un modelo autónomo en GGUF, puede desplegarse en máquinas sin conexión a internet, útil en entornos con requisitos de privacidad.
- Investigación sobre modelos MoE: si se confirma la arquitectura de mezcla de expertos con ~4B activos, sirve como banco de pruebas para estudiar el equilibrio entre calidad y coste computacional en hardware limitado.
- Generación de texto en pipelines por lotes: mediante llama.cpp o servidores compatibles, puede integrarse en procesos de generación masiva de texto donde el coste por token sea crítico.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 15-16 GB para Q4_K_M, unos 18-19 GB para Q5_K_M, unos 10-11 GB para Q3_K_M y en torno a 28 GB para Q8_0 (estimaciones basadas en el tamaño de pesos de un modelo de ~26B; no confirmadas por el autor).
- GPU recomendadas: RTX 4090 (24 GB) para Q4_K_M y Q5_K_M; A100 40 GB o H100 para Q8_0 y x-f16; RTX 3090 (24 GB) como alternativa económica para cuantizaciones medias.
- Cabe en GPU de consumo: sí, en RTX 4090, RTX 3090 y GPUs con 16-24 GB para cuantizaciones Q3-Q5; las cuantizaciones Q2_K podrían caber en GPUs de 12 GB.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, servidores compatibles con la API de OpenAI mediante llama.cpp; vLLM y TGI requerirían los pesos originales en safetensors, no los GGUF.
- Latencia y throughput: no disponibles. Si se confirma la arquitectura MoE con ~4B activos, el throughput debería aproximarse al de un modelo denso de 4B, aunque el ancho de banda de memoria para cargar los expertos puede limitar la velocidad en hardware de consumo.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye datos de rendimiento ni especificaciones del modelo base que permitan una comparación rigurosa con alternativas de la misma categoría.

## Limitaciones y advertencias

- Información muy limitada: la model card del repositorio GGUF solo remite al modelo base; no se documentan licencia, idiomas, contexto ni datos de entrenamiento.
- Licencia desconocida: al no especificarse la licencia, no puede garantizarse el uso comercial. Es imprescindible consultar el repositorio original (EldritchLabs/FrankenGemma-26B-A4B-v1) antes de cualquier despliegue en producción.
- Riesgo de alucinación: sin datos de alineación ni benchmarks, no puede evaluarse la fiabilidad factual del modelo.
- Degradación por cuantización: las variantes Q2_K y Q3_K_S pueden perder calidad de forma notable en tareas de razonamiento; se recomienda Q4_K_M o superior para uso serio.
- Arquitectura no confirmada: la hipótesis MoE basada en el nombre no está verificada; el comportamiento real puede diferir.
- Sin soporte documentado de tool calling ni agentes: no debe asumirse su disponibilidad en producción.
- Repositorio sin descargas ni likes: no hay evidencia de validación por parte de la comunidad.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/FrankenGemma-26B-A4B-v1-GGUF
- Modelo base: https://huggingface.co/EldritchLabs/FrankenGemma-26B-A4B-v1
