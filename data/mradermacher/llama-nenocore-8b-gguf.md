# mradermacher/Llama-NenoCore-8B-GGUF

## Resumen

Llama-NenoCore-8B es un modelo de lenguaje de 8.071 millones de parámetros derivado de la familia Llama 3.1, desarrollado por Quantile Labs y distribuido en formato GGUF por mradermacher. Su propósito principal es mejorar el rendimiento en swahili (kiswahili) mediante una expansión del vocabulario del tokenizer, manteniendo el inglés como idioma secundario. El modelo parte de la arquitectura transformer decoder-only de Llama 3.1 y se presenta como una solución especializada para traducción y procesamiento de lenguas africanas.

El modelo base fue afinado con datasets como google/smol, openai/gsm8k y databricks/databricks-dolly-15k, lo que sugiere una combinación de datos multilingües, razonamiento matemático y conversación general. La contribución principal de esta versión es la tokenización optimizada para swahili, que reduce el número de tokens necesarios para representar texto en ese idioma y, por tanto, mejora la eficiencia y la calidad en tareas de traducción y generación.

Esta ficha describe la versión cuantizada en GGUF publicada por mradermacher, que ofrece múltiples niveles de compresión (desde Q2_K hasta f16) para facilitar el despliegue en hardware de consumo y en entornos de producción con llama.cpp y Ollama. El modelo es relevante para desarrolladores que necesitan un LLM competente en swahili sin renunciar a la compatibilidad con el ecosistema Llama 3.1.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.1) |
| Parametros totales | 8.071.221.312 |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16, IQ4_XS |
| Idiomas soportados | Swahili (sw), ingles (en) |
| Licencia | Llama 3.1 Community License |
| Formato de pesos | GGUF, safetensors |

## Arquitectura y entrenamiento

El modelo se basa en la arquitectura transformer decoder-only de Llama 3.1, con 8.071 millones de parámetros en un diseño denso (no MoE). La innovación principal respecto al Llama 3.1 original es la expansión del vocabulario del tokenizer para cubrir mejor el swahili, lo que reduce la fragmentación de tokens en ese idioma y mejora la eficiencia de la generación. El modelo base fue entrenado o afinado con los datasets google/smol, openai/gsm8k y databricks/databricks-dolly-15k, que aportan datos multilingües, problemas matemáticos y conversaciones instructivas respectivamente.

No se dispone de información detallada sobre el número total de tokens de entrenamiento, la composición exacta del dataset ni si se aplicaron técnicas de RLHF o DPO. La model card del modelo base no está incluida en la información proporcionada, por lo que estos datos deben consultarse en el repositorio original de quantile-labs. La cuantización GGUF realizada por mradermacher emplea el formato estándar de llama.cpp, con versiones estáticas y versiones con imatrix (disponibles en el repositorio i1-GGUF).

## Capacidades

- Generación de texto conversacional en swahili e inglés.
- Traducción entre swahili e inglés, con tokenizer optimizado para swahili.
- Razonamiento matemático básico, respaldado por el dataset gsm8k.
- Instrucciones y diálogo multi-turno, gracias al dataset dolly-15k.
- Procesamiento de lenguaje natural en lenguas africanas, con foco en kiswahili.
- Compatibilidad con el ecosistema Llama 3.1 y herramientas de llama.cpp.
- No se ha confirmado soporte de tool calling, function calling, agentes o visión en la información disponible.

## Casos de uso

