# mradermacher/DeepSeek-R1-Distill-Qwen-32B-Blunt-Uncensored-GGUF

## Resumen

Esta ficha describe una cuantización GGUF del modelo DeepSeek-R1-Distill-Qwen-32B-Blunt-Uncensored, publicada por mradermacher a partir del modelo base braindao/DeepSeek-R1-Distill-Qwen-32B-Blunt-Uncensored. Se trata de una destilación de DeepSeek-R1 sobre Qwen2.5-32B con un ajuste orientado a eliminar determinados filtros de rechazo ("uncensored"), empaquetada en formato GGUF para su uso en entornos de inferencia local.

El modelo cuenta con 32.763.876.352 parámetros totales (aproximadamente 32,8 mil millones) y está etiquetado exclusivamente para inglés. Su relevancia actual radica en que permite ejecutar localmente un modelo de razonamiento de 32B con un abanico amplio de cuantizaciones (desde Q2_K de 12,4 GB hasta Q8_0 de 34,9 GB), lo que facilita su despliegue en GPUs de consumo y en CPU mediante llama.cpp u Ollama, además de integrarse con servidores compatibles con la API de endpoints.

Conviene señalar que este repositorio es únicamente una colección de archivos GGUF estáticos generados por un tercero; no se acompaña de datos de entrenamiento, benchmarks ni licencia declarada en la información disponible.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer (modelo base DeepSeek-R1-Distill-Qwen, derivado de Qwen); detalles no disponibles |
| Parámetros totales | 32.763.876.352 |
| Parámetros activos | No aplica (modelo denso; no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | GGUF: Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0 |
| Idiomas soportados | Inglés (en) |
| Licencia | No disponible |
| Formato de pesos | GGUF (cuantizaciones estáticas; cuantizaciones ponderadas/imatrix no disponibles por el momento) |
| Cuantizado por | mradermacher |
| Modelo base | braindao/DeepSeek-R1-Distill-Qwen-32B-Blunt-Uncensored |
| Librería | transformers |
| Tamaño del repositorio | 224,0 GB |
| Descargas / likes | 521 / 4 |
| Fecha de creación | 2025-04-04 |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura del modelo base braindao/DeepSeek-R1-Distill-Qwen-32B-Blunt-Uncensored, que a su vez proviene de la familia DeepSeek-R1-Distill-Qwen. Los modelos de esta familia se obtienen mediante destilación de capacidades de razonamiento de DeepSeek-R1 sobre un modelo Qwen de ~32B parámetros. No obstante, la información proporcionada no incluye detalles sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas como RLHF o DPO en el ajuste "Blunt-Uncensored".

Respecto al proceso aplicado en este repositorio, se trata de una cuantización GGUF estática (quantize_version 2, según los comentarios de la model card) generada por mradermacher. El autor indica que las cuantizaciones ponderadas o imatrix no estaban disponibles en el momento de la publicación. El modelo está diseñado para inferencia conversacional, según la etiqueta "conversational", y conserva las etiquetas "think" propias de los modelos de razonamiento de DeepSeek cuando se utiliza en ese modo.

## Capacidades

- Generación de texto conversacional en inglés.
- Razonamiento de tipo "thinking" heredado de DeepSeek-R1 (etiquetas think en la salida del modelo base, según corresponde a la familia R1-Distill).
- Resolución de problemas matemáticos y lógicos propios de los modelos destilados de R1.
- Generación y comprensión de código (heredado de Qwen).
- Respuestas con un ajuste orientado a eliminar rechazos ("uncensored" / "blunt"), lo que permite abordar peticiones que otros modelos filtrarían.
- Compatibilidad con endpoints (etiqueta endpoints_compatible) y servidores de inferencia GGUF.
- Soporte de tool calling / agentes: no disponible en la información proporcionada.
- Capacidades multilingües: no disponibles; el modelo está etiquetado solo en inglés.
- Capacidades de visión o audio: no disponibles.

## Casos de uso

- Razonamiento local en estaciones de trabajo con GPU de consumo: con cuantizaciones Q4_K_M (20 GB) o Q5_K_M (23,4 GB) se puede ejecutar en una RTX 4090 de 24 GB, obteniendo un modelo de 32B con capacidades de razonamiento sin depender de la nube.
- Generación de código asistida en equipo: integrar el GGUF en un servidor llama.cpp compatible con la API de OpenAI o en Ollama para autocompletado y revisión de código en inglés, con la ventaja de poder ajustar el estilo mediante prompts.
- Análisis de textos técnicos que requieren respuestas directas y sin filtros intermedios: útil en contextos de investigación editorial o de auditoría de contenido donde se requiere franqueza en la respuesta.
- Prototipado de chatbots internos en inglés: cargar el modelo con vLLM o llama-server y exponerlo mediante una API HTTP para pruebas de concepto en entornos controlados.
- Evaluación comparativa de cuantizaciones: este repositorio ofrece 11 niveles de cuantización distintos, lo que permite medir el equilibrio calidad/latencia en un mismo modelo (por ejemplo, comparando IQ4_XS de 18,0 GB frente a Q4_K_M de 20,0 GB).
- Investigación sobre destilación de modelos de razonamiento: el modelo es útil como objeto de estudio para analizar cómo cambia el comportamiento del destilado de DeepSeek-R1 al aplicar ajustes de desbloqueo (uncensoring) sobre Qwen.
- Despliegue en entornos sin GPU mediante llama.cpp y CPU con cuantizaciones bajas (Q2_K de 12,4 GB o Q3_K_S de 14,5 GB), aceptando menor calidad en los tokens generados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia según cuantización: Q2_K 12,4 GB, Q3_K_S 14,5 GB, Q3_K_M 16,0 GB, Q3_K_L 17,3 GB, IQ4_XS 18,0 GB, Q4_K_S 18,9 GB, Q4_K_M 20,0 GB, Q5_K_S 22,7 GB, Q5_K_M 23,4 GB, Q6_K 27,0 GB, Q8_0 34,9 GB (tamaños del archivo; la VRAM real puede ser algo mayor por la caché KV).
- GPUs recomendadas: RTX 4090 (24 GB) para Q4_K_M, Q5_K_M y hasta Q5_K_S; A100 40 GB o dos RTX 4090 para Q6_K y Q8_0; H100 80 GB para Q8_0 con margen sobrado.
- Modelo base completo sin cuantizar (~65 GB en fp16 aproximadamente): requiere A100/H100 80 GB o configuraciones multi-GPU.
- Cabe en GPU de consumo: sí, en GPUs de 16-24 GB con cuantizaciones Q3 a Q5; las cuantizaciones Q2_K y Q3_K_S de 12-15 GB spueden caber en GPUs de 16 GB (RTX 4060 Ti, RTX 4070 Ti SUPER).
- Opciones de despliegue: llama.cpp (formato GGUF nativo), Ollama, servidores compatibles con la API de OpenAI mediante llama-server, y entornos compatibles con endpoints (según la etiqueta endpoints_compatible). vLLM y TGI no tienen soporte nativo para GGUF, por lo que requerirían el modelo base en safetensors.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| DeepSeek-R1-Distill-Qwen-32B (original) | ~32,8 B | No disponible en la información | MIT (familia R1) | Modelo de referencia oficial; esta versión es un ajuste "uncensored" de terceros |
| braindao/DeepSeek-R1-Distill-Qwen-32B-Blunt-Uncensored | ~32,8 B | No disponible en la información | No disponible | Modelo base del presente repositorio (safetensors) |
| Qwen2.5-32B-Instruct | ~32,8 B | 128K (según información pública del modelo original) | Apache 2.0 (familia Qwen2.5) | Alternativa sin capacidades de razonamiento DeepSeek-R1; este dato no se ha verificado en la información de la búsqueda |

No se dispone de datos de benchmark ni de evaluaciones comparativas en la información proporcionada para comparar el rendimiento efectivo de esta cuantización.

## Limitaciones y advertencias

- Sesgos conocidos: el ajuste "Blunt-Uncensored" elimina filtros de rechazo, lo que puede producir respuestas ofensivas, peligrosas o sesgadas; el filtrado de seguridad queda a cargo del usuario.
- Riesgo de alucinación: propio de la familia R1-Distill; sin datos de evaluación disponibles, no se puede acotar en este ajuste concreto.
- Limitaciones de idioma: etiquetado exclusivamente para inglés; el comportamiento en castellano u otros idiomas no está garantizado.
- Longitud de contexto: no disponible; no se debe asumir el contexto del modelo Qwen original sin verificación.
- Licencia: no disponible; no está claro el marco legal para uso comercial de este ajuste ni de sus cuantizaciones, por lo que conviene verificar la licencia del modelo base antes de usarlo en producción.
- Cuantizaciones ponderadas/imatrix: el autor indica que no estaban disponibles en el momento de la publicación; las cuantizaciones Q3_K_M marcada como "lower quality" y las cuantizaciones IQ pueden degradar la calidad de salida.
- Aviso de contenido: los modelos derivados de ajustes "uncensored" pueden generar contenido sensible; se recomienda usar en entornos controlados y con supervisión humana.
- Repositorio de terceros: esta ficha corresponde a una cuantización comunitaria de mradermacher, no al modelo oficial de DeepSeek; la reproducibilidad y la fidelidad al original no están garantizadas por el autor original.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mradermacher/DeepSeek-R1-Distill-Qwen-32B-Blunt-Uncensored-GGUF
- Modelo base: https://huggingface.co/braindao/DeepSeek-R1-Distill-Qwen-32B-Blunt-Uncensored
- Página de descarga de cuantizaciones del autor: https://hf.tst.eu/model#DeepSeek-R1-Distill-Qwen-32B-Blunt-Uncensored-GGUF
- Guía de uso de GGUF (README de TheBloke citado por el autor): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Gráfica de perplejidad de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas de Artefact2 sobre cuantizaciones: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Preguntas frecuentes y peticiones de cuantización del autor: https://huggingface.co/mradermacher/model_requests
