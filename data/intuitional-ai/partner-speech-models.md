# intuitional-ai/partner-speech-models

## Resumen

`intuitional-ai/partner-speech-models` no es un modelo entrenado por su autor, sino un repositorio espejo que agrupa los modelos de voz que el servidor de [Partner](https://github.com/Intuitional-ai/partner) descarga en el primer uso. El objetivo es eliminar la dependencia de repositorios de terceros: cada fichero es copia byte a byte del original en la revisión indicada y el servidor verifica su `sha256` antes de cargarlo. Todo el procesamiento de voz a texto ocurre en el servidor del propio usuario, sin paso por la nube.

El paquete cubre dos tareas: reconocimiento automático del habla (ASR) y verificación de hablante. Para ASR incluye tres variantes de Whisper de OpenAI (large-v3-turbo, small.en y base.en), pensadas como transcripción final con distinto coste computacional, más NVIDIA Nemotron Speech Streaming EN 0.6B en formato ONNX, orientado a transcripción en vivo mientras se habla. Para identificar quién habla incluye SpeechBrain ECAPA-TDNN (`spkrec-ecapa-voxceleb`), que genera voiceprints.

El repositorio ocupa 5,5 GB, declara únicamente inglés y una licencia mixta que agrega las licencias de cada componente (MIT para Whisper, NVIDIA Open Model License para Nemotron y Apache-2.0 para ECAPA-TDNN). Es relevante para quien despliegue Partner en local y quiera auditar o precachear los artefactos de voz sin depender de la disponibilidad de los repos upstream.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Whisper large-v3-turbo, small.en, base.en); streaming ASR (Nemotron Speech Streaming EN 0.6B); ECAPA-TDNN (verificacion de hablante) |
| Parametros totales | no disponible (Nemotron: 0,6 B; Whisper: no disponible en la informacion) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible; Nemotron se distribuye en ONNX |
| Idiomas soportados | en (ingles) |
| Licencia | mixta: MIT (Whisper), NVIDIA Open Model License (Nemotron), Apache-2.0 (ECAPA-TDNN) |
| Formato de pesos | safetensors y ONNX |

## Arquitectura y entrenamiento

El repositorio no entrena nada: redistribuye artefactos upstream sin modificar. Los tres modelos Whisper son transformers encoder-decoder de OpenAI entrenados para ASR; `large-v3-turbo` es la variante reducida del decoder que prioriza velocidad manteniendo la calidad de transcripción, mientras que `small.en` y `base.en` son versiones solo-inglés de menor tamaño para transcripción más ligera. Nemotron Speech Streaming EN 0.6B es un modelo de NVIDIA de 0,6 mil millones de parámetros orientado a ASR en streaming, aquí en una conversión ONNX realizada por altunenes (repositorio `parakeet-rs`), lo que permite inferencia incremental con salida de palabras mientras el usuario habla. ECAPA-TDNN de SpeechBrain es una red de embeddings de hablante que produce vectores (voiceprints) para verificación e identificación.

No se dispone de datos sobre número de tokens de entrenamiento, composición del dataset, ni si hubo RLHF o DPO en ninguno de los componentes; esa información corresponde a las model cards upstream, no incluidas en la información proporcionada. La innovación práctica del repositorio es de empaquetado y verificación de integridad, no algorítmica: revisiones fijadas (`41f01f3f`, `e8727524`, `911407f4`, `26684938`, `0f99f2d0`) y comprobación `sha256` por fichero.

## Capacidades

- Transcripción de voz a texto en inglés con Whisper large-v3-turbo (calidad alta), small.en (intermedia) y base.en (la más ligera).
- ASR en streaming con Nemotron Speech Streaming EN 0.6B: emisión de palabras en vivo durante el habla.
- Verificación e identificación de hablante mediante voiceprints de ECAPA-TDNN.
- Procesamiento íntegramente local en el servidor del usuario, sin llamadas a la nube.
- Verificación de integridad de cada fichero por `sha256` antes de su uso.
- Soporte de inferencia ONNX (Nemotron) además de pesos safetensors (Whisper, ECAPA-TDNN).
- No se documentan tool calling, capacidades de agente, visión, audio generativo ni modo de razonamiento.

## Casos de uso

