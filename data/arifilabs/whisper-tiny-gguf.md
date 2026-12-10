# ArifiLabs/Whisper-Tiny-GGUF

## Resumen

Whisper-Tiny-GGUF es una conversión al formato GGUF del modelo openai/whisper-tiny, publicada por ArifiLabs para su motor de inferencia en C++ llama-voice.cpp. Se trata de un modelo de reconocimiento automático del habla (ASR) y traducción de voz, diseñado para ejecutarse en entornos con recursos muy limitados: placas SBC de 2 a 4 GB de RAM, contenedores Docker sin Python y sistemas embebidos. El objetivo es ofrecer transcripción local y privada sin dependencias de Python ni servicios en la nube.

El modelo hereda la arquitectura encoder-decoder transformer de Whisper Tiny, con 37.776.720 parámetros totales, y se distribuye en tres cuantizaciones (Q5_0, Q8_0 y F16) que ocupan entre 36,9 MiB y 75,4 MiB. Su principal atractivo es el tamaño reducido: la variante Q5_0 cabe en menos de 40 MiB y permite transcripción multilingüe en CPU pura, algo relevante para despliegues de borde y aplicaciones de privacidad estricta.

La relevancia actual radica en la combinación de licencia MIT, soporte para 99 idiomas en la descripción del autor y exportación de subtítulos con marcas de tiempo en formato SRT y VTT. No obstante, el propio autor recomienda un modelo alternativo (Cohere-Transcribe-2.0-Nano-GGUF) para los 14 idiomas principales cuando se prioriza la precisión, lo que sitúa a Whisper-Tiny-GGUF como una opción de arranque o de recursos extremadamente restringidos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Whisper Tiny) |
| Parametros totales | 37.776.720 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q5_0, Q8_0, F16 |
| Idiomas soportados | en, es, fr, de, it, pt, zh, ja, ko, ar, hi, ru (12 declarados en la model card; el autor menciona 99 idiomas en la descripcion) |
| Licencia | MIT |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

El modelo es una conversión directa de openai/whisper-tiny, un transformer encoder-decoder entrenado por OpenAI para ASR y traducción de voz. Whisper Tiny es la variante más pequeña de la familia Whisper y emplea un encoder que procesa espectrogramas mel y un decoder autorregresivo que genera tokens de texto. La conversión a GGUF la realiza ArifiLabs para su motor llama-voice.cpp, basado en ggml y escrito en C++20, lo que elimina la dependencia de Python y de PyTorch en tiempo de inferencia.

No se dispone de información sobre el número exacto de tokens de entrenamiento, la composición del dataset ni si hubo etapas de RLHF o DPO en esta conversión; esos datos corresponden al modelo original de OpenAI y no se detallan en la información proporcionada. La innovación principal de esta publicación no es arquitectónica sino de empaquetado: cuantizaciones Q5_0 y Q8_0 que reducen el modelo a decenas de MiB manteniendo la funcionalidad de transcripción y marcas de tiempo.

## Capacidades

- Reconocimiento automático del habla (ASR) en múltiples idiomas, con 12 idiomas declarados explícitamente en la model card.
- Traducción de voz a texto (la descripción del autor menciona transcripción y traducción).
- Exportación de subtítulos con marcas de tiempo en formato SRT y VTT.
- Ejecución en CPU pura sin Python, mediante el binario llama-voice-cli.
- Funcionamiento offline y local, adecuado para escenarios de privacidad.
- No se documenta soporte de tool calling, function calling ni razonamiento multi-paso.
- No se documentan capacidades de visión, audio generativo ni modo de razonamiento extendido.

## Casos de uso

