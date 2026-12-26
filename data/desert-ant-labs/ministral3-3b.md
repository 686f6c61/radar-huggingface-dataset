# desert-ant-labs/ministral3-3b

## Resumen

Ministral 3 3B es un modelo de lenguaje de 3.000 millones de parámetros desarrollado originalmente por Mistral AI (checkpoint `Ministral-3-3B-Instruct-2512-BF16`) y redistribuido por desert-ant-labs como pesos cuantizados en formato `.antk` para el SDK Desert Ant, orientado a inferencia nativa en dispositivo. El repositorio no entrena un modelo nuevo: convierte los pesos upstream a cuantizaciones de 3 y 4 bits con un cabezal de decodificación especulativa EAGLE-3 incrustado, de modo que el modelo pueda ejecutarse en iPhone, iPad, Mac, Android, Windows y Linux sin depender de un servidor.

La propuesta es relevante ahora por su enfoque agresivo en memoria y latencia: la edición Silver ocupa 1,84 GB y la edición Standard NL4 2,06 GB, con un perfil de velocidad declarado de 121 tokens/s en un Mac mini M6 y 898 tokens/s en una NVIDIA RTX 5090. El modelo está pensado para tareas de chat de baja latencia, redacción, extracción de datos y asistentes locales en equipos con 4 GB o más de memoria. El estado de la release es Beta y los pesos están publicados bajo licencia Apache-2.0.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (modelo base Mistral AI Ministral 3 3B Instruct); 26 capas según la descripción de cuantización |
| Parámetros totales | 3.000 millones (3B, según el nombre del modelo) |
| Parámetros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | Desert Ant Silver (sub-4-bit, mezcla NL3/NL4: 4 bits en capas 0-3 y 24-25 y proyecciones down; 3 bits en atención interior y proyecciones gate/up de capas 4-23); Standard 4-bit NL4; cabezal draft EAGLE-3 en 4-bit NL4 |
| Idiomas soportados | en, fr, es, de, it, pt, nl, zh, ja, ko, ar y multilingüe (según tags y model card) |
| Licencia | Apache-2.0 |
| Formato de pesos | `.antk` (formato propietario del SDK Desert Ant); archivos de 1,84 GB (Silver), 2,06 GB (Standard NL4) y 117,0 MB (cabezal EAGLE-3); tokenizer.json de 17,1 MB |

## Arquitectura y entrenamiento

El modelo subyacente es el checkpoint instruct de Ministral 3 3B de Mistral AI, un transformer decoder-only de aproximadamente 3.000 millones de parámetros. desert-ant-labs no documenta en esta ficha datos de preentrenamiento (número de tokens, composición del dataset, fases de RLHF o DPO); esa información corresponde al autor original y no está incluida en la información disponible.

La aportación técnica del repositorio es el pipeline de cuantización y empaquetado. La edición Silver aplica cuantización no lineal mixta: mantiene 4 bits en las capas de borde (0-3 y 24-25) y en todas las proyecciones down, y baja a 3 bits en las proyecciones de atención interior y gate/up de las capas 4-23. La edición Standard NL4 aplica cuantización no lineal de 4 bits en todas las capas. Ambas ediciones incluyen un cabezal draft EAGLE-3 para decodificación especulativa, que según las mediciones del autor eleva el rendimiento de 677 a 898 tokens/s en la RTX 5090.

## Capacidades

- Generación de texto conversacional en modo chat multi-turno mediante plantillas de chat del SDK.
- Redacción, resumen, reescritura y extracción de información estructurada (por ejemplo, salida JSON) en local.
- Soporte multilingüe declarado en once idiomas: inglés, francés, español, alemán, italiano, portugués, neerlandés, chino, japonés, coreano y árabe.
- Decodificación especulativa con cabezal EAGLE-3 para reducir latencia de generación.
- Ejecución nativa en iOS, macOS, tvOS, visionOS, Android, Linux y Windows, con backends Metal (Apple Silicon), CUDA (NVIDIA), Vulkan y CPU.
- Streaming de tokens en las APIs Swift y Kotlin del SDK.
- No se documentan capacidades de visión, audio, tool calling, uso de agentes ni modo de razonamiento explícito en la información disponible.

## Casos de uso

- Chat de baja latencia en móvil: integrar el modelo con `LLM.load(.ministral3_3B)` en una app iOS o Android para un asistente conversacional sin conexión, aprovechando 121 tokens/s en Apple Silicon y 39,5 tokens/s en un Mac mini M1.
- Extracción de campos en formularios y correos: usar el modelo en modo JSON para convertir texto libre en estructuras (nombre, fecha, importe) en un pipeline local de administración documental, con 1,84 GB de huella en disco en la edición Silver.
- Autocompletado y redacción en editores: insertar el modelo como backend local en un IDE o editor de texto para sugerencias de frases y resúmenes de párrafo sin depender de la nube.
- Asistente de escritorio con privacidad: desplegar el modelo con la CLI `da run ministral-3-3b` en equipos de oficina con GPU integrada (AMD Radeon 780M a 64,5 tokens/s con Vulkan) para tareas de resumen y clasificación sin envío de datos externos.
- Transcripción y clasificación de tickets: usarlo en backend Linux con CUDA para etiquetar y enrutar tickets de soporte en inglés, español o francés, gestionando el batching con el SDK.
- Traducción y adaptación de textos breves: aprovechar la lista declarada de once idiomas para traducción de correos y fichas producto en aplicaciones móviles sin conexión.
- Generación de código asistida en local: usar el modelo para completar fragmentos y explicar funciones en un entorno de desarrollo con tarjeta gráfica de consumo (RTX 5090 medido a 898 tokens/s).

