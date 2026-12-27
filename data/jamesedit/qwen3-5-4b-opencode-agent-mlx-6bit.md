# jamesedit/qwen3.5-4b-opencode-agent-MLX-6bit

## Resumen

Qwen3.5-4B OpenCode Agent MLX 6-bit es una conversión cuantizada en formato MLX del modelo afinado `jamesedit/qwen3.5-4b-opencode-agent` (variante Round 8, `r8-soup50`), desarrollado por el usuario jamesedit sobre la base Qwen3.5-4B. Está empaquetado con la librería `mlx-vlm` en 6 bits (grupo 64, cuantización affine, 7,200 bits por peso, unos 3,80 GiB) para ejecutarse en Macs con Apple Silicon (M1/M2/M3/M4), conservando las capacidades de visión y texto.

El modelo está especializado en tareas de agente de programación: soporte de tool calling para el entorno OpenCode, generación de componentes Remotion en TSX y razonamiento multi-paso. El ajuste se realizó con corrección de errores on-policy y LoRA+ destilando desde un modelo profesor de 30B (`meta-models/Muse-Glimmer-1.5-30B`). La model card reporta una mejora sustancial frente al Qwen3.5-4B base en las pruebas internas Hard-12 OpenCode (12/12 con un 43 % menos de tiempo) y en generación de TSX de Remotion (0,867 frente a 0,667 del base).

Su relevancia inmediata es práctica: permite ejecutar un agente de código multimodal y bilingüe (inglés y tailandés) en portátiles Apple Silicon con 16 GB o más de memoria unificada, con una precisión cercana a bf16 en salida estructurada JSON y TSX. La licencia Apache 2.0 facilita su uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text) de la familia Qwen3.5; incluye torre de visión y 15 tensores MTP en los pesos fuente |
| Parametros totales | No disponible de forma verificada (el identificador indica 4B; el recuento de parametros del repo no esta verificado) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | MLX 6-bit affine, `group_size=64`, 7,200 bpw (249 capas cuantizadas, 1.221 tensores); existen variantes GGUF (Q4_K_M, Q6_K, UD-IQ4_XS) y MLX 4-bit en repositorios hermanos |
| Idiomas soportados | Ingles y tailandes (en, th) |
| Licencia | Apache 2.0 |
| Formato de pesos | MLX safetensors (biblioteca `mlx`, pipeline `mlx-vlm`); tamanio del repo 4,1 GB |

## Arquitectura y entrenamiento

El modelo parte de Qwen3.5-4B, un transformer multimodal con capacidad de visión y texto, e incorpora en los pesos fuente 15 tensores MTP (multi-token prediction) que no se detallan en la información disponible. La conversión a MLX 6-bit aplica cuantización affine con `group_size=64` sobre 249 capas, manteniendo intactas las ramas de visión y texto, y conserva el modo de razonamiento nativo de Qwen3.5 con etiquetas think activables o desactivables.

El ajuste corresponde a la ronda 8 (`r8-soup50`) del proyecto OpenCode Agent: combinación de destilación desde `meta-models/Muse-Glimmer-1.5-30B`, corrección de errores on-policy y LoRA+, con un proceso de "soup" (promediado de pesos) que seleccionó el checkpoint final. No se especifican el volumen de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO. La model card incluye una figura de curvas de `val_loss` y barrido de soup, pero sin valores numéricos en el texto.

## Capacidades

- Generación de texto y razonamiento en modo thinking activable mediante etiquetas think (ajustes recomendados: `temperature=0.6`, `top_p=0.95`).
- Capacidad multimodal de visión: entrada de imagen y texto (pipeline `image-text-to-text`), útil para analizar capturas de pantalla.
- Tool calling y function calling para entornos de agente, orientado específicamente a OpenCode.
- Generación de código, en particular componentes Remotion en TSX y tareas de depuración multi-paso sobre ficheros.
- Modo sin razonamiento (`enable_thinking=False`) para ejecución rápida en tareas diarias de código.
- Bilinguismo inglés y tailandés.
- Conversación multi-turno.

## Casos de uso

- Agente de programación en local sobre Mac: ejecutar OpenCode en un portátil Apple Silicon usando `mlx-vlm`, con tool calling nativo y salida JSON fiable gracias a la cuantización de 6 bits.
- Generación de vídeo programático con Remotion: producir y depurar componentes TSX a partir de descripciones; la model card reporta 0,867 en la métrica de TSX con 43,8 s de tiempo medio.
- Depuración multi-paso de repositorios: activar el modo thinking para razonar sobre errores en ficheros TSX extensos y tareas de git encadenadas.
- Análisis de capturas de pantalla en flujos de desarrollo: pasar una imagen de error o de interfaz al modelo para obtener explicaciones y parches de código, aprovechando la torre de visión.
- Automatización de tareas de git: el benchmark Hard-12 evalúa tareas de OpenCode con comandos de git; el modelo resuelve 12/12 con 171 s de tiempo total.
- Atención a desarrolladores tailandeses: asistencia de código bilingüe inglés-tailandés sin necesidad de modelos separados.
- Prototipado rápido en local sin conexión: despliegue en LM Studio para Mac o mediante `mlx_vlm.generate` en scripts de línea de comandos.

