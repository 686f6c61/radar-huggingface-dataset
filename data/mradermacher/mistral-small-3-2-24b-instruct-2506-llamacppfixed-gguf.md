# mradermacher/Mistral-Small-3.2-24B-Instruct-2506-llamacppfixed-GGUF

## Resumen

Mistral-Small-3.2-24B-Instruct-2506 es un modelo de lenguaje e imagen de tipo transformer denso desarrollado por Mistral AI, publicado en junio de 2025 como actualización de la familia Mistral-Small 3.x. Esta ficha concreta corresponde a la cuantización GGUF estática realizada por mradermacher a partir de la versión intermedia de nicoboss, que a su vez corrige ciertos problemas de compatibilidad con llama.cpp del modelo original. El modelo cuenta con 23.572.403.200 parámetros totales (aproximadamente 24B) y está pensado para tareas de instrucción conversacional, generación de código, razonamiento y comprensión de imágenes.

La relevancia de esta publicación radica en que permite ejecutar un modelo de 24B con capacidades multimodales en hardware de consumo mediante cuantizaciones de 4 bits (Q4_K_M ocupa 14,4 GB), manteniendo la licencia Apache 2.0 del modelo original, lo que facilita su uso comercial sin restricciones adicionales. El modelo soporta 24 idiomas, incluido el castellano, y está etiquetado como `endpoints_compatible` y `conversational`, lo que indica compatibilidad con APIs de inferencia tipo OpenAI.

No se dispone de información detallada sobre la longitud de contexto, la composición del dataset de entrenamiento ni los resultados de benchmarks en la documentación proporcionada; estos datos se marcan como no disponibles cuando corresponde.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer denso (familia Mistral-Small 3.x), multimodal texto-imagen |
| Parámetros totales | 23.572.403.200 (≈24B) |
| Parámetros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible en la información proporcionada |
| Tipos de cuantización | Q2_K (9,0 GB), Q3_K_S (10,5 GB), Q3_K_M (11,6 GB), Q3_K_L (12,5 GB), IQ4_XS (13,0 GB), Q4_K_S (13,6 GB), Q4_K_M (14,4 GB), Q5_K_S (16,4 GB), Q5_K_M (16,9 GB), Q6_K (19,4 GB), Q8_0 (25,2 GB); además mmproj-Q8_0 (0,6 GB) y mmproj-f16 (1,0 GB) para el componente multimodal |
| Idiomas soportados | en, fr, de, es, pt, it, ja, ko, ru, zh, ar, fa, id, ms, ne, pl, ro, sr, sv, tr, uk, vi, hi, bn (24 idiomas) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantizaciones estáticas); el modelo base se distribuye en safetensors |

## Arquitectura y entrenamiento

La información proporcionada no detalla la arquitectura interna más allá de tratarse de un transformer denso de la familia Mistral-Small 3.x con capacidades multimodales (el repositorio incluye ficheros `mmproj`, que en llama.cpp corresponden al proyector visual que conecta un codificador de imagen con el modelo de lenguaje). No se especifican el número de capas, la dimensión oculta, el mecanismo de atención ni si emplea atención con ventana deslizante, aunque la familia Mistral-Small históricamente ha combinado atención completa y atención deslizante.

Tampoco se dispone de datos sobre el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron técnicas de RLHF, DPO o similares. La model card de esta ficha es únicamente la del cuantizador (mradermacher), que se limita a describir el proceso de cuantización estática a partir del modelo de nicoboss y no aporta información sobre el entrenamiento original. Se recomienda consultar la model card oficial de Mistral AI para obtener detalles sobre el preentrenamiento y el ajuste por instrucciones.

## Capacidades

- Generación de texto conversacional multi-turno en 24 idiomas, incluido el castellano.
- Comprensión de imágenes gracias al proyector multimodal incluido (ficheros `mmproj`), lo que permite tareas de descripción, respuesta a preguntas visuales y extracción de información de documentos.
- Generación de código y razonamiento sobre problemas de programación, al ser un modelo de la familia Instruct.
- Razonamiento matemático y lógico de nivel medio-alto, propio de un modelo de 24B ajustado por instrucciones.
- Soporte de tool calling / function calling, indicado por la etiqueta `endpoints_compatible` y por la naturaleza Instruct del modelo.
- Capacidad de razonamiento multi-paso y uso en flujos de agente, aunque no se documenta un modo "thinking" explícito.
- Compatibilidad con APIs de inferencia tipo OpenAI (etiqueta `endpoints_compatible`).
- No se documentan capacidades de audio ni de vídeo en la información disponible.

## Casos de uso

- Atención al cliente automatizada: el modelo puede gestionar conversaciones multi-turno en castellano y otros idiomas europeos, con la ventaja de ejecutarse en local mediante llama.cpp para cumplir requisitos de privacidad; la cuantización Q4_K_M cabe en 16 GB de VRAM.
- Asistente de código en el IDE: al ser un modelo Instruct de 24B con soporte de tool calling, puede integrarse en pipelines de CI/CD o en extensiones de editor para autocompletar, explicar y refactorizar código, ejecutándose en una RTX 4090 con Q4_K_M.
- Procesamiento de documentos con OCR y extracción de datos: el componente multimodal (`mmproj`) permite enviar imágenes de facturas, formularios o capturas y obtener campos estructurados, útil en back-office.
- Generación de contenido multilingüe: con 24 idiomas soportados, sirve para redactar y traducir textos de marketing o documentación técnica en castellano, francés, alemán, portugués, etc.
- Análisis de imágenes en entornos sanitarios o industriales: descripción de radiografías o inspección visual de piezas, siempre con supervisión humana y desplegado on-premise para evitar enviar datos sensibles a la nube.
- Chatbot de soporte interno sobre documentación corporativa: combinado con un sistema RAG, el modelo responde preguntas sobre manuales internos; su ventana de contexto (no documentada aquí) debe verificarse antes de desplegar.
- Prototipado rápido en investigación: al estar disponible en GGUF y con licencia Apache 2.0, permite experimentar con cuantizaciones de 2 a 8 bits en una sola GPU consumer sin coste de licencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card del cuantizador no incluye métricas de MMLU, HumanEval, GSM8K ni comparaciones con otros modelos; solo se aporta un gráfico externo sobre perplejidad relativa entre tipos de cuantización (enlace a `nethype.de`), que no constituye un benchmark de capacidades.

