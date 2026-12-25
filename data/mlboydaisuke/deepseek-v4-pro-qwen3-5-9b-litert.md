# mlboydaisuke/DeepSeek-V4-Pro-Qwen3.5-9B-LiteRT

## Resumen

DeepSeek-V4-Pro-Qwen3.5-9B-LiteRT es una conversión a formato LiteRT-LM del checkpoint Jackrong/DeepSeek-V4-Pro-Qwen3.5-9B, publicada por el usuario mlboydaisuke. El objetivo del repositorio es disponer de los pesos en un formato ejecutable directamente en dispositivos con LiteRT-LM (antiguamente TensorFlow Lite), tanto en GPU como en CPU, sin necesidad de servidores de inferencia convencionales. Se trata de una cuantización int8 del modelo base, distribuida en dos variantes de paquete (`.litertlm`) compatibles con LiteRT-LM 0.20.0 y 0.19.x respectivamente.

El modelo base tiene 9B parámetros y una arquitectura híbrida gated DeltaNet según las etiquetas del autor, pero la información disponible no detalla la composición exacta de capas, el número de tokens de entrenamiento ni los datos del dataset. Esta conversión conserva únicamente la parte textual del checkpoint original: no admite entrada de imagen. El modelo razona antes de responder por defecto (etiquetas think) y los ficheros fijan una ventana de contexto de 4.096 tokens.

Es relevante para desarrolladores que quieran ejecutar un modelo de clase 9B en local sobre hardware consumer (Mac con GPU/CPU, móviles Android de gama alta con 16 GB de RAM) y comprobar el rendimiento real de LiteRT-LM como runtime de inferencia en el dispositivo. La licencia Apache 2.0 facilita el uso comercial y la redistribución.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Híbrida gated DeltaNet (según etiquetas del autor; sin detalle de composición de capas) |
| Parametros totales | 9B (según nombre del modelo; no se publica desglose) |
| Parametros activos | no disponible |
| Longitud de contexto | 4.096 tokens (fijada en los ficheros de conversión) |
| Tipos de cuantizacion | int8 (pesos mayoritariamente int8) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | LiteRT-LM (`.litertlm`) |

Detalles adicionales del empaquetado:

| Fichero | Tamano | Runtime compatible |
|---|---:|---|
| `DeepSeek-V4-Pro-Qwen3.5-9B_int8_gpu_composite_v0200.litertlm` | 9,17 GB (9.169.043.456 bytes) | LiteRT-LM 0.20.0 |
| `DeepSeek-V4-Pro-Qwen3.5-9B_int8_gpu_composite_v0190.litertlm` | 9,17 GB (9.168.846.848 bytes) | LiteRT-LM 0.19.x |

## Arquitectura y entrenamiento

La model card solo indica que el modelo base emplea una arquitectura híbrida con componentes gated DeltaNet y la etiqueta qwen3_5, lo que sugiere una combinación de capas de atención (estilo Qwen) y capas recursivas/lineales (DeltaNet con compuertas). No se aportan detalles sobre profundidad, número de cabezas, ratio de capas híbridas ni tamaño del vocabulario. Tampoco se documentan el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF, DPO u otras etapas de alineación.

La conversión realizada por el autor es una cuantización a int8 del checkpoint original, empaquetada en LiteRT-LM con kernels compuestos para GPU. El modelo conserva el modo de razonamiento explícito por defecto: en la CLI de LiteRT-LM, la traza intermedia aparece entre marcadores `[thought]` y `[/thought]`, seguida de la respuesta final. El contexto operativo se limita a 4.096 tokens en los ficheros distribuidos.

## Capacidades

