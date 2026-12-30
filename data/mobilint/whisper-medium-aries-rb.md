# mobilint/whisper-medium-aries-rb

## Resumen

`mobilint/whisper-medium-aries-rb` es una compilación cuantizada del modelo de reconocimiento automático de voz `openai/whisper-medium`, preparada por Mobilint para ejecutarse en su acelerador NPU aries-rb. No es un modelo entrenado desde cero, sino un artefacto de despliegue: los pesos del codificador y del decodificador se han convertido a formatos propietarios (`.mxq`) con cuantización de 8 y 16 bits, y se acompañan de un runtime específico (`transformers-mblt`) y de código auxiliar (`proxy_whisper.py`) para integrarse en el ecosistema `transformers`.

El modelo resuelve transcripción y traducción de audio a texto sobre hardware dedicado de bajo consumo, manteniendo una retención de precisión muy alta frente al modelo original en punto flotante. En la evaluación publicada sobre FLEURS, el error macro en el conjunto multilingüe de 339 muestras pasa de 0,1548 (float) a 0,1570 (NPU), lo que supone una retención del 98,62 %; en inglés estadounidense (647 muestras) el WER es de 0,0463 frente a 0,0476 del original.

Es relevante ahora porque muestra el patrón habitual de los modelos "edge"/NPU: el repo contiene tanto artefactos compilados (`encoder.mxq`, `decoder.mxq`) como un `model.safetensors` de 214 MB y la configuración completa del tokenizador y del preprocesador, lo que permite reproducir la evaluación con `transformers`. El tamaño total del repositorio es de 4,5 GB y el modelo base es `openai/whisper-medium`, con 53.568.512 parámetros según los metadatos del Hub.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Whisper medium (transformer encoder-decoder) compilado para NPU aries-rb |
| Parametros totales | 53.568.512 (metadatos del Hub; modelo base `openai/whisper-medium`) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No es un modelo de contexto de texto; ventana de audio de 30 s típica de Whisper. En inferencia: `maxSequenceLength` 512, `maxCacheLength` 512, `maxCoreDataLength` 128 |
| Tipos de cuantizacion | Pesos en 8 bits; activaciones en 8 y 16 bits según la proyección (variante `m3-hqsym-bcoff-head-floor`) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 (heredada del modelo base; sin derechos adicionales) |
| Formato de pesos | `safetensors` (214.274.304 bytes) + `encoder.mxq` y `decoder.mxq` compilados para aries-rb |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Whisper medium: un transformer encoder-decoder con entrada de espectrograma log-Mel y salida de tokens de texto, entrenado originalmente por OpenAI con datos de audio-texto multilingües y con soporte de tareas de transcripción y traducción. Este repositorio no entrena el modelo: toma el checkpoint `openai/whisper-medium@abdf7c39ab9d0397620ccaea8974cc764cd0953e` y lo recompila para el NPU aries-rb.

La cuantización usa una configuración efectiva simétrica de 8 bits (`hqsym`, con `bcoff` y `head-floor`) sin sobrescritura por capa. Para todas las proyecciones (query, key, value, head, router y `ffn.*`) los pesos ocupan 8 bits; las activaciones son de 8 bits en query, key, value y head, y de 16 bits en output, `ffn.up`, `ffn.gate` y `ffn.down`. El decodificador se compila con esquema de inferencia `all`, modo de núcleo `single`, batch `1` y núcleo objetivo `0:1:0`; el codificador, con núcleo objetivo `0:0:0`. La calibración se hizo con el dataset publicado `mobilint/whisper-medium_CalibrationDataset`. No se detallan en la información disponible datos de entrenamiento adicionales, RLHF ni DPO.

## Capacidades

- Reconocimiento automático de voz (`automatic-speech-recognition`) sobre audio en inglés estadounidense y en el conjunto multilingüe FLEURS.
- Transcripción y traducción de audio a texto propias de Whisper medium (el modelo base las soporta; la model card no las enumera explícitamente).
- Inferencia en NPU aries-rb con batch 1 y secuencia máxima de 512.
- Ejecución vía `transformers` con `trust_remote_code=True` y el paquete `transformers-mblt` 0.1.0.
- Integración con `AutoModelForSpeechSeq2Seq` y `AutoProcessor` mediante el `proxy_whisper.py` incluido.
- No se declara soporte de tool calling, agentes, razonamiento multi-paso, visión, audio generativo ni modo "thinking".

## Casos de uso

- Transcripción en dispositivo en inglés: el modelo puede convertir audio en texto en el NPU aries-rb con batch 1, adecuado para captura local de voz con 30 s de ventana por fragmento y una secuencia máxima de 512 tokens de salida.
- Subtitulado y actas de reuniones en entornos locales: el pipeline `automatic-speech-recognition` procesa segmentos de audio y genera texto; el bajo footprint del modelo compilado (8 bits en pesos) lo hace viable en hardware embebido.
- Evaluación comparativa de NPU frente a float: con las métricas FLEURS publicadas (WER en inglés de 0,0463 en NPU) se puede reproducir el protocolo y validar que la cuantización retiene el 98,62 % de precisión macro.
- Prototipado con `transformers`: la carga mediante `AutoModelForSpeechSeq2Seq.from_pretrained(..., trust_remote_code=True)` permite integrar la transcripción en notebooks y scripts de investigación.
- Integración en productos de voz para movilidad: el modelo está compilado para un NPU concreto (`aries-rb`), por lo que encaja en sistemas de reconocimiento local con latencia controlada.
- Validación de pipelines de audio en CI: la inclusión del tokenizador, `preprocessor_config.json`, `generation_config.json` y `HF_RUNTIME_MANIFEST.json` con hash permite comprobar reproducibilidad de artefactos y detectar regresiones.

