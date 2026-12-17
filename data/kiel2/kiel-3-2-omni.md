# kiel2/kiel-3.2-Omni

## Resumen

kiel-3.2-Omni es un modelo fundacional omni-modal desarrollado por KielTech, presentado como un ajuste fino iterativo de kiel-3-Omni sobre la arquitectura Janus de DeepSeek-AI. Se distribuye como pesos completamente fusionados (sin adaptadores LoRA en inferencia) bajo la clase `MultiModalityCausalLM` con el procesador `VLChatProcessor`, lo que permite cargarlo directamente con `transformers` y las utilidades del repositorio Janus.

El modelo se organiza en torno a cuatro pilares: texto y razonamiento con bloques explícitos de cadena de pensamiento (etiquetas think), comprensión visual (VQA, OCR, análisis de gráficas), generación de imágenes y síntesis de voz con enrutado de audio. Su propuesta diferencial es combinar percepción visual, generación de imagen y salida de audio en un único checkpoint con razonamiento auditable paso a paso.

La relevancia actual del modelo es limitada: el repositorio tiene 10 descargas y 1 like en el momento de la consulta, no publica resultados de benchmarks ni especificaciones de parámetros o contexto, y la información disponible procede únicamente de la model card del autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Janus `MultiModalityCausalLM` con `VLChatProcessor` (transformer multimodal) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; la model card usa float16 en el ejemplo) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (libreria `transformers`; repo de 5,6 GB) |

## Arquitectura y entrenamiento

La arquitectura se basa en el framework Janus de DeepSeek-AI, un modelo causal multimodal (`MultiModalityCausalLM`) que unifica comprensión visual y generación de imágenes mediante representaciones de entrada separadas para cada modalidad. Sobre esa base, KielTech ha realizado un ajuste fino iterativo partiendo de kiel-3-Omni (`kiel2/kiel-3-Omni`), con los pesos ya fusionados en un checkpoint autónomo, de modo que no se requiere cargar adaptadores LoRA en el momento de la inferencia.

La model card menciona cuatro pilares funcionales (texto y razonamiento, visión, generación de imagen y audio), pero no detalla el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron técnicas de RLHF, DPO u otras. Tampoco se documentan innovaciones técnicas concretas como decodificación especulativa o atención lineal. El único mecanismo destacado explícitamente es la emisión de bloques de razonamiento paso a paso mediante etiquetas think, pensados para hacer auditable la cadena de pensamiento en matemáticas y código.

## Capacidades

- Generación de texto y razonamiento con bloques explícitos de cadena de pensamiento (etiquetas think) para trazabilidad paso a paso.
- Resolución de problemas matemáticos y síntesis de código, según los tags y la descripción del autor.
- Comprensión visual: respuesta a preguntas sobre imágenes (VQA), OCR y análisis de gráficas y diagramas.
- Generación de imágenes a partir de prompts de texto dentro de la misma pila multimodal.
- Síntesis de voz y enrutado de salida de audio ("audio speech routing").
- Procesamiento multimodal combinado: la API de ejemplo acepta conversaciones con marcadores de imagen y rutas de ficheros de imagen junto al texto.
- No se documenta soporte de tool calling, function calling ni flujos de agentes multi-paso.
- Capacidades multilingües: no disponibles (no se declaran idiomas soportados).

## Casos de uso

