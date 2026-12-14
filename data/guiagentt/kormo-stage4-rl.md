# GUIAgentt/kormo-stage4-rl

## Resumen

kormo-stage4-rl es un modelo multimodal de tipo imagen-texto-a-texto desarrollado por GUIAgentt, identificado internamente como KORMo-Q35V-11B. Combina un LLM base de la familia KORMo-10B (en su variante SFT) con un codificador de visión y un módulo fusionador (merger) procedentes de Qwen3.5-9B, dando lugar a una arquitectura propia denominada `KormoQ35VForConditionalGeneration`. El modelo está especializado en tareas de comprensión visual y respuesta a preguntas sobre documentos, gráficos y contenido científico, con soporte de conversación multi-turno.

Esta versión corresponde a la etapa 4 de un pipeline de entrenamiento por fases, en la que se aplica aprendizaje por refuerzo con GRPO (group size 8) usando tres señales de recompensa: precisión, formato y calidad en coreano. El modelo se inicializa desde `kormo-stage3-sft` y se entrena con datos de DocVQA, TextVQA, ChartQA y ScienceQA filtrados por la tasa de acierto de la etapa 3. Su relevancia radica en que ejemplifica el patrón actual de modelos VLM pequeños (11,2 mil millones de parámetros) optimizados mediante RL para tareas de razonamiento visual, con foco explícito en el idioma coreano junto al inglés.

El repositorio ocupa 22,4 GB y los pesos están en formato safetensors. La licencia es "other" (no estándar), lo que exige revisar los términos del autor antes de cualquier uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | KormoQ35VForConditionalGeneration (LLM KORMo-10B + vision encoder/merger de Qwen3.5-9B) |
| Parametros totales | 11.212.634.864 (aproximadamente 11,2 mil millones) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | coreano (ko), ingles (en) |
| Licencia | other |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura de tipo VLM (vision-language model) que acopla un LLM de la familia KORMo-10B con el codificador de visión y el merger de Qwen3.5-9B. La clase de implementación es `KormoQ35VForConditionalGeneration`, cuyo código se distribuye en el archivo `q35v_model.py` dentro del repositorio. El pipeline declarado en el Hub es `image-text-to-text`, lo que confirma la entrada conjunta de imagen y texto y la salida de texto.

El entrenamiento se organiza en fases. La etapa 4 aplica GRPO (Group Relative Policy Optimization) con un tamaño de grupo de 8, partiendo del checkpoint `kormo-stage3-sft`. Las recompensas combinan tres criterios: exactitud de la respuesta, cumplimiento del formato esperado y calidad o corrección en coreano. Los datos de entrenamiento provienen del conjunto KORMo-VLM/Stage4, que incluye DocVQA, TextVQA, ChartQA y ScienceQA en formato de respuesta corta con soluciones de referencia, filtrados según la tasa de acierto alcanzada en la etapa 3. No se especifica el número total de tokens de entrenamiento ni la composición detallada del dataset más allá de estas fuentes.

## Capacidades

- Comprensión de imágenes y texto combinados (image-text-to-text) con generación de respuestas en lenguaje natural.
- Respuesta a preguntas sobre documentos (DocVQA), texto en imágenes (TextVQA), gráficos (ChartQA) y contenido científico (ScienceQA).
- Conversación multi-turno, según el tag `conversational` del Hub.
- Razonamiento visual orientado a respuestas cortas con soluciones de referencia.
- Soporte bilingüe coreano e inglés, con una recompensa específica de calidad en coreano durante el RL.
- No se documenta soporte de tool calling, function calling, agentes ni modo de razonamiento explícito (etiquetas think) en la información disponible.

## Casos de uso

