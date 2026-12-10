# cyberali32112/Ava-82M

## Resumen

Ava-82M (آوا) es un modelo de síntesis de voz (text-to-speech) en persa desarrollado por Nimruz, publicado bajo el identificador `cyberali32112/Ava-82M`. Se trata de un ajuste fino del modelo Kokoro-82M de hexgrad sobre un subconjunto curado de aproximadamente 20 horas del dataset Mana-TTS. El modelo genera voz en persa a 24 kHz con un único hablante y está pensado para aplicaciones de accesibilidad y síntesis de voz en farsi.

La arquitectura subyacente es la de Kokoro, derivada de StyleTTS2 e iSTFTNet, con un total de 81.763.410 parámetros de inferencia en la red acústica (sin contar el frontend de G2P). El modelo se distribuye con un paquete Python propio (`ava_tts`) que incluye normalización de texto persa, conversión de grafemas a fonemas contextual y limpieza de artefactos en los límites de la síntesis.

La versión v0.2 es una release de investigación que continúa el entrenamiento desde v0.1 y mejora el tono, el ritmo, la pronunciación y la estabilidad según pruebas de escucha informales. No se han completado evaluaciones formales de MOS ni de inteligibilidad en persa, por lo que su uso en producción debe considerarse experimental.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | StyleTTS2/iSTFTNet (Kokoro), decoder/vocoder integrado |
| Parametros totales | 81.763.410 (red acústica de inferencia; el frontend G2P no se cuenta) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo TTS; el texto largo se divide automáticamente) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | persa (farsi, `fa`) |
| Licencia | Apache 2.0 |
| Formato de pesos | `model.pth` (PyTorch), `voice.pt`, `config.json`; paquete `ava_tts-0.2.0-py3-none-any.whl` |
| Frecuencia de muestreo | 24 kHz |
| Numero de voces | 1 (hablante único) |
| Tamano del repo | 0.3 GB |

## Arquitectura y entrenamiento

Ava conserva la arquitectura compacta de inferencia de Kokoro, derivada de StyleTTS2 e iSTFTNet. El pipeline consta de varias etapas: primero se normaliza el texto persa (dígitos persa/árabe, formas ordinales de mes y día, horas, porcentajes y formas numéricas comunes); después un modelo Homo-GE2PE fijado convierte el texto contextual en fonemas; un frontend v3 corrige errores de alta confianza en `ژ`, la ambigüedad del dígito nueve y la liaison de ezafe antes de mapear los fonemas al vocabulario IPA de Kokoro. Finalmente, el predictor de duración y prosodia estima el timing y el tono, y el decoder/vocoder genera directamente la forma de onda a 24 kHz. La limpieza de límites recorta artefactos de síntesis sin modificar las pausas internas.

El ajuste fino se realizó sobre 18,9965 horas de entrenamiento del dataset Mana-TTS, con 1,0562 horas reservadas para validación y test congelados. La receta consistió en continuar desde v0.1, una época de estabilización Stage-1 y una época completa no conjunta de Stage-2. El checkpoint publicado es el Stage-2 Epoch-1 de 20 horas, que completó 3.850 actualizaciones con batch de 4 en una GPU L40S. Las pérdidas de validación de Stage-2 fueron: mel loss 0,443066, duration loss 0,546 y F0 loss 2,880. El entrenamiento adversarial conjunto permanece desactivado porque el experimento previo de 10 horas resultó numéricamente inestable y su salida fue evaluada como más robótica por los oyentes.

## Capacidades

- Síntesis de voz en persa a 24 kHz con un único hablante.
- Normalización de texto persa: dígitos persa/árabe, formas ordinales de mes y día, horas, porcentajes y formas numéricricas comunes.
- Conversión contextual de grafemas a fonemas (G2P) mediante Homo-GE2PE.
- Corrección de pronunciación mediante capa `pronunciations.json` revisada.
- División automática de texto largo.
- Limpieza conservadora de artefactos de síntesis en los límites (activada por defecto, desactivable con `--raw-boundaries`).
- Control de velocidad de habla mediante el parámetro `--speed`.
- API Python (`Ava`, `Ava.from_pretrained`) y comando de línea de comandos `ava`.
- Reutilización del modelo cargado para múltiples utterances.
- No soporta tool calling, agentes, visión, audio de entrada ni modo thinking.

## Casos de uso

