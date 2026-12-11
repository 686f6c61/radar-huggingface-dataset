# mradermacher/mistral-7b-jondurbin-truthy-dpo-GGUF

## Resumen

mistral-7b-jondurbin-truthy-dpo-GGUF es una colección de cuantizaciones estáticas en formato GGUF del modelo CorticalStack/mistral-7b-jondurbin-truthy-dpo, publicadas por el usuario mradermacher. No se trata de un modelo entrenado desde cero, sino de una conversión a GGUF del checkpoint original, cuyo objetivo es facilitar la inferencia en CPU y GPU de consumo mediante llama.cpp y herramientas compatibles. El modelo subyacente es un fine-tuning de Mistral 7B (7.241.732.096 parámetros) ajustado con DPO (Direct Preference Optimization) sobre el dataset Truthy de jondurbin, orientado a mejorar la veracidad y reducir respuestas evasivas.

La relevancia de esta ficha radica en que permite ejecutar un modelo de 7B ajustado por preferencias en hardware modesto, con opciones de cuantización que van desde 2,8 GB (Q2_K) hasta 14,6 GB (f16). El contexto, la arquitectura base y los detalles de entrenamiento heredan las características de Mistral 7B, aunque la model card del repositorio no documenta explícitamente estos datos. La licencia Apache 2.0 facilita su uso comercial, pero conviene verificar las condiciones del modelo base original.

El repositorio fue creado el 18 de diciembre de 2024 y actualizado por última vez el 11 de diciembre de 2026. Cuenta con 64 descargas y 0 likes en el momento de la consulta, lo que indica una adopción muy limitada. Está etiquetado con los tags transformers, gguf, dpo, en, base_model y license:apache-2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Mistral 7B; no detallada en la model card) |
| Parametros totales | 7.241.732.096 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la model card (Mistral 7B base soporta 8.192 tokens; no confirmado para este fine-tuning) |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16 |
| Idiomas soportados | en (inglés) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (cuantizaciones estáticas); el modelo base original en safetensors |

## Arquitectura y entrenamiento

El modelo base es CorticalStack/mistral-7b-jondurbin-truthy-dpo, un fine-tuning de Mistral 7B. Mistral 7B es un transformer decoder-only con atención de ventana deslizante (sliding window attention), 32 capas, 32 cabezas de atención y dimensiones ocultas de 4.096, aunque la model card del repositorio GGUF no confirma estos detalles. El ajuste se realizó con DPO (Direct Preference Optimization), una técnica de alineación por preferencias que optimiza directamente el modelo para preferir respuestas elegidas frente a rechazadas, sin necesidad de un modelo de recompensa separado.

El dataset Truthy de jondurbin está diseñado para mejorar la veracidad del modelo, penalizando respuestas evasivas o excesivamente cautelosas y favoreciendo respuestas directas y factuales. No se dispone de información sobre el número de tokens de entrenamiento, la composición exacta del dataset ni si se aplicaron etapas adicionales de RLHF o SFT. Las cuantizaciones publicadas por mradermacher son estáticas (no imatrix); el propio autor indica que las versiones con imatrix están disponibles en un repositorio separado (mistral-7b-jondurbin-truthy-dpo-i1-GGUF).

## Capacidades

- Generación de texto en inglés con ajuste por preferencias orientado a la veracidad.
- Razonamiento y respuesta a preguntas de carácter factual, con menor tendencia a evasivas según el objetivo del dataset Truthy.
- Generación de código y matemáticas (capacidad heredada de Mistral 7B; no verificada en benchmarks para este fine-tuning).
- Soporte de conversación multi-turno (el modelo base es un fine-tuning de instrucciones/DPO; no se detalla la plantilla de chat en la model card).
- Capacidades multilingües limitadas: la model card declara únicamente inglés.
- No se documenta soporte de tool calling, function calling, agentes, visión, audio ni modo thinking en la información disponible.

## Casos de uso

