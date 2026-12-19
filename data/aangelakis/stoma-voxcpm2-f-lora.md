# aangelakis/STOMA-VoxCPM2-F-LoRA

## Resumen

STOMA-VoxCPM2-F-LoRA es un adaptador LoRA para el modelo de síntesis de voz VoxCPM2 (desarrollado por OpenBMB), entrenado por el usuario aangelakis para adaptar la voz del modelo base a la hablante femenina identificada como "speaker F" del corpus griego STOMA. El adaptador no es un modelo independiente: contiene únicamente los pesos LoRA y requiere cargar el modelo base `openbmb/VoxCPM2` para funcionar.

El objetivo es la síntesis de voz en griego moderno con una voz concreta y consistente, partiendo de un modelo base que ya soporta text-to-speech. El adaptador modifica el modelo de lenguaje y el transformer de difusión del sistema VoxCPM2 mediante LoRA de rango 8, entrenado sobre aproximadamente 3.900 clips de voz leída en griego de entre 3 y 30 segundos.

Es relevante porque demuestra un flujo de trabajo de adaptación de voz de bajo coste (entrenado en una única RTX 4070 Ti de 12 GB) para una lengua con menos recursos que el inglés, con evaluación de inteligibilidad publicada y licencia Apache-2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA sobre VoxCPM2 (modelo de lenguaje + diffusion transformer) |
| Parametros totales | No disponible (solo pesos LoRA; rango 8, alpha 16) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Griego (el) |
| Licencia | Apache-2.0 |
| Formato de pesos | No disponible (pesos LoRA; tamano del repo 0.0 GB) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre `openbmb/VoxCPM2`, un sistema text-to-speech que combina un modelo de lenguaje y un diffusion transformer (DiT) junto con un decoder AudioVAE. El LoRA se activa sobre ambos componentes (`enable_lm: true`, `enable_dit: true`) y no sobre las proyecciones (`enable_proj: false`), con rango 8, alpha 16 y dropout 0.0.

Los datos de entrenamiento provienen del corpus STOMA, concretamente la hablante F: voz leída en griego, clips de 3 a 30 segundos, aproximadamente 3.900 clips. El audio se remuestreó a 16 kHz (tasa del encoder AudioVAE), aunque el modelo genera salida a 48 kHz. Se usó una tasa de aprendizaje de 1e-4, weight decay de 0.01, warm-up de 100 pasos y `max_batch_tokens: 2048` en una única RTX 4070 Ti de 12 GB. El checkpoint publicado corresponde al paso 1500 de un plan de 2000. El preprocesado de texto normalizó espacios y mapeó letras latinas visualmente similares a letras griegas, dejando intactos extranjerismos y acrónimos. La validación se realizó con sesiones de grabación completas reservadas (aproximadamente el 5 % de los grupos de sesión).

## Capacidades

- Síntesis de voz (text-to-speech) en griego moderno con la voz de la hablante F del corpus STOMA.
- Generación de audio a 48 kHz a partir de texto griego.
- Adaptación de estilo de voz mediante LoRA sobre el modelo base VoxCPM2.
- Carga y descarga dinámica del adaptador en tiempo de ejecución (`load_lora`, `unload_lora`, `set_lora_enabled`).
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso ni multilingüismo más allá del griego.

## Casos de uso

- Audiolibros y narración en griego: el adaptador permite generar narraciones con una voz femenina consistente a partir de texto griego, usando el modelo base VoxCPM2 con el LoRA cargado.
- Locuciones para contenidos educativos: generación de material de audio en griego para cursos, con la ventaja de que la evaluación de inteligibilidad reportada (CER 1,60 %, WER 4,65 %) es cercana a la de grabaciones reales.
- Prototipado de asistentes de voz en griego: integración en pipelines de TTS para probar interfaces conversacionales en griego antes de invertir en grabaciones profesionales.
- Accesibilidad y lectura de textos: conversión de documentos griegos a audio para personas con discapacidad visual, aprovechando la salida a 48 kHz.
- Investigación en síntesis de voz de bajos recursos: el adaptador sirve como referencia reproducible de ajuste LoRA de VoxCPM2 para una lengua con menos datos, entrenado en una GPU de consumo.
- Generación de datos sintéticos para entrenamiento: producción de audio griego etiquetado como sintético para aumentar corpus de ASR, con la advertencia de etiquetar el audio como generado por IA.
- Demostraciones y pruebas de calidad de voz: los ejemplos publicados en la model card permiten evaluar la voz antes de integrarla en un producto.

