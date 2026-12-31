# akal-lm/Akal-STT-ID

## Resumen

Akal-STT-ID es un modelo de reconocimiento automático del habla (ASR) para indonesio y terminología islámica, desarrollado por Muhammad Luqni Baehaqi dentro de la Akal LM Research Initiative (Indonesia). Se trata de un fine-tuning con LoRA (r=16) sobre `openai/whisper-small`, entrenado con el subconjunto `id_id` de `google/fleurs` y cuantizado a GGML Q5_0 para su uso con `whisper.cpp`.

El modelo resuelve un problema muy concreto: la transcripción de voz en indonesio en entornos sin GPU, con un único fichero de 167,11 MB que consume aproximadamente 175 MB de RAM y decodifica audios de 5 a 15 segundos en unos 5,8 a 8,4 segundos sobre una CPU estándar. Incluye además una capa determinista de normalización de texto inverso (ITN) orientada a expresiones indonesias e islámicas: importes en rupias, horas con zona horaria, temperaturas, porcentajes y citas religiosas.

Su relevancia actual radica en el despliegue en el borde (edge AI) completamente offline: forma parte de un ecosistema junto a Akal-Voice-ID (TTS) y Akal-1B (LLM), pensado para aplicaciones locales en Indonesia sin conexión a internet ni aceleración por hardware.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Whisper (transformer encoder-decoder) fine-tuneado desde `openai/whisper-small` |
| Parametros totales | No disponible (el modelo base `whisper-small` tiene 244 millones; el autor no indica el recuento exacto tras el fine-tuning) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (ventana de audio de 30 segundos propia de Whisper) |
| Tipos de cuantizacion | GGML Q5_0 (fichero `akal-stt-id-q5_0.bin`, 167,11 MB) |
| Idiomas soportados | Indonesio (`id`) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGML / binario para `whisper.cpp` |

## Arquitectura y entrenamiento

El modelo parte de `openai/whisper-small`, un transformer encoder-decoder diseñado para transcripción de audio, y se ajusta mediante LoRA con rango 16. El conjunto de entrenamiento declarado es `google/fleurs`, restringido al locale `id_id` (indonesio de Indonesia). No se especifican en la model card el número de tokens, las épocas, la tasa de aprendizaje ni si hubo etapas adicionales de alineación o refuerzo.

Tras el fine-tuning, los pesos se convierten y cuantizan a GGML Q5_0 para ejecutarse con `whisper.cpp`. El autor acompaña el modelo con dos utilidades: un módulo de ITN determinista (`itn_id.py`) que transforma la salida oral en texto escrito estándar (por ejemplo, `"250.000 rupiah"` a `Rp 250.000`, `"pukul 9 lewat 30 menit waktu indonesia barat"` a `09:30 WIB`, `"65 persen"` a `65%`) y un filtro VAD adaptativo basado en RMS (`vad_gate.py`) que recorta los silencios antes de la inferencia para reducir el coste en CPU.

## Capacidades

- Transcripción de voz a texto en indonesio, con reconocimiento de terminología islámica (por ejemplo, `shalat`, `wudhu`, `istinbath`, `fiqih`, `QS. Al-Baqarah`, `HR. Bukhari`, `SWT`, `SAW`).
- Normalización de texto inverso (ITN) determinista para importes en rupias, horas y zonas horarias, temperaturas, porcentajes y citas religiosas.
- Detección de actividad de voz (VAD) adaptativa por RMS para descartar segmentos de silencio.
- Ejecución 100 % offline sobre CPU, sin necesidad de GPU.
- No se documentan capacidades de tool calling, razonamiento multi-paso, visión, audio generativo ni modo de razonamiento explícito.

## Casos de uso

