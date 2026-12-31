# malaiwah/whisper-large-v3-turbo-FLARE

## Resumen
`whisper-large-v3-turbo-FLARE` es un paquete de cores de inferencia firmados y optimizados para el modelo `openai/whisper-large-v3-turbo` (809 M de parámetros, licencia MIT). Lo publica el usuario `malaiwah` bajo la librería `flare` y el runtime oficial `NVIDIA/hyperflare-inference` (binario `flare`). No es un modelo entrenado desde cero: es una redistribución del checkpoint de Whisper turbo empaquetada como grafos CUDA de cero sincronización con host, orientada a GPUs NVIDIA Blackwell de arquitectura `SM120`.

El problema que resuelve es la latencia de servicio en producción: los cores ejecutan 7 grafos CUDA (`init`, `restore`, `snapshot`, `resume`, `audio_encode`, `prefill_448`, `decode_1`), calculan el espectrograma log-mel de 128 bins directamente en GPU y ofrecen endpoints compatibles con OpenAI para transcripción (`POST /v1/audio/transcriptions`) y traducción de voz a inglés (`POST /v1/audio/translations`), con detección automática de idioma dentro del grafo.

Es relevante ahora porque demuestra una vía de despliegue de ASR de 809 M en tarjetas de consumo: la rama `gb202-compact` usa bloques `MXFP8` y ocupa 1,60 GiB de VRAM pico en una RTX 5090, con latencias de 25-36 ms por clip de 5-7 s, entre 1,6 y 1,9 veces más rápidas que `transformers` en BF16 según los datos publicados por el autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder tipo Whisper (encoder bidireccional de 32 capas; decoder de 4 capas con dimensión 1280, variante "turbo") |
| Parametros totales | 809 M (según la model card; el dato corresponde al modelo base) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en número de tokens; ventana de audio de 30 s (formato Whisper estándar, 448 posiciones de prefill) |
| Tipos de cuantizacion | BF16 (rama `gb202`, STFT/Mel en FP32) y `b12x` blockscaled MXFP8 sobre 232 lineales de encoder y decoder (rama `gb202-compact`) |
| Idiomas soportados | 100 idiomas de reconocimiento (incluido cantonés `<|yue|>`) y traducción de cualquier idioma a inglés; la model card no publica la lista completa |
| Licencia | MIT |
| Formato de pesos | Cores `flare` / Hyperflare (grafos CUDA firmados); el repositorio ocupa 2,6 GB |

Datos adicionales de despliegue por rama:

| Rama | GPU objetivo | Precisión | Tamaño del core en disco | VRAM en reposo | VRAM pico |
|---|---|---|---:|---:|---:|
| `gb202` | RTX PRO 6000 Blackwell (96 GB, SM120) | BF16 | 1,52 GiB | 2,21 GiB (2266 MiB) | 2,21 GiB |
| `gb202-compact` | RTX 5090 (32 GB, SM120) | MXFP8 | 0,89 GiB | 1,60 GiB (1636 MiB) | 1,60 GiB |

## Arquitectura y entrenamiento
La arquitectura subyacente es el Whisper turbo de OpenAI: un encoder bidireccional de 32 capas sobre representaciones de audio y un decoder autorregresivo de 4 capas y dimensión 1280, más estrecho que el decoder de 32 capas del Whisper large-v3 original. El empaquetado FLARE añade: cálculo de espectrograma log-mel Slaney de 128 bins en GPU (Hann periódica de 400 puntos, salto de 160 a 16.000 Hz), caché cruzada de KV en el decoder preproyectada en 4 capas dentro del grafo `audio_encode`, detección de idioma de un token sin sincronización con host (rango `50259..50358`) dentro de `prefill_448`, y decodificación de un token por iteración en `decode_1`.

