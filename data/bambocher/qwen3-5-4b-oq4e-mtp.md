# bambocher/Qwen3.5-4B-oQ4e-mtp

## Resumen

Qwen3.5-4B-oQ4e-mtp es una cuantización mixta del modelo multimodal Qwen3.5-4B, publicada por el usuario bambocher bajo el identificador `bambocher/Qwen3.5-4B-oQ4e-mtp`. No se trata de un modelo entrenado desde cero, sino de una conversión de pesos a formato MLX mediante la herramienta oQ (oMLX v0.7.3), pensada para ejecución eficiente en hardware Apple Silicon. El checkpoint conserva la cabeza MTP (multi-token prediction) del modelo original, lo que permite decodificación especulativa nativa.

El modelo subyacente es Qwen3.5-4B, de la familia Qwen, con arquitectura transformer y capacidades multimodales: el checkpoint incluye un componente de visión de 0,334 mil millones de parámetros además del modelo de lenguaje de 4,206 mil millones y una cabeza MTP de 0,121 mil millones, sumando 4.659.865.088 parámetros totales. La cuantización mixta emplea principalmente 4 bits (60,2 % de los pesos lógicos) y 5 bits (31,7 %), con una media efectiva de 5,688 bits por peso y un almacenamiento total de 3,086 GiB.

Su relevancia radica en que ofrece un modelo multimodal de ~4,7B parámetros en un paquete de poco más de 3 GB, ejecutable en equipos Apple con memoria unificada modesta, manteniendo la cabeza MTP para acelerar la generación. Es una opción práctica para prototipado local y despliegue en estaciones de trabajo Mac, aunque con muy poca tracción comunitaria (67 descargas, 0 likes) y sin model card descriptiva más allá de la tabla de cuantización.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (modelo de lenguaje + torre de visión + cabeza MTP); familia Qwen3.5 |
| Parametros totales | 4.659.865.088 (4,206B lenguaje + 0,334B visión + 0,121B cabeza MTP) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Cuantización mixta oQ: affine 4-bit grupo 64 (60,194 %), 5-bit (31,711 %), 6-bit (0,622 %), 8-bit (0,014 %), BF16 (7,459 %); media efectiva 5,688 bits/peso |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors en formato MLX (librería `mlx`); repo de 9,9 GB con checkpoint efectivo de 3,086 GiB |

## Arquitectura y entrenamiento

El checkpoint deriva del modelo Qwen3.5-4B, un transformer multimodal que combina un modelo de lenguaje de 4,206 mil millones de parámetros con una torre de visión de 0,334 mil millones y una cabeza de predicción multi-token (MTP) de 0,121 mil millones. La presencia de la cabeza MTP es una innovación relevante: permite decodificación especulativa integrada, en la que el modelo propone varios tokens por paso y un verificador los valida, incrementando el throughput sin cambiar la distribución de salida. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron etapas de RLHF o DPO, ya que la model card solo documenta el proceso de cuantización.

El proceso de cuantización lo realizó el autor con oQ (oMLX v0.7.3), una técnica de precisión mixta que asigna distintos anchos de bit por tensor según su sensibilidad. La distribución resultante concentra el 60,2 % de los pesos lógicos en 4 bits y el 31,7 % en 5 bits, mientras que un 7,5 % permanece en BF16 (probablemente capas críticas como embeddings o normas). El checkpoint fue re-cuantizado el 2026-11-12, por lo que versiones anteriores deben descartarse.

## Capacidades

- Generación de texto y razonamiento general, heredadas del modelo base Qwen3.5-4B.
- Procesamiento de imágenes: el checkpoint incluye torre de visión (0,334B parámetros), por lo que soporta entrada multimodal imagen-texto.
- Decodificación especulativa mediante la cabeza MTP incluida, que acelera la inferencia en MLX.
- Ejecución nativa en Apple Silicon a través de la librería MLX.
- Capacidades de código y matemáticas: no confirmadas explícitamente en la información disponible, aunque plausibles por la familia Qwen.
- Tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible (idiomas no declarados).
- Modo thinking explícito: no disponible en la información proporcionada.

## Casos de uso

