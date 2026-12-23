# hellouniverse/NeGate-Vis-Qwen2.5-VL-7B-SimpleG-1stage

## Resumen

NeGate-Vis-Qwen2.5-VL-7B-SimpleG-1stage es un ajuste fino (fine-tuning) del modelo multimodal Qwen2.5-VL-7B-Instruct, publicado por el usuario hellouniverse en Hugging Face. El modelo se enmarca en la línea de trabajo "visual tool use" y "negate-vis", orientada a que el modelo aprenda a decidir cuándo *no* invocar una herramienta visual (negación o abstención de uso de herramientas) en lugar de llamarla sistemáticamente. La model card es extremadamente escueta y solo indica que se trata de un entrenamiento de una etapa sobre 10.000 ejemplos sin filtrar, con un control "Simple Gated" de factor 1,8x, partiendo del checkpoint `q25_3x2_Tsimple_gated`.

El modelo conserva la arquitectura y el tamaño del base: Qwen2.5-VL-7B-Instruct, con 8.292.166.656 parámetros según los metadatos del Hub y un repositorio de 16,6 GB (pesos de 15,46 GB en safetensors). Al derivar de Qwen2.5-VL, hereda la capacidad de procesar imágenes y vídeo junto con texto, aunque la model card no documenta explícitamente la longitud de contexto ni los idiomas soportados. Su relevancia es limitada y experimental: no hay descargas ni likes, no se declara licencia y no se publican benchmarks, por lo que debe tratarse como un checkpoint de investigación más que como un modelo listo para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (familia Qwen2.5-VL, vision-language) |
| Parametros totales | 8.292.166.656 (≈8,3 B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | No disponible (pesos en safetensors; cuantizaciones GGUF/AWQ no publicadas por el autor) |
| Idiomas soportados | No disponibles |
| Licencia | No disponible |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen2.5-VL-7B-Instruct, un transformer multimodal de la familia Qwen2.5-VL que combina un codificador visual con un modelo de lenguaje de ~7 B parámetros. La model card no describe la arquitectura interna ni los detalles del codificador de visión; toda la información técnica disponible se limita a la referencia al modelo base.

El ajuste fino se describe como "10K single-stage unfiltered 1.8x Simple Gated control (q25_3x2_Tsimple_gated)", es decir, un entrenamiento de una sola etapa sobre 10.000 muestras sin filtrar, con un mecanismo de control "Simple Gated" de factor 1,8x, partiendo del checkpoint `q25_3x2_Tsimple_gated`. No se especifica el número total de tokens de entrenamiento, la composición del dataset, ni si se emplearon técnicas de RLHF, DPO o SFT. Tampoco se documentan innovaciones técnicas adicionales (decodificación especulativa, atención lineal, etc.). El propósito declarado por las etiquetas es el "visual tool use" con "negate-vis", es decir, entrenar al modelo para abstenerse de invocar herramientas visuales cuando no son necesarias.

## Capacidades

- Generación de texto y razonamiento multimodal heredados de Qwen2.5-VL-7B-Instruct.
- Procesamiento de imágenes y vídeo (capacidad del modelo base; no verificada específicamente tras el ajuste).
- Uso de herramientas visuales ("visual tool use") con comportamiento de negación o abstención ("negate-vis") entrenado explícitamente.
- Soporte de tool calling / function calling: no documentado en la model card; plausible por herencia del base, pero no confirmado.
- Soporte de agentes y razonamiento multi-paso: no documentado.
- Capacidades multilingües: no documentadas.
- Modo de razonamiento explícito (thinking mode): no documentado.
- Capacidades de audio: no disponibles.

## Casos de uso

- Investigación sobre abstención en uso de herramientas: el modelo sirve como checkpoint experimental para estudiar cómo un VLM aprende a no invocar una herramienta visual cuando la tarea no la requiere, comparando con el base Qwen2.5-VL-7B-Instruct.
- Evaluación de técnicas de control "gated": útil para reproducir y analizar el efecto del control "Simple Gated" de factor 1,8x sobre 10.000 muestras sin filtrar en el comportamiento de llamada a herramientas.
- Análisis de preguntas visuales con decisión de herramienta: en pipelines de pregunta-respuesta sobre imágenes donde el sistema debe decidir entre responder directamente o llamar a un módulo de visión externo.
- Punto de partida para ajustes posteriores: al ser un fine-tuning de una etapa sobre Qwen2.5-VL-7B-Instruct, puede servir como inicialización para experimentos de tool use multimodal.
- Estudio de robustez con datos sin filtrar: el entrenamiento "unfiltered" permite analizar el impacto de datos ruidosos en el comportamiento de negación de herramientas.
- Prototipado académico de agentes visuales: para probar arquitecturas de agente que requieren que el modelo sepa cuándo *no* actuar, evitando llamadas innecesarias a herramientas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en precisión completa (BF16/FP16): aproximadamente 16-17 GB solo para pesos, más overhead de activaciones y KV cache; se recomienda al menos 24 GB.
- Cuantización a 8 bits: ~8-9 GB de pesos; cuantización a 4 bits: ~4-5 GB de pesos (estimaciones basadas en el tamaño de 8,3 B parámetros; el autor no publica cuantizaciones).
- GPU recomendadas: A100 40/80 GB, H100, L40S para inferencia en BF16; RTX 4090 (24 GB) viable en BF16 con contexto moderado o en cuantización 8/4 bits.
- GPU de consumo: cabe en RTX 4090 (24 GB) en BF16 con gestión cuidadosa de contexto; en RTX 3090 (24 GB) de forma similar; en GPUs de 16 GB solo mediante cuantización.
- Opciones de despliegue: vLLM, TGI, llama.cpp (si se generan GGUF), Ollama (si se publica GGUF); el autor no proporciona recetas de despliegue.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NeGate-Vis-Qwen2.5-VL-7B-SimpleG-1stage | ≈8,3 B | No disponible | Sin benchmarks publicados | No disponible | Hugging Face (0 descargas) |
| Qwen/Qwen2.5-VL-7B-Instruct (base) | ≈8,3 B | No disponible en esta ficha | Benchmarks publicados por Qwen (no incluidos aquí) | Licencia Qwen (no confirmada en esta ficha) | Hugging Face, ampliamente usado |
| Otros fine-tunes de Qwen2.5-VL-7B | ≈8,3 B | Variable | Variable | Variable | Hugging Face |

No se dispone de datos suficientes para una comparativa cuantitativa con alternativas concretas; la única comparación fiable es con el modelo base Qwen2.5-VL-7B-Instruct, del que este checkpoint es un fine-tuning de una etapa.

## Limitaciones y advertencias

- La model card no declara licencia; no se puede asumir uso comercial permitido sin verificar la licencia del modelo base Qwen2.5-VL-7B-Instruct.
- No se publican benchmarks ni evaluaciones; el rendimiento real es desconocido.
- Entrenamiento sobre 10.000 muestras "unfiltered": riesgo de sesgos y ruido en los datos de entrenamiento.
- No se documentan idiomas soportados ni longitud de contexto; no asumir capacidades multilingües o de contexto largo sin verificar.
- Riesgo de alucinación inherente a los modelos de lenguaje y visión de 7 B; el ajuste específico de "negate-vis" puede alterar el comportamiento de llamada a herramientas de formas no documentadas.
- Modelo con 0 descargas y 0 likes: sin validación comunitaria ni mantenimiento conocido.
- Fecha de creación en los metadatos (2026-12-23): verificar la integridad y procedencia del repositorio antes de usarlo en producción.
- No se proporcionan cuantizaciones oficiales ni recetas de despliegue; cualquier uso en producción requeriría validación propia.

## Enlaces

- Hugging Face: https://huggingface.co/hellouniverse/NeGate-Vis-Qwen2.5-VL-7B-SimpleG-1stage
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-VL-7B-Instruct
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la informacion proporcionada.
