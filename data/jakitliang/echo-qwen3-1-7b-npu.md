# jakitliang/Echo-Qwen3-1.7B-NPU

## Resumen

Echo Qwen3-1.7B NPU es una exportación cuantizada en INT4 a formato OpenVINO IR del modelo Qwen3-1.7B de Alibaba Qwen, preparada por el desarrollador jakitliang para su uso en Intel NPU a través de su proyecto Echo. No se trata de una exportación oficial de Qwen, sino de una conversión comunitaria en la que tanto los pesos y el grafo como el tokenizer y el detokenizer se han convertido a OpenVINO IR para su despliegue en aceleradores NPU de Intel.

El modelo hereda la arquitectura y las capacidades del Qwen3-1.7B original, un transformer denso de 1.7 mil millones de parámetros con modo de razonamiento («thinking mode») y soporte multilingüe, pero empaquetado para inferencia local en hardware Intel con cuantización de 4 bits. Su relevancia radica en que permite ejecutar un LLM de 1.7B en NPUs de Intel (como las integradas en los procesadores Core Ultra) sin necesidad de GPU dedicada, algo poco habitual en el ecosistema open source.

El repositorio ocupa 1,1 GB y se distribuye bajo licencia Apache 2.0, la misma del modelo base. No hay datos publicados de benchmarks específicos para esta exportación cuantizada, por lo que el rendimiento debe inferirse del modelo original y de las pérdidas típicas de la cuantización INT4.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Qwen3, exportado a OpenVINO IR) |
| Parametros totales | 1.700 millones (modelo base Qwen3-1.7B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (el Qwen3-1.7B original soporta hasta 32K tokens) |
| Tipos de cuantizacion | INT4 (OpenVINO IR) |
| Idiomas soportados | no disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | OpenVINO IR (pesos y grafo, incluido tokenizer/detokenizer en IR) |

## Arquitectura y entrenamiento

La arquitectura subyacente es la del Qwen3-1.7B original: un transformer denso de 1.700 millones de parámetros con atención por cabezas agrupadas (GQA) y entrenamiento con datos multilingües y de código. El modelo original incorpora un modo de razonamiento explícito activable mediante etiquetas think, que permite alternar entre respuestas directas y cadenas de razonamiento más largas. No se dispone en la información proporcionada de detalles sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO.

La aportación de esta ficha concreta es la conversión a OpenVINO IR y la cuantización a INT4 de pesos, grafo, tokenizer y detokenizer, orientada a la inferencia en Intel NPU dentro del runtime Echo. No se documentan innovaciones técnicas propias más allá de la propia cuantización y exportación; no hay información sobre técnicas de decodificación especulativa ni atención lineal en esta variante.

## Capacidades

- Generación de texto en modo conversacional y de completado.
- Razonamiento en modo «thinking» mediante etiquetas think, heredado del Qwen3-1.7B original.
- Generación de código y soporte de matemáticas básicas (capacidades del modelo base).
- Soporte multilingüe (heredado del modelo base; los idiomas concretos no se detallan en la información proporcionada).
- Inferencia en Intel NPU mediante OpenVINO IR.
- No se documenta soporte de tool calling, function calling ni de agentes multi-paso en la información proporcionada.
- No se documenta visión, audio ni otras modalidades.

## Casos de uso

- Asistentes locales en portátiles con Intel Core Ultra: el modelo se ejecuta en la NPU integrada sin GPU dedicada, aprovechando el runtime Echo y la cuantización INT4 para mantener un consumo reducido en tareas de chat y resúmenes.
- Automatización de tareas de texto en el escritorio: generación de correos, resúmenes de documentos y reescritura de texto con baja latencia y sin conexión a la nube.
- Prototipado de aplicaciones de IA en entornos con restricciones de hardware: permite a desarrolladores validar flujos con un LLM de 1.7B en equipos sin GPU antes de escalar a modelos mayores.
- Educación y experimentación: el tamaño (1,1 GB en disco) y la licencia Apache 2.0 facilitan su uso en laboratorios y cursos para estudiar cuantización INT4 y despliegue en NPU.
- Inferencia de borde (edge) en dispositivos industriales con procesadores Intel: tareas de clasificación de texto, extracción de entidades y generación de respuestas en entornos con conectividad limitada.
- Evaluación de pipelines OpenVINO: como caso de referencia para medir el rendimiento de modelos transformer cuantizados en NPU frente a CPU o GPU dentro de la misma plataforma.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM: al tratarse de una cuantización INT4 de un modelo de 1.7B, el peso en disco es de 1,1 GB; la memoria en ejecución será del orden de 1-2 GB, aunque no se documenta una cifra oficial.
- Hardware objetivo: Intel NPU (procesadores Intel Core Ultra y similares) mediante OpenVINO.
- GPU dedicadas: no se documenta compatibilidad con A100, H100 ni RTX 4090; el export está orientado a NPU.
- GPU de consumo: no aplica; el objetivo es la NPU integrada, no una GPU consumer.
- Opciones de despliegue: runtime Echo (`echo_server.exe serve qwen3-1.7b-npu`) sobre OpenVINO; no se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / destino | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Echo Qwen3-1.7B-NPU | 1,7B | no disponible (base: hasta 32K) | OpenVINO IR INT4, Intel NPU | Apache 2.0 | Hugging Face (jakitliang) |
| Qwen/Qwen3-1.7B | 1,7B | hasta 32K | safetensors (FP16/BF16) | Apache 2.0 | Hugging Face (oficial) |
| Qwen3-0.6B | 0,6B | hasta 32K | safetensors, GGUF | Apache 2.0 | Hugging Face (oficial) |
| Llama 3.2 1B | 1,2B | 128K | safetensors, GGUF | Llama 3.2 Community License | Hugging Face (Meta) |

La ventaja diferencial de esta variante es el formato OpenVINO IR INT4 para Intel NPU, que no ofrecen las alternativas oficiales; a cambio, no hay benchmarks publicados que permitan comparar su calidad tras la cuantización.

## Limitaciones y advertencias

- Es una exportación no oficial: no está validada por el equipo de Qwen y puede presentar diferencias de comportamiento frente al modelo base.
- La cuantización INT4 introduce pérdida de precisión respecto al modelo original en FP16/BF16; no hay evaluación publicada del impacto.
- Sesgos conocidos: no documentados en la información proporcionada, aunque hereda los del modelo base Qwen3-1.7B.
- Riesgo de alucinación: presente como en cualquier LLM de 1.7B, especialmente en tareas de conocimiento factual.
- Limitaciones de contexto e idioma: no se detallan en la información proporcionada; el contexto efectivo tras la exportación no está verificado.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene revisar las condiciones del modelo base y de OpenVINO.
- Dependencia del runtime Echo y del driver de NPU de Intel; la portabilidad a otros backends no está documentada.
- Sin descargas ni «likes» en el momento de la ficha: no hay evidencia comunitaria de uso en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/jakitliang/Echo-Qwen3-1.7B-NPU
- Modelo base: https://huggingface.co/Qwen/Qwen3-1.7B
- Repositorio Echo: https://github.com/jakitliang/echo
- Guía de usuario de Echo: https://github.com/jakitliang/echo/blob/main/docs/user-guide.md
