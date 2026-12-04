# divinetribe/NVIDIA-Nemotron-3.5-Bolt-74B-A9B-MLX-8bit

## Resumen

Nemotron-3.5 Bolt 74B-A9B es un modelo multimodal (texto, imagen y vídeo) desarrollado originalmente por NVIDIA, aquí redistribuido por el usuario `divinetribe` como conversión a formato MLX de 8 bits para Apple Silicon. El modelo base es `nvidia/NVIDIA-Nemotron-3.5-Bolt-74B-A9B-BF16`, y esta build concreta permite ejecutar el modelo en Macs con 128 GB de memoria unificada mediante la librería `mlx-vlm`, algo que la versión estándar de mlx-vlm todavía no soporta de forma nativa.

La arquitectura es un híbrido denominado internamente `nemotron_h_omni`: combina capas Mamba2, capas de atención y capas MoE con un número de expertos distinto por capa, a lo que se suma un codificador visual RADIO. El modelo tiene 74.885.081.096 parámetros totales (aproximadamente 74,9 mil millones) y, por el sufijo A9B, unos 9 mil millones de parámetros activos por token, lo que lo sitúa en la categoría de modelos MoE de gran tamaño pero coste de inferencia moderado.

Su relevancia actual radica en que es una de las pocas conversiones que preserva la totalidad del checkpoint original (28.725 tensores mapeados, 1.863 tensores en la build MLX) incluyendo visión y vídeo, con verificaciones numéricas frente al código de referencia de NVIDIA. Está pensado para desarrolladores que quieran ejecutar un modelo multimodal de frontera íntegramente en local sobre hardware Apple, sin depender de GPUs dedicadas ni de servicios en la nube.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Híbrida `nemotron_h_omni`: Mamba2 + atención + MoE (número de expertos variable por capa) + codificador visual RADIO |
| Parametros totales | 74.885.081.096 (~74,9 B) |
| Parametros activos | ~9 B (por el sufijo A9B del nombre; no se detalla el reparto exacto) |
| Longitud de contexto | 128K tokens (verificado en la model card; caché de ~1 GB por las pocas capas de atención) |
| Tipos de cuantizacion | 8-bit afín, group size 64; torre de visión, proyector y cabeza de salida en bf16 |
| Idiomas soportados | No disponible de forma oficial; probados español, japonés y chino con respuestas correctas |
| Licencia | OpenMDW 1.1 |
| Formato de pesos | safetensors (MLX), 1.863 tensores, ~81 GB en disco |

## Arquitectura y entrenamiento

El modelo base de NVIDIA emplea una arquitectura híbrida poco convencional: solo 8 de las 88 capas son de atención, mientras que el resto combina bloques Mamba2 (modelos de espacio de estados) y capas MoE con un número de expertos que varía de una capa a otra. Esta mezcla reduce drásticamente el coste de memoria de la caché KV (aproximadamente 1 GB para 128K tokens) y permite un rendimiento de decodificación alto en hardware con ancho de banda limitado como Apple Silicon. El componente multimodal lo aporta un codificador visual RADIO seguido de un proyector hacia el espacio del modelo de lenguaje, con soporte adicional de vídeo mediante poda de tokens (rate 0,7 por defecto).

No se dispone en la información proporcionada de detalles sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO; la model card remite a la ficha del modelo base de NVIDIA para esos datos. La conversión de `divinetribe` no altera el comportamiento ni el alineamiento del modelo: se limita a reempaquetar los pesos en MLX 8-bit y a portar el código de inferencia (`nemotron_h_omni`) a mlx-vlm. Las verificaciones reportadas incluyen coincidencia de todos los tensores por nombre y forma, coseno de 0,99998 en la torre visual frente a referencia fp32, coseno ≥0,9993 en las 88 capas del modelo de lenguaje y coseno 0,999997 en los logits finales con KL de 0,00075.

## Capacidades

