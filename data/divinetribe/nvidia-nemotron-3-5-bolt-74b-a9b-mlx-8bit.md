# divinetribe/NVIDIA-Nemotron-3.5-Bolt-74B-A9B-MLX-8bit

## Resumen

NVIDIA-Nemotron-3.5-Bolt-74B-A9B-MLX-8bit es una conversión a formato MLX de 8 bits del modelo multimodal Nemotron-3.5 Bolt 74B-A9B de NVIDIA, publicada por el usuario divinetribe para su ejecución en Apple Silicon. El modelo original combina un encoder de visión RADIO con un lenguaje híbrido denominado internamente Puzzle, que mezcla capas Mamba2, capas de atención y capas MoE con distinto número de expertos por capa. Esta conversión preserva los 28.725 tensores del checkpoint original y habilita inferencia de texto, imagen y vídeo en Macs con memoria unificada.

La relevancia de esta ficha radica en que el modelo base no es cargable con mlx-vlm estándar: el autor ha escrito e incluido un módulo `nemotron_h_omni` que registra la arquitectura y el formato de chat, y lo distribuye junto a los pesos. Es, por tanto, una vía práctica para probar un modelo de 74.885 millones de parámetros con capacidades de visión y vídeo en hardware de consumo de gama alta (128 GB de memoria unificada), con velocidades de generación de 37 a 41 tokens por segundo en un M5 Max.

El modelo soporta modo de razonamiento activable mediante la plantilla de chat (`enable_thinking`), tool calling, contexto largo verificado hasta 128K tokens y respuesta multilingüe, aunque la model card no detalla la lista completa de idiomas soportados. La licencia es OpenMDW 1.1, heredada del checkpoint de NVIDIA.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Híbrida: capas Mamba2 + atención + MoE (denominada Puzzle), con encoder de visión RADIO |
| Parametros totales | 74.885.081.096 |
| Parametros activos | 9B (según nomenclatura A9B del nombre; no se detalla el desglose por capa) |
| Longitud de contexto | 128K tokens (verificado en pruebas del autor) |
| Tipos de cuantizacion | 8-bit affine, group size 64; torre de visión, proyector y cabeza de salida en bf16 |
| Idiomas soportados | No disponible (probados español, japonés y chino en la model card) |
| Licencia | OpenMDW 1.1 |
| Formato de pesos | safetensors (MLX), 1.863 tensores, ~81 GB en disco |
| Capas totales | 88 (solo 8 son de atención) |
| Modalidades | Texto, imagen, vídeo (sin torre de audio) |
| Librería | mlx, mlx-vlm (requiere puerto `nemotron_h_omni`) |

## Arquitectura y entrenamiento

La arquitectura del modelo base es una mezcla híbrida que combina capas de espacio de estados (Mamba2), capas de atención clásica y capas de mezcla de expertos con un número variable de expertos por capa. De las 88 capas totales, únicamente 8 son de atención, lo que reduce drásticamente el coste del caché KV: según el autor, un contexto de 128K ocupa aproximadamente 1 GB de caché. El componente de visión es un encoder RADIO seguido de un proyector que mapea las representaciones visuales al espacio del modelo de lenguaje. El procesamiento de vídeo emplea una técnica de poda de tokens configurable mediante `video_pruning_rate` (0,7 por defecto), heredada de la implementación de referencia de NVIDIA.

No se dispone de información sobre el volumen de tokens de entrenamiento, la composición del dataset ni si se aplicaron fases de RLHF o DPO; la model card remite a la ficha del modelo base de NVIDIA para esos detalles. La conversión a MLX no altera el comportamiento ni el alineamiento del modelo original: el autor verificó la equivalencia numérica capa a capa contra la implementación fp32 de referencia, obteniendo una similitud coseno mínima de 0,9993 en las 88 capas y de 0,999997 en los logits finales, con KL de 0,00075 y coincidencia en el token top-1. La torre de visión alcanza coseno 0,99998 y el proyector 0,99995 frente a la referencia fp32.

