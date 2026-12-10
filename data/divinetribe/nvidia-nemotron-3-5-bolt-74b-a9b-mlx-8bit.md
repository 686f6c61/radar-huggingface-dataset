# divinetribe/NVIDIA-Nemotron-3.5-Bolt-74B-A9B-MLX-8bit

## Resumen

Nemotron-3.5 Bolt 74B-A9B es un modelo multimodal de NVIDIA (texto, imagen y vídeo) distribuido originalmente en BF16 y aquí reconvertido a MLX de 8 bits por el usuario divinetribe para su ejecución en Apple Silicon. Se trata de un modelo de arquitectura híbrida poco convencional: combina capas Mamba2, capas de atención y capas MoE con un número distinto de expertos por capa, y añade un codificador visual RADIO para el procesamiento de imágenes y vídeo. El checkpoint original consta de 88 capas, de las cuales solo 8 son de atención.

La relevancia de esta ficha concreta es doble. Por un lado, documenta un modelo de frontera de NVIDIA con 74.885 millones de parámetros totales y aproximadamente 9.000 millones activos (la nomenclatura A9B indica los parámetros activos por token). Por otro, el trabajo de divinetribe es una conversión técnica no trivial: mlx-vlm no soporta de forma nativa esta arquitectura, por lo que el autor escribió un modelo `nemotron_h_omni` para mlx-vlm y lo incluye en el repositorio, además de un script de instalación que registra el formato de chat.

El resultado es un paquete de aproximadamente 81 GB en disco que requiere un Mac con 128 GB de memoria unificada y que alcanza entre 37 y 41 tokens por segundo en un M5 Max. La licencia original es OpenMDW 1.1, redistribuida bajo los mismos términos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Híbrida: Mamba2 + atención + MoE (conteo de expertos variable por capa), más codificador visual RADIO; 88 capas, de las cuales 8 son de atención |
| Parametros totales | 74.885.081.096 (74,9 B) |
| Parametros activos | Aproximadamente 9 B (denominación A9B) |
| Longitud de contexto | 128K tokens (verificado en pruebas del autor) |
| Tipos de cuantizacion | 8 bits afín, group size 64; torre visual, proyector visual y cabeza de salida en bf16 |
| Idiomas soportados | No disponible en la información proporcionada; probado con español, japonés y chino |
| Licencia | OpenMDW 1.1 |
| Formato de pesos | Safetensors (MLX), 1.863 tensores, ~81 GB en disco |
| Modelo base | nvidia/NVIDIA-Nemotron-3.5-Bolt-74B-A9B-BF16 |
| Librería | mlx (mlx-vlm) |
| Pipeline | image-text-to-text |

## Arquitectura y entrenamiento

La arquitectura es híbrida y heterogénea. Combina capas Mamba2 (modelo de espacio de estados) con capas de atención y capas MoE, y el número de expertos varía de una capa a otra, lo que el autor describe como un diseño "Puzzle-searched". De las 88 capas totales, solo 8 son de atención, lo que explica que una caché de 128K ocupe apenas ~1 GB. El componente multimodal lo aporta un codificador visual RADIO seguido de un proyector hacia el espacio del modelo de lenguaje. El modelo no dispone de torre de audio.

No se dispone en la información proporcionada de detalles sobre el número de tokens de entrenamiento, la composición del dataset ni las etapas de alineación (RLHF/DPO) del modelo original; la model card remite a la ficha del modelo base de NVIDIA para esos datos. La conversión a MLX no altera el comportamiento ni la alineación del modelo, según el autor. La validación de la conversión es rigurosa: todos los tensores del checkpoint mapean por nombre y forma en ambos sentidos, la torre visual alcanza coseno 0,99998 frente a referencia fp32, el proyector 0,99995, las 88 capas comparadas una a una mantienen coseno ≥ 0,9993, y los logits finales alcanzan coseno 0,999997 con KL 0,00075 y coincidencia en el siguiente token top-1.

## Capacidades

- Generación de texto y razonamiento, con modo de pensamiento activable o desactivable mediante `enable_thinking` en la plantilla de chat (etiquetas think).
- Comprensión de imágenes: descripción, conteo de objetos, OCR de documentos, lectura de gráficos.
- Comprensión de vídeo: descripción de movimiento, lectura de contenido en clips de hasta 180 fotogramas (90 s), localización de fotogramas concretos.
- Múltiples imágenes en un mismo prompt, con referenciación por índice ("Imagen 1", "Imagen 2").
- Tool calling / function calling: genera `<tool_call>` bien formado, usa el resultado de la herramienta y omite herramientas cuando no son necesarias.
- Salida JSON válida en el primer intento, sin vallas de código.
- Capacidades multilingües verificadas en español, japonés y chino.
- Conversación multi-turno manteniendo el contexto de una imagen dos turnos después.
- Contexto largo: localización de información oculta a 32K y 128K tokens.
- Razonamiento matemático básico (problema del bate y la pelota resuelto correctamente).

## Casos de uso

