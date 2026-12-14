# moonbox-dev/stable-audio-3-medium-MLX

## Resumen

Stable Audio 3 Medium MLX es una conversión al framework MLX de Apple del modelo Stable Audio 3 Medium de Stability AI, publicada por moonbox-dev. El modelo original es un sistema de generación de audio y música a partir de descripciones textuales, basado en difusión, y esta versión lo hace ejecutable de forma nativa en Macs con Apple Silicon mediante la librería MLX. El repositorio incluye tres precisiones (8 bits, 6 bits y 4 bits) empaquetadas en carpetas independientes, cada una con sus pesos en safetensors y el código Python del modelo.

El objetivo de esta conversión es permitir la generación de música y efectos de sonido en hardware de consumo de Apple sin depender de CUDA ni de GPUs dedicadas. Solo se han convertido algunos componentes del pipeline (conditioner, decoder, DiT, text encoder y tokenizer); el resto de la canalización procede del repositorio original de Stability AI. El repositorio ocupa 6,2 GB en total y no registra descargas ni interacciones en el momento de la consulta.

La relevancia de esta ficha radica en que documenta una alternativa de despliegue local para generación de audio en Mac, con métricas de fidelidad frente al modelo PyTorch original publicadas por el autor. La licencia es la Stable Audio Community, que impone restricciones de uso que conviene revisar antes de cualquier explotación comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo de difusión para generación de audio (DiT + decoder + conditioner + text encoder), convertido a MLX |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 8 bits, 6 bits y 4 bits (esta última marcada como experimental) |
| Idiomas soportados | no disponible (los prompts son textuales; el idioma del text encoder no se detalla) |
| Licencia | stable-audio-community (license: other) |
| Formato de pesos | safetensors (MLX), con código Python asociado (mlx_model.py) y tokenizer.model |

## Arquitectura y entrenamiento

El modelo subyacente es Stable Audio 3 Medium, un sistema de difusión para audio que combina un transformer de difusión (DiT) con un decoder de audio, un conditioner y un text encoder. La conversión a MLX mantiene esta estructura y solo reimplementa los componentes necesarios en MLX; el resto del pipeline se toma del repositorio original de Stability AI. Los pesos se distribuyen por precisión, de modo que cada carpeta (8bit, 6bit, 4bit) contiene un conjunto completo y coherente de ficheros que deben mantenerse juntos.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo etapas de RLHF o DPO, ya que la model card de esta conversión no los detalla. La innovación técnica destacable de esta publicación es la cuantización a 8, 6 y 4 bits con verificación empírica frente al modelo PyTorch original: el autor reporta, para 8 bits, una diferencia en el primer paso de 0,008-0,025, coseno de latentes mayor o igual a 0,995, error log-mel de 0,26-0,82 dB, SNR de 17-30 dB y CLAP de 0,972-0,990 frente a fp16, con una coincidencia de prompt de 0,61.

## Capacidades

- Generación de audio a partir de texto (text-to-audio): música y efectos de sonido descritos mediante prompts.
- Generación de música con distintos estilos y duraciones, según las capacidades del modelo base Stable Audio 3 Medium.
- Generación de efectos de sonido y ambientes sonoros.
- Ejecución nativa en Apple Silicon mediante MLX, sin necesidad de CUDA.
- Tres niveles de precisión para ajustar calidad frente a uso de memoria.
- No se documentan capacidades de tool calling, agentes, visión ni audio de entrada en la información disponible.

## Casos de uso

- Producción musical asistida en Mac: un compositor puede generar bocetos de pistas a partir de prompts descriptivos y refinarlos después en su DAW, aprovechando la ejecución local en Apple Silicon sin depender de servicios en la nube.
- Diseño de sonido para videojuegos: generación de efectos de sonido y ambientes a medida para prototipos, usando la precisión de 8 bits para máxima fidelidad y la de 6 bits cuando se prioriza el uso de memoria.
- Creación de contenido para vídeo y podcast: obtención de camas musicales y efectos de transición generados por texto, integrables en flujos de edición locales.
- Prototipado rápido de ideas sonoras: iteración sobre variantes de un mismo prompt en un portátil con Apple Silicon, sin coste por llamada a API.
- Investigación en generación de audio: estudio comparativo de cuantizaciones (8, 6 y 4 bits) sobre el mismo modelo, con las métricas de fidelidad publicadas por el autor como referencia.
- Docencia y experimentación: uso en entornos educativos con hardware de consumo Apple para ilustrar pipelines de difusión aplicados a audio.
- Despliegue en estaciones de trabajo macOS: integración del pipeline MLX en herramientas internas de generación de audio sin infraestructura GPU dedicada.