No hay información sobre entrenamiento propio: el paquete parte del checkpoint `openai/whisper-large-v3-turbo` (commit `41f01f3fe87f28c78e2fbf8b568835947dd65ed9`) y no documenta datos, volumen de tokens, composición del corpus ni técnicas de ajuste como RLHF o DPO. Sí se documenta la técnica de optimización: grafos CUDA sin sincronización con el host, proyecciones MXFP8 con escalado por bloques en 232 lineales y soporte de `<|startofprev|>` como prompt de contexto condicionado por dominio. Ambos cores están firmados por el publicador `malaiwah` (clave con huella `a27fb5f0ad61e2016e0ff4d78c4952ceaae655a77a950c1f6cf7de50e257a2f1`).

## Capacidades
- Reconocimiento automático de voz (ASR) multilingüe con 100 idiomas y detección automática de idioma en el grafo cuando se omite el parámetro `language`.
- Traducción de voz a inglés desde cualquier idioma soportado mediante `POST /v1/audio/translations`.
- Condicionado por prompt de contexto con `<|startofprev|>` para vocabulario técnico o de dominio (por ejemplo, términos de nombres propios y siglas).
- Segmentación de hablantes (diarización) mediante integración complementaria con `pyannote.audio`: `pyannote/speaker-diarization-3.1` si el acceso restringido está autorizado, o embeddings de hablante de 256 dimensiones de `pyannote/wespeaker-voxceleb-resnet34-LM` con clustering aglomerativo por coseno como alternativa sin acceso restringido.
- Interfaz compatible con OpenAI para los endpoints de transcripción, traducción y `/v1/models`.
- Soporte de audio en ventanas de hasta 30 s por invocación, espectrograma y encoder ejecutados íntegramente en GPU.
- No dispone de capacidades de visión, generación de texto libre ni tool calling: el modelo es exclusivamente de voz.

## Casos de uso
- Atención al cliente automatizada multilingüe: el endpoint de transcripción con detección automática de idioma permite recibir audio de un cliente sin especificar el idioma, y la ventana de 30 s cubre turnos de conversación típicos con latencias de 25-40 ms por clip según los datos del autor.
- Subtitulado y transcripción de reuniones técnicas: el prompt de contexto con `<|startofprev|>` (por ejemplo, indicando "Hyperflare, Kokoro, CUDA, Helios") mejora la transcripción de jerga y acrónimos, y la integración con pyannote añade etiquetas de hablante en formato RTTM y JSON.
- Traducción de voz en tiempo casi real: `POST /v1/audio/translations` convierte directamente audio en mandarín, inglés o mezclas bilingües a inglés sin cadena ASR más traducción de texto, con 25-37 ms por clip de 5-7 s en las ramas `gb202`.
- Creación de datasets de voz: transcripción masiva de grabaciones en 100 idiomas aprovechando el bajo consumo de VRAM (1,60 GiB en `gb202-compact`), lo que permite ejecutar el servicio junto a otros pipelines en la misma GPU de 32 GB.
- Análisis de llamadas y compliance: diarización más transcripción con idioma automático para identificar quién dijo qué en grabaciones de hablantes múltiples, exportando el resultado a RTTM y JSON procesables.
- Sustitución de despliegues existentes de Whisper en producción: al exponer una API compatible con OpenAI sobre el modelo `openai/whisper-large-v3-turbo`, los clientes existentes que usan esos endpoints pueden migrar cambiando únicamente la URL de servicio y ganando aproximadamente 1,6 a 2,9 veces en latencia frente a `transformers` en BF16.
- Evaluación y benchmarking de GPU: las dos ramas permiten comparar BF16 frente a MXFP8 en la misma carga de trabajo y medir el impacto en coincidencia exacta de transcripción, útil para decidir si la cuantización de 8 bits es aceptable para un dominio concreto.

## Benchmarks y rendimiento

Datos de latencia publicados por el autor (qualificación en RTX PRO 6000 Blackwell SM120, binario `flare` `457614a1`); la columna de coincidencia indica si la salida codiciosa coincide exactamente con `transformers`:

| Carga de trabajo | Duración del clip | `transformers` BF16 | Flare `gb202` BF16 | Flare `gb202-compact` MXFP8 | Coincidencia exacta BF16 / MXFP8 |
|---|---:|---:|---:|---:|---|
| Voz técnica en inglés, transcripción con LID automática | 6,92 s | 71,3 ms | 38,3 ms (1,86x) | 31,6 ms | Sí / No |
| Voz técnica en inglés, transcripción con prompt `<|startofprev|>` | 6,92 s | 108,6 ms | 37,2 ms (2,92x) | 31,7 ms | Sí / Sí |
| Voz en mandarín, transcripción con LID automática `<|zh|>` | 7,00 s | 73,9 ms | 40,6 ms (1,82x) | 35,2 ms | No / No |
| Mandarín a inglés, traducción con LID automática | 7,00 s | 75,2 ms | 43,1 ms (1,74x) | 36,6 ms | Sí / Sí |
| Bilingüe mandarín-inglés, transcripción con LID automática | 5,58 s | 47,1 ms | 28,8 ms (1,64x) | 25,5 ms | Sí / Sí |
| Bilingüe mandarín-inglés a inglés, traducción con LID automática | 5,58 s | 46,9 ms | 28,8 ms (1,63x) | 25,5 ms | Sí / Sí |

La model card menciona además una tabla de paridad de transcripciones y traducciones entre `transformers.WhisperForConditionalGeneration`, `gb202` y `gb202-compact`, pero el contenido extraído está truncado en la fila `en_transcribe_domain_prompt`, por lo que no se pueden recoger esos valores.

No hay resultados publicados de benchmarks estándar (WER por idioma, MMLU, HumanEval, GSM8K ni equivalentes de ASR) en la información disponible.

## Requisitos de hardware
- VRAM pico: 1,60 GiB (1636 MiB) con la rama `gb202-compact` en MXFP8 y 2,21 GiB (2266 MiB) con `gb202` en BF16. El tamaño en reposo coincide con el pico en ambos casos.
- GPU objetivo declaradas: NVIDIA RTX PRO 6000 Blackwell de 96 GB para `gb202` y NVIDIA RTX 5090 de 32 GB para `gb202-compact`, ambas `SM120`. El headroom declarado en la RTX 5090 supera los 28 GiB.
- Cabe en GPU de consumo en el caso de la RTX 5090 (Blackwell, `SM120`). No hay datos sobre compatibilidad con generaciones anteriores (Ada, Ampere) ni con GPUs de AMD o Apple; las etiquetas `blackwell` y `sm120` sugieren que los cores están compilados específicamente para esa arquitectura.
- Despliegue: únicamente mediante el runtime `flare` oficial de `NVIDIA/hyperflare-inference`, con registro previo de la clave del publicador (`flare trust add`) y descarga de una rama concreta (`hf download ... --revision gb202-compact`). No se documenta soporte de vLLM, llama.cpp, Ollama, TGI ni `transformers` para estos cores.
- Latencia medida: 25,5 a 43,1 ms por clip de 5,58 a 7,00 s en servidor Blackwell SM120. El throughput por segundo de audio procesado no viene desglosado, aunque se puede estimar en torno a 110-230 veces tiempo real según el clip.
- La diarización con pyannote se ejecuta como proceso Python complementario (`examples/diarize_with_flare.py`) y requiere sus propios recursos, no incluidos en las cifras de VRAM del core.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto / ventana | Licencia | Despliegue | Rendimiento comparado |
|---|---|---|---|---|---|
| `malaiwah/whisper-large-v3-turbo-FLARE` | 809 M | Ventana de audio de 30 s | MIT | Runtime `flare` en Blackwell SM120 | 25,5-43,1 ms por clip de 5,6-7,0 s |
| `openai/whisper-large-v3-turbo` (base) | 809 M | Ventana de audio de 30 s | MIT | `transformers`, vLLM, Whisper oficial | 46,9-108,6 ms por clip en `transformers` BF16 según el autor |
| `openai/whisper-large-v3` | No disponible en la información | Ventana de audio de 30 s | MIT | `transformers`, Whisper oficial | No disponible; decoder de 32 capas frente a las 4 del turbo |

