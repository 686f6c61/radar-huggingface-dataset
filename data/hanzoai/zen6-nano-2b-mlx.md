# hanzoai/zen6-nano-2b-mlx

## Resumen

Zen 6 Nano (2B) es un modelo multimodal de tipo imagen-texto-a-texto desarrollado por Hanzo AI en colaboración con Zen LM, distribuido en formato nativo MLX para Apple Silicon. Se trata de una variante post-entrenada del modelo base `zen6-nano`, cuantizada en 2 bits mediante una técnica de cuantización ternaria afín con transformada de Hadamard (denominada `prism_hadamard_qwen35` en los tags), lo que reduce drásticamente el peso del modelo hasta unos 2,4 GB en disco manteniendo un torre de visión FP16 separada. Con 2.213.649.216 parámetros totales, está pensado para ejecutarse localmente en chips de la serie M de Apple (M1, M2, M3 y M4 Max).

El modelo incorpora capacidades de agente mediante el protocolo MCP (Model Context Protocol) de Hanzo, con soporte explícito de llamadas a herramientas a través de etiquetas `tool_call`. Su pipeline declarado es `image-text-to-text`, por lo que acepta entradas de imagen y texto y genera texto, lo que lo sitúa en la categoría de modelos visión-lenguaje pequeños. La licencia Apache-2.0 facilita su uso comercial y su integración en productos derivados.

La relevancia actual de este modelo radica en su propuesta de ejecución local en hardware de consumo Apple con cuantización extrema (2 bits ternarios) y soporte de agentes MCP, un nicho poco cubierto por los modelos multimodales pequeños convencionales. No obstante, la información pública disponible es muy limitada: no se detallan datos de entrenamiento, benchmarks ni idiomas soportados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (torre de visión + modelo de lenguaje), cuantización ternaria afín con transformada de Hadamard; tag `prism_hadamard_qwen35` |
| Parametros totales | 2.213.649.216 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 2 bits ternaria (STE QAT) con base Hadamard; torre de visión en FP16 |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (MLX), con directorio `runtime/` propio |

## Arquitectura y entrenamiento

La model card describe el modelo como una variante post-entrenada del `zen6-nano` base, con pesos que contienen "los parámetros ternarios exactos STE QAT en base Hadamard". Esto indica un proceso de entrenamiento con cuantización consciente (Quantization-Aware Training, QAT) usando estimador de gradiente recto (Straight-Through Estimator, STE) sobre una base transformada de Hadamard, una técnica que busca preservar la calidad al reducir los pesos a valores ternarios (probablemente {-1, 0, +1} escalados). El tag `prism_hadamard_qwen35` sugiere que la arquitectura subyacente podría derivar de la familia Qwen, aunque no se confirma explícitamente en la información disponible.

El modelo incluye una torre de visión multimodal mantenida en FP16, separada de los pesos ternarios del modelo de lenguaje, y un directorio `runtime/` con código específico para la inferencia en MLX. Se menciona la "identidad Zen 6" y las capacidades agénticas MCP de Hanzo con etiquetas `tool_call`, lo que indica un post-entrenamiento orientado a agentes y llamadas a herramientas. No se proporcionan datos sobre el número de tokens de entrenamiento, la composición del dataset, ni si se emplearon técnicas de RLHF o DPO.

## Capacidades

- Generación de texto conversacional en formato multimodal imagen-texto-a-texto.
- Comprensión de imágenes mediante torre de visión en FP16 (pipeline `image-text-to-text`).
- Llamadas a herramientas y function calling a través del protocolo MCP de Hanzo, con etiquetas `tool_call`.
- Comportamiento agéntico orientado a flujos multi-paso (según la descripción de "Hanzo MCP agentic capabilities").
- Identidad de modelo definida ("Zen 6 identity"), presumiblemente mediante post-entrenamiento.
- Ejecución nativa en Apple Silicon mediante MLX (chips M1, M2, M3 y M4 Max).
- Capacidades multilingües: no disponible.

## Casos de uso

