# bight-sts-triage/android-models

## Resumen

`bight-sts-triage/android-models` no es un modelo de lenguaje único, sino un repositorio que agrupa cuatro exportaciones ONNX de modelos preexistentes, empaquetadas para una aplicación Android de investigación de triaje por voz (speech-to-speech) en oromo y árabe. El autor, `bight-sts-triage`, no entrena ningún modelo desde cero: convierte a ONNX modelos ya publicados y, en algunos casos, reduce la precisión de los pesos (int8 o fp16) para que puedan ejecutarse en dispositivos móviles. El repositorio ocupa 3,4 GB y está etiquetado con `onnx`, `android` y licencia `other`.

El conjunto cubre la cadena completa de un asistente de voz: reconocimiento automático del habla (ASR) con `asr-orm-ethio` (basado en `badrex/Ethio-ASR-oromo`, a su vez derivado de `facebook/w2v-bert-2.0`), traducción automática con `mt-nllb-600m` (destilado de `facebook/nllb-200-distilled-600M`), y síntesis de voz (TTS) con `tts-orm-mms` y `tts-ara-mms` (ambos de la familia MMS de Meta). Es relevante porque ilustra un patrón de despliegue offline de pipelines de voz multilingües en Android, aunque su alcance es acotado a un prototipo de investigación y no a un producto médico.

La licencia es mixta y restrictiva en parte: el ASR es CC-BY-4.0, pero los tres modelos restantes son CC-BY-NC-4.0, lo que limita su uso a fines no comerciales. El autor advierte explícitamente de que no es un dispositivo médico y que no cuenta con el aval de los autores originales.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Pipeline de modelos ONNX: ASR basado en w2v-BERT 2.0, MT basado en NLLB-200 destilado (600M), TTS basados en MMS |
| Parámetros totales | no disponible (el único dato concreto es el MT: NLLB-200 destilado de 600M) |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | int8 y fp16 (según carpeta; el MT usa fp16) |
| Idiomas soportados | oromo (ASR y TTS) y árabe (TTS); traducción multilingüe vía NLLB-200 |
| Licencia | `other` (mixta: CC-BY-4.0 para ASR, CC-BY-NC-4.0 para MT y TTS) |
| Formato de pesos | ONNX |

## Arquitectura y entrenamiento

El repositorio no documenta entrenamiento propio: son conversiones de modelos existentes a ONNX, con cuantización int8 o reducción a fp16 en algunos casos. El componente ASR `asr-orm-ethio` se apoya en `facebook/w2v-bert-2.0`, un modelo de representación del habla basado en transformers con atención convolucional, adaptado al oromo por `badrex/Ethio-ASR-oromo`. El componente de traducción `mt-nllb-600m` es un destilado de NLLB-200 (No Language Left Behind) de Meta, un transformer encoder-decoder multilingüe; aquí se exporta en fp16. Los dos TTS (`tts-orm-mms` y `tts-ara-mms`) provienen de la familia MMS (Massively Multilingual Speech) de Meta, orientada a síntesis de voz en muchas lenguas.

No se especifican en la información disponible el número de tokens de entrenamiento, la composición del dataset, ni si hubo RLHF/DPO. Tampoco se documentan innovaciones técnicas propias más allá de la conversión a ONNX y la reducción de precisión para despliegue en Android. La cadena ASR → MT → TTS sugiere un diseño de triaje por voz totalmente offline, pero no se detalla el enrutado entre idiomas ni el formato de las entradas y salidas.

## Capacidades

- Reconocimiento automático del habla en oromo (`asr-orm-ethio`).
- Traducción automática multilingüe mediante NLLB-200 destilado (`mt-nllb-600m`), con cobertura amplia de lenguas del modelo base.
- Síntesis de voz en oromo (`tts-orm-mms`) y en árabe (`tts-ara-mms`).
- Ejecución offline en Android mediante ONNX Runtime (implícito en el etiquetado `onnx` y `android`).
- Pipeline speech-to-speech completo: voz de entrada → texto → traducción → voz de salida.
- No se documentan tool calling, function calling, capacidades de agente, razonamiento multi-paso, visión ni audio más allá del propio pipeline de voz.
- No se documenta modo de razonamiento (thinking mode) ni etiquetas think.

## Casos de uso

