# FluorByte/glados-ru-qwen3-tts-0.6b

## Resumen

GLaDOS RU — Qwen3-TTS 12Hz 0.6B es un modelo de síntesis de voz (text-to-speech) con clonación de voz, especializado en ruso y basado en `Qwen3-TTS-12Hz-0.6B-Base` de Qwen. Lo publica el usuario FluorByte en Hugging Face y reproduce el timbre de GLaDOS de la localización oficial rusa de Portal 2. El problema que resuelve es la generación de voz en ruso con una identidad de voz concreta y estilo de personaje, algo que los modelos TTS genéricos no cubren sin adaptación fina.

Técnicamente es un fine-tuning con LoRA (r=32, α=64) sobre el modelo base, con el adaptador fusionado de vuelta en `model.safetensors` en formato bf16. El modelo se distribuye en modalidad Base/ICL voice clone: la inferencia exige un audio de referencia (`refs/ref_multi_4lines_22s.wav`) junto con su transcripción, que ya se incluye en el repositorio. El repo ocupa unos 2,5 GB, de los cuales 1,83 GB son pesos del talker y 0,68 GB el tokenizador de voz a 12 Hz.

Su relevancia ahora es doble: por un lado, demuestra que con un dataset pequeño (1379 réplicas de Portal 2 en ruso) y dos épocas de LoRA se puede obtener un clon de voz utilizable; por otro, deja muy clara la separación entre la licencia del código y los pesos (Apache-2.0) y los derechos del personaje y de la actriz de doblaje (Valve), que no se ceden.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3-TTS 12Hz (talker + tokenizador de voz a 12 Hz) con adaptador LoRA fusionado; modalidad Base/ICL voice clone |
| Parametros totales | No disponible con verificación (el ID del modelo indica 0.6B; el recuento de parámetros no está verificado) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos publicados en bf16) |
| Idiomas soportados | Ruso (principal), inglés |
| Licencia | Apache-2.0 para código y pesos derivados; el audio de referencia y el personaje GLaDOS quedan fuera de la licencia |
| Formato de pesos | safetensors (`model.safetensors` en bf16) + `speech_tokenizer/` en 12 Hz |

## Arquitectura y entrenamiento

El modelo parte de `Qwen3-TTS-12Hz-0.6B-Base`, un TTS neuronal de Qwen que opera con un tokenizador de voz a 12 Hz (0,68 GB en el repo) y un componente "talker" que genera los tokens de audio. Sobre esa base se entrenó un adaptador LoRA con rango 32 y α=64, tasa de aprendizaje 1e-4, durante 2 épocas sobre 1379 réplicas del doblaje ruso de Portal 2. La base y el `speaker_encoder` se mantuvieron congelados durante el entrenamiento, y el adaptador se fusionó después en `model.safetensors`.

El resultado se exporta en modalidad Base (ICL, `tts_model_type=base`), en la que el modelo no tiene una voz fija implícita sino que clona la voz a partir de un audio de referencia y su transcripción. En este repo la referencia es `refs/ref_multi_4lines_22s.wav` (cuatro líneas, unos 22 segundos), acompañada de `refs/manifest.json` con el texto. El repo incluye además `refs/prompt_ref_multi_4lines_22s.pt` como prompt de voice clone ya precalculado. No se documenta el número de tokens de entrenamiento ni el uso de RLHF/DPO.

## Capacidades

- Síntesis de voz en ruso con clonación de una voz concreta a partir de un audio de referencia y su transcripción.
- Síntesis en inglés además del ruso, según los idiomas declarados.
- Control por prompt de texto: el texto de entrada se convierte en audio WAV, con modo no streaming (`non_streaming_mode=True`) y control de longitud mediante `max_new_tokens`.
- Integración mediante API Python (`Qwen3TTSModel`, `create_voice_clone_prompt`, `generate_voice_clone`) y mediante un runner CLI (`run_local.py`) con modo de una frase y modo interactivo.
- No se documentan capacidades de tool calling, agentes, visión ni audio de entrada más allá de la referencia de voz.
- No se documenta modo de razonamiento ("thinking") ni etiquetas think.

## Casos de uso