- Asistente local en Mac con privacidad total: al ejecutarse en MLX sobre Apple Silicon con solo 2,4 GB de pesos, permite desplegar un asistente conversacional multimodal sin conexión a la nube, adecuado para entornos con requisitos de confidencialidad.
- Automatización de escritorio con MCP: el soporte nativo de etiquetas `tool_call` y del protocolo MCP permite integrar el modelo en agentes que invocan herramientas locales (sistemas de ficheros, APIs internas) desde un Mac.
- Descripción y análisis de imágenes en local: la torre de visión FP16 permite procesar capturas, documentos escaneados o fotografías y generar descripciones o extraer información textual sin enviar datos a servicios externos.
- Prototipado rápido de agentes multimodales: investigadores pueden iterar sobre flujos agénticos que combinan imagen y texto usando el runtime incluido y el script `quickstart.py`, con un coste de hardware mínimo.
- Evaluación de cuantización ternaria: el modelo sirve como banco de pruebas para estudiar el impacto de la cuantización 2-bit con base Hadamard en tareas de razonamiento y visión, comparándolo con el modelo base sin cuantizar.
- Integración en pipelines de CI/CD para pruebas de agentes: al ser ligero y ejecutable en hardware de consumo, puede incorporarse en runners macOS para validar regresiones en flujos de tool calling antes de desplegar modelos mayores.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/unified memory estimada: el repositorio ocupa 2,4 GB; se requiere algo más de memoria unificada para el runtime, el procesador y los buffers de inferencia (estimación no confirmada por el autor).
- GPU recomendadas: chips Apple Silicon M1, M2, M3 y M4 Max, según la model card.
- Compatibilidad con GPU de consumo: no se menciona soporte para GPU NVIDIA u otras; el formato es MLX, específico de Apple Silicon.
- Opciones de despliegue: MLX con el runtime incluido (`runtime/vision_artifact.py`, `load_vl_model`) y el script `quickstart.py`; no se indica soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Zen 6 Nano 2B MLX (este) | 2,21 B | no disponible | MLX safetensors 2-bit | Apache-2.0 | Multimodal, MCP, solo Apple Silicon |
| Modelos multimodales pequeños de 2B (p. ej. familia Qwen2-VL-2B) | ~2 B | no disponible en esta ficha | safetensors, GGUF | variable | No se dispone de datos comparativos verificados en la informacion proporcionada |
| Alternativas MLX de 2-3B | no disponible | no disponible | MLX | variable | No se dispone de datos comparativos verificados en la informacion proporcionada |

No se dispone de información suficiente para establecer una comparativa rigurosa con alternativas concretas; los datos de rendimiento del modelo no han sido publicados.

## Limitaciones y advertencias

- La cuantización ternaria de 2 bits puede degradar la calidad en tareas de razonamiento complejo, matemáticas o generación de código frente al modelo base sin cuantizar; no se han publicado evaluaciones que lo cuantifiquen.
- No se detallan los idiomas soportados, por lo que el rendimiento en castellano es desconocido y debe validarse empíricamente.
- No se especifica la longitud de contexto, lo que impide planificar casos de uso con documentos largos o conversaciones extensas.
- Riesgo de alucinación inherente a los modelos de lenguaje pequeños; no se documentan medidas de mitigación.
- El formato es exclusivo de MLX y Apple Silicon; no es desplegable en GPU NVIDIA ni en servidores x86 convencionales sin conversión adicional.
- No se documentan sesgos conocidos ni la composición del dataset de entrenamiento, lo que dificulta evaluar riesgos de sesgo.
- La licencia Apache-2.0 permite uso comercial, pero se recomienda revisar el fichero `NOTICE` para las atribuciones de componentes upstream.
- El modelo tiene muy poca tracción pública (97 descargas, 0 likes) y fue publicado recientemente; la madurez y el soporte de la comunidad son limitados.

## Enlaces

- Hugging Face: https://huggingface.co/hanzoai/zen6-nano-2b-mlx
- Hanzo AI: https://hanzo.ai
- Zen LM: https://zenlm.org
