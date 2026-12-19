# dvoineu/sayfolio-embeddinggemma-300m-coreml

## Resumen

Sayfolio Mirror: EmbeddingGemma-300M (Core ML / Apple Neural Engine) es una distribucion espejo, sin modificacion de pesos, del modelo `mlboydaisuke/embeddinggemma-300m-coreml`, que a su vez deriva de `google/embeddinggemma-300m` de Google. Se trata de un modelo de embeddings de frases (sentence-similarity) convertido a Core ML para ejecutarse en el Apple Neural Engine (ANE) de dispositivos Apple, con un encoder sin estado en fp16 y una longitud maxima de secuencia de 128 tokens.

El modelo esta orientado a inferencia en dispositivo (on-device) con soporte de dimensiones Matryoshka (768, 512, 256 y 128), lo que permite truncar el vector de embedding para reducir coste de almacenamiento y comparacion en busqueda semantica. Esta pensado para aplicaciones de recuperacion, similitud semantica y clustering multilingue que necesitan privacidad y baja latencia sin depender de servidores externos.

Su relevancia actual reside en que empaqueta un encoder de 300M de parametros en un formato ejecutable nativamente en hardware Apple (ANE), con un repositorio de 0,3 GB y licencia Gemma. El autor de este repositorio (dvoineu / Sayfolio) solo actua como espejo de entrega fijado a un commit concreto del repositorio original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder transformer Gemma 3 (base `google/embeddinggemma-300m`), convertido a Core ML sin estado |
| Parametros totales | 300M (segun el nombre del modelo base; no se detalla desglose) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 128 tokens (`max_seq_len=128`) |
| Tipos de cuantizacion | fp16 (Core ML compilado); dimensiones Matryoshka 768/512/256/128 |
| Idiomas soportados | multilingue |
| Licencia | Gemma (Gemma Terms of Use y Gemma Prohibited Use Policy) |
| Formato de pesos | Core ML (paquete `.mlpackage`/`.mlmodelc`); tamano de repo 0,3 GB |

## Arquitectura y entrenamiento

El modelo subyacente es `google/embeddinggemma-300m`, un encoder de embeddings de frases basado en la familia Gemma 3. La version distribuida aqui es una conversion a Core ML realizada por `mlboydaisuke`, que produce un encoder sin estado en precision fp16 disenado para ejecutarse en el Apple Neural Engine. La conversion fija `max_seq_len=128` y expone dimensiones de embedding truncables mediante Matryoshka (768, 512, 256 y 128), lo que permite elegir el compromiso entre calidad de representacion y coste computacional.

No se dispone en la informacion proporcionada de detalles sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF/DPO o ajuste contrastivo especifico. El repositorio es un espejo bit-exacto del commit `c2db8b8a68b710c4197685051c6936f0bfa99923` de `mlboydaisuke/embeddinggemma-300m-coreml`, sin modificacion de pesos por parte de Sayfolio.

## Capacidades

- Generacion de embeddings de frases para tareas de similitud semantica (`sentence-similarity`).
- Soporte multilingue (etiqueta `multilingual`).
- Dimensiones de embedding truncables (Matryoshka) a 768, 512, 256 y 128.
- Ejecucion on-device en Apple Neural Engine, sin necesidad de GPU dedicada ni servidor.
- Encoder sin estado, apto para procesamiento por lotes de textos cortos (hasta 128 tokens).
- No se documentan capacidades de generacion de texto, razonamiento, codigo, tool calling, agentes, vision ni audio: el modelo es exclusivamente un encoder de embeddings.

## Casos de uso

- Busqueda semantica local en aplicaciones Apple: el modelo genera embeddings en el ANE para indexar y consultar documentos del usuario sin enviar datos a la nube, aprovechando la ventana de 128 tokens para fragmentos cortos.
- Deduplicacion y clustering de contenido en dispositivo: al truncar los embeddings a 128 o 256 dimensiones se reduce el coste de comparacion por similitud coseno en grandes colecciones de notas o correos.
- Clasificacion zero-shot de textos cortos: comparar la similitud entre una consulta y etiquetas predefinidas permite clasificar sin entrenamiento adicional.
- Filtrado de spam o contenido no deseado en apps de mensajeria: embeddings de mensajes cortos calculados localmente para detectar patrones similares a ejemplos conocidos.
- Recomendacion de contenido en apps de lectura o notas: indexar titulos y resumenes (menos de 128 tokens) y recuperar los mas similares a la consulta del usuario.
- RAG ligero en dispositivo: combinar el encoder con un almacen vectorial local para responder preguntas sobre documentos personales sin salida a red.
- Deteccion de similitud entre consultas de soporte: agrupar tickets o formularios cortos por tematica antes de escalarlos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el modelo esta pensado para ejecutarse en el Apple Neural Engine, no en GPU con VRAM dedicada.
- GPU recomendadas: no aplica; el formato Core ML con backend ANE esta orientado a chips Apple (serie A y M).
- Compatibilidad con GPU consumer: no disponible para GPUs NVIDIA/AMD; requiere hardware Apple con soporte ANE.
- Opciones de despliegue: Core ML (integracion nativa en apps iOS/macOS mediante Core ML Framework); no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| dvoineu/sayfolio-embeddinggemma-300m-coreml (este) | 300M | 128 tokens | Core ML (fp16) | Gemma | Hugging Face (espejo) |
| google/embeddinggemma-300m | 300M | no disponible en esta ficha | safetensors (formato original) | Gemma | Hugging Face (original) |
| mlboydaisuke/embeddinggemma-300m-coreml | 300M | 128 tokens | Core ML (fp16) | Gemma | Hugging Face (conversion original) |

La diferencia entre este repositorio y `mlboydaisuke/embeddinggemma-300m-coreml` es unicamente de distribucion: este es un espejo bit-exacto fijado a un commit concreto. Frente al modelo original de Google, la ventaja es la ejecucion en ANE y el tamano reducido del paquete (0,3 GB), a costa de una ventana de contexto limitada a 128 tokens.

## Limitaciones y advertencias

- Ventana de contexto muy corta (128 tokens): textos mas largos deben fragmentarse antes de generar el embedding.
- Es un encoder de embeddings, no un modelo generativo: no sirve para chat, generacion de codigo ni razonamiento.
- Licencia Gemma sujeta a Gemma Terms of Use y Gemma Prohibited Use Policy; es necesario revisar las restricciones de uso comercial y redistribucion antes de integrarlo en produccion.
- Al ser un espejo sin modificacion, cualquier incidencia del modelo base o de la conversion Core ML original se hereda sin cambios.
- No se han publicado benchmarks en la informacion disponible, por lo que no es posible validar la calidad de los embeddings frente a alternativas.
- Riesgo de sesgos y alucinacion de similitud: no se documentan analisis de sesgo ni evaluaciones multilingues especificas.
- Requiere hardware Apple con Neural Engine; no es portable a entornos Linux/GPU sin reconversion.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, lo que indica una distribucion muy reciente o poco adoptada.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/dvoineu/sayfolio-embeddinggemma-300m-coreml
- Modelo base: https://huggingface.co/google/embeddinggemma-300m
- Conversion Core ML original: https://huggingface.co/mlboydaisuke/embeddinggemma-300m-coreml
- Gemma Terms of Use: https://ai.google.dev/gemma/terms
- Gemma Prohibited Use Policy: https://ai.google.dev/gemma/prohibited_use_policy