- Triaje por voz en oromo en entornos sin conectividad: el ASR transcribe la consulta del usuario y el TTS responde en la misma lengua, todo ejecutado en el dispositivo. Adecuado por el diseño offline y la cuantización int8/fp16.
- Triaje por voz con salida en árabe: el pipeline puede reconocer oromo, traducir con NLLB y sintetizar en árabe, útil en contextos de atención multilingüe donde el personal no comparte la lengua del paciente.
- Investigación en interacción voz-máquina de bajos recursos: sirve como banco de pruebas para evaluar ASR y TTS de lenguas poco representadas en Android.
- Prototipado de aplicaciones de salud comunitaria offline: el aviso de "no es un dispositivo médico" lo sitúa como herramienta de investigación, no de diagnóstico.
- Evaluación de pipelines ONNX en dispositivos móviles: permite medir latencia y consumo de un ASR + MT + TTS cuantizados en hardware Android.
- Docencia y demostraciones de traducción multilingüe en el borde: el componente NLLB-200 destilado de 600M permite mostrar traducción de muchas lenguas con un modelo compacto.
- Integración en apps de asistencia humanitaria: escenarios de campo con conectividad intermitente donde se necesita voz en oromo y árabe sin depender de la nube.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El repositorio está pensado para ejecución en Android (CPU/NPU del dispositivo), no para GPU de servidor.
- GPU recomendadas: no aplica para el caso de uso previsto; para pruebas en escritorio con ONNX Runtime se podría usar cualquier GPU compatible, pero no se documenta.
- ¿Cabe en GPU de consumo? El componente MT (NLLB-200 destilado, 600M en fp16) es ligero y cabría en GPUs de consumo; el resto de componentes son modelos de voz de tamaño no especificado. No hay datos oficiales de VRAM.
- Opciones de despliegue: ONNX Runtime (formato nativo del repo); no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `bight-sts-triage/android-models` | Pipeline ASR+MT+TTS en ONNX | no disponible (MT: 600M) | no disponible | Mixta (CC-BY-4.0 y CC-BY-NC-4.0) | Hugging Face |
| `facebook/nllb-200-distilled-600M` | MT multilingüe | 600M | no disponible | CC-BY-NC-4.0 | Hugging Face |
| `facebook/mms-tts-orm` / `facebook/mms-tts-ara` | TTS | no disponible | no aplica | CC-BY-NC-4.0 | Hugging Face |
| `badrex/Ethio-ASR-oromo` (base `facebook/w2v-bert-2.0`) | ASR | no disponible | no aplica | CC-BY-4.0 | Hugging Face |

La comparativa directa es limitada porque este repositorio es un empaquetado de los modelos de la tabla, no un modelo nuevo. Frente a los originales, la diferencia está en el formato ONNX, la cuantización y el empaquetado para Android.

## Limitaciones y advertencias

- No es un dispositivo médico: el autor lo declara explícitamente; no debe usarse para diagnóstico ni decisiones clínicas.
- Licencia mixta: el ASR es CC-BY-4.0, pero MT y TTS son CC-BY-NC-4.0, lo que prohíbe el uso comercial de esos componentes.
- Sin aval de los autores originales: el autor indica que no se implica respaldo por parte de Meta ni de los creadores de los modelos base.
- Sesgos y alucinaciones: no documentados, pero heredados de los modelos originales (NLLB, MMS, w2v-BERT), que pueden presentar sesgos lingüísticos y errores de traducción o síntesis.
- Cobertura de idiomas limitada: el ASR y el TTS cubren oromo y árabe; no se documentan otras lenguas de entrada o salida.
- Sin datos de benchmarks, latencia ni requisitos de hardware: dificulta la evaluación en producción.
- Repositorio con 0 descargas y 0 likes: sin validación comunitaria ni evidencia de uso.
- Fecha de creación futura (2026-12-13) en los metadatos: conviene verificar la integridad y procedencia del repositorio.
- No se documentan limitaciones de contexto ni de ventana de entrada para el ASR o el TTS.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/bight-sts-triage/android-models
- Modelo ASR base: https://huggingface.co/badrex/Ethio-ASR-oromo
- Modelo ASR original: https://huggingface.co/facebook/w2v-bert-2.0
- Modelo MT original: https://huggingface.co/facebook/nllb-200-distilled-600M
- TTS oromo: https://huggingface.co/facebook/mms-tts-orm
- TTS árabe: https://huggingface.co/facebook/mms-tts-ara
- Licencia CC-BY-4.0: https://creativecommons.org/licenses/by/4.0/
- Licencia CC-BY-NC-4.0: https://creativecommons.org/licenses/by-nc/4.0/
