# debdut/whisper-tiny-jpn-32768-gguf

## Resumen

`whisper-tiny-jpn-32768-gguf` es una conversión a formato GGUF F16 del modelo `alphaedge-ai/whisper-tiny-jpn-32768`, una variante de Whisper Tiny especializada en reconocimiento automático del habla (ASR) en japonés. Lo publica el usuario `debdut` en Hugging Face y deriva del trabajo previo de alphaedge-ai, que adaptó la arquitectura Whisper Tiny de OpenAI a un vocabulario BPE de 32.768 tokens recortado para japonés.

El modelo resuelve la transcripción de audio en japonés con un footprint muy reducido: 30,4 millones de parámetros y un archivo GGUF de 64,66 MB en F16. Su relevancia radica en que permite ejecutar ASR japonés en entornos con recursos muy limitados (CPU, dispositivos embebidos, edge computing) usando el ecosistema GGUF, aunque con las restricciones propias de un modelo Tiny y de una conversión experimental.

La ficha se basa únicamente en la información pública disponible en el repositorio; no se han publicado benchmarks ni detalles de entrenamiento más allá de los metadatos del GGUF.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Whisper (transformer encoder-decoder) con frontend mel |
| Parametros totales | 30.443.872 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (ventana de audio estándar de Whisper, 30 s, no confirmada en la ficha) |
| Tipos de cuantizacion | F16 (MOSTLY_F16, file_type 1); el backend `transcribe-cpp` requiere Q8_0 o F32 para inferencia |
| Idiomas soportados | japonés (ja) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (F16), archivo `whisper-tiny-jpn-32768-f16.gguf` de 64,66 MB |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura Whisper de OpenAI en su variante Tiny: un encoder-decoder transformer con frontend mel-espectrograma (16.000 Hz, `n_fft=400`, `hop_length=160`, 80 bandas mel, filtro Slaney y ventana Hann periódica embebidos en F32 dentro del GGUF). La adaptación de alphaedge-ai reduce el vocabulario a 32.768 tokens BPE estilo GPT-2 específicos para japonés, con tokens especiales preservados (`bos=31160`, `eos=31160`, `sot=31161`, `no_timestamps=31266`).

No se dispone de información sobre el dataset de entrenamiento, número de tokens, composición ni si hubo fine-tuning supervisado o RLHF. La model card solo documenta la conversión a GGUF y los metadatos preservados. Se conservan las capacidades estándar de Whisper: timestamps (`stt.capability.timestamps = true`) y traducción (`stt.capability.translate = true`), además de `suppress_tokens` y `begin_suppress_tokens`.

## Capacidades

- Reconocimiento automático del habla (ASR) en japonés.
- Generación de timestamps por segmento (capacidad `timestamps` preservada en el GGUF).
- Capacidad de traducción declarada en los metadatos (`translate = true`), aunque el modelo está especializado en japonés.
- Procesamiento de audio a 16 kHz con frontend mel integrado.
- No se documentan capacidades de tool calling, agentes, visión, audio generativo ni razonamiento multi-paso.
- No se documenta soporte multilingüe más allá del japonés.

## Casos de uso

- Transcripción de reuniones y llamadas en japonés: el modelo puede convertir audio de 30 s por ventana en texto con timestamps, adecuado para actas automáticas en entornos con pocos recursos.
- Subtitulado de vídeo en japonés: la capacidad de timestamps permite generar subtítulos sincronizados sin depender de servicios en la nube.
- Asistentes de voz en dispositivos embebidos: con 30,4 M de parámetros y 64,66 MB en F16, cabe en Raspberry Pi o móviles para dictado offline en japonés.
- Indexación y búsqueda de archivos de audio japoneses: transcripción masiva en CPU para construir índices de búsqueda textual sobre grabaciones.
- Atención al cliente telefónica en japonés: transcripción de llamadas para análisis de calidad o cumplimiento, ejecutable en infraestructura local.
- Prototipado de pipelines ASR: modelo ligero para validar arquitecturas de transcripción antes de escalar a variantes Whisper mayores.
- Accesibilidad: generación de transcripciones en tiempo casi real para personas con discapacidad auditiva en contenido japonés.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: menos de 1 GB en F16 (64,66 MB de pesos más buffers de activación); en Q8_0 o F32 el consumo es ligeramente superior pero sigue siendo mínimo.
- GPU recomendadas: cualquier GPU consumer sirve; no requiere A100 ni H100. Funciona en CPU.
- Cabe en cualquier GPU consumer (RTX 4090, RTX 3060, integradas) y en dispositivos embebidos.
- Opciones de despliegue: `transcribe-cpp` (backend CPU documentado en la model card), ecosistema GGUF; no se documenta compatibilidad con vLLM, Ollama ni TGI.
- Latencia y throughput: la carga en `transcribe-cpp` es de 0,051 s según la model card; no se documenta throughput de inferencia.
- Advertencia: el backend CPU estricto de `transcribe-cpp` requiere pesos Q8_0 o F32 y devuelve error con pesos F16 2D, por lo que la conversión F16 puede no ser directamente inferible en ese backend.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| whisper-tiny-jpn-32768-gguf | 30,4 M | no disponible | ja | Apache 2.0 | GGUF F16 |
| Whisper Tiny original (OpenAI) | 39 M | 30 s audio | multilingüe | MIT | safetensors, GGUF |
| alphaedge-ai/whisper-tiny-jpn-32768 | no disponible | no disponible | ja | Apache 2.0 | safetensors (origen) |
| Whisper Base | 74 M | 30 s audio | multilingüe | MIT | safetensors, GGUF |

El modelo se diferencia del Whisper Tiny original por su vocabulario BPE japonés recortado a 32.768 tokens y su especialización en `ja`, a costa de perder cobertura multilingüe. Frente a Whisper Base, ofrece menor tamaño pero también menor capacidad de transcripción.

## Limitaciones y advertencias

- Modelo Tiny: precisión de transcripción limitada en comparación con variantes Small, Medium o Large, especialmente con audio ruidoso o acentos marcados.
- Especializado únicamente en japonés; no debe usarse para otros idiomas.
- La conversión F16 puede no ser inferible en el backend CPU de `transcribe-cpp`, que exige Q8_0 o F32.
- No se han publicado benchmarks ni evaluación de calidad; el rendimiento real es desconocido.
- Riesgo de alucinación en segmentos de audio silenciosos o con música, comportamiento conocido en modelos Whisper.
- Licencia Apache 2.0 permite uso comercial, pero se recomienda verificar la licencia del modelo origen `alphaedge-ai/whisper-tiny-jpn-32768`.
- Repositorio con 0 descargas y 0 likes; sin validación comunitaria ni mantenimiento demostrado.
- No se documenta el dataset de entrenamiento, lo que impide evaluar sesgos o cobertura lingüística.

## Enlaces

- Hugging Face: https://huggingface.co/debdut/whisper-tiny-jpn-32768-gguf
- Modelo origen: https://huggingface.co/alphaedge-ai/whisper-tiny-jpn-32768
- Whisper original (OpenAI): https://github.com/openai/whisper
