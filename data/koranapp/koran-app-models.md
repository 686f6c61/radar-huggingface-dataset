# KoranApp/koran-app-models

## Resumen

KoranApp/koran-app-models es un repositorio de modelos de reconocimiento automático del habla (ASR) en árabe orientado a la recitación del Corán, publicado por el desarrollador KoranApp. El artefacto principal es `quran-letters-int8-v1.onnx`, una copia sin modificar del modelo cuantizado a int8 de `mrmuminov/quran-fastconformer-ctc-ar`, que a su vez deriva de `nvidia/stt_ar_fastconformer_hybrid_large_pcd_v1.0`. El objetivo es que una aplicación móvil descargue el modelo una sola vez y realice la inferencia completamente en el dispositivo, sin depender de la nube.

El modelo emplea una arquitectura FastConformer híbrida con cabeza CTC, especializada en árabe y ajustada al dominio de la recitación coránica. El repositorio incluye además dos artefactos antiguos en formato ggml para whisper.cpp (variantes q5_0 y q8_0 de modelos Whisper ajustados al Corán), marcados como obsoletos. La relevancia actual reside en su enfoque de ASR offline en dispositivo para una tarea de nicho con requisitos de privacidad y latencia estrictos, distribuido bajo licencia CC BY 4.0.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | FastConformer híbrida con CTC (según modelo base NVIDIA) |
| Parámetros totales | no disponible |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | int8 (ONNX); q5_0 y q8_0 en los artefactos ggml obsoletos |
| Idiomas soportados | árabe (ar) |
| Licencia | CC BY 4.0 (artefacto ONNX); Apache-2.0 (artefactos ggml obsoletos) |
| Formato de pesos | ONNX (int8); ggml (q5_0, q8_0) en los artefactos obsoletos |
| Tamaño del repositorio | 1.0 GB |
| Tamaño del artefacto principal | 174 MB (`quran-letters-int8-v1.onnx`) |
| Pipeline | automatic-speech-recognition |
| SHA-256 (ONNX int8) | `acfecea696b8ab2e99cf40cd7463bc3a4e323a4771dd7e54db372d076d51a97c` |

## Arquitectura y entrenamiento

El modelo principal es una FastConformer híbrida con decodificación CTC, heredada de `nvidia/stt_ar_fastconformer_hybrid_large_pcd_v1.0` y ajustada al dominio coránico por mrmuminov en `quran-fastconformer-ctc-ar` (versión `8610bef`). La variante distribuida aquí es una copia sin cambios del archivo `onnx/model_int8.onnx`, cuantizada a int8 para reducir el tamaño y facilitar la inferencia en dispositivo. No se dispone de detalles sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo etapas de ajuste con RLHF o DPO.

Los artefactos obsoletos corresponden a modelos Whisper convertidos a ggml para whisper.cpp: `quran-turbo-q5_0-v1.bin` deriva de `baristiran/whisper-turbo-quran` (basado en OpenAI Whisper large-v3-turbo, MIT) y `quran-small-q8_0-v1.bin` deriva de `deepdml/whisper-small-ar-quran-mix-norm` (basado en Whisper small, MIT). En ambos casos solo se modificó el formato y la cuantización, manteniendo los pesos originales.

## Capacidades

- Reconocimiento automático del habla en árabe, orientado específicamente a la recitación del Corán.
- Decodificación CTC sobre arquitectura FastConformer híbrida.
- Inferencia completamente offline en dispositivo tras una única descarga del modelo.
- Ejecución mediante runtime ONNX para el artefacto principal.
- Ejecución mediante whisper.cpp para los artefactos ggml obsoletos.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, visión ni audio más allá del ASR.
- Capacidad multilingüe limitada al árabe según la metadata del repositorio.

## Casos de uso