- Generación de texto en modo chat con razonamiento previo (etiquetas think activadas por defecto).
- Razonamiento de varios pasos y respuesta estructurada tras la traza intermedia.
- Generación de código y matemáticas (heredadas del modelo base; sin validación específica en la información disponible).
- Multilingüismo: no disponible (no se publica lista de idiomas).
- Vision: descartada explícitamente, ya que los ficheros LiteRT-LM solo contienen la parte textual del checkpoint.
- Ejecución en dispositivo (on-device/edge) con LiteRT-LM, en backend GPU y CPU.
- Tool calling / function calling: no se documenta en la información disponible.
- Soporte de agentes: no documentado.

## Casos de uso

- **Asistente de razonamiento local en Mac con Apple Silicon**: ejecutar el fichero `_v0190` sobre GPU de un Mac M4 Max con LiteRT-LM 0.19.2 ofrece 50,48 tok/s de decodificación; permite prototipar aplicaciones de chat y razonamiento sin depender de APIs externas.
- **Aplicaciones Android on-device**: el fichero `_v0190` se ha ejecutado con éxito en Pixel 9 Pro (Tensor G4, 16 GB) con LiteRT-LM v0.19.0 compilado para Android, lo que permite integrar resúmenes, Q&A y asistencia contextual sin enviar datos a la nube.
- **Privacidad en procesamiento de texto sensible**: al correr íntegramente en dispositivo, permite procesar notas médicas, documentos legales o correos dentro del perímetro del usuario, sin tráfico de red.
- **Prototipado de pipelines de razonamiento offline**: útil para validar prompts y trazas de razonamiento en un entorno controlado antes de llevarlos a producción; la CLI muestra la traza entre marcadores `[thought]`/`[/thought]` y la respuesta final.
- **Evaluación de runtimes LiteRT-LM**: comparar rendimiento entre versiones (0.20.0 frente a 0.19.x), backends (GPU frente a CPU) y dispositivos (Mac frente a Pixel), con cifras de throughput conocidas como referencia.
- **Investigación de arquitecturas híbridas DeltaNet**: usar el modelo como caja negra accesible para experimentar con prompts de razonamiento sobre una arquitectura gated DeltaNet en formato int8.
- **Generación de texto en entornos sin GPU dedicada**: la CLI soporta backend CPU; útil para equipos sin acelerador gráfico en tareas de baja concurrencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. Los únicos datos cuantitativos aportados son de rendimiento de decodificación:

| Escenario | Resultado | Fuente |
|---|---|---|
| Mac con Apple M4 Max (GPU), LiteRT-LM 0.19.2, fichero `_v0190` | 50,48 tok/s | Model card |
| Pixel 9 Pro (Tensor G4, 16 GB), GPU, LiteRT-LM v0.19.0 (Android) | Ejecución exitosa con prompts cortos; throughput no numérico disponible | Model card |

## Requisitos de hardware

- **VRAM/RAM estimada para inferencia**: aproximadamente 9,17 GB de pesos int8 por fichero. En GPU de móvil, los cachés generados por LiteRT-LM añaden almacenamiento significativo: en Pixel 9 Pro, el `_v0190` produjo un caché de pesos de 8.961.875.984 bytes y un caché de programa de 36.761.816 bytes, prácticamente duplicando el espacio del fichero.
- **GPU de escritorio recomendadas**: Apple M4 Max (referencia reportada). No se han publicado mediciones en A100, H100 ni RTX 4090.
- **¿Cabe en GPU consumer?**: en portátiles/escritorios con Apple Silicon de suficiente memoria sí (medido en M4 Max). En móviles, el autor indica que no se espera que quepa en la GPU de un teléfono de 8 GB. En Pixel 11 Pro (16 GB), la ejecución en GPU del `_v0190` se detuvo al bajar la memoria disponible por debajo del umbral de parada del runtime.
- **Opciones de despliegue**: LiteRT-LM (CLI vía `uvx --from litert-lm==...` para escritorio, o binario `litert_lm_main` compilado para Android). No se documentan despliegues en vLLM, llama.cpp, Ollama ni TGI.
- **Latencia y throughput**: 50,48 tok/s de decodificación en M4 Max GPU con LiteRT-LM 0.19.2. En Android, solo se reporta que ejecutó prompts cortos.
- **Caches**: en la CLI CPU con copia local, LiteRT-LM escribió un caché XNNPACK de 7.974.599.104 bytes junto al fichero. En GPU con `--cache no`, no se escribió nada junto al fichero.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| DeepSeek-V4-Pro-Qwen3.5-9B-LiteRT | 9B | 4.096 tokens | LiteRT-LM int8 | Apache 2.0 | Conversión on-device con mediciones en M4 Max y Pixel 9 Pro |
| Jackrong/DeepSeek-V4-Pro-Qwen3.5-9B (modelo base) | 9B | no disponible | Safetensors (según repositorio base) | Apache 2.0 | Incluye partes no textuales (causa por la que la conversión no acepta imágenes) |
| Otros modelos LiteRT-LM de tamaño similar | no disponible | no disponible | LiteRT-LM | no disponible | Sin lista de comparables en la información proporcionada |

