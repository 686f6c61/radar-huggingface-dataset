# mradermacher/LFM2.5-8B-A1B-Turkish-SFT-GGUF

## Resumen

LFM2.5-8B-A1B-Turkish-SFT-GGUF es una cuantización estática en formato GGUF del modelo cbarkinozer/LFM2.5-8B-A1B-Turkish-SFT, un ajuste fino supervisado (SFT) sobre la arquitectura LFM2.5 de Liquid AI, especializado en turco e inglés y orientado a tool calling. El trabajo de cuantización lo firma mradermacher, un autor habitual en la comunidad de GGUF, que publica este repo con fines de despliegue local. El modelo base emplea una arquitectura Mixture-of-Experts (MoE) con 8.467.856.832 parámetros totales, de los cuales solo una fracción se activa por token (el sufijo A1B indica aproximadamente 1.000 millones de parámetros activos).

El interés práctico de esta ficha reside en que combina tres elementos poco habituales en un mismo paquete: una arquitectura MoE relativamente eficiente, un ajuste específico para turco (idioma con escasa cobertura en modelos abiertos) y un conjunto de cuantizaciones GGUF que permiten ejecutarlo en hardware de consumo, desde 3,3 GB en Q2_K hasta 17 GB en f16. El ajuste fino se realizó con un dataset propio de SFT (cbarkinozer/LFM2.5-8B-A1B-Turkish-SFT-Dataset) y técnicas de self-distillation y distillation, según las etiquetas del autor.

