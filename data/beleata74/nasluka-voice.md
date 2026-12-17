# beleata74/Nasluka-Voice

## Resumen

Nasluka Voice es un paquete de voz en búlgaro para Windows x64 que combina reconocimiento automático del habla (ASR) y síntesis de voz (TTS) en inferencia local sobre CPU. Lo publica el usuario beleata74 en Hugging Face y se presenta explícitamente como un despliegue de terceros de los modelos de Mony Dochev (bgmasr y bgmtts3), no como un entrenamiento nuevo. El repositorio ocupa 1,1 GB e incluye un runtime portable de Python 3.13, dependencias de voz y los pesos en formato ONNX.

La parte ASR utiliza las capas del codificador de audio de EmbeddingGemma 2 combinadas con los pesos publicados de ASR en búlgaro, descartando los pesos de visión y texto, el reescorado con modelo de lenguaje y la diarización de hablantes. La parte TTS genera voz mono a 24 kHz. El paquete está pensado para usarse con un cliente de voz compatible y no incluye juegos, configuración de cuenta, claves de servidor, historial de chat ni muestras de audio.

Su relevancia es práctica: ofrece una solución offline y empaquetada para aplicaciones de voz en búlgaro sobre Windows sin GPU, con verificación de integridad mediante metadatos firmados y listas de hashes SHA-256.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ASR: capas del codificador de audio de EmbeddingGemma 2 combinadas con pesos bgmasr; TTS: bgmtts3 (detalles internos no disponibles) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE segun la informacion disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en ONNX) |
| Idiomas soportados | búlgaro (bg) |
| Licencia | multiple: bgmasr y bgmtts3 MIT (© 2026 Mony Dochev); componentes de audio de EmbeddingGemma 2 Apache-2.0 (Google); runtime de Python y librerias de terceros con sus propias licencias |
| Formato de pesos | ONNX, empaquetado en `voice-v1.zip` junto con runtime Python 3.13 portable |
| Tamano del repositorio | 1,1 GB |
| Plataforma | Windows x64, inferencia en CPU |
| Salida TTS | voz mono a 24 kHz |

## Arquitectura y entrenamiento

No se trata de un modelo entrenado desde cero, sino de un despliegue de terceros que ensambla piezas existentes. El ASR combina las capas del codificador de audio de EmbeddingGemma 2 con los pesos publicados de bgmasr, omitiendo los pesos de visión y texto, el reescorado con modelo de lenguaje y la diarización de hablantes. El TTS corresponde a bgmtts3 y produce audio mono a 24 kHz. Los pesos se distribuyen en formato ONNX para ejecución en CPU.

El repositorio incluye `channel.json` con metadatos de release firmados (la clave pública de verificación está fijada en el cliente), `voice-v1.zip` con el runtime offline y los modelos (SHA-256 `ded1758027a3a306f22689d7452e83578a811fae9ae0dfe96b015090e7d84b74`) y `voice-v1.sha256` con el digest de cada fichero del runtime desempaquetado. No se dispone de datos sobre número de tokens de entrenamiento, composición del dataset ni técnicas de alineación como RLHF o DPO.

## Capacidades

- Reconocimiento automático del habla en búlgaro (ASR) en local.
- Síntesis de voz en búlgaro (TTS) con salida mono a 24 kHz.
- Ejecución completamente offline sobre CPU en Windows x64.
- Empaquetado portable con runtime Python 3.13 y dependencias incluidas.
- Verificación de integridad mediante metadatos firmados y hashes SHA-256.
- No incluye diarización de hablantes ni reescorado con modelo de lenguaje.
- No se documentan capacidades de tool calling, agentes, visión ni audio bidireccional.

## Casos de uso

