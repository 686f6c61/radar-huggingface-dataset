# Lucasgitguy-co/minicpm-mermaid-heretic-MLX-8bit

## Resumen

`minicpm-mermaid-heretic-MLX-8bit` es una cuantización de 8 bits en formato MLX del modelo multimodal `minicpm-mermaid-heretic`, publicada por el usuario Lucasgitguy-co. El modelo base emplea la arquitectura `minicpmv4_7` y está orientado a tareas de imagen-texto-a-texto (image-text-to-text) con soporte conversacional, según los metadatos de Hugging Face. Esta variante concreta convierte los pesos a 8 bits para su ejecución eficiente con la librería MLX de Apple en hardware Apple Silicon.

El repositorio ocupa 2,8 GB e incluye pesos en formato safetensors compatibles con `mlx_vlm`. La model card documenta una prueba de humo en decodificación voraz y una comparativa de divergencia KL frente al modelo BF16 original, medida sobre 8.160 tokens de un conjunto de evaluación reservado. La cuantización de 8 bits mantiene una divergencia KL media de 0,0017 y una coincidencia del 97,6 % en el token más probable respecto al BF16, con un rendimiento de 76,4 tokens por segundo en un Apple M4 de 16 GB.

La relevancia de esta ficha radica en que permite ejecutar un modelo visual de la familia MiniCPM en portátiles y equipos Apple Silicon sin GPU dedicada, con pérdida mínima de calidad respecto al modelo original en BF16. El modelo está liberado bajo licencia Apache 2.0 y declara inglés como único idioma en la model card.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | minicpmv4_7 (multimodal imagen-texto-a-texto) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 8 bits MLX (existe también variante MLX 4 bits del mismo autor) |
| Idiomas soportados | inglés (declarado en la model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX, 8 bits) |

## Arquitectura y entrenamiento

El modelo base pertenece a la familia MiniCPM-V, identificada en los metadatos como `minicpmv4_7`, una arquitectura multimodal diseñada para procesar imágenes y texto de forma conjunta y generar respuestas textuales. La model card original no detalla la composición exacta del modelo de visión, el número de tokens de entrenamiento ni si se aplicaron técnicas de RLHF o DPO; estos datos no están disponibles en la información proporcionada.

Esta variante se ha generado con `mlx_vlm.convert`, una herramienta de conversión de MLX, a partir del modelo `minicpm-mermaid-heretic` en precisión BF16 (commit `285e17a`). El proceso de cuantización utiliza el conjunto de calibración y evaluación incluido en el repositorio base (`calibration/heldout.txt`) mediante la herramienta `lvw-calibrate`. No se describe ningún entrenamiento adicional en esta variante: se trata de una cuantización post-entrenamiento a 8 bits.

## Capacidades

- Procesamiento de imágenes y texto para generar respuestas textuales (pipeline image-text-to-text).
- Generación de texto conversacional multi-turno.
- Ejecución local en Apple Silicon mediante MLX y `mlx_vlm`.
- El nombre del modelo base (`minicpm-mermaid-heretic`) sugiere orientación a la generación de diagramas Mermaid, aunque la model card no documenta explícitamente esta capacidad.
- Capacidades multilingües limitadas al inglés según la model card.
- Soporte de tool calling, función calling o razonamiento multi-paso: no disponible en la información proporcionada.

## Casos de uso

- Generación local de texto en equipos Mac: el modelo se ejecuta con `mlx_vlm.generate` en Apple Silicon, lo que permite prototipar asistentes conversacionales sin GPU dedicada ni conexión a la nube, gracias a la cuantización de 8 bits y al reducido tamaño del repositorio (2,8 GB).
- Descripción y análisis de imágenes en local: al ser un modelo image-text-to-text, puede recibir una imagen y generar una descripción o responder preguntas sobre ella; es adecuado para flujos de trabajo con requisitos de privacidad donde no se desea enviar imágenes a servicios externos.
- Integración en aplicaciones macOS nativas: la librería MLX está pensada para el stack de Apple Silicon, por lo que el modelo encaja en aplicaciones Swift o Python ejecutadas en macOS con aceleración por GPU integrada.
- Evaluación y experimentación académica: la disponibilidad de métricas de divergencia KL frente al BF16 y del conjunto de calibración permite. a investigadores, comparar el impacto de distintas cuantizaciones sin reproducir el entrenamiento.
- Prototipado de pipelines multimodales con `mlx_vlm`: el comando documentado (`mlx_vlm.generate`) facilita la creación de prototipos por línea de comandos, útil para pruebas rápidas de generación condicionada a imágenes o texto.
- Alternativa de bajo coste para despliegues en portátiles: con 76,4 tokens por segundo en un Apple M4 de 16 GB, el modelo es viable para aplicaciones interactivas en equipos personales donde no existe GPU NVIDIA.