- Traducción automática swahili-inglés: el tokenizer expandido reduce la fragmentación de tokens en swahili, lo que mejora la calidad y eficiencia en la traducción de documentos, noticias y contenido web entre ambos idiomas.
- Atención al cliente en swahili: el modelo puede gestionar conversaciones multi-turno en kiswahili para empresas que operan en África Oriental, con un coste de inferencia inferior al de modelos multilingües genéricos gracias a la tokenización optimizada.
- Generación de contenido localizado: redacción de artículos, publicaciones en redes sociales y material de marketing en swahili para mercados de Tanzania, Kenia y otros países de habla swahili.
- Educación y tutoría: asistente conversacional para estudiantes de swahili o para hablantes nativos que necesitan apoyo en inglés, con capacidad de resolver problemas matemáticos básicos (gsm8k).
- Procesamiento de corpus en swahili: etiquetado, resumen y análisis de textos en kiswahili para proyectos de investigación lingüística o humanidades digitales, aprovechando la reducción de tokens.
- Despliegue en entornos con recursos limitados: las cuantizaciones Q4_K_M (5,0 GB) y Q5_K_M (5,9 GB) permiten ejecutar el modelo en GPUs de consumo como RTX 3060 o RTX 4060, facilitando prototipos y aplicaciones locales.
- Integración en pipelines de datos multilingües: uso del modelo como componente de traducción o generación en flujos ETL que procesan contenido en swahili e inglés.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: entre 3,3 GB (Q2_K) y 16,3 GB (f16), según la cuantización elegida.
- GPU recomendadas: RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4090 24 GB para cuantizaciones altas; A100 o H100 para despliegues de producción con f16 o Q8_0.
- Cabe en GPU de consumo: sí, con cuantizaciones Q4_K_M (5,0 GB) o Q5_K_M (5,9 GB) en GPUs con 8 GB o más de VRAM.
- Opciones de despliegue: llama.cpp, Ollama, y cualquier runtime compatible con GGUF; el modelo base también puede usarse con transformers y vLLM en formato safetensors.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| Llama-NenoCore-8B (este) | 8,07 B | No disponible | sw, en | Llama 3.1 | GGUF, safetensors |
| Llama 3.1 8B Instruct | 8,03 B | 128 K | Multilingue (8 idiomas) | Llama 3.1 | safetensors, GGUF |
| Qwen2.5 7B | 7,6 B | 128 K | Multilingue (29 idiomas) | Apache 2.0 | safetensors, GGUF |
| Mistral 7B Instruct | 7,2 B | 32 K | Multilingue (principalmente en) | Apache 2.0 | safetensors, GGUF |

La comparativa se basa en características generales de modelos de tamaño similar; no se dispone de datos de rendimiento específicos para Llama-NenoCore-8B que permitan una comparación cuantitativa. La ventaja diferencial de NenoCore es su tokenizer especializado en swahili, mientras que Llama 3.1 8B ofrece contexto de 128 K y Qwen2.5 7B una licencia más permisiva (Apache 2.0) y mayor cobertura de idiomas.

## Limitaciones y advertencias

- Sesgos conocidos: no se han documentado sesgos específicos, pero al derivar de Llama 3.1 hereda los sesgos presentes en los datos de entrenamiento originales.
- Riesgo de alucinación: como todo LLM, puede generar información falsa o inventada, especialmente en temas especializados o en swahili si los datos de entrenamiento son limitados.
- Limitaciones de contexto o idioma: solo se declaran swahili e inglés; el rendimiento en otros idiomas no está garantizado. La longitud de contexto no está especificada en la información disponible.
- Restricciones de licencia: la licencia Llama 3.1 Community License impone restricciones para uso comercial (requiere cumplir la política de uso aceptable y, en algunos casos, atribución) y no es una licencia de código abierto aprobada por la OSI.
- Caveat para producción: el modelo está cuantizado en GGUF, lo que puede introducir pérdida de calidad en cuantizaciones bajas (Q2_K, Q3_K_S). Se recomienda Q4_K_M o superior para producción.
- El repositorio tiene 0 descargas y 1 like en el momento de la ficha, lo que indica que es un modelo reciente y poco validado por la comunidad.

## Enlaces

- Repositorio Hugging Face (GGUF): https://huggingface.co/mradermacher/Llama-NenoCore-8B-GGUF
- Modelo base: https://huggingface.co/quantile-labs/Llama-NenoCore-8B
- Cuantizaciones con imatrix: https://huggingface.co/mradermacher/Llama-NenoCore-8B-i1-GGUF
- Página de descargas del autor: https://hf.tst.eu/model#Llama-NenoCore-8B-GGUF
- Guía de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Solicitudes de modelos de mradermacher: https://huggingface.co/mradermacher/model_requests
- Gráfico de calidad de cuantizaciones: https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Análisis de cuantizaciones de Artefact2: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