- Doblaje o locución en ruso con timbre de personaje para vídeos y mods no comerciales: se usa `generate_voice_clone` con la referencia incrustada en `refs/` y el texto en ruso; adecuado para pruebas de doblaje y contenido personal.
- Pruebas de integración de un TTS con clonación en pipelines de audio: el runner CLI permite generar un WAV por frase y verificar la cadena `qwen_tts` → `soundfile` antes de escalar a otro modelo o a la nube.
- Asistentes de voz o mods de videojuegos en entorno personal: el modelo mantiene el timbre de GLaDOS con WER ≈ 0,12 y similitud ECAPA ≈ 0,77, suficiente para prototipos de diálogo.
- Generación de voces de relleno en ruso para prototipos de locución: al ser un TTS en bf16 con ~3,5 GB de pico de VRAM, se puede ejecutar en una GPU de gama media de escritorio.
- Investigación sobre fine-tuning con LoRA en TTS: el repo sirve de referencia reproducible (r=32, α=64, 2 épocas, 1379 réplicas) para medir cuánto dato y cuántas épocas hacen falta para clonar un timbre.
- Pruebas de calidad de pronunciación en ruso: el modelo permite medir WER y errores de acento sobre textos controlados, aunque no entiende símbolos de acento.
- Demostraciones ilegales o impersonación: no es un caso de uso permitido; el autor restringe `refs/` a uso personal no comercial.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card solo reporta métricas propias de calidad de voz:

| Metrica | Valor |
|---|---|
| WER | ≈ 0,12 |
| Similitud de voz (coseno ECAPA con el centroide del timbre) | ≈ 0,77 (0,81–0,83 en réplicas del dataset) |
| RTF en GTX 1650 | ≈ 8–9 (sin tiempo real por hardware) |
| Pico de VRAM (bf16) | ≈ 3,5 GB |

## Requisitos de hardware

- VRAM: pico ≈ 3,5 GB en bf16; tras cargar el modelo deben quedar libres al menos ≈ 0,9 GB. No se han documentado cuantizaciones alternativas.
- GPU: funciona en GTX 1650 (Turing) con `bf16` + `sdpa`; en esa arquitectura fp16 provoca NaN por desbordamiento. En GPU con Tensor Cores el rendimiento será mayor, pero no se documenta cuánto.
- Consumidor: sí cabe en GPUs de gama de entrada con al menos ~4 GB libres (GTX 1650 o superior); si el escritorio usa GPU para el navegador u otros procesos puede haber OOM.
- Despliegue: API Python de `qwen_tts` con `Qwen3TTSModel.from_pretrained` y `device_map="cuda:0"`, más el runner `run_local.py` (CLI e interactivo). No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia/throughput: RTF ≈ 8–9 en GTX 1650; no hay datos para otras GPU ni para cuantizaciones.

## Comparativa con modelos similares

No hay datos de benchmarks ni de modelos comparables en la información proporcionada; se indica como no disponible.

## Limitaciones y advertencias

- El audio de referencia `refs/ref_multi_4lines_22s.wav` y los derechos del personaje GLaDOS pertenecen a Valve y a la actriz de doblaje: quedan fuera de Apache-2.0 y solo se permiten para uso personal no comercial; no se pueden vender, republicar ni usar para suplantación.
- La licencia Apache-2.0 se aplica al código (`run_local.py`) y a los pesos derivados, no a `refs/` ni a materiales derivados del personaje.
- Sin la referencia `refs/ref_multi_4lines_22s.wav` la voz resultante es distinta; el autor indica que no se debe borrar `refs/`.
- Riesgo de alucinación/errores de pronunciación: el modelo comete errores ocasionales de acento; no entiende símbolos de acento y deforma las palabras si se añaden.
- WER ≈ 0,12 y similitud ECAPA ≈ 0,77: calidad adecuada para prototipos, no se garantiza para producción sin evaluación propia.
- No hay tiempo real por hardware: RTF ≈ 8–9 en GTX 1650.
- Solo ruso (principal) e inglés; no se documenta soporte de otros idiomas ni de emociones o prosodia controlada.
- La ventana de contexto y el límite de longitud del texto de entrada no están documentados.
- No se documentan cuantizaciones ni formatos distintos de bf16, lo que limita su despliegue en entornos sin GPU.
- En Turing es obligatorio usar bf16 y `sdpa`; fp16 produce NaN.

## Enlaces

- Hugging Face: https://huggingface.co/FluorByte/glados-ru-qwen3-tts-0.6b
- Qwen3-TTS (base): no disponible en la información proporcionada
- Otros enlaces relevantes (papers, blogs, repos, demos): no disponibles en la información proporcionada
