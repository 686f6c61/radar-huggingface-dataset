# mradermacher/hemma-inkling-2-mini-v0.8-GGUF

## Resumen

hemma-inkling-2-mini-v0.8 es un modelo de lenguaje de aproximadamente 26.070 millones de parámetros desarrollado por el proyecto naiss-se, orientado a razonamiento, uso agéntico y generación de texto en sueco e inglés. Esta ficha cubre la versión cuantizada en GGUF publicada por mradermacher, que facilita su despliegue en entornos locales mediante llama.cpp y herramientas compatibles, con múltiples niveles de cuantización desde Q2_K hasta Q8_0.

El modelo base incorpora etiquetas que indican rasgos técnicos relevantes: es un merge de tipo dare-ties, con cuantización nvfp4 en su origen, y está etiquetado como orientado a razonamiento y agentes. Su licencia Apache 2.0 permite uso comercial sin restricciones significativas, lo que lo hace interesante para aplicaciones en producción que requieran un modelo de tamaño medio con buen equilibrio entre capacidad y requisitos de hardware.

La relevancia actual radica en la disponibilidad de cuantizaciones GGUF listas para usar, que reducen el peso del modelo de 26.000 millones de parámetros a rangos entre 11 y 28 GB según el nivel de compresión, permitiendo su ejecución en GPUs de consumo y en servidores con VRAM moderada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (no se detalla variante específica) |
| Parametros totales | 26.070.385.152 (26,07 mil millones) |
| Parametros activos | No disponible (no es MoE según la información disponible) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, mmproj-Q8_0, mmproj-f16 |
| Idiomas soportados | Sueco (sv), inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantizaciones estáticas), safetensors en el modelo base |

## Arquitectura y entrenamiento

No se dispone de información detallada sobre la arquitectura interna más allá de que se trata de un transformer de 26.070 millones de parámetros. Las etiquetas del modelo indican que es un merge de tipo dare-ties, técnica de fusión de pesos que combina múltiples modelos mediante interpolación con eliminación de tareas redundantes, y que el modelo base utilizó cuantización nvfp4 en su proceso de entrenamiento o publicación. También aparece la etiqueta "klarsprak", que sugiere un enfoque en lenguaje claro o simplificado, probablemente en sueco.

No se han publicado datos sobre el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron técnicas de RLHF o DPO. Las etiquetas "reasoning" y "agentic" indican que el modelo está optimizado para tareas de razonamiento multi-paso y uso como agente, pero no se especifica la metodología concreta empleada para lograr estas capacidades.

## Capacidades

- Generación de texto conversacional en sueco e inglés.
- Razonamiento multi-paso, según las etiquetas "reasoning" y "agentic".
- Capacidades orientadas a agentes, incluyendo posible soporte de tool calling (no confirmado explícitamente en la documentación).
- Capacidades multimodales: la presencia de archivos mmproj (multi-modal projection) en las cuantizaciones indica soporte de visión, aunque no se detallan las capacidades específicas.
- Etiqueta "klarsprak" sugiere especialización en lenguaje claro o simplificado en sueco.
- No se confirma soporte explícito de function calling ni de modo de pensamiento (thinking mode).

## Casos de uso

- Atención al cliente en sueco: el modelo puede gestionar conversaciones multi-turno en sueco con un enfoque de lenguaje claro (klarsprak), adecuado para servicios públicos o atención ciudadana donde la claridad del lenguaje es un requisito legal o de accesibilidad.
- Generación de documentación técnica en sueco e inglés: con 26.000 millones de parámetros y capacidades de razonamiento, puede redactar documentación bilingüe coherente para productos o servicios dirigidos a mercados nórdicos.
- Asistentes agénticos para automatización de tareas: las etiquetas "agentic" y "reasoning" sugieren que el modelo puede encadenar pasos de razonamiento para resolver tareas complejas, como la extracción y transformación de datos en pipelines internos.
- Análisis de imágenes con descripción en sueco: gracias a los archivos mmproj incluidos en las cuantizaciones GGUF, el modelo puede procesar imágenes y generar descripciones o respuestas en sueco e inglés, útil en aplicaciones de accesibilidad o catalogación.
- Desarrollo de chatbots especializados para administraciones públicas suecas: el enfoque en lenguaje claro y el soporte de sueco lo hacen adecuado para entornos donde se exige un lenguaje administrativo comprensible.
- Investigación en procesamiento de lenguaje natural para lenguas nórdicas: como modelo de 26B con licencia Apache 2.0, puede servir como base para fine-tuning en tareas específicas de sueco o para experimentos de fusión de modelos.
- Despliegue en entornos con recursos limitados: las cuantizaciones Q4_K_S (16,2 GB) y Q4_K_M (17,6 GB) permiten ejecutar el modelo en GPUs de consumo de gama alta (RTX 4090 con 24 GB) o en servidores con una sola GPU de 24 GB.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia según cuantización:
  - Q2_K (11,0 GB): aproximadamente 12-13 GB de VRAM.
  - Q3_K_S (12,7 GB): aproximadamente 14 GB.
  - Q4_K_S (16,2 GB): aproximadamente 17-18 GB.
  - Q4_K_M (17,6 GB): aproximadamente 19 GB.
  - Q5_K_M (20,0 GB): aproximadamente 21-22 GB.
  - Q6_K (23,6 GB): aproximadamente 25 GB.
  - Q8_0 (27,9 GB): aproximadamente 29-30 GB.
  - Los archivos mmproj añaden 0,4-0,7 GB adicionales si se usa la capacidad multimodal.
