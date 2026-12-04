# amkyawdev/nara-voice-engine

## Resumen

Nara Voice Engine es un motor de síntesis de voz (text-to-speech) ligero desarrollado por el usuario amkyawdev, orientado específicamente al birmano (myanmar) y al inglés. Se construye sobre el modelo Nara Mini v1 y comparte su frontend fonémico, ofreciendo dos implementaciones que producen salidas idénticas: una en Python (con CLI, API HTTP local y página de estudio en navegador) y otra en Kotlin (núcleo JVM/Android puro con ONNX Runtime para el plugin de Flutter).

El sistema cubre la cadena completa de síntesis: verbalización de números, aplicación de reglas G2P específicas para birmano (normalización, división silábica, léxico de excepciones y tablas de sonorización/schwa) y G2P inglés basado en CMUdict, seguido de un encoder ONNX que predice duraciones y prosodia, y un decoder ONNX que genera PCM a 24 kHz.

Su relevancia radica en cubrir un idioma de bajos recursos como el birmano con un motor de dependencias mínimas (solo numpy y onnxruntime en Python), con control de velocidad mediante escalado de duraciones (preservando el tono) y soporte para texto largo segmentado por puntuación birmana. El repositorio es de tamaño mínimo (0.0 GB), lo que sugiere que los pesos se distribuyen por separado en paquetes de voces.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Encoder-decoder ONNX (frontend fonémico + encoder de duraciones/prosodia + decoder a PCM) |
| Parámetros totales | no disponible |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (segmentación de texto a ≤200 caracteres y ≤508 tokens fonémicos por fragmento) |
| Tipos de cuantización | no disponible |
| Idiomas soportados | birmano (my), inglés (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (grafos de encoder y decoder); paquetes de voces en repositorio separado |

## Arquitectura y entrenamiento

El motor sigue un diseño en dos etapas ONNX: un encoder que recibe tokens fonémicos y predice duraciones y prosodia, y un decoder que expande las duraciones a frames y sintetiza PCM a 24 kHz. El frontend fonémico es compartido entre las implementaciones Python y Kotlin, e incluye verbalización de números (incluidos porcentajes y años), anulaciones de nombres, G2P inglés vía CMUdict y G2P birmano con normalización, división silábica, análisis, léxico de excepciones y tablas de reglas minadas (sonorización y schwa, con manejo de tonos).

La velocidad del habla se controla escalando las duraciones de frame predichas, lo que preserva el tono en lugar de recurrir a remuestreo. El texto largo se divide por los signos de puntuación birmanos (။, ၊, !, ?, salto de línea) en fragmentos de hasta 200 caracteres, cada uno limitado a 508 tokens fonémicos. La implementación Kotlin se valida contra la referencia Python mediante un corpus dorado de 62 frases con igualdad fonémica byte a byte, además de pruebas de inferencia ONNX reales sobre duración, RMS y velocidad.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO. El modelo se apoya en Nara Mini v1 (Apache 2.0) y en componentes de Kokoro (hexgrad) y VoxCPM2 (OpenBMB).

## Capacidades

- Síntesis de voz en birmano e inglés a partir de texto.
- Verbalización de números en birmano (cifras, porcentajes, años).
- Fonemización inglesa mediante CMUdict y birmana mediante reglas y léxico de excepciones.
- Control de velocidad del habla preservando el tono (escalado de duraciones).
- Segmentación automática de texto largo por puntuación birmana.
- Salida de audio PCM a 24 kHz en formato WAV.
- Interfaz de línea de comandos (CLI) en Python.
- API HTTP local con endpoint estilo OpenAI (`/v1/audio/speech`).
- Página de estudio en navegador para pruebas.
- Núcleo Kotlin para JVM y Android, integrable en plugin de Flutter.
- Gestión y descarga de paquetes de voces desde repositorio separado.
- Modo de salida de fonemas (`--phonemes`) para depuración.
- No se documentan capacidades de tool calling, agentes, visión ni audio de entrada.

## Casos de uso

- Lectura por voz de contenido birmano en aplicaciones móviles: el núcleo Kotlin con ONNX Runtime permite integrar la síntesis en Android sin dependencias pesadas, usando paquetes de voces descargables.
- Asistentes de voz para atención al cliente en birmano: la API HTTP estilo OpenAI facilita conectar el motor a un backend existente que ya consuma dicho formato.
- Accesibilidad para personas con discapacidad visual: la verbalización de números y la segmentación por puntuación permiten leer documentos largos de forma natural.
- Aprendizaje de idiomas: el modo `--phonemes` expone la transcripción fonémica, útil para herramientas didácticas de pronunciación birmana e inglesa.
- Generación de audiolibros o boletines: el escalado de duraciones permite ajustar la velocidad sin alterar el tono, adecuado para narraciones prolongadas.
- Integración en aplicaciones Flutter multiplataforma: el plugin basado en el núcleo Kotlin reutiliza la misma lógica fonémica validada contra la referencia Python.
- Prototipado rápido en investigación: la CLI de Python con solo numpy y onnxruntime permite experimentar con el frontend fonémico sin infraestructura adicional.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card únicamente documenta la validación de correctitud del port Kotlin frente a la referencia Python: un corpus dorado de 62 frases con igualdad fonémica byte a byte, más pruebas de inferencia ONNX sobre duración, RMS y velocidad. No se aportan cifras de MMLU, HumanEval, GSM8K ni métricas de calidad de voz (MOS, WER).

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible (el tamaño del modelo no se especifica y el repositorio principal ocupa 0.0 GB, con pesos en paquetes de voces separados).
- GPU recomendadas: no disponible; el motor está diseñado para ejecutarse con ONNX Runtime, que soporta CPU y GPU.
- Compatibilidad con GPU de consumo: no confirmada; por el diseño ligero y el uso de ONNX Runtime es plausible en CPU y GPU de consumo, pero no se aportan datos.
- Opciones de despliegue: ONNX Runtime (Python y Kotlin/JVM/Android), CLI de Python, servidor HTTP local, integración Flutter.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Idiomas | Arquitectura | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| Nara Voice Engine | my, en | Encoder-decoder ONNX | Apache-2.0 | ONNX | Hugging Face |
| Nara Mini v1 | no disponible | no disponible | Apache-2.0 | no disponible | Hugging Face |
| Kokoro (hexgrad) | múltiples | no disponible | no disponible | no disponible | Hugging Face |
| VoxCPM2 (OpenBMB) | no disponible | no disponible | no disponible | no disponible | Hugging Face |

No se dispone de datos de parámetros, contexto ni rendimiento de los modelos comparados en la información proporcionada, por lo que la comparación cuantitativa no está disponible.

## Limitaciones y advertencias

- Solo cubre birmano e inglés; no hay soporte documentado para otros idiomas.
- El repositorio principal no contiene los pesos (0.0 GB); es necesario descargar los paquetes de voces desde `amkyawdev/nara-mini-v1-voices`.
- No se documentan sesgos conocidos ni tasas de alucinación, aunque en TTS el riesgo se traduce en pronunciaciones incorrectas ante texto fuera del léxico o las reglas minadas.
- Los fragmentos de texto se limitan a 200 caracteres y 508 tokens fonémicos; textos más largos se segmentan automáticamente, lo que puede introducir cortes en la prosodia.
- La licencia Apache-2.0 permite uso comercial, pero se exige cumplir el archivo NOTICE y las licencias de terceros (Nara Mini v1, Kokoro, VoxCPM2 y CMUdict BSD-2).
- No hay datos publicados de calidad de voz (MOS) ni de latencia, lo que dificulta evaluar su idoneidad en producción sin pruebas propias.
- El modelo se creó y actualizó en diciembre de 2026 según los metadatos, con 0 descargas y 0 likes, por lo que carece de validación comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/amkyawdev/nara-voice-engine
- Paquetes de voces: https://huggingface.co/amkyawdev/nara-mini-v1-voices
- Modelo base Nara Mini v1: https://huggingface.co/YeeNyunn/nara-mini-v1
- Sitio de Nara: https://naraaudio.app