## Requisitos de hardware

- VRAM estimada para inferencia (solo pesos, sin caché KV): Q2_K ≈ 9 GB; Q3_K_M ≈ 12 GB; IQ4_XS ≈ 13 GB; Q4_K_M ≈ 14,5 GB; Q5_K_M ≈ 17 GB; Q6_K ≈ 19,5 GB; Q8_0 ≈ 25 GB. Añadir 0,6–1,0 GB si se usa el proyector multimodal y espacio adicional para la caché KV según contexto.
- GPU recomendadas: RTX 4090 (24 GB) para Q4_K_M–Q6_K; RTX 3090 (24 GB) similar; A100 40/80 GB o H100 para Q8_0 y contextos largos; RTX 4080/4070 Ti Super (16 GB) para Q4_K_S con contexto moderado.
- Cabe en GPU consumer: sí, en RTX 4090/3090 con Q4_K_M o Q5_K_M; en GPUs de 16 GB con Q4_K_S o IQ4_XS; en GPUs de 12 GB solo con Q3_K_M o inferiores, con pérdida de calidad notable.
- Opciones de despliegue: llama.cpp (formato nativo GGUF), Ollama, LM Studio, text-generation-webui, y servidores compatibles con la API de OpenAI mediante llama.cpp server. vLLM y TGI no consumen GGUF de forma nativa para este modelo, por lo que requerirían los pesos en safetensors.
- Latencia y throughput: no disponibles en la información proporcionada; dependerán del hardware y de la cuantización elegida.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Mistral-Small-3.2-24B-Instruct-2506 (esta ficha, GGUF) | 23,57B | no disponible | Apache 2.0 | GGUF | Multimodal, 24 idiomas, cuantizado por mradermacher |
| Mistral-Small-3.1-24B-Instruct (original) | ≈24B | no disponible | Apache 2.0 | safetensors | Versión previa de la misma familia; sin correcciones de llama.cpp |
| Gemma 3 27B Instruct | ≈27B | no disponible | Gemma license (uso comercial con restricciones) | safetensors, GGUF | Multimodal, licencia menos permisiva que Apache 2.0 |
| Qwen2.5 32B Instruct | ≈32B | no disponible | Apache 2.0 | safetensors, GGUF | Denso, sin visión en la variante base; mayor tamaño y VRAM |

La comparación se limita a datos públicos de tamaño y licencia; no se dispone de benchmarks comparativos en la información proporcionada para establecer diferencias de rendimiento.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la información disponible; como todo modelo entrenado con datos web, es probable que herede sesgos de género, raza y cultura, por lo que requiere evaluación específica antes de producción.
- Riesgo de alucinación: presente en modelos de esta escala, especialmente en tareas de razonamiento factual y citas; se recomienda RAG y verificación humana en dominios sensibles.
- Limitaciones de contexto e idioma: la longitud de contexto no se especifica en la documentación disponible y debe confirmarse en la model card original de Mistral AI; aunque se listan 24 idiomas, el rendimiento en idiomas de bajos recursos (ne, bn, sr) puede ser inferior al de inglés o castellano.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificación y redistribución con atribución; no obstante, el modelo base intermedio de nicoboss y las cuantizaciones de mradermacher deben citarse adecuadamente.
- Caveat de producción: esta es una cuantización de terceros, no oficial de Mistral AI; la calidad puede degradarse en cuantizaciones bajas (Q2_K, Q3_K_S) y el soporte de tool calling y multimodal debe validarse con el runtime concreto (llama.cpp, Ollama) antes de desplegar.
- El repositorio ocupa 162,8 GB por incluir todas las cuantizaciones; conviene descargar solo el fichero necesario.

## Enlaces

- Repositorio Hugging Face de esta cuantización: https://huggingface.co/mradermacher/Mistral-Small-3.2-24B-Instruct-2506-llamacppfixed-GGUF
- Modelo base intermedio (nicoboss): https://huggingface.co/nicoboss/Mistral-Small-3.2-24B-Instruct-2506-llamacppfixed
- Cuantizaciones imatrix del mismo autor: https://huggingface.co/mradermacher/Mistral-Small-3.2-24B-Instruct-2506-llamacppfixed-i1-GGUF
- Página de descargas del cuantizador: https://hf.tst.eu/model#Mistral-Small-3.2-24B-Instruct-2506-llamacppfixed-GGUF
- README de referencia de TheBloke sobre uso de GGUF: https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Gráfico de perplejidad por tipo de cuantización: https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas de Artefact2 sobre cuantizaciones: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Solicitudes de cuantización de mradermacher: https://huggingface.co/mradermacher/model_requests
