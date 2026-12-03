# mradermacher/LetsVoice-Privacy-1.7B-GGUF

## Resumen

LetsVoice-Privacy-1.7B es un modelo de lenguaje de 1.720.574.976 parámetros (aproximadamente 1,7 mil millones) desarrollado por alpha-ai, orientado específicamente a tareas de privacidad: detección y enmascaramiento de información personal identificable (PII) en conversaciones de voz. La versión aquí descrita es una cuantización GGUF publicada por mradermacher, que facilita su despliegue en entornos con recursos limitados, incluidos dispositivos locales.

El modelo se construye sobre la arquitectura Qwen3, según las etiquetas de la model card, y está pensado para ejecutarse en local (on-device), lo que resulta relevante para aplicaciones donde los datos sensibles no deben salir del dispositivo del usuario. Soporta cinco idiomas: inglés, hindi, español, francés y alemán, y se distribuye bajo licencia Apache 2.0, lo que permite uso comercial sin restricciones adicionales significativas.

Su relevancia actual radica en la creciente demanda de soluciones de privacidad que procesen voz y texto sin depender de servicios en la nube. Con un tamaño compacto y cuantizaciones que van desde 0,9 GB (Q2_K) hasta 3,5 GB (f16), el modelo puede integrarse en pipelines de atención al cliente, asistentes de voz y sistemas de transcripción que requieran anonimización previa.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer (basada en Qwen3, según etiquetas de la model card) |
| Parámetros totales | 1.720.574.976 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16 |
| Idiomas soportados | en, hi, es, fr, de |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

La información disponible indica que el modelo se basa en la arquitectura Qwen3, un transformer decoder-only. No se han publicado en la información proporcionada detalles sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO. La model card del repositorio de cuantización no incluye estos datos, y el modelo base (alpha-ai/LetsVoice-Privacy-1.7B) no aporta detalles adicionales en la información disponible.

La especialización declarada es la privacidad: detección de PII y enmascaramiento en contextos de voz y conversacionales. Las etiquetas incluyen "privacy", "pii", "masking", "voice", "on-device" y "conversational", lo que sugiere un entrenamiento orientado a tareas de anonimización y procesamiento de diálogo. No se dispone de información sobre innovaciones técnicas específicas como decodificación especulativa o atención lineal.

## Capacidades

- Detección y enmascaramiento de información personal identificable (PII) en texto y contextos de voz.
- Procesamiento de conversaciones multi-turno (etiqueta "conversational").
- Operación en dispositivo local (on-device), adecuada para entornos con requisitos de privacidad estrictos.
- Soporte multilingüe en inglés, hindi, español, francés y alemán.
- Compatible con endpoints (etiqueta "endpoints_compatible"), lo que facilita su integración en servicios de inferencia.
- No se ha confirmado soporte de tool calling, function calling, agentes o modos de razonamiento extendido en la información disponible.

## Casos de uso

- Anonimización de transcripciones de voz en atención al cliente: el modelo puede procesar el texto transcrito de llamadas y enmascarar nombres, direcciones y números de teléfono antes de almacenar o analizar los datos, cumpliendo con normativas de protección de datos.
- Asistentes de voz en dispositivos locales: al ejecutarse en formato GGUF con cuantizaciones de 1-2 GB, puede integrarse en aplicaciones de escritorio o móviles que necesiten detectar PII sin enviar audio a la nube.
- Cumplimiento del RGPD en pipelines de datos: el modelo puede actuar como filtro previo en procesos ETL que manejen conversaciones grabadas, identificando y sustituyendo datos personales antes de que lleguen a sistemas analíticos.
- Preprocesamiento para entrenamiento de modelos: en la construcción de datasets conversacionales, puede usarse para limpiar y anonimizar corpus multilingües (en, hi, es, fr, de) antes de su publicación o uso interno.
- Moderación de contenido en foros y chats: detección de datos personales compartidos inadvertidamente por usuarios, con capacidad de respuesta multilingüe.
- Investigación en privacidad del habla: como modelo pequeño y abierto (Apache 2.0), sirve como baseline para experimentos de detección de PII en entornos académicos con recursos limitados.
- Integración en sistemas de transcripción médica: anonimización de historiales dictados por voz antes de su almacenamiento en bases de datos clínicas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1,0-1,5 GB con cuantizaciones Q4_K_S/Q4_K_M; alrededor de 2 GB con Q8_0; unos 3,5-4 GB con f16.
- GPU recomendadas: cualquier GPU consumer con al menos 4 GB de VRAM (GTX 1650, RTX 3050, RTX 4060) para cuantizaciones bajas; A100/H100 no son necesarias dado el tamaño del modelo.
- Cabe en GPU consumer: sí, en la mayoría de tarjetas modernas e incluso en sistemas integrados con suficiente memoria unificada.
- Opciones de despliegue: llama.cpp, Ollama, y cualquier runtime compatible con GGUF; el modelo base es compatible con transformers y endpoints de inferencia.
- Latencia y throughput estimados: no disponibles en la información proporcionada; para un modelo de 1,7B en cuantización Q4, se espera una latencia baja en GPU consumer, pero no se aportan cifras concretas.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| LetsVoice-Privacy-1.7B (este) | 1,72B | no disponible | en, hi, es, fr, de | Apache 2.0 | GGUF, safetensors |
| Qwen3-1.7B (base arquitectónica) | ~1,7B | no disponible | multilingüe | Apache 2.0 | safetensors, GGUF |
| Modelos de detección de PII especializados | no disponible | no disponible | variable | variable | variable |

No se dispone de información sobre benchmarks comparativos ni de alternativas específicas de detección de PII con las que contrastar rendimiento en la información proporcionada.

## Limitaciones y advertencias

- No se han publicado datos sobre sesgos del modelo; se desconoce su comportamiento en dominios específicos o con acentos o dialectos no representados en el entrenamiento.
- Riesgo de alucinación inherente a los modelos de lenguaje; en tareas de enmascaramiento, una falsa detección o un falso negativo puede tener consecuencias de privacidad.
- Longitud de contexto no documentada, lo que limita la planificación de pipelines con documentos o conversaciones largas.
- El soporte de idiomas se limita a cinco lenguas; no se garantiza un rendimiento adecuado en otras.
- Aunque la licencia Apache 2.0 permite uso comercial, el modelo se distribuye sin garantías y el usuario es responsable del cumplimiento normativo en su jurisdicción.
- La cuantización GGUF puede degradar ligeramente la calidad respecto al modelo base en safetensors; se recomienda validar en el caso de uso concreto.
- No se ha confirmado la existencia de mecanismos de tool calling o agentes, por lo que no debe asumirse su disponibilidad en producción.

## Enlaces

- Repositorio Hugging Face (GGUF): https://huggingface.co/mradermacher/LetsVoice-Privacy-1.7B-GGUF
- Modelo base: https://huggingface.co/alpha-ai/LetsVoice-Privacy-1.7B
- Cuantizaciones weighted/imatrix: https://huggingface.co/mradermacher/LetsVoice-Privacy-1.7B-i1-GGUF
- Página de descargas del cuantizador: https://hf.tst.eu/model#LetsVoice-Privacy-1.7B-GGUF
- Guía de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- FAQ y solicitudes de cuantización: https://huggingface.co/mradermacher/model_requests
- Gráfico comparativo de cuantizaciones: https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizaciones (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
