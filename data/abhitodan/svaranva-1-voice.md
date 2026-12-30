# Abhitodan/svaranva-1-voice

## Resumen

SVARANVA-1 es un modelo de síntesis de voz (text-to-speech, TTS) de tipo tiny, desarrollado por el usuario Abhitodan y publicado en Hugging Face con licencia Apache-2.0. El modelo base es sahilmahendrakar/Paradee-8M-v1.3, y los pesos completos declarados en los metadatos del Hub ascienden a 7.812.254 parámetros. La voz principal ocupa 2,59 MB, de modo que el repositorio completo mide aproximadamente 0,1 GB.

Su propuesta técnica consiste en inferencia sobre CPU, sin GPU y sin conexión a internet, mediante ONNX Runtime (~126× más pequeño que Kokoro-82M, según la model card). Incluye cinco voces en inglés (Svaranva, Clara, Daniel, Kavya y Arjun) y etiquetas en línea para controlar estilo, velocidad, pausas y pronunciación IPA. El autor declara un 1,19 % de word error rate y una velocidad de `126×–165×` tiempo real en su aplicación nativa en Rust, con salida WAV a 24 kHz.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | no disponible (modelo de síntesis de voz; librería de inferencia: onnxruntime) |
| Parámetros totales | 7.812.254 (metadatos del Hub) |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible (modelo text-to-speech, no generativo de texto) |
| Tipos de cuantización | cuantizado (etiqueta `quantized`; no se detalla el esquema exacto, p. ej. INT8/INT4) |
| Idiomas soportados | inglés (en); metadatos del Hub: en, es, hi |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors y ONNX (ONNX Runtime) |

Modelo base: `sahilmahendrakar/Paradee-8M-v1.3` (con versión cuantizada del mismo). Dataset declarado: `Salesforce/wikitext`. Etiquetas relevantes: tts, text-to-speech, speech-synthesis, cpu, offline, on-device, edge, tiny, quantized, knowledge-distillation, indian-english.

## Arquitectura y entrenamiento

La información disponible no describe la arquitectura interna del sintetizador (tipo de red, componente acústico, vocoder ni mecanismo de condicionamiento por voz o estilo). Los metadatos indican que se trata de un modelo compacto de aproximadamente 7,8 millones de parámetros, derivado de Paradee-8M-v1.3 y etiquetado con `knowledge-distillation` y `quantized`, lo que sugiere un proceso de destilación y posterior cuantización para inferencia en CPU.

No se detallan el número de tokens o horas de audio de entrenamiento, la composición del dataset audio, ni si se aplicó RLHF, DPO o algún ajuste por preferencias humanas. Tampoco se especifican innovaciones técnicas concretas como decodificación especulativa o atención lineal; el enfoque diferencial declarado es la compacidad del modelo y la ejecución local mediante ONNX Runtime.

## Capacidades

- Síntesis de voz a partir de texto en inglés, con salida WAV a 24 kHz.
- Cinco voces predefinidas: Svaranva (principal, mujer estadounidense), Clara (mujer estadounidense), Daniel (hombre estadounidense), Kavya (mujer india) y Arjun (hombre indio).
- Normalización de lectura de números, horas, precios, porcentajes y nombres propios según la model card.
- Cuatro estilos de habla con velocidades declaradas: normal (181 palabras por minuto), calmado (162), animado (194) y rápido (220).
- Etiquetas en línea auditables: `[lively]`, `[calm]`, `[slow]`, `[brisk]`, `[whisper]`, `[warm]`, `[firm]`, `[sad]`, `[fearful]`, `((stress))`, `[pause:0.4]` y `[word](/ipa/)`.
- Modo «Dialogue Script» multívoz en la aplicación de escritorio: mezcla de varios hablantes con estilos y pausas por línea en un único WAV, más subtítulos SRT sincronizados por palabra.
- Ejecución offline en CPU, sin GPU ni conexión de red, incluida dentro de un ejecutable único de Windows (18,3 MB).
- No se declaran capacidades de vision, audio de entrada (ASR), tool calling, agentes ni razonamiento multi-paso: es un modelo estrictamente text-to-speech.

## Casos de uso

- Accesibilidad y lectura en voz alta en escritorio: el modelo convierte documentos o notas en audio offline en equipos sin GPU, con latencia baja y sin enviar el texto a servidores externos.
- Audiolibros y narración de contenidos: el modo multi-voz y las etiquetas de estilo permiten generar diálogos con varios personajes y cambios de ritmo en un único WAV a 24 kHz.
- Generación de subtítulos y vídeo: la sincronización por palabra y la exportación de SRT facilitan la producción de locuciones con subtítulos alineados.
- Aplicaciones de borde (edge) y dispositivos empotrados: al ocupar 2,59 MB la voz principal y funcionar con ONNX Runtime, es viable integrarlo en Raspberry Pi, wearables o electrodomésticos con CPU modesta.
- Privacidad y cumplimiento normativo: al operar sin red, encaja en entornos sanitarios, jurídicos o corporativos donde el texto no puede salir del perímetro.
- Aprendizaje de idiomas y pronunciación: la etiqueta `[word](/ipa/)` permite forzar transcripciones fonéticas concretas, útil para practicar pronunciación o generar material didáctico.
- Prototipado rápido de interfaces de voz: su tamaño y su licencia permisiva lo hacen adecuado para pruebas de UX de voz en MVP sin coste de infraestructura.

## Benchmarks y rendimiento

Los únicos datos publicados en la información disponible son los de la model card, sin comparativa formal con otros sistemas:

