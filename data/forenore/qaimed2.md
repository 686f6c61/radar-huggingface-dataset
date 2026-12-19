# Forenore/qAImed2

## Resumen

qAImed2 (nombre de marca SPARM/qAImed2) es una adaptación multimodal de dominio médico construida sobre google/medgemma-2-26B-A4B-it, publicada por el usuario Forenore en Hugging Face. Se trata de un modelo de arquitectura Gemma 4 en configuración de mezcla de expertos (MoE) con unos 25.800 millones de parámetros totales y aproximadamente 3.800 millones activos por token, capaz de procesar texto e imágenes (incluidas imágenes médicas) y generar texto.

El checkpoint publicado es, según la propia model card, un punto de partida para fine-tuning posterior: los pesos en safetensors (BF16) son idénticos byte a byte al modelo base de Google, sin cambios en arquitectura ni en el campo model_type. El valor añadido del repositorio es la distribución en formatos listos para uso: safetensors para entrenamiento con Transformers/PEFT y archivos GGUF (Q4_K_M y un proyector de visión BF16) para inferencia en llama.cpp.

Es relevante porque ofrece un punto de entrada práctico para investigadores que quieran especializar un modelo médico multimodal de 26B con ventana de contexto de hasta 262.144 tokens, sin tener que reconstruir el pipeline de conversión a GGUF, y con soporte declarado de ruso e inglés, tool calling y modo de razonamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Gemma4ForConditionalGeneration (model_type: gemma4), transformer MoE multimodal |
| Parametros totales | ~25,8B (25.805.936.206 según metadatos del Hub) |
| Parametros activos | ~3,8B por token |
| Longitud de contexto | hasta 262.144 tokens (256K) |
| Tipos de cuantizacion | BF16 (safetensors) y Q4_K_M (GGUF); no se listan otras cuantizaciones |
| Idiomas soportados | ruso e inglés (según la model card); no disponibles en metadatos del Hub |
| Licencia | health-ai-developer-foundations (license: other) |
| Formato de pesos | safetensors (BF16, sharded en 2 archivos) y GGUF (Q4_K_M + mmproj BF16) |

Datos adicionales: 128 expertos con 8 activos más 1 compartido, 30 capas, vocabulario de 262.144 tokens, tamaño del repositorio 51,6 GB, pipeline image-text-to-text.

## Arquitectura y entrenamiento

La arquitectura es Gemma 4 en variante MoE multimodal (Gemma4ForConditionalGeneration), con 30 capas y 128 expertos de los cuales se activan 8 más un experto compartido por token. Esto da un ratio de activación bajo (~3,8B de 25,8B), lo que reduce el coste computacional por token frente a un modelo denso del mismo tamaño. El modelo es multimodal: acepta texto e imágenes (la model card menciona también vídeo) y produce texto, con un proyector de visión separado (mmproj) en el ecosistema GGUF.

No se dispone de información sobre el entrenamiento específico de esta adaptación: la model card indica explícitamente que los pesos safetensors coinciden byte a byte con google/medgemma-2-26B-A4B-it, por lo que no hubo fine-tuning adicional en este checkpoint. Tampoco se detallan en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si el modelo base empleó RLHF o DPO. Sí se menciona que el modelo base es un modelo instruct (sufijo -it) y que la plantilla de chat canónica de Gemma 4 está integrada en los archivos GGUF.

## Capacidades

- Generación de texto y razonamiento multimodal: entrada de texto e imágenes, salida de texto.
- Comprensión de imágenes médicas (radiografías, ECG y similares, según el uso previsto de MedGemma).
- Tool calling / function calling declarado en la model card.
- Modo de razonamiento configurable mediante el parámetro enable_thinking en el procesador (etiquetas think).
- Contexto largo de hasta 256K tokens, útil para historiales clínicos extensos o múltiples estudios.
- Multilingüe limitado: ruso e inglés.
- Capacidad de vídeo como entrada mencionada en la model card (sin detalles de implementación).
- Base para fine-tuning con Transformers, PEFT/LoRA y Unsloth.

## Casos de uso

