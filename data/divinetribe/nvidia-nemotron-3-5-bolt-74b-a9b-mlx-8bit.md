# divinetribe/NVIDIA-Nemotron-3.5-Bolt-74B-A9B-MLX-8bit

## Resumen

Nemotron-3.5 Bolt 74B-A9B es un modelo multimodal (texto, imagen y vídeo) desarrollado por NVIDIA, distribuido originalmente en BF16 y aquí convertido a MLX de 8 bits por el usuario divinetribe para su ejecución en Apple Silicon. Se trata de un modelo híbrido de tipo MoE con 74.885 millones de parámetros totales y aproximadamente 9.000 millones de parámetros activos (la nomenclatura A9B así lo indica), lo que lo sitúa en la categoría de modelos grandes con coste de inferencia contenido gracias a la activación dispersa.

La arquitectura combina capas Mamba2, capas de atención y capas MoE con un número de expertos distinto por capa (diseño que el autor denomina "Puzzle-searched"), junto con un codificador visual RADIO. Incorpora un modo de razonamiento activable mediante la plantilla de chat (`enable_thinking`) y capacidad de tool calling. El contexto máximo verificado en esta conversión alcanza los 128.000 tokens, con un rendimiento correcto en pruebas de recuperación de información a esa distancia.

La relevancia de esta ficha radica en que es una de las pocas conversiones funcionales de un modelo de esta escala para Apple Silicon, con verificación numérica frente al código de referencia de NVIDIA (coseno de 0,9993 o superior en las 88 capas del modelo de lenguaje). Requiere un Mac con 128 GB de memoria unificada, lo que restringe su uso a hardware de gama alta de Apple.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Híbrida: Mamba2 + atención + MoE (nemotron_h_omni), con codificador visual RADIO |
| Parametros totales | 74.885.081.096 (74,9 B) |
| Parametros activos | ~9 B (según nomenclatura A9B; no se detalla el reparto exacto por capa) |
| Longitud de contexto | 128.000 tokens (verificado en pruebas de recuperación) |
| Tipos de cuantizacion | 8 bits afín, group size 64; torre visual, proyector y cabeza de salida en bf16 |
| Idiomas soportados | No disponible (probados español, japonés y chino con respuestas correctas) |
| Licencia | OpenMDW 1.1 |
| Formato de pesos | safetensors (MLX), 1.863 tensores, ~81 GB en disco |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura híbrida en la que solo 8 de las 88 capas son de atención; el resto combina capas Mamba2 y capas MoE con un número de expertos variable por capa. Esta proporción explica que una caché de 128.000 tokens ocupe apenas 1 GB. La componente multimodal se resuelve con un codificador visual RADIO y un proyector hacia el espacio del modelo de lenguaje, con soporte de vídeo mediante una técnica de poda de tokens (rate 0,7 por defecto, configurable con `video_pruning_rate=`).

No se dispone en la información proporcionada de datos sobre el volumen de tokens de entrenamiento, la composición del dataset ni la existencia de fases de RLHF o DPO; la model card remite a la ficha del modelo base de NVIDIA para esos detalles. La conversión a MLX no altera el comportamiento ni el alineamiento del modelo original, según declara el autor. La verificación técnica incluye comparación tensor a tensor de los 28.725 tensores del checkpoint original, coincidencia exacta de la plantilla de chat y de los token ids (300 tokens de imagen en la prueba), y validación de vídeo con coincidencia del 100% en la máscara de poda.

## Capacidades

- Generación de texto y razonamiento, con modo de pensamiento activable o desactivable mediante etiquetas think en la plantilla de chat.
- Comprensión de imágenes: descripción de escenas, conteo de objetos, lectura de documentos y OCR (siete campos de una factura leídos correctamente).
- Interpretación de gráficos: lectura de valores de barras, máximo, mínimo y suma.
- Comprensión de vídeo: seguimiento de movimiento, lectura de tarjetas numeradas en un clip de 12 segundos y localización de un fotograma concreto en 90 segundos y 180 fotogramas.
- Tool calling con formato `<tool_call>` bien construido, uso del resultado de la herramienta en la respuesta y omisión de herramientas cuando no son necesarias.
- Salida JSON válida en el primer intento, sin valla de código.
- Capacidades multilingües verificadas en español, japonés y chino.
- Conversación multi-turno con imagen, manteniendo la referencia visual varios turnos después.
- Contexto largo con recuperación de información a 32K y 128K tokens.

## Casos de uso

- Análisis documental y OCR en local: el modelo lee facturas y documentos estructurados campo a campo, lo que permite montar un pipeline de extracción de datos sin enviar documentos sensibles a la nube, usando un Mac de 128 GB como servidor de inferencia.
- Asistente de accesibilidad para vídeo: la capacidad de describir movimiento y localizar fotogramas concretos permite generar descripciones narradas o resúmenes de clips para personas con discapacidad visual.
- Agente de código en local: con tool calling funcional y contexto de 128K, puede integrarse en un servidor compatible con la API de Anthropic (proyecto Claude Code Local del mismo autor) para tareas de edición de ficheros y ejecución de comandos sin conexión.
- Atención al cliente con soporte visual: la conversación multi-turno con imagen permite resolver incidencias en las que el usuario envía una foto del producto o del error, manteniendo la referencia visual durante varios turnos.
- Análisis de gráficos e informes financieros: la lectura exacta de valores de barras y la suma de series permite automatizar la extracción de métricas de capturas de dashboards o informes en PDF convertidos a imagen.
- Procesamiento de vídeo de vigilancia o industrial: con clips de hasta 180 fotogramas y poda de tokens configurable, puede detectar eventos concretos (un objeto que cambia de color o de posición) en grabaciones locales.
- Prototipado de agentes multimodales en Apple Silicon: al ser una conversión MLX nativa con parche de modelo incluido, sirve para experimentar con arquitecturas híbridas Mamba2+MoE sin depender de CUDA.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandarizados (MMLU, HumanEval, GSM8K) en la información disponible. La model card proporciona pruebas funcionales cualitativas y métricas de fidelidad numérica frente a la referencia en fp32:

