# megatharun/Qwen3-VL-4B-Fine-Tuned-Weld-Detection

## Resumen

El modelo `megatharun/Qwen3-VL-4B-Fine-Tuned-Weld-Detection` es un ajuste fino por destilación de conocimiento del modelo multimodal Qwen3-VL-4B-Instruct, especializado en la detección de defectos en soldaduras sobre imágenes de radiografía industrial. Lo desarrolla el grupo NDT-Material Structural Integrity del Agensi Nuklear Malaysia (Malasia) como parte de un esfuerzo por construir sistemas de IA agéntica para inspección no destructiva (NDT). El modelo parte de la cuantización Q4_K_M en formato GGUF junto con el proyector multimodal `mmproj-F16.gguf`.

La propuesta técnica consiste en destilar el comportamiento de razonamiento del modelo grande Qwen3-VL-235B hacia el modelo pequeño de 4.000 millones de parámetros, alimentando pares imagen-cadena de pensamiento (CoT) generados por el modelo mayor. Las imágenes empleadas durante la destilación fueron preprocesadas con ecualización adaptativa de histograma (CLAHE) para mejorar el contraste de las radiografías. El resultado es un modelo que, con un prompt sencillo, produce una cadena de razonamiento que describe las características observadas en la imagen de soldadura y concluye el tipo de defecto.

Es relevante porque demuestra un patrón práctico de especialización vertical: tomar un VLM pequeño, destilar razonamiento desde un modelo 235B y desplegarlo en formato GGUF para inspección industrial. El repositorio ocupa 3,4 GB y acumula 296 descargas desde su publicación en octubre de 2026.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (vision-lenguaje), derivada de Qwen3-VL-4B-Instruct |
| Parametros totales | 4.022.468.096 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF Q4_K_M (pesos del LLM) y mmproj-F16 (proyector multimodal) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF |
| Modelo base | unsloth/Qwen3-VL-4B-Instruct-GGUF |
| Tamano del repositorio | 3,4 GB |
| Pipeline | no disponible |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Qwen3-VL-4B-Instruct: un transformer multimodal con un codificador visual y un proyector que inyecta las representaciones de imagen en el decodificador de lenguaje. El ajuste fino se realizó sobre la variante cuantizada Q4_K_M (LLM) y el proyector `mmproj-F16.gguf`, manteniendo el formato GGUF para despliegue con llama.cpp.

El entrenamiento se basó en destilación de conocimiento: se generaron pares de imagen y cadena de pensamiento con el modelo Qwen3-VL-235B y se usaron como datos de supervisión para el modelo de 4B. Todas las imágenes de radiografía industrial empleadas fueron tratadas con CLAHE para realzar el contraste local antes de la destilación. No se especifican en la información disponible el número de tokens de entrenamiento, la composición exacta del dataset, ni si hubo etapas de RLHF o DPO. El autor indica que los archivos se actualizarán periódicamente.

## Capacidades

- Generación de texto y razonamiento multimodal sobre imágenes de radiografía industrial.
- Cadena de pensamiento (CoT) inducida con un prompt sencillo: describe características de la soldadura y concluye el tipo de defecto.
- Detección y clasificación de defectos en soldaduras (weld defect detection).
- Procesamiento de imágenes radiográficas con contraste mejorado mediante CLAHE.
- Conversación multi-turno en formato conversacional (tag `conversational`).
- Compatibilidad con endpoints de inferencia (tag `endpoints_compatible`).
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible en la información proporcionada.
- Capacidades de audio o vídeo: no disponibles.

## Casos de uso