- Transcripción de reuniones en local: Whisper large-v3-turbo produce el texto final de grabaciones en inglés con buena calidad, ejecutándose en el servidor propio del equipo sin enviar audio a terceros.
- Subtitulado por lotes con recursos limitados: las variantes small.en y base.en permiten procesar grandes volúmenes de audio en hardware modesto a cambio de menor precisión.
- Dictado o asistencia en vivo: Nemotron Streaming EN 0.6B en ONNX emite palabras mientras el usuario habla, adecuado para interfaces de voz interactivas.
- Diarización y control de acceso por voz: ECAPA-TDNN genera voiceprints para verificar si quien habla es el usuario registrado o para separar interlocutores en una grabación.
- Despliegue air-gapped o con requisitos de privacidad: al ser un espejo con revisiones fijadas y verificación de hash, permite precachear los modelos y operar sin acceso a Hugging Face ni a repositorios de terceros.
- Auditoría de cadena de suministro: equipos que necesitan demostrar que los pesos de voz no han sido alterados pueden usar este repositorio y sus comprobaciones `sha256` como parte del pipeline.
- Integración en el servidor de Partner: cualquier despliegue de Partner que active funciones de voz descarga estos artefactos en el primer arranque; el repositorio sirve como origen controlado de esa descarga.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita. Como referencia de orden de magnitud, Whisper large-v3-turbo requiere varios GB de VRAM en precisión nativa; small.en y base.en son sustancialmente más ligeros; Nemotron 0.6B en ONNX y ECAPA-TDNN son los componentes más pequeños del paquete.
- GPU recomendadas: no disponible en la información proporcionada.
- Compatibilidad con GPU de consumo: no disponible; los modelos pequeños (base.en, small.en, Nemotron 0.6B) son los candidatos más plausibles para hardware de consumo, pero no se confirma en la información.
- Opciones de despliegue: el paquete está pensado para el servidor de Partner; Nemotron se distribuye en ONNX (compatible con ONNX Runtime), y Whisper/ECAPA-TDNN en safetensors. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Idiomas | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| partner-speech-models (este repo) | varios componentes; Nemotron 0.6 B | en | safetensors, ONNX | mixta (MIT, NVIDIA Open Model License, Apache-2.0) | Espejo verificado de modelos upstream para el servidor de Partner |
| openai/whisper-large-v3-turbo | no disponible | multilingue | safetensors | MIT | Original upstream del componente ASR principal |
| nvidia/nemotron-speech-streaming-en-0.6b | 0,6 B | en | no disponible en la informacion | NVIDIA Open Model License | Original upstream del componente de streaming |
| speechbrain/spkrec-ecapa-voxceleb | no disponible | no aplica (embeddings de hablante) | no disponible en la informacion | Apache-2.0 | Original upstream de verificacion de hablante |

La comparativa relevante no es de rendimiento sino de rol: este repositorio no compite con los modelos upstream, los replica con revisiones fijadas y verificación de hash.

## Limitaciones y advertencias

- Solo inglés: todos los componentes declaran `en`; no hay soporte multilingüe documentado.
- Licencia mixta: el uso comercial exige revisar cada licencia por separado, en particular la NVIDIA Open Model License de Nemotron, que impone condiciones propias distintas de MIT o Apache-2.0.
- No es un modelo entrenado por el autor: cualquier limitación, sesgo o riesgo de alucinación de transcripción proviene de los modelos upstream y debe consultarse en sus model cards.
- Riesgo de errores de transcripción en audio con ruido, acentos no nativos o vocabulario técnico; no se documentan tasas de error (WER) en la información disponible.
- La verificación de hablante con ECAPA-TDNN no es un sistema de autenticación robusto por sí sola; no se documentan umbrales ni métricas de falsos positivos.
- El repositorio está pensado para el servidor de Partner; usarlo fuera de ese contexto requiere gestionar manualmente la carga de cada componente.
- Dependencia de las revisiones fijadas: si un upstream cambia, este espejo no se actualiza automáticamente.
- Sin descargas ni likes registrados en el momento de la consulta; no hay evidencia de uso en producción por terceros.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/intuitional-ai/partner-speech-models
- Servidor de Partner: https://github.com/Intuitional-ai/partner
- Licencias del repositorio: https://huggingface.co/intuitional-ai/partner-speech-models/tree/main/LICENSES
- Whisper large-v3-turbo (upstream): https://huggingface.co/openai/whisper-large-v3-turbo
- Whisper small.en (upstream): https://huggingface.co/openai/whisper-small.en
- Whisper base.en (upstream): https://huggingface.co/openai/whisper-base.en
- Nemotron Speech Streaming EN 0.6B (upstream): https://huggingface.co/nvidia/nemotron-speech-streaming-en-0.6b
- Conversión ONNX de Nemotron (altunenes/parakeet-rs): https://huggingface.co/altunenes/parakeet-rs
- ECAPA-TDNN de SpeechBrain (upstream): https://huggingface.co/speechbrain/spkrec-ecapa-voxceleb
