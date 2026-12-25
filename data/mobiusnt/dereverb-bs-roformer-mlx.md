# mobiusNT/dereverb-bs-roformer-mlx

## Resumen

dereverb-bs-roformer-mlx es una conversión sin pérdida al formato MLX (`.safetensors`) del modelo `anvuew/dereverb_bs_roformer`, un separador de fuentes de audio basado en BS-RoFormer especializado en eliminar la reverberación de la pista vocal. Lo publica el usuario mobiusNT y está pensado para ejecutarse en Macs con Apple Silicon a través de la librería `mlx-audio-separator`, sin necesidad de PyTorch en tiempo de ejecución.

El modelo resuelve un problema concreto de la separación musical: las pistas vocales extraídas de mezclas suelen arrastrar reverberación y cola ambiental, lo que degrada el resultado en aplicaciones de karaoke, remezcla o restauración. El checkpoint upstream reporta un SDR de 22.5050 en la tarea de de-reverb vocal, según el nombre del fichero de pesos (`dereverb_bs_roformer_anvuew_sdr_22.5050.ckpt`).

Es relevante ahora porque permite ejecutar separación de audio de calidad en hardware de consumo Apple (chips M-series) mediante el framework MLX, con una conversión que no aplica cuantización ni reducción de precisión. El repositorio ocupa 0,2 GB y la licencia es GPL-3.0, heredada del modelo original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BS-RoFormer (Band-Split RoFormer), modelo de separación de fuentes de audio |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo de audio, no de texto) |
| Tipos de cuantizacion | no aplica; conversión sin pérdida a `.safetensors` MLX, sin cuantización ni downcasting |
| Idiomas soportados | no disponible (modelo de audio, independiente del idioma) |
| Licencia | GPL-3.0 |
| Formato de pesos | safetensors (formato MLX) |
| Tamano del repositorio | 0,2 GB |
| Tarea (pipeline) | audio-to-audio |
| Modelo base | anvuew/dereverb_bs_roformer |
| Libreria | mlx-audio-separator |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura BS-RoFormer (Band-Split RoFormer), un transformer con atención rotatoria aplicado a representaciones de audio divididas en bandas de frecuencia. Está especializado en una única tarea: la eliminación de reverberación (de-reverb) de la voz, separando la señal vocal seca de su componente reverberante. El nombre del checkpoint upstream indica un SDR de 22.5050 en la tarea.

No se dispone de información sobre el número de parámetros, el volumen de datos de entrenamiento, la composición del dataset ni si se aplicaron técnicas de ajuste como RLHF o DPO (no aplicables en un modelo de separación de audio). La conversión a MLX se generó de forma sin pérdida con el comando `mlx-audio-separator --save_converted_safetensors --preconvert_only`, sin cuantización ni reducción de precisión, de modo que los pesos conservan la precisión del checkpoint original.

## Capacidades

- Eliminación de reverberación de la pista vocal (vocal de-reverb) en pistas de música.
- Separación de fuentes de audio orientada a la extracción de voz seca.
- Aplicaciones de karaoke: obtención de voces limpias para pistas instrumentales o vocales.
- Procesamiento audio-to-audio en local sobre Apple Silicon mediante MLX.
- Ejecución sin PyTorch en tiempo de ejecución (solo `mlx-audio-separator`).
- No es un modelo de texto: no soporta generación de lenguaje, tool calling, agentes, razonamiento multilingüe ni visión.
- No se documentan modos especiales como thinking mode, visión o audio generativo.

## Casos de uso