- Análisis de documentos y facturas: el modelo lee los campos de una factura de prueba de forma exacta (siete campos), lo que permite automatizar la extracción estructurada de datos en pipelines de contabilidad o back office.
- Inspección de vídeo industrial o de seguridad: con clips de hasta 90 segundos y 180 fotogramas puede describir movimiento, leer marcadores y localizar un fotograma concreto, útil para control de calidad o auditoría de grabaciones.
- Agente local con tool calling: al generar `<tool_call>` bien formado y usar los resultados de las herramientas, encaja en flujos de agente sobre Apple Silicon, por ejemplo el servidor API de Anthropic de Claude Code Local con el que se distribuye.
- Asistente multimodal de atención al cliente: gestiona conversaciones multi-turno con imagen adjunta y mantiene la referencia visual varios turnos después, adecuado para soporte técnico con capturas de pantalla.
- Extracción de datos de gráficos y tablas: lee valores de barras, máximos, mínimos y sumas, lo que sirve para digitalizar informes en PDF o imágenes sin OCR especializado.
- Generación de JSON para integración de sistemas: al producir JSON válido sin vallas de código, se puede encadenar directamente en APIs y bases de datos sin post-procesado.
- Razonamiento con contexto largo: con 128K tokens y una caché de solo ~1 GB, es viable analizar contratos, informes o expedientes extensos en local sin depender de la nube.
- OCR y accesibilidad: descripción de imágenes y lectura de documentos para herramientas de accesibilidad o archivística.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. El autor sí documenta pruebas funcionales cualitativas y métricas de fidelidad de la conversión:

| Prueba | Resultado |
|---|---|
| Fidelidad de pesos (todos los tensores) | Mapeo completo por nombre y forma, en ambos sentidos |
| Torre visual RADIO (coseno vs. fp32) | 0,99998 |
| Proyector visual (coseno vs. fp32) | 0,99995 |
| 88 capas del LM (coseno vs. fp32) | ≥ 0,9993 |
| Logits finales | Coseno 0,999997, KL 0,00075, top-1 coincidente |
| Embeddings de vídeo tras pruning | Coseno 0,99981, máscara 100 % coincidente |
| Velocidad de generación (M5 Max 128 GB) | 37–41 tokens/s |
| Procesamiento de prompt | 550–950 tokens/s con imágenes; ~755 tokens/s a 128K |
| Memoria | 81 GB cargado; ~89 GB con 90 s de vídeo; ~91 GB a 128K |

## Requisitos de hardware

- Memoria: requiere un Mac con 128 GB de memoria unificada; 81 GB en carga, pico de ~89 GB con vídeo de 90 s y ~91 GB a 128K de contexto.
- GPU: exclusivamente Apple Silicon (MLX). El autor reporta 37–41 tokens/s en un M5 Max de 128 GB. No es ejecutable en GPU NVIDIA/AMD con este formato.
- GPU de consumo: no cabe en ninguna GPU de consumo convencional (RTX 4090 con 24 GB, por ejemplo); el requisito de memoria de 81 GB lo impide. Solo es viable en Mac Studio/MacBook Pro configurados con 128 GB o más.
- Despliegue: mlx-vlm (versión 0.7.8 probada) más el script `install_port.py` incluido en el repo, que instala el modelo `nemotron_h_omni` y registra su formato de chat. No se mencionan vLLM, llama.cpp, Ollama ni TGI para este formato.
- Caché KV: solo 8 de 88 capas son de atención, por lo que una caché de 128K ocupa ~1 GB.
- Latencia: procesamiento de prompt de 550–950 tokens/s con imágenes y ~755 tokens/s a 128K.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye datos de benchmarks ni especificaciones de modelos alternativos que permitan una comparación rigurosa. Como referencia estructural, el propio modelo base BF16 de NVIDIA (nvidia/NVIDIA-Nemotron-3.5-Bolt-74B-A9B-BF16) sería la alternativa directa en precisión completa, pero no se dispone de sus métricas comparativas en esta información.

## Limitaciones y advertencias

- Requisito de hardware muy restrictivo: 128 GB de memoria unificada en Apple Silicon; no es desplegable en GPUs convencionales.
- Dependencia de un parche: mlx-vlm no soporta de forma nativa la arquitectura; hay que ejecutar `install_port.py`, que modifica la instalación de mlx-vlm.
- Un prompt admite imágenes o vídeo, no ambos a la vez, por coherencia con la referencia de NVIDIA.
- Clips de vídeo superiores a 180 fotogramas no fueron probados.
- El modelo no tiene torre de audio.
- No se dispone de datos de sesgos, alucinación ni evaluación de seguridad en esta información; la model card remite a la ficha del modelo base de NVIDIA para esas notas.
- Idiomas soportados no documentados formalmente; solo se verificaron español, japonés y chino en pruebas puntuales.
- Licencia OpenMDW 1.1: es una licencia de pesos abiertos con términos propios; conviene revisar sus condiciones antes de uso comercial.
- La conversión no altera el comportamiento ni la alineación, pero el autor no garantiza resultados idénticos más allá de las métricas de fidelidad reportadas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/divinetribe/NVIDIA-Nemotron-3.5-Bolt-74B-A9B-MLX-8bit
- Modelo base de NVIDIA: https://huggingface.co/nvidia/NVIDIA-Nemotron-3.5-Bolt-74B-A9B-BF16
- Licencia OpenMDW 1.1: https://openmdw.ai/license/1-1/
- Repositorio Claude Code Local: https://github.com/nicedreamzapp/claude-code-local
- Perfil del autor en GitHub: https://github.com/nicedreamzapp
- Perfil del autor en Hugging Face: https://huggingface.co/divinetribe
- Leaderboard Agent-12: https://nicedreamzapp.github.io/agent12/
