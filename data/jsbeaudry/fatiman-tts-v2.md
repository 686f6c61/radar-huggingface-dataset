# jsbeaudry/Fatiman-TTS-v2

## Resumen
Fatiman-TTS-v2 es un modelo de síntesis de voz (text-to-speech) para criollo haitiano (kreyòl) desarrollado por el usuario jsbeaudry, consistente en un ajuste fino (fine-tuning) del modelo Pocket TTS de Kyutai (variante francesa de 24 capas). Su propósito es ofrecer una voz artificial en kreyòl que pueda ejecutarse en CPU y transmitir audio en streaming, con baja latencia apta para asistentes de voz. Frente a su versión anterior, v1, introduce una diferencia clave: se entrenó exclusivamente con voz humana, eliminando las muestras sintéticas de otros servicios TTS que incluía v1, manteniendo una precisión de lectura comparable. Según la model card, el modelo lee con una tasa de error de caracteres (CER) del 3,9% en la comparación con TTS de OpenAI y del 1,8% frente a TTS de Google (empate estadístico), lo que resulta relevante por demostrar que un TTS de calidad aceptable puede funcionar sobre CPU en un idioma con recursos escasos. El modelo cuenta con 336 millones de parámetros, soporta nueve voces predefinidas y permite clonar una nueva voz a partir de una grabación de 7-10 segundos.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | Pocket TTS de Kyutai (modelo francés de 24 capas; detalles de la arquitectura interna no disponibles) |
| Parametros totales | 336.068.290 (según metadatos del Hub) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | ONNX para móviles y navegadores (variante Fatiman-TTS-v2-onnx); el gemelo en safetensors; no se detallan otras cuantizaciones |
| Idiomas soportados | Criollo haitiano (ht) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | safetensors (repositorio), ONNX (variante móvil/navegador) |

## Arquitectura y entrenamiento
El modelo hereda la arquitectura de Pocket TTS de Kyutai, en concreto la configuración francesa de 24 capas, cuyo tokenizador se mantuvo. El ajuste fino se realizó desde cero sobre esa base (no continuando desde v1), con lr de 1e-4, 1.000 pasos de warm-up, batch 64 y los scripts de fine-tuning de Kyutai. Los checkpoints se evaluaron cada 1.000 pasos sobre 40 frases de desarrollo, y se publicó el paso 4.000 (CER de 1,86% en validación). El conjunto de entrenamiento consta de 18.970 clips y 40,1 horas de voz humana exclusivamente: lecturas bíblicas en kreyòl (24,7 h, con CER de ida y vuelta por ASR ≤ 15% y un tope para que la escritura no dominase el audio), seis conjuntos grabados en estudio (13,9 h sobre justicia, habla cotidiana, números, redes sociales, finanzas y comercio electrónico) y 1,5 h de lecturas telefónicas de contribuyentes de Datamio con consentimiento firmado, filtradas por ruido (SNR ≥ 45 dB), ancho de banda (≥ 9 kHz) y transcripción posterior (Oswald ≥ 0,9). Antes del entrenamiento se expandieron números y símbolos a texto (`17` → `disèt`); las frases de evaluación se excluyeron del entrenamiento. No se documenta en la material disponible el uso de RLHF ni DPO, ni innovaciones técnicas concretas más allá de la generación en streaming sobre CPU que aporta la base Pocket TTS.

## Capacidades
- Síntesis de voz (TTS) en criollo haitiano a partir de texto, con salida en streaming.
- Ejecución en CPU (sin requerir GPU) y opciones de despliegue en móviles y navegadores mediante la variante ONNX.
- Nueve voces predefinidas en `voices/`: female1 a female6 y man1 a man3; `man3` y `female1` son las más precisas.
- Clonación de voz a partir de una referencia de unos 7-10 segundos de habla limpia en kreyòl (inicio y fin entre palabras).
- Soporte de entradas con números y símbolos, si bien se recomienda expandirlos a texto antes de la síntesis para una lectura correcta.
- Compatibilidad con la librería `pocket-tts` (v3.3.0) y con la API de inferencia en streaming (`generate_audio_stream`).
- Uso orientado a asistentes de voz y escenarios con recursos limitados.
- No se documentan capacidades de razonamiento, visión, tool calling, agentes ni multilingüismo fuera del kreyòl.

