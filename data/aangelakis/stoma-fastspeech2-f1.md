# aangelakis/stoma-fastspeech2-F1

## Resumen

STOMA F1 es un modelo de síntesis de voz (text-to-speech) para griego moderno con voz femenina, desarrollado por el usuario aangelakis y publicado bajo licencia CC BY 4.0. Se construye con una arquitectura en dos etapas: un modelo acústico FastSpeech2 que genera representaciones mel a partir de fonemas, seguido de un vocoder HiFi-GAN que convierte esas representaciones en audio a 22.050 Hz. El modelo se ha entrenado mediante fine-tuning del modelo base aangelakis/stoma-fastspeech2-F sobre 1.301 clips (1 hora, 46 minutos y 58 segundos) de habla leída procedentes del corpus STOMA.

El modelo resuelve la generación de voz sintética en griego moderno con una huella muy reducida: 51,08 millones de parámetros totales y 204,71 MB en disco, lo que permite desplegarlo en CPU o en GPUs de gama baja sin requisitos de memoria significativos. Es relevante para proyectos de accesibilidad, lectura de texto y asistentes de voz en griego, un idioma con menos recursos TTS que el inglés o el castellano.

La entrada se procesa mediante fonemas de espeak-ng para griego con marcas de acento, y la salida es audio mono a 22.050 Hz. El modelo forma parte de una familia de seis voces (F, M, F1, F2, M1 y M2) derivadas del mismo corpus.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | FastSpeech2 (modelo acústico) + HiFi-GAN (vocoder) |
| Parametros totales | 51,08 M (37,16 M FastSpeech2 + 13,93 M generador HiFi-GAN) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo TTS, sin ventana de contexto textual) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | Griego moderno (el) |
| Licencia | CC BY 4.0 |
| Formato de pesos | Pesos ESPnet (repositorio de 0,2 GB; no se especifica safetensors ni GGUF) |

## Arquitectura y entrenamiento

El modelo sigue un esquema clásico de TTS en dos etapas. La primera etapa es un FastSpeech2 que predice representaciones acústicas a partir de secuencias de fonemas generadas con espeak-ng para griego, con duraciones obtenidas de un modelo profesor Tacotron2. La segunda etapa es un vocoder HiFi-GAN entrenado sobre la hablante principal femenina del corpus, que transforma las representaciones acústicas en audio a 22.050 Hz. El modelo se ha obtenido por fine-tuning del modelo base aangelakis/stoma-fastspeech2-F, que a su vez se entrenó desde cero con 4.674 clips y 7 horas y 46 minutos de audio de la hablante principal.

Los datos de entrenamiento de esta variante concreta son 1.301 clips de habla leída procedentes del corpus STOMA, con una duración total de 1 hora, 46 minutos y 58 segundos y una frecuencia fundamental media de 200,93 Hz. No se dispone de información sobre el uso de RLHF, DPO u otras técnicas de ajuste por preferencias, ni sobre el número exacto de tokens o pasos de entrenamiento.

## Capacidades

- Síntesis de voz en griego moderno a partir de texto: convierte texto griego en audio mono a 22.050 Hz mediante fonemización con espeak-ng.
- Voz femenina con frecuencia fundamental media de 200,93 Hz, entrenada sobre habla leída.
- Control de duraciones y prosodia heredado de FastSpeech2, con duraciones derivadas de un modelo profesor Tacotron2.
- Entrada basada en fonemas con marcas de acento, lo que permite un control razonable de la pronunciación en griego.
- No soporta tool calling, function calling, razonamiento multi-paso ni capacidades de agente: es exclusivamente un modelo TTS.
- No tiene capacidades multilingües: está limitado al griego moderno.
- No dispone de modo de pensamiento ni de capacidades de visión o audio de entrada.

## Casos de uso

