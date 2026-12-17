# mimaapp/translate-models

## Resumen

`mimaapp/translate-models` no es un modelo único, sino un repositorio espejo que agrupa los artefactos de inferencia en dispositivo (on-device) que utiliza la aplicación Android Translate (`com.mimaapp.translate`), un traductor de voz offline para dos personas que comparten un mismo teléfono. El paquete reúne tres componentes diferenciados: un modelo de reconocimiento de voz Parakeet TDT 0.6B v3 de NVIDIA cuantizado a q8_0 en formato ggml, un detector de actividad de voz Silero VAD v5.1.2 y un extractor de embeddings de hablante ReDimNet2 B3 exportado a ONNX.

El propósito del repositorio es la autosuficiencia de la aplicación: los pesos se alojan aquí para que el cliente Android no dependa de repositorios de terceros. Los ficheros ggml son copias idénticas byte a byte de los originales de `ggml-org`, mientras que el ONNX de ReDimNet2 es una exportación propia de los pesos originales de Palabra.ai sin modificar. El conjunto ocupa aproximadamente 0,7 GB y cada componente conserva su licencia original (CC-BY-4.0, MIT y MIT respectivamente).

Es relevante para desarrolladores que necesiten una cadena completa de traducción de voz sin conexión en dispositivos móviles: reconocimiento de voz, segmentación por VAD y diarización de dos hablantes, todo ejecutable localmente sin enviar audio a servidores externos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Conjunto de tres modelos: Parakeet TDT (transducer ASR), Silero VAD (detección de actividad de voz) y ReDimNet2 B3 (red de embeddings de hablante) |
| Parametros totales | 0,6B en Parakeet TDT 0.6B v3; no disponible para Silero VAD y ReDimNet2 B3 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | q8_0 (para Parakeet en ggml); no disponible para los otros dos |
| Idiomas soportados | Multilingüe (según metadatos); lista concreta de idiomas no disponible |
| Licencia | CC-BY-4.0 (Parakeet), MIT (Silero VAD), MIT (ReDimNet2) |
| Formato de pesos | ggml (`.bin`) para Parakeet y Silero VAD; ONNX para ReDimNet2 |

## Arquitectura y entrenamiento

El componente principal es Parakeet TDT 0.6B v3 de NVIDIA, un modelo de reconocimiento de voz basado en arquitectura transducer (Token-and-Duration Transducer, TDT), con 600 millones de parámetros. En este repositorio aparece convertido a formato ggml y cuantizado a q8_0 por `ggml-org`, sin cambios posteriores según la model card. No se documentan en la información disponible los detalles del entrenamiento original (número de tokens, composición del dataset, uso de RLHF o técnicas de aumento de datos).

Los otros dos componentes cumplen funciones auxiliares en el pipeline: Silero VAD v5.1.2 detecta segmentos con voz para evitar procesar silencio y reducir cómputo, y ReDimNet2 B3 recibe la forma de onda bruta a 16 kHz y produce un embedding de hablante que la aplicación usa para distinguir entre las dos personas que comparten el teléfono. ReDimNet2 es una exportación a ONNX de los pesos originales de Palabra.ai, sin modificación de pesos.

## Capacidades

- Reconocimiento automático de voz (ASR) multilingüe mediante Parakeet TDT 0.6B v3, en formato ggml cuantizado q8_0.
- Detección de actividad de voz (VAD) con Silero VAD v5.1.2 para segmentar audio y filtrar silencios.
- Extracción de embeddings de hablante con ReDimNet2 B3 a partir de audio bruto a 16 kHz, orientada a diarización de dos hablantes.
- Ejecución completamente offline en dispositivo, sin envío de audio a servidores externos.
- Integración con el ecosistema `whisper.cpp` / ggml para los ficheros `.bin`.
- Traducción de voz en el contexto de la aplicación Android Translate (el repositorio aloja los modelos de reconocimiento y diarización; la model card no detalla el componente de traducción textual).
- No se documentan capacidades de tool calling, agentes, visión, audio generativo ni modo de razonamiento extendido.

## Casos de uso