- Análisis de gráficas y documentos financieros: el modelo recibe una imagen de una gráfica y devuelve una explicación de la tendencia matemática subyacente, con el razonamiento separado en etiquetas think para revisión humana antes de publicar el resultado.
- Digitalización y extracción de texto (OCR): procesamiento de capturas, formularios o páginas escaneadas para obtener texto estructurado, aprovechando la pila de visión del checkpoint sin necesidad de un pipeline OCR independiente.
- Asistente de estudio de matemáticas: resolución guiada de problemas con la cadena de razonamiento expuesta, útil para que el estudiante audite cada paso en lugar de recibir solo la respuesta final.
- Generación de recursos visuales para documentación técnica: creación de ilustraciones o esquemas a partir de descripciones textuales usando el pilar de generación de imagen del mismo modelo.
- Prototipado de interfaces de voz: generación de respuestas habladas en flujos de asistente mediante el enrutado de audio, adecuado para demos y pruebas de concepto.
- Revisión de código con contexto visual: análisis de capturas de errores, diagramas de arquitectura o pizarras junto a fragmentos de código para proponer correcciones, combinando percepción visual y generación de código en una sola llamada.
- Evaluación comparativa de modelos multimodales: al ser un checkpoint pequeño en disco (5,6 GB) y con licencia MIT, sirve como banco de pruebas para experimentos de investigación sobre razonamiento multimodal.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma exacta; el repositorio ocupa 5,6 GB en safetensors y la model card carga el modelo en `float16` sobre CUDA, lo que sugiere un requisito mínimo en el entorno de 6-8 GB de VRAM en fp16, más el coste adicional de los componentes de visión y audio.
- GPU recomendadas: no especificadas por el autor. Por el tamaño del checkpoint, cabría en GPUs de consumo como RTX 3060 12 GB, RTX 4070 o RTX 4090 en fp16; para servir en producción se recomendarían A100 o H100, aunque no hay datos publicados que lo confirmen.
- Cabe en GPU de consumo: probablemente sí en modelos con 8 GB o más en fp16, siempre que se añada el overhead del procesador visual; no confirmado por el autor.
- Opciones de despliegue: la model card solo documenta carga con `transformers` (`MultiModalityCausalLM.from_pretrained`) y las utilidades del repositorio Janus (`VLChatProcessor`). No se mencionan vLLM, llama.cpp, Ollama ni TGI, y el formato safetensors no es directamente compatible con llama.cpp sin conversión a GGUF.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Modalidades | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| kiel-3.2-Omni | no disponible | no disponible | texto, vision, imagen, audio | MIT | Hugging Face (`kiel2/kiel-3.2-Omni`) |
| Janus (DeepSeek-AI) | no disponible en la informacion | no disponible | texto, vision, generacion de imagen | MIT (segun el repositorio Janus) | GitHub y Hugging Face |
| kiel-3-Omni (`kiel2/kiel-3-Omni`) | no disponible | no disponible | texto, vision, imagen, audio | MIT | Hugging Face |

kiel-3.2-Omni se posiciona como una evolución iterativa de kiel-3-Omni sobre la misma base Janus, con pesos fusionados y sin adaptadores. No hay datos de rendimiento que permitan comparar calidad frente a sus predecesores o frente a otros modelos omni-modales.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados por el autor; al no declararse la composición del dataset de entrenamiento, no es posible evaluar sesgos de idioma, género o dominio.
- Riesgo de alucinación: no se han publicado evaluaciones de fidelidad; en tareas de OCR y análisis de gráficas conviene validar las salidas contra la imagen original.
- Limitaciones de contexto e idioma: la longitud de contexto y los idiomas soportados no están disponibles, lo que impide planificar despliegues multilingües o con ventanas largas.
- Restricciones de licencia: licencia MIT, permisiva para uso comercial, pero sin garantías ni cláusulas de responsabilidad por parte del autor.
- Caveats para producción: el modelo tiene un uso muy bajo (10 descargas, 1 like), no publica benchmarks y depende de `trust_remote_code=True` y del repositorio Janus externo, lo que introduce riesgo de cadena de suministro en código de confianza. La generación de imagen y audio en un mismo checkpoint añade complejidad de despliegue y consumo de VRAM no cuantificado.
- El ejemplo de la model card usa `torch.float16`; no se documenta comportamiento en bfloat16 ni cuantizaciones de menor precisión.

## Enlaces

- Hugging Face: https://huggingface.co/kiel2/kiel-3.2-Omni
- Repositorio Janus (DeepSeek-AI): https://github.com/deepseek-ai/Janus
- Modelo base declarado: https://huggingface.co/kiel2/kiel-3-Omni