## Benchmarks y rendimiento

Comparación NPU (este repositorio) frente al modelo en punto flotante `openai/whisper-medium` sobre FLEURS, según la model card:

| Benchmark | Protocolo | Conjunto | Muestras | Métrica | NPU | Float | Retención |
|---|---|---|---|---|---|---|---|
| FLEURS | `fleurs/fleurs-whisper-macro@1` | `fleurs/test/first20-per-config-339` | 339 | Macro Error Rate | 0,1570 | 0,1548 | 98,62 % |
| FLEURS | `fleurs/fleurs-whisper-macro@1` | `fleurs/test/en_us-all-647` | 647 | WER | 0,0463 | 0,0476 | 102,82 % |

No constan otros benchmarks (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- Ejecución objetivo: NPU Mobilint aries-rb, con decodificador en el núcleo `0:1:0` y codificador en `0:0:0`, batch 1.
- Tamaño de artefactos: `decoder.mxq` 493.661.816 bytes, `encoder.mxq` 318.677.485 bytes, `model.safetensors` 214.274.304 bytes; repo total 4,5 GB.
- No está pensado para GPU genérica; para ejecutar la versión float del modelo base se necesitaría hardware con `transformers` convencional, no descrito aquí.
- No se dispone de estimaciones de VRAM, throughput ni latencia en la información publicada.
- Opciones de despliegue documentadas: `transformers` con `transformers-mblt` 0.1.0 y `trust_remote_code=True`; no se mencionan vLLM, llama.cpp, Ollama ni TGI.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto / ventana | Licencia | Disponibilidad | Rendimiento publicado |
|---|---|---|---|---|---|
| `mobilint/whisper-medium-aries-rb` | 53.568.512 | 512 tokens de secuencia, ventana de audio de 30 s | Apache 2.0 | Hugging Face (67 descargas) | FLEURS macro error 0,1570 (NPU) |
| `openai/whisper-medium` | Misma arquitectura (base) | 512 tokens de secuencia, ventana de audio de 30 s | Apache 2.0 | Hugging Face | FLEURS macro error 0,1548 (float) |
| `mobilint/fleurs-test-first20-per-config-339_EvaluationDataset` | No aplica (dataset) | No aplica | No disponible | Hugging Face | Usado como conjunto de evaluación de 339 muestras |

No se dispone en la información proporcionada de otros modelos comparables de otros fabricantes para NPU aries-rb.

## Limitaciones y advertencias

- Artefacto de despliegue específico para el NPU aries-rb: los `.mxq` solo funcionan con el runtime `transformers-mblt`; no es un paquete genérico para cualquier hardware.
- La cuantización de 8 bits introduce una pequeña pérdida frente a float (macro error 0,1570 frente a 0,1548), aunque la retención medida es del 98,62 %.
- No se liste la lista de idiomas soportados; la evaluación multilingüe se limita a FLEURS con 339 muestras (primeras 20 por configuración).
- Riesgo de alucinación propio de Whisper en audio con ruido, silencios o baja calidad; no hay datos de evaluación en esos dominios en la información disponible.
- Restricciones de uso: la licencia Apache 2.0 se hereda del upstream; este repositorio no concede derechos adicionales.
- Para uso comercial conviene verificar las condiciones del runtime propietario `transformers-mblt` y del hardware aries-rb, que no se detallan en la model card.
- La model card advierte de que no se proporcionan datos de entrenamiento ni de otros benchmarks; no hay estimaciones de latencia o throughput en producción.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mobilint/whisper-medium-aries-rb
- Modelo base: https://huggingface.co/openai/whisper-medium
- Checkpoint exacto del upstream: `openai/whisper-medium@abdf7c39ab9d0397620ccaea8974cc764cd0953e`
- Licencia upstream: https://huggingface.co/openai/whisper-medium
- Dataset de calibración: https://huggingface.co/datasets/mobilint/whisper-medium_CalibrationDataset/tree/04a84461e025a258903b0d21f50b29045c764799
- Conjunto de evaluación FLEURS (macro): https://huggingface.co/datasets/mobilint/fleurs-test-first20-per-config-339_EvaluationDataset/tree/f7031db705290814ac1af9bb53d505bd0c0813de
- Conjunto de evaluación FLEURS (en_us): https://huggingface.co/datasets/mobilint/fleurs-test-en_us-all-647_EvaluationDataset/tree/bda7a15d997515ab549eab5a153a036f3e944a50
- Paquete de ejecución: `transformers-mblt` 0.1.0 (instalable vía `pip`)
