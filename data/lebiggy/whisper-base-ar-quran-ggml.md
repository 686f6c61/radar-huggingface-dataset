# lebiggy/whisper-base-ar-quran-ggml

## Resumen

whisper-base-ar-quran-ggml es una conversión al formato ggml del modelo tarteel-ai/whisper-base-ar-quran, un fine-tuning de OpenAI Whisper Base especializado en reconocimiento automático de recitación coránica en árabe. Lo publica el usuario lebiggy con el objetivo concreto de ejecutar la transcripción en el propio dispositivo (aplicación Dakirni mediante whisper.rn), sin enviar audio a ningún servidor. El repositorio contiene un único binario cuantizado en q8_0 de 81,18 MB, listo para whisper.cpp.

El modelo hereda la arquitectura encoder-decoder transformer de Whisper Base (unos 74 millones de parámetros) y una ventana de contexto de texto de 448 posiciones, que el autor corrigió respecto al valor erróneo de 1024 que escribía el conversor. No se han reentrenado pesos ni modificado vocabulario: es una obra derivada que solo cambia el formato y la cuantización.

Su relevancia es práctica: permite reconocimiento de voz árabe coránico offline en móviles, con un WER anunciado por Tarteel del 5,75 % en un conjunto de evaluación no especificado. Es un artefacto de despliegue, no un modelo nuevo, y su utilidad depende enteramente de la calidad del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Whisper Base) |
| Parametros totales | ~74 millones (heredados de openai/whisper-base) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 448 posiciones de texto en el decodificador; audio en ventanas de 30 s |
| Tipos de cuantizacion | q8_0 (unico fichero publicado) |
| Idiomas soportados | arabe (ar) |
| Licencia | Apache 2.0 |
| Formato de pesos | ggml binario (whisper.cpp) |

## Arquitectura y entrenamiento

La arquitectura es la de Whisper Base: un encoder que procesa espectrogramas mel de 80 canales en ventanas de 30 segundos y un decoder autoregresivo con 448 posiciones maximas de texto. El modelo original fue entrenado por OpenAI con 680 000 horas de audio supervisado debilmente; Tarteel lo afinó sobre recitación coránica, y este repositorio únicamente aplica la conversión a ggml con `convert-h5-to-ggml.py` de whisper.cpp v1.9.6 y la cuantización q8_0 con `whisper-quantize`.

Las modificaciones documentadas son tres: ajuste de `max_length` de 1024 a 448 en `config.json`, conversión de formato con omisión de `proj_out.weight` (ligado a los embeddings del decoder) y compresión q8_0. No hay reentrenamiento, RLHF ni cambio de vocabulario. La verificación indica que whisper.cpp v1.9.6 carga el fichero con `n_text_ctx = 448`, `type = base`, `ftype = q8_0` y tamaño de modelo de 81,18 MB, y lo ejecuta correctamente.

## Capacidades

- Transcripción de voz a texto en árabe, orientada a recitación coránica.
- Ejecución totalmente offline en dispositivo mediante whisper.cpp y whisper.rn.
- Procesamiento de audio en ventanas de 30 segundos a 16 kHz mono.
- Salida de texto plano con marcas de tiempo propias del pipeline de Whisper.
- No soporta tool calling ni function calling.
- No soporta razonamiento multi-paso ni modo agente.
- No dispone de visión ni audio más allá de la transcripción.
- Multilingüismo limitado al árabe; no se documenta cobertura de otros idiomas.

## Casos de uso

- Reconocimiento de versículos recitados en una app móvil: la aplicación Dakirni usa el binario con whisper.rn para identificar qué versículo recita el usuario sin conexión, gracias a los 81 MB del fichero q8_0.
- Verificación de memorización coránica: comparar la transcripción del recitado del estudiante con el texto canónico para detectar errores, con la ventaja de que el audio nunca sale del dispositivo.
- Transcripción de clases y sesiones de recitación grabadas: procesar ficheros WAV de 16 kHz mono con `whisper-cli -l ar` en un portátil sin GPU.
- Asistentes de estudio offline en zonas con conectividad limitada: integrar el modelo en una app de escritorio o Android que transcriba localmente sin depender de API externas.
- Etiquetado y búsqueda de archivos de audio coránico: generar transcripciones para indexar una biblioteca de recitaciones y permitir búsqueda por texto.
- Prototipado rápido de ASR árabe: usar whisper.cpp como referencia ligera antes de invertir en modelos mayores, dado el tamaño reducido del binario y la licencia permisiva.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card del autor cita un WER del 5,75 % anunciado por Tarteel sobre un conjunto de evaluación no nombrado, pero no se aportan métricas propias de esta conversión ni comparaciones verificables.

## Requisitos de hardware

- VRAM estimada: inferior a 1 GB para el fichero q8_0 de 81,18 MB; el modelo completo en fp32 ronda los 300 MB.
- GPU recomendadas: no requiere GPU; funciona en CPU. Cualquier GPU con más de 1 GB de memoria puede alojarlo.
- Cabe en cualquier GPU de consumo (GTX 1050, RTX 3060, RTX 4090) y en móviles de gama media mediante whisper.rn.
- Opciones de despliegue: whisper.cpp (whisper-cli), whisper.rn para React Native, bindings de whisper.cpp para Android e iOS. No se distribuye en formato para vLLM, TGI ni Ollama.
- Latencia y throughput: no disponibles; no se han publicado mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| lebiggy/whisper-base-ar-quran-ggml | ~74 M | 448 posiciones | ar | Apache 2.0 | ggml q8_0 |
| tarteel-ai/whisper-base-ar-quran | ~74 M | 448 posiciones | ar | Apache 2.0 | safetensors (Hugging Face) |
| openai/whisper-base | ~74 M | 448 posiciones | multilingue | MIT | PyTorch, ggml |
| openai/whisper-small | ~244 M | 448 posiciones | multilingue | MIT | PyTorch, ggml |

La ventaja frente al modelo original de Tarteel es el despliegue en dispositivo sin dependencias de Python; frente a whisper-base genérico, la especialización en árabe coránico a costa de perder multilingüismo; frente a whisper-small, un tamaño tres veces menor con menor precisión potencial en audio difícil.

## Limitaciones y advertencias

- El autor declara explícitamente que la precisión sobre recitaciones ordinarias (voces, ruido, velocidad) no se ha medido.
- El WER del 5,75 % procede de un conjunto de evaluación no identificado y no es verificable de forma independiente.
- Solo cubre árabe; no es adecuado para otros idiomas ni para árabe conversacional general.
- Riesgo de alucinación propio de Whisper en segmentos silenciosos o ruidosos, especialmente con audio de baja calidad.
- Requiere audio a 16 kHz mono; otras frecuencias o canales pueden degradar el resultado.
- Licencia Apache 2.0: permite uso comercial, pero se debe conservar el aviso de licencia y documentar las modificaciones (sección 4).
- El repositorio tiene cero descargas y cero likes en el momento de la consulta; no hay evidencia de uso en producción más allá de la app del autor.
- No hay garantía de ningún tipo, según la propia model card.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/lebiggy/whisper-base-ar-quran-ggml
- Modelo base: https://huggingface.co/tarteel-ai/whisper-base-ar-quran
- Whisper original: https://huggingface.co/openai/whisper-base
- whisper.cpp: https://github.com/ggerganov/whisper.cpp
- whisper.rn: https://github.com/mybigday/whisper.rn
