# ggufvault/MentX-MedGround-9B-GGUF

## Resumen

MentX-MedGround-9B-GGUF es la edición cuantizada en formato GGUF del modelo multimodal MentX-MedGround-9B, desarrollado por MentX-MedAI y convertida por ggufvault. Se trata de un modelo de visión y lenguaje (VLM) especializado en imagen médica, con capacidades de grounding visual (localización de lesiones), OCR de documentos clínicos y seguimiento longitudinal de estudios por imagen. Su linaje parte de Qwen3.5-9B, sobre el que se ha realizado un ajuste específico para el dominio médico.

El modelo resuelve un problema concreto: la interpretación y localización de hallazgos en imágenes diagnósticas con salida de texto estructurada, algo que los VLM generalistas de su tamaño abordan con mucha menor precisión (según los datos del autor, la puntuación en grounding de lesiones pasa de 8,1 en Qwen3.5-9B a 38,9). La publicación en GGUF Q4_K_M lo hace desplegable en hardware de consumo mediante llama.cpp, Ollama, LM Studio o Jan, sin necesidad de GPU de datacenter.

Es relevante ahora porque combina tres factores poco habituales en un solo paquete: un VLM de ~9,65 mil millones de parámetros, cuantización lista para ejecución local y licencia Apache 2.0, lo que facilita su evaluación en entornos hospitalarios o de investigación con restricciones de infraestructura. El repositorio se creó el 28 de diciembre de 2026 y no registra descargas ni "likes" en el momento de redactar esta ficha.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Qwen3_5ForConditionalGeneration (transformer multimodal con torre de visión) |
| Parámetros totales | 9.197.093.888 (metadatos del Hub); la model card indica 9,65B |
| Parámetros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | GGUF static K-Quants: Q8_0, Q6_K, Q5_K_M, Q4_K_M |
| Idiomas soportados | Chino (zh) e inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (con plantilla de chat ChatML embebida y archivo mmproj para la torre de visión) |

## Arquitectura y entrenamiento

El modelo base sigue la arquitectura Qwen3.5ForConditionalGeneration, un transformer multimodal con torre de visión que procesa imágenes mediante tokens especiales (`<|vision_start|>`, `<|image_pad|>`, `<|vision_end|>`) intercalados en la secuencia de texto. La plantilla Jinja2 embebida soporta además entradas de vídeo, aunque no se documenta el entrenamiento ni el uso real de esa modalidad. El modelo base pertenece a la familia Qwen3.5-9B de Alibaba, sobre la que MentX-MedAI realizó el ajuste de dominio médico.

No se han publicado en la información disponible detalles sobre el número de tokens de entrenamiento, la composición del dataset médico, ni si se aplicaron etapas de RLHF o DPO. Sí se conoce que el ajuste se orientó a tareas de percepción visual médica y razonamiento clínico, y que el modelo admite modo "thinking" mediante etiquetas think, con decodificación configurada a temperatura 0,0 y hasta 16.384 tokens de salida en las evaluaciones del autor. La cuantización GGUF fue realizada por ggufvault con la herramienta llama.cpp mediante conversión static K-Quant.

## Capacidades

- Generación de texto y razonamiento multimodal sobre imágenes médicas (radiología, documentos clínicos).
- Grounding visual y localización de lesiones (tarea MedDetect), con salida de coordenadas o regiones sobre la imagen.
- OCR de documentos médicos (MedOCR), con una puntuación reportada de 91,6.
- Clasificación de enfermedades a partir de imagen (MedClass).
- Razonamiento entre modalidades (cross-modal reasoning) en cinco tareas evaluadas.
- Soporte de decisiones clínicas en cuatro tareas evaluadas, aunque con rendimiento inferior al modelo base.
- Modo "thinking" con etiquetas think, activable mediante la plantilla ChatML (formato "Thinking-Ready").
- Soporte de tool calling / function calling con el formato `<tool_call>` y bloque `<tools>` en el prompt de sistema.
- Seguimiento longitudinal de estudios (tag `longitudinal-followup`), orientado a comparar imágenes de un mismo paciente en distintos momentos.
- Capacidad conversacional multi-turno con formato ChatML y tokens de parada `<|im_end|>` y `<|im_start|>`.
- Idiomas: chino e inglés únicamente.

