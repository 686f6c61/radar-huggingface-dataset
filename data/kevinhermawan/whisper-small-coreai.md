# kevinhermawan/whisper-small-CoreAI

## Resumen

Whisper small CoreAI es una conversión del modelo de reconocimiento automático del habla Whisper small de OpenAI al formato CoreAI de Apple, orientada a la inferencia en dispositivo (on-device). El trabajo lo firma Kevin Hermawan, que no mantiene vínculo con Apple ni con OpenAI, y el resultado se distribuye con licencia MIT heredada del modelo original. El repositorio pesa 0,5 GB y contiene los pesos troceados en tres artefactos (features, encoder y decoder) junto con los metadatos de tokenización y decodificación.

El modelo resuelve el problema de ejecutar ASR multilingüe sin depender de la nube: al estar empaquetado para CoreAI, puede desplegarse en el stack de Apple (Core ML y derivados) sobre hardware de la compañía, manteniendo la arquitectura transformer encoder-decoder original de Whisper small. Conserva la cobertura de 99 idiomas del modelo base y la ventana de audio de 30 segundos por inferencia, lo que lo hace útil para transcripción local, subtitulado y dictado en aplicaciones de escritorio y móviles.

Su relevancia actual es doble: por un lado, demuestra un flujo de conversión reproducible de Whisper a un formato propietario de despliegue; por otro, ofrece una alternativa ligera (frente a variantes medium o large) para entornos con recursos limitados. No obstante, el repositorio no publica métricas de precisión propias ni datos de entrenamiento adicionales, por lo que su evaluación debe apoyarse en las cifras del Whisper small original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Whisper), convertido a formato CoreAI |
| Parametros totales | no disponible (el modelo base Whisper small ronda los 244 M, dato no confirmado en la informacion proporcionada) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 30 segundos de audio por inferencia; contexto de texto no disponible |
| Tipos de cuantizacion | Pesos encoder y decoder en float16; el modelo de features calcula en float32 |
| Idiomas soportados | 99 idiomas, entre ellos es, en, fr, de, it, pt, ca, gl, eu, zh, ja, ar, hi, ru |
| Licencia | MIT (Copyright (c) 2022 OpenAI) |
| Formato de pesos | Artefactos CoreAI: `features.aimodel`, `encoder.aimodel`, `decoder.aimodel`, mas `tokens.json` y `manifest.json` |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Whisper small de OpenAI: un transformer encoder-decoder entrenado con supervisión débil a gran escala sobre pares audio-transcripción, según el paper "Robust Speech Recognition via Large-Scale Weak Supervision" (Radford et al., 2022). El encoder procesa log-mel spectrograms de 30 segundos y 16 kHz mono, y el decoder genera tokens autorregresivamente con atención cruzada sobre las claves y valores del encoder. La conversión a CoreAI separa el pipeline en tres módulos: `features.aimodel` (cálculo de log-mel en float32), `encoder.aimodel` (salida de claves y valores de atención cruzada por capa) y `decoder.aimodel` (logits y puntuaciones de atención de las cabezas de alineación).

No se dispone de información sobre datos de entrenamiento adicionales, número de tokens, composición del dataset ni procesos de RLHF o DPO en la información proporcionada; el autor solo documenta la conversión, no un reentrenamiento. La innovación técnica destacable es la verificación de equivalencia: en la grabación de prueba `jfk.flac` de OpenAI, los tokens greedy generados por los modelos convertidos coinciden con los de `generate` de Transformers. Los pesos del encoder y decoder están en float16, mientras que el cálculo de features se mantiene en float32 para preservar precisión.

## Capacidades

- Reconocimiento automático del habla multilingüe en 99 idiomas, con detección de idioma incluida en el manifiesto de decodificación.
- Transcripción de audio de hasta 30 segundos por inferencia, con segmentación necesaria para audios más largos.
- Salida de logits y puntuaciones de atención de las cabezas de alineación, lo que permite marcas de tiempo a nivel de palabra.
- Ejecución en dispositivo (on-device) sin conexión a red, gracias al empaquetado CoreAI.
- Inferencia en float16 para encoder y decoder, con features en float32.
- No se documenta soporte de tool calling, function calling, agentes ni razonamiento multi-paso; es un modelo exclusivamente de ASR.
- No se documentan capacidades de visión, audio generativo ni modo thinking.

## Casos de uso

