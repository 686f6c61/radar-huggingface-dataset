# Lucasgitguy-co/minicpm-mermaid-heretic-MLX-8bit

## Resumen

minicpm-mermaid-heretic-MLX-8bit es una cuantización de 8 bits en formato MLX del modelo minicpm-mermaid-heretic, un modelo multimodal (vision-lenguaje) de la familia MiniCPM-V 4.7. Lo publica el usuario Lucasgitguy-co, que también firma el modelo base, y está pensado para su ejecución eficiente en Apple Silicon mediante la librería MLX (mlx-vlm). El modelo base deriva de MiniCPM-V, la familia de modelos vision-lenguaje de OpenBMB, aunque esta variante concreta ("mermaid-heretic") ha sido adaptada por el autor, presumiblemente para tareas de generación de diagramas Mermaid.

El modelo cuenta con aproximadamente 1.554 millones de parámetros (1,55 mil millones) y un repositorio de 2,8 GB en safetensors, coherente con una cuantización de 8 bits de un modelo de ese tamaño. La cuantización se ha realizado con `mlx_vlm.convert` y la herramienta lvw-calibrate, y se distribuye bajo licencia Apache 2.0.

Su relevancia es práctica: ofrece una versión de 8 bits que mantiene una divergencia KL muy baja respecto al modelo BF16 original (0,0017 de media), lo que la convierte en una opción viable para desplegar un modelo vision-lenguaje pequeño en hardware de consumo Apple (probado en un M4 con 16 GB) sin degradar significativamente la calidad de generación de texto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (vision-lenguaje), familia MiniCPM-V 4.7 (minicpmv4_7) |
| Parametros totales | 1.554.476.272 (~1,55 mil millones) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 8 bits (MLX); existe variante MLX 4 bits del mismo modelo |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX), librería mlx |

## Arquitectura y entrenamiento

El modelo pertenece a la familia MiniCPM-V 4.7, una arquitectura transformer multimodal que combina un codificador visual con un modelo de lenguaje para tareas de comprensión de imágenes y generación de texto. La model card no detalla la composición exacta del codificador visual ni del componente lingüístico, ni el número de tokens de entrenamiento del modelo base.

Esta variante concreta es una cuantización post-entrenamiento a 8 bits realizada con `mlx_vlm.convert` y la herramienta lvw-calibrate del autor. La model card documenta un proceso de calibración con conjuntos de calibración y de validación (held-out) para las variantes GGUF dinámicas, y reporta la divergencia KL frente al modelo BF16 original medida sobre texto reservado (32 fragmentos de 512 tokens, puntuando la segunda mitad de cada uno, 8.160 tokens en total). No se ha medido en esta ficha la calidad de lectura de diagramas en imágenes; las métricas reportadas son solo de texto a través del modelo de lenguaje.

## Capacidades

- Generación de texto y razonamiento de propósito general, con una calidad de cuantización a 8 bits muy cercana al modelo BF16 (97,6 % de coincidencia en el token más probable).
- Procesamiento de imágenes y diagramas: el modelo base es vision-lenguaje (MiniCPM-V), por lo que se espera capacidad de comprensión visual, aunque la model card no la mide explícitamente en esta variante.
- Generación de diagramas Mermaid, según sugiere el nombre del modelo base ("mermaid"), si bien no se documenta formalmente en la model card.
- Ejecución local en Apple Silicon mediante MLX (mlx-vlm), con soporte de generación greedy.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Capacidades de agente y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponible (los idiomas no se especifican).

## Casos de uso

- Generación de diagramas Mermaid en local: el modelo, por su nombre y origen, está orientado a producir código de diagramas Mermaid a partir de descripciones o imágenes, y su versión de 8 bits permite ejecutarlo en un portátil Apple sin GPU dedicada.
- Prototipado de asistentes visuales en Apple Silicon: gracias a MLX y a su tamaño de 1,55 mil millones de parámetros, se puede desplegar en un Mac con 16 GB de RAM unificada para experimentar con descripción de imágenes y respuesta a preguntas sobre ellas.
- Documentación técnica automatizada: a partir de diagramas de arquitectura o capturas, el modelo puede transcribirlos a texto estructurado o a código de diagrama, integrándose en flujos de documentación.
- Evaluación de cuantizaciones: al publicar métricas de divergencia KL frente al BF16, sirve como referencia para comparar el impacto de cuantizar a 8 bits frente a 4 bits en un modelo vision-lenguaje pequeño.
- Inferencia de bajo coste en entornos de desarrollo: con 76,4 tokens por segundo en un M4, es adecuado para tareas interactivas de generación de texto de longitud corta y media en local.
- Base para ajuste fino: la model card indica que el directorio `training/` explica cómo entrenar y afinar el modelo, por lo que puede usarse como punto de partida para adaptaciones específicas de dominio.

