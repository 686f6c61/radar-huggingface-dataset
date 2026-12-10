# kevinhermawan/whisper-medium.en-CoreAI

## Resumen

Whisper medium.en es un modelo de reconocimiento automático del habla (ASR) desarrollado originalmente por OpenAI y publicado en 2022 dentro del trabajo "Robust Speech Recognition via Large-Scale Weak Supervision". Esta ficha describe la conversión realizada por Kevin Hermawan al formato Core AI de Apple, que permite ejecutar el modelo de forma completamente local en dispositivos del ecosistema Apple. El modelo base es un transformer encoder-decoder con aproximadamente 769 millones de parámetros, entrenado sobre 680.000 horas de audio débilmente supervisado, y especializado exclusivamente en inglés.

La relevancia de esta conversión es práctica: transforma los pesos originales de PyTorch en tres artefactos (`features.aimodel`, `encoder.aimodel` y `decoder.aimodel`) que separan el cálculo de características log-mel, la codificación del audio y la decodificación autorregresiva. Los pesos del encoder y decoder están en float16, mientras que el modelo de características calcula en float32. El repositorio ocupa 1,5 GB y se distribuye bajo licencia MIT, lo que facilita su integración en aplicaciones de dictado, subtitulado o transcripción en local sin depender de servicios en la nube.

No obstante, conviene subrayar que se trata de una conversión de formato, no de un modelo nuevo: hereda íntegramente las capacidades y limitaciones del Whisper medium.en original de OpenAI. El autor verifica que los tokens greedy generados por los modelos convertidos coinciden con los de `generate` de Transformers sobre la grabación de prueba `jfk.flac`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Whisper), con preprocesado log-mel en modelo separado |
| Parametros totales | Aproximadamente 769 millones (heredados de openai/whisper-medium.en) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | Ventanas de audio de 30 segundos (entrada fija del modelo Whisper) |
| Tipos de cuantizacion | float16 en encoder y decoder; float32 en el modelo de características |
| Idiomas soportados | Ingles unicamente (variante .en) |
| Licencia | MIT (Copyright (c) 2022 OpenAI) |
| Formato de pesos | Core AI (`.aimodel`), mas `tokens.json` y `manifest.json` |
| Tamano del repositorio | 1,5 GB |
| Frecuencia de muestreo | 16 kHz mono |
| Modelo base | openai/whisper-medium.en (relacion: quantized) |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Whisper: un transformer encoder-decoder que recibe espectrogramas log-mel de 30 segundos y genera tokens de texto de forma autorregresiva. El modelo medium.en de OpenAI se entrenó sobre 680.000 horas de audio débilmente supervisado, con un enfoque multitarea que incluye transcripción, traducción al inglés y detección de actividad de voz, aunque esta variante `.en` está restringida al inglés. La conversión a Core AI divide el pipeline en tres componentes: un modelo de características que convierte 30 segundos de muestras a 16 kHz en características log-mel (calculando en float32), un encoder que produce las claves y valores de cross-attention de cada capa del decoder, y un decoder que recibe tokens y emite logits junto con las puntuaciones de cross-attention de las cabezas de alineación.

El autor no documenta un proceso de entrenamiento adicional ni fine-tuning: se trata de una conversión de pesos con verificación de equivalencia funcional. Los archivos `tokens.json` (bytes de cada token codificados en base64) y `manifest.json` (versión de formato, tokens especiales, idiomas y cabezas de alineación) completan el paquete necesario para la inferencia. La innovación técnica relevante aquí es la separación del cálculo de características y la exposición de las cabezas de alineación, que permiten obtener marcas temporales a nivel de palabra.

## Capacidades

- Transcripción de voz a texto en inglés con marcas temporales a nivel de palabra gracias a las cabezas de alineación expuestas en el decoder.
- Detección de actividad de voz y segmentación de audio en ventanas de 30 segundos.
- Ejecución completamente on-device en el ecosistema Apple mediante el formato Core AI, sin llamadas a red.
- Decodificación greedy verificada como equivalente a la de Transformers sobre la grabación de prueba `jfk.flac`.
- Gestión de tokens especiales (inicio de transcripción, idioma, timestamps) definidos en `manifest.json`.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso: es un modelo puramente ASR.
- No tiene capacidades de visión, audio generativo ni modo de razonamiento extendido.

## Casos de uso

