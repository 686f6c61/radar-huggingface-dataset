# BachDaThan/ViZipVoice-ONNX-INT8

## Resumen

ViZipVoice ONNX INT8 es un paquete de síntesis de voz (text-to-speech) en vietnamita, derivado del modelo `contextboxai/ViZipvoice` y exportado a ONNX con cuantización INT8 por el usuario BachDaThan. El objetivo del paquete es la inferencia en entornos con recursos limitados, específicamente CPU ARM64 en Android, e incluye 30 voces de referencia en vietnamita dentro del directorio `voices/`.

El repositorio agrupa dos variantes de exportación (`fm_decoder.int8.onnx` y `fm_decoder_int8.int8.onnx`, así como `text_encoder.int8.onnx` y `text_encoder_int8.int8.onnx`), junto con `tokens.txt`, `config.json` y `model.json`. El pesado de los dos ficheros del decoder ronda los 123,8 MB cada uno, lo que da un tamaño total de repositorio de 0,3 GB.

Su relevancia radica en que permite desplegar un sistema TTS vietnamita bajo licencia Apache 2.0 en dispositivos móviles o CPUs sin GPU, reduciendo el coste de inferencia frente a los pesos originales en punto flotante. No se trata de un modelo entrenado desde cero, sino de una reempaquetación con fines de portabilidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (basado en ZipVoice, componentes text encoder y flow-matching decoder) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | INT8 (exportación ONNX) |
| Idiomas soportados | vietnamita (vi) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (int8), con config.json, model.json y tokens.txt |

## Arquitectura y entrenamiento

El modelo original `contextboxai/ViZipvoice` sigue el esquema ZipVoice, un sistema TTS que combina un codificador de texto y un decodificador basado en flow matching. En este repositorio se distribuyen los dos componentes exportados a ONNX y cuantizados a INT8: `text_encoder.int8.onnx` (5,3 MB) y `fm_decoder.int8.onnx` (123,8 MB), además de variantes con el sufijo `_int8.int8.onnx`.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni el uso de técnicas de alineamiento como RLHF o DPO en la model card proporcionada. La única información de entrenamiento implícita es la del modelo base, que está orientado a vietnamita y se distribuye bajo Apache 2.0. La innovación destacable de este repositorio es la exportación a ONNX con cuantización INT8 para ejecución en CPU ARM64 Android, que reduce el tamaño de los pesos y facilita el despliegue en dispositivos sin GPU.

## Capacidades

- Síntesis de voz en vietnamita a partir de texto.
- Clonación o selección de voz mediante las 30 muestras incluidas en `voices/`.
- Inferencia en CPU ARM64 con modelos cuantizados a INT8.
- Ejecución mediante ONNX Runtime en entornos Android o servidores sin GPU.
- No se especifica soporte de tool calling, agentes, visión ni audio de entrada.
- No se especifica modo de razonamiento explícito ni etiquetas think en la model card.

## Casos de uso

- Aplicaciones móviles Android con lectura de texto en vietnamita: el paquete ONNX INT8 puede integrarse en una app que convierta notificaciones o artículos en audio, aprovechando que está optimizado para CPU ARM64.
- Sistemas de accesibilidad en vietnamita: lectura en voz alta de contenidos para usuarios con discapacidad visual en dispositivos de gama media sin GPU.
- Atención al cliente con respuestas de voz en vietnamita: generación de mensajes de audio personalizados a partir de plantillas de texto, usando una de las 30 voces de referencia.
- Generación de audiolibros o podcast cortos en vietnamita: conversión por lotes de texto a audio con una voz coherente y sin dependencia de servicios en la nube.
- Integración en asistentes de voz embebidos: síntesis en el dispositivo para comandos y respuestas cortas, reduciendo la latencia de red y la dependencia de APIs externas.
- Prototipado de sistemas TTS en vietnamita: uso del paquete ONNX como base para experimentar con voces y pipelines ligeros en entornos de desarrollo con CPU.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica GPU GRAM; el paquete está orientado a CPU. En GPU sería necesario el soporte de ONNX Runtime con CUDA, no indicado en la model card.
- GPU recomendadas: no disponibles; el destino declarado es CPU ARM64 Android.
- Cabe en consumer GPU: no se especifica; el uso previsto es CPU, por lo que no requiere GPU.
- Opciones de despliegue: ONNX Runtime (entorno principal), integración en `vinext-voice` para Android; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la documentación proporcionada.

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ViZipVoice ONNX INT8 | no disponible | no disponible | no disponible | Apache 2.0 | Hugging Face |
| Alternativas similares | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Solo soporta vietnamita; no se indica cobertura multilingüe.
- No hay datos de sesgos, robustez ni tasas de alucinación o errores de pronunciación.
- La cuantización INT8 puede degradar la calidad acústica frente a los pesos originales en punto flotante.
- El repositorio tiene 0 descargas y 0 likes, por lo que no hay validación comunitaria ni evidencia pública de uso en producción.
- La licencia Apache 2.0 permite uso comercial, pero debe conservarse el archivo LICENSE y el NOTICE incluidos en el repositorio.
- No se especifican requisitos exactos de memoria, latencia ni compatibilidad con versiones concretas de ONNX Runtime, lo que dificulta la planificación de despliegues.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/BachDaThan/ViZipVoice-ONNX-INT8
- Modelo base: https://huggingface.co/contextboxai/ViZipvoice
- Repositorio de integración mencionado: `vinext-voice` (sin URL directa en la información proporcionada)
- Paper, blog o demo: no disponibles
