# Lucasgitguy-co/Rumble-2.2-OpenVINO

## Resumen

Rumble-2.2-OpenVINO es la conversion a formato OpenVINO IR del modelo de reconocimiento automatico del habla Rumble-2.2, desarrollado por Lucasgitguy-co sobre la base de Reson8/Rumble-2-Flash. Su proposito es ejecutar transcripcion de voz en hardware Intel (CPU, GPU integrada y NPU) y en cualquier CPU soportada por OpenVINO, sin necesidad de GPU dedicada. El modelo se distribuye con pesos FP16 y una variante INT8 comprimida con NNCF, e incluye el script `ov_transcribe.py` para inferencia.

La relevancia de esta version radica en su compatibilidad de despliegue: mantiene una precision cercana a la del modelo original en Transformers (diferencias de en torno a un punto porcentual en FP16 y hasta 1,5 puntos en INT8 sobre una muestra de 20 clips de FLEURS) mientras permite inferencia en equipos sin acelerador grafico. El autor indica explicitamente que la puerta de calidad ("Gate") ha fallado: Rumble-2.2 es la mejor opcion medida para gales y para suajili en Common Voice, pero para suajili en FLEURS recomienda Rumble-2.1 y para el resto de idiomas el modelo original Rumble-2-Flash es igual o mejor.

El repositorio ocupa 1,5 GB e incluye los grafos `conv_frontend`, `encoder` y `decoder` en formato `.xml`/`.bin`, junto con los ficheros de procesador y tokenizador. La arquitectura es de tipo encoder-decoder con decoder autorregresivo y una cache KV fija de 512 posiciones, lo que limita el audio de entrada a unos 25 segundos por locucion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder-decoder (tipo Qwen3-ASR) con decoder autorregresivo; grafos `conv_frontend`, `encoder` y `decoder` |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | Cache KV fija de 512 posiciones en el decoder; audio de hasta unos 25 segundos |
| Tipos de cuantizacion | FP16 (pesos base) e INT8 asimetrica con NNCF (carpeta `int8/`) |
| Idiomas soportados | 16: cy (gales), sw (suajili), ar, de, el, en, es, fr, it, ja, ko, nl, pl, pt, vi, zh |
| Licencia | Apache 2.0 |
| Formato de pesos | OpenVINO IR (`.xml`/`.bin`); el modelo base tambien se publica en GGUF/safetensors segun el repositorio original |

## Arquitectura y entrenamiento

Rumble-2.2-OpenVINO es una conversion directa desde los grafos ONNX de Rumble-2.2 medianto `ov.convert_model`, con pesos guardados en FP16. La variante `int8/` aplica compresion de pesos INT8 asimetrica (INT8_ASYM) mediante NNCF sobre encoder y decoder. El pipeline consta de tres grafos: `conv_frontend`, `encoder` y `decoder`; el script `ov_transcribe.py` construye el mismo prompt que el procesador de Transformers, ejecuta los tres grafos y escribe la cache KV del decoder in situ.

Los datos de entrenamiento no estan detallados en la model card de esta conversion; los datasets referenciados en las etiquetas son google/fleurs, espnet/yodas2.1 y fixie-ai/common_voice_17_0. No se indica el numero de tokens, la composicion del dataset ni si hubo RLHF o DPO. El prototipo de la familia (Qwen3-ASR) y el modelo base Reson8/Rumble-2-Flash comparten licencia Apache 2.0, y el codigo de entrenamiento, scripts y evaluacion estan en el repositorio Gitguy268/rumble.

## Capacidades

- Reconocimiento automatico del habla con deteccion de idioma opcional (omitiendo `--language`).
- Transcripcion en 16 idiomas, incluyendo gales, suajili, arabe, griego, japones, coreano, chino, vietnamita, neerlandes, polaco y portugues.
- Decodificacion greedy con salida de texto a partir de audio en formato WAV.
- Ejecucion en CPU, GPU Intel y NPU mediante OpenVINO (probado con OpenVINO 2026.5).
- Inferencia en cualquier CPU soportada por OpenVINO, sin necesidad de GPU.
- Variante cuantizada INT8 para menor footprint de memoria y mayor compatibilidad en equipos modestos.
- No se documentan capacidades de tool calling, agentes, vision ni audio multimodal.

## Casos de uso

- Transcripcion de reuniones y notas de voz en portatiles con CPU Intel: al ejecutarse con OpenVINO, no requiere GPU dedicada y maneja locuciones de hasta ~25 s, adecuado para segmentos de reunion procesados en lote.
- Subtitulado automatico de contenido en gales o suajili: el autor lo senala como la mejor opcion medida para gales y para suajili en Common Voice, lo que lo hace idoneo para proyectos de preservacion linguistica o medios minoritarios.
- Despliegue en dispositivos de borde con NPU Intel: la conversion a IR permite ejecutar el reconocimiento en mini-PC o equipos industriales con NPU, reduciendo el consumo frente a una GPU.
- Pipelines de transcripcion en servidores CPU-only: con INT8 se reduce el uso de memoria y se facilita escalar instancias en contenedores sin acelerador grafico.
- Prototipado rapido de aplicaciones ASR en Python: el repo incluye `ov_transcribe.py`, por lo que basta con `pip install openvino transformers torch librosa` para obtener transcripciones.
- Evaluacion comparativa de precision FP16 frente a INT8: la model card proporciona tasas de error por idioma que permiten decidir el compromiso precision/memoria antes de desplegar.
- Integracion en flujos de accesibilidad (dictado, lectura de pantalla) en equipos de escritorio con CPU: el modelo detecta el idioma automaticamente si no se especifica.