- Aplicaciones móviles de aprendizaje del Corán: el modelo se descarga una vez (174 MB) y permite reconocer la recitación del usuario sin conexión, lo que es adecuado para entornos con conectividad limitada o requisitos de privacidad.
- Verificación de recitación en tiempo real: la arquitectura CTC y el tamaño reducido en int8 permiten ejecutar la inferencia en el dispositivo con baja latencia, facilitando la retroalimentación inmediata al usuario.
- Evaluación de pronunciación de letras coránicas: el nombre del artefacto (`quran-letters-int8-v1`) sugiere un ajuste orientado a la identificación de letras, útil en ejercicios de aprendizaje guiado.
- Transcripción offline de sesiones de recitación: permite generar transcripciones de audio almacenadas localmente sin enviar datos a servidores externos.
- Integración en aplicaciones educativas sin backend: al no requerir infraestructura de servidor, reduce costes operativos y simplifica el despliegue.
- Procesamiento por lotes en dispositivo de grabaciones de recitación: el formato ONNX es compatible con runtimes de inferencia locales que permiten procesar varios audios en el propio dispositivo.
- Migración desde whisper.cpp: los artefactos ggml obsoletos permiten a aplicaciones existentes basadas en whisper.cpp mantener compatibilidad mientras se adopta el modelo ONNX principal.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM/RAM estimada: el artefacto ONNX int8 ocupa 174 MB en disco; la memoria en tiempo de ejecución depende del runtime y de la longitud del audio, pero es compatible con dispositivos de gama media.
- GPU recomendadas: no disponible; el modelo está diseñado para inferencia en dispositivo (CPU/NPU/GPU móvil) mediante ONNX Runtime.
- Compatibilidad con GPU de consumo: viable en GPU de consumo gracias al tamaño reducido en int8, aunque no se especifican modelos concretos.
- Opciones de despliegue: ONNX Runtime (artefacto principal); whisper.cpp (artefactos ggml obsoletos). No se documenta soporte para vLLM, Ollama ni TGI, al tratarse de un modelo ASR y no de un LLM.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Tamaño | Idioma | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| KoranApp/koran-app-models (ONNX int8) | FastConformer CTC | 174 MB | Árabe | CC BY 4.0 | Hugging Face |
| mrmuminov/quran-fastconformer-ctc-ar | FastConformer CTC | no disponible | Árabe | no disponible | Hugging Face |
| nvidia/stt_ar_fastconformer_hybrid_large_pcd_v1.0 | FastConformer híbrida | no disponible | Árabe | CC BY 4.0 | Hugging Face |
| baristiran/whisper-turbo-quran | Whisper large-v3-turbo | no disponible | Árabe | MIT (base) | Hugging Face |
| deepdml/whisper-small-ar-quran-mix-norm | Whisper small | no disponible | Árabe | MIT (base) | Hugging Face |

Los modelos comparables son los propios orígenes del repositorio; no se dispone de datos de benchmarks para establecer una comparación cuantitativa de rendimiento.

## Limitaciones y advertencias

- El modelo está especializado en árabe y en el dominio de la recitación coránica; su rendimiento fuera de ese dominio no está documentado.
- No se han publicado benchmarks, por lo que el rendimiento real frente a alternativas no puede verificarse con datos.
- El artefacto principal es una copia sin modificar de un modelo de terceros; los derechos de los modelos originales pertenecen a sus autores.
- Los artefactos ggml están marcados como obsoletos y no se recomienda su uso en nuevos desarrollos.
- La licencia CC BY 4.0 exige atribución; los artefactos ggml tienen licencia Apache-2.0, distinta de la del artefacto principal.
- No se documentan sesgos conocidos ni tasas de alucinación específicas.
- Al ser un modelo ASR, no ofrece capacidades de generación de texto, razonamiento ni tool calling.

## Enlaces

- https://huggingface.co/KoranApp/koran-app-models
- https://huggingface.co/mrmuminov/quran-fastconformer-ctc-ar
- https://huggingface.co/nvidia/stt_ar_fastconformer_hybrid_large_pcd_v1.0
- https://huggingface.co/baristiran/whisper-turbo-quran
- https://huggingface.co/deepdml/whisper-small-ar-quran-mix-norm
- https://creativecommons.org/licenses/by/4.0/
- https://www.apache.org/licenses/LICENSE-2.0