- Karaoke y pistas vocales limpias: el modelo elimina la reverberación de la voz extraída de una mezcla, produciendo una pista vocal seca adecuada para karaoke o para mezclar con una base instrumental.
- Restauración de grabaciones: limpieza de voces reverberantes en directos o grabaciones con sala, mejorando la inteligibilidad antes de un proceso de masterización.
- Producción musical y remezcla: obtención de stems vocales más limpios para reutilizarlos en nuevas mezclas sin arrastrar la cola de reverberación original.
- Preprocesado para transcripción: reducir la reverberación antes de pasar la voz a un sistema ASR mejora la precisión de la transcripción en entornos con eco.
- Procesado por lotes en Mac: integración en scripts de Python que recorren una carpeta de ficheros FLAC/WAV y aplican el separador de forma local en un Mac con Apple Silicon.
- Flujos de audio-to-audio en investigación: evaluación y experimentación con modelos BS-RoFormer en MLX sin depender de CUDA ni de PyTorch.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks detallados en la información disponible. El único dato de rendimiento es el SDR de 22.5050 que figura en el nombre del checkpoint upstream (`dereverb_bs_roformer_anvuew_sdr_22.5050.ckpt`), correspondiente a la tarea de de-reverb vocal. No se proporcionan métricas comparativas adicionales (SDR por fuente, SI-SNR, etc.).

## Requisitos de hardware

- VRAM/memoria unificada estimada: el repositorio ocupa 0,2 GB, por lo que el modelo cabe holgadamente en la memoria unificada de cualquier Mac con Apple Silicon; no se dispone de cifra exacta de memoria en inferencia.
- GPU recomendadas: chips Apple Silicon (M1, M2, M3, M4 y variantes Pro/Max/Ultra) mediante MLX. No está pensado para GPU NVIDIA/AMD.
- Cabe en hardware de consumo: sí, en Macs con Apple Silicon; no se documenta soporte para GPUs de consumo NVIDIA.
- Opciones de despliegue: `mlx-audio-separator` (librería Python) sobre macOS con Apple Silicon; la carga se realiza apuntando directamente al directorio del modelo descargado, ya que el checkpoint no está en el catálogo `models.json` por defecto.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Tarea | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| dereverb-bs-roformer-mlx (este) | De-reverb vocal (BS-RoFormer) | no disponible | no aplica | GPL-3.0 | Hugging Face, formato MLX |
| anvuew/dereverb_bs_roformer (upstream) | De-reverb vocal (BS-RoFormer) | no disponible | no aplica | GPL-3.0 | Hugging Face, checkpoint original |
| Modelos BS-RoFormer de separación de fuentes (p. ej. vocal/instrumental) | Separación de stems | no disponible | no aplica | variable | Hugging Face / audio-separator |

La diferencia principal frente al modelo upstream es el formato y el runtime: este checkpoint está convertido a MLX para ejecutarse en Apple Silicon sin PyTorch, mientras que el original está orientado a entornos con PyTorch. No se dispone de datos comparativos de rendimiento entre ambos.

## Limitaciones y advertencias

- Licencia GPL-3.0: impone obligaciones de copyleft; el uso comercial puede requerir cumplir con las condiciones de la GPL (distribución del código fuente derivado). Verificar antes de integrarlo en productos propietarios.
- Especialización estrecha: solo realiza de-reverb vocal; no es un separador general de stems ni un modelo de texto.
- Dependencia de plataforma: requiere Apple Silicon y MLX; no funciona en GPU NVIDIA/AMD ni en CPU de forma documentada.
- Carga manual: el checkpoint no está en el catálogo `models.json` de `audio-separator`, por lo que hay que cargarlo apuntando al directorio descargado (el ejemplo de la model card usa un parche sobre `download_model_files`).
- Riesgo de artefactos: como todo modelo de separación de audio, puede introducir artefactos o pérdida de calidad en voces muy reverberantes o con ruido de fondo.
- Sin datos de sesgo ni de evaluación multilingüe: no aplica al ser un modelo de audio, pero no hay métricas publicadas más allá del SDR del nombre del checkpoint.
- Fecha de creación del repositorio: 2026-12-25, con 0 descargas y 0 likes en el momento de la consulta; es un modelo reciente y poco validado por la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/mobiusNT/dereverb-bs-roformer-mlx
- Modelo base upstream: https://huggingface.co/anvuew/dereverb_bs_roformer
- Librería mlx-audio-separator: https://github.com/ssmall256/mlx-audio-separator