No se dispone de más modelos comparables documentados en la información recibida.

## Limitaciones y advertencias

- **Sin capacidad de visión**: los ficheros solo contienen la parte textual del checkpoint; cualquier entrada de imagen queda fuera de alcance.
- **Contexto reducido**: 4.096 tokens, muy por debajo de lo habitual en modelos de 9B actuales; limita conversaciones largas, RAG y documentos extensos.
- **Compatibilidad estricta versión-fichero**: usar `_v0200` con LiteRT-LM 0.19.x produce salida incoherente en GPU (caracteres sin sentido, código de salida 0). Usar `_v0190` con LiteRT-LM 0.20.0 en GPU provoca error y salida con código 0 (véase LiteRT #11565, que exige estado channels-last en GPU frente al state channels-first del fichero antiguo).
- **Memoria en dispositivos**: en Pixel 9 Pro fue necesario cerrar aplicaciones en segundo plano durante ejecuciones en GPU; en Pixel 11 Pro la ejecución en GPU se detuvo por falta de memoria. No se recomienda para phone GPU de 8 GB.
- **Caches opcionales muy pesados**: en Android, los cachés de pesos y programa pueden disparar el almacenamiento a casi el doble del tamaño del fichero.
- **No verificado en iPhone ni ejecutado en CPU en móviles**.
- **No se ha probado en Galaxy S26 (Snapdragon SM8850)**: otro fichero int8 de clase 8B provocó reinicio del teléfono durante el warm-up de GPU, por lo que no se han lanzado ficheros de este tamaño en ese dispositivo.
- **Sesgos y alucinaciones**: no hay información publicada sobre sesgos ni tasas de alucinación; el modelo razona antes de actuar, lo que puede producir contaminaciones si la traza no se filtra en producción.
- **Idiomas**: lista no disponible; no se garantiza soporte multilingüe fuera del inglés/idiomas habituales del modelo base.
- **Licencia**: Apache 2.0 permite uso comercial con atribución; el modelo base sí incluye partes no textuales que esta conversión no cubre.
- **Rendimiento no verificado en PC con GPU**: no se han publicado mediciones fuera de Apple Silicon y Android.

## Enlaces

- Hugging Face: https://huggingface.co/mlboydaisuke/DeepSeek-V4-Pro-Qwen3.5-9B-LiteRT
- Repositorio base: https://huggingface.co/Jackrong/DeepSeek-V4-Pro-Qwen3.5-9B
- Checks: https://huggingface.co/mlboydaisuke/DeepSeek-V4-Pro-Qwen3.5-9B-LiteRT/blob/main/checks.md
- LiteRT-LM (GitHub): https://github.com/google-ai-edge/LiteRT-LM
- Commit Android: https://github.com/google-ai-edge/LiteRT-LM/commit/771b06e1a2c7f70a399a718599109facf37e38fd
- Issue LiteRT #11565: https://github.com/google-ai-edge/LiteRT/pull/11565
- uv: https://github.com/astral-sh/uv