- Accesibilidad para personas con discapacidad visual: lectura de contenido web o documentos en persa con una voz clara y comprensible, aprovechando la normalización de números, fechas y horas para que la lectura sea natural.
- Lectura de noticias y artículos: el modelo divide automáticamente textos largos y mantiene pausas internas, lo que permite generar audio de artículos periodísticos en persa para consumo en podcast o reproductores.
- Asistentes de voz para aplicaciones persas: integración mediante la API Python `Ava` en un servicio de atención al usuario que necesite respuestas habladas en farsi con latencia baja en CPU.
- Generación de audiolibros o contenido educativo: con una sola voz consistente y control de velocidad (`--speed`) para adaptar el ritmo a distintos públicos.
- Sistemas de navegación o anuncios automatizados: lectura de precios, fechas y cantidades (por ejemplo, "قیمت این محصول سه میلیون و چهارصد هزار تومان است") gracias a la normalización numérica incluida.
- Pruebas de concepto de TTS en persa para investigación: al ser un modelo pequeño (82M) y con licencia Apache 2.0, es adecuado para experimentación académica y prototipado rápido en entornos con recursos limitados.
- Integración en aplicaciones de escritorio o móviles en Apple Silicon: la inferencia en CPU está seleccionada automáticamente y, según el autor, genera aproximadamente 4,5 segundos de audio en unos 0,9 segundos tras la carga en un MacBook Air M4.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks formales (MOS, similitud de hablante, RTF multiplataforma ni tasa de error de fonemas en persa) en la información disponible. La evaluación de v0.2 se basa principalmente en escucha humana estructurada:

| Métrica | Resultado |
|---|---|
| Mel loss de validación (Stage-2) | 0,443066 |
| Duration loss de validación (Stage-2) | 0,546 |
| F0 loss de validación (Stage-2) | 2,880 |
| MOS formal | no disponible |
| Similitud de hablante | no disponible |
| RTF multiplataforma | no disponible |
| Tasa de error de fonemas en persa | no disponible |

El autor indica que las pruebas de escucha informales con hablantes nativos encontraron mejoras en tono, ritmo, pronunciación y estabilidad respecto a v0.1, y que la salida se describió como clara y completamente comprensible. En un MacBook Air M4, la inferencia en CPU generó aproximadamente 4,5 segundos de voz en unos 0,9 segundos tras la carga del modelo.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 82M parámetros en `model.pth` (repo de 0,3 GB), el modelo cabe holgadamente en GPUs de consumo.
- GPU recomendadas: el autor validó el entrenamiento en una NVIDIA L40S; para inferencia no se especifican GPU concretas. Por tamaño, cabe en RTX 3060, RTX 4060, RTX 4090, A100 y H100.
- CPU: la inferencia en CPU está soportada y se selecciona automáticamente en Apple Silicon; el autor reporta ~4,5 s de audio en ~0,9 s en un MacBook Air M4.
- Opciones de despliegue: paquete Python `ava_tts` (API `Ava` y CLI `ava`), con runtime Kokoro fijado. El decodificador público `kokoro==0.9.4` no es compatible con los pesos de este checkpoint. No se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplicables a TTS).
- Latencia y throughput: solo se conoce el dato anecdótico del MacBook Air M4; no hay cifras formales de RTF ni throughput.

## Comparativa con modelos similares

| Modelo | Parámetros | Idioma | Voces | Licencia | Contexto/entrada | Disponibilidad |
|---|---|---|---|---|---|---|
| Ava-82M (v0.2) | 81,76M | Persa | 1 | Apache 2.0 | Texto (división automática) | Hugging Face, paquete `ava_tts` |
| Kokoro-82M (base) | 82M | Multilingüe (inglés y otros) | Múltiples | Apache 2.0 | Texto | Hugging Face, `kokoro` |
| Mana-TTS (dataset) | no aplica (dataset) | Persa | no aplica | no disponible | no aplica | Hugging Face Datasets |

No se dispone de datos de benchmarks comparativos entre Ava-82M y alternativas de TTS en persa en la información proporcionada.

## Limitaciones y advertencias

- Modelo de un solo hablante: puede conservar características del narrador de Mana-TTS.
- Nombres poco comunes, préstamos lingüísticos, homógrafos y terminología especializada pueden pronunciarse incorrectamente.
- El tono puede sonar ocasionalmente sintético y el ritmo puede variar.
- Persisten artefactos de síntesis y tono robótico ocasionales según el autor.
- No se han completado evaluaciones formales de MOS, similitud de hablante, RTF ni tasa de error de fonemas en persa; la release es de investigación (v0.2).
- El texto muy largo se divide automáticamente, lo que puede afectar a la coherencia prosódica entre fragmentos.
- El decodificador público `kokoro==0.9.4` no es compatible con estos pesos; es necesario usar el paquete `ava_tts` con el runtime fijado.
- Licencia Apache 2.0: permite uso comercial, pero al ser una release de investigación sin benchmarks formales, se recomienda validación propia antes de producción.
- Riesgo de alucinación no aplica en el sentido de generación de texto; el riesgo principal es de pronunciación incorrecta y artefactos acústicos.
- El modelo solo soporta persa (`fa`); no hay soporte multilingüe.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/cyberali32112/Ava-82M
- Modelo base Kokoro-82M: https://huggingface.co/hexgrad/Kokoro-82M
- Dataset Mana-TTS: https://huggingface.co/datasets/MahtaFetrat/Mana-TTS
- Paquete de instalación (referenciado en la model card): https://huggingface.co/xmanii/Ava-82M/resolve/main/ava_tts-0.2.0-py3-none-any.whl
- Repositorio alternativo referenciado en la model card: https://huggingface.co/xmanii/Ava-82M
