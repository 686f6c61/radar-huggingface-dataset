# divinetribe/NVIDIA-Nemotron-3.5-Bolt-74B-A9B-MLX-8bit

## Resumen

Nemotron-3.5 Bolt 74B-A9B es un modelo multimodal de NVIDIA (texto, imagen y vídeo) con arquitectura híbrida y MoE, publicado en BF16 como `nvidia/NVIDIA-Nemotron-3.5-Bolt-74B-A9B-BF16`. Esta ficha cubre la conversión comunitaria de `divinetribe` a MLX en 8 bits, pensada para ejecutar el modelo íntegramente en Apple Silicon. La conversión preserva los 28.725 tensores del checkpoint original y añade un modelo `nemotron_h_omni` para `mlx-vlm`, ya que la versión estándar de la librería todavía no carga esta arquitectura.

El interés práctico es que permite inferencia local de un modelo de 74B con 9B de parámetros activos y ventana de 128K tokens en un Mac de 128 GB de memoria unificada, con velocidades de 37-41 tokens/s y procesamiento de prompt de 550-950 tokens/s. La precisión de la conversión está verificada contra la referencia fp32 de NVIDIA con cosenos superiores a 0,999 en todas las capas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Híbrida Nemotron-H Omni: capas Mamba2, atención y MoE (conteo de expertos variable por capa) más codificador de visión RADIO |
| Parametros totales | 74B (según denominación del modelo; recuento no verificado) |
| Parametros activos | 9B (según denominación del modelo) |
| Longitud de contexto | 128K tokens (verificado en pruebas de aguja oculta a 32K y 128K) |
| Tipos de cuantizacion | 8-bit affine con group size 64; torre de visión, proyector y cabeza de salida en bf16 |
| Idiomas soportados | No disponible (pruebas informales en español, japonés y chino correctas) |
| Licencia | OpenMDW 1.1 |
| Formato de pesos | MLX safetensors (1.863 tensores, ~81 GB en disco) |

## Arquitectura y entrenamiento

El modelo combina capas Mamba2 (modelo de espacio de estados), capas de atención y capas MoE con un número de expertos distinto en cada capa, según describe la model card de la conversión. De las 88 capas totales, solo 8 son de atención, lo que reduce drásticamente el coste de la caché KV: la caché de 128K ocupa aproximadamente 1 GB. La parte visual emplea un codificador RADIO con proyector hacia el espacio del modelo de lenguaje, y soporta vídeo con poda de tokens configurable (`video_pruning_rate`, 0,7 por defecto).

No hay información disponible en la documentación proporcionada sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO; la model card remite a la ficha del modelo base de NVIDIA para esos detalles. La conversión a MLX no altera el comportamiento ni la alineación del modelo original. Se verificó capa a capa contra la referencia fp32 de NVIDIA: coseno ≥ 0,9993 en las 88 capas, coseno 0,999997 en los logits finales con KL 0,00075, y coincidencia exacta del top-1 siguiente token. La torre de visión alcanza coseno 0,99998 y el proyector 0,99995.

## Capacidades

- Generación de texto, razonamiento y matemáticas (prueba del bate y la pelota resuelta correctamente con y sin modo thinking).
- Comprensión de imagen: conteo de objetos, OCR de documentos (siete campos de una factura leídos sin error), lectura de gráficos de barras con valores, máximo, mínimo y suma.
- Comprensión de vídeo: seguimiento de movimiento, lectura de contenido en clips de 12 s y de 90 s / 180 frames; clips de más de 180 frames no probados.
- Múltiples imágenes en un mismo prompt con identificación independiente de cada una.
- Tool calling / function calling con salida `<tool_call>` bien formada, uso del resultado de la herramienta e inhibición cuando no es necesaria.
- Salida JSON válida sin bloques de código.
- Modo thinking activable o desactivable mediante la plantilla de chat (`enable_thinking`).
- Conversaciones multi-turno con imagen persistente en turnos posteriores.
- Contexto largo: localización de información oculta a 32K y 128K tokens.
- Multilingüe (español, japonés y chino probados en la conversión).
- Sin torre de audio; un prompt admite imágenes o vídeo, no ambos simultáneamente.

## Casos de uso

