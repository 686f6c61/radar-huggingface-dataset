# LuoRogers/sensevoice-small-webgpu-fp16

## Resumen

SenseVoiceSmall (WebGPU FP16 ONNX) es un repackaging no oficial del modelo de reconocimiento automático del habla FunAudioLLM/SenseVoiceSmall, convertido a ONNX en precisión FP16 y empaquetado específicamente para inferencia en el navegador mediante WebGPU. Lo publica el usuario LuoRogers dentro del proyecto BiliSponsorCut, una extensión de navegador orientada a detectar y saltar segmentos patrocinados en vídeos de Bilibili.

El modelo resuelve la transcripción de audio multilingüe (chino, inglés, japonés, coreano y cantonés) ejecutándose íntegramente en cliente, sin enviar audio a servidores externos. Su relevancia radica en que demuestra un flujo viable de ASR local en navegador: pesos de ~448 MiB en FP16, vocabulario SentencePiece de 25.055 entradas y parámetros de normalización CMVN extraídos en un JSON de ~12 KiB, todo servido desde Hugging Face y consumible por una extensión WebGPU.

No es una release oficial de Alibaba ni de FunAudioLLM: se trata de pesos convertidos y redistribuidos bajo la licencia del modelo upstream, con el único propósito de facilitar su uso en el proyecto mencionado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo ASR derivado de FunAudioLLM/SenseVoiceSmall; grafo ONNX exportado con layout sherpa-onnx) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (se recomienda trocear el audio en segmentos de ~15 s separados por silencios) |
| Tipos de cuantizacion | FP16 (única variante publicada en este repo) |
| Idiomas soportados | zh, en, ja, ko, yue |
| Licencia | other (sujeta a los términos de la licencia del modelo upstream FunASR / SenseVoice) |
| Formato de pesos | ONNX (`model.fp16.onnx`, ~448 MiB) + `tokens.txt` (SentencePiece, 25.055 entradas) + `cmvn.json` (~12 KiB) |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna del modelo base SenseVoiceSmall (número de capas, dimensiones, mecanismo de atención o si incorpora componentes no transformer). Lo que sí se documenta en este repositorio es el contrato de preprocesado y el formato de exportación: el grafo ONNX proviene de una exportación con layout `sherpa-onnx` convertida a FP16, y se acompaña de los parámetros de normalización extraídos del modelo upstream.

El pipeline de características es explícito: audio de entrada a 16 kHz mono PCM escalado a `[-32768, 32767]` (`normalize_samples = 0`), extracción de FBank Kaldi de 80 dimensiones, aplicación de LFR con `lfr_m=7` y `lfr_n=6`, y normalización CMVN usando `neg_mean` e `inv_stddev` de `cmvn.json`. No se proporcionan datos sobre tokens de entrenamiento, composición del dataset ni si hubo etapas de RLHF o DPO.

## Capacidades

- Reconocimiento automático del habla (ASR) multilingüe en chino, inglés, japonés, coreano y cantonés.
- Inferencia en navegador mediante WebGPU, sin dependencia de servidores externos.
- Ejecución con pesos FP16 en ONNX, compatible con el layout de exportación de sherpa-onnx.
- Procesado de audio troceado por silencios en ventanas de ~15 s para controlar latencia y memoria en WebGPU.
- Integración con la extensión BiliSponsorCut mediante descarga por URL o importación manual de los tres ficheros (`model.fp16.onnx`, `tokens.txt`, `cmvn.json`).
- No se documentan capacidades de tool calling, agentes, visión, audio generation ni modo de razonamiento extendido.

## Casos de uso

