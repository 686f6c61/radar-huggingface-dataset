# mradermacher/gemma-4-31B-it-uncensored-heretic-Japanese-to-English-Translator-GGUF

## Resumen

Este repositorio contiene una colección de cuantizaciones GGUF del modelo `llmfan46/gemma-4-31B-it-uncensored-heretic-Japanese-to-English-Translator`, un derivado de la familia Gemma 4 de Google afinado específicamente para traducción japonés-inglés y posteriormente modificado mediante técnicas de "abliteration" (eliminación de rechazos de seguridad, etiquetadas como heretic/uncensored/decensored). El trabajo de cuantización lo firma mradermacher, un autor habitual en el ecosistema de pesos comprimidos para llama.cpp.

El modelo base cuenta con 30.697.345.596 parámetros (aproximadamente 31B), lo que sitúa la inferencia en el rango de estaciones de trabajo o GPUs de gama alta. Al tratarse de una cuantización estática, el repositorio ofrece múltiples niveles de compresión (desde Q2_K de 12 GB hasta Q8_0 de 32,7 GB) más un par de ficheros mmproj que sugieren capacidad multimodal heredada del modelo original.

La relevancia de esta ficha es doble: por un lado, documenta una opción práctica para desplegar un traductor especializado JA-EN en hardware de consumo; por otro, advierte de que el modelo ha sido sometido a un proceso de eliminación de salvaguardas, lo que condiciona seriamente su uso en producción y exige una evaluación de riesgos previa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Gemma 4, según el nombre del modelo base) |
| Parametros totales | 30.697.345.596 (~31B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0; además mmproj-Q8_0 y mmproj-f16 |
| Idiomas soportados | en, ja |
| Licencia | apache-2.0 (con enlace a la licencia de Gemma 4 de Google) |
| Formato de pesos | GGUF (cuantizaciones estáticas); modelo base en transformers/safetensors |

## Arquitectura y entrenamiento

El modelo subyacente es un transformer decoder-only de la familia Gemma 4, con aproximadamente 31B parámetros. El autor original (`llmfan46`) lo ha especializado para traducción japonés-inglés y posteriormente lo ha sometido a un proceso de "heretic/abliteration", una técnica de modificación de pesos orientada a reducir los rechazos de seguridad del modelo instruct original. Los detalles concretos sobre volumen de tokens de entrenamiento, composición del dataset, uso de RLHF/DPO o innovaciones arquitectónicas específicas no están disponibles en la información proporcionada.

La contribución de este repositorio, firmada por mradermacher, es la cuantización estática a GGUF mediante `convert_type: hf` y `output_tensor_quantised: 1`, con versiones adicionales con imatrix publicadas en un repositorio i1 separado. La presencia de ficheros `mmproj` (Q8_0 y f16) indica que el modelo conserva un proyector multimodal heredado del Gemma 4 original, aunque la model card no detalla qué modalidades cubre exactamente.

## Capacidades

- Traducción japonés-inglés como tarea principal declarada en el nombre del modelo.
- Generación de texto conversacional (tag `conversational` en los metadatos).
- Capacidad multimodal potencial: la presencia de ficheros mmproj sugiere soporte de entrada de imágenes, aunque no se especifica en la model card.
- Compatibilidad con endpoints (tag `endpoints_compatible`), lo que facilita su integración en plataformas de inferencia gestionadas.
- Modo "sin censura": el proceso de abliteration elimina parte de los rechazos del modelo original, lo que amplía el rango de respuestas pero degrada las salvaguardas.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Capacidades de agente y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: limitadas a inglés y japonés según los metadatos.

## Casos de uso

- Traducción de documentación técnica JA-EN: el modelo está afinado específicamente para esta dirección de traducción, por lo que puede integrarse en pipelines de localización de manuales, fichas de producto o documentación de software con terminología especializada.
- Localización de contenido editorial y periodístico: útil para medios que publican en japonés y necesitan versiones en inglés con un modelo desplegado en infraestructura propia, evitando depender de APIs externas.
- Procesamiento por lotes de corpus JA-EN: al disponer de cuantizaciones desde 12 GB (Q2_K), es viable montar un pipeline de traducción masiva en una sola GPU de 24 GB con Q4_K_M (18,8 GB), priorizando throughput sobre calidad máxima.
- Investigación en seguridad de modelos: el carácter abliterated lo convierte en un objeto de estudio útil para analizar cómo la eliminación de rechazos afecta a la calidad de la traducción y a la fidelidad semántica.
- Traducción de subtítulos y transcripciones: con contexto conversacional y soporte de turnos multi-turno, puede emplearse para traducir diálogos manteniendo coherencia entre intervenciones.
- Despliegue en estaciones de trabajo sin conexión: al estar en formato GGUF, funciona con llama.cpp y Ollama en entornos aislados (air-gapped), lo que encaja en organizaciones con requisitos de confidencialidad sobre el texto traducido.
- Prototipado de asistentes bilingües JA-EN: la combinación de capacidades conversacionales y traducción permite construir demos de atención al cliente bilingüe, aunque con las reservas de seguridad indicadas más abajo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (según cuantización):
  - Q2_K: ~12 GB
  - Q3_K_S: ~13,9 GB
  - Q3_K_M: ~15,4 GB
  - Q3_K_L: ~16,7 GB
  - IQ4_XS: ~17,0 GB
  - Q4_K_S: ~17,9 GB
  - Q4_K_M: ~18,8 GB
  - Q5_K_S: ~21,4 GB
  - Q5_K_M: ~21,9 GB
  - Q6_K: ~25,3 GB
  - Q8_0: ~32,7 GB
  - Añadir ~0,9 GB (mmproj-Q8_0) o ~1,3 GB (mmproj-f16) si se usa la parte multimodal.
- GPU recomendadas: A100 40/80 GB, H100, L40S o RTX 6000 Ada para las cuantizaciones altas (Q6_K, Q8_0); RTX 4090 (24 GB) para Q4_K_M y Q5_K_M; RTX 3090 (24 GB) para Q4_K_M.
- Cabe en GPU de consumo: sí, en RTX 4090/3090 con Q4_K_M o inferiores; en GPUs de 16 GB solo con Q2_K o Q3_K_S y posible offload parcial a CPU.
- Opciones de despliegue: llama.cpp, Ollama, y servidores compatibles con GGUF (LM Studio, text-generation-webui). Para el modelo base en safetensors, transformers con aceleración CUDA.
- Latencia y throughput estimados: no disponible en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| mradermacher/gemma-4-31B-it-uncensored-heretic-Japanese-to-English-Translator-GGUF | ~31B | no disponible | apache-2.0 | GGUF | Traducción JA-EN, abliterated |
| llmfan46/gemma-4-31B-it-uncensored-heretic-Japanese-to-English-Translator | ~31B | no disponible | apache-2.0 | safetensors | Modelo base del que deriva esta cuantización |
| mradermacher/gemma-4-31B-it-uncensored-heretic-Japanese-to-English-Translator-i1-GGUF | ~31B | no disponible | apache-2.0 | GGUF (imatrix) | Variante con cuantizaciones ponderadas de mayor calidad |

No se dispone de datos de benchmarks que permitan comparar el rendimiento real frente a alternativas de traducción JA-EN de otros autores.

## Limitaciones y advertencias

- Modelo abliterated: el proceso de eliminación de rechazos puede degradar la calidad de las respuestas en dominios sensibles y elimina salvaguardas de seguridad del Gemma 4 original. No recomendado para aplicaciones orientadas al público sin filtros adicionales.
- Riesgo de alucinación: inherente a los modelos de ~31B, especialmente en traducción de terminología muy específica o jerga; requiere revisión humana en contextos críticos.
- Sesgos: no se documentan evaluaciones de sesgo en la información disponible; al derivar de Gemma 4, hereda los sesgos del modelo original y añade los posibles del afinamiento y del proceso de abliteration.
- Cobertura lingüística limitada: solo inglés y japonés según los metadatos; no apto para traducción desde o hacia castellano sin un modelo adicional.
- Licencia: aunque el repositorio declara apache-2.0, enlaza a la licencia de Gemma 4 de Google, que puede imponer restricciones adicionales al uso comercial. Verificar los términos antes de desplegar en producción.
- Contexto: no se especifica la longitud de ventana, lo que impide garantizar el rendimiento en documentos largos sin pruebas previas.
- La parte multimodal (mmproj) no está documentada en la model card; su comportamiento real no está verificado.
- Repositorio con 0 likes y fecha de creación en 2026: señal de adopción limitada y escasa validación comunitaria.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/gemma-4-31B-it-uncensored-heretic-Japanese-to-English-Translator-GGUF
- Modelo base: https://huggingface.co/llmfan46/gemma-4-31B-it-uncensored-heretic-Japanese-to-English-Translator
- Cuantizaciones imatrix: https://huggingface.co/mradermacher/gemma-4-31B-it-uncensored-heretic-Japanese-to-English-Translator-i1-GGUF
- Página de resumen del autor: https://hf.tst.eu/model#gemma-4-31B-it-uncensored-heretic-Japanese-to-English-Translator-GGUF
- Licencia Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license
- Guía de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- FAQ y solicitudes de cuantización: https://huggingface.co/mradermacher/model_requests
- Análisis de tipos de cuantización (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
