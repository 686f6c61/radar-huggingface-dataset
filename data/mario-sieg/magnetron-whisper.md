# mario-sieg/magnetron-whisper

## Resumen

Magnetron Whisper es un repositorio de conversión que empaqueta dos modelos de reconocimiento automático del habla (ASR) de OpenAI, `whisper-base` y `whisper-large-v3-turbo`, en el formato de snapshot propietario `.mag` del runtime Magnetron. No se trata de un modelo entrenado desde cero, sino de una redistribución de pesos en `f16` optimizada para inferencia con la librería `magnetron`. El autor es mario-sieg y la licencia es Apache 2.0, heredada de los modelos originales de OpenAI.

El repositorio incluye dos snapshots autocontenidos: `whisper-base-f16.mag` (74M parámetros, 141,64 MiB) y `whisper-large-v3-turbo-f16.mag` (809M parámetros, 1,51 GiB). Cada snapshot embebe el tokenizador, la configuración del modelo, la configuración de generación y la del preprocesador en los metadatos, de modo que no requiere ficheros auxiliares. Los tensores convertibles se almacenan en `f16`, mientras que el tensor precalculado `mel_filters` permanece en `f32`.

La relevancia de esta ficha es acotada: el repositorio no aporta un modelo nuevo ni mejoras de rendimiento, sino un formato de empaquetado alternativo para ejecutar Whisper con un runtime específico. Resulta útil para quienes ya utilizan Magnetron y quieren evitar la conversión manual, pero no es una alternativa general a los pesos originales de OpenAI en `safetensors` o `GGUF`.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Whisper) |
| Parámetros totales | 74M (`whisper-base`) / 809M (`whisper-large-v3-turbo`) |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | 1500 posiciones de encoder (`max_source_positions`), 448 posiciones de decoder (`max_target_positions`) |
| Tipos de cuantización | `f16` para tensores convertibles; `f32` para `mel_filters` |
| Idiomas soportados | no disponible (la model card no enumera idiomas) |
| Licencia | Apache 2.0 |
| Formato de pesos | `.mag` (snapshot Magnetron); origen en pesos de OpenAI Whisper |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Whisper: un transformer encoder-decoder con atención estándar y sin innovaciones tipo MoE o SSM. `whisper-base` emplea `d_model` de 512, 6 capas de encoder y 6 de decoder, 8 cabezas de atención y `ffn_dim` de 2048, con 80 bins mel. `whisper-large-v3-turbo` escala a `d_model` de 1280, 32 capas de encoder y solo 4 de decoder, 20 cabezas y `ffn_dim` de 5120, con 128 bins mel. Esa asimetría (encoder completo de large-v3, decoder reducido a 4 capas) es la clave del turbo: mantiene la calidad de representación acústica del encoder grande y acelera la decodificación al reducir el coste autoregresivo.

No se aporta información sobre el entrenamiento en este repositorio: los pesos provienen de los modelos originales de OpenAI y aquí solo se han convertido y empaquetado. No hay datos sobre número de tokens, composición del dataset, RLHF ni DPO. La única transformación técnica documentada es la conversión a `f16` con padding de alineación (399 KiB, 0,280%, en `whisper-base`; 548 KiB, 0,035%, en `whisper-large-v3-turbo`) y la inclusión de metadatos y tokenizador dentro del contenedor (2,72 MiB y 2,98 MiB respectivamente).

## Capacidades

- Reconocimiento automático del habla (transcripción de audio a texto) en el pipeline `automatic-speech-recognition`.
- Dos perfiles de compromiso: `whisper-base` para transcripción rápida y ligera; `whisper-large-v3-turbo` para mayor precisión con decodificación acelerada.
- Procesamiento de audio con extracción de características mel integrada (`mel_filters` en `f32`).
- Tokenizador embebido en el snapshot, sin dependencia de ficheros externos.
- Configuración de generación embebida, lo que permite invocar el modelo directamente desde el runtime Magnetron.
- No se documentan capacidades de tool calling, agentes, visión ni audio más allá del propio ASR.
- Capacidades multilingües: no disponibles en la información proporcionada (dependen de los modelos originales de OpenAI, no detallados aquí).

## Casos de uso

