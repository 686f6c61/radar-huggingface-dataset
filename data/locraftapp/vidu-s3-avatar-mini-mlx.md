# locraftapp/vidu-s3-avatar-mini-mlx

## Resumen

Vidu-S3 Avatar Mini (Apple Silicon Swift MLX Q4) es un paquete de pesos pre-cuantizados en formato MLX publicados por el usuario locraftapp, orientados a la ejecución local en macOS sobre Apple Silicon del pipeline de generación de avatares parlantes de la aplicación LocAvatar. El repositorio agrupa, en un único paquete de 2,5 GB, los componentes necesarios para el pipeline completo: pesos del modelo principal (Vidu-S3) en cuantización afín INT4 con grupo de tamaño 64 y capas AdaLN plegadas, el codificador de texto T5Gemma-9B también en Q4, el autoencoder LightVAE, el códec de audio DAC, el codificador Wav2Vec2, el módulo de superresolución NanoVSR y los componentes de voz MOSS-TTS Nano, SenseVoice y Silero VAD.

El interés de este repositorio es de tipo práctico: no se trata de un modelo nuevo con paper o benchmarks, sino de un empaquetado listo para usar en Swift/MLX que evita al desarrollador tener que convertir, cuantizar y plegar manualmente cada componente del pipeline. Está pensado para integrarse en LocAvatar macOS, un proyecto de código abierto de generación de avatares, y no incluye documentación sobre arquitectura interna, datos de entrenamiento ni evaluación.

La información pública disponible es muy limitada: el repositorio no declara licencia, idiomas, pipeline ni métricas, y no se han publicado resultados de benchmarks. Cualquier evaluación de calidad debe hacerse por tanto a partir del uso directo del paquete dentro de la aplicación.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (pipeline multimodal: modelo principal Vidu-S3 con capas AdaLN, codificador T5Gemma-9B, LightVAE, DAC, Wav2Vec2, NanoVSR, MOSS-TTS Nano, SenseVoice, Silero VAD) |
| Parametros totales | No disponible (tamaño del repositorio: 2,5 GB) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | MLX affine INT4 con grupo de tamaño 64 (g64); T5Gemma-9B en Q4 |
| Idiomas soportados | No disponible |
| Licencia | No disponible |
| Formato de pesos | MLX (safetensors), con ficheros ONNX adicionales |
| Libreria | mlx |
| Plataforma objetivo | Apple Silicon (macOS) |
| Repositorio | 2,5 GB |

## Arquitectura y entrenamiento

El paquete no documenta la arquitectura del modelo principal Vidu-S3 más allá de la mención a capas AdaLN plegadas (*AdaLN-folded*) y a una cuantización afín INT4 con grupo de 64. La mención a AdaLN sugiere un transformer con normalización adaptativa condicionada, habitual en modelos de difusión y de generación condicionada, pero no se especifica el número de capas, dimensiones, ni el mecanismo exacto de generación de vídeo o avatar.

El pipeline se compone de varios subsistemas claramente identificados en la model card: un codificador de texto T5Gemma-9B cuantizado a Q4, un autoencoder LightVAE para el espacio latente visual, un códec de audio DAC, un codificador Wav2Vec2 (típicamente usado para condicionamiento de voz), un módulo de superresolución NanoVSR, un sintetizador de voz MOSS-TTS Nano, un reconocedor SenseVoice y un detector de actividad vocal Silero VAD. No hay información sobre datos de entrenamiento, número de tokens, composición del dataset ni si se aplicaron técnicas de alineación como RLHF o DPO.

## Capacidades

- Generación de avatares parlantes a partir de texto y audio, según el propósito declarado del pipeline LocAvatar.
- Síntesis de voz mediante MOSS-TTS Nano.
- Reconocimiento de voz mediante SenseVoice.
- Detección de actividad vocal mediante Silero VAD.
- Codificación y decodificación de audio mediante DAC y Wav2Vec2.
- Superresolución visual mediante NanoVSR.
- Ejecución local en Apple Silicon mediante MLX, sin dependencia de servicios en la nube.
- Soporte de tool calling, agentes, razonamiento multi-paso o modo de pensamiento: no disponible.

