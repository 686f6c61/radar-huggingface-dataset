# CompassioninMachineLearning/qwen-urban-part1-replaychat

## Resumen

qwen-urban-part1-replaychat es un ajuste fino (fine-tuning) del modelo CompassioninMachineLearning/Qwen-3-8b-urban-density-CPT-best-step750, que a su vez deriva de la familia Qwen 3 de Alibaba. Lo desarrolla el usuario CompassioninMachineLearning y está publicado en Hugging Face bajo licencia Apache 2.0. El modelo tiene 8.190.735.360 parámetros (aproximadamente 8,2 mil millones) en formato safetensors y está orientado a generación de texto conversacional.

El nombre del modelo sugiere una especialización en el dominio urbano (urban) heredada de su modelo base, que fue sometido a un entrenamiento continuo de preentrenamiento (CPT) sobre densidad urbana. Este segundo ajuste, identificado como "part1-replaychat", parece orientado a conversación y a mitigar el olvido catastrófico mediante replay de datos, aunque la model card no aporta detalles sobre la composición del dataset ni la metodología exacta.

La relevancia de este modelo es limitada y muy específica: se trata de un experimento de investigación con 37 descargas y sin métricas publicadas. Es útil para quien quiera reproducir o continuar el linaje de ajustes sobre Qwen 3 en el dominio urbano, pero no dispone de benchmarks, documentación de entrenamiento ni garantías de calidad para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Qwen 3), segun tags del repositorio |
| Parametros totales | 8.190.735.360 |
| Parametros activos | no disponible (no es MoE segun el recuento de parametros) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; no se documentan GGUF ni otras variantes) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only de la familia Qwen 3, con 8.190.735.360 parámetros, heredado del checkpoint Qwen-3-8b-urban-density-CPT-best-step750. La model card no especifica la arquitectura interna (número de capas, dimensión oculta, mecanismo de atención ni si incorpora innovaciones como atención lineal o decodificación especulativa). Tampoco se documenta la longitud de contexto nativa, aunque por la familia Qwen 3 cabría esperar ventanas largas, dato que no se confirma en la información disponible.

El entrenamiento se realizó con Unsloth y la librería TRL de Hugging Face, según indica la model card, con una aceleración declarada de 2x respecto al entrenamiento convencional. No se detalla el número de tokens de entrenamiento, la composición del dataset, ni si hubo fases de RLHF o DPO. El sufijo "replaychat" sugiere el uso de datos de replay para preservar capacidades conversacionales durante el ajuste, pero se trata de una inferencia a partir del nombre, no de información confirmada. El modelo base ya había pasado por un CPT sobre densidad urbana, de modo que este checkpoint representa una segunda etapa de especialización.

## Capacidades

- Generación de texto conversacional en inglés, orientada a diálogo multi-turno.
- Herencia de las capacidades generales de Qwen 3 (razonamiento, código y matemáticas), aunque no se documenta su preservación tras el ajuste.
- Especialización potencial en temáticas urbanas y de densidad urbana, derivada del CPT del modelo base.
- Soporte de tool calling: no disponible en la documentación.
- Soporte de agentes y razonamiento multi-paso: no disponible en la documentación.
- Capacidades multilingües: limitadas al inglés según la model card.
- Modo thinking, visión o audio: no disponible.

## Casos de uso