- Transcripción de sermones y clases religiosas: el modelo reconoce vocabulario islámico y normaliza citas como `QS. Al-Baqarah` o `HR. Bukhari`, lo que facilita generar actas o resúmenes de charlas en mezquitas sin conexión.
- Atención al cliente en pequeños comercios (UMKM): la normalización de importes (`Rp 250.000`) y horas (`09:30 WIB`) permite convertir notas de voz de clientes en pedidos o registros estructurados directamente en texto estándar.
- Dictado de informes en oficinas sin GPU: con 175 MB de RAM y decodificación en 5,8-8,4 segundos para audios de 5-15 segundos, es viable en portátiles modestos para transcribir notas de reunión.
- Aplicaciones de accesibilidad en dispositivos de bajo coste: la ejecución offline en CPU permite integrar subtítulos o transcripción en dispositivos sin conectividad ni acelerador gráfico.
- Pipelines de voz a texto para ecosistemas locales: al combinarse con Akal-Voice-ID (TTS) y Akal-1B (LLM), permite construir asistentes conversacionales íntegramente en local para usuarios indonesios.
- Procesado por lotes de grabaciones en servidores sin GPU: el bajo consumo de memoria permite ejecutar varias instancias en paralelo en una máquina CPU para transcribir archivos de audio de forma masiva.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card únicamente reporta métricas operativas: fichero de 167,11 MB, consumo de RAM aproximado de 175 MB y tiempos de decodificación de 5,8 a 8,4 segundos para audios de 5 a 15 segundos en una CPU estándar.

## Requisitos de hardware

- VRAM estimada: no aplica; el modelo está pensado para ejecución en CPU. Consumo de RAM aproximado de 175 MB.
- GPU recomendadas: no se requieren ni se documentan; el autor indica explícitamente que funciona sin GPU.
- Compatibilidad con GPU de consumo: irrelevante para el caso de uso declarado, aunque `whisper.cpp` puede ejecutarse con aceleración opcional si el entorno la ofrece.
- Opciones de despliegue: `whisper.cpp` y su envoltorio Python `pywhispercpp` (con `huggingface-hub`, `soundfile` y `numpy`). El autor publica un starter pack en GitHub con VAD, ITN y descarga automática.
- Latencia y throughput: decodificación de 5,8 a 8,4 segundos para audios de 5 a 15 segundos en CPU estándar; no se especifican cifras de throughput ni el hardware exacto empleado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto de audio | Idiomas | Licencia | Formato | Notas |
|---|---|---|---|---|---|---|
| Akal-STT-ID | No disponible (base `whisper-small`, 244 M) | Ventana Whisper de 30 s | Indonesio | Apache-2.0 | GGML Q5_0 | Fine-tuning LoRA con ITN islámico y VAD |
| openai/whisper-small | 244 M | Ventana Whisper de 30 s | Multilingüe | MIT | Safetensors, GGML | Modelo base; sin ITN específico ni vocabulario islámico adaptado |
| whisper.cpp (whisper-small GGML) | 244 M | Ventana Whisper de 30 s | Multilingüe | MIT | GGML | Misma arquitectura sin ajuste al indonesio ni normalización local |

No se dispone de datos de benchmarks que permitan comparar el rendimiento cualitativo de Akal-STT-ID frente a estas alternativas.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan análisis de sesgo; el entrenamiento se limita a `google/fleurs` en `id_id`, por lo que el dominio y la variedad dialectal pueden ser reducidos.
- Riesgo de alucinación: como todo modelo Whisper, puede generar transcripciones plausibles en segmentos con ruido o silencio; el VAD incluido mitiga parte del problema, pero no lo elimina.
- Limitaciones de contexto e idioma: solo indonesio; no se garantiza un rendimiento correcto en otros idiomas o en code-switching con inglés.
- Restricciones de licencia: Apache-2.0 permite uso comercial con atribución; conviene revisar también la licencia del modelo base `openai/whisper-small` (MIT) y las condiciones de `google/fleurs`.
- Caveats para producción: el modelo tiene 0 descargas y 0 likes en Hugging Face, por lo que carece de validación comunitaria; la fecha de creación registrada (2026-12-31) es inusual y conviene verificarla antes de adoptarlo. No hay benchmarks públicos que respalden las cifras de latencia declaradas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/akal-lm/Akal-STT-ID
- Modelo base: https://huggingface.co/openai/whisper-small
- Dataset: https://huggingface.co/datasets/google/fleurs
- Starter pack en GitHub: https://github.com/luqni/akal-starter
- Portal Akal LM: https://luqni.github.io/akal-lm-web/
- Modelo TTS relacionado: https://huggingface.co/akal-lm/Akal-Voice-ID
- Modelo LLM relacionado: https://huggingface.co/akal-lm/Akal-1B-GGUF
