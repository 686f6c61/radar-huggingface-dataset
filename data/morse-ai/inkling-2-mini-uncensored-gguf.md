# Morse-AI/Inkling-2-Mini-Uncensored-GGUF

## Resumen

Inkling-2-Mini-Uncensored-GGUF es una cuantización en formato GGUF del modelo base thinkingmachines/Inkling-2-Mini, publicada por el usuario Morse-AI. Se trata de una variante "abliterated" o "uncensored", es decir, una versión en la que se ha intervenido sobre el modelo original para reducir o eliminar los mecanismos de rechazo y las capas de alineación que limitan ciertas respuestas, orientada a tareas de red-teaming, investigación de seguridad y experimentación local. El modelo conserva la arquitectura del original, un transformer con mezcla de expertos (MoE) y estructura de tipo "looped transformer", con aproximadamente 26.070 millones de parámetros totales.

La relevancia de esta ficha radica en que combina varias características poco habituales en un mismo artefacto: es un MoE de tamaño medio, está pensado para ejecución local mediante llama.cpp, incluye soporte declarado de razonamiento, tool calling y uso agéntico, y además se distribuye con licencia Apache 2.0. El pipeline declarado es image-text-to-text, lo que sugiere capacidades multimodales de entrada de imagen y texto, aunque el detalle de dichas capacidades no está documentado en la información disponible.

El acceso al repositorio está restringido (gated): es necesario aceptar condiciones en Hugging Face antes de poder descargar los pesos. El repositorio ocupa 27,8 GB y acumula 458 descargas en el momento de la consulta. No se han publicado resultados de benchmarks ni una descripción detallada del dataset de entrenamiento o del proceso de alineación en la información proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con mezcla de expertos (MoE) y estructura "looped transformer" (según etiquetas del repositorio) |
| Parametros totales | 26.070.385.152 (~26,07 mil millones) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF (el repositorio distribuye pesos cuantizados; niveles concretos no disponibles) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (librería llama.cpp) |

## Arquitectura y entrenamiento

El modelo base es thinkingmachines/Inkling-2-Mini, del que esta publicación es una cuantización GGUF modificada. Las etiquetas del repositorio indican una arquitectura de mezcla de expertos (MoE) con estructura de "looped transformer", un diseño en el que bloques de capas se reutilizan de forma iterativa para aumentar la profundidad efectiva sin incrementar proporcionalmente el número de parámetros. El recuento total de parámetros asciende a unos 26.070 millones, si bien no se especifica cuántos de ellos se activan por token, dato clave para estimar el coste real de inferencia en un modelo MoE.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del corpus, el uso de RLHF o DPO, ni sobre innovaciones concretas como decodificación especulativa o atención lineal más allá de lo que sugieren las etiquetas. La variante "uncensored/abliterated" implica una intervención posterior sobre los pesos del modelo original orientada a suprimir comportamientos de rechazo, pero el método exacto empleado por Morse-AI no está documentado en la información disponible.

## Capacidades

- Generación de texto conversacional multi-turno, según las etiquetas "conversational" del repositorio.
- Razonamiento explícito: el repositorio declara la etiqueta "reasoning", lo que apunta a modos de razonamiento extendido (etiquetas think) en el modelo base.
- Soporte de tool calling y function calling, según las etiquetas "tool-calling" y "function-calling".
- Uso agéntico y razonamiento multi-paso, según la etiqueta "agentic".
- Entrada multimodal de imagen y texto: el pipeline declarado es image-text-to-text, aunque el alcance concreto (comprensión de imágenes, OCR, VQA) no está detallado.
- Comportamiento "uncensored": reduce los rechazos ante peticiones que el modelo original declinaría, orientado a red-teaming y experimentación.
- Capacidades multilingües: no disponibles; no se especifica la lista de idiomas soportados.
- Compatibilidad con endpoints: la etiqueta "endpoints_compatible" indica que puede servirse a través de infraestructura compatible con la API de Hugging Face.

## Casos de uso