- Experimentación académica en ajuste fino de Qwen 3: sirve como punto de partida para reproducir el pipeline de Unsloth y TRL sobre un modelo de 8B con datos de dominio urbano.
- Investigación sobre olvido catastrófico: el sufijo "replaychat" permite estudiar si el replay de datos conversacionales preserva las capacidades de diálogo tras un CPT de dominio específico.
- Prototipado de asistentes conversacionales en inglés sobre temática urbana: el modelo puede generar respuestas sobre densidad de población, planificación urbana o movilidad, aunque sin garantías de precisión factual.
- Base para nuevos fine-tunings: al estar en safetensors y con licencia Apache 2.0, puede recargarse con transformers o Unsloth y ajustarse a tareas concretas.
- Evaluación comparativa de linajes de modelos: útil para contrastar el efecto de sucesivos ajustes (CPT + chat) sobre un mismo checkpoint base Qwen 3 8B.
- Docencia y demostraciones de fine-tuning: su tamaño de 8B permite ejecutarlo en una GPU de gama alta consumer para talleres prácticos, siempre que se cuantice.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16/bf16: aproximadamente 16,4 GB solo para pesos, más overhead de activaciones y caché KV; en la práctica se recomienda 24 GB o más.
- VRAM estimada en cuantización de 8 bits: en torno a 8-9 GB de pesos, viable en GPUs de 12-16 GB.
- VRAM estimada en cuantización de 4 bits: en torno a 4,5-5,5 GB de pesos, viable en GPUs consumer de 8 GB con margen ajustado.
- GPUs recomendadas: A100 40/80 GB o H100 para producción en precisión completa; RTX 4090 (24 GB) para fp16; RTX 3090, 4080 o 4070 Ti para cuantizaciones de 8 y 4 bits.
- Cabe en GPU consumer: sí, en RTX 4090 en fp16 y en GPUs de 8-12 GB si se cuantiza.
- Opciones de despliegue: transformers, text-generation-inference (TGI), vLLM y llama.cpp/Ollama previa conversión a GGUF (no se publican GGUF oficiales).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| qwen-urban-part1-replaychat | 8,19B | no disponible | Apache 2.0 | Hugging Face, 37 descargas | Ajuste de nicho sin benchmarks |
| Qwen 3 8B (oficial) | ~8B | no disponible en esta ficha | Apache 2.0 | Hugging Face, ampliamente usado | Modelo base de referencia, con documentación y evaluaciones publicadas |
| Llama 3.1 8B | 8,03B | 128K | Llama 3.1 Community License | Hugging Face, muy extendido | Alternativa generalista con contexto largo documentado |
| Mistral 7B | 7,24B | 32K | Apache 2.0 | Hugging Face, muy extendido | Alternativa de tamaño similar con licencia permisiva |

La comparación con Qwen 3 8B oficial es la más directa, ya que este checkpoint deriva de él; sin embargo, no hay datos que permitan afirmar que el ajuste mejora o degrada el rendimiento general. Frente a Llama 3.1 8B y Mistral 7B, el modelo carece de la documentación, el contexto declarado y las evaluaciones públicas que sí ofrecen estos.

## Limitaciones y advertencias

- Ausencia total de benchmarks: no hay evidencia publicada de calidad, por lo que no debería usarse en producción sin una evaluación propia.
- Documentación mínima: la model card no detalla dataset, hiperparámetros, contexto ni metodología de entrenamiento.
- Riesgo de olvido catastrófico: al ser un segundo ajuste sobre un CPT de dominio, puede haber degradado capacidades generales de razonamiento y código.
- Riesgo de alucinación: sin datos de alineación (RLHF/DPO) documentados, la fiabilidad factual no está garantizada.
- Idiomas: solo inglés declarado; el rendimiento en castellano u otros idiomas no está verificado.
- Contexto: longitud no documentada, lo que impide planificar casos de uso con ventanas largas.
- Licencia: Apache 2.0 permite uso comercial, pero el usuario debe verificar que los datos de entrenamiento no introduzcan restricciones adicionales, algo que la model card no aclara.
- Madurez: 37 descargas y 0 likes indican un modelo experimental sin comunidad ni soporte.
- Sesgos: no se documentan evaluaciones de sesgo; el dominio urbano del CPT podría introducir sesgos geográficos o demográficos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/CompassioninMachineLearning/qwen-urban-part1-replaychat
- Modelo base: https://huggingface.co/CompassioninMachineLearning/Qwen-3-8b-urban-density-CPT-best-step750
- Unsloth (repositorio): https://github.com/unslothai/unsloth