- Transcripción local de vídeos en Bilibili: la extensión BiliSponsorCut descarga los pesos desde Hugging Face (o hf-mirror.com) y transcribe el audio en el navegador para detectar segmentos patrocinados sin enviar contenido a terceros.
- Subtitulado automático en cliente para contenido en chino, inglés, japonés, coreano o cantonés: al ejecutarse sobre WebGPU, permite generar subtítulos sin coste de API ni latencia de red.
- Herramientas de accesibilidad en páginas web: transcripción en tiempo casi real de audio incrustado en el navegador para usuarios con discapacidad auditiva.
- Anonimización y búsqueda de contenido audiovisual: indexar transcripciones localmente para búsqueda por texto dentro de un archivo de vídeos sin salir del equipo del usuario.
- Prototipado de aplicaciones web de dictado o notas de voz: el contrato de preprocesado (16 kHz mono, FBank 80-dim, LFR 7/6, CMVN) permite reutilizar el modelo en cualquier frontend WebGPU.
- Evaluación de pipelines ASR en navegador para investigación: útil como referencia reproducible de un modelo SenseVoiceSmall cuantizado a FP16 y ejecutado con WebGPU, sin infraestructura de servidor.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: los pesos FP16 ocupan ~448 MiB; el grafo ONNX y los buffers intermedios de WebGPU añaden overhead no cuantificado en la información disponible. Como referencia práctica, se recomienda reservar al menos ~1 GB de memoria de GPU para el modelo y las activaciones.
- GPU recomendadas: no se especifican modelos concretos. Al requerir WebGPU, son necesarias GPU con soporte WebGPU en el navegador (por ejemplo, GPUs integradas modernas o dedicadas en Chrome/Edge con WebGPU habilitado).
- Compatibilidad con GPU de consumo: sí, siempre que el navegador exponga WebGPU; el tamaño de pesos (~448 MiB) es compatible con GPUs de consumo actuales.
- Opciones de despliegue: navegador con WebGPU (caso de uso principal, vía BiliSponsorCut); el formato ONNX también es consumible por runtimes ONNX estándar, aunque el repo está empaquetado para WebGPU.
- Latencia y throughput: no disponibles. La model card recomienda trocear el audio en segmentos de ~15 s separados por silencios para controlar latencia y memoria.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / audio | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LuoRogers/sensevoice-small-webgpu-fp16 | no disponible | segmentos ~15 s recomendados | zh, en, ja, ko, yue | other (upstream FunASR/SenseVoice) | Hugging Face, ONNX FP16 para WebGPU |
| FunAudioLLM/SenseVoiceSmall (upstream) | no disponible | no disponible | zh, en, ja, ko, yue | licencia FunASR/SenseVoice | ModelScope / GitHub FunAudioLLM |
| Whisper small (referencia de la misma categoría) | ~244 M | ventana de 30 s | multilingüe amplio | MIT | OpenAI / Hugging Face |

La comparativa con Whisper small es orientativa: no se dispone de datos de benchmarks en la información proporcionada para contrastar calidad. La diferencia clave de este repo frente al upstream es el formato (ONNX FP16) y el objetivo de ejecución en navegador con WebGPU.

## Limitaciones y advertencias

- Repositorio no oficial: no es una release de Alibaba ni de FunAudioLLM; los pesos están convertidos y redistribuidos por un tercero.
- Licencia "other": el uso comercial queda sujeto a los términos de la licencia del modelo upstream FunASR/SenseVoice, que no se detallan en la información disponible. Verificar antes de usar en producción.
- Solo se publica variante FP16; no hay cuantizaciones INT8/INT4 en este repo, lo que limita la reducción de huella en dispositivos con poca memoria.
- Dependencia de WebGPU: requiere un navegador y una GPU que expongan WebGPU; no funcionará en entornos sin ese soporte.
- Idiomas limitados a zh, en, ja, ko y yue; no se documenta soporte para español ni otras lenguas.
- El troceado en ventanas de ~15 s puede degradar la coherencia en audio con silencios escasos o solapamientos de habla.
- No se han publicado métricas de precisión (WER/CER) ni benchmarks en la información disponible, por lo que no es posible evaluar su calidad frente a alternativas sin pruebas propias.
- Riesgo de alucinación en ASR: como cualquier modelo de reconocimiento, puede generar transcripciones incorrectas en audio ruidoso o con acentos no cubiertos; no se documentan mecanismos de mitigación.

## Enlaces

- Hugging Face: https://huggingface.co/LuoRogers/sensevoice-small-webgpu-fp16
- Modelo base upstream (GitHub): https://github.com/FunAudioLLM/SenseVoice
- Proyecto BiliSponsorCut: https://github.com/LuoRogers/BiliSponsorCut
- Referencia de exportación ONNX: https://github.com/k2-fsa/sherpa-onnx
- Modelo upstream en ModelScope: `iic/SenseVoiceSmall`
