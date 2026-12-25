# mobiusNT/bs-roformer-viperx-ep317-mlx-fp32

## Resumen

`mobiusNT/bs-roformer-viperx-ep317-mlx-fp32` es una conversión sin pérdida a `float32` en formato MLX `.safetensors` del checkpoint `model_bs_roformer_ep_317_sdr_12.9755.ckpt`, un modelo de separación de fuentes musicales (concretamente voz frente a instrumental) entrenado por el usuario viperx. El modelo original alcanza un SDR de 12,9755 en la tarea de separación de voz e instrumental, según indica la propia model card.

La relevancia de esta ficha radica en que permite ejecutar el modelo en Macs con Apple Silicon mediante la librería `mlx-audio-separator`, sin necesidad de cuantización ni conversión a FP16, lo que preserva la precisión numérica del checkpoint original. El repositorio ocupa 0,6 GB y no incluye información sobre idiomas ni sobre una licencia explícita para los pesos subyacentes.

Se trata de un modelo de audio, no de un modelo de lenguaje: no genera texto ni código, sino que separa pistas de audio. Su pipeline declarado es `audio-to-audio`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BS-RoFormer (Band-Split RoFormer), segun los tags y el nombre del checkpoint |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo de audio, no de texto) |
| Tipos de cuantizacion | float32 sin cuantizar (conversion lossless); no se documentan otras variantes |
| Idiomas soportados | no disponible (modelo de audio, no de texto) |
| Licencia | other / unspecified-upstream (sin licencia explicita para los pesos originales) |
| Formato de pesos | safetensors (MLX), float32 |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura BS-RoFormer (Band-Split RoFormer), una familia de redes transformer con atención rotatoria aplicada a representaciones de audio divididas en bandas de frecuencia, diseñada específicamente para separación de fuentes musicales. El checkpoint original fue entrenado por viperx y distribuido a través de `TRvlvr/model_repo` (`all_public_uvr_models`), con configuración procedente de `ZFTurbo/Music-Source-Separation-Training` (licencia MIT).

La conversión a MLX se realizó de forma lossless con el comando `mlx-audio-separator -m model_bs_roformer_ep_317_sdr_12.9755.ckpt --save_converted_safetensors --preconvert_only`, sin cuantización ni reducción a FP16. No se documentan en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si hubo etapas de RLHF o DPO (poco habituales en modelos de separación de audio).

## Capacidades

- Separación de fuentes musicales: separa voz e instrumental a partir de una mezcla de audio.
- Procesamiento de audio a audio (`audio-to-audio`) en formato FLAC, WAV u otros formatos soportados por `mlx-audio-separator`.
- Ejecución nativa en Apple Silicon mediante MLX.
- Preservación de precisión float32 (sin cuantización ni downcasting a FP16).
- No soporta generación de texto, código, matemáticas, visión ni tool calling.
- No dispone de modo de razonamiento ni etiquetas think.
- Capacidades multilingües: no aplica (modelo de audio).

## Casos de uso

- Karaoke y pistas de acompañamiento: extraer la pista vocal de una canción para generar versiones instrumentales o viceversa, aprovechando el SDR de 12,9755 reportado en la tarea de voz/instrumental.
- Producción musical y remezclas: aislar la voz para aplicar procesado, efectos o recompresión sin contaminar el resto de la mezcla.
- Limpieza de grabaciones: separar voz de fondo instrumental en grabaciones de ensayo o directos para su posterior edición.
- Creación de datasets de audio: generar pares voz/instrumental etiquetados para entrenar otros modelos de separación o de reconocimiento musical.
- Flujos de trabajo en Mac: ejecutar la separación localmente en un Mac con Apple Silicon sin depender de servicios en la nube ni de GPUs NVIDIA.
- Investigación en separación de fuentes: reproducir resultados del checkpoint original en un entorno MLX con precisión float32, útil para comparativas y validación.

## Benchmarks y rendimiento

| Metrica | Valor | Notas |
|---|---|---|
| SDR (voz/instrumental) | 12,9755 | Reportado en la model card para el checkpoint original `model_bs_roformer_ep_317_sdr_12.9755.ckpt` |

No se han publicado en la información disponible resultados adicionales de benchmarks (por ejemplo, SDR por pista, SI-SNR u otras métricas) ni comparativas numéricas con otros modelos.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; el repositorio ocupa 0,6 GB en float32, por lo que el uso de memoria en inferencia será del orden de ese tamaño más los buffers de procesado de audio.
- GPU recomendadas: Apple Silicon (M1, M2, M3, M4 y variantes Pro/Max/Ultra), al ser un modelo MLX. No está pensado para GPUs NVIDIA.
- Cabe en hardware de consumo: sí, en cualquier Mac con Apple Silicon; el tamaño del repositorio (0,6 GB) es reducido.
- Opciones de despliegue: `mlx-audio-separator` (librería oficial indicada en la model card). No se documentan soportes para vLLM, llama.cpp, Ollama ni TGI, al no ser un modelo de lenguaje.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| bs-roformer-viperx-ep317-mlx-fp32 | no disponible | no aplica | SDR 12,9755 (voz/instrumental) | other / unspecified-upstream | Hugging Face, MLX |
| Checkpoint original `model_bs_roformer_ep_317_sdr_12.9755.ckpt` | no disponible | no aplica | SDR 12,9755 | sin licencia explicita | `TRvlvr/model_repo` |
| Otros modelos BS-RoFormer de UVR | no disponible | no aplica | no disponible | no disponible | no disponible |

No se dispone de datos suficientes en la información proporcionada para establecer una comparativa cuantitativa con alternativas concretas.

## Limitaciones y advertencias

- La licencia de los pesos originales no está especificada (`unspecified-upstream`); este repositorio no concede derechos adicionales, por lo que el uso comercial debe evaluarse con cautela.
- No se documentan sesgos conocidos, pero al ser un modelo de separación de audio entrenado con datasets musicales, su rendimiento puede degradarse en géneros, idiomas o instrumentaciones poco representados.
- Riesgo de artefactos o alucinaciones auditivas (separación imperfecta, sangrado entre pistas) inherente a los modelos de separación de fuentes.
- Restricción de plataforma: el formato MLX está orientado a Apple Silicon; no es directamente ejecutable en GPUs NVIDIA ni en CPU convencional sin conversión.
- No se documenta el número de parámetros ni los detalles del dataset de entrenamiento, lo que dificulta evaluar su idoneidad para casos concretos.
- El pipeline es exclusivamente de audio; no debe utilizarse para tareas de texto, código o visión.

## Enlaces

- Hugging Face: https://huggingface.co/mobiusNT/bs-roformer-viperx-ep317-mlx-fp32
- Repositorio `mlx-audio-separator`: https://github.com/ssmall256/mlx-audio-separator
- Repositorio de configuración `Music-Source-Separation-Training` (MIT): https://github.com/ZFTurbo/Music-Source-Separation-Training
- Repositorio de checkpoints `TRvlvr/model_repo` (`all_public_uvr_models`): no disponible como URL directa en la información proporcionada