- Dictado por voz en aplicaciones macOS e iOS: el modelo puede transcribir fragmentos de hasta 30 segundos en local, lo que permite construir interfaces de dictado sin enviar audio a servidores externos y con latencia baja al ejecutarse en el dispositivo.
- Subtitulado automático de vídeos en inglés: las cabezas de alineación permiten generar marcas temporales por palabra, adecuadas para exportar subtítulos SRT o VTT en herramientas de edición.
- Transcripción de reuniones y notas de voz: integrado en una app de productividad, el modelo convierte grabaciones cortas en texto editable, manteniendo la privacidad al no salir el audio del dispositivo.
- Accesibilidad: conversión de voz a texto para personas con discapacidad auditiva en entornos presenciales o en reproducción de contenido en inglés.
- Procesamiento por lotes de archivos de audio cortos: pipelines de archivística o investigación que necesiten transcribir colecciones de clips de hasta 30 segundos en máquinas Apple sin GPU dedicada.
- Prototipado de asistentes de voz: al exponer logits y puntuaciones de alineación, sirve como base para experimentar con decodificación personalizada o para comparar contra otras variantes de Whisper antes de pasar a producción.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo indica que los tokens greedy de los modelos convertidos coinciden con los de `generate` de Transformers sobre la grabación `jfk.flac`, lo que constituye una verificación de equivalencia funcional, no una evaluación de precisión (WER) ni de latencia.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; el repositorio ocupa 1,5 GB y los pesos del encoder y decoder están en float16, por lo que la huella en memoria es del orden de gigabytes, no de decenas de gigabytes.
- GPU recomendadas: no aplica en el sentido tradicional; el formato Core AI está pensado para la Neural Engine y la GPU integrada de los chips Apple (series M1, M2, M3, M4 y posteriores) y para dispositivos iPhone/iPad compatibles.
- Cabe en hardware de consumo: sí, al estar diseñado para ejecución on-device en equipos Apple; no se documentan requisitos para GPU NVIDIA.
- Opciones de despliegue: Core AI de Apple; para el modelo original de OpenAI existen alternativas como Transformers, faster-whisper, whisper.cpp, Ollama y vLLM (estas dos últimas con soporte variable para Whisper), pero no se garantiza su compatibilidad con los archivos `.aimodel` de esta conversión.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto de audio | Idiomas | Licencia | Formato / disponibilidad |
|---|---|---|---|---|---|
| kevinhermawan/whisper-medium.en-CoreAI | ~769 M | 30 s | Ingles | MIT | Core AI (`.aimodel`) |
| openai/whisper-medium.en | ~769 M | 30 s | Ingles | MIT | PyTorch / safetensors en Hugging Face |
| openai/whisper-small.en | ~244 M | 30 s | Ingles | MIT | PyTorch / safetensors en Hugging Face |
| openai/whisper-large-v3 | ~1.550 M | 30 s | Multilingue | MIT | PyTorch / safetensors en Hugging Face |

La comparación con whisper-small.en y whisper-large-v3 es orientativa: no se dispone de datos de WER ni de latencia en la información proporcionada para establecer diferencias cuantitativas de rendimiento entre ellos y esta conversión.

## Limitaciones y advertencias

- Solo admite inglés; no transcribe ni traduce otros idiomas.
- Ventana de entrada fija de 30 segundos: audios más largos requieren segmentación externa y gestión de solapamientos.
- Riesgo de alucinación conocido en Whisper, especialmente en silencios, ruido o audio musical; conviene aplicar detección de actividad de voz y filtros posteriores.
- Sesgos heredados del entrenamiento con datos débilmente supervisados de internet, con posible peor rendimiento en acentos no representados, audio con ruido o habla no nativa.
- No es un modelo conversacional ni de razonamiento: no soporta tool calling, agentes ni instrucciones en lenguaje natural.
- La licencia MIT permite uso comercial, pero el autor declara no estar afiliado a Apple ni a OpenAI; el uso de marcas y nombres de producto queda sujeto a sus propietarios.
- Al ser una conversión, cualquier cambio en el formato Core AI o en el soporte de Apple puede afectar a la compatibilidad; no se documenta una estrategia de mantenimiento.
- No se han publicado métricas de precisión ni de latencia específicas de esta conversión, por lo que la evaluación en producción debe hacerse con datos propios.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/kevinhermawan/whisper-medium.en-CoreAI
- Modelo base: https://huggingface.co/openai/whisper-medium.en
- Paper de Whisper: https://arxiv.org/abs/2212.04356
