# divinetribe/NVIDIA-Nemotron-3.5-Bolt-74B-A9B-MLX-8bit

## Resumen

Nemotron-3.5 Bolt 74B-A9B (MLX 8-bit) es una conversión a 8 bits para Apple Silicon del modelo multimodal de NVIDIA `nvidia/NVIDIA-Nemotron-3.5-Bolt-74B-A9B-BF16`, publicada por el usuario `divinetribe`. El modelo original combina un lenguaje híbrido con capas Mamba2, atención y MoE (con distinto número de expertos por capa, según la model card) junto a un codificador visual RADIO, lo que permite procesar texto, imágenes y vídeo en un único pipeline `image-text-to-text`.

La relevancia de esta ficha radica en que el autor ha tenido que escribir un modelo `nemotron_h_omni` para `mlx-vlm` porque la librería estándar todavía no carga esta arquitectura; el port se distribuye dentro del propio repositorio. La conversión mantiene los 28.725 tensores del checkpoint de NVIDIA y aplica cuantización afín de 8 bits con tamaño de grupo 64, dejando la torre de visión, el proyector y la cabeza de salida en bf16.

El resultado ocupa unos 81 GB en disco y está pensado para Macs de 128 GB de memoria unificada, con una velocidad medida de 37 a 41 tokens/s en un M5 Max. La licencia es OpenMDW 1.1, la misma del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Híbrida: Mamba2 + atención + MoE (distinto número de expertos por capa) + codificador visual RADIO; tipo `nemotron_h_omni` en mlx-vlm |
| Parametros totales | 74B (según nombre del modelo; recuento de parámetros no verificado en la información disponible) |
| Parametros activos | 9B (según nombre del modelo; no verificado) |
| Longitud de contexto | 128K tokens (probado en la model card) |
| Tipos de cuantizacion | 8-bit afín, group size 64; torre de visión, proyector y output head en bf16 |
| Idiomas soportados | No disponible de forma explícita; la model card indica respuestas correctas en español, japonés y chino |
| Licencia | OpenMDW 1.1 (`license: other`, `license_name: openmdw-1.1`) |
| Formato de pesos | safetensors (MLX), 1.863 tensores, ~81 GB en disco |

## Arquitectura y entrenamiento

El modelo base de NVIDIA emplea una arquitectura híbrida denominada en la model card como "Puzzle-searched hybrid language model": combina capas Mamba2, capas de atención y capas MoE con un número de expertos variable por capa. Según el autor de la conversión, solo 8 de las 88 capas son de atención, lo que explica que una caché de 128K ocupe aproximadamente 1 GB. El componente multimodal es un codificador visual RADIO seguido de un proyector hacia el espacio del modelo de lenguaje.

No se dispone en la información proporcionada de datos sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO. La model card de esta conversión remite a la del modelo base de NVIDIA para esos detalles. La conversión a MLX no altera el comportamiento ni la alineación del modelo original: el autor verificó que los 28.725 tensores del checkpoint mapean por nombre y forma en ambos sentidos, y que el procesador (plantilla de chat, token ids y valores de píxel) coincide exactamente con la referencia de NVIDIA.

Como innovaciones técnicas destacables de esta build: el port `nemotron_h_omni` para `mlx-vlm` (instalable con `install_port.py`), la preservación en bf16 de visión, proyector y cabeza de salida, y el uso de la poda de tokens de vídeo de NVIDIA (0,7 por defecto, configurable con `video_pruning_rate=`). Las verificaciones numéricas reportadas incluyen coseno 0,99998 en la torre RADIO frente a referencia fp32, coseno ≥ 0,9993 en las 88 capas del LM, coseno 0,999997 en logits finales con KL 0,00075, y coseno 0,99981 en embeddings de vídeo.

## Capacidades

- Generación de texto y razonamiento, con modo de pensamiento activable o desactivable mediante `enable_thinking` en la plantilla de chat (etiquetas think).
- Comprensión de imágenes: descripción, conteo de objetos, OCR de documentos (la model card reporta lectura exacta de los siete campos de una factura de prueba) y lectura de gráficos (cinco valores de barras, máximo, mínimo y suma).
- Comprensión de vídeo: clips de 12 s con tarjetas de color numeradas, detección de movimiento, clips de 90 s / 180 fotogramas con localización de un fotograma concreto. No se probaron clips de más de 180 fotogramas.
- Múltiples imágenes en un mismo prompt (la model card muestra conteo correcto en tres imágenes simultáneas).
- Tool calling / function calling: genera `<tool_call>` bien formado con argumentos correctos, con y sin modo thinking, usa el resultado de la herramienta y omite herramientas cuando no son necesarias.
- Salida JSON válida a la primera, sin bloque de código.
- Conversación multi-turno con imagen: mantiene la referencia a la imagen varios turnos después.
- Contexto largo: localización de un número oculto a 32K y a 128K tokens.
- Multilingüe: respuestas correctas en español, japonés y chino según la model card.
- Sin torre de audio: el modelo no procesa audio.

## Casos de uso

