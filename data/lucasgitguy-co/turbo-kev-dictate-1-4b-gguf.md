# Lucasgitguy-co/Turbo-Kev-Dictate-1.4B-GGUF

## Resumen
Turbo-Kev-Dictate-1.4B-GGUF es la version cuantizada en formato GGUF del modelo Lucasgitguy-co/Turbo-Kev-Dictate-1.4B, un modelo multimodal de voz a texto disenado para dictado: recibe audio y devuelve texto limpio, eliminando muletillas y disfluencias. Lo desarrolla Lucasgitguy-co y se distribuye bajo licencia Apache-2.0 con pesos en GGUF para su uso con llama.cpp.

El modelo combina un codificador de audio derivado de Whisper (incluido en los ficheros mmproj) con un modelo de texto de aproximadamente 773 millones de parametros (los metadatos del Hub indican 772.845.888 parametros de pesos), empaquetado en un total de 1.4B. Se apoya en la arquitectura Ultravox y esta entrenado con datasets de dictado y reconocimiento de habla en ingles (DisfluencySpeech, FLEURS, VoxPopuli y un dataset propio).

Es relevante como ejemplo de despliegue local de ASR con limpieza de texto integrada, pero el propio autor advierte de que la release no supera sus criterios de calidad: en pruebas held-out el modelo fusionado obtiene peor WER que Whisper-turbo en habla leida limpia y en grabaciones largas. Se publica tal cual para inspeccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Multimodal audio-texto basada en Ultravox (codificador de audio Whisper + modelo de texto tipo transformer) |
| Parametros totales | 772.845.888 (pesos del modelo de texto segun metadatos del Hub); el nombre comercial indica 1.4B incluyendo el codificador de audio |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 8192 tokens (valor usado en el ejemplo de llama-server con `-c 8192`) |
| Tipos de cuantizacion | BF16, Q8_0, Q6_K, Q5_K_M (recomendada), Q4_K_M (no se publica por fallar la regla de calidad); mmproj en f16 y q8_0 |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache-2.0 (el codificador Whisper incluido en mmproj es MIT de OpenAI) |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento
El modelo sigue el patron Ultravox: un codificador de audio Whisper (en los ficheros mmproj) proyecta las representaciones acusticas al espacio del modelo de texto, que genera la transcripcion limpia. El repositorio separa el modelo de texto (BF16, Q8_0, Q6_K, Q5_K_M) del proyector multimodal (mmproj en f16 y q8_0), y ofrece ademas un bundle de un solo fichero que contiene el par recomendado y debe desempaquetarse antes de usarlo con llama.cpp.

El entrenamiento emplea el dataset propio Lucasgitguy-co/turbo-kev-dictate-data junto con amaai-lab/DisfluencySpeech, google/fleurs y facebook/voxpopuli. No se dispone de datos sobre numero de tokens, composicion exacta del dataset ni si se aplicaron tecnicas de RLHF o DPO. El autor documenta el proceso de calibracion y fine-tuning en los directorios `calibration/` y `training/` del repositorio, y publica la herramienta lvw-calibrate en GitHub.

## Capacidades
- Reconocimiento automatico de habla (ASR) en ingles a partir de audio en wav, mp3 o flac.
- Limpieza de dictado: eliminacion de muletillas y disfluencias (el criterio G1 del autor pasa).
- Modo texto: admite una transcripcion pegada como mensaje de usuario (sin audio) y devuelve el texto limpio.
- Servidor compatible con la API OpenAI (`/v1/chat/completions`), enviando el audio como parte `input_audio`.
- Interfaz de linea de comandos mediante `llama-mtmd-cli` con `--audio` y prompt "Transcribe.".
- No se documentan capacidades de vision, tool calling, agentes ni razonamiento multi-paso.

## Casos de uso
- Dictado local en escritorio: transcribir notas de voz grabadas en wav, mp3 o flac y obtener texto limpio sin muletillas, ejecutando el modelo con llama.cpp en CPU o GPU consumer.
- Limpieza de transcripciones existentes: enviar al servidor en modo texto una transcripcion ya generada por otro ASR para eliminar disfluencias, aprovechando que el modelo acepta texto sin audio.
- Prototipos de asistentes de voz en ingles: integrar el endpoint OpenAI-compatible de llama-server en una aplicacion que envia audio como `input_audio` y recibe la transcripcion.
- Evaluacion e investigacion de ASR con disfluencias: comparar el comportamiento del modelo frente a Whisper-turbo usando los conjuntos de prueba y las puertas de calidad documentadas por el autor.
- Despliegue en entornos con recursos limitados: el par recomendado (Q5_K_M de 593 MB + mmproj q8_0 de 736 MB) ocupa aproximadamente 1,3 GB, lo que permite ejecutarlo en portatiles sin GPU dedicada.
- Canalizacion de audio a texto en pipelines de datos: procesar lotes de grabaciones cortas en ingles mediante llama-server con temperatura 0 para obtener salidas deterministas.