## Benchmarks y rendimiento

La model card incluye una tabla propia de calidad de cuantización (divergencia KL respecto al BF16 sobre texto reservado, 8.160 tokens), no benchmarks estándar de tareas como MMLU o HumanEval:

| Variante | KLD media | Percentil 99 | Mismo top token | tok/s (M4, 16 GB) |
|---|---:|---:|---:|---:|
| MLX 8-bit (este repo) | 0,0017 | 0,011 | 97,6 % | 76,4 |
| MLX 4-bit | 0,1083 | 0,765 | 84,4 % | 86,0 |

La comparativa se hizo únicamente con texto a través del modelo de lenguaje (`mlx-vlm`); la calidad en lectura de diagramas en imágenes no se midió. Como referencia externa, la model card cita que la versión GGUF del mismo modelo, medida con llama.cpp sobre el mismo texto, obtiene KLD de 0,0961 en Q4_K_M plano y 0,0451 en Q4_K_M dinámico.

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K y similares) en la información disponible.

## Requisitos de hardware

- Memoria unificada: aunque no se publica una cifra exacta de VRAM, el repositorio ocupa 2,8 GB en pesos de 8 bits en BF16/MLX; el modelo cabe cómodamente en un Mac con 16 GB de memoria unificada, como demuestra la medición del autor en un Apple M4 de 16 GB.
- GPU recomendadas: Apple Silicon (M1 en adelante) con MLX; no se documenta ejecución en GPU NVIDIA porque el formato es específico de MLX.
- Cabe en GPU de consumo: sí, en equipos Apple Silicon; no aplica a GPU de consumo NVIDIA por el formato MLX.
- Opciones de despliegue: `mlx_vlm` (único runtime documentado en la model card), ejecución CLI con `mlx_vlm.generate --model ... --prompt ... --max-tokens 16`.
- Rendimiento: 76,4 tokens por segundo generando 128 tokens nuevos en modo voraz sobre Apple M4 de 16 GB con MLX en GPU; la variante MLX 4 bits alcanza 86,0 tok/s.

## Comparativa con modelos similares

| Modelo | Cuantización | Contexto | Licencia | Calidad (KLD frente a BF16) | Round tok/s (M4 16 GB) |
|---|---|---|---|---|---|
| minicpm-mermaid-heretic-MLX-8bit | 8 bits MLX | no disponible | Apache 2.0 | 0,0017 | 76,4 |
| minicpm-mermaid-heretic-MLX-4bit | 4 bits MLX | no disponible | Apache 2.0 | 0,1083 | 86,0 |
| minicpm-mermaid-heretic-GGUF (Q4_K_M dinámico) | 4 bits GGUF | no disponible | Apache 2.0 | 0,0451 | no disponible (llama.cpp) |

La comparativa se limita a las variantes del mismo modelo publicadas por el mismo autor, ya que la información disponible no incluye otros modelos de la misma categoría con datos verificables.

## Limitaciones y advertencias

- Idiomas: la model card declara únicamente inglés; puede degradarse en otras lenguas.
- Evaluación incompleta: la calidad en lectura de diagramas en imágenes no se ha medido; la métrica publicada corresponde solo al modelo de lenguaje con entradas de texto.
- Alucinación: no hay datos específicos sobre tasas de alucinación; como todo modelo generativo, existe el riesgo, y la conversión a 8 bits introduce una divergencia no nula respecto al BF16 (percentil 99 de KLD de 0,011).
- Licencia: Apache 2.0, que permite uso comercial con las obligaciones habituales de atribución; no obstante, deben consultarse también las condiciones del modelo base `minicpm-mermaid-heretic`.
- Portabilidad: los pesos están en formato MLX, por lo que solo se ejecutan en Apple Silicon con `mlx_vlm`; no son directamente compatibles con vLLM, llama.cpp o TGI.
- Documentación limitada: no se especifican parámetros totales, longitud de contexto ni composición del entrenamiento, lo que dificulta evaluar el modelo frente a alternativas.
- Modelo derivado de bajo uso: 81 descargas y 0 likes en el momento de la consulta; no hay validación comunitaria independiente.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Lucasgitguy-co/minicpm-mermaid-heretic-MLX-8bit
- Modelo base: https://huggingface.co/Lucasgitguy-co/minicpm-mermaid-heretic
- Variante GGUF: https://huggingface.co/Lucasgitguy-co/minicpm-mermaid-heretic-GGUF
- Herramienta de calibración lvw-calibrate: https://github.com/Gitguy268/lvw-calibrate
- Script de benchmark lm_kld.py: https://github.com/Gitguy268/lvw-clone/tree/main/bench-sweep