La licencia es lfm1.0 (LFM Open License v1.0), que impone restricciones de uso comercial que conviene revisar antes de producción. El modelo se publicó el 5 de diciembre de 2026 y, en el momento de redactar esta ficha, no registra descargas ni likes, por lo que se trata de un artefacto reciente y sin validación comunitaria.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE) basada en LFM2.5 (transformer); detalles de capas y atención no disponibles |
| Parametros totales | 8.467.856.832 |
| Parametros activos | aproximadamente 1.000 millones (según el sufijo A1B; cifra exacta no disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16 |
| Idiomas soportados | tr (turco), en (inglés) |
| Licencia | lfm1.0 (LFM Open License v1.0) |
| Formato de pesos | GGUF (cuantizaciones estáticas); el modelo base en safetensors está en el repo de origen |

## Arquitectura y entrenamiento

El modelo base es un MoE de la familia LFM2.5 de Liquid AI, con 8,47 mil millones de parámetros totales y aproximadamente 1.000 millones activos por token, lo que reduce el coste computacional de inferencia frente a un modelo denso del mismo tamaño. La model card del repo cuantizado no detalla el número de capas, el mecanismo de atención ni el número de expertos por capa; esa información debe consultarse en el repo del modelo base. El ajuste fino es un SFT sobre el checkpoint LFM2.5-8B-A1B, con un dataset específico en turco, y las etiquetas indican el uso de self-distillation y distillation durante el proceso.

No se especifican en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO adicionales. La orientación a tool calling aparece como etiqueta del modelo, lo que sugiere que el dataset de SFT incluye ejemplos de llamadas a funciones, pero no se aportan métricas ni detalles del formato de herramientas. Las cuantizaciones publicadas son estáticas (quantize_version 2, output_tensor_quantised 1, convert_type hf) y el autor indica que no hay cuantizaciones con imatrix/weighted disponibles en el momento de la publicación.

## Capacidades

- Generación de texto conversacional en turco e inglés, con formato de chat (etiqueta conversational).
- Tool calling / function calling: el modelo está etiquetado explícitamente para ello, aunque no se documenta el esquema exacto de herramientas.
- Razonamiento multi-turno y uso como agente, derivado del ajuste SFT y de la orientación a tool calling.
- Capacidades multilingües limitadas a turco e inglés; no hay evidencia de otros idiomas.
- No se documentan capacidades de visión, audio, thinking mode ni decodificación especulativa en la información disponible.
- No se documentan capacidades específicas de código o matemáticas más allá de las genéricas de un LLM ajustado por SFT.

## Casos de uso

- Asistente conversacional en turco: el ajuste SFT específico en turco permite desplegar un chatbot con calidad lingüística superior a la de modelos multilingües genéricos, ejecutable en local con cuantizaciones Q4_K_M de 5,3 GB.
- Integración de tool calling en aplicaciones turcas: el modelo puede invocar funciones en pipelines de automatización (consultas a bases de datos, APIs internas) gracias a su etiquetado explícito para function calling, aunque conviene validar el formato de herramientas con pruebas propias.
- Despliegue en hardware de consumo: con Q4_K_S (5,0 GB) o Q4_K_M (5,3 GB) cabe en GPUs de 8 GB de VRAM, lo que permite prototipado y demos locales sin infraestructura cloud.
- Procesamiento de documentación bilingüe turco-inglés: resúmenes, extracción de entidades y reescritura de textos en ambos idiomas en entornos con requisitos de soberanía de datos.
- Agentes multi-paso para atención al cliente: combinación de conversación multi-turno y llamadas a herramientas para resolver consultas que requieren consultar sistemas internos, siempre que se valide la robustez del modelo en producción.
- Fine-tuning posterior o experimentación académica: al ser un MoE de 8B con 1B activos y licencia LFM, sirve como base para investigación en eficiencia de expertos y adaptación a dominios turcos específicos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card del repo cuantizado no incluye MMLU, HumanEval, GSM8K ni métricas de tool calling, y tampoco se aportan comparaciones con el modelo base sin cuantizar.

## Requisitos de hardware

- VRAM estimada para inferencia (según tamaño de fichero GGUF): Q2_K 3,3 GB; Q3_K_S 3,9 GB; Q3_K_M 4,2 GB; Q3_K_L 4,5 GB; IQ4_XS 4,7 GB; Q4_K_S 5,0 GB; Q4_K_M 5,3 GB; Q5_K_S 6,0 GB; Q5_K_M 6,1 GB; Q6_K 7,1 GB; Q8_0 9,1 GB; f16 17,0 GB. Añadir entre 1 y 3 GB adicionales para contexto KV según longitud de secuencia.
- GPU recomendadas: RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070/4080/4090 para cuantizaciones Q4 a Q8; A100/H100 solo necesarias para f16 o despliegues con alto throughput.
- Cabe en GPU de consumo: sí, desde Q2_K en GPUs de 4 GB (ajustado) y con holgura desde Q4_K_S en GPUs de 8 GB. Las cuantizaciones Q6_K y Q8_0 requieren 8-12 GB.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio y cualquier runtime compatible con GGUF; el repo incluye la etiqueta endpoints_compatible, lo que sugiere compatibilidad con endpoints tipo OpenAI a través de servidores GGUF.
- Latencia y throughput estimados: no disponibles. Al ser un MoE con aproximadamente 1B parámetros activos, se espera un throughput superior al de un modelo denso de 8B en el mismo hardware, pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| LFM2.5-8B-A1B-Turkish-SFT (este, GGUF) | 8,47B totales / ~1B activos | no disponible | tr, en | lfm1.0 | GGUF |
| LFM2.5-8B-A1B base (Liquid AI) | 8,47B totales / ~1B activos | no disponible | multilingüe (según versión) | lfm1.0 | safetensors |
| Modelos densos de 7-8B (p. ej. Qwen2.5-7B, Llama 3.1 8B) | 7-8B densos | 32K-128K típicamente | multilingüe | Apache 2.0 / Llama | safetensors, GGUF |

La comparación cuantitativa de rendimiento no está disponible: no hay benchmarks publicados para este ajuste turco. Frente a modelos densos de tamaño similar, la ventaja teórica del MoE es el coste de inferencia (aproximadamente 1B activos), mientras que la desventaja es la menor validación comunitaria (0 descargas) y una licencia más restrictiva que Apache 2.0. Para turco específicamente, no se identifican en la información disponible alternativas abiertas comparables con ajuste SFT dedicado.

## Limitaciones y advertencias

- Licencia lfm1.0: no es una licencia permisiva tipo Apache 2.0; revisar los términos de uso comercial antes de desplegar en producción.
- Sin validación comunitaria: 0 descargas y 0 likes en el momento de la ficha, lo que implica ausencia de pruebas independientes de calidad.
- Riesgo de alucinación: inherente a un modelo SFT sin datos publicados de evaluación; no hay métricas de fidelidad ni de tool calling correcto.
- Contexto no documentado: se desconoce la longitud máxima de secuencia, lo que impide planificar casos de uso con documentos largos.
- Cobertura idiomática limitada a turco e inglés; el rendimiento en otros idiomas no está garantizado y probablemente sea deficiente.
- Cuantizaciones estáticas sin imatrix: el autor indica que las versiones weighted/imatrix no están disponibles, por lo que la pérdida de calidad en cuantizaciones bajas (Q2_K, Q3_K) puede ser mayor que con cuantizaciones ponderadas.
- MoE con expertos poco activos: el ajuste SFT sobre un MoE puede desequilibrar el uso de expertos; no hay información sobre la distribución de activaciones.
- Fecha de creación futura (2026-12-05) en los metadatos: conviene verificar la vigencia del repo y del modelo base antes de integrarlo en un pipeline.

## Enlaces

- Repositorio Hugging Face del GGUF: https://huggingface.co/mradermacher/LFM2.5-8B-A1B-Turkish-SFT-GGUF
- Modelo base (safetensors): https://huggingface.co/cbarkinozer/LFM2.5-8B-A1B-Turkish-SFT
- Dataset de SFT: https://huggingface.co/datasets/cbarkinozer/LFM2.5-8B-A1B-Turkish-SFT-Dataset
- Página de descargas del autor: https://hf.tst.eu/model#LFM2.5-8B-A1B-Turkish-SFT-GGUF
- Guía de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- FAQ y peticiones de cuantización: https://huggingface.co/mradermacher/model_requests
- Gráfico de perplejidad por tipo de cuantización: https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas de Artefact2 sobre cuantizaciones: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Licencia LFM: https://huggingface.co/mradermacher/LFM2.5-8B-A1B-Turkish-SFT-GGUF/blob/main/LICENSE
