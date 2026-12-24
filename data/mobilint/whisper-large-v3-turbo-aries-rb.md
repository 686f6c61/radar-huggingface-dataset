# mobilint/whisper-large-v3-turbo-aries-rb

## Resumen

`mobilint/whisper-large-v3-turbo-aries-rb` es una compilación cuantizada del modelo de reconocimiento automático del habla OpenAI Whisper large-v3-turbo, preparada por Mobilint para ejecutarse sobre su acelerador NPU aries-rb. No se trata de un modelo entrenado desde cero, sino de un artefacto de despliegue que incluye los grafos compilados (`encoder.mxq` y `decoder.mxq`) junto con los ficheros de tokenización, configuración y runtime que necesita el entorno `transformers-mblt` para cargar el modelo en el hardware objetivo.

El repositorio conserva la arquitectura original encoder-decoder de Whisper large-v3-turbo (aproximadamente 67 millones de parámetros en los pesos registrados en el Hub, con un tamaño total de repo de 3,8 GB por los artefactos compilados y auxiliares) y mantiene la licencia MIT del modelo upstream. Su relevancia práctica radica en que permite desplegar transcripción multilingüe de alta calidad sobre hardware NPU de Mobilint con cuantización de pesos a 8 bits y activaciones mixtas de 8 y 16 bits, manteniendo una retención de precisión del 97,2-97,7 % frente al modelo en coma flotante.

La ficha está orientada a desarrolladores e investigadores que evalúan si este artefacto encaja en sus pipelines de transcripción en producción, especialmente en escenarios con restricciones de latencia, consumo energético o disponibilidad de GPU.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Whisper) compilado para NPU aries-rb |
| Parametros totales | 66.961.920 (metadatos del Hub) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 512 tokens en decodificador (maxSequenceLength y maxCacheLength); ventana de audio de 30 s propia de Whisper |
| Tipos de cuantizacion | Pesos a 8 bits y activaciones mixtas de 8/16 bits por proyeccion (formato `.mxq`); `model.safetensors` adicional incluido en el repo |
| Idiomas soportados | no disponible en la informacion proporcionada |
| Licencia | MIT |
| Formato de pesos | `.mxq` compilados (encoder y decoder), `model.safetensors`, ficheros auxiliares JSON de tokenizer y runtime |
| Dispositivo objetivo | aries-rb (NPU de Mobilint) |
| Biblioteca de carga | transformers con `trust_remote_code=True` y `transformers-mblt==0.1.0` |
| Tamano del repositorio | 3,8 GB |
| Variante de compilacion | `nde-baseline` |
| Checkpoint base | `openai/whisper-large-v3-turbo@41f01f3fe87f28c78e2fbf8b568835947dd65ed9` |

## Arquitectura y entrenamiento

El modelo base es Whisper large-v3-turbo de OpenAI, un transformer encoder-decoder diseñado para reconocimiento automático del habla y tareas derivadas (traducción de voz, detección de idioma). En esta release, Mobilint no ha reentrenado los pesos: ha realizado una compilación cuantizada para su NPU aries-rb, calibrada sobre un dataset de calibración propio (`mobilint/whisper-large-v3-turbo_CalibrationDataset`). No se documenta en la model card información sobre datos de entrenamiento adicionales, RLHF/DPO ni innovaciones algorítmicas más allá del proceso de cuantización y compilación.

El esquema de cuantización aplicado en encoder y decoder es homogéneo: pesos a 8 bits en todas las proyecciones (query, key, value, output, head, router y las proyecciones FFN `up`, `gate` y `down`), con activaciones a 8 bits en atención y router y a 16 bits en `output` y las tres proyecciones FFN. No hay overrides por capa. En cuanto a configuración de runtime, el decoder opera con `maxSequenceLength` y `maxCacheLength` de 512, `maxCoreDataLength` de 128, batch size de 1 y core mode `single` sobre el core `0:1:0`; el encoder se compila también en modo `single` sobre el core `0:0:0`. El repositorio incluye el script `proxy_whisper.py` para la carga a través de `AutoModelForSpeechSeq2Seq` con `trust_remote_code=True`.

## Capacidades

- Reconocimiento automático del habla (ASR) heredado de Whisper large-v3-turbo: transcripción de audio con ventana de 30 s por chunk.
- Detección de idioma y traducción de voz (capacidades estándar de la familia Whisper large-v3-turbo, aunque no se listan los idiomas soportados en la información disponible).
- Ejecución sobre NPU aries-rb de Mobilint, con inferencia en batch de tamaño 1.
- Carga mediante la librería `transformers-mblt` con integración estándar de `AutoModelForSpeechSeq2Seq` y `AutoProcessor`.
- No se documentan capacidades adicionales específicas de esta release (tool calling, agentes, vision, audio out, etc.); si el modelo base las soporta o no, no figura en la información proporcionada.

## Casos de uso

- Transcripción de voz en tiempo real en dispositivos edge con NPU aries-rb: el modelo compilado está optimizado para cores específicos del acelerador Mobilint, lo que permite latencia baja en modo single-batch sobre hardware de bajo consumo, adecuado para asistentes de voz embebidos o dispositivos IoT.
- Subtitulado de contenido audiovisual: la ventana de 30 s de Whisper y la calidad del checkpoint large-v3-turbo lo hacen adecuado para pipelines offline de generación de subtítulos que se ejecutan sobre aceleradores Mobilint en lugar de GPU.
- Evaluación de sistemas en producción con hardware propietario: la inclusión de las métricas NPU frente a float permite dimensionar el impacto de la cuantización (retención 97,2-97,7 %) antes de desplegar en flujos reales.
- Procesamiento de voz en entornos sin GPU dedicada: al no requerir CUDA ni NVIDIA, puede desplegarse en servidores con tarjetas NPU aries-rb para tareas ASR de back-office (transcripción de llamadas, reuniones, podcasts).
- Integración en pipelines de `transformers` existentes: mediante `AutoModelForSpeechSeq2Seq` y `transformers-mblt`, se puede reutilizar código estándar de Whisper con un cambio mínimo de backend, lo que facilita la migración de prototipos desarrollados sobre CPU/GPU.
- Evaluación comparativa de la cuantización NPU frente a float: los conjuntos de validación publicados (FLEURS macro y FLEURS en_US) permiten reproducir la retención de precisión y valorar si la pérdida de error rate es tolerable para un caso de uso concreto.