## Benchmarks y rendimiento

Tasa de error en porcentaje (WER; CER para japones) sobre los mismos 20 clips de test de FLEURS por idioma (semilla 2101), decodificacion greedy, idioma indicado. El autor advierte que 20 clips es una muestra pequena y que diferencias de uno o dos puntos son ruido.

| Runtime y ficheros | Gales | Suajili | Neerlandes | Aleman | Japones (CER) | Ingles |
|---|---:|---:|---:|---:|---:|---:|
| Transformers (safetensors, MPS fp16) | 37.90 | 26.86 | 4.63 | 4.10 | 6.23 | 3.55 |
| OpenVINO FP16 (`ov_transcribe.py`) | 38.91 | 26.86 | 4.63 | 4.10 | 6.67 | 3.55 |
| OpenVINO INT8 (`ov_transcribe.py`) | 39.31 | 28.30 | 4.63 | 4.30 | 6.56 | 3.55 |

FP16 se mantiene dentro de aproximadamente un punto del modelo en Transformers; INT8, dentro de 1,5 puntos.

## Requisitos de hardware

- VRAM/RAM: no se publica una cifra explicita; el repositorio completo ocupa 1,5 GB, por lo que la variante INT8 reduce el peso en memoria respecto a FP16.
- GPU recomendadas: no se especifican modelos concretos; el modelo esta pensado para CPU, GPU integrada Intel y NPU Intel via OpenVINO.
- Compatibilidad con GPU de consumo: el autor no documenta pruebas en RTX 4090 ni GPU NVIDIA; la ejecucion esta orientada a OpenVINO (Intel) y a CPU.
- Opciones de despliegue: OpenVINO Runtime (probado con OpenVINO 2026.5) mediante `ov_transcribe.py`; el modelo base tambien esta disponible en Transformers/ONNX/safetensors.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto de audio | Rendimiento (muestra FLEURS) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Rumble-2.2-OpenVINO | no disponible | ~25 s (KV 512) | Ingles 3.55 WER; gales 38.91 WER (FP16) | Apache 2.0 | Hugging Face (OpenVINO IR) |
| Rumble-2.2 (modelo base) | no disponible | ~25 s | Ingles 3.55 WER; gales 37.90 WER | Apache 2.0 | Hugging Face (safetensors/ONNX) |
| Rumble-2.1 | no disponible | no disponible | Mejor que Rumble-2.2 en suajili FLEURS segun el autor | Apache 2.0 | Hugging Face |
| Reson8/Rumble-2-Flash | no disponible | no disponible | Igual o mejor en idiomas distintos de gales y suajili CV | Apache 2.0 | Hugging Face |

No se dispone de datos suficientes para comparar con modelos ASR de terceros (Whisper, etc.) en la informacion proporcionada.

## Limitaciones y advertencias

- El autor declara "Gate: FAILED": fuera de gales y suajili en Common Voice, el modelo original Rumble-2-Flash es igual o mejor; para suajili en FLEURS recomienda Rumble-2.1.
- El decoder tiene una cache KV fija de 512 posiciones, por lo que audio de mas de ~25 segundos debe trocearse previamente.
- Las metricas se basan en solo 20 clips por idioma (semilla 2101); las diferencias de uno o dos puntos entre variantes son ruido estadistico.
- Riesgo de alucinacion y sesgos no documentados en la model card; no se publican analisis de sesgo.
- La variante INT8 puede degradar ligeramente la precision (hasta 1,5 puntos frente a Transformers en la muestra indicada).
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar las condiciones de los datasets de entrenamiento referenciados (FLEURS, YODAS 2.1, Common Voice 17.0).
- Requiere OpenVINO 2026.5 para el script de ejemplo; versiones anteriores pueden requerir adaptaciones.
- No se documentan capacidades de puntuacion, diarizacion ni marcas temporales.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Lucasgitguy-co/Rumble-2.2-OpenVINO
- Modelo base Rumble-2.2: https://huggingface.co/Lucasgitguy-co/Rumble-2.2
- Grafos ONNX de origen: https://huggingface.co/Lucasgitguy-co/Rumble-2.2-ONNX
- Modelo raiz Reson8/Rumble-2-Flash: https://huggingface.co/Reson8/Rumble-2-Flash
- Codigo, scripts de entrenamiento y evaluacion: https://github.com/Gitguy268/rumble
- Dataset google/fleurs: https://huggingface.co/datasets/google/fleurs
- Dataset espnet/yodas2.1: https://huggingface.co/datasets/espnet/yodas2.1
- Dataset fixie-ai/common_voice_17_0: https://huggingface.co/datasets/fixie-ai/common_voice_17_0