| Prueba | Resultado |
|---|---|
| Mapeo de tensores (28.725 tensores) | Coincidencia por nombre y forma en ambos sentidos |
| Procesador (plantilla de chat y token ids) | Coincidencia exacta, con y sin thinking |
| Torre visual RADIO (coseno vs. fp32) | 0,99998 |
| Proyector visual (coseno vs. fp32) | 0,99995 |
| Modelo de lenguaje, 88 capas (coseno mínimo) | 0,9993 |
| Logits finales (coseno / KL) | 0,999997 / 0,00075 |
| Embeddings de vídeo tras poda (coseno) | 0,99981 |
| Máscara de poda de vídeo | Coincidencia del 100% |
| Velocidad de generación (M5 Max, 128 GB) | 37-41 tokens/s |
| Procesamiento de prompt | 550-950 tokens/s con imágenes; ~755 tokens/s a 128K |

## Requisitos de hardware

- Memoria: ~81 GB cargado en memoria; pico de ~89 GB con 90 segundos de vídeo y ~91 GB a 128K de contexto.
- Hardware mínimo: Mac con 128 GB de memoria unificada (el autor cita un M5 Max con 128 GB). No cabe en configuraciones de 64 GB ni en GPUs de consumo convencionales.
- GPU: no aplica CUDA; está diseñado para Apple Silicon vía MLX. No se han publicado requisitos para A100, H100 o RTX 4090 en esta conversión.
- Caché KV: ~1 GB a 128K de contexto, gracias a que solo 8 de 88 capas son de atención.
- Despliegue: mlx-vlm 0.7.8 o superior, más el script `mlx_vlm_port/install_port.py` incluido en el repositorio, que registra el modelo `nemotron_h_omni` y su formato de chat. Ejecutable con `python -m mlx_vlm generate`.
- Latencia y throughput: 37-41 tokens/s de generación y 550-950 tokens/s de procesamiento de prompt en el hardware citado.

## Comparativa con modelos similares

| Modelo | Parámetros | Activos | Contexto | Multimodal | Licencia | Hardware objetivo |
|---|---|---|---|---|---|---|
| Nemotron-3.5 Bolt 74B-A9B (esta conversión) | 74,9 B | ~9 B | 128K | Texto, imagen, vídeo | OpenMDW 1.1 | Apple Silicon, 128 GB |
| NVIDIA Nemotron-3.5 Bolt 74B-A9B BF16 (base) | 74,9 B | ~9 B | No disponible | Texto, imagen, vídeo | OpenMDW 1.1 | GPU NVIDIA (BF16) |
| Alternativas de tamaño similar en MLX | No disponible | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone en la información proporcionada de datos de benchmarks comparativos con otros modelos de la misma categoría, por lo que no es posible establecer una comparación de rendimiento cuantitativa.

## Limitaciones y advertencias

- Requiere hardware muy específico: un Mac con 128 GB de memoria unificada. No es desplegable en GPUs de consumo ni en servidores CUDA estándar sin otra conversión.
- La licencia OpenMDW 1.1 es una licencia de pesos abiertos con términos propios; conviene revisar sus condiciones antes de un uso comercial, ya que no es una licencia permisiva tipo Apache o MIT.
- El modelo no tiene torre de audio; no procesa audio.
- Un mismo prompt admite imágenes o vídeo, pero no ambos a la vez, lo que limita escenarios que combinen capturas y clips simultáneamente.
- Los clips de vídeo superiores a 180 fotogramas no se han probado; el comportamiento más allá de ese límite es desconocido.
- Riesgo de alucinación inherente a los modelos de lenguaje; no se han publicado evaluaciones de sesgo ni de seguridad específicas para esta conversión. El autor remite a la ficha del modelo base de NVIDIA para las notas de sesgo y seguridad.
- La conversión no modifica el alineamiento del modelo original, pero tampoco lo audita; la cuantización a 8 bits introduce una desviación numérica pequeña pero medible (coseno de 0,9993 en la peor capa).
- Es necesario ejecutar el script de instalación del puerto, ya que mlx-vlm estándar no carga este modelo de forma nativa todavía; esto añade un paso de configuración y un riesgo de incompatibilidad con futuras versiones de la librería.
- El repositorio ocupa ~81 GB, lo que exige espacio en disco considerable además de la memoria.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/divinetribe/NVIDIA-Nemotron-3.5-Bolt-74B-A9B-MLX-8bit
- Modelo base de NVIDIA: https://huggingface.co/nvidia/NVIDIA-Nemotron-3.5-Bolt-74B-A9B-BF16
- Licencia OpenMDW 1.1: https://openmdw.ai/license/1-1/
- Repositorio Claude Code Local: https://github.com/nicedreamzapp/claude-code-local
- Perfil del autor en GitHub: https://github.com/nicedreamzapp
- Perfil del autor en Hugging Face: https://huggingface.co/divinetribe
- Leaderboard Agent-12: https://nicedreamzapp.github.io/agent12/