- Lectura de texto para accesibilidad: el modelo puede convertir artículos, noticias o documentos en audio para personas con discapacidad visual, gracias a su salida a 22.050 Hz y a su reducido tamaño que permite ejecutarlo en local.
- Asistentes de voz en griego: integrado en un pipeline de reconocimiento de voz y gestión de diálogo, el modelo genera respuestas habladas con una latencia baja al requerir solo 51,08 M de parámetros.
- Sistemas de anuncios y megafonía: generación de avisos pregrabados o dinámicos en griego para aeropuertos, estaciones o comercios, aprovechando la licencia CC BY 4.0 para uso comercial con atribución.
- Audiolibros y contenido educativo: síntesis de material didáctico o narrativo en griego moderno, aunque limitado a estilo de habla leída y sin gran expresividad emocional.
- Pruebas de integración en pipelines de TTS: al ser un modelo pequeño y con dependencias claras (ESPnet, espeak-ng, HiFi-GAN), sirve como referencia para validar infraestructura de síntesis antes de escalar a modelos mayores.
- Investigación en TTS de bajos recursos: el modelo y su corpus asociado permiten reproducir experimentos de fine-tuning y comparar voces de la misma familia (F, F1, F2, M, M1, M2).
- Generación de voces para prototipos de aplicaciones móviles: su tamaño de 204,71 MB facilita la inclusión en aplicaciones que necesiten síntesis offline en griego.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 51,08 M de parámetros y 204,71 MB de pesos, la inferencia cabe holgadamente en menos de 1 GB de VRAM en precisión completa.
- GPU recomendadas: cualquier GPU con al menos 1-2 GB de VRAM es suficiente; no se requiere A100, H100 ni RTX 4090. También es viable en CPU.
- Cabe en GPU de consumo: sí, en cualquier GPU de consumo moderna e incluso en GPUs integradas, dado el reducido tamaño del modelo.
- Opciones de despliegue: ESPnet (Text2Speech.from_pretrained), con dependencias de espeak-ng, phonemizer, parallel_wavegan, torch y soundfile. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| STOMA F1 (este modelo) | 51,08 M | no aplica (TTS) | no disponible | CC BY 4.0 | Hugging Face (ESPnet) |
| STOMA F (modelo base) | no disponible | no aplica (TTS) | no disponible | CC BY 4.0 | Hugging Face (ESPnet) |
| STOMA F2 | no disponible | no aplica (TTS) | no disponible | CC BY 4.0 | Hugging Face (ESPnet) |
| STOMA M1 | no disponible | no aplica (TTS) | no disponible | CC BY 4.0 | Hugging Face (ESPnet) |

La comparativa se limita a la familia STOMA, ya que no se dispone de datos de benchmarks ni de especificaciones de modelos TTS alternativos en griego en la información proporcionada. El modelo base F se entrenó desde cero con 4.674 clips (7:46:21) y F1 es un fine-tuning con 1.301 clips (1:46:58); F2 comparte el mismo esquema de fine-tuning con 1.301 clips (1:27:38) y una F0 media de 187,29 Hz, frente a los 200,93 Hz de F1.

## Limitaciones y advertencias

- Solo griego moderno: palabras en inglés, abreviaturas y números inusuales pueden pronunciarse incorrectamente.
- Entrenado con habla leída: no es adecuado para entrega conversacional ni para expresividad emocional alta.
- La voz pertenece a una hablante real: no debe usarse para suplantar identidad ni para engañar, y debe indicarse que el audio es sintético al compartirlo.
- Riesgo de alucinación no aplica en el sentido de generación de texto, pero sí existe riesgo de prosodia o pronunciación incorrecta en entradas fuera de dominio.
- Restricciones de licencia: CC BY 4.0 permite uso comercial con atribución; es necesario citar el corpus STOMA según el BibTeX proporcionado.
- El modelo depende de espeak-ng y de la librería phonemizer; en Windows hay que configurar la variable PHONEMIZER_ESPEAK_LIBRARY con la ruta de libespeak-ng.dll.
- No se han publicado métricas objetivas (MOS, WER, etc.) en la información disponible, por lo que la calidad subjetiva no está cuantificada.
- La salida es mono a 22.050 Hz, inferior a los 44,1 kHz o 48 kHz habituales en producción de audio de alta fidelidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/aangelakis/stoma-fastspeech2-F1
- Modelo base: https://huggingface.co/aangelakis/stoma-fastspeech2-F
- Corpus STOMA: https://huggingface.co/datasets/aangelakis/STOMA
- Voz F: https://huggingface.co/aangelakis/stoma-fastspeech2-F
- Voz M: https://huggingface.co/aangelakis/stoma-fastspeech2-M
- Voz F2: https://huggingface.co/aangelakis/stoma-fastspeech2-F2
- Voz M1: https://huggingface.co/aangelakis/stoma-fastspeech2-M1
- Voz M2: https://huggingface.co/aangelakis/stoma-fastspeech2-M2
- espeak-ng: https://github.com/espeak-ng/espeak-ng
- Paper del corpus STOMA: https://doi.org/10.1007/s10579-026-09973-1