- Generación de texto y razonamiento multi-paso, con modo de pensamiento activable o desactivable mediante `enable_thinking` en la plantilla de chat.
- Comprensión de imágenes: descripción, conteo de objetos, lectura de documentos y OCR (lectura exacta de los siete campos de una factura de prueba), interpretación de gráficos (valores de barras, máximo, mínimo y suma).
- Comprensión de vídeo: clips de hasta 180 fotogramas (90 s) con lectura de contenido, detección de movimiento y localización de fotogramas concretos; poda de tokens configurable por llamada con `video_pruning_rate=`.
- Soporte de múltiples imágenes en un mismo prompt, con referencias separadas por imagen.
- Tool calling / function calling: genera `<tool_call>` bien formado con argumentos correctos, usa el resultado de la herramienta en la respuesta y omite herramientas cuando no son necesarias.
- Salida JSON válida en el primer intento, sin vallas de código.
- Capacidades multilingües: respuestas correctas en español, japonés y chino en las pruebas del autor.
- Conversación multi-turno con imagen persistente (responde a partir de la imagen dos turnos después).
- Contexto largo efectivo: localización de información oculta a 32K y 128K tokens.
- No dispone de torre de audio.

## Casos de uso

- Asistencia documental y OCR en local: el modelo lee facturas, formularios y documentos escaneados campo a campo, lo que permite montar un pipeline de extracción de datos sin enviar documentos sensibles a la nube, usando una Mac con 128 GB como servidor.
- Análisis de vídeo de vigilancia o monitorización: con clips de hasta 90 s y poda de tokens configurable, se puede detectar movimiento, contar objetos o localizar eventos concretos en grabaciones, útil en entornos donde la privacidad impide subir vídeo a APIs externas.
- Agente de código en local: al soportar tool calling y JSON estructurado, encaja en el proyecto Claude Code Local del mismo autor como modelo de agente que ejecuta herramientas en el sistema de archivos y devuelve resultados en formato consumible por el orquestador.
- Automatización de atención al cliente multi-turno: la ventana de 128K y la persistencia de imágenes entre turnos permiten gestionar conversaciones largas con capturas de pantalla o fotos del producto adjuntas.
- Análisis de gráficos e informes financieros: la lectura exacta de valores de barras y cálculos derivados (máximo, mínimo, suma) facilita la extracción automática de métricas de informes en PDF convertidos a imagen.
- Asistente de accesibilidad: descripción de imágenes y vídeos en tiempo real (37-41 tokens/s en M5 Max) para usuarios con discapacidad visual, ejecutándose íntegramente en el dispositivo.
- Prototipado de investigación multimodal: al ser una conversión fiel del checkpoint de NVIDIA con verificaciones numéricas documentadas, sirve para reproducir resultados del modelo base en hardware Apple sin necesidad de GPUs NVIDIA.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible. La model card únicamente reporta verificaciones de fidelidad numérica frente al modelo de referencia y pruebas funcionales cualitativas:

| Prueba | Resultado reportado |
|---|---|
| Fidelidad de pesos (mapeo de tensores) | 28.725 tensores del checkpoint original mapeados; 1.863 en la build MLX |
| Torre visual (RADIO) vs. referencia fp32 | Coseno 0,99998 |
| Proyector visual vs. referencia fp32 | Coseno 0,99995 |
| Modelo de lenguaje, 88 capas vs. fp32 | Coseno ≥ 0,9993 por capa |
| Logits finales vs. referencia | Coseno 0,999997; KL 0,00075; top-1 coincide |
| Embeddings de vídeo tras poda | Coseno 0,99981; máscara de poda coincide al 100 % |
| Velocidad de generación (M5 Max 128 GB) | 37-41 tokens/s |
| Procesamiento de prompt con imágenes | 550-950 tokens/s |
| Procesamiento de prompt a 128K | ~755 tokens/s |
| Memoria cargado / pico con vídeo 90 s / pico a 128K | 81 GB / ~89 GB / ~91 GB |

## Requisitos de hardware