## Casos de uso
- Asistentes de voz en tiempo real para usuarios haitiano-hablantes: el modelo funciona en CPU y emite audio en streaming, lo que permite integrarlo en dispositivos de bajo coste o sin GPU y responder con baja latencia a consultas conversacionales.
- Lectura de textos bíblicos o materiales educativos en kreyòl: el entrenamiento incluye 24,7 h de lecturas de la Biblia, por lo que es adecuado para narrar contenido de la comunidad, siempre que se expandan los números a texto antes de la síntesis.
- Atención al cliente en kreyòl por teléfono o chat con voz: el modelo lee respuestas generadas por un LLM y puede usarse con las voces predefinidas más precisas (`man3`, `female1`) para mensajes de compra, finanzas o redes sociales, áreas presentes en el corpus.
- Clonación de voz consentida para doblaje o accesibilidad: con una muestra de 7-10 segundos del locutor se puede generar una voz nueva; es útil para podcasts, avisos institucionales o lectura de documentos para personas con discapacidad visual.
- Despliegue en móviles y navegadores mediante ONNX: la variante `Fatiman-TTS-v2-onnx` permite apps offline de TTS en kreyòl para estudiantes o turistas, sin depender de servicios en la nube.
- Sistemas de aviso público y mensajes de emergencia: al admitir entradas con números y nombres (si se expanden a texto), puede leer alertas con cifras y localidades; el modelo v2 está entrenado solo con voz humana, lo que reduce artefactos de fuente sintética.
- Integración en pipelines de evaluación o docencia: el modelo sirve como base para pruebas comparativas de TTS en idiomas de bajos recursos, dado que la model card reporta metodología CER validada con el reconocedor Oswald.

## Benchmarks y rendimiento
La model card recoge evaluaciones con tasa de error de caracteres (CER) tras lectura y transcripción con Oswald (ASR en kreyòl). Comparativa con servicios DTT de OpenAI y Google (2026-10-19) sobre 120 frases (20 por voz, 6-18 palabras, sin dígitos, tomadas de datasets de audio sintético de esos servicios y fuera del entrenamiento de v2):

| Frases | Audio de referencia | Fatiman-TTS-v2 | Diferencia, intervalo bootstrap 95% | Frases donde Fatiman es mejor / peor |
|---|---:|---:|---|---|
| 60 (OpenAI TTS: onyx, shimmer, nova) | 5,8% | 3,9% | 1,9 puntos [1,0, 2,8] | 35 / 8 |
| 60 (Google TTS: zefi, kore, charles) | 1,9% | 1,8% | 0,1 puntos [-1,1, 1,3]: empate | 17 / 14 |

Comparativa con su versión anterior v1 (mismas 80 frases reservadas de la tarjeta de v1, seis voces agrupadas, acceso con Oswald-ASR-0.6-V1):

| Métrica | v1 | v2 |
|---|---:|---:|
| CER, 80 frases reservadas | 2,70% | 2,68% |
| CER, Klara-120 (frases estilo asistente con números y nombres) | 5,73% | 5,89% |
| Primera palabra incorrecta, 80 frases × 6 voces | 38 / 480 | 39 / 480 |

En validación, el checkpoint del paso 4.000 alcanzó un CER de 1,86% sobre 40 frases de desarrollo. La model card advierte que los clips de OpenAI y Google se generaron a principios de 2026 y que esos servicios podrían rendir distinto hoy. No se han publicado resultados de benchmarks tipo MMLU, HumanEval o GSM8K por ser un modelo de TTS.