La comparación cuantitativa solo está disponible entre las dos ramas FLARE y el mismo checkpoint servido con `transformers` en BF16. No se han proporcionado datos frente a `whisper-large-v3` completo, modelos de ASR de terceros ni frente a otros runtimes de inferencia rápida de Whisper, por lo que esa comparativa figura como no disponible.

## Limitaciones y advertencias
- El repositorio es una obra de empaquetado de runtime, no un modelo nuevo: hereda todas las limitaciones de `openai/whisper-large-v3-turbo`, incluidos posibles sesgos de reconocimiento de acentos, variedades dialectales y jerga no representadas en el entrenamiento original.
- Riesgo de alucinación de texto en audio con silencios largos, ruido o música, comportamiento conocido de la familia Whisper. El uso de prompts `<|startofprev|>` puede sesgar la transcripción hacia el vocabulario del prompt.
- Fiabilidad de idiomas: los datos del autor muestran coincidencia exacta con `transformers` en 5 de 6 pruebas a nivel de clip, pero la transcripción en mandarín no coincide exactamente ni en BF16 ni en MXFP8; dos cargas tampoco coinciden en MXFP8. Las diferencias por token no se cuantifican y no hay medidas de WER.
- La cuantización MXFP8 no es equivalente en salida a BF16 en todos los casos (una de las seis cargas probadas marca `False` en coincidencia exacta), por lo que debe validarse por dominio antes de usarla en producción.
- Dependencia de hardware y software muy estricta: cores compilados para NVIDIA Blackwell `SM120` y ejecutables únicamente con el binario `flare`; no hay alternativa documentada en otras GPUs ni en librerías estándar como `transformers` o vLLM.
- La validación del publicador exige añadir su clave al almacén de confianza del runtime; sin registrar `publisher.json` el core no se carga. Revisar la procedencia de la clave antes de desplegar.
- Licencia MIT del modelo base, que permite uso comercial, pero no se documentan los términos del binario `NVIDIA/hyperflare-inference` ni de los cores firmados en el repositorio; conviene revisar la licencia del runtime por separado.
- La diarización depende de `pyannote/speaker-diarization-3.1` con acceso restringido; la alternativa sin acceso restringido solo aporta embeddings de hablante y clustering, con precisión potencialmente inferior.
- El modelo está pensado solo para audio: no admite visión, texto libre ni llamadas a herramientas. La longitud máxima de audio por invocación no se explicita más allá de la ventana estándar de Whisper de 30 s y el prefill de 448 posiciones.
- El repositorio tenía 0 descargas y 0 likes en el momento de la consulta y fue creado y actualizado el 31 de diciembre de 2026, por lo que no existe evidencia de adopción por la comunidad ni de validación independiente de las cifras publicadas.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/malaiwah/whisper-large-v3-turbo-FLARE
- Modelo base: https://huggingface.co/openai/whisper-large-v3-turbo
- Repositorio de referencia de pyannote: https://github.com/pyannote/pyannote-audio
- Runtime citado en la model card: `NVIDIA/hyperflare-inference` (binario `flare`, revisión `457614a1`); no se proporciona URL directa en la información disponible.
- Clave del publicador: https://huggingface.co/malaiwah/whisper-large-v3-turbo-FLARE/raw/gb202/publisher.json
- Script de diarización: `examples/diarize_with_flare.py` dentro del repositorio del modelo.
- Dataset de hablantes para la alternativa sin acceso restringido: https://huggingface.co/pyannote/wespeaker-voxceleb-resnet34-LM