- Memoria: se requieren 128 GB de memoria unificada en Mac; el modelo ocupa ~81 GB cargado y alcanza picos de ~89 GB con vídeo de 90 s y ~91 GB a 128K de contexto.
- GPU: exclusivamente Apple Silicon (MLX); probado en un M5 Max con 128 GB. No está pensado para GPUs NVIDIA o AMD.
- No cabe en GPUs de consumo convencionales (RTX 4090 con 24 GB, etc.) ni en Macs de 64 GB o menos.
- Despliegue: `mlx-vlm` (versión 0.7.8 probada) más el script `install_port.py` incluido en el repo, que registra el modelo `nemotron_h_omni` y su formato de chat. Requiere `pip install -U mlx-vlm torch torchvision`.
- Latencia y throughput: 37-41 tokens/s de generación en M5 Max; 550-950 tokens/s de prefill con imágenes y ~755 tokens/s a 128K de contexto.
- La caché KV es reducida (~1 GB a 128K) gracias a que solo 8 de las 88 capas son de atención, lo que abarata el contexto largo frente a transformers densos equivalentes.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Modalidades | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Nemotron-3.5 Bolt 74B-A9B (esta build MLX 8-bit) | ~74,9 B totales / ~9 B activos | 128K | Texto, imagen, vídeo | OpenMDW 1.1 | Hugging Face (MLX, Apple Silicon) |
| NVIDIA-Nemotron-3.5-Bolt-74B-A9B-BF16 (base) | ~74,9 B totales / ~9 B activos | 128K | Texto, imagen, vídeo | OpenMDW 1.1 | Hugging Face (bf16, requiere GPUs de gran memoria) |
| Otros modelos MoE multimodales de tamaño comparable | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone en la información proporcionada de datos de rendimiento comparativo (benchmarks) frente a alternativas de la misma categoría, por lo que la comparación se limita a parámetros, contexto, modalidades y licencia.

## Limitaciones y advertencias

- Requiere hardware muy específico: solo funciona en Apple Silicon con 128 GB de memoria unificada; no es desplegable en GPUs convencionales ni en servidores x86 estándar.
- Dependencia de un parche no oficial: mlx-vlm no soporta el modelo de forma nativa; hay que ejecutar `install_port.py`, que modifica la instalación de mlx-vlm y puede romperse con actualizaciones de la librería.
- Un prompt admite imágenes o vídeo, pero no ambos a la vez, igual que la referencia de NVIDIA.
- Los clips de vídeo superiores a 180 fotogramas no fueron probados; el comportamiento más allá de ese límite es desconocido.
- No dispone de torre de audio: no procesa entrada de sonido.
- Riesgo de alucinación inherente a los modelos de lenguaje; no se documentan en esta ficha tasas de error ni evaluaciones de veracidad.
- Sesgos: la model card remite a la ficha del modelo base de NVIDIA para las notas de sesgo y seguridad; esta conversión no aplica ningún ajuste adicional de alineamiento.
- Idiomas oficialmente soportados no disponibles; las pruebas multilingües son anecdóticas (español, japonés, chino) y no constituyen una evaluación sistemática.
- Licencia OpenMDW 1.1: es necesario revisar sus términos antes de un uso comercial; la build se redistribuye bajo la misma licencia que el modelo base.
- El rendimiento (37-41 tokens/s) se midió en un M5 Max con 128 GB; en máquinas con menos ancho de banda o generaciones anteriores de chip será previsiblemente inferior, aunque no se aportan cifras.
- La fecha de creación del repositorio (2026-10-15) y la información de la model card deben contrastarse con la ficha oficial de NVIDIA para datos de entrenamiento y evaluación.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/divinetribe/NVIDIA-Nemotron-3.5-Bolt-74B-A9B-MLX-8bit
- Modelo base: https://huggingface.co/nvidia/NVIDIA-Nemotron-3.5-Bolt-74B-A9B-BF16
- Licencia OpenMDW 1.1: https://openmdw.ai/license/1-1/
- Repositorio del autor (Claude Code Local): https://github.com/nicedreamzapp/claude-code-local
- Perfil del autor en GitHub: https://github.com/nicedreamzapp
- Perfil del autor en Hugging Face: https://huggingface.co/divinetribe
- Leaderboard de agentes locales Agent-12: https://nicedreamzapp.github.io/agent12/