## Casos de uso

- Localización y marcado de lesiones en radiología de investigación: el modelo devuelve grounding visual sobre la imagen (MedDetect 38,9 frente a 8,1 del base), útil para preanotar hallazgos en datasets de entrenamiento o para asistir en revisión preliminar.
- Digitalización de informes y documentos médicos: con MedOCR en 91,6, puede extraer texto estructurado de volantes, recetas o informes escaneados antes de pasarlos a un sistema de historia clínica electrónica.
- Seguimiento longitudinal de pacientes: el tag `longitudinal-followup` indica que el modelo está pensado para comparar estudios seriados del mismo paciente, por ejemplo evolución de una lesión entre dos tomografías.
- Clasificación preliminar de patologías en entornos de triaje: MedClass obtiene 72,4, por lo que puede apoyar una primera categorización de imágenes antes de la revisión humana.
- Asistente clínico de apoyo con tool calling: la plantilla soporta `<tool_call>`, de modo que puede invocar funciones para consultar bases de códigos diagnósticos, historiales o sistemas de gestión de estudios.
- Despliegue local en hospitales o centros con GPU modesta: al estar en GGUF Q4_K_M y con licencia Apache 2.0, es viable ejecutarlo en un equipo con una RTX 4090 o similar usando Ollama o llama.cpp, sin salida de datos a la nube.
- Evaluación comparativa de modelos médicos: sirve como referencia de código abierto para reproducir los resultados publicados por el autor (12 tareas, 441 preguntas) en laboratorios de IA médica.

## Benchmarks y rendimiento

Datos copiados de la model card del modelo base (evaluación propia del autor, "Self-Test", sin cuantizar):

| Dimensión / sub-tarea | Qwen3.5-9B (base) | MentX-MedGround-9B | Delta |
|---|---:|---:|---:|
| MedDetect (grounding de lesiones) | 8,1 | 38,9 | +30,8 (4,80×) |
| MedOCR (OCR de documentos médicos) | 61,2 | 91,6 | +30,4 |
| MedClass (clasificación de enfermedades) | 75,9 | 72,4 | -3,5 |
| Percepción visual (media de categoría) | 48,4 | 67,6 | +19,2 |
| Razonamiento cross-modal (5 tareas) | 29,8 | 30,8 | +1,0 |
| Apoyo a decisión clínica (4 tareas) | 66,6 | 61,4 | -5,2 |
| Total (12 tareas / 441 preguntas) | 48,3 | 53,3 | +5,0 |

Configuración de decodificación usada por el autor: modo thinking, vLLM 0.30.0, temperatura 0,0, max_tokens 16.384. Los modelos comparados en el informe son Kimi-K3.1-Pro, LingSante-3.1-air-VL, Sage-Med-Preview, Qwen3.5-397B-A17B, Qwen3.5-35B-A3B y Qwen3.5-9B, aunque la información disponible no incluye la tabla completa de resultados por modelo. Advertencia: los benchmarks corresponden al modelo sin cuantizar; no hay datos publicados sobre degradación por la cuantización Q4_K_M.

## Requisitos de hardware