## Benchmarks y rendimiento

La model card reporta métricas de fidelidad de cuantización (divergencia KL frente al modelo BF16) y velocidad, no benchmarks de tareas estándar (MMLU, HumanEval, GSM8K, etc.).

| Variante | KLD media | Percentil 99 | Mismo token superior | tok/s |
|---|---:|---:|---:|---:|
| MLX 8 bits (este repo) | 0,0017 | 0,011 | 97,6 % | 76,4 |
| MLX 4 bits | 0,1083 | 0,765 | 84,4 % | 86,0 |

Medido el 2026-12-08 en un Apple M4 con 16 GB (MLX en GPU), 128 tokens nuevos en modo greedy. Como referencia, la tabla GGUF del mismo modelo medida con llama.cpp sobre el mismo texto reporta Q4_K_M con 0,0961 en modo plano y 0,0451 en modo dinámico.

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM/RAM estimada: el repositorio ocupa 2,8 GB en safetensors de 8 bits, por lo que se necesita al menos unos 3-4 GB de memoria unificada para cargar los pesos, más el espacio de trabajo del contexto.
- GPU recomendadas: el formato MLX está pensado para Apple Silicon (probado en un Apple M4 con 16 GB). No se documenta soporte para GPU NVIDIA ni CUDA en esta variante.
- ¿Cabe en GPU de consumo? Sí, en equipos Apple Silicon con memoria unificada suficiente (16 GB probados). No se indica compatibilidad con GPU de consumo NVIDIA por el formato MLX.
- Opciones de despliegue: MLX mediante `mlx_vlm.generate` (comando documentado en la model card). No se documentan vLLM, llama.cpp, Ollama ni TGI para esta variante MLX; para llama.cpp existe una variante GGUF del mismo modelo base.
- Latencia y throughput: 76,4 tokens por segundo en modo greedy con 128 tokens nuevos en un Apple M4 con 16 GB (medición del autor). La variante de 4 bits alcanza 86,0 tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cuantización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| minicpm-mermaid-heretic-MLX-8bit | ~1,55 mil millones | no disponible | 8 bits MLX | Apache 2.0 | Hugging Face (MLX) |
| minicpm-mermaid-heretic (BF16) | ~1,55 mil millones | no disponible | BF16 | Apache 2.0 | Hugging Face (modelo base) |
| minicpm-mermaid-heretic-MLX-4bit | ~1,55 mil millones | no disponible | 4 bits MLX | Apache 2.0 | Hugging Face (MLX) |
| minicpm-mermaid-heretic-GGUF | ~1,55 mil millones | no disponible | Q4_K_M y variantes dinámicas | Apache 2.0 | Hugging Face (GGUF) |

No se dispone de datos de rendimiento en tareas estándar para comparar con otras familias de modelos vision-lenguaje de tamaño similar; la comparación disponible se limita a las variantes de cuantización del mismo modelo.

## Limitaciones y advertencias

- Modelo de autor individual (Lucasgitguy-co) con 37 descargas y 0 likes en el momento de la consulta; no es una publicación oficial de OpenBMB, aunque derive de MiniCPM-V.
- La calidad de lectura de diagramas en imágenes no se ha medido en esta variante; las métricas de divergencia KL son solo de texto.
- La model card no documenta la longitud de contexto, los idiomas soportados ni capacidades de tool calling o agentes; no deben asumirse.
- Riesgo de alucinación inherente a los modelos de lenguaje de tamaño pequeño (~1,55 mil millones de parámetros), especialmente en tareas de razonamiento complejo o conocimiento factual.
- Sesgos conocidos: no disponibles en la información proporcionada.
- Licencia Apache 2.0, que permite uso comercial, pero conviene verificar las condiciones del modelo base y de los datos de entrenamiento originales de MiniCPM-V.
- El formato MLX limita el despliegue a entornos Apple Silicon; para otros entornos hay que recurrir a la variante GGUF o al modelo BF16.
- El modelo base se denomina "heretic", lo que suele indicar un ajuste para reducir rechazos o restricciones de seguridad; conviene evaluar su comportamiento en producción antes de desplegarlo en aplicaciones sensibles.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Lucasgitguy-co/minicpm-mermaid-heretic-MLX-8bit
- Modelo base: https://huggingface.co/Lucasgitguy-co/minicpm-mermaid-heretic
- Variante GGUF: https://huggingface.co/Lucasgitguy-co/minicpm-mermaid-heretic-GGUF
- Herramienta de calibración lvw-calibrate: https://github.com/Gitguy268/lvw-calibrate
- Script de benchmark lm_kld.py: https://github.com/Gitguy268/lvw-clone/tree/main/bench-sweep