- OCR y extracción estructurada de documentos en local: el modelo lee campos de facturas y devuelve JSON válido a la primera, lo que permite montar un pipeline de extracción de datos sin enviar documentos a la nube.
- Análisis de gráficos e informes: lectura exacta de valores de barras, máximo, mínimo y suma, útil para resumir dashboards o informes financieros en formato imagen.
- Asistente de agente local en Apple Silicon: con tool calling funcional y modo thinking, puede integrarse en un servidor local compatible con la API de Anthropic (el autor lo incluye en su proyecto Claude Code Local) para ejecutar tareas de agente multi-paso en el dispositivo.
- Inspección de vídeo de vigilancia o de procesos: detección de movimiento y localización de fotogramas concretos en clips de hasta 180 fotogramas, aplicable a revisión de grabaciones cortas.
- Atención al cliente multimodal multi-turno: la ventana de 128K y la capacidad de recordar la imagen varios turnos después permiten conversaciones largas con soporte de capturas o fotos del usuario.
- Generación de código y automatización de CI/CD: la salida JSON limpia y el tool calling permiten integrarlo en pipelines que necesitan invocar herramientas o generar configuraciones estructuradas.
- Preguntas y respuestas sobre contexto largo: con 128K de contexto y una caché de solo ~1 GB, es adecuado para resumir o consultar documentos extensos en local.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

La model card sí reporta métricas de fidelidad de la conversión frente a la referencia fp32 de NVIDIA y mediciones de velocidad en un M5 Max de 128 GB:

| Metrica | Valor |
|---|---|
| Coseno torre RADIO vs fp32 | 0,99998 |
| Coseno proyector vs fp32 | 0,99995 |
| Coseno mínimo en 88 capas del LM | ≥ 0,9993 |
| Coseno logits finales | 0,999997 (KL 0,00075) |
| Coseno embeddings de vídeo vs fp32 | 0,99981 |
| Velocidad de generación | 37–41 tokens/s |
| Procesamiento de prompt con imágenes | 550–950 tokens/s |
| Procesamiento de prompt a 128K | ~755 tokens/s |
| Memoria cargada | 81 GB (pico ~89 GB con 90 s de vídeo, ~91 GB a 128K) |

## Requisitos de hardware

- Memoria: ~81 GB cargado; pico de ~89 GB con 90 segundos de vídeo y ~91 GB con contexto de 128K. El autor indica que requiere un Mac de 128 GB de memoria unificada.
- GPU: exclusivamente Apple Silicon (formato MLX). No aplica a GPU NVIDIA o AMD en esta build.
- Cabe en consumer GPU: no en el sentido habitual; requiere un Mac con 128 GB de memoria unificada (el autor midió en un M5 Max).
- Despliegue: `mlx-vlm` 0.7.8 o superior con el port `nemotron_h_omni` instalado mediante `python Bolt-8bit/mlx_vlm_port/install_port.py`; no hay soporte nativo todavía en `mlx-vlm` estándar. No se mencionan vLLM, llama.cpp, Ollama ni TGI para esta conversión.
- Latencia y throughput: 37–41 tokens/s de generación; 550–950 tokens/s de prefill con imágenes; ~755 tokens/s de prefill a 128K.
- Caché KV: ~1 GB a 128K, gracias a que solo 8 de las 88 capas son de atención.

## Comparativa con modelos similares

No se dispone en la información proporcionada de datos de modelos comparables de la misma categoría (multimodal híbrido MoE de ~74B con activos ~9B). La comparación más directa disponible es con el propio modelo base:

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| divinetribe/NVIDIA-Nemotron-3.5-Bolt-74B-A9B-MLX-8bit | 74B / 9B activos (según nombre) | 128K | MLX safetensors 8-bit, ~81 GB | OpenMDW 1.1 | Hugging Face (1.657 descargas) |
| nvidia/NVIDIA-Nemotron-3.5-Bolt-74B-A9B-BF16 | 74B / 9B activos (según nombre) | No disponible | BF16 (tamaño no disponible) | OpenMDW 1.1 | Hugging Face (modelo base) |

## Limitaciones y advertencias

- Requiere un Mac con 128 GB de memoria unificada; no es desplegable en GPUs de consumo convencionales ni en Macs de 64 GB o menos.
- La build depende de un port no oficial (`nemotron_h_omni`) para `mlx-vlm`; hasta que la librería lo soporte de forma nativa, hay que ejecutar `install_port.py` y mantener la compatibilidad con la versión de `mlx-vlm` (probado con 0.7.8).
- No tiene torre de audio: no procesa audio.
- Un mismo prompt admite imágenes o vídeo, pero no ambos a la vez, igual que la referencia de NVIDIA.
- Los clips de vídeo de más de 180 fotogramas no se han probado.
- Riesgo de alucinación y sesgos: la model card remite a la del modelo base de NVIDIA para las notas de sesgo y seguridad; no se detallan en la información disponible.
- Idiomas: no hay una lista oficial de idiomas soportados; solo se reportan pruebas puntuales en español, japonés y chino.
- Licencia OpenMDW 1.1: es necesario revisar sus términos antes de uso comercial; la conversión se redistribuye bajo las mismas condiciones que el modelo base.
- El recuento de parámetros (74B totales / 9B activos) procede del nombre del modelo y no está verificado en la información proporcionada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/divinetribe/NVIDIA-Nemotron-3.5-Bolt-74B-A9B-MLX-8bit
- Modelo base: https://huggingface.co/nvidia/NVIDIA-Nemotron-3.5-Bolt-74B-A9B-BF16
- Licencia OpenMDW 1.1: https://openmdw.ai/license/1-1/
- Repositorio del autor (Claude Code Local): https://github.com/nicedreamzapp/claude-code-local
- Perfil del autor en GitHub: https://github.com/nicedreamzapp
- Perfil del autor en Hugging Face: https://huggingface.co/divinetribe
- Leaderboard de agentes locales Agent-12: https://nicedreamzapp.github.io/agent12/