- Traducción de voz offline en Android: la aplicación Translate integra Parakeet TDT para transcribir el habla de cada interlocutor en el dispositivo y Silero VAD para segmentar las intervenciones, sin conexión a red y sin enviar audio fuera del teléfono.
- Diarización de dos hablantes en un único dispositivo: ReDimNet2 B3 genera embeddings de hablante a partir de la forma de onda a 16 kHz, permitiendo que la aplicación asocie cada segmento transcrito a una de las dos personas que comparten el teléfono.
- Aplicaciones de accesibilidad para personas con discapacidad auditiva: transcripción en tiempo real de conversaciones presenciales en el propio móvil, aprovechando que todo el pipeline es local y no depende de servicios en la nube.
- Herramientas de campo sin conectividad: escenarios como viajes, zonas rurales o entornos con conectividad intermitente donde se requiere transcripción y traducción de voz sin acceso a internet.
- Prototipado de pipelines ASR + VAD + diarización con `whisper.cpp`/ggml: los ficheros `.bin` son compatibles con el ecosistema ggml, lo que permite reutilizarlos en aplicaciones de escritorio o embebidas que ya usan esa pila.
- Investigación sobre modelos compactos en dispositivo: el conjunto sirve como referencia reproducible (con checksums SHA-256 publicados) para evaluar ASR de 0,6B parámetros cuantizado a q8_0 en hardware móvil.
- Integración en aplicaciones de notas de voz con separación de interlocutores: combinar VAD, ASR y embeddings de hablante para transcribir reuniones o entrevistas de dos personas y etiquetar quién habla en cada turno.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita. El repositorio completo ocupa aproximadamente 0,7 GB, por lo que el conjunto de pesos cabe holgadamente en memoria de un dispositivo móvil moderno; el desglose por componente no se detalla en la model card.
- GPU recomendadas: no disponible. El destino declarado es un teléfono Android, con ejecución en CPU/GPU/NPU del dispositivo; no se especifican modelos de GPU de servidor.
- Cabe en GPU de consumo: sí, por tamaño (0,7 GB de pesos totales), aunque no se documentan requisitos concretos ni pruebas en GPUs de consumo como RTX 4090.
- Opciones de despliegue: `whisper.cpp` / ggml para los ficheros `.bin` (Parakeet y Silero VAD), y runtime ONNX para `redimnet2-b3.onnx`. No se mencionan vLLM, Ollama ni TGI, que no son aplicables a este tipo de artefactos.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| mimaapp/translate-models (conjunto) | 0,6B (Parakeet) + VAD + ReDimNet2 B3 | No disponible | No disponible | CC-BY-4.0 + MIT + MIT | Hugging Face (espejo) |
| nvidia/parakeet-tdt-0.6b-v3 | 0,6B | No disponible | No disponible en la información proporcionada | CC-BY-4.0 | Hugging Face |
| ggml-org/parakeet-GGUF | 0,6B (q8_0) | No disponible | No disponible en la información proporcionada | CC-BY-4.0 | Hugging Face |
| Silero VAD v5.1.2 | No disponible | No disponible | No disponible en la información proporcionada | MIT | GitHub / Hugging Face |
| PalabraAI/redimnet2 (B3) | No disponible | No disponible | No disponible en la información proporcionada | MIT | GitHub |

La diferencia clave de `mimaapp/translate-models` frente a los originales es que empaqueta en un único repositorio los tres artefactos necesarios para el pipeline de la aplicación Android, con checksums publicados y una exportación ONNX propia de ReDimNet2. Los modelos subyacentes son idénticos a los originales en pesos.

## Limitaciones y advertencias

- El repositorio es un espejo de artefactos para una aplicación concreta, no un modelo entrenado por `mimaapp`; los pesos de Parakeet y Silero VAD son copias sin cambios de `ggml-org` y el ONNX de ReDimNet2 es una exportación sin modificación de pesos.
- Cada fichero tiene su propia licencia (CC-BY-4.0 para Parakeet, MIT para Silero VAD y ReDimNet2); es obligatorio respetar la atribución y los términos de cada una por separado en uso comercial.
- La model card no documenta la lista concreta de idiomas soportados ni métricas de calidad por idioma, pese a la etiqueta `multilingual`.
- No se publican benchmarks de precisión (WER, DER, etc.) ni latencias; no es posible evaluar el rendimiento real a partir de la información disponible.
- El componente de traducción textual que da nombre a la aplicación no está detallado en la model card; el repositorio aloja reconocimiento de voz, VAD y diarización.
- ReDimNet2 está orientado a distinguir dos hablantes en el contexto de la aplicación; no se documenta su comportamiento en escenarios con más interlocutores o con solapamiento de voz.
- No se especifican requisitos mínimos de hardware móvil (RAM, versión de Android, aceleración por NPU) para ejecutar el conjunto.
- Riesgo de alucinación y sesgos: no documentados en la información disponible; al tratarse de un pipeline ASR + VAD + diarización, los errores típicos serían transcripciones incorrectas y asignaciones erróneas de hablante, pero no hay datos publicados al respecto.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/mimaapp/translate-models
- Parakeet TDT 0.6B v3 (NVIDIA): https://huggingface.co/nvidia/parakeet-tdt-0.6b-v3
- Conversión GGUF de Parakeet: https://huggingface.co/ggml-org/parakeet-GGUF
- Silero VAD (conversión ggml): https://huggingface.co/ggml-org/whisper-vad
- Silero VAD (código original): https://github.com/snakers4/silero-vad
- ReDimNet2 (Palabra.ai): https://github.com/PalabraAI/redimnet2
- Licencia MIT de ReDimNet2: https://github.com/PalabraAI/redimnet2/blob/main/LICENSE
- Licencia CC-BY-4.0: https://creativecommons.org/licenses/by/4.0/
- Licencia MIT: https://opensource.org/licenses/MIT