## Benchmarks y rendimiento

Evaluación de inteligibilidad únicamente: 40 frases de validación reservadas, transcritas con `openai/whisper-large-v3-turbo` sin ajuste, y puntuadas con CER y WER tras normalizar mayúsculas, acentos y puntuación.

| Sistema | CER | WER |
|---|---|---|
| Grabaciones reales (suelo del evaluador) | 1,70 % | 5,14 % |
| Modelo base VoxCPM2 | 2,53 % | 6,90 % |
| Este adaptador (paso 1500) | 1,60 % | 4,65 % |

La muestra es pequeña y diferencias de décimas están dentro del ruido. No se realizó prueba de escucha formal.

## Requisitos de hardware

- Entrenamiento realizado en una única RTX 4070 Ti de 12 GB, lo que indica que el ajuste LoRA es viable en GPU de consumo.
- VRAM de inferencia: no disponible en la información proporcionada; depende del modelo base VoxCPM2 y de la precisión usada.
- GPU recomendadas: no disponible; el entrenamiento se hizo en RTX 4070 Ti, pero no se documentan requisitos de inferencia.
- Opciones de despliegue: librería `voxcpm` (instalación vía `pip install voxcpm huggingface_hub soundfile`); no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.
- Nota práctica: en Windows puede fallar la carga por errores de `torch.compile` o Triton; se recomienda pasar `optimize=False` a `VoxCPM.from_pretrained`.

## Comparativa con modelos similares

No se han publicado comparativas con otros adaptadores o modelos TTS en la información disponible. Como referencia interna, el propio modelo base VoxCPM2 sin adaptador obtiene CER 2,53 % y WER 6,90 % en la misma evaluación, frente a 1,60 % y 4,65 % del adaptador.

| Modelo | Parametros | Contexto | Rendimiento (CER/WER) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| STOMA-VoxCPM2-F-LoRA | No disponible (LoRA rango 8) | No disponible | 1,60 % / 4,65 % | Apache-2.0 | Hugging Face |
| VoxCPM2 (base) | No disponible | No disponible | 2,53 % / 6,90 % | Apache-2.0 | Hugging Face |
| Otros modelos TTS en griego | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Entrenado solo con voz leída de una hablante y un único entorno de grabación; no se ha probado con otros estilos, emociones ni condiciones ruidosas.
- La pronunciación de números, abreviaturas y nombres extranjeros puede ser poco fiable; se recomienda escribir números como palabras.
- Los clips de entrenamiento tenían entre 3 y 30 segundos, por lo que entradas muy cortas (una sola palabra) pueden ser menos estables.
- Es necesario escribir letras griegas reales, no caracteres latinos visualmente similares.
- La calidad y el ancho de banda del audio dependen en gran medida del decoder preentrenado de VoxCPM2; el adaptador solo modifica el modelo de lenguaje y el diffusion transformer.
- La evaluación es solo de inteligibilidad, con 40 frases y un transcriptor automático; no sustituye a una prueba de escucha humana.
- Riesgo de uso indebido: reproduce la voz de una persona real; el autor advierte de no usarlo para suplantación, fraude o desinformación, y de etiquetar el audio como generado por IA.
- Restricciones de licencia: los pesos del adaptador son Apache-2.0 (licencia del modelo base); el corpus STOMA es CC-BY-4.0 y requiere atribución.
- Sesgos conocidos: no disponibles en la información proporcionada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/aangelakis/STOMA-VoxCPM2-F-LoRA
- Modelo base: https://huggingface.co/openbmb/VoxCPM2
- Dataset STOMA: https://huggingface.co/datasets/aangelakis/STOMA
- Artículo STOMA (DOI): https://doi.org/10.1007/s10579-026-09973-1
- Muestras de audio: samples/001.wav, samples/002.wav, samples/003.wav, samples/004.wav, samples/005.wav (en el repositorio del modelo)
