# kevinhermawan/whisper-base.en-fp16-CoreAI

## Resumen

Whisper base.en para Core AI es una conversión del modelo de reconocimiento automático del habla (ASR) Whisper base.en de OpenAI al formato Core AI de Apple, orientada a la inferencia en dispositivo. El trabajo de conversión lo firma Kevin Hermawan y se publica con licencia MIT, heredada del modelo original. El repositorio ocupa aproximadamente 0,1 GB y contiene los pesos en float16 junto con los ficheros auxiliares necesarios para ejecutar el pipeline completo de transcripción.

El modelo resuelve la transcripción de audio en inglés sobre hardware Apple, evitando el envío de datos a servidores externos. Se compone de tres artefactos independientes (extracción de características, codificador y decodificador) más un fichero de tokens y un manifiesto con las constantes de decodificación. La arquitectura subyacente es el transformer encoder-decoder de Whisper, con ventanas de 30 segundos de audio mono a 16 kHz.

Es relevante para desarrolladores que necesiten ASR local en el ecosistema Apple con una huella de memoria reducida, ya que la variante base.en es la segunda más pequeña de la familia Whisper y la conversión a float16 mantiene la paridad de tokens con la implementación de referencia en Transformers sobre el audio de prueba `jfk.flac`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Whisper), convertido a formato Core AI |
| Parametros totales | no disponible (variante base de Whisper, del orden de 74 M según la familia original; el autor no lo indica) |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | ventanas de audio de 30 s (16 kHz mono); contexto de texto no disponible |
| Tipos de cuantizacion | float16 en codificador y decodificador; float32 en el modelo de características |
| Idiomas soportados | ingles (`en`) |
| Licencia | MIT (Copyright (c) 2022 OpenAI) |
| Formato de pesos | `.aimodel` (Core AI), `tokens.json`, `manifest.json` |

## Arquitectura y entrenamiento

El modelo es una conversión del checkpoint `openai/whisper-base.en`, un transformer encoder-decoder entrenado por OpenAI con supervisión débil a gran escala sobre pares audio-transcripción, según el paper *Robust Speech Recognition via Large-Scale Weak Supervision* (Radford et al., 2022). La variante `.en` está especializada en inglés y prescinde del tokenizador multilingüe de la familia completa. No se dispone de detalles adicionales sobre el dataset de entrenamiento original en la información proporcionada.

La conversión a Core AI descompone el pipeline en tres modelos: `features.aimodel` transforma 30 s de muestras a 16 kHz mono en características log-mel (calcula en float32), `encoder.aimodel` produce las claves y valores de atención cruzada de cada capa del decodificador, y `decoder.aimodel` genera logits y las puntuaciones de atención de las cabezas de alineación. El autor verifica que los tokens greedy de la conversión coinciden con `generate` de Transformers sobre el audio de prueba. No se menciona RLHF, DPO ni innovaciones de decodificación especulativa.

## Capacidades

- Reconocimiento automático del habla en inglés con ventanas de 30 segundos.
- Transcripción con marcas de tiempo mediante las cabezas de alineación incluidas en el decodificador.
- Ejecución completamente en dispositivo sobre el runtime Core AI de Apple.
- Salida de logits y puntuaciones de atención cruzada, lo que permite decodificación greedy personalizada.
- No soporta tool calling ni function calling.
- No dispone de modo de razonamiento extendido ni capacidades de agente.
- No soporta visión, audio de entrada más allá del ASR ni otras modalidades.
- Multilingüismo limitado al inglés.

## Casos de uso

- Transcripción local de reuniones en macOS o iOS: el modelo procesa ventanas de 30 s en el dispositivo, de modo que el audio confidencial no sale del equipo y se cumple con requisitos de privacidad estrictos.
- Subtitulado automático de vídeo en inglés: las cabezas de alineación permiten generar marcas de tiempo por segmento, útiles para pipelines de postproducción que necesitan sincronizar texto y audio.
- Dictado por voz en aplicaciones nativas Apple: al ejecutarse sobre Core AI con pesos float16, la huella de memoria es reducida y apta para integrarse en apps de productividad sin backend.
- Indexación y búsqueda de archivos de audio: transcripciones en lote de grabaciones en inglés para alimentar motores de búsqueda o sistemas RAG sobre contenido hablado.
- Accesibilidad: generación de subtítulos en tiempo casi real para personas con discapacidad auditiva en entornos donde no hay conectividad.
- Prototipado e investigación en ASR: la separación en tres artefactos permite experimentar con la decodificación, las características log-mel o las puntuaciones de atención sin reentrenar el modelo completo.
- Filtrado y moderación de contenido hablado: transcripción previa para detectar términos sensibles en grabaciones, ejecutada localmente para evitar el envío de datos a terceros.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor únicamente verifica la paridad de tokens greedy con `generate` de Transformers sobre el audio `jfk.flac`, sin reportar métricas de WER ni comparativas numéricas.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; el repositorio pesa 0,1 GB y los pesos están en float16, por lo que la huella de memoria es muy reducida (del orden de decenas o pocos cientos de MB, sin cifra oficial).
- GPU recomendadas: hardware Apple con soporte de Core AI (chips de la familia Apple Silicon); no se indica compatibilidad con GPU NVIDIA o AMD.
- Cabe en GPU de consumo: sí, en la práctica cualquier equipo Apple moderno; no hay datos para GPUs de consumo x86.
- Opciones de despliegue: runtime Core AI de Apple; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| Whisper base.en Core AI (este) | no disponible (base) | 30 s de audio | en | MIT | `.aimodel` |
| openai/whisper-base.en | no disponible (base) | 30 s de audio | en | MIT | safetensors / PyTorch |
| openai/whisper-small.en | no disponible (small) | 30 s de audio | en | MIT | safetensors / PyTorch |
| openai/whisper-tiny.en | no disponible (tiny) | 30 s de audio | en | MIT | safetensors / PyTorch |

La comparación con `whisper-small.en` y `whisper-tiny.en` es cualitativa: la variante small ofrece mayor precisión a costa de más cómputo, y la tiny es más ligera pero menos precisa. No se dispone de cifras de WER ni de rendimiento comparado en la información proporcionada.

## Limitaciones y advertencias

- Solo reconoce inglés; el audio en otros idiomas producirá transcripciones incorrectas o alucinadas.
- Ventana fija de 30 segundos: audios más largos requieren segmentación manual o un wrapper que gestione el chunking.
- Riesgo de alucinación en segmentos con silencio, ruido o habla solapada, comportamiento conocido en la familia Whisper.
- Sesgos heredados del entrenamiento original de OpenAI; no se documentan en esta conversión.
- La licencia MIT permite uso comercial, pero el autor declara no estar afiliado a Apple ni a OpenAI.
- Dependencia del runtime Core AI de Apple: no es portable a otras plataformas sin reconversión.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta; sin validación comunitaria.
- No se documentan requisitos mínimos de versión del sistema operativo ni del runtime.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/kevinhermawan/whisper-base.en-fp16-CoreAI
- Modelo base: https://huggingface.co/openai/whisper-base.en
- Paper de Whisper: https://arxiv.org/abs/2212.04356