## Benchmarks y rendimiento

Datos reportados por el autor en la model card (referencia Q4_K_M; los resultados corresponden a la variante Round 8 frente a modelos de la misma familia):

| Modelo | Hard-12 OpenCode | Tiempo Hard-12 | Remotion TSX (greedy) | Bucles greedy | Remotion TSX (Preset B) |
|---|---:|---:|---:|---:|---:|
| Stock Qwen3.5-4B | 11/12 | 298,3 s | 0,667 (248,9 s) | truncado | 0,733 (214,1 s) |
| Round 7 (`r7-soup35`) | 12/12 | 176,4 s | 0,667 (82,4 s) | 1/5 | 0,867 (58,4 s) |
| **Round 8 (`r8-soup50`, este modelo)** | **12/12 (100 %)** | **171,0 s (-43 %)** | **0,867 (43,8 s, 5,7x)** | **0/5** | **0,867 (46,0 s)** |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- Almacenamiento: repo de 4,1 GB; pesos MLX 6-bit de aproximadamente 3,80 GiB (4,09 GB según la model card).
- Memoria unificada recomendada: 16 GB o más en Apple Silicon; la variante MLX 4-bit (2,83 GiB) está pensada para equipos de 8 GB.
- GPU compatibles: Apple Silicon M1, M2, M3 y M4 exclusivamente (formato MLX); no es ejecutable en CUDA con este repositorio.
- Para PC con GPU NVIDIA: usar la variante GGUF (`jamesedit/qwen3.5-4b-opencode-agent-GGUF`, Q4_K_M/Q6_K) con LM Studio o `llama.cpp` en 6 GB o más de VRAM, o los pesos bf16 (9,32 GB) con vLLM/SGLang.
- Opciones de despliegue: `mlx-vlm` (CLI y API Python), LM Studio para Mac, y en los repositorios hermanos `llama.cpp`/LM Studio y PocketPal AI (Android/iOS).
- Latencia: en la prueba Hard-12 el modelo completo tarda 171,0 s para 12 tareas; en Remotion TSX, 43,8 s por generación en modo greedy. No se proporcionan cifras de throughput en tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento reportado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.5-4B OpenCode Agent MLX 6-bit (este) | 4B (no verificado) | No disponible | Hard-12: 12/12; TSX: 0,867 | Apache 2.0 | Hugging Face, formato MLX |
| Qwen3.5-4B stock | 4B | No disponible | Hard-12: 11/12; TSX: 0,667 | Apache 2.0 (Qwen) | Hugging Face |
| Qwen3.5-4B OpenCode Agent MLX 4-bit | 4B (no verificado) | No disponible | No disponible | Apache 2.0 | Hugging Face, formato MLX |
| Qwen3.5-4B OpenCode Agent GGUF | 4B (no verificado) | No disponible | No disponible | Apache 2.0 | Hugging Face, formato GGUF |

## Limitaciones y advertencias

- Sesgos: no hay evaluación de sesgos publicada; el entrenamiento se orienta a código y a los idiomas inglés y tailandés, con cobertura limitada de otros idiomas.
- Riesgo de alucinación: en tareas de código existe riesgo de APIs o comandos inventados; se recomienda validar las salidas, especialmente en tool calling.
- Solo inglé​s y tailandés; el rendimiento en castellano no está documentado.
- La longitud de contexto no está disponible; no debe asumirse ventana larga sin comprobación.
- El recuento de parámetros no está verificado y no debe inferirse un tamanio exacto a partir del identificador.
- Los benchmarks reportados son internos del autor (Hard-12 y Remotion TSX) y no comparables con MMLU, HumanEval o GSM8K; las cifras corresponden a la variante Q4_K_M de referencia, no necesariamente a esta cuantización MLX 6-bit.
- Compatibilidad: los pesos MLX solo funcionan en Apple Silicon; no son desplegables en vLLM/TGI en GPU NVIDIA sin convertir o usar los repositorios alternativos.
- Licencia Apache 2.0: uso comercial permitido; no se documentan restricciones adicionales.
- El modelo tiene 0 descargas y fue creado y actualizado el 26 de diciembre de 2026, por lo que no hay validación externa de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/jamesedit/qwen3.5-4b-opencode-agent-MLX-6bit
- Pesos fuente bf16: https://huggingface.co/jamesedit/qwen3.5-4b-opencode-agent
- Variante GGUF: https://huggingface.co/jamesedit/qwen3.5-4b-opencode-agent-GGUF
- Variante MLX 4-bit: https://huggingface.co/jamesedit/qwen3.5-4b-opencode-agent-MLX-4bit
- Repositorio Remotion GGUF: https://huggingface.co/jamesedit/qwen35-4b-remotion-GGUF
