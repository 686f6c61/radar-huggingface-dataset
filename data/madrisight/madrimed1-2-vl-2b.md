# madrisight/madrimed1.2-VL-2B

## Resumen

MadriMed 1.2 VL 2B es un modelo de visión-lenguaje (VLM) compacto especializado en imagen médica, desarrollado por Madrisight como segunda iteración de su familia madriMed. Se construye mediante fine-tuning supervisado (SFT) y aprendizaje por refuerzo con GRPO sobre el modelo base Qwen/Qwen3-VL-2B-Thinking, lo que le aporta la arquitectura multimodal de Qwen3-VL y una ventana de contexto heredada del modelo original. Con 2.438.696.960 parámetros reales (según safetensors), está diseñado para razonamiento clínico estructurado sobre imágenes de radiología, patología, CT, MRI, rayos X y mamografías.

El modelo aborda el problema del razonamiento diagnóstico multimodal en entornos con recursos limitados: al ser un SLM (small language model) de 2B, puede desplegarse en hardware de consumo, incluido Apple Silicon vía MPS, según la propia model card. Su propuesta diferencial frente a la versión 1.0 es la reducción de alucinaciones (corrupción de tokens, repeticiones y sesgo positivo) y la imposición de un formato de razonamiento estructurado en cinco pasos: hallazgos clínicos clave, diagnóstico diferencial, eliminación de opciones, conclusión y elección final.