- Prototipado local en Mac: el checkpoint de 3,086 GiB cabe en equipos Apple con 16 GB de memoria unificada, permitiendo probar un modelo multimodal sin GPU dedicada ni servicios en la nube.
- Asistentes de escritorio con entrada visual: gracias a la torre de visión integrada, se puede construir un asistente que describa capturas de pantalla, diagramas o documentos escaneados ejecutándose íntegramente en local.
- Generación aumentada por recuperación (RAG) en local: el tamaño reducido permite cargar el modelo junto con un índice vectorial y un pequeño reranker en la misma máquina, útil para consultas sobre documentación privada sin enviar datos a terceros.
- Aceleración de inferencia con MTP: en aplicaciones interactivas (chat, autocompletado) la cabeza MTP permite decodificación especulativa, reduciendo la latencia percibida respecto a una decodificación token a token convencional.
- Evaluación comparativa de cuantizaciones: investigadores pueden usar este checkpoint para medir la pérdida de calidad de la cuantización mixta oQ frente al modelo BF16 original en tareas de visión y lenguaje.
- Desarrollo de pipelines offline en macOS: integrable en scripts y herramientas CLI basadas en MLX para procesamiento por lotes de texto e imágenes en entornos sin conectividad.
- Educación y experimentación: al ser un modelo pequeño y de bajo coste de ejecución, sirve para demostrar técnicas de cuantización, decodificación especulativa y modelos multimodales en cursos o talleres.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria estimada: el checkpoint ocupa 3,086 GiB en disco; en ejecución se recomienda al menos 6-8 GB de memoria unificada libre, aunque la cifra exacta depende de la longitud de contexto y del backend.
- Hardware objetivo: Apple Silicon (M1/M2/M3/M4 y variantes Pro/Max/Ultra) con memoria unificada; la librería MLX no está orientada a GPU NVIDIA.
- GPU consumer: no aplica en el sentido habitual; no se documenta soporte CUDA. En Mac, cabe en configuraciones de 16 GB o superiores.
- Opciones de despliegue: MLX (librería declarada), con herramientas del ecosistema MLX como mlx-lm para el modelo de lenguaje; vLLM, llama.cpp, Ollama y TGI no están indicados como compatibles con este formato.
- Latencia y throughput: no disponibles; la presencia de la cabeza MTP sugiere mejoras en velocidad de decodificación, pero no se publican cifras.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Multimodal | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Qwen3.5-4B-oQ4e-mtp (este) | 4,66B | no disponible | Sí (visión) | MLX safetensors 4/5-bit mixto | no disponible | Hugging Face, 67 descargas |
| Qwen3.5-4B (original) | ~4,7B | no disponible | Sí (visión) | safetensors BF16 | no disponible | Hugging Face (modelo base) |
| Alternativas de ~4B en MLX | no disponible | no disponible | no disponible | MLX | no disponible | no disponible |

No se dispone de datos de rendimiento ni de especificaciones detalladas de modelos comparables en la información proporcionada, por lo que la comparativa cuantitativa no es posible.

## Limitaciones y advertencias

- La cuantización mixta a 4/5 bits introduce pérdida de precisión respecto al modelo BF16 original; no se han publicado evaluaciones que cuantifiquen esa degradación.
- La model card no documenta sesgos, comportamiento en idiomas distintos del inglés/chino ni tasas de alucinación; se desconoce el alcance real de estos riesgos.
- La licencia no está declarada en la información disponible, lo que impide confirmar si se permite uso comercial; conviene verificar la licencia del modelo base Qwen3.5-4B antes de usarlo en producción.
- El formato es específico de MLX: no es directamente utilizable en vLLM, TGI, llama.cpp u Ollama, lo que limita el despliegue a hardware Apple.
- El modelo tiene muy poca adopción (67 descargas, 0 likes) y un único mantenedor, sin garantías de soporte ni actualizaciones; el checkpoint fue re-cuantizado una vez, lo que obliga a verificar la versión descargada.
- No se especifican la longitud de contexto, los idiomas soportados ni las capacidades de tool calling, por lo que no deben asumirse en un diseño de producción.
- El repo ocupa 9,9 GB aunque el checkpoint efectivo sea de 3,086 GiB, lo que puede deberse a archivos redundantes o historial; conviene revisar los archivos antes de la descarga completa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/bambocher/Qwen3.5-4B-oQ4e-mtp
- Herramienta de cuantización oQ (oMLX): https://github.com/jundot/omlx