- GPU recomendadas: RTX 4090 (24 GB) para cuantizaciones Q4_K_M y Q5_K_M; A100 40 GB o H100 para Q6_K y Q8_0; GPUs con 16 GB pueden ejecutar Q3_K_M o IQ4_XS con margen ajustado.
- Cabe en GPU de consumo: sí, en RTX 4090 (24 GB) con cuantizaciones hasta Q5_K_M; en RTX 4080 (16 GB) con Q3_K_M o IQ4_XS; en GPUs de 12 GB solo con Q2_K y riesgo de desbordamiento.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, y cualquier runtime compatible con GGUF; el modelo base puede desplegarse con vLLM o TGI en formato safetensors.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| hemma-inkling-2-mini-v0.8 | 26,07B | No disponible | Apache 2.0 | GGUF y safetensors |
| Mistral Small 3 (24B) | 24B | 32K | Apache 2.0 | GGUF, safetensors |
| Gemma 3 27B | 27B | 128K | Gemma Terms | GGUF, safetensors |
| Qwen2.5 32B | 32B | 128K | Apache 2.0 | GGUF, safetensors |

La comparativa se basa en el tamaño de parámetros y la licencia; no se dispone de datos de rendimiento comparativo para hemma-inkling-2-mini-v0.8. La principal diferencia respecto a los alternativas es su enfoque específico en sueco y lenguaje claro, frente a modelos más generalistas y multilingües.

## Limitaciones y advertencias

- Sesgos conocidos: no se han documentado sesgos específicos, pero al estar entrenado principalmente en sueco e inglés, puede presentar un rendimiento inferior en otros idiomas.
- Riesgo de alucinación: no se han publicado evaluaciones de fidelidad; como todo modelo de 26B sin benchmarks públicos, existe riesgo de generación de información incorrecta, especialmente en dominios especializados.
- Limitaciones de contexto: la longitud de contexto no está documentada, lo que impide planificar aplicaciones que requieran ventanas largas.
- Restricciones de licencia: Apache 2.0 permite uso comercial sin restricciones, pero se recomienda verificar la licencia del modelo base naiss-se/hemma-inkling-2-mini-v0.8 por si hubiera términos adicionales no reflejados en esta ficha.
- Caveats para producción: las cuantizaciones estáticas (no imatrix) pueden degradar la calidad en niveles bajos (Q2_K, Q3_K_S); se recomienda Q4_K_M o superior para producción. La ausencia de benchmarks públicos dificulta la validación objetiva antes de desplegar.
- El modelo está etiquetado como "merge" y "dare-ties", lo que implica que su comportamiento puede ser menos predecible que el de un modelo entrenado desde cero, especialmente en tareas fuera de su dominio de especialización.

## Enlaces

- Hugging Face (cuantizaciones GGUF): https://huggingface.co/mradermacher/hemma-inkling-2-mini-v0.8-GGUF
- Modelo base: https://huggingface.co/naiss-se/hemma-inkling-2-mini-v0.8
- Página de descargas del cuantizador: https://hf.tst.eu/model#hemma-inkling-2-mini-v0.8-GGUF
- Guía de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Gráfica comparativa de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizaciones (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Página de solicitudes de cuantización: https://huggingface.co/mradermacher/model_requests
