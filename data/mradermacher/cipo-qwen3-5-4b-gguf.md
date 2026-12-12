# mradermacher/CIPO-Qwen3.5-4B-GGUF

## Resumen

CIPO-Qwen3.5-4B-GGUF es la versión cuantizada en formato GGUF del modelo guosss/CIPO-Qwen3.5-4B, publicada por el usuario mradermacher. Se trata de un modelo de 4.205.751.296 parámetros (aproximadamente 4,2 mil millones) construido sobre una base Qwen3.5 y afinado con técnicas de aprendizaje por refuerzo (reinforcement learning) orientadas a recuperación de información (retrieval) y respuesta a preguntas (question-answering). La model card original etiqueta el modelo con las categorías cipo, reinforcement-learning, retrieval y question-answering.

El modelo resuelve tareas de pregunta-respuesta y recuperación aumentada, y su interés práctico radica en que combina un tamaño compacto (4B) con licencia Apache 2.0, lo que facilita su despliegue en entornos con recursos limitados. Al estar disponible en múltiples cuantizaciones GGUF (desde Q2_K hasta f16), puede ejecutarse en GPUs de consumo y en CPU mediante llama.cpp u Ollama.

La información pública disponible es escasa: la model card del repositorio GGUF es fundamentalmente una plantilla de mradermacher para cuantizaciones estáticas y no incluye detalles sobre arquitectura interna, datos de entrenamiento ni resultados de benchmarks. Todo lo que se detalla a continuación proviene de los metadatos del repositorio y de las etiquetas del modelo base, y se marca como "no disponible" cuando no hay dato verificable.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen3.5); detalles internos no disponibles |
| Parametros totales | 4.205.751.296 (aprox. 4,2 B) |
| Parametros activos | no disponible (no consta que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, Q4_K_S, IQ4_XS, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16, mmproj-Q8_0, mmproj-f16 |
| Idiomas soportados | en (inglés) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

El modelo base es guosss/CIPO-Qwen3.5-4B, del que se conoce el nombre y el tamaño (4,2 B de parámetros) pero no la arquitectura detallada. Por el nombre se infiere que parte de una familia Qwen3.5, presumiblemente un transformer decoder-only, aunque no se dispone de confirmación sobre número de capas, dimensión oculta, cabezas de atención ni mecanismos de atención lineal o decodificación especulativa.

El prefijo "CIPO" y las etiquetas reinforcement-learning, retrieval y question-answering sugieren un ajuste mediante aprendizaje por refuerzo orientado a tareas de recuperación y respuesta a preguntas, probablemente con recompensas basadas en relevancia o corrección de respuestas. No se dispone de información sobre el volumen de tokens de entrenamiento, la composición del dataset, el uso de RLHF/DPO ni de innovaciones técnicas concretas. La cuantización realizada por mradermacher es estática (quantize_version 2, output_tensor_quantised 1, convert_type hf), sin versiones weighted/imatrix disponibles en el momento de la publicación.

## Capacidades

- Generación de texto y respuesta a preguntas (pipeline declarado: question-answering).
- Recuperación de información (retrieval), según las etiquetas del modelo.
- Afinado mediante aprendizaje por refuerzo, orientado a mejorar la calidad de las respuestas en tareas de QA.
- Soporte multimodal aparente: el repositorio incluye ficheros mmproj (Q8_0 y f16), lo que indica que el modelo base podría tener capacidad de visión; no se detalla qué modalidades cubre.
- Conversacional (etiqueta conversational en los metadatos).
- Compatible con endpoints (etiqueta endpoints_compatible).
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: solo inglés declarado.
- Modo thinking, audio u otras capacidades especiales: no disponible.

## Casos de uso

- Respuesta a preguntas sobre documentación técnica: el modelo puede integrarse en un pipeline RAG para responder consultas a partir de fragmentos recuperados, aprovechando su afinado específico en retrieval y QA y su tamaño de 4B, que permite desplegarlo en una sola GPU.
- Asistente de soporte interno: al ser conversacional y compacto, puede gestionar diálogos multi-turno en inglés sobre bases de conocimiento corporativas, ejecutándose en local con llama.cpp u Ollama sin depender de servicios externos.
- Búsqueda semántica con generación aumentada: combinado con un índice vectorial, el modelo puede reordenar y sintetizar resultados de recuperación, dado su entrenamiento orientado a retrieval.
- Prototipado rápido de sistemas de QA: la disponibilidad de cuantizaciones desde Q2_K (2,1 GB) hasta Q8_0 (4,6 GB) permite iterar en portátiles y estaciones de trabajo sin GPU dedicada, usando la variante Q4_K_M como equilibrio entre calidad y velocidad.
- Extracción de respuestas en pipelines de datos: para tareas de pregunta-respuesta sobre lotes de documentos en inglés, el modelo puede procesarse por lotes con vLLM o llama.cpp servidor, reduciendo coste frente a modelos mayores.
- Evaluación de técnicas de RL para QA: investigadores pueden usar el modelo como referencia compacta para comparar el efecto del afinado por refuerzo frente a la base Qwen3.5 en tareas de recuperación.
- Despliegue en entornos con restricciones de privacidad: al ser Apache 2.0 y ejecutable en local, encaja en escenarios donde los datos no pueden salir de la infraestructura propia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (según cuantización): Q2_K ~2,1 GB; Q3_K_M ~2,4 GB; Q4_K_S ~2,7 GB; Q4_K_M ~2,8 GB; Q5_K_M ~3,2 GB; Q6_K ~3,6 GB; Q8_0 ~4,6 GB; f16 ~8,5 GB. Añadir ~0,5-0,8 GB si se usa el proyector multimodal mmproj.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM para cuantizaciones Q4; RTX 3060/4060, RTX 4090, A100 o H100 para las variantes de mayor precisión y para servir múltiples peticiones.
- Cabe en GPU de consumo: sí, en tarjetas con 6 GB o más para Q4_K_M y en 8 GB para Q8_0. Las variantes Q2 y Q3 pueden ejecutarse incluso en iGPU o CPU.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, text-generation-webui, vLLM (con soporte GGUF) y TGI. El repositorio declara compatibilidad con endpoints.
- Latencia y throughput estimados: no disponibles; dependen del hardware y de la cuantización elegida.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| CIPO-Qwen3.5-4B-GGUF | 4,2 B | no disponible | Apache 2.0 | GGUF | Afinado RL para retrieval/QA; solo inglés |
| Qwen3.5-4B (base) | 4,2 B | no disponible | según familia Qwen | safetensors/GGUF | Modelo base sin el afinado CIPO; referencia para comparar el efecto del RL |
| Qwen3-30B-A3B-abliterated-GGUF | 30 B (MoE, ~3 B activos) | no disponible | según Qwen | GGUF | Alternativa mayor de mradermacher; más capacidad pero requiere más VRAM |

No se dispone de datos de rendimiento comparativo entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- Solo se declara soporte de inglés; el rendimiento en castellano u otros idiomas no está garantizado.
- No hay información pública sobre sesgos, datos de entrenamiento ni evaluaciones de seguridad; el riesgo de alucinación es el habitual en modelos de 4B sin benchmarks publicados.
- La longitud de contexto no está documentada, lo que impide planificar su uso en escenarios de contexto largo.
- Las cuantizaciones Q2_K y Q3_K pueden degradar notablemente la calidad; se recomienda Q4_K_M o superior para producción.
- Aunque la licencia es Apache 2.0, conviene verificar las condiciones del modelo base guosss/CIPO-Qwen3.5-4B y de la familia Qwen3.5 antes de un uso comercial.
- El repositorio GGUF es una cuantización estática sin versiones imatrix; no se garantiza paridad exacta con el modelo en safetensors.
- La model card del repositorio GGUF no documenta el proceso de entrenamiento ni limitaciones específicas del modelo; la información técnica es muy limitada.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/CIPO-Qwen3.5-4B-GGUF
- Modelo base: https://huggingface.co/guosss/CIPO-Qwen3.5-4B
- Página de descargas de mradermacher: https://hf.tst.eu/model#CIPO-Qwen3.5-4B-GGUF
- Solicitudes de cuantización: https://huggingface.co/mradermacher/model_requests
- README de referencia para GGUF: https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Comparativa de cuantizaciones (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- GitHub de mradermacher: https://github.com/mradermacher
- Perfil en aimodels.fyi: https://www.aimodels.fyi/creators/huggingFace/mradermacher