- VRAM estimada para inferencia: los pesos en Q4_K_M de un modelo de ~9,2-9,65B ocupan alrededor de 5-6 GB; con el archivo mmproj de la torre de visión y la caché KV, el total razonable ronda los 7-9 GB para contextos moderados.
- El tamaño del repositorio completo es de 7,2 GB e incluye varias cuantizaciones (Q8_0, Q6_K, Q5_K_M, Q4_K_M).
- GPU recomendadas: cualquier GPU con 8-12 GB de VRAM para Q4_K_M (RTX 3060 12GB, RTX 4070, RTX 4090); A100/H100 solo si se busca alto throughput o contextos muy largos.
- Cabe en GPU de consumo: sí, con RTX 3060 12GB o superior en Q4_K_M. Para Q8_0 harían falta unos 10-12 GB adicionales sobre lo anterior.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan y Open WebUI para GGUF; vLLM 0.30.0 fue el motor usado en la evaluación del modelo base (peso sin cuantizar).
- Latencia y throughput estimados: no disponibles. No se han publicado cifras de tokens/s para esta cuantización.
- La tokenización con imágenes exige cargar también el archivo `mmproj` del repositorio; sin él, el modelo funciona solo como LLM de texto.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MentX-MedGround-9B-GGUF | 9,2B (Hub) / 9,65B (card) | No disponible | VLM médico con grounding | Apache 2.0 | GGUF en HF |
| Qwen3.5-9B | ~9B | No disponible | VLM generalista | No disponible en esta información | HF (referenciado) |
| Qwen3.5-35B-A3B | MoE 35B (A3B activos) | No disponible | VLM generalista | No disponible | HF (referenciado) |
| Sage-Med-Preview | No disponible | No disponible | VLM médico con thinking | No disponible | No disponible |
| LingSante-3.1-air-VL | No disponible | No disponible | VLM médico con thinking | No disponible | No disponible |

Los tres modelos comparados aparecen en el informe de evaluación del autor con modo thinking activado, pero no se dispone de sus resultados numéricos por tarea ni de sus fichas en la información proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la información disponible. Al ser un modelo entrenado sobre datos médicos de origen presumiblemente hospitalario, es esperable sesgo de dominio y posible infrarrepresentación de poblaciones, equipos de imagen y patologías poco frecuentes.
- Riesgo de alucinación: presente por naturaleza en modelos de lenguaje; en dominio médico puede generar descripciones plausibles pero incorrectas. El dato de clasificación de enfermedades (MedClass, 72,4 frente a 75,9 del base) muestra que el ajuste puede empeorar tareas de clasificación, por lo que no debe usarse como diagnóstico autónomo.
- Rendimiento clínico inferior al base: el modelo pierde 5,2 puntos en apoyo a decisión clínica respecto a Qwen3.5-9B, lo que sugiere que la especialización en percepción visual se hace a costa del razonamiento clínico general.
- Idiomas: solo chino e inglés; el castellano no está soportado explícitamente.
- Licencia: Apache 2.0 permite uso comercial y modificación sin restricciones significativas, pero el uso clínico real está sujeto a regulación sanitaria (MDR/FDA), y no se dispone de información sobre evaluaciones clínicas regulatorias.
- La cuantización Q4_K_M introduce pérdida de precisión; no hay benchmarks publicados de la versión cuantizada para cuantificar el impacto.
- El repositorio tiene 0 descargas y 0 "likes" y se creó el 28 de diciembre de 2026; no hay evidencia de uso comunitario ni de mantenimiento continuado.
- El autor de la cuantización es ggufvault y el modelo base es MentX-MedAI; cualquier problema de datos o entrenamiento del original afecta a esta edición.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/ggufvault/MentX-MedGround-9B-GGUF
- Modelo base (sin cuantizar): https://huggingface.co/MentX-MedAI/MentX-MedGround-9B
- Linaje Qwen3.5-9B: https://huggingface.co/Qwen/Qwen3.5-9B
- Perfil del cuantizador: https://huggingface.co/ggufvault
- Logo/brand assets: https://huggingface.co/datasets/ggufvault/brand-assets/resolve/main/ggufvault_logo.png
- Gráfica de evaluación del modelo base: https://huggingface.co/MentX-MedAI/MentX-MedGround-9B/resolve/main/assets/eval_overview.png
- Herramienta de cuantización: https://github.com/ggml-org/llama.cpp