- Dictado local en aplicaciones macOS e iOS: el modelo se integra como módulo CoreAI y transcribe voz a texto sin enviar audio a servidores, aprovechando la ventana de 30 segundos por segmento.
- Subtitulado automático de vídeo: combinando la salida del decoder con las puntuaciones de las cabezas de alineación se obtienen marcas de tiempo por palabra, útiles para generar subtítulos SRT o VTT.
- Transcripción de reuniones y notas de voz: para audios largos se trocea el audio en segmentos de 30 segundos y se encadenan las inferencias, manteniendo la cobertura multilingüe del modelo base.
- Accesibilidad: conversión de voz a texto en tiempo real para personas con discapacidad auditiva en aplicaciones de escritorio, con la ventaja de no requerir conectividad.
- Procesamiento por lotes de archivos de audio en pipelines locales: al ser un modelo pequeño (0,5 GB de repo) puede ejecutarse en máquinas de desarrollo sin GPU dedicada, sirviendo para indexar archivos de audio o generar transcripciones masivas.
- Investigación en ASR multilingüe: el repositorio permite comparar la equivalencia numérica entre la implementación CoreAI y Transformers, útil para validar conversiones de formato en proyectos de despliegue.
- Aplicaciones de privacidad estricta: entornos donde el audio no puede salir del dispositivo, como sanidad o legal, se benefician de la inferencia local con licencia MIT.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor solo documenta la equivalencia de tokens greedy con Transformers en `jfk.flac`, sin cifras de WER, latencia ni throughput.

## Requisitos de hardware

- VRAM estimada: no disponible con precisión; el repo ocupa 0,5 GB y los pesos encoder/decoder están en float16, por lo que la huella en memoria es del orden de cientos de MB, aunque no se confirma.
- GPU recomendadas: no disponible; al ser un formato CoreAI, el despliegue objetivo es hardware Apple (Apple Silicon y dispositivos iOS/iPadOS), no GPU NVIDIA.
- Compatibilidad con GPU de consumo: no se documenta soporte para RTX 4090 u otras GPU de consumo; el formato `.aimodel` no es directamente ejecutable en CUDA.
- Opciones de despliegue: exclusivamente el stack CoreAI de Apple; no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no soportan este formato.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto de audio | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| kevinhermawan/whisper-small-CoreAI | no disponible (base ~244 M) | 30 s | 99 | MIT | CoreAI |
| openai/whisper-small | ~244 M | 30 s | 99 | MIT | safetensors / PyTorch |
| openai/whisper-base | ~74 M | 30 s | 99 | MIT | safetensors / PyTorch |
| openai/whisper-medium | ~769 M | 30 s | 99 | MIT | safetensors / PyTorch |

La comparativa se limita a variantes de la misma familia, ya que no se dispone de datos de rendimiento del modelo convertido. Frente a whisper-small original, la diferencia principal es el formato de despliegue (CoreAI frente a PyTorch) y la separación en tres módulos; frente a whisper-base y whisper-medium, el compromiso es el habitual de la familia: menor precisión que medium y mayor que base, con un tamaño intermedio.

## Limitaciones y advertencias

- No se han publicado métricas de precisión (WER) del modelo convertido; la única validación documentada es la coincidencia de tokens greedy en una grabación de prueba.
- Ventana fija de 30 segundos por inferencia: audios más largos requieren segmentación manual y pueden producir errores en las fronteras.
- Posibles sesgos heredados del entrenamiento de Whisper small, no documentados en esta ficha.
- Riesgo de alucinación en audio con ruido, silencios largos o música, comportamiento conocido en la familia Whisper y no evaluado aquí.
- El formato CoreAI limita el despliegue al ecosistema Apple; no es portable a CUDA, ROCm ni a frameworks de inferencia habituales.
- Aunque la licencia es MIT y permite uso comercial, el autor declara no estar afiliado a Apple ni a OpenAI; el uso de marcas y nombres de producto queda sujeto a sus titulares.
- El modelo no incorpora capacidades de razonamiento, tool calling ni agentes; su uso está restringido a ASR.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia de uso en producción.

## Enlaces

- Hugging Face: https://huggingface.co/kevinhermawan/whisper-small-CoreAI
- Modelo base: https://huggingface.co/openai/whisper-small
- Paper de Whisper: https://arxiv.org/abs/2212.04356
- Repositorio oficial de OpenAI Whisper: https://github.com/openai/whisper