Es relevante ahora porque demuestra que un modelo de 2B parámetros puede competir en benchmarks de VQA médica como VQA-RAD, SLAKE, MedXpertQA, MedMCQA y PathVQA, áreas donde hasta hace poco dominaban modelos mucho mayores. Su licencia Apache 2.0 y su compatibilidad con transformers y endpoints lo hacen atractivo para prototipado clínico, investigación académica y evaluación de pipelines de decisión clínica asistida.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Vision-language transformer (Qwen3-VL, base Qwen/Qwen3-VL-2B-Thinking) |
| Parámetros totales | 2.438.696.960 |
| Parámetros activos | no disponible (no es MoE según la información disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible de forma explícita; el repo incluye safetensors en float32 según el ejemplo de la model card |
| Idiomas soportados | en (inglés) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |
| Pipeline | image-text-to-text |
| Tamaño del repo | 9,8 GB |
| Hardware de entrenamiento | Apple Silicon (MPS), según la model card |
| Método de entrenamiento | SFT + GRPO (RL) |

## Arquitectura y entrenamiento

MadriMed 1.2 VL 2B hereda la arquitectura multimodal de Qwen3-VL en su variante de 2B parámetros con modo "Thinking", lo que implica un transformer de visión-lenguaje con capacidad de razonamiento explícito (etiquetas think) antes de emitir la respuesta final. El modelo acepta múltiples imágenes por prompt, tal como muestra el ejemplo de la model card con dos imágenes mamográficas, y utiliza el procesador `AutoProcessor` junto con `Qwen3VLForConditionalGeneration` de la librería transformers.

El entrenamiento combina SFT sobre datos médicos multimodales con una fase de refuerzo mediante GRPO (Group Relative Policy Optimization). La model card menciona explícitamente el uso de "graduated correctness scoring" y "reasoning-integrity penalties" para forzar un formato estructurado y penalizar razonamientos incoherentes. No se especifica el número de tokens de entrenamiento ni la composición exacta del dataset, aunque los tags y benchmarks citados (VQA-RAD, SLAKE, MedXpertQA, MedMCQA, PathVQA) sugieren un corpus centrado en VQA médica, imágenes radiológicas e histopatológicas. Tampoco se detalla si hubo DPO adicional ni la composición lingüística más allá del inglés.

## Capacidades

- Generación de texto y razonamiento clínico estructurado en cinco pasos (hallazgos, diferencial, eliminación de opciones, conclusión y elección final).
- Comprensión de imágenes médicas: radiología, patología, histopatología, CT, MRI, rayos X y mamografías.
- Entrada multi-imagen en un mismo prompt (por ejemplo, pares de mamografías).
- Visual question answering (VQA) médica con opciones múltiples.
- Razonamiento diagnóstico y eliminación razonada de opciones incorrectas.
- Modo de razonamiento con etiquetas think heredado del modelo base Qwen3-VL-2B-Thinking.
- Soporte de chat multi-turno mediante `apply_chat_template` con roles system/user.
- Capacidad de ejecución en CPU y Apple Silicon (MPS) además de GPU.
- No se documenta soporte explícito de tool calling, function calling ni agentes multi-paso en la información disponible.
- Capacidades multilingües limitadas al inglés según el campo `language`.

## Casos de uso

- Apoyo a la docencia médica y preparación de exámenes tipo USMLE: el modelo está entrenado para responder con estructura de razonamiento clínico y eliminación de opciones, lo que encaja con preguntas de board review y casos clínicos comentados.
- Triaje preliminar de imágenes radiológicas en investigación: dado su soporte multi-imagen y su entrenamiento en CT, MRI y rayos X, puede emplearse para generar descripciones estructuradas de hallazgos en estudios retrospectivos, siempre con supervisión experta.
- VQA médica sobre histopatología: los tags y benchmarks PathVQA indican idoneidad para preguntas visuales sobre preparaciones histológicas, útil en herramientas de formación y anotación asistida.
- Prototipado de asistentes clínicos en hardware de consumo: al ejecutarse en MPS/CPU con 2B parámetros, permite desplegar demos locales de razonamiento multimodal sin infraestructura GPU dedicada.
- Evaluación comparativa de VLMs médicos: su licencia Apache 2.0 y su integración con transformers lo convierten en una línea base reproducible para comparar con modelos mayores en benchmarks como VQA-RAD o SLAKE.
- Generación de informes estructurados a partir de pares de imágenes (por ejemplo, mamografías bilaterales): el formato de cinco pasos facilita la conversión a plantillas de informe y la revisión por parte de radiólogos.
- Filtrado y priorización de casos en pipelines de investigación: puede clasificar y razonar sobre opciones diagnósticas en grandes lotes de imágenes médicas anonimizadas, siempre como herramienta de apoyo y no de diagnóstico autónomo.

## Benchmarks y rendimiento

La model card menciona mejoras en VQA-RAD y en "la mayoría de los otros benchmarks de evaluación", e incluye una gráfica comparativa, pero no se proporcionan cifras numéricas en la información disponible. Los benchmarks citados por nombre son VQA-RAD, SLAKE, MedXpertQA, MedMCQA y PathVQA.

No se han publicado resultados numéricos de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con 2,44B parámetros en float32 se requieren aproximadamente 9,8 GB de memoria (coincide con el tamaño del repo); en float16/bfloat16 bajaría a unos 4,9 GB, y en cuantizaciones de 8 bits o 4 bits a aproximadamente 2,5 GB y 1,3 GB respectivamente (estimaciones teóricas, no confirmadas por el autor).
- GPU recomendadas: no especificadas por el autor; por tamaño, una RTX 4090 (24 GB) o A100/H100 son holgadas en float32, y GPUs de 8-12 GB serían suficientes en precisión reducida.
- Cabe en GPU de consumo: sí, previsiblemente en RTX 3060 12 GB o superiores en float16, y en GPUs de 8 GB con cuantización.
- El autor documenta ejecución en Apple Silicon (MPS) y CPU con `dtype=torch.float32`.
- Opciones de despliegue: transformers (`Qwen3VLForConditionalGeneration`, `AutoProcessor`); el tag `endpoints_compatible` sugiere compatibilidad con Inference Endpoints de Hugging Face. No se documenta soporte explícito de vLLM, llama.cpp, Ollama ni TGI en la información disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Enfoque | Disponibilidad |
|---|---|---|---|---|---|
| MadriMed 1.2 VL 2B | 2,44B | no disponible | Apache 2.0 | VLM médico (SFT + GRPO) | Hugging Face, transformers |
| Qwen3-VL-2B-Thinking (base) | ~2B | no disponible | no disponible en la información | VLM generalista con modo thinking | Hugging Face |
| madriMed-VL-2B (versión 1.0) | ~2B | no disponible | no disponible en la información | VLM médico primera generación | Hugging Face |

No se dispone de datos de benchmarks ni de especificaciones de contexto de los modelos comparables en la información proporcionada, por lo que la comparación cuantitativa de rendimiento no está disponible.

## Limitaciones y advertencias

- Entrenado y evaluado únicamente en inglés; no se documenta soporte para castellano ni otros idiomas.
- Riesgo de alucinación persistente pese a las mejoras declaradas: la propia model card reconoce que la versión 1.0 sufría corrupción de tokens, repeticiones y sesgo positivo, y aunque afirma reducirlos, no aporta métricas cuantitativas que lo verifiquen.
- No es un dispositivo médico: no se documenta validación regulatoria (CE, FDA) ni estudios clínicos prospectivos; su uso en diagnóstico real no está respaldado por la información disponible.
- Sesgos de dataset: al entrenarse sobre benchmarks y corpus médicos en inglés, puede infrarepresentar poblaciones, patologías raras o contextos clínicos no occidentales.
- Longitud de contexto no especificada, lo que dificulta planificar casos con historiales largos o múltiples series de imágenes.
- El ejemplo de la model card trunca la salida de muestra, por lo que no se puede verificar la calidad completa del razonamiento estructurado.
- Licencia Apache 2.0 permite uso comercial, pero la responsabilidad legal y ética del uso clínico recae íntegramente en el implementador.
- Requiere `trust_remote_code=True`, lo que implica ejecutar código del repositorio y añade superficie de riesgo en producción.
- No se documenta soporte de tool calling ni de agentes, lo que limita su integración en pipelines automatizados complejos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/madrisight/madrimed1.2-VL-2B
- Versión anterior: https://huggingface.co/madrisight/madriMed-VL-2B
- Modelo base: https://huggingface.co/Qwen/Qwen3-VL-2B-Thinking
- Logo de Madrisight: https://raw.githubusercontent.com/krrish-v/all_huggingface/main/icon/madrisight_logo.png
- Gráfica de rendimiento: https://huggingface.co/api/resolve-cache/models/madrisight/madrimed1.2-VL-2B/f5f0db50cb4c5170cb4828944d8f50bf61f72540/madrimed1.2-VL%20_performance.png
- Imagen de ejemplo A: https://raw.githubusercontent.com/krrish-v/all_huggingface/main/input/MM-1-a.png
- Imagen de ejemplo B: https://raw.githubusercontent.com/krrish-v/all_huggingface/main/input/MM-1-b.png
