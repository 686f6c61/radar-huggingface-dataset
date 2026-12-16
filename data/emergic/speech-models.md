# emergic/speech-models

## Resumen

Emergic speech models es un repositorio de modelos de voz empaquetados en formato ONNX con cuantización int8, distribuidos por Emergic para su uso local en aplicaciones de notas de reunión, notas de voz y dictado. No se trata de un único modelo, sino de una colección de cinco carpetas que cubren transcripción automática multilingüe, diarización de hablantes, verificación de voz y dos alternativas de reconocimiento de voz en hindi. Todos los modelos están pensados para ejecutarse en CPU mediante ONNX Runtime, sin enviar audio a la nube.

La pieza principal es `parakeet-ultra-int8`, derivada de Parakeet TDT 0.6B v3 de NVIDIA y post-entrenada por Moondream, que cubre inglés y 24 idiomas europeos. Se complementa con `nemotron-3-diarization-int8` de NVIDIA para identificar quién habla, `koyal-hi-int8` (Adalat AI, 120M) e `indicconformer-hi-int8` (AI4Bharat) para hindi, y `campplus-speaker` (3D-Speaker CAM++) para huella de voz. El repositorio ocupa 1,5 GB y se publica bajo licencias por carpeta, con atribución obligatoria en varios componentes.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | No disponible (modelos de ASR y diarización basados en transformers/Conformer según los modelos base; detalle por carpeta no especificado) |
| Parámetros totales | No disponible (Parakeet TDT 0.6B v3: 0,6B; Koyal Hindi: 120M; resto no disponible) |
| Parámetros activos | No aplica (no se indica que sean MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | int8 (cuantización de pesos) |
| Idiomas soportados | en, hi, de, fr, es, it, pt, ru, uk, hr, sl, lv, lt, et, fi, sv, da, nl, pl, cs, sk, hu, ro, bg, el, mt |
| Licencia | other (per-folder: CC-BY-4.0, MIT, Apache-2.0 según carpeta) |
| Formato de pesos | ONNX (int8) |

## Arquitectura y entrenamiento

El repositorio agrupa cinco modelos independientes, cada uno con su propio origen y proceso de preparación. `parakeet-ultra-int8` parte de NVIDIA Parakeet TDT 0.6B v3, post-entrenado por Moondream y exportado a ONNX con cuantización int8. `nemotron-3-diarization-int8` deriva de NVIDIA Nemotron-3 Diarization, orientado a segmentación de hablantes. `koyal-hi-int8` usa el modelo Koyal Hindi ASR 120M de Adalat AI con el front-end `preprocessor.onnx` (nemo80.onnx de onnx-asr 0.12.0) sin modificar los pesos de Koyal. `indicconformer-hi-int8` es IndicConformer Hindi de AI4Bharat, exportado y cuantizado por Emergic. `campplus-speaker` es el modelo CAM++ de 3D-Speaker de Alibaba, convertido a ONNX por el proyecto k2-fsa sherpa-onnx.

Los cambios respecto a los modelos upstream se limitan a la cuantización int8 de pesos y a la exportación a ONNX cuando procede, según se detalla en el LICENSE de cada carpeta. Emergic fija cada descarga a una revisión del repositorio y verifica el SHA-256 de cada fichero antes de su uso. No se proporcionan datos sobre número de tokens de entrenamiento, composición del dataset ni procesos de RLHF o DPO.

## Capacidades

- Reconocimiento automático de voz (ASR) en inglés y 24 idiomas europeos con `parakeet-ultra-int8`.
- Reconocimiento de voz en hindi con dos opciones: `koyal-hi-int8` (modelo por defecto desde el 26 de noviembre de 2026) e `indicconformer-hi-int8` (segunda alternativa).
- Diarización de hablantes: identificación de quién habla y cuándo, hasta 8 voces, con `nemotron-3-diarization-int8`.
- Verificación de hablante / huella de voz con `campplus-speaker`, para marcar la voz propia del usuario como "You".
- Ejecución íntegra en CPU mediante ONNX Runtime, sin salida de audio del equipo.
- Procesamiento local orientado a privacidad (el audio no abandona el ordenador).
- No se documentan capacidades de tool calling, agentes, visión ni audio generativo.

## Casos de uso

- Notas de reunión automáticas: combinar `parakeet-ultra-int8` para la transcripción y `nemotron-3-diarization-int8` para separar hasta 8 voces permite generar actas con atribución de intervenciones sin subir audio a la nube.
- Dictado por voz en escritorio: `parakeet-ultra-int8` en ONNX int8 se ejecuta en CPU, lo que facilita integrar dictado multilingüe en aplicaciones de escritorio sin GPU ni conexión.
- Notas de voz personales: transcripción local de grabaciones cortas en cualquiera de los 25 idiomas soportados, con privacidad total al no salir el audio del equipo.
- Identificación de la voz propia: `campplus-speaker` permite etiquetar automáticamente los segmentos del usuario como "You" en transcripciones de reuniones o llamadas.
- Transcripción en hindi para mercados indios: `koyal-hi-int8` (120M, ligero) o `indicconformer-hi-int8` como alternativas para aplicaciones de voz en hindi con requisitos de cómputo reducidos.
- Verificación de hablante en control de acceso o autenticación local: `campplus-speaker` sirve para comparar huellas de voz sin depender de servicios externos.
- Pipeline de subtitulado o indexación de audio multilingüe: el conjunto de modelos permite transcribir y etiquetar hablantes en 25 idiomas en un mismo flujo local.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: no aplica para ejecución en CPU; los modelos están cuantizados a int8 y pensados para ONNX Runtime en CPU. No se especifican requisitos de VRAM para ejecución en GPU.
- GPU recomendadas: no disponible (el diseño apunta a CPU; no se documentan GPUs concretas).
- Cabe en consumer GPU: no disponible; el objetivo declarado es ejecución en CPU.
- Opciones de despliegue: ONNX Runtime (mencionado explícitamente). No se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.
- Tamaño del repositorio completo: 1,5 GB; el modelo principal Parakeet TDT 0.6B v3 en int8 y Koyal Hindi 120M son los componentes más pesados.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Emergic speech models (parakeet-ultra-int8) | 0,6B (Parakeet TDT 0.6B v3) | No disponible | CC-BY-4.0 | ONNX int8, CPU |
| NVIDIA Parakeet TDT 0.6B v3 | 0,6B | No disponible | No disponible en la información | Upstream de parakeet-ultra |
| Adalat AI Koyal Hindi 120M | 120M | No disponible | CC-BY-4.0 | ONNX, hindi |
| AI4Bharat IndicConformer (Hindi) | No disponible | No disponible | MIT | ONNX int8, hindi |

No se dispone de datos de rendimiento comparativo entre estas alternativas en la información proporcionada.

## Limitaciones y advertencias

- Licencia por carpeta: cada componente tiene su propia licencia (CC-BY-4.0, MIT, Apache-2.0 u "other"); es obligatorio revisar el LICENSE de cada carpeta antes de uso comercial.
- Atribución obligatoria a Adalat AI en `koyal-hi-int8` y a NVIDIA/Moondream en `parakeet-ultra-int8`.
- El front-end `preprocessor.onnx` de `koyal-hi-int8` proviene de onnx-asr (MIT) y no contiene pesos de Koyal; su licencia debe respetarse por separado.
- La diarización está limitada a un máximo de 8 voces según la model card.
- No se documentan sesgos conocidos, tasas de alucinación ni límites de longitud de audio o contexto.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; es un paquete recién publicado (creado el 26 de noviembre de 2026), por lo que la validación comunitaria es escasa.
- La licencia global figura como "other" con esquema per-folder, lo que complica la gestión de cumplimiento en producción.
- No se especifican requisitos de memoria RAM ni latencias, por lo que el dimensionamiento debe hacerse empíricamente.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/emergic/speech-models
- Sitio de Emergic: https://emergic.com
- Modelo base Parakeet: https://huggingface.co/moondream/parakeet-ultra
- Modelo base diarización: https://huggingface.co/nvidia/Nemotron-3-Diarization
- Modelo base Koyal Hindi: https://huggingface.co/adalat-ai/koyal-hi-120m-1.0
- Modelo base IndicConformer: https://huggingface.co/ai4bharat/indicconformer_stt_hi_hybrid_rnnt_large
- Repositorio anterior: naklitechie/steno-speech-models (en Hugging Face)
