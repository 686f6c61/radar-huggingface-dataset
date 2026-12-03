# icebit-app/nordlyd-asr-qwen17b-dec26preview-gguf

## Resumen

Nordlyd Qwen 1.7B — December 2026 preview es un modelo de reconocimiento automático del habla (ASR) desarrollado por la Biblioteca Nacional de Noruega (Nasjonalbiblioteket, NbAiLab), especializado en las dos variantes escritas del noruego: bokmål y nynorsk. Esta ficha describe la conversión a formato GGUF realizada por el usuario icebit-app para su uso con transcribe.cpp, el motor de inferencia empleado por Skald, una aplicación noruega de dictado. El modelo original se distribuye en BF16 y esta versión añade un archivo cuantizado Q8_0.

El modelo se construye sobre la arquitectura Qwen3-ASR 1.7B del equipo Qwen de Alibaba, con 2.038.078.608 parámetros totales (aproximadamente 2,04 mil millones). Su relevancia radica en que cubre una laguna importante: la mayoría de modelos ASR multilingües tratan el noruego de forma marginal, mientras que este está entrenado y evaluado específicamente sobre bokmål y nynorsk, incluyendo soporte de palabras clave en el contexto del sistema y prefijos de idioma explícitos.

La conversión GGUF no modifica los pesos ni el entrenamiento, solo el formato: renombra tensores para transcribe.cpp y añade el banco de filtros mel y la ventana. El modelo base es un preview privado, accesible solo mediante solicitud a la Biblioteca Nacional, por lo que esta versión GGUF es la vía práctica para probarlo con herramientas de código abierto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3-ASR 1.7B (transformer encoder-decoder para ASR, base de Alibaba Qwen) |
| Parametros totales | 2.038.078.608 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16 (original) y Q8_0 |
| Idiomas soportados | nb (bokmål) y nn (nynorsk) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (BF16 y Q8_0) |

## Arquitectura y entrenamiento

El modelo se apoya en la arquitectura Qwen3-ASR 1.7B, un sistema de reconocimiento del habla de tipo encoder-decoder basado en transformer. La Biblioteca Nacional de Noruega realizó el ajuste y el entrenamiento específico sobre datos de bokmål y nynorsk, aunque esta ficha no dispone del detalle del corpus, el número de tokens de audio ni la composición exacta del dataset, que corresponden a la model card del modelo base (no incluida aquí). Tampoco se documenta si hubo etapas de RLHF o DPO.

La innovación relevante de esta versión es la conversión a GGUF: se partió de la revisión `14bf91870be4e6439c727a57246f351ee313d1e9` del repositorio original y se usó transcribe.cpp v0.5.1 con su convertidor Qwen3-ASR, aplicando un parche que renombra los tensores para el motor y añade el banco de filtros mel y la ventana. El archivo Q8_0 se cuantiza a partir del BF16. La validación reportada indica que, con el parche, transcribe.cpp produce el mismo texto que el script `inference.py` de NbAiLab en 47 de 48 ejecuciones (20 clips de FLEURS en bokmål y nynorsk más 4 clips con palabras clave), y que Q8_0 coincide con BF16 en 174 de 180 tomas dictadas, con 8,8 % de errores por palabra frente a 9,1 %.

## Capacidades

- Reconocimiento automático del habla en bokmål y nynorsk, con selección de variante mediante prefijo de idioma (`language Norwegian<asr_text>` o `language Norwegian Nynorsk<asr_text>`).
- Soporte de palabras clave o términos personalizados en el contexto del sistema, separados por espacios, útil para nombres propios y vocabulario técnico.
- Transcripción de audio con salida de texto en las dos normas escritas del noruego.
- Funcionamiento en local mediante transcribe.cpp, sin dependencia de servicios en la nube.
- Compatibilidad con el ecosistema GGUF y con el motor transcribe.cpp; no se documentan capacidades de tool calling, agentes, visión ni audio más allá del propio ASR.
- Modos de control de puntuación y traducción (`notranslate`, `nopunct`) presentes en el script original de NbAiLab, pero no disponibles a través de transcribe.cpp.

## Casos de uso