## Benchmarks y rendimiento

La model card no incluye benchmarks estándar (MMLU, HumanEval, GSM8K u otros), pero sí métricas de fidelidad de la cuantización frente al modelo PyTorch original en fp16:

| Precision | Primer paso | Coseno de latentes | Error log-mel | SNR | CLAP vs fp16 | Coincidencia de prompt |
|---|---|---|---|---|---|---|
| 8 bits | 0,008-0,025 | >= 0,995 | 0,26-0,82 dB | 17-30 dB | 0,972-0,990 | 0,61 |
| 6 bits | 0,023-0,088 | >= 0,963 | 0,60-1,65 dB | 8-20 dB | 0,943-0,988 | 0,61 |
| 4 bits | 0,13-0,37 | 0,82-0,97 | 2,1-3,9 dB | 1-9 dB | 0,967-0,986 | 0,62 |

El autor marca la precisión de 4 bits como experimental y por debajo del umbral de calidad aceptable. No se han publicado resultados de benchmarks estándar en la información disponible.

## Requisitos de hardware

- VRAM equivalente: no aplica; el modelo está pensado para memoria unificada de Apple Silicon. El tamaño de los pesos por precisión es de aproximadamente 1,63 GB (DiT) + 1,70 GB (decoder) + 563 MB (text encoder) + componentes menores en 8 bits; en 6 bits el DiT baja a 1,29 GB; en 4 bits se mantiene el decoder en 1,70 GB.
- GPU recomendadas: chips de Apple Silicon (series M1, M2, M3, M4 y superiores); no se especifican modelos concretos ni mínimos de memoria unificada.
- Cabe en GPU de consumo: sí, en equipos Apple Silicon con memoria unificada suficiente; no está diseñado para GPUs NVIDIA.
- Opciones de despliegue: MLX (librería mlx) con el código mlx_model.py incluido; el resto del pipeline se toma del repositorio original de Stability AI.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Stable Audio 3 Medium MLX (esta ficha) | no disponible | no disponible | Métricas de fidelidad de cuantización publicadas; sin benchmarks estándar | stable-audio-community | Hugging Face (moonbox-dev) |
| Stable Audio 3 Medium (original, Stability AI) | no disponible | no disponible | Referencia fp16 frente a la que se mide esta conversión | stable-audio-community | Hugging Face (stabilityai) |
| Otras alternativas de text-to-audio | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos suficientes para comparar con modelos de la misma categoría más allá del modelo base original.

## Limitaciones y advertencias

- La licencia stable-audio-community impone restricciones; es necesario revisar el archivo LICENSE.md antes de cualquier uso comercial.
- La precisión de 4 bits está marcada como experimental y por debajo del umbral de calidad: error log-mel de 2,1-3,9 dB y SNR de 1-9 dB, lo que puede degradar notablemente el resultado.
- Solo se han convertido algunos componentes del pipeline; el resto debe tomarse del repositorio original, lo que añade complejidad de despliegue.
- No hay información sobre sesgos del modelo base ni sobre el idioma de los prompts soportados.
- Riesgo de alucinación sonora: como todo modelo generativo, puede producir audio que no se corresponde fielmente con la descripción.
- No se documentan límites de duración de audio, resolución de muestreo ni requisitos mínimos de memoria unificada.
- El repositorio no registra descargas ni validación comunitaria en el momento de la consulta.

## Enlaces

- Hugging Face: https://huggingface.co/moonbox-dev/stable-audio-3-medium-MLX
- Modelo base: https://huggingface.co/stabilityai/stable-audio-3-medium
- Repositorio original referenciado en la model card: https://huggingface.co/stabilityai/stable-audio-3-optimized
- Paper referenciado en los tags: arxiv:2605.17991
