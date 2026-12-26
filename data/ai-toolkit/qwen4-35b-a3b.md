# ai-toolkit/Qwen4-35B-A3B

## Resumen

Qwen4-35B-A3B es un modelo multimodal de la familia Qwen4, desarrollado por el equipo Qwen (Alibaba), con arquitectura Mixture-of-Experts (MoE) de 35.000 millones de parámetros totales y 3.000 millones activos por token, orientado a tareas de imagen-texto-a-texto. Esta ficha cubre la versión cuantizada publicada por ai-toolkit en un único archivo safetensors de 43,9 GB, pensada para su uso dentro de AI Toolkit (captioning de imágenes y entrenamiento de LoRA).

La cuantización W4A8 reduce el coste de memoria lo suficiente como para que el modelo completo quepa en GPUs de gama alta de consumo, manteniendo pesos en 4 bits con activaciones en 8 bits en las capas de expertos, atención, proyecciones de entrada de DeltaNet, capas de clave y valor del n-gram y cabeza de borrador MTP. Una particularidad relevante es la tabla de embeddings n-gram de 20B parámetros (almacenada a 8 bits, 20,5 GB del archivo), que se comporta como una búsqueda por filas y no como multiplcación de matrices, y que por defecto reside en RAM del sistema.

Es relevante ahora porque combina un modelo MoE multimodal moderno con una cuantización agresiva y un head de decodificación especulativa (MTP) ya integrados en un solo fichero, lo que simplifica el despliegue en flujos de trabajo de generación de imágenes y entrenamiento de adaptadores sin necesidad de ensamblar múltiples artefactos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con DeltaNet y torre de visión; incluye tabla de embeddings n-gram y cabeza MTP |
| Parametros totales | 35B (modelo base) + 20B de tabla n-gram |
| Parametros activos | 3B (A3B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | W4A8 en expertos, atención, proyecciones de entrada DeltaNet, capas k/v n-gram y draft head; int8 en embeddings, LM head y tabla n-gram; bf16 en proyecciones de salida, stream mixers, torre de visión y normas |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (archivo único de 43,9 GB) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B emplea una arquitectura Mixture-of-Experts con 35B parámetros totales y 3B activos, complementada con capas DeltaNet (atención lineal) en las proyecciones de entrada y salida, una torre de visión para entradas de imagen y una cabeza de borrador MTP (multi-token prediction) orientada a decodificación especulativa. Adicionalmente incorpora una tabla de embeddings n-gram de 20B parámetros que funciona como tabla de consulta: cada token lee 16 filas, por lo que no se computa como matriz densa.

Esta versión ha sido cuantizada desde los pesos bf16 del modelo oficial, con calibración del redondeo a 4 bits sobre 768 imágenes con leyendas. Se mantienen en bf16 las proyecciones de salida de atención y DeltaNet, los stream mixers, la torre de visión y las normas, ya que son las partes que más calidad perdieron a 4 bits. El repositorio incluye en el mismo archivo el modelo de texto, la tabla n-gram, la torre de visión y la cabeza MTP; el tokenizador se descarga del repositorio oficial.

## Capacidades

- Generación de texto e imagen-texto-a-texto (pipeline `image-text-to-text`).
- Descripción automática de imágenes (captioning), uso principal declarado por el autor de la cuantización.
- Entrenamiento de LoRA sobre el modelo mediante AI Toolkit.
- Decodificación especulativa gracias a la cabeza MTP incluida en el archivo.
- Razonamiento y capacidades de modelo de lenguaje generales heredadas de Qwen4-35B-A3B (no detalladas en la información disponible).
- Soporte de tool calling, agentes o modo de razonamiento extendido: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible.

## Casos de uso

- Generación de leyendas para datasets de entrenamiento: el modelo puede etiquetar lotes de imágenes dentro de AI Toolkit, que es el flujo para el que se publicó esta cuantización; con 22 GB de VRAM aproximados para captioning, es viable en GPUs de gama alta de consumo.
- Entrenamiento de LoRA para estilos o conceptos visuales: el archivo integra torre de visión y modelo de texto, de modo que AI Toolkit puede cargar todo el pipeline desde un único safetensors sin montar componentes por separado.
- Prototipado de asistentes multimodal en local: la cuantización W4A8 permite ejecutar un MoE de 35B/3B activos en una sola GPU, útil para pruebas de concepto con entrada de imagen y salida de texto.
- Evaluación de cuantizaciones: este repositorio sirve como referencia para medir el impacto de W4A8 frente al bf16 original (KL de 0,042 en leyendas e imagen) antes de adoptar una cuantización en producción.
- Generación de texto asistida por imagen en herramientas de edición: descripciones y prompts derivados de una imagen para pipelines de difusión, aprovechando la ventana de contexto del modelo base (longitud no disponible).
- Investigación en decodificación especulativa: la cabeza MTP incluida permite experimentar con generación acelerada en un MoE multimodal sin entrenar el borrador.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El autor únicamente reporta métricas de fidelidad de la cuantización frente al bf16 original:

| Metrica | Este repositorio | bf16 vs. bf16 (referencia) |
|---|---|---|
| Divergencia KL en leyendas de imagen (menor es mejor) | 0,042 | 0,017 |
| Coincidencia del siguiente token en leyendas de imagen | 95,0% | 97% |

La prueba se realizó sobre 16 imágenes no usadas en la calibración y mide proximidad al modelo bf16, no rendimiento en tareas.

## Requisitos de hardware

- VRAM estimada: aproximadamente 22 GB para captioning según el autor; la tabla n-gram (20,5 GB) permanece en RAM del sistema por defecto y no cuenta en esa cifra.
- Tamaño en disco: 43,9 GB para el safetensors único.
- GPU recomendadas: no especificadas por el autor; por tamaño de VRAM, encaja en GPUs de 24 GB o superiores (RTX 3090/4090, A6000, A100, H100) siempre que la tabla n-gram se mantenga en RAM.
- Cabe en GPU de consumo: sí, en modelos con 24 GB o más, con la tabla n-gram en memoria del sistema.
- Opciones de despliegue: AI Toolkit (captioning y LoRA) es el soporte oficial; vLLM, llama.cpp, Ollama o TGI no están mencionados en la información disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B (bf16) | 35B totales / 3B activos (+20B tabla n-gram) | no disponible | Referencia de calidad; KL 0,017 en autocomparación | apache-2.0 | Hugging Face (Qwen/Qwen4-35B-A3B) |
| Qwen4-35B-A3B W4A8 (este repo) | 35B totales / 3B activos (+20B tabla n-gram) | no disponible | KL 0,042 y 95% de coincidencia de token frente a bf16 | apache-2.0 | Hugging Face (ai-toolkit) |
| Alternativas de otros autores | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- La cuantización introduce una pérdida medible de calidad: KL de 0,042 frente al bf16 (el suelo teórico en su propia prueba es 0,017), con un 5% de tokens distintos en leyendas.
- El autor mantiene en bf16 las proyecciones de salida, stream mixers, torre de visión y normas precisamente porque perdían calidad a 4 bits; reducir más esa parte degradaría el modelo.
- La evaluación de calidad se hizo con 16 imágenes y solo en captioning; no hay datos sobre razonamiento, código, matemáticas u otras tareas.
- La tabla n-gram ocupa 20,5 GB y reside por defecto en RAM del sistema: en máquinas con poca RAM puede convertirse en un cuello de botella.
- El repositorio no proporciona tokenizador propio: debe descargarse del modelo base oficial.
- No se detallan sesgos, idiomas soportados ni riesgo de alucinación específicos de la cuantización.
- El uso en AI Toolkit está pensado para captioning y LoRA; otros modos de despliegue no están documentados.
- Licencia Apache 2.0: permite uso comercial, pero conviene conservar los avisos de atribución y verificar la licencia del modelo base (apache-2.0 según la ficha).
- Repositorio con 0 descargas y creado el mismo día de la consulta: no hay evidencia comunitaria de estabilidad en producción.

## Enlaces

- Repositorio cuantizado: https://huggingface.co/ai-toolkit/Qwen4-35B-A3B
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- AI Toolkit: https://github.com/ostris/ai-toolkit