- Dictado offline en aplicaciones de escritorio Windows: el ASR local transcribe voz en búlgaro sin conexión ni claves de servidor, adecuado para entornos con requisitos de privacidad.
- Lectura de texto en voz alta en herramientas internas: el TTS genera audio mono a 24 kHz para notificaciones, avisos o accesibilidad en búlgaro.
- Asistentes de escritorio para usuarios búlgaros: combinación de ASR y TTS en un único paquete portable con runtime incluido, sin dependencias externas de Python.
- Automatización de accesibilidad: transcripción y síntesis para personas con discapacidad visual o motora en equipos Windows sin GPU.
- Prototipado de interfaces conversacionales en búlgaro: uso del paquete como base para validar flujos de voz antes de invertir en infraestructura con GPU.
- Despliegue en equipos aislados o air-gapped: la verificación por hashes y metadatos firmados facilita la auditoría de integridad en entornos restringidos.
- Integración en clientes de voz compatibles: el paquete está diseñado para un cliente que consuma el runtime y los modelos incluidos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Inferencia en CPU: el paquete está empaquetado para inferencia en CPU en Windows x64; no se especifican requisitos mínimos de CPU.
- VRAM: no aplica según la documentación (ejecución en CPU); no se indica si existe ruta GPU.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Despliegue: runtime Python 3.13 portable incluido en `voice-v1.zip`, con pesos ONNX y dependencias de voz empaquetadas; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.
- Almacenamiento: el repositorio ocupa 1,1 GB; el runtime desempaquetado requiere espacio adicional no especificado.

## Comparativa con modelos similares

| Modelo | Tipo | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|
| Nasluka Voice (beleata74) | ASR + TTS empaquetado, ONNX, CPU, Windows | búlgaro | multiple (MIT + Apache-2.0 + terceros) | Hugging Face, 1,1 GB |
| bgmasr (monydochev) | ASR | búlgaro | MIT | Hugging Face |
| bgmtts3 (monydochev) | TTS | búlgaro | MIT | Hugging Face |
| EmbeddingGemma 2 (Google) | Modelo multimodal (solo componentes de audio retenidos aquí) | multilingüe | Apache-2.0 | Hugging Face |

Nasluka Voice no aporta un modelo nuevo, sino un empaquetado de bgmasr y bgmtts3 con componentes de audio de EmbeddingGemma 2 y un runtime portable para Windows. Frente a usar los modelos originales por separado, la ventaja es la integración y la verificación de integridad; la desventaja es la dependencia de un cliente de voz compatible y de la plataforma Windows x64. No se dispone de datos comparativos de rendimiento.

## Limitaciones y advertencias

- El reconocimiento puede confundir nombres y números, según advierte la propia model card.
- Solo soporta búlgaro; no hay capacidades multilingües documentadas.
- No incluye diarización de hablantes ni reescorado con modelo de lenguaje, lo que limita la precisión en audio complejo.
- La licencia es compuesta ("multiple"): bgmasr y bgmtts3 son MIT, los componentes de audio de EmbeddingGemma 2 son Apache-2.0 y el runtime de Python y las librerías de terceros tienen sus propias licencias; es necesario revisar cada LICENSE incluido antes de uso comercial.
- Depende de un cliente de voz compatible no incluido en el repositorio.
- Plataforma restringida a Windows x64 con inferencia en CPU; no se documenta soporte para Linux, macOS ni GPU.
- El repositorio tiene 0 descargas y 0 likes, sin evidencia pública de uso en producción.
- No se publican benchmarks ni métricas de latencia o throughput.
- El paquete no incluye muestras de audio, lo que dificulta evaluar la calidad de la voz sin ejecutarlo.

## Enlaces

- Hugging Face: https://huggingface.co/beleata74/Nasluka-Voice
- Licencias del paquete: https://huggingface.co/beleata74/Nasluka-Voice#licenses
- bgmasr (Mony Dochev): https://huggingface.co/monydochev/bgmasr
- bgmtts3 (Mony Dochev): https://huggingface.co/monydochev/bgmtts3
- EmbeddingGemma 2 (Google): https://huggingface.co/google/embeddinggemma-2