## Capacidades

- Generación de texto y razonamiento, con modo de pensamiento activable o desactivable mediante `enable_thinking` en la plantilla de chat.
- Comprensión de imágenes: descripción, conteo de objetos, lectura de documentos (OCR) y extracción de datos de facturas.
- Interpretación de gráficos: lectura de valores de barras, identificación de máximos, mínimos y suma.
- Comprensión de vídeo: seguimiento de movimiento, lectura de contenido temporal (números en tarjetas de color), localización de fotogramas concretos en clips de hasta 180 fotogramas.
- Entrada de múltiples imágenes en un mismo prompt, con referencias separadas a cada una.
- Tool calling / function calling con formato `<tool_call>` bien construido, uso del resultado de la herramienta en la respuesta y omisión de herramientas cuando no son necesarias.
- Salida JSON válida en el primer intento, sin valla de código.
- Conversación multi-turno con imagen persistente en el contexto.
- Capacidad multilingüe: respuestas correctas en español, japonés y chino en las pruebas del autor.
- Contexto largo: localización de información oculta a 32K y 128K tokens.
- Sin soporte de audio (el modelo no incluye torre de audio).

## Casos de uso

- Análisis de documentos y facturas en local: el modelo lee los campos de una factura (siete campos en la prueba del autor) y puede integrarse en un flujo de extracción de datos sin enviar documentos sensibles a la nube, aprovechando que toda la inferencia ocurre en el Mac.
- Asistente de código en Apple Silicon: combinado con el servidor MLX compatible con la API de Anthropic del proyecto Claude Code Local, permite ejecutar tareas de agente de programación íntegramente en el dispositivo, con tool calling fiable y salida JSON válida.
- Descripción y accesibilidad de vídeo: generación de descripciones de clips cortos (hasta 180 fotogramas) para subtitulado automático o audiodescripción, con poda de tokens configurable para ajustar coste y precisión.
- Análisis de gráficos y paneles de datos: extracción de valores de gráficos de barras, cálculo de máximos, mínimos y sumas, útil para automatizar la lectura de informes visuales.
- Atención al cliente con contexto largo: conversaciones multi-turno que mantienen información de imágenes y texto a lo largo de muchos turnos, con una ventana de 128K que permite arrastrar historiales extensos sin truncar.
- Investigación y evaluación de modelos híbridos: al ser una conversión fiel y verificada numéricamente, sirve para estudiar el comportamiento de arquitecturas Mamba2 + atención + MoE en entornos locales sin depender de clústeres con GPU.
- Procesamiento por lotes de imágenes en local: clasificación y conteo de objetos en varias imágenes por prompt, adecuado para tareas de catalogación o control de calidad donde la privacidad es requisito.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandarizados (MMLU, HumanEval, GSM8K u otros) en la información disponible. La model card únicamente reporta pruebas funcionales cualitativas y métricas de fidelidad de la conversión:

| Prueba | Resultado reportado |
|---|---|
| Fidelidad de pesos (mapeo de tensores) | 28.725 tensores mapeados, todos con nombre y forma correctos |
| Similitud coseno por capa (88 capas) | ≥ 0,9993 frente a fp32 |
| Similitud coseno de logits finales | 0,999997 (KL 0,00075, top-1 coincidente) |
| Torre de visión (RADIO) | Coseno 0,99998 frente a fp32 |
| Proyector de visión | Coseno 0,99995 frente a fp32 |
| Embeddings de vídeo tras poda | Coseno 0,99981; máscara de poda coincidente al 100% |
| Velocidad de generación (M5 Max, 128 GB) | 37–41 tokens/s |
| Procesamiento de prompt | 550–950 tokens/s con imágenes; ~755 tokens/s a 128K |
| Memoria en carga | ~81 GB; pico ~89 GB con 90 s de vídeo; ~91 GB a 128K |
| Caché KV a 128K | ~1 GB (solo 8 capas de atención) |

