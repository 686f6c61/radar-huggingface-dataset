# divinetribe/NVIDIA-Nemotron-3.5-Bolt-74B-A9B-MLX-8bit

## Resumen

Nemotron-3.5 Bolt 74B-A9B (MLX 8-bit) es una conversión a MLX del modelo multimodal de NVIDIA `nvidia/NVIDIA-Nemotron-3.5-Bolt-74B-A9B-BF16`, realizada por el usuario `divinetribe` para ejecutarse en Apple Silicon. El modelo original combina un modelo de lenguaje híbrido con arquitectura MoE (Mamba2, capas de atención y capas MoE con distinto número de expertos por capa, bautizado como "Puzzle-searched") con un codificador de visión RADIO, lo que le permite procesar texto, imágenes y vídeo.

La conversión mantiene los 28.725 tensores del checkpoint original mapeados por nombre y forma, con cuantización afín de 8 bits y grupo de 64, dejando el torre de visión, el proyector y la cabeza de salida en bf16. El resultado ocupa unos 81 GB en disco y requiere un Mac con 128 GB de memoria unificada. Es relevante porque permite ejecutar en local, sobre hardware Apple, un modelo multimodal de gama alta con ventana de contexto de 128K tokens y modo de razonamiento activable, algo que hasta ahora exigía GPUs de datacenter.

El modelo está pensado para desarrolladores y agentes locales: soporta tool calling, salida JSON válida, razonamiento multi-paso y entrada de vídeo con poda de tokens. La licencia es OpenMDW 1.1, heredada de NVIDIA.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Híbrida: Mamba2 + atención + capas MoE con distinto número de expertos por capa ("Puzzle-searched"); codificador de visión RADIO; 88 capas en total (solo 8 de atención) |
| Parametros totales | 74B (según el nombre del modelo; recuento no verificado por el autor de la ficha) |
| Parametros activos | 9B (A9B, según el nombre del modelo) |
| Longitud de contexto | 128K tokens (verificado: encontró un número oculto a 32K y a 128K) |
| Tipos de cuantizacion | 8-bit afín, group size 64 (torre de visión, proyector y cabeza de salida en bf16) |
| Idiomas soportados | No disponible en la model card; probado con español, japonés y chino |
| Licencia | OpenMDW 1.1 |
| Formato de pesos | safetensors (MLX), 1.863 tensores, ~81 GB en disco |

## Arquitectura y entrenamiento

El modelo original de NVIDIA usa una arquitectura híbrida poco habitual: combina capas Mamba2 (state space model), capas de atención clásica y capas MoE, con un número de expertos distinto en cada capa (de ahí el nombre "Puzzle-searched"). Solo 8 de las 88 capas son de atención, lo que reduce drásticamente el coste de la caché KV: la caché de 128K tokens ocupa aproximadamente 1 GB. El codificador visual es RADIO, y el pipeline es `image-text-to-text` con soporte de vídeo mediante poda de tokens (rate 0,7 por defecto, configurable con `video_pruning_rate=`).

La conversión a MLX la realizó `divinetribe` escribiendo un modelo `nemotron_h_omni` para `mlx-vlm` que se distribuye dentro del propio repositorio (no está todavía en la versión estándar de `mlx-vlm`). La verificación se hizo contra el código de referencia de NVIDIA: coincidencia de pesos por nombre y forma en ambos sentidos, coincidencia exacta de tokens de imagen (300 tokens para la foto de prueba), coseno de 0,99998 en el torre de visión, 0,99995 en el proyector, 0,9993 o superior en cada una de las 88 capas del modelo de lenguaje y coseno de 0,999997 en los logits finales con KL de 0,00075. Para vídeo, coseno de 0,99981 tras la poda, con máscara idéntica en el 100 % de los tokens.

No se dispone de detalles sobre el dataset de entrenamiento, número de tokens, ni si hubo RLHF o DPO; la model card remite a la ficha del modelo base de NVIDIA para esa información.

## Capacidades

- Generación de texto y razonamiento multi-paso; modo de razonamiento activable o desactivable mediante la variable `enable_thinking` de la plantilla de chat.
- Comprensión de imágenes: fotos, documentos con OCR, gráficos de barras, múltiples imágenes en un mismo prompt.
- Comprensión de vídeo: clips de hasta 180 fotogramas (90 s probados), con detección de movimiento, lectura de tarjetas numeradas y localización de fotogramas concretos.
- Tool calling / function calling: genera llamadas bien formadas con argumentos correctos, usa el resultado de la herramienta en la respuesta y omite herramientas cuando no son necesarias.
- Salida JSON válida a la primera, sin bloque de código.
- Capacidades multilingües: respuestas correctas en español, japonés y chino.
- Contexto largo: 128K tokens con recuperación de información enterrada.
- Conversaciones multi-turno con imagen persistente (responde sobre la imagen dos turnos después).
- No dispone de torre de audio.

## Casos de uso