- Dictado de escritorio en noruego: la aplicación Skald descarga el archivo Q8_0 y lo usa como modelo beta junto a NB-Whisper Large, permitiendo dictar texto en bokmål o nynorsk en local con 2,19 GB de pesos.
- Transcripción de reuniones y notas de voz: el modelo procesa audio en las dos variantes del noruego, adecuado para equipos que trabajan en noruego y necesitan privacidad sin enviar audio a la nube.
- Subtitulado y documentación de archivos audiovisuales: la Biblioteca Nacional y entidades culturales pueden transcribir material en bokmål y nynorsk, con la ventaja de que el modelo está entrenado específicamente para esas normas.
- Investigación lingüística y corpus orales: útil para generar transcripciones de entrevistas o grabaciones dialectales dentro del dominio noruego, con la cautela de que es un preview.
- Integración en pipelines de accesibilidad: conversión de voz a texto para personas con movilidad reducida en entornos noruegos, ejecutándose en hardware de consumo gracias al tamaño de 1,7B.
- Prototipado de asistentes de voz locales: al ser GGUF y funcionar con transcribe.cpp, se puede integrar en aplicaciones de escritorio o embebidas que requieran ASR offline en noruego.
- Evaluación comparativa de ASR noruego: sirve como referencia para medir la calidad de otros modelos (Whisper, NB-Whisper) sobre FLEURS y conjuntos propios, usando las métricas de error por palabra reportadas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo reporta comprobaciones de equivalencia: transcribe.cpp coincide con el script de inferencia de NbAiLab en 47 de 48 ejecuciones, y Q8_0 coincide con BF16 en 174 de 180 tomas, con 8,8 % de errores por palabra (Q8_0) frente a 9,1 % (BF16) en el conjunto de prueba de nynorsk de Skald.

## Requisitos de hardware

- VRAM estimada: el archivo Q8_0 ocupa 2,19 GB y el BF16 4,08 GB; la inferencia requiere espacio adicional para activaciones y buffers de audio, por lo que se recomienda al menos 3-4 GB de VRAM para Q8_0 y 5-6 GB para BF16.
- GPU recomendadas: cualquier GPU con 6 GB o más, como RTX 3060, RTX 4060, RTX 4090, A100 o H100; el modelo es lo bastante pequeño para ejecutarse en GPUs de consumo.
- Cabe en GPU de consumo: sí, en tarjetas con 6 GB o más; también puede ejecutarse en CPU, aunque con mayor latencia.
- Opciones de despliegue: transcribe.cpp (motor previsto, con el parche de prefijos de idioma), y en general herramientas compatibles con GGUF; no se documenta soporte nativo en vLLM, llama.cpp, Ollama o TGI para este formato ASR concreto.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| Nordlyd Qwen 1.7B (esta ficha) | 2,04B | no disponible | nb, nn | Apache 2.0 | GGUF (BF16, Q8_0) |
| NB-Whisper Large (referencia de Skald) | no disponible | no disponible | noruego | no disponible | no disponible |
| Whisper Large v3 | no disponible | no disponible | multilingüe | MIT | safetensors, GGUF |
| Qwen3-ASR 1.7B (base arquitectónica) | 1,7B | no disponible | multilingüe | no disponible | safetensors |

La comparación cuantitativa de rendimiento entre estos modelos no está disponible en la información proporcionada. La ventaja diferencial de Nordlyd Qwen es su especialización en bokmål y nynorsk y su disponibilidad en GGUF para transcribe.cpp; la desventaja es que es un preview y que su cobertura lingüística es limitada frente a Whisper o Qwen3-ASR.

## Limitaciones y advertencias

- Es un preview privado: la Biblioteca Nacional lo describe como una versión para investigación interna y evaluación, y desaconseja publicar aplicaciones o servicios comerciales basados en él hasta que exista una versión estable; esta recomendación es solo advisory y no restringe los derechos de Apache 2.0.
- Puede repetir texto, omitir palabras y reconocer mal nombres propios, según la propia model card.
- Cobertura lingüística limitada a bokmål y nynorsk; no está pensado para otros idiomas.
- El uso de prefijos de idioma requiere un parche sobre transcribe.cpp 0.5.1; la versión estándar no los envía.
- Los modos `notranslate` y `nopunct` del script original no están disponibles a través de transcribe.cpp.
- Riesgo de alucinación y de errores en términos técnicos o nombres poco frecuentes; la validación reportada incluye un caso de casi empate en la palabra clave «802.11n».
- Sesgos conocidos: no documentados en la información disponible.
- Licencia Apache 2.0 permite uso comercial, pero la recomendación del autor original es esperar a una versión estable.
- El repositorio original está restringido (gated) y el acceso lo concede la Biblioteca Nacional; esta conversión GGUF no es un lanzamiento oficial.

## Enlaces

- Repositorio GGUF: https://huggingface.co/icebit-app/nordlyd-asr-qwen17b-dec26preview-gguf
- Modelo base: https://huggingface.co/NbAiLab/nordlyd-asr-qwen17B-dec26preview
- Arquitectura Qwen3-ASR 1.7B: https://huggingface.co/Qwen/Qwen3-ASR-1.7B
- transcribe.cpp: https://github.com/handy-computer/transcribe.cpp
- Aplicación Skald: https://github.com/icebit-no/skald
- Documentación de la conversión (bokfink-gguf.md): https://github.com/icebit-no/skald/blob/main/docs/research/bokfink-gguf.md
- Documentación de Nordlyd en Skald (nordlyd.md): https://github.com/icebit-no/skald/blob/main/docs/research/nordlyd.md