| Métrica | Valor declarado |
|---|---|
| Word error rate (reconocimiento posterior de la síntesis) | 1,19 % |
| Velocidad en CPU (una hora de audio) | ~90 s en un núcleo |
| Tiempo real en aplicación nativa (Rust) | `126×–165×` |
| Tamaño de la voz principal | 2,59 MB |
| Tamaño relativo frente a Kokoro-82M (327 MB) | ~126× menor |
| Velocidad por estilo (palabras por minuto) | normal 181; calmado 162; animado 194; rápido 220 |

No se han publicado resultados de benchmarks estandarizados (MMLU, HumanEval, GSM8K u otros) en la información disponible; estas métricas no aplican a un modelo de síntesis de voz.

## Requisitos de hardware

- Inferencia en CPU como escenario principal: la model card indica ejecución sin tarjeta gráfica y con aproximadamente un núcleo por cada flujo de audio.
- VRAM estimada: no disponible; no se requiere GPU por diseño.
- GPUs recomendadas: no aplica; el modelo está orientado a CPU mediante ONNX Runtime. Puede ejecutarse en GPU con proveedores de ejecución de ONNX, pero no se publican requisitos ni rendimiento en ese caso.
- Uso en consumer GPU: innecesario; cabe en cualquier CPU x86 o ARM con ONNX Runtime, incluido el ejecutable de Windows 10/11 de 18,3 MB.
- Opciones de despliegue: ONNX Runtime (librería declarada), aplicación nativa en Rust con ejecutable Windows y el código del repositorio de GitHub.
- Latencia y throughput: ~90 s para una hora de audio en un núcleo de CPU y `126×–165×` tiempo real en la aplicación nativa, según el autor. No se publican cifras de latencia por petición ni throughput bajo concurrencia.

## Comparativa con modelos similares

| Modelo | Parámetros / tamaño | Idiomas | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| SVARANVA-1 | 7,8 M params; 2,59 MB (voz principal) | en (metadatos: en, es, hi) | Apache-2.0 | Hugging Face y app Windows | Inferencia en CPU, 5 voces, etiquetas de estilo |
| Kokoro-82M | 82 M; 327 MB citados por el autor | no disponible aquí | no disponible | referenciado en la model card como término de comparación de tamaño | ~126× mayor en tamaño según el autor |
| Paradee-8M-v1.3 | ~8 M params | no disponible | no disponible | Hugging Face (modelo base) | Base de distilación de SVARANVA-1 |

No se dispone en la información proporcionada de resultados comparativos de calidad subjetiva (MOS) entre estos modelos; la única ventaja acreditada documentalmente es el tamaño y la ejecución en CPU. Para el resto de criterios, no disponible.

## Limitaciones y advertencias

- La model card y los ejemplos de audio están orientados a inglés; aunque los metadatos del Hub declaran en, es, hi, no se documentan muestras ni calidad en español ni en hindi. La etiqueta `indian-english` sugiere acento indio del inglés, no cobertura de idiomas adicionales.
- Los únicos datos de calidad son el 1,19 % de WER declarado por el autor; no hay evaluación independiente ni medidas de naturalidad (MOS).
- No se detalla el dataset de audio de entrenamiento, por lo que no se puede evaluar el sesgo de hablantes, acentos o dominios.
- Riesgo de alucinación acústica: como todo TTS, puede generar artefactos en nombres propios, siglas o texto fuera de distribución; la normalización de números y nombres solo está respaldada por ejemplos del autor.
- La licencia Apache-2.0 permite uso comercial, pero el modelo base (Paradee-8M-v1.3) tiene licencia no disponible en la información proporcionada; conviene verificar su compatibilidad antes de desplegar en producción.
- El modelo es muy pequeño (7,8 M de parámetros), por lo que cabe esperar menor expresividad y prosodia que modelos de decenas o cientos de millones de parámetros.
- No incluye control de clonación de voz ni hablantes nuevos fuera de los cinco declarados.
- Metadatos contradictorios a vigilar: `language: en` en la model card frente a `en, es, hi` en el Hub; y el dataset declarado (`Salesforce/wikitext`) es de texto, no de audio.
- Estado del repositorio: 0 descargas y 0 likes en el momento de la consulta, con creación el 27 de diciembre de 2026; es un proyecto muy reciente y sin validación de la comunidad.
- La inferencia óptima está ligada a la aplicación nativa en Rust/Windows; para otros sistemas hay que integrar ONNX Runtime por cuenta propia, sin guías publicadas en la información disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Abhitodan/svaranva-1-voice
- Repositorio en GitHub: https://github.com/Abhitodan/svaranva-tts
- Ejecutable Windows: https://github.com/Abhitodan/svaranva-tts/releases/latest/download/Svaranva.exe
- Modelo base: https://huggingface.co/sahilmahendrakar/Paradee-8M-v1.3
- Dataset declarado: https://huggingface.co/datasets/Salesforce/wikitext
- Muestras de audio: https://huggingface.co/Abhitodan/svaranva-1-voice/resolve/main/samples/01_hello.wav y variantes `voice_american_woman.wav`, `voice_american_man.wav`, `voice_indian_woman.wav`, `voice_indian_man.wav`, `app_4voice_dialogue.wav`, `app_tagged_performance.wav`, `02_numbers.wav`, `05_names.wav`, `style_normal.wav`, `style_calm.wav`, `style_lively.wav`, `style_brisk.wav`
- Vídeos de demostración: https://huggingface.co/Abhitodan/svaranva-1-voice/resolve/main/assets/launch.mp4 y https://huggingface.co/Abhitodan/svaranva-1-voice/resolve/main/assets/app-showcase.mp4