## Benchmarks y rendimiento

| Modelo de texto | Tamano | G1 dis WER | G2 FLEURS | G2 LibriSpeech | G3 kept | Se publica |
|---|---:|---:|---:|---:|---:|---|
| BF16 | 1558 MB | 6.37 | 8.81 | 3.42 | 64.95% | si |
| Q8_0 | 834 MB | 6.35 | 8.79 | 3.36 | 64.95% | si |
| Q6_K | 647 MB | 6.33 | 8.85 | 3.42 | 65.98% | si |
| Q5_K_M | 593 MB | 6.33 | 8.72 | 3.42 | 64.43% | si |
| Q4_K_M | 542 MB | 8.28 | 9.24 | 3.44 | 63.4% | no (falla la regla) |

El par q8_0 mmproj con Q5_K_M obtiene G1 6.35, FLEURS 8.78 y LibriSpeech 3.44.

El autor indica que la release gate falla en G2_fleurs-en-test, G3 y G5: el modelo fusionado es peor que Whisper-turbo en habla leida limpia (FLEURS 8.81 vs 5.74 WER) y en grabaciones largas (30.85 vs 11.64), y solo transcribe el 64.95% de las preguntas dictadas en lugar de responderlas. Si pasa la eliminacion de muletillas (G1). No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware
- VRAM estimada: el par recomendado (Q5_K_M de 593 MB + mmproj q8_0 de 736 MB) suma aproximadamente 1,3 GB de pesos; con overhead de contexto de 8192 tokens se puede ejecutar en menos de 2 GB de memoria.
- GPU recomendadas: cualquier GPU consumer con 2-4 GB de VRAM es suficiente; tambien funciona en CPU.
- Cabe en GPU consumer: si, practicamente en cualquier GPU moderna, e incluso en portatiles sin GPU dedicada.
- Opciones de despliegue: llama.cpp (`llama-mtmd-cli` y `llama-server` con `--mmproj` y `--jinja`), y el bundle `Turbo-Kev-Dictate-bundle.gguf` tras desempaquetarlo con `gguf_bundle.py unpack`. No se documenta soporte para vLLM, TGI u Ollama.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Turbo-Kev-Dictate-1.4B-GGUF | 772.845.888 (texto) | 8192 | FLEURS 8.81 WER; LibriSpeech 3.42; G3 64.95% | Apache-2.0 (Whisper MIT) | GGUF en Hugging Face |
| Whisper-turbo (referencia del autor) | no disponible | no disponible | FLEURS 5.74 WER; grabaciones largas 11.64 WER | MIT (segun el autor) | no disponible en esta ficha |
| Whisper-turbo + limpieza de texto (recomendacion del autor) | no disponible | no disponible | Mejor WER que el modelo fusionado | MIT (segun el autor) | no disponible en esta ficha |

## Limitaciones y advertencias
- El autor marca la release gate como fallida: el modelo es peor que Whisper-turbo en habla leida limpia (FLEURS 8.81 vs 5.74 WER) y en grabaciones largas (30.85 vs 11.64).
- Solo transcribe el 64.95% de las preguntas dictadas en lugar de responderlas, por lo que no debe usarse como asistente conversacional.
- Solo soporta ingles; no hay evidencia de rendimiento en otros idiomas.
- Riesgo de alucinacion y errores de transcripcion no cuantificado fuera de los conjuntos de prueba del autor.
- La cuantizacion Q4_K_M falla la regla de calidad del autor (G1 8.28, FLEURS 9.24) y no se publica; no debe usarse.
- El bundle de un solo fichero no se puede cargar directamente en llama.cpp: requiere desempaquetarlo primero.
- Licencia Apache-2.0 para el modelo, pero el codificador Whisper incluido en mmproj es MIT de OpenAI; revisar `NOTICE` y `LICENSE-whisper-MIT.txt`.
- Para dictado en produccion, el propio autor recomienda Whisper-turbo seguido de una limpieza de texto.

## Enlaces
- Repositorio GGUF: https://huggingface.co/Lucasgitguy-co/Turbo-Kev-Dictate-1.4B-GGUF
- Modelo base: https://huggingface.co/Lucasgitguy-co/Turbo-Kev-Dictate-1.4B
- Dataset propio: https://huggingface.co/datasets/Lucasgitguy-co/turbo-kev-dictate-data
- Dataset DisfluencySpeech: https://huggingface.co/datasets/amaai-lab/DisfluencySpeech
- Dataset FLEURS: https://huggingface.co/datasets/google/fleurs
- Dataset VoxPopuli: https://huggingface.co/datasets/facebook/voxpopuli
- Herramienta de calibracion: https://github.com/Gitguy268/lvw-calibrate
- llama.cpp: https://github.com/ggml-org/llama.cpp