## Requisitos de hardware
- Inferencia en CPU es una capacidad documentada del proyecto: Pocket TTS está diseñado para ejecutarse sin GPU y lanzar audio en streaming.
- VRAM estimada: no disponible en la información proporcionada; con 336 millones de parámetros, una ejecución en CPU o en GPU modesta es viable, pero no hay cifras oficiales.
- GPUs recomendadas: no disponible. Por el tamaño (336 M), cualquier GPU con al menos unos pocos GB de memoria sería suficiente si se ejecuta en GPU, pero no se documentan configuraciones oficiales.
- Cabida en GPU de consumidor: por tamaño debería caber en GPUs de consumidor (por ejemplo, series RTX 20/30/40), aunque no se confirma con datos publicados.
- Opciones de despliegue: librería `pocket-tts==3.3.0` con `TTSModel` y `generate_audio_stream`; variante ONNX `Fatiman-TTS-v2-onnx` para móviles y navegadores; descarga mediante `huggingface_hub.snapshot_download`. El ejemplo oficial depende de `soundfile` y `numpy`; no se documentan oficialmente vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible (el proyecto afirma streaming en CPU, pero no publica cifras).

## Comparativa con modelos similares
| Modelo | Parámetros | Idioma | Contexto | Licencia | Disponibilidad | Rendimiento reportado |
|---|---|---|---|---|---|---|
| Fatiman-TTS-v2 | 336 M | Criollo haitiano (ht) | no disponible | CC-BY-4.0 | Hugging Face; variante ONNX | CER 3,9% vs OpenAI TTS, 1,8% vs Google TTS; CER 2,68% en 80 frases reservadas |
| Fatiman-TTS-v1 | no disponible exacto (misma base Pocket TTS) | Criollo haitiano | no disponible | CC-BY-4.0 | Hugging Face | CER 2,70% en 80 frases reservadas; entrenada con discurso humano y sintético |
| Pocket TTS (kyutai) | base francesa de 24 capas | Francés (base) | no disponible | según licencia de Kyutai | Hugging Face | no disponible en la información proporcionada |

No se dispone de otros modelos TTS en criollo haitiano en la información suministrada para ampliar la comparativa.

## Limitaciones y advertencias
- El modelo solo cubre criollo haitiano (ht); no se documenta soporte multilingüe.
- La lectura de dígitos y símbolos es deficiente si no se expanden previamente a texto: la propia tarjeta recomienda convertir `17` en `disèt` antes de sintetizar.
- La CER empeora en frases con números y nombres (5,89% en Klara-120 frente a 2,68% en frases generales), lo que conviene tener en cuenta en aplicaciones con cifras o topónimos.
- Riesgo de clonación de voz: el modelo puede imitar una voz a partir de una grabación de 10 segundos; se requiere consentimiento explícito del hablante y no debe usarse para engañar. Aplican los términos de Pocket TTS de Kyutai.
- Las voces predefinidas se publicaron con consentimiento firmado de sus locutores, pero no se detallan sesgos demográficos ni cobertura de acentos dentro del criollo.
- La evaluación con OpenAI y Google TTS se realizó en octubre de 2026 sobre audios de principios de 2026; los resultados podrían variar con versiones actuales de esos servicios.
- Licencia CC-BY-4.0: se permite uso comercial con atribución al modelo base (Pocket TTS de Kyutai) y al autor; conviene revisar los términos de Kyutai aplicables a Pocket TTS.
- El repositorio registra 0 descargas en el momento de la consulta y 2 likes, lo que implica una base de usuarios muy reducida y poca validación externa.
- No se documento la latencia ni el rendimiento reales en CPU; debe medirse en el entorno objetivo antes de producción.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/jsbeaudry/Fatiman-TTS-v2
- Variante ONNX: https://huggingface.co/jsbeaudry/Fatiman-TTS-v2-onnx
- Versión anterior Fatiman-TTS-v1: https://huggingface.co/jsbeaudry/Fatiman-TTS-v1
- Modelo base Pocket TTS (Kyutai): https://huggingface.co/kyutai/pocket-tts
- Página del proyecto Fatiman: https://www.thetrio.space/fatiman/
- Sitio del proyecto: https://www.thetrio.space
- Dataset de lecturas bíblicas en kreyòl: https://huggingface.co/datasets/jsbeaudry/bible-kreyol-nano