- Fine-tuning de dominio médico: el checkpoint sirve como punto de partida para LoRA/PEFT sobre datos propios (informes radiológicos, protocolos clínicos) gracias a que mantiene la arquitectura original y es compatible con Transformers 5.16.1 o superior.
- Asistente de lectura de estudios de imagen: con el proyector de visión (mmproj-BF16.gguf) y llama.cpp, el modelo puede recibir una imagen médica y generar una descripción estructurada o un borrador de informe para revisión humana.
- Soporte a la documentación clínica: resumen y estructuración de historiales largos aprovechando la ventana de 256K tokens, por ejemplo consolidando múltiples notas de evolución en un resumen cronológico.
- Investigación en NLP médico en ruso: es uno de los pocos modelos médicos multimodales de este tamaño con soporte declarado de ruso, útil para corpus clínicos en ese idioma.
- Despliegue en entornos con recursos limitados: la versión Q4_K_M (~16 GB) más el proyector (~1,2 GB) permite ejecutar el modelo en una GPU de consumo de 24 GB o incluso en CPU, algo inviable con un denso de 26B en BF16.
- Prototipado de agentes médicos con tool calling: integración en pipelines que consulten bases de terminología médica o calculadoras clínicas mediante function calling, con el modelo como orquestador.
- Evaluación comparativa de modelos médicos: al ser un checkpoint sin modificar respecto al base, sirve como referencia reproducible en benchmarks internos antes de aplicar fine-tuning.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card no incluye métricas (MMLU, MedQA, HumanEval u otras) ni comparativas numéricas con el modelo base.

## Requisitos de hardware

- VRAM estimada en BF16: alrededor de 52 GB de pesos (25,8B × 2 bytes), más overhead de activaciones y KV cache; requiere al menos una GPU de 80 GB (A100/H100) o reparto multi-GPU.
- VRAM estimada en Q4_K_M: ~16 GB para el modelo de lenguaje más ~1,2 GB del proyector de visión; en torno a 18-20 GB con contexto moderado, lo que cabe en una RTX 4090 (24 GB) o RTX 3090.
- En CPU: viable gracias al ratio MoE (~3,8B activos), según la propia model card, con rendimiento notablemente superior a un denso de 26B; no se aportan cifras de tokens por segundo.
- Opciones de despliegue: llama.cpp (llama-server con API compatible con OpenAI, llama-cli), Transformers con AutoModelForMultimodalLM (requiere transformers >= 5.16.1), PEFT/LoRA y Unsloth para entrenamiento. No se mencionan vLLM, TGI ni Ollama en la información disponible.
- Nota de compatibilidad: la arquitectura gemma4 solo está soportada en versiones recientes de llama.cpp (master de diciembre de 2026 o posterior).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Modalidad | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| qAImed2 (Forenore) | ~25,8B totales / ~3,8B activos (MoE) | 256K | texto + imagen/vídeo → texto | health-ai-developer-foundations | Hugging Face (safetensors + GGUF) |
| google/medgemma-2-26B-A4B-it | ~25,8B / ~3,8B activos (MoE) | 256K | texto + imagen/vídeo → texto | health-ai-developer-foundations | Hugging Face |
| MedGemma (generación anterior) | no disponible en la información | no disponible | texto + imagen | health-ai-developer-foundations | Hugging Face |

La comparativa más directa es con el propio modelo base de Google: qAImed2 no modifica los pesos, por lo que su rendimiento será idéntico al de google/medgemma-2-26B-A4B-it; la diferencia está en la distribución de artefactos GGUF y el proyector de visión empaquetados. No hay datos de benchmarks para comparar con alternativas médicas de otros proveedores.

## Limitaciones y advertencias

- No apto para uso clínico: la model card advierte explícitamente que el modelo no debe usarse para diagnóstico autónomo, prescripción de tratamiento ni otras decisiones clínicas; las respuestas pueden ser erróneas o incompletas y deben ser revisadas por profesionales cualificados.
- Riesgo de alucinación: al ser un modelo de lenguaje médico sin fine-tuning específico en este checkpoint, puede generar contenido plausible pero incorrecto; se recomienda temperatura baja (por ejemplo 0,2) en tareas técnicas.
- Licencia restrictiva: la licencia health-ai-developer-foundations impone términos de uso específicos para IA sanitaria; es necesario revisar los términos antes de cualquier uso comercial o despliegue en producción.
- Idiomas limitados: solo ruso e inglés según la model card; el rendimiento en castellano no está garantizado ni documentado.
- Compatibilidad de herramientas: requiere transformers >= 5.16.1 (la rama 4.x no soporta gemma4) y una versión muy reciente de llama.cpp; versiones antiguas fallarán al cargar el modelo.
- Sesgos: no se documentan sesgos conocidos en la información disponible, pero al heredar los pesos del modelo base, arrastra los sesgos de los datos de entrenamiento de MedGemma.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: no hay evidencia comunitaria de validación ni informes de uso en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Forenore/qAImed2
- Modelo base: https://huggingface.co/google/medgemma-2-26B-A4B-it
- Términos de licencia Health AI Developer Foundations: https://developers.google.com/health-ai-developer-foundations/terms
- Repositorio de llama.cpp: https://github.com/ggml-org/llama.cpp