## Casos de uso

- Generación de avatares parlantes en local en macOS: el paquete permite construir un pipeline completo de texto a vídeo con voz sincronizada sin salir del equipo, usando MLX sobre Apple Silicon y sin enviar datos a servidores externos.
- Integración en la aplicación LocAvatar: al estar empaquetado específicamente para el proyecto LocAvatar macOS, se puede cargar directamente desde Swift y evitar el trabajo de conversión y cuantización de cada componente.
- Prototipado de asistentes con cara y voz en escritorio: combinando MOSS-TTS Nano y SenseVoice se puede construir un asistente conversacional con representación visual animada que funciona íntegramente en un Mac.
- Procesamiento de audio en local para privacidad: SenseVoice y Silero VAD permiten transcribir y segmentar voz sin subir grabaciones a la nube, útil en entornos con requisitos de confidencialidad.
- Experimentación con cuantización INT4 en Apple Silicon: el paquete sirve como referencia de cómo plegar capas AdaLN y cuantizar a affine INT4 con grupo 64 un pipeline multimodal completo.
- Evaluación comparativa de pipelines de avatar: al fijar una configuración concreta de pesos y cuantización, facilita reproducir experimentos y medir latencia y calidad en distintos chips de la familia M.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- Plataforma: Apple Silicon (macOS), con la librería MLX; no está pensado para GPU NVIDIA ni para CPU x86.
- Tamaño en disco: 2,5 GB de pesos, más el espacio de trabajo en memoria durante la carga.
- VRAM/unified memory estimada: no disponible de forma explícita; con pesos INT4 de 2,5 GB, una estimación prudente sitúa el pico de memoria en el rango de 4 a 8 GB de memoria unificada, dependiendo de la resolución de vídeo y de la longitud de audio procesada.
- GPU recomendadas: chips de la familia M de Apple; no hay datos específicos sobre qué generación mínima es necesaria.
- Cabe en GPU de consumo: sí, en equipos Apple Silicon con memoria unificada suficiente; no aplica a GPU de consumo NVIDIA porque el formato es MLX.
- Opciones de despliegue: MLX (librería nativa) y los ficheros ONNX incluidos; no hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Vidu-S3 Avatar Mini MLX Q4 | No disponible | No disponible | No disponible | No disponible | Hugging Face (locraftapp) |
| Alternativas comparables | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de información suficiente para establecer una comparativa con alternativas de la misma categoría. El paquete es un empaquetado específico para LocAvatar y no publica métricas que permitan compararlo con otros sistemas de generación de avatares.

## Limitaciones y advertencias

- No se declara licencia: no se puede asumir uso comercial sin consultar al autor del repositorio.
- No hay documentación sobre arquitectura, datos de entrenamiento ni evaluación, por lo que la calidad del resultado no está verificada públicamente.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica que no existe validación por parte de la comunidad.
- Dependencia exclusiva de Apple Silicon y MLX: no es portable a otros aceleradores sin reconversión.
- Al ser pesos cuantizados a INT4 con grupo 64, es esperable una pérdida de calidad frente a los pesos originales en precisión completa, aunque no se cuantifica en la model card.
- El pipeline incluye varios modelos pequeños (NanoVSR, MOSS-TTS Nano) cuyas limitaciones individuales no están documentadas.
- Riesgo de alucinación y sesgos: no evaluado ni documentado.
- El tamaño del repositorio (2,5 GB) y la carga de múltiples componentes simultáneos pueden provocar picos de memoria en equipos con poca memoria unificada.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/locraftapp/vidu-s3-avatar-mini-mlx
- Proyecto LocAvatar macOS: https://github.com/locraftapp/locavatar
