# abysss2/whisper-tamil-medium-mlx

## Resumen

`abysss2/whisper-tamil-medium-mlx` es una conversión a formato MLX del modelo `vasista22/whisper-tamil-medium`, un Whisper medium (764 M de parámetros) ajustado específicamente para reconocimiento automático del habla en tamil. Lo publica el usuario abysss2 con el objetivo de que el modelo pueda ejecutarse de forma nativa en Apple Silicon mediante la librería MLX y `mlx-whisper`, ya que el original solo estaba disponible para `transformers` y `mlx-whisper` no podía cargarlo.

La conversión no implica reentrenamiento: mantiene los mismos pesos y la precisión del modelo base, pero ofrece una ejecución aproximadamente 2,5 veces más rápida y con menor uso de memoria GPU (2,23 GB frente a 3,06 GB) en el mismo Mac. El autor lo creó para Pesu, una aplicación de dictado en tamil para macOS.

Es relevante para desarrolladores que necesiten transcripción de voz en tamil completamente offline y privada en equipos Apple Silicon, con clips de hasta 30 segundos. El modelo declara un WER de 59,38 y un CER de 26,07 sobre el split de validación de IndicVoices en tamil, y se distribuye bajo licencia Apache-2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Whisper (transformer encoder-decoder) para reconocimiento automático del habla |
| Parametros totales | 764 M (modelo medium) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | Ventanas de 30 segundos de audio; decodificador con 448 tokens (3 reservados al prompt) |
| Tipos de cuantizacion | float16 (1,53 GB); existe variante 8-bit de 0,82 GB en `abysss2/whisper-tamil-medium-mlx-8bit` |
| Idiomas soportados | Tamil (ta) |
| Licencia | Apache-2.0 (la misma que el modelo original) |
| Formato de pesos | MLX (repo de 1,5 GB, librería `mlx`) |

## Arquitectura y entrenamiento

El modelo es un Whisper medium estándar: un transformer encoder-decoder diseñado para transcripción de audio en ventanas de 30 segundos a 16 kHz mono. El ajuste fino para tamil y el entrenamiento original corresponden a Vasista Sai Lodagala (Speech Lab, IIT Madras) en el modelo `vasista22/whisper-tamil-medium`. Esta publicación es únicamente una conversión a MLX de esos pesos, sin reentrenamiento ni cambios en la precisión.

La conversión se validó comparando transcripciones sobre 500 clips de test: coincidió con el original en 484 casos, con un WER de 57,94 frente a 57,96 del modelo original. Como innovaciones prácticas, la model card documenta y recomienda ajustes concretos de decodificación para tamil (temperatura 0,0, límite de tokens por ventana mediante `sample_len` y `condition_on_previous_text=False`) que reducen bucles, congelaciones y truncamientos en clips largos. No se dispone de información sobre el dataset de entrenamiento, el número de tokens o si hubo RLHF/DPO en el modelo base.

## Capacidades

- Reconocimiento automático del habla en tamil (transcripción y dictado) sobre audio en cualquier formato que lea ffmpeg, convertido a 16 kHz mono.
- Ejecución completamente offline y privada en Apple Silicon: el audio no sale del equipo.
- Transcripción de clips de hasta 30 segundos, con ajustes de decodificación que evitan bucles de repetición y truncamientos.
- Latencia aproximada de un segundo por clip en el hardware probado (Mac con M5 y 24 GB).
- Variante cuantizada a 8-bit con la misma precisión declarada y menor huella de memoria.
- No se documentan capacidades de generación de texto general, razonamiento, código, tool calling, agentes ni visión: el pipeline es exclusivamente `automatic-speech-recognition`.

## Casos de uso

- Dictado en tamil en macOS: integrar el modelo en una aplicación de escritorio para transcribir voz a escritura en tamil en tiempo real o casi real, con privacidad total y sin conexión, como hace la aplicación Pesu para la que se creó.
- Transcripción de entrevistas y notas de voz: procesar grabaciones cortas (hasta 30 segundos por segmento) de habla tamil de Tamil Nadu en local, sin enviar audio a servicios en la nube.
- Subtitulado de clips cortos: generar transcripciones de fragmentos de vídeo en tamil para subtítulos o archivos de texto, aprovechando la latencia de aproximadamente un segundo por clip.
- Investigación lingüística y creación de corpus: transcribir muestras de audio tamil para análisis o anotación, con la ventaja de que los datos permanecen en el equipo del investigador.
- Prototipado de asistentes de voz locales: usar el modelo como componente ASR en pipelines de voz para comandos o consultas en tamil sobre Apple Silicon, combinándolo con modelos de lenguaje locales.
- Evaluación de modelos ASR: servir como referencia reproducible para comparar el rendimiento en tamil de otros modelos Whisper en un entorno MLX.

## Benchmarks y rendimiento

Datos declarados por el autor (no verificados) sobre IndicVoices, config tamil, split de validación:

| Metrica | Valor |
|---|---|
| WER (referencia normalizada; ver ajustes en la card) | 59,38 |
| CER | 26,07 |

Comparaciones adicionales aportadas en la model card:

| Comparacion | Resultado |
|---|---|
| WER de whisper-large-v3-turbo en el mismo benchmark (5.276 clips) | 89 errores por cada 100 palabras |
| WER de esta conversión frente al original en 500 clips de test | 57,94 frente a 57,96 |
| Coincidencia de transcripciones con el original | 484 de 500 clips |
| Velocidad frente al original en el mismo Mac | 2,5 veces más rápido |
| Memoria GPU frente al original | 2,23 GB frente a 3,06 GB |

## Requisitos de hardware

- Hardware objetivo: Mac con Apple Silicon (probado en un M5 con 24 GB de RAM); no está pensado para GPUs NVIDIA ni para CPU x86.
- VRAM/memoria unificada: aproximadamente 2,2 GB con el modelo float16 (1,53 GB en disco) y aproximadamente 1,5 GB con la variante 8-bit (0,82 GB en disco).
- Cabe en cualquier Mac con Apple Silicon moderno con al menos 8 GB de memoria unificada, según los requisitos de memoria declarados.
- Despliegue: `mlx-whisper` (probado con la versión 0.4.3 y MLX 0.33.0), que requiere ffmpeg para leer audio. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia: aproximadamente un segundo por clip en el M5 probado; con los ajustes recomendados ningún clip del benchmark superó los 10 segundos (con los ajustes por defecto de `mlx-whisper`, 840 clips superaron ese umbral).
- Throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en tamil | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `abysss2/whisper-tamil-medium-mlx` | 764 M | Ventanas de 30 s de audio | WER 59,38 en IndicVoices tamil (valid); 57,94 en test propio de 500 clips | Apache-2.0 | Hugging Face, formato MLX |
| `vasista22/whisper-tamil-medium` (original) | 764 M | Ventanas de 30 s de audio | WER 57,96 en test propio de 500 clips | Apache-2.0 | Hugging Face, formato transformers |
| whisper-large-v3-turbo | No disponible en la informacion | Ventanas de 30 s de audio | 89 errores por cada 100 palabras en el mismo benchmark tamil | No disponible en la informacion | Disponible |
| `abysss2/whisper-tamil-medium-mlx-8bit` | 764 M (cuantizado 8-bit) | Ventanas de 30 s de audio | Misma precisión declarada que la versión float16 | Apache-2.0 | Hugging Face, 0,82 GB |

## Limitaciones y advertencias

- Solo transcribe tamil hablado en Tamil Nadu, que es lo que se probó; el tamil de Sri Lanka no se ha evaluado.
- Los clips de más de 30 segundos no se probaron; el benchmark completo usa clips que caben en una ventana de 30 segundos.
- Escribe las palabras inglesas en escritura tamil (por ejemplo, «ஸ்கூல்» en lugar de «school»), lo que puede no ser adecuado si se necesitan préstamos en alfabeto latino.
- El WER declarado es alto (59,38 en IndicVoices tamil); se trata de un benchmark difícil con habla real mayoritariamente no guionizada, pero conviene calibrar expectativas.
- Los resultados de benchmarks están marcados como no verificados en el model-index y proceden del propio autor.
- Solo funciona en Apple Silicon; en otras plataformas debe usarse el modelo original para `transformers`.
- Con los ajustes por defecto de `mlx-whisper` se observaron bucles y congelaciones (840 clips de más de 10 segundos) y truncamientos en 141 clips; es necesario aplicar los ajustes recomendados (`temperature=0.0`, `sample_len` limitado y `condition_on_previous_text=False`).
- El riesgo de alucinación o de repeticiones en pasajes ambiguos no se cuantifica en la información disponible, aunque los ajustes recomendados están orientados a mitigarlo.
- Licencia Apache-2.0: permite uso comercial, pero conviene conservar los avisos de atribución del modelo original y de la conversión.
- No se dispone de datos sistemáticos sobre sesgos del modelo en la información proporcionada.

## Enlaces

- Hugging Face: https://huggingface.co/abysss2/whisper-tamil-medium-mlx
- Variante 8-bit: https://huggingface.co/abysss2/whisper-tamil-medium-mlx-8bit
- Modelo base: https://huggingface.co/vasista22/whisper-tamil-medium
- Repositorio con scripts y resultados por clip: https://github.com/Abishek-V/whisper-tamil-medium-mlx
- Aplicación Pesu: https://github.com/Abishek-V/pesu
- MLX: https://github.com/ml-explore/mlx
- mlx-whisper: https://pypi.org/project/mlx-whisper/
- Paper de Whisper: arxiv:2212.04356
- Dataset IndicVoices: ai4bharat/IndicVoices (config tamil, split valid)