- Red-teaming y evaluación de seguridad: el modelo permite generar respuestas que un modelo alineado rechazaría, lo que resulta útil para construir conjuntos de pruebas adversarios y evaluar filtros de moderación en pipelines propios.
- Investigación sobre alineación y "abliteration": comparar el comportamiento del modelo base frente a esta variante permite estudiar qué capacidades y sesgos se ven afectados al eliminar las capas de rechazo.
- Asistente conversacional local: al distribuirse en GGUF y ejecutarse con llama.cpp, puede desplegarse en estaciones de trabajo sin conexión para prototipos de chat multi-turno.
- Automatización agéntica con herramientas: gracias al soporte declarado de tool calling y uso agéntico, puede integrarse en flujos que consulten APIs, ejecuten comandos o encadenen pasos de razonamiento en entornos controlados.
- Procesamiento de documentos con imagen y texto: el pipeline image-text-to-text permite experimentar con extracción de información de capturas, formularios o figuras combinadas con instrucciones textuales.
- Generación de código y resolución de problemas técnicos en local: útil para equipos que necesitan un asistente de programación sin enviar código a servicios externos, siempre que se validen los resultados.
- Experimentación académica con arquitecturas MoE y looped transformer: sirve para medir el rendimiento práctico de este diseño en hardware de consumo frente a transformers densos de tamaño similar.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: con ~26.070 millones de parámetros totales, una cuantización Q4_K_M requiere aproximadamente 15-17 GB de VRAM o memoria unificada; Q8_0 se sitúa en torno a 27-28 GB; una cuantización de 2-3 bits podría bajar a 9-11 GB, con pérdida de calidad. Al ser un MoE, la VRAM necesaria viene determinada por los parámetros totales, no por los activos.
- GPU recomendadas: para cuantizaciones altas, A100 40 GB, H100 80 GB o RTX 6000 Ada; para Q4, una RTX 4090 (24 GB) o RTX 3090 (24 GB) son suficientes.
- Cabe en GPU de consumo: sí, en RTX 4090/3090 con cuantizaciones de 4 bits; en GPUs de 16 GB (RTX 4080, 4060 Ti 16 GB) solo con cuantizaciones bajas o descarga parcial a RAM.
- Opciones de despliegue: llama.cpp y sus frontends (llama-server, Ollama, LM Studio, KoboldCpp); también es posible servir el modelo base con vLLM o TGI si se dispone de los pesos originales, aunque esta publicación concreta es GGUF.
- Latencia y throughput: no disponibles; al tratarse de un MoE, el throughput depende del número de parámetros activos, dato no publicado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Inkling-2-Mini-Uncensored-GGUF | ~26,07 mil millones (MoE) | no disponible | Apache 2.0 | GGUF | Variante abliterated, acceso restringido |
| thinkingmachines/Inkling-2-Mini | no disponible | no disponible | no disponible | safetensors (base) | Modelo original alineado; referencia para comparar el efecto de la abliteración |
| Mistral Small 3 (24B) | 24 mil millones (denso) | 32k | Apache 2.0 | safetensors, GGUF | Alternativa densa de tamaño comparable con licencia permisiva |
| Qwen2.5-32B-Instruct | 32,5 mil millones (denso) | 128k | Apache 2.0 | safetensors, GGUF | Mayor tamaño y contexto más amplio; requiere más VRAM |

La comparación con Mistral Small 3 y Qwen2.5-32B-Instruct es orientativa: no se dispone de datos de benchmarks de Inkling-2-Mini que permitan una comparación cuantitativa de rendimiento.

## Limitaciones y advertencias

- Modelo "uncensored": la eliminación de los mecanismos de rechazo implica que puede generar contenido dañino, ilegal o inseguro; no debe desplegarse en aplicaciones de cara al público sin filtros adicionales.
- Riesgo de alucinación: no se han publicado evaluaciones de fidelidad; como en cualquier modelo generativo, las respuestas deben verificarse, especialmente en dominios técnicos y legales.
- La intervención de abliteración puede degradar capacidades del modelo base (razonamiento, instrucciones complejas); no hay datos que cuantifiquen esa pérdida.
- Contexto e idiomas no documentados: no es posible planificar despliegues que dependan de ventanas largas o de cobertura multilingüe concreta.
- Acceso restringido (gated): la descarga requiere aceptar condiciones en Hugging Face, lo que puede complicar la automatización de despliegues y la reproducibilidad.
- Licencia Apache 2.0 declarada en el repositorio, pero conviene verificar las condiciones del modelo base thinkingmachines/Inkling-2-Mini, ya que la licencia de una cuantización no puede ser más permisiva que la del original.
- Repositorio con pocas descargas (458) y sin likes: no hay evidencia comunitaria de calidad ni de estabilidad de las cuantizaciones publicadas.
- El pipeline image-text-to-text no está detallado: no se especifica resolución de imagen, número de imágenes por prompt ni si la modalidad visual sobrevive intacta a la cuantización GGUF.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Morse-AI/Inkling-2-Mini-Uncensored-GGUF
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- llama.cpp (runtime): https://github.com/ggml-org/llama.cpp