- Atención al cliente automatizada: con 128K de contexto y multi-turno con imagen, el modelo puede gestionar conversaciones largas donde el usuario adjunta capturas o fotos de productos, manteniendo la referencia a la imagen varios turnos después.
- Procesamiento de documentos y facturas en local: el OCR verificado (siete campos de factura sin error) permite extraer datos estructurados en JSON directamente en un Mac, sin enviar documentos sensibles a la nube.
- Análisis de gráficos e informes: la lectura exacta de valores de barras, máximo, mínimo y suma lo hace útil para extraer métricas de capturas de dashboards en pipelines de informes.
- Agente de código local: el soporte de tool calling con argumentos correctos y la integración en Claude Code Local (servidor Anthropic-API nativo en MLX) permiten usarlo como agente que invoca herramientas del sistema de archivos en Apple Silicon.
- Revisión de vídeo de vigilancia o inspección: la lectura de contenido en clips de hasta 180 frames con poda de tokens permite localizar eventos concretos (por ejemplo, el fotograma 57 de 90 con un círculo amarillo) en material grabado.
- Asistente de razonamiento con modo thinking: para tareas matemáticas o de planificación multi-paso, el modo thinking se activa por plantilla de chat y mejora la precisión en problemas como el bat-and-ball.
- Análisis de imágenes médicas o técnicas en entornos con requisitos de privacidad: al ejecutarse 100% en local, evita la exfiltración de datos a servicios externos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. Las únicas métricas proporcionadas son de fidelidad de la conversión y de rendimiento en hardware:

| Metrica | Valor |
|---|---|
| Coseno por capa (vs. fp32 de NVIDIA) | ≥ 0,9993 en las 88 capas |
| Coseno de logits finales | 0,999997 (KL 0,00075) |
| Coseno torre de visión RADIO | 0,99998 |
| Coseno proyector | 0,99995 |
| Coseno embeddings de vídeo | 0,99981 |
| Velocidad de generación | 37-41 tokens/s (M5 Max, 128 GB) |
| Procesamiento de prompt | 550-950 tokens/s con imágenes; ~755 tokens/s a 128K |
| Memoria cargada | 81 GB; pico ~89 GB con vídeo de 90 s; ~91 GB a 128K |

## Requisitos de hardware

- Memoria unificada: requiere un Mac con 128 GB (81 GB cargados, pico de 91 GB a 128K de contexto).
- GPU: Apple Silicon de gama alta; las cifras de velocidad corresponden a un M5 Max con 128 GB.
- No cabe en GPU de consumo con VRAM convencional (RTX 4090, 24 GB) en esta cuantización de 8 bits; el repo pesa 80,9 GB.
- Despliegue: exclusivamente MLX mediante `mlx-vlm` (versión 0.7.8 probada) más el script `install_port.py` incluido en el repo, que instala el modelo `nemotron_h_omni` y registra su formato de chat. No hay soporte indicado para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 37-41 tokens/s de generación; procesamiento de prompt de 550-950 tokens/s con imágenes y ~755 tokens/s a 128K.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones verificadas de modelos comparables en la información proporcionada, por lo que la comparativa cuantitativa no está disponible. Como referencia estructural, el propio modelo base BF16 de NVIDIA (`nvidia/NVIDIA-Nemotron-3.5-Bolt-74B-A9B-BF16`) es la alternativa directa, pero requiere hardware con capacidad para pesos BF16 (muy superior a los 81 GB de esta versión de 8 bits) y no está adaptado a Apple Silicon.

## Limitaciones y advertencias

- Requiere hardware muy específico: un Mac con 128 GB de memoria unificada; no es desplegable en GPUs de consumo estándar.
- `mlx-vlm` estándar no carga el modelo; es obligatorio ejecutar `install_port.py`, lo que añade un paso de instalación y dependencia de una versión concreta de la librería.
- Sin torre de audio: no procesa audio.
- Un prompt no puede combinar imágenes y vídeo simultáneamente.
- Clips de vídeo de más de 180 frames no han sido probados.
- La cuantización a 8 bits puede introducir degradaciones menores frente al BF16 original, aunque la fidelidad medida es muy alta.
- Riesgo de alucinación inherente a los modelos de lenguaje; no se documentan tasas específicas.
- Sesgos y notas de seguridad: la model card remite a la ficha del modelo base de NVIDIA, no se detallan aquí.
- Licencia OpenMDW 1.1: es necesario revisar sus términos antes de uso comercial; la conversión se redistribuye bajo las mismas condiciones que los pesos originales.
- El recuento de parámetros (74B totales, 9B activos) no está verificado; no debe inferirse el tamaño de pesos ni la VRAM a partir de él.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/divinetribe/NVIDIA-Nemotron-3.5-Bolt-74B-A9B-MLX-8bit
- Modelo base: https://huggingface.co/nvidia/NVIDIA-Nemotron-3.5-Bolt-74B-A9B-BF16
- Licencia OpenMDW 1.1: https://openmdw.ai/license/1-1/
- Repositorio del autor (Claude Code Local): https://github.com/nicedreamzapp/claude-code-local
- Perfil del autor en GitHub: https://github.com/nicedreamzapp
- Perfil del autor en Hugging Face: https://huggingface.co/divinetribe
- Leaderboard de agentes locales Agent-12: https://nicedreamzapp.github.io/agent12/