## Benchmarks y rendimiento

Los datos publicados por el autor son de velocidad de decodificación, no de calidad (no hay MMLU, HumanEval ni GSM8K en la información disponible). Medición: 256 tokens generados tras cuatro prompts (código, matemáticas, JSON y prosa), decodificación voraz, sin token de parada, media de las medianas de cinco ejecuciones alternas (tres en Vulkan y MLX; nueve para llama.cpp en RTX 5090), con Desert Ant SDK 7.1.0.

| Dispositivo | Desert Ant (tokens/s) | llama.cpp (tokens/s) | MLX (tokens/s) |
|---|---:|---:|---:|
| NVIDIA RTX 5090 (32 GB, CUDA) | 898 | 448 | No disponible |
| Mac Studio M3 Ultra (96 GB) | 266 | No disponible | No disponible |
| MacBook Pro M4 Max (36 GB) | 199 | No disponible | No disponible |
| Mac mini M5 Pro (24 GB) | 177 | No disponible | No disponible |
| Mac mini M6 (32 GB) | 121 | 70,9 | 69,9 |
| AMD Radeon 780M (30 GB, Vulkan) | 64,5 | 34,1 | No disponible |
| Mac mini M1 (16 GB) | 39,5 | No disponible | No disponible |

Nota del autor: la fila de RTX 5090 usa la edición Silver (v0.2.2, 1,84 GB) con el cabezal EAGLE-3 por defecto; sin decodificación especulativa el SDK alcanzó 677 tokens/s. Ni llama.cpp ni MLX disponen de modelo draft para Ministral 3 3B.

## Requisitos de hardware

- Memoria: el autor indica 4 GB o más de memoria en el dispositivo. Los pesos ocupan 1,84 GB (Silver) o 2,06 GB (Standard NL4), más el tokenizer y el estado del SDK.
- GPU compatibles: Apple Silicon con Metal (M1 a M6, M3 Ultra, M4 Max, M5 Pro), NVIDIA con CUDA (medido en RTX 5090), GPUs con Vulkan (medido en AMD Radeon 780M) y CPU.
- Cabe en GPU de consumo: sí; se han publicado cifras para equipos domésticos como Mac mini M1 (16 GB), Mac mini M6 (32 GB) y Radeon 780M integrada.
- Opciones de despliegue: SDK Desert Ant (Swift/Kotlin/CLI), con ediciones Silver y Standard NL4; no se documenta soporte nativo de vLLM, llama.cpp, Ollama ni TGI para este repositorio (llama.cpp y MLX aparecen solo como referencias de rendimiento).
- Latencia y throughput: 39,5 a 266 tokens/s en dispositivos Apple, 64,5 tokens/s en Radeon 780M y 898 tokens/s en RTX 5090 (con EAGLE-3) según las mediciones citadas.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| deserts-ant-labs/ministral3-3b (este) | 3B | No disponible | 898 tok/s en RTX 5090; 121 tok/s en Mac mini M6 (datos del autor) | Apache-2.0 | Hugging Face, SDK Desert Ant, Beta |
| mistralai/Ministral-3-3B-Instruct-2512-BF16 (upstream) | 3B | No disponible | No disponible en la información | Apache-2.0 (según el repo) | Hugging Face, BF16 |
| Qwen2.5-3B-Instruct (referencia de la misma categoría) | 3B | No disponible | No disponible | Apache-2.0 | Hugging Face |
| Llama 3.2 3B Instruct (referencia de la misma categoría) | 3B | No disponible | No disponible | Licencia comunitaria de Meta | Hugging Face |

Los dos últimos se incluyen como referencias de tamaño (3B) del ecosistema; no hay en la información disponible datos de contexto, benchmarks ni licencia verificada para esta comparativa. No se han publicado resultados de benchmarks de calidad en la información disponible.

## Limitaciones y advertencias

- Estado Beta: el propio autor marca la release como Beta; no hay garantía de estabilidad de API ni de pesos.
- Sin datos de calidad: no se publican resultados de MMLU, HumanEval, GSM8K ni evaluaciones multilingües, por lo que el rendimiento en tareas concretas no está verificado.
- Riesgo de alucinación: un modelo de 3B en cuantización de 3-4 bits tiene mayor probabilidad de errores factuales y de formato que modelos mayores; conviene validar salidas estructuradas.
- Cuantización agresiva: Silver usa 3 bits en capas interiores, lo que puede degradar tareas sensibles (matemáticas, código complejo) aunque acelere la decodificación.
- Formato propietario `.antk`: los pesos solo se cargan con el SDK Desert Ant; no son directamente consumibles por llama.cpp, vLLM u Ollama.
- Longitud de contexto no documentada: no se debe asumir una ventana concreta sin consultar la ficha del modelo base.
- Idiomas: la lista de once idiomas procede de los tags del autor; no se documenta calidad por idioma.
- Licencia: Apache-2.0 en este repositorio y en el modelo base según la model card; verificar siempre los términos del checkpoint upstream antes de uso comercial.
- Sesgos: no hay evaluación de sesgos en la información disponible.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/desert-ant-labs/ministral3-3b
- Pesos v0.2.2: https://huggingface.co/desert-ant-labs/ministral3-3b/tree/v0.2.2
- Modelo base: https://huggingface.co/mistralai/Ministral-3-3B-Instruct-2512-BF16
- SDK core: https://github.com/Desert-Ant-Labs/desert-ant-core
- Documentación del SDK: https://github.com/Desert-Ant-Labs/desert-ant-core/blob/main/docs/llm.md
- CLI: https://github.com/Desert-Ant-Labs/desert-ant-cli
- Instalador: https://desertant.com/install.sh y https://desertant.com/install.ps1
