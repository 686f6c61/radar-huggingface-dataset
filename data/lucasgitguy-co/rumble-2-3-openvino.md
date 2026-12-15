# Lucasgitguy-co/Rumble-2.3-OpenVINO

## Resumen

Rumble-2.3-OpenVINO es la conversión a formato OpenVINO IR del modelo de reconocimiento automático del habla Rumble-2.3, desarrollado por Lucasgitguy-co. El modelo original deriva de Reson8/Rumble-2-Flash y está etiquetado con la arquitectura `qwen3_asr`, lo que indica que se trata de un sistema ASR basado en la familia Qwen3. Esta versión empaqueta los grafos en FP16 e INT8 para ejecutarse en CPUs, GPUs y NPUs de Intel a través del runtime de OpenVINO, sin necesidad de GPU dedicada.

El modelo está pensado para transcripción de audio en varios idiomas, con especial foco en idiomas de bajos recursos como el galés (Welsh) y el suajili (Swahili), donde según la propia model card obtiene los mejores resultados medidos frente a versiones anteriores de la familia. Sin embargo, la propia tarjeta advierte de que el "gate" de calidad ha fallado: para la mayoría de idiomas, Rumble-2-Flash original es igual o ligeramente mejor, y solo en galés Rumble-2.3 es la mejor opción medida.

El repositorio ocupa 1,5 GB e incluye dos carpetas de pesos (FP16 en la raíz e INT8 en `int8/`), además del procesador, el tokenizador y un script de inferencia (`ov_transcribe.py`). La licencia es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ASR basado en Qwen3 (`qwen3_asr`), con frontend convolucional (`conv_frontend`), encoder y decoder |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 512 posiciones de KV cache en el decoder (equivale a unos 25 segundos de audio por uttancia) |
| Tipos de cuantizacion | FP16 (raiz) e INT8 asimetrico con NNCF (`int8/`) |
| Idiomas soportados | no disponible en la metadata; la model card menciona pruebas en galés, suajili, neerlandés, alemán, japonés e inglés, con detección automatica de idioma |
| Licencia | Apache 2.0 |
| Formato de pesos | OpenVINO IR (`.xml`/`.bin`) para `conv_frontend`, `encoder` y `decoder`; el modelo base usa safetensors y existe una version ONNX |

## Arquitectura y entrenamiento

La arquitectura sigue el esquema `qwen3_asr`: un frontend convolucional que procesa el audio, un encoder y un decoder autorregresivo con KV cache. La conversión a OpenVINO se realizo con `ov.convert_model` a partir de los grafos ONNX publicados en `Lucasgitguy-co/Rumble-2.3-ONNX`, guardando los pesos en FP16. La variante INT8 se genero con compresion de pesos NNCF en modo `INT8_ASYM` para encoder y decoder.

El script `ov_transcribe.py` construye el mismo prompt que el procesador de Transformers, ejecuta los tres grafos y escribe la KV cache del decoder in situ. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. La model card indica que el modelo base es Reson8/Rumble-2-Flash y que Rumble-2.3 es un fine-tune del mismo.

## Capacidades

- Reconocimiento automatico del habla (transcripcion de audio a texto) en multiples idiomas.
- Deteccion automatica de idioma si no se especifica `--language`.
- Transcripcion con idioma forzado para mejorar la precision (por ejemplo, `--language Welsh`).
- Ejecucion en CPUs, GPUs y NPUs de Intel mediante OpenVINO, y en cualquier CPU soportada por OpenVINO.
- Inferencia con pesos FP16 o INT8 (NNCF asimetrico).
- Procesamiento de audio por uttancia de hasta aproximadamente 25 segundos (limitado por la KV cache fija de 512 posiciones).
- No se documentan capacidades de tool calling, agentes, vision ni audio generativo.

## Casos de uso

- Transcripcion de audio en galés: es el unico idioma donde la model card afirma que Rumble-2.3 es la mejor opcion medida de la familia, con una tasa de error de 35,08 % en FLEURS con INT8, por lo que resulta adecuado para proyectos de preservacion o documentacion de lengua galesa en entornos sin GPU dedicada.
- Despliegue en equipos Intel sin GPU: al estar en formato OpenVINO IR, el modelo puede ejecutarse en CPUs Intel y NPUs, lo que permite integrar transcripcion en portatiles, mini-PCs o edge devices con OpenVINO 2026.5.
- Procesamiento por lotes de uttancias cortas: el limite de 512 posiciones de KV cache (unos 25 segundos) lo hace apto para pipelines de transcripcion de clips cortos (notas de voz, entrevistas segmentadas, llamadas divididas en turnos) donde se trocea el audio antes de inferir.
- Prototipado rapido de ASR multilingue: el script `ov_transcribe.py` y la deteccion automatica de idioma permiten montar una demo de transcripcion en minutos con `pip install openvino transformers torch librosa`.
- Evaluacion comparativa de cuantizacion: el repositorio incluye FP16 e INT8 con resultados medidos en FLEURS, lo que lo convierte en un caso practico para estudiar el impacto de la compresion NNCF en un modelo ASR real.
- Integracion en aplicaciones de accesibilidad: transcripcion local de audio a texto en equipos de sobremesa Intel para subtitulado o dictado, sin depender de servicios en la nube.
- Investigacion en idiomas de bajos recursos: util como punto de partida para fine-tuning o evaluacion en suajili y galés, aunque para suajili la propia tarjeta recomienda Rumble-2.1 o Rumble-2.2 segun el tipo de habla.