## Benchmarks y rendimiento

| Benchmark | Protocolo | Conjunto de evaluacion | Muestras | Metrica | NPU | Float | Retencion |
|---|---|---|---|---|---|---|---|
| FLEURS | fleurs/fleurs-whisper-macro@1 | fleurs/test/first20-per-config-339 | 339 | Macro Error Rate | 0,1151 | 0,1124 | 97,72 % |
| FLEURS | fleurs/fleurs-whisper-macro@1 | fleurs/test/en_us-all-647 | 647 | WER | 0,0449 | 0,0436 | 97,24 % |

No se han publicado resultados adicionales de benchmarks (MMLU, HumanEval, GSM8K u otros) en la información disponible; los datos anteriores corresponden exclusivamente a evaluación de ASR sobre conjuntos FLEURS.

## Requisitos de hardware

- NPU objetivo: Mobilint aries-rb (encoder en core `0:0:0`, decoder en core `0:1:0`, modo `single`).
- VRAM estimada: no disponible; la ejecución depende de la memoria del NPU aries-rb. Los artefactos `.mxq` suman aproximadamente 831 MB (encoder 655 MB + decoder 176 MB), y los pesos safetensors auxiliares 134 MB.
- GPU recomendadas: no disponible; este artefacto está compilado específicamente para NPU aries-rb y no está pensado para ejecutarse en GPU.
- ¿Cabe en GPU de consumo?: no aplica en el estado actual del artefacto; para ese escenario debería utilizarse el checkpoint `openai/whisper-large-v3-turbo` directamente o conversiones GGUF/ONNX, no disponible en este repositorio.
- Opciones de despliegue: `transformers-mblt==0.1.0` con `transformers` (carga con `trust_remote_code=True`). No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento ASR | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| mobilint/whisper-large-v3-turbo-aries-rb | 66.961.920 (metadatos) | 512 tokens decoder; audio 30 s | Macro ER 0,1151 en FLEURS first20; WER 0,0449 en FLEURS en_US | MIT | Hugging Face, requiere NPU aries-rb |
| openai/whisper-large-v3-turbo | no disponible en la ficha | 512 tokens decoder; audio 30 s | Float: Macro ER 0,1124; WER 0,0436 (según la propia release) | MIT | Hugging Face (modelo upstream) |
| Otras conversiones cuantizadas de Whisper large-v3-turbo (GGUF, ONNX) | no disponible | no disponible | no disponible | no disponible | no disponible |
| Alternativas ASR multilingües de la misma categoría (por ejemplo, variantes de Whisper large-v3 o modelos ASR de tamaño comparable) | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- El artefacto está compilado exclusivamente para NPU aries-rb; no funciona en GPU ni CPU sin convertir los ficheros `.mxq`.
- El repositorio no incluye información sobre idiomas soportados; los datos de evaluación solo cubren FLEURS macro (multi-idioma) y FLEURS en_US, sin desglose por idioma.
- La inferencia se configura con batch size 1 y core mode `single`, por lo que no hay soporte documentado para throughput alto por batch.
- No se documentan sesgos específicos de esta release; los sesgos inherentes a Whisper large-v3-turbo aplican igualmente al modelo compilado.
- Riesgo de alucinación típico de Whisper en audios ruidosos, silencios o lenguas poco representadas en el entrenamiento upstream; no se han publicado métricas específicas sobre estos escenarios para la versión NPU.
- El modelo hereda la licencia MIT del upstream, sin derechos adicionales; no se añaden restricciones comerciales más allá de las del upstream.
- El tamaño del repo (3,8 GB) y la inclusión de ficheros de tokenización y runtime hacen necesario revisar la integridad (los hashes SHA-256 están publicados) antes de desplegar.
- Es necesario confiar en el código remoto (`trust_remote_code=True`, `proxy_whisper.py`) para la carga con `transformers`, lo que introduce un riesgo de seguridad que conviene auditar antes de usarlo en producción.
- En el Hub figuran etiquetas `text-generation` junto con `automatic-speech-recognition`; la tarea declarada en `pipeline_tag` es `automatic-speech-recognition`, pero la discrepancia de etiquetas conviene tenerla presente al integrar el modelo.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mobilint/whisper-large-v3-turbo-aries-rb
- Modelo base upstream: https://huggingface.co/openai/whisper-large-v3-turbo
- Dataset de calibración: https://huggingface.co/datasets/mobilint/whisper-large-v3-turbo_CalibrationDataset/tree/fc160e8cbc07fcd9c3edab63444e960949b8f3ab
- Conjunto de evaluación FLEURS first20: https://huggingface.co/datasets/mobilint/fleurs-test-first20-per-config-339_EvaluationDataset/tree/f7031db705290814ac1af9bb53d505bd0c0813de
- Conjunto de evaluación FLEURS en_US: https://huggingface.co/datasets/mobilint/fleurs-test-en_us-all-647_EvaluationDataset/tree/bda7a15d997515ab549eab5a153a036f3e944a50
- Paquete PyPI `transformers-mblt` (versión 0.1.0 referenciada en la model card): no se proporciona URL directa en la información disponible