- Transcripción de reuniones y notas de voz: `whisper-base` permite procesar audio corto con baja latencia en el runtime Magnetron, adecuado para dictado en tiempo casi real en equipos modestos.
- Subtitulado automático de vídeo: `whisper-large-v3-turbo` ofrece mayor precisión acústica gracias a su encoder de 32 capas, con decodificación más rápida que large-v3 por sus 4 capas de decoder.
- Pipelines de ASR embebidos: el snapshot autocontenido simplifica el despliegue en entornos donde no se quiere gestionar tokenizador y configuración por separado.
- Prototipado con el runtime Magnetron: útil para equipos que ya han adoptado esta librería y quieren validar Whisper sin escribir un conversor propio.
- Procesamiento por lotes de archivos de audio: el formato `.mag` con pesos en `f16` reduce el espacio en disco frente a los shards originales (276,95 MiB a 141,64 MiB en `whisper-base`).
- Evaluación comparativa de formatos de empaquetado: sirve para medir el impacto del contenedor `.mag` frente a `safetensors` o `GGUF` en latencia y uso de memoria.
- Transcripción en entornos con recursos limitados: `whisper-base` en `f16` ocupa 141,64 MiB, lo que permite ejecutarlo en dispositivos con poca memoria.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma oficial; por tamaño de pesos, `whisper-base` en `f16` ronda los 142 MiB y `whisper-large-v3-turbo` unos 1,5 GiB, a lo que hay que sumar activaciones y buffers de audio.
- GPU recomendadas: no disponible; por tamaño, cualquier GPU con al menos 2-4 GB libres debería poder cargar `whisper-large-v3-turbo`, y `whisper-base` cabe en GPUs de gama baja.
- GPU de consumo: sí, ambos snapshots caben en tarjetas consumer (por ejemplo, RTX 3060 o superiores) según el tamaño de pesos indicado.
- Opciones de despliegue: runtime Magnetron (librería `magnetron`, formato `.mag`). No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. La model card solo indica cualitativamente que `whisper-large-v3-turbo` decodifica mucho más rápido que large-v3 por tener 4 capas de decoder.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato | Licencia | Disponibilidad |
|---|---:|---|---|---|---|
| Magnetron Whisper (`whisper-base`) | 74M | 1500 encoder / 448 decoder | `.mag` | Apache 2.0 | Hugging Face |
| Magnetron Whisper (`whisper-large-v3-turbo`) | 809M | 1500 encoder / 448 decoder | `.mag` | Apache 2.0 | Hugging Face |
| `openai/whisper-base` | 74M | 1500 encoder / 448 decoder | safetensors/bin | Apache 2.0 | Hugging Face |
| `openai/whisper-large-v3-turbo` | 809M | 1500 encoder / 448 decoder | safetensors/bin | Apache 2.0 | Hugging Face |

La comparativa relevante es frente a los modelos originales de OpenAI: mismos parámetros y misma arquitectura, pero distinto formato de empaquetado y runtime. No se dispone de datos de rendimiento comparativo entre el formato `.mag` y los pesos originales.

## Limitaciones y advertencias

- No es un modelo nuevo: cualquier limitación de los Whisper originales de OpenAI (sesgos, alucinaciones en audio ruidoso o silencioso, errores en acentos y dominios específicos) se hereda sin cambios.
- Riesgo de alucinación: Whisper puede generar texto plausible en segmentos sin habla o con ruido; no se documenta mitigación específica en este repositorio.
- Idiomas: la model card no enumera idiomas soportados; hay que remitirse a la documentación de los modelos originales.
- Dependencia del runtime Magnetron: el formato `.mag` no es estándar y limita la portabilidad frente a `safetensors` o `GGUF`.
- Licencia Apache 2.0: permite uso comercial, pero conviene verificar las condiciones de los modelos base de OpenAI y del propio runtime Magnetron.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: no hay evidencia de uso en producción ni validación comunitaria.
- No hay información sobre latencia, throughput ni calidad de transcripción medida en este empaquetado concreto.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mario-sieg/magnetron-whisper
- Modelo base `openai/whisper-base`: https://huggingface.co/openai/whisper-base
- Modelo base `openai/whisper-large-v3-turbo`: https://huggingface.co/openai/whisper-large-v3-turbo