## Benchmarks y rendimiento

Tasa de error (WER en %, CER en % para japones) sobre 20 clips de test de FLEURS por idioma (semilla 2101), decodificacion greedy y idioma forzado. La propia tarjeta advierte de que 20 clips es una muestra pequena y las diferencias de uno o dos puntos son mayoritariamente ruido.

| Runtime y ficheros | Gales | Suajili | Neerlandes | Aleman | Japones (CER) | Ingles |
|---|---:|---:|---:|---:|---:|---:|
| Transformers (safetensors, MPS fp16) | 35,69 | 31,41 | 4,23 | 4,10 | 6,90 | 3,13 |
| OpenVINO FP16 (`ov_transcribe.py`) | 35,69 | 31,65 | 4,63 | 4,71 | 6,79 | 3,13 |
| OpenVINO INT8 (`ov_transcribe.py`) | 35,08 | 33,09 | 4,23 | 3,69 | 6,23 | 3,34 |

FP16 e INT8 se mantienen dentro de unos 2 puntos del modelo en Transformers en estos clips. No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM estimada: el repositorio completo ocupa 1,5 GB; los pesos FP16 son la carpeta raiz y los INT8 la subcarpeta `int8/`, por lo que la huella en memoria es del orden de gigabytes, aunque no se da una cifra exacta de VRAM.
- GPU recomendadas: no se especifican modelos concretos; la model card indica que funciona en CPUs, GPUs y NPUs de Intel a traves de OpenVINO, y en cualquier CPU soportada por OpenVINO.
- Cabe en GPU consumer: si, en el sentido de que puede ejecutarse en CPU y en iGPU/NPU Intel; no se documenta compatibilidad con GPUs NVIDIA consumer en esta version OpenVINO.
- Opciones de despliegue: OpenVINO Runtime 2026.5 con el script incluido `ov_transcribe.py`; el modelo base puede ejecutarse con Transformers (safetensors) y existe una version ONNX.
- Latencia y throughput: no disponibles. La model card solo indica que en las pruebas realizadas unicamente se valido el dispositivo CPU (el ejemplo con `--device GPU` aparece en la documentacion, pero no se reportan mediciones).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (FLEURS, muestra) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Rumble-2.3-OpenVINO | no disponible | 512 posiciones KV cache (~25 s audio) | Gales 35,08-35,69; Ingles 3,13-3,34 (WER) | Apache 2.0 | Hugging Face, formato OpenVINO IR |
| Rumble-2.3 (base) | no disponible | no disponible | Mismos datos que la version OpenVINO en Transformers | Apache 2.0 | Hugging Face, safetensors |
| Rumble-2-Flash | no disponible | no disponible | Igual o ligeramente mejor que 2.3 en la mayoria de idiomas segun la tarjeta | Apache 2.0 | Hugging Face |
| Rumble-2.1 / Rumble-2.2 | no disponible | no disponible | Recomendados para suajili (lectura y Common Voice respectivamente) | Apache 2.0 | Hugging Face |

No se dispone de datos de parametros ni de comparativas con modelos ASR de otros desarrolladores (Whisper, etc.) en la informacion proporcionada.

## Limitaciones y advertencias

- La propia model card declara "Gate: FAILED": Rumble-2.3 solo es la mejor opcion medida para gales; para el resto de idiomas, Rumble-2-Flash original es igual o ligeramente mejor.
- Ventana de audio limitada: la KV cache fija de 512 posiciones restringe la transcripcion a uttancias de unos 25 segundos; audios mas largos deben trocearse.
- Muestra de evaluacion muy pequena (20 clips por idioma), por lo que las diferencias de uno o dos puntos entre configuraciones son ruido y no deben interpretarse como mejoras reales.
- Tasa de error muy alta en gales (en torno al 35 %) y suajili (en torno al 31-33 %), lo que limita su uso en produccion para esos idiomas sin revision humana.
- Solo se valido el dispositivo CPU en las pruebas publicadas; el soporte de GPU y NPU Intel esta documentado pero no verificado con metricas.
- No se dispone de informacion sobre sesgos, datos de entrenamiento ni riesgos de alucinacion especificos del modelo.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica ausencia de validacion por parte de la comunidad.
- La licencia Apache 2.0 permite uso comercial, pero la calidad medida en la mayoria de idiomas no supera a la del modelo base, por lo que conviene evaluar Rumble-2-Flash antes de desplegar en produccion.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Lucasgitguy-co/Rumble-2.3-OpenVINO
- Modelo base Rumble-2.3: https://huggingface.co/Lucasgitguy-co/Rumble-2.3
- Grafos ONNX de Rumble-2.3: https://huggingface.co/Lucasgitguy-co/Rumble-2.3-ONNX
- Modelo original Reson8/Rumble-2-Flash: https://huggingface.co/Reson8/Rumble-2-Flash