- Asistente de preguntas y respuestas factuales en inglés: el ajuste DPO sobre Truthy busca reducir respuestas evasivas, por lo que es adecuado para consultas donde se espera una respuesta directa y concreta en lugar de un texto excesivamente cauteloso.
- Generación de texto en local con llama.cpp: las cuantizaciones Q4_K_M (4,5 GB) permiten ejecutar el modelo en CPU o en GPU de consumo con 6-8 GB de VRAM, útil para prototipos y entornos sin acceso a la nube.
- Chat multi-turno en aplicaciones de escritorio: integrable en frontends como LM Studio, Ollama o GPT4All que consumen GGUF, para asistentes personales en inglés.
- Evaluación de técnicas DPO: sirve como caso de estudio para comparar el comportamiento de un modelo ajustado por preferencias frente a su base Mistral 7B en tareas de veracidad.
- Filtrado y reescritura de textos: dado su enfoque en respuestas directas, puede emplearse para reformular textos evasivos o ambiguos en afirmaciones claras, siempre con revisión humana.
- Despliegue en entornos con restricciones de licencia: la licencia Apache 2.0 permite uso comercial, aunque debe verificarse la licencia del modelo base original y del dataset Truthy.
- Educación e investigación: modelo ligero para experimentar con cuantizaciones GGUF y medir el impacto de la cuantización en la calidad de respuestas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (según cuantización): Q2_K ~2,8 GB; Q4_K_M ~4,5 GB; Q6_K ~6,0 GB; Q8_0 ~7,8 GB; f16 ~14,6 GB. Añadir overhead de contexto y caché KV (aproximadamente 1-2 GB adicionales según longitud de contexto).
- GPU recomendadas: RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070/4080/4090 para cuantizaciones Q4-Q8; A100/H100 solo si se busca throughput alto o f16.
- Cabe en GPU de consumo: sí, desde una GTX 1660 6 GB con Q2_K/Q3_K_S, y cómodamente en RTX 3060 12 GB con Q5_K_M o Q6_K.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, GPT4All, text-generation-webui; para el modelo base en safetensors, vLLM o TGI (no aplicable directamente a estos GGUF).
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| mistral-7b-jondurbin-truthy-dpo-GGUF (este) | 7,24 B | no disponible (base Mistral 7B: 8.192) | Apache 2.0 | GGUF | Fine-tuning DPO sobre Truthy; solo inglés |
| Mistral-7B-Instruct-v0.2 (GGUF de TheBloke/mradermacher) | 7,24 B | 32.768 | Apache 2.0 | GGUF, safetensors | Modelo oficial de instrucciones, multilingüe parcial |
| Zephyr-7B-beta (GGUF) | 7,24 B | 32.768 | MIT | GGUF, safetensors | Fine-tuning DPO sobre Mistral 7B con dataset UltraChat/UltraFeedback |
| Llama-3.1-8B-Instruct (GGUF) | 8,03 B | 131.072 | Llama 3.1 Community License | GGUF, safetensors | Más reciente, contexto mucho mayor, licencia restrictiva |

La comparación con Zephyr-7B-beta es la más directa por compartir base Mistral 7B y entrenamiento DPO, aunque Zephyr usa un dataset distinto y tiene licencia MIT. Mistral-7B-Instruct-v0.2 ofrece contexto mayor y soporte multilingüe. Llama-3.1-8B-Instruct supera en contexto y rendimiento general, pero su licencia no es Apache 2.0.

## Limitaciones y advertencias

- Solo soporta inglés según la model card; no se garantiza un rendimiento adecuado en castellano u otros idiomas.
- Riesgo de alucinación inherente a los modelos de 7B; el ajuste Truthy busca reducirlo, pero no lo elimina.
- No se documentan sesgos específicos del fine-tuning; el modelo base Mistral 7B presenta sesgos conocidos de los datos web de entrenamiento.
- La longitud de contexto no está confirmada para este fine-tuning; asumir 8.192 tokens (base Mistral 7B) es una suposición, no un dato verificado.
- Las cuantizaciones de baja calidad (Q2_K, Q3_K_M) degradan notablemente la calidad; el propio autor marca Q3_K_M como "lower quality" y recomienda Q4_K_S/Q4_K_M o superiores.
- La licencia Apache 2.0 se aplica al repositorio GGUF, pero debe verificarse la licencia del modelo base CorticalStack/mistral-7b-jondurbin-truthy-dpo y del dataset Truthy antes de uso comercial.
- Adopción muy baja (64 descargas, 0 likes): no hay evidencia comunitaria de calidad ni de comportamiento en producción.
- No se documenta plantilla de chat ni formato de prompt; usar la del modelo base o probar formatos Mistral ([INST]...[/INST]).
- El repositorio incluye pesos en múltiples cuantizaciones (63,9 GB en total); descargar solo el archivo necesario.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/mistral-7b-jondurbin-truthy-dpo-GGUF
- Modelo base: https://huggingface.co/CorticalStack/mistral-7b-jondurbin-truthy-dpo
- Cuantizaciones imatrix: https://huggingface.co/mradermacher/mistral-7b-jondurbin-truthy-dpo-i1-GGUF
- Página de resumen del autor: https://hf.tst.eu/model#mistral-7b-jondurbin-truthy-dpo-GGUF
- Guía de uso de GGUF (README de TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Gráfico de calidad de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas de Artefact2 sobre cuantizaciones: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Solicitudes de cuantización: https://huggingface.co/mradermacher/model_requests
- Empresa del autor: https://www.nethype.de/