- Agentes locales sobre Apple Silicon: el modelo puede ejecutarse como agente de código o de tareas dentro de un servidor local compatible con la API de Anthropic (el autor lo integra en su proyecto Claude Code Local), con tool calling fiable y razonamiento activable.
- Atención al cliente multimodal: gestiona conversaciones multi-turno con imágenes adjuntas (capturas, facturas, fotos de producto) y mantiene el contexto de la imagen varios turnos después.
- Procesamiento de documentos y OCR: lectura de campos de facturas, formularios y documentos escaneados; en la prueba se leyeron los siete campos de una factura de prueba sin errores.
- Análisis de gráficos y dashboards: extracción de valores de gráficos de barras, cálculo de máximos, mínimos y sumas, útil para informes automatizados.
- Análisis de vídeo en local: revisión de clips de hasta 90 s (detección de objetos, seguimiento de movimiento, lectura de números en fotogramas) sin subir el material a la nube, con poda de tokens para reducir coste.
- Asistente de programación con salida estructurada: generación de JSON válido y llamadas a herramientas en pipelines de CI/CD o scripts de automatización.
- Recuperación sobre contexto largo: análisis de contratos, expedientes o bases de código de hasta 128K tokens, aprovechando que la caché KV ocupa solo ~1 GB.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

La model card incluye únicamente pruebas funcionales (16 comprobaciones, todas superadas en un M5 Max de 128 GB con `mlx-vlm` 0.7.8 más `install_port.py`), sin métricas comparativas tipo MMLU, HumanEval o GSM8K.

## Requisitos de hardware

- VRAM/memoria: ~81 GB cargado; pico de ~89 GB con vídeo de 90 s y ~91 GB con contexto de 128K. Requiere un Mac con 128 GB de memoria unificada.
- GPUs recomendadas: Apple Silicon de gama alta con 128 GB (M5 Max probado). No es un formato para GPUs NVIDIA; para esas plataformas habría que usar el checkpoint BF16 original o una conversión GGUF.
- Cabe en GPU consumer: no en el sentido habitual; solo en Mac con 128 GB de memoria unificada.
- Despliegue: `mlx-vlm` (con `install_port.py` incluido en el repo, que instala el modelo `nemotron_h_omni` y registra el formato de chat), más `torch` y `torchvision`. No hay soporte indicado para vLLM, llama.cpp, Ollama ni TGI en esta conversión.
- Latencia y throughput: 37-41 tokens/s de generación; procesamiento de prompt de 550-950 tokens/s con imágenes y ~755 tokens/s a 128K, medidos en un M5 Max de 128 GB.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Multimodal | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Nemotron-3.5 Bolt 74B-A9B (MLX 8-bit) | 74B totales / 9B activos | 128K | Texto, imagen, vídeo | OpenMDW 1.1 | MLX (Apple Silicon), 81 GB |
| Nemotron-3.5 Bolt 74B-A9B (BF16, NVIDIA) | 74B totales / 9B activos | 128K | Texto, imagen, vídeo | OpenMDW 1.1 | Safetensors BF16, orientado a GPUs NVIDIA |
| Modelos MoE de ~70B activando ~9B (p. ej. familia Mixtral/Qwen MoE) | ~70B / ~9-13B activos | Variable (32K-128K) | Habitualmente solo texto | Variable | GGUF, safetensors, MLX |

No se dispone de datos de benchmarks que permitan comparar el rendimiento numérico con alternativas. La comparativa se limita a parámetros, contexto, modalidades y licencia.

## Limitaciones y advertencias

- La conversión no modifica el comportamiento ni la alineación del modelo original; los sesgos y riesgos de seguridad son los del modelo base de NVIDIA (consultar su ficha).
- No se han publicado notas de sesgos, datos de entrenamiento ni evaluación de seguridad en esta ficha; hay que remitirse al modelo base.
- Riesgo de alucinación estándar en modelos de lenguaje; no hay evaluación específica publicada para esta conversión.
- Requiere un Mac con 128 GB de memoria unificada; no es viable en equipos con menos memoria.
- `mlx-vlm` estándar no carga el modelo: es obligatorio ejecutar `install_port.py`, que modifica la instalación local de `mlx-vlm`.
- Un prompt admite imágenes o vídeo, pero no ambos a la vez (igual que la referencia de NVIDIA).
- Clips de vídeo de más de 180 fotogramas no han sido probados.
- No hay torre de audio: no procesa audio.
- La licencia OpenMDW 1.1 condiciona el uso comercial; revisar sus términos antes de desplegar en producción.
- El recuento de parámetros (74B totales / 9B activos) procede del nombre del modelo y no está verificado por el autor de la ficha.
- Idiomas soportados no documentados oficialmente; solo se confirman pruebas en español, japonés y chino.

## Enlaces

- Hugging Face: https://huggingface.co/divinetribe/NVIDIA-Nemotron-3.5-Bolt-74B-A9B-MLX-8bit
- Modelo base: https://huggingface.co/nvidia/NVIDIA-Nemotron-3.5-Bolt-74B-A9B-BF16
- Licencia OpenMDW 1.1: https://openmdw.ai/license/1-1/
- Repositorio del autor (Claude Code Local): https://github.com/nicedreamzapp/claude-code-local
- Perfil del autor en GitHub: https://github.com/nicedreamzapp
- Perfil del autor en Hugging Face: https://huggingface.co/divinetribe
- Leaderboard de agentes locales Agent-12: https://nicedreamzapp.github.io/agent12/