## Requisitos de hardware

- VRAM/memoria unificada estimada: ~81 GB para cargar los pesos en 8 bits; pico de ~89 GB con vídeo de 90 segundos y ~91 GB con contexto de 128K.
- Hardware recomendado: Mac con 128 GB de memoria unificada; el autor reporta 37–41 tokens/s en un M5 Max con 128 GB. No se han publicado pruebas en otros chips.
- No cabe en GPUs de consumo convencionales (RTX 4090 con 24 GB, etc.) ni en Macs de 64 GB o menos en esta cuantización de 8 bits.
- Opciones de despliegue: mlx-vlm (versión 0.7.8 probada) más el script `install_port.py` incluido en el repo, que instala el módulo `nemotron_h_omni` y registra el formato de chat. No se menciona soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: generación de 37–41 tokens/s; procesamiento de prompt de 550–950 tokens/s con imágenes y ~755 tokens/s a 128K de contexto.

## Comparativa con modelos similares

No se dispone de datos de benchmarks que permitan una comparación cuantitativa con modelos de la misma categoría. A continuación se comparan únicamente características estructurales verificables:

| Modelo | Parámetros | Contexto | Modalidades | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Nemotron-3.5 Bolt 74B-A9B (MLX 8-bit, esta ficha) | 74,9B totales / 9B activos | 128K | Texto, imagen, vídeo | OpenMDW 1.1 | Hugging Face, requiere mlx-vlm + puerto |
| Nemotron-3.5 Bolt 74B-A9B (BF16, original de NVIDIA) | 74,9B totales / 9B activos | 128K | Texto, imagen, vídeo | OpenMDW 1.1 | Hugging Face (NVIDIA) |
| Alternativas de tamaño similar | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Requiere hardware Apple Silicon con 128 GB de memoria unificada; no es desplegable en GPUs de consumo ni en Macs de menor capacidad en esta cuantización.
- mlx-vlm estándar no carga el modelo: es obligatorio ejecutar `install_port.py`, que modifica la instalación local de mlx-vlm. Si se actualiza la librería, puede ser necesario reinstalar el puerto.
- Un mismo prompt admite imágenes o vídeo, pero no ambos simultáneamente, replicando la limitación de la implementación de referencia de NVIDIA.
- Los clips de vídeo superiores a 180 fotogramas no fueron probados; el comportamiento más allá de ese límite es desconocido.
- El modelo no dispone de torre de audio: no procesa entrada de sonido.
- La model card no detalla sesgos conocidos, riesgos de alucinación ni la lista completa de idiomas; remite a la ficha del modelo base de NVIDIA para esas notas de seguridad y sesgo.
- La licencia OpenMDW 1.1 es una licencia de pesos abiertos con términos propios; debe revisarse en el enlace oficial antes de un uso comercial.
- La conversión no altera el alineamiento del modelo original, pero tampoco lo mejora: los riesgos de alucinación y sesgo del checkpoint de NVIDIA persisten.
- Las pruebas funcionales reportadas son cualitativas y realizadas por el autor de la conversión, no por un tercero independiente.
- El repositorio tiene 0 likes y 1.807 descargas en el momento de la consulta, lo que indica una validación comunitaria todavía limitada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/divinetribe/NVIDIA-Nemotron-3.5-Bolt-74B-A9B-MLX-8bit
- Modelo base de NVIDIA: https://huggingface.co/nvidia/NVIDIA-Nemotron-3.5-Bolt-74B-A9B-BF16
- Licencia OpenMDW 1.1: https://openmdw.ai/license/1-1/
- Repositorio Claude Code Local: https://github.com/nicedreamzapp/claude-code-local
- Perfil de GitHub del autor: https://github.com/nicedreamzapp
- Perfil de Hugging Face del autor: https://huggingface.co/divinetribe
- Leaderboard Agent-12 de agentes locales: https://nicedreamzapp.github.io/agent12/