- Transcripción local en placas SBC: en una Raspberry Pi o placa similar con 2 a 4 GB de RAM, el modelo Q5_0 (36,9 MiB) permite convertir notas de voz o grabaciones cortas a texto sin conexión a Internet, usando el binario llama-voice-cli.
- Generación de subtítulos para vídeo: el modelo exporta directamente archivos SRT y VTT con marcas de tiempo, lo que facilita subtitular contenido en pipelines de postproducción sin depender de servicios en la nube.
- Contenedores Docker sin Python: al ser un binario C++ con pesos GGUF, se puede integrar en imágenes mínimas (por ejemplo, Alpine) para servicios de transcripción ligeros en entornos de borde.
- Prototipado rápido de aplicaciones de voz: sirve como modelo de arranque para validar una arquitectura de ASR antes de migrar a un modelo de mayor precisión como Cohere-Transcribe-2.0-Nano-GGUF.
- Privacidad y cumplimiento: en sectores con requisitos estrictos de residencia de datos (sanidad, legal), la inferencia totalmente local evita enviar audio a terceros.
- Automatización de actas y notas en dispositivos de bajo consumo: transcripción de reuniones cortas o dictados en equipos sin GPU, aceptando la menor precisión inherente a Whisper Tiny.
- Traducción de voz básica: para contenidos en los idiomas soportados, el modelo puede generar texto traducido en escenarios de baja exigencia de calidad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica en el caso principal, ya que el modelo está pensado para CPU; en GPU, el peso del modelo es inferior a 100 MiB en todas las cuantizaciones.
- GPU recomendadas: no se especifican; cualquier GPU con soporte ggml podría ejecutarlo, pero el caso de uso declarado es CPU.
- Cabe en GPU de consumo: sí, con margen amplio, dado que el archivo Q5_0 ocupa 36,9 MiB.
- Cabe en placas SBC: sí, el autor indica que funciona en equipos de 2 a 4 GB de RAM.
- Opciones de despliegue: llama-voice-cli (motor propio de ArifiLabs basado en ggml); no se documenta soporte explícito de vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles; el autor menciona 39,5x en tiempo real para el modelo alternativo Cohere-Transcribe-2.0-Nano-GGUF, pero no aporta cifras para Whisper-Tiny-GGUF.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato | Notas |
|---|---|---|---|---|---|---|
| ArifiLabs/Whisper-Tiny-GGUF | 37,8 M | No disponible | 12 declarados (99 según autor) | MIT | GGUF | 36,9 MiB en Q5_0; pensado para CPU y SBC |
| openai/whisper-tiny | 37,8 M | No disponible | 99 | MIT | Safetensors/PyTorch | Modelo original; requiere Python y PyTorch |
| ArifiLabs/Cohere-Transcribe-2.0-Nano-GGUF | No disponible | No disponible | 14 principales | No disponible | GGUF | 273 MiB en Q4_K; 39,5x tiempo real en CPU; recomendado por el autor para mayor precisión |

## Limitaciones y advertencias

- Precisión limitada: al derivar de Whisper Tiny, la calidad de transcripción es inferior a la de modelos más grandes; el propio autor recomienda una alternativa para los 14 idiomas principales.
- Riesgo de alucinación: los modelos Whisper pueden generar texto plausible en segmentos con silencio o ruido; conviene validar las transcripciones en producción.
- Cobertura de idiomas ambigua: la model card declara 12 idiomas, mientras que la descripción menciona 99; no se especifica el rendimiento por idioma.
- Longitud de contexto no documentada: no se indica la duración máxima de audio procesable por segmento.
- Sesgos: no se documentan evaluaciones de sesgo; al heredar el entrenamiento de Whisper, pueden persistir sesgos del dataset original.
- Restricciones de licencia: licencia MIT, lo que permite uso comercial, pero se debe conservar el aviso de copyright correspondiente.
- Ecosistema limitado: el despliegue está orientado al motor llama-voice.cpp de ArifiLabs; no se confirma compatibilidad con otras herramientas GGUF habituales.
- Madurez: el repositorio registra 0 descargas y 0 likes en el momento de la consulta, por lo que la validación comunitaria es inexistente.

## Enlaces

- Hugging Face: https://huggingface.co/ArifiLabs/Whisper-Tiny-GGUF
- Modelo base: https://huggingface.co/openai/whisper-tiny
- Motor de inferencia: https://github.com/ArifiLabs/llama-voice.cpp
- Modelo alternativo de mayor precisión: https://huggingface.co/ArifiLabs/Cohere-Transcribe-2.0-Nano-GGUF
- Bundle integral de voz: https://huggingface.co/ArifiLabs/llama-voice-gguf