- Inspección radiográfica de soldaduras en producción: el modelo recibe la radiografía y emite una cadena de razonamiento con las características observadas y el tipo de defecto, sirviendo como primera pasada de triaje antes de la revisión humana.
- Control de calidad en fabricación de componentes estructurales: integrado en un pipeline que procesa lotes de imágenes CLAHE y marca las piezas con posibles discontinuidades para inspección prioritaria.
- Formación de inspectores NDT: el modelo genera explicaciones paso a paso de por qué una imagen presenta un defecto, útiles como material didáctico supervisado.
- Asistencia en campo con hardware modesto: al estar en GGUF Q4_K_M con 4B parámetros, puede ejecutarse en estaciones de trabajo con GPU de consumo o incluso CPU, lo que facilita su uso en entornos industriales sin infraestructura de datacenter.
- Componente de un agente de inspección: el autor lo enmarca en un sistema agéntico de NDT, donde el modelo actúa como módulo de percepción y razonamiento sobre la imagen dentro de un flujo mayor de decisión.
- Auditoría y trazabilidad documental: la salida en formato CoT permite registrar la justificación de cada clasificación de defecto, algo relevante en entornos con requisitos de calidad certificada.
- Prototipado rápido de especializaciones verticales: sirve como plantilla metodológica para destilar otros dominios de inspección visual usando un modelo grande como profesor.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 2,5-3 GB para los pesos Q4_K_M, más el proyector `mmproj-F16.gguf` y la caché KV; en la práctica, un entorno de 6-8 GB de VRAM es suficiente para contexto moderado.
- GPU recomendadas: RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4090; en datacenter, A100 o H100 no son necesarias para este tamaño.
- Cabe en GPU de consumo: sí, en cualquier GPU con 8 GB o más de VRAM; también es viable en CPU con llama.cpp.
- Opciones de despliegue: llama.cpp (formato nativo GGUF), Ollama, y servidores compatibles con endpoints de inferencia; vLLM y TGI no soportan GGUF de forma nativa sin conversión.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Especializacion | Licencia | Formato |
|---|---|---|---|---|---|
| Qwen3-VL-4B-Fine-Tuned-Weld-Detection | 4,02 B | no disponible | Defectos en soldadura (NDT) | Apache 2.0 | GGUF |
| Qwen3-VL-4B-Instruct | 4 B | no disponible | Vision-lenguaje general | Apache 2.0 | safetensors, GGUF |
| Qwen3-VL-235B | no disponible | no disponible | Vision-lenguaje general (profesor) | no disponible | no disponible |

La comparación directa con otros modelos especializados en inspección de soldaduras no está disponible en la información proporcionada. Frente a su base Qwen3-VL-4B-Instruct, la diferencia principal es la especialización vertical y el formato de despliegue ya cuantizado.

## Limitaciones y advertencias

- El modelo está entrenado exclusivamente sobre radiografías de soldadura tratadas con CLAHE; su rendimiento fuera de ese dominio o con imágenes sin ese preprocesamiento no está documentado.
- No se han publicado métricas cuantitativas (precisión, recall, F1) sobre conjuntos de validación independientes, por lo que no puede evaluarse su fiabilidad frente a un inspector humano.
- Riesgo de alucinación inherente a los modelos destilados con CoT: puede generar razonamientos plausibles pero incorrectos sobre defectos inexistentes o pasar por alto discontinuidades reales.
- Sesgos conocidos: no disponibles; el dataset de destilación no está descrito en composición ni balance de clases.
- Idiomas soportados no declarados; el comportamiento multilingüe no está verificado.
- Longitud de contexto no especificada, lo que limita la planificación de despliegues con prompts largos.
- Aunque la licencia es Apache 2.0 y permite uso comercial, el autor advierte que los archivos se actualizarán periódicamente, lo que puede introducir cambios de comportamiento entre versiones; conviene fijar una revisión concreta en producción.
- No debe usarse como sustituto de la inspección certificada: es una herramienta de asistencia y triaje, no un sistema de aceptación/rechazo con validez normativa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/megatharun/Qwen3-VL-4B-Fine-Tuned-Weld-Detection
- Modelo base: https://huggingface.co/unsloth/Qwen3-VL-4B-Instruct-GGUF
- Repositorio de Qwen3-VL: no disponible en la información proporcionada
- Paper o blog del ajuste fino: no disponible en la información proporcionada
- Demo: no disponible en la información proporcionada