- Extracción de información de documentos escaneados: el modelo puede recibir una imagen de factura, contrato o formulario y devolver respuestas cortas y estructuradas, aprovechando su entrenamiento específico en DocVQA y su recompensa de formato.
- Interpretación de gráficos y tablas en informes: adecuado para responder preguntas cuantitativas sobre gráficos de barras, líneas o tablas, gracias al entrenamiento en ChartQA.
- Asistencia educativa en ciencias: con ScienceQA como fuente de entrenamiento, puede resolver preguntas de respuesta corta con solución de referencia en contextos de física, química o biología.
- Atención al cliente con soporte visual en coreano: su bilingüismo ko/en y la recompensa específica en coreano lo hacen apto para conversaciones multi-turno donde el usuario adjunta capturas o documentos.
- Accesibilidad y lectura de texto en imágenes: transcripción y respuesta a preguntas sobre carteles, etiquetas o capturas de pantalla en inglés y coreano.
- Moderación o verificación de contenido visual con formato controlado: la recompensa de formato permite obtener salidas predecibles (por ejemplo, respuestas breves o etiquetas) en pipelines automatizados.
- Evaluación comparativa de VLMs en investigación: al ser un modelo de 11,2 B con pipeline de RL documentado, sirve como referencia para estudiar el efecto de GRPO en tareas de razonamiento visual.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita. Como referencia orientativa, un modelo de 11,2 B en safetensors en precisión nativa (probablemente bf16/fp16) requiere del orden de 22-24 GB de VRAM solo para pesos, más memoria para el codificador de visión y el KV cache; en cuantización de 8 bits rondaría 11-12 GB y en 4 bits unos 6-7 GB. Estos valores son estimaciones generales, no datos publicados por el autor.
- GPU recomendadas: no especificadas por el autor. Por tamaño, encajaría en A100 40/80 GB, H100, L40S o RTX 4090 (24 GB) en precisión nativa justa; en cuantización cabría en GPUs consumer de 12-16 GB.
- Cabe en consumer GPU: previsiblemente sí en RTX 4090 (24 GB) en bf16/fp16 y en GPUs de 12-16 GB con cuantización, aunque no hay confirmación oficial.
- Opciones de despliegue: no se documentan. El repositorio incluye código propio (`q35v_model.py`) y pesos safetensors, por lo que el despliegue requeriría cargar el modelo con la implementación del autor; no se indica compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| kormo-stage4-rl | 11,2 B | no disponible | other | Hugging Face (0 descargas, 0 likes) | VLM ko/en, RL con GRPO |
| Qwen3.5-9B (vision encoder/merger) | no disponible | no disponible | no disponible | no disponible | Componente de visión usado por este modelo |
| KORMo-10B-sft | no disponible | no disponible | no disponible | no disponible | LLM base del que parte este modelo |

No se dispone de datos de rendimiento ni de especificaciones completas de los modelos comparables en la información proporcionada, por lo que la comparativa se limita a la relación de componentes declarada por el autor.

## Limitaciones y advertencias

- Licencia "other": no es una licencia estándar abierta; es imprescindible revisar los términos del autor antes de cualquier uso comercial o redistribución.
- Idiomas limitados a coreano e inglés; no se garantiza un rendimiento adecuado en castellano ni en otras lenguas.
- Longitud de contexto no documentada, lo que impide planificar casos de uso con documentos o conversaciones largas.
- Riesgo de alucinación inherente a los modelos generativos, especialmente en preguntas visuales ambiguas o imágenes de baja calidad; el entrenamiento con recompensa de exactitud mitiga pero no elimina este riesgo.
- Repositorio sin descargas ni likes y creado recientemente: no hay evidencia comunitaria de validación ni de estabilidad en producción.
- El código de arquitectura es propio (`q35v_model.py`), lo que puede complicar la integración con frameworks estándar de inferencia.
- No se documentan sesgos conocidos ni evaluaciones de seguridad; en un modelo con foco en coreano conviene auditar el comportamiento en dominios sensibles.
- No se especifican requisitos de hardware ni recetas de cuantización oficiales, por lo que el despliegue eficiente queda a cargo del usuario.

## Enlaces

- Hugging Face: https://huggingface.co/GUIAgentt/kormo-stage4-rl
- No se han encontrado otros enlaces (papers, blogs, repos o demos) en la información disponible.
