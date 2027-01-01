# CoreEpoch/tiny-voca-kenosis

## Resumen

tiny-voca Kenosis es una version optimizada para CPU del modelo de sintesis de voz (text-to-speech) tiny-voca de Muhammed Nazeem (n4ze3m). Se trata de un modelo TTS en ingles con dos voces (`F2` y `M2`) y frecuencia de muestreo de 24 kHz, exportado a ONNX y cuantizado a int8 por Core Epoch LLC mediante su cuantizador propietario Kenosis. El modelo base original pesa 21,39 MB; esta version reduce el artefacto ONNX a 5,39 MB, menos de una cuarta parte, manteniendo un word error rate (WER) casi identico y mejorando de forma notable la velocidad de inferencia en CPU.

El problema que resuelve es el despliegue de TTS de calidad aceptable en entornos sin GPU: portatiles, equipos de escritorio, sistemas embebidos o servidores con CPU unicamente. Un unico fichero `.onnx` funciona indistintamente con ONNX Runtime y OpenVINO, lo que simplifica el empaquetado y la integracion. Es relevante ahora porque las aplicaciones de voz offline para asistentes, accesibilidad o videojuegos exigen sintesis local de baja latencia y tamano reducido, y este modelo alcanza 177x tiempo real con 4 hilos en un Intel Core i5-13420H (AVX-VNNI).

La calibracion se realizo sobre 64 enunciados en ingles (32 frases originales en ambas voces, disjuntas del conjunto de evaluacion) y sin reentrenamiento: es una optimizacion puramente de cuantizacion y grafo, no un fine-tuning.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo TTS derivado de tiny-voca; el repositorio no detalla la arquitectura interna del modelo base) |
| Parametros totales | no disponible (tamano del artefacto ONNX: 5,39 MB, 5.392.846 bytes) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (entrada por fonemas; el ejemplo de la model card usa una frase de 5,7 s; numero maximo de tokens no especificado) |
| Tipos de cuantizacion | int8, cuantizacion propia de Kenosis orientada a CPU |
| Idiomas soportados | ingles (en) |
| Licencia | Apache-2.0 (sobre el derivado; el cuantizador Kenosis es propietario de Core Epoch LLC) |
| Formato de pesos | ONNX (`.onnx`), compatible con ONNX Runtime y OpenVINO |

## Arquitectura y entrenamiento

No se dispone de informacion detallada sobre la arquitectura interna de tiny-voca ni de esta derivada en la informacion proporcionada. La model card indica unicamente que es un modelo TTS de dos voces a 24 kHz y que la entrada se construye a partir de fonemas: el pipeline exige un fonemizador (la libreria `dizione`, o el directorio `phonemizer/` incluido en el repo) que produce las secuencias `tokens` y `stress`. Las entradas del grafo ONNX son `tokens`, `stress`, `voice` (0 = F2, 1 = M2), `speed`, `pitch_shift` y `pitch_range`, y las salidas son `audio` con forma `[1, samples]` a 24 kHz y `durations` con forma `[1, N]`. Que la salida principal sea audio de forma directa, en lugar de caracteristicas espectrales, sugiere un componente de vocoder integrado en el mismo grafo, aunque el repositorio no lo confirma.

En cuanto a entrenamiento y optimizacion, no hubo reentrenamiento: Kenosis es una cuantizacion int8 calibrada con 64 enunciados en ingles (32 frases originales en ambas voces, disjuntas del conjunto de evaluacion de 68 clips `eval_sentences.json`). `config.json` y `phonemizer/` se redistribuyen sin modificar desde `n4ze3m/tiny-voca`. La model card menciona que el modelo original emplea senal de ruido aleatoria en la sintesis, por lo que los recuentos de palabras pueden variar en una unidad entre ejecuciones. Se conserva la integridad del artefacto mediante SHA-256 `87aca4870f754b8b7093a788225ae747ec3372cbf560171f471bff1f3b2f21f1`.

## Capacidades

- Sintesis de voz (text-to-speech) en ingles a 24 kHz con salida de audio en forma de onda.
- Dos voces seleccionables: `F2` (indice 0) y `M2` (indice 1).
- Control de velocidad de habla (`speed`), desplazamiento de tono (`pitch_shift`) y rango de tono (`pitch_range`).
- Salida adicional de duraciones (`durations`) con forma `[1, N]`, util para alineamiento o ajuste temporal.
- Ejecucion en CPU sin GPU: un unico fichero `.onnx` sirve en ONNX Runtime y en OpenVINO.
- Empaquetado ligero: 5,39 MB el fichero ONNX, apto para entornos edge.
- No hay soporte de tool calling, vision, audio de entrada ni razonamiento multi-paso: es un modelo exclusivamente TTS.
- No hay capacidades multilingues: solo ingles.

## Casos de uso

- Asistentes de voz offline en portatil: integrando `tiny_voca_kenosis.onnx` con ONNX Runtime en un cliente de escritorio se obtiene sintesis local sin conexion ni GPU, con 81x tiempo real en un hilo (unos 70 ms para una frase de 5,7 s), suficiente para respuestas conversacionales de baja latencia.
- Lectura de accesibilidad en aplicaciones de escritorio y navegador: con 5,39 MB el modelo cabe en un paquete de instalacion de una aplicacion ligera o en un servicio local que lea notificaciones y mensajes en pantalla, sin depender de APIs en la nube ni de cuotas de servicio.
- Videojuegos narrativos o interfaces de personajes: el control de `speed`, `pitch_shift` y `pitch_range` permite ajustar levemente la prosodia y distinguir voces `F2`/`M2` para dialogos de NPC, con una huella de memoria y disco muy reducida en comparacion con el modelo original (21,39 MB).
- Generacion de avisos y prompts guiados en sistemas embebidos: en dispositivos con CPU ARM/x86 sin acelerador, el modelo ofrece 63x-81x tiempo real segun el runtime y el numero de hilos, apto para mensajes cortos de estado de maquinas o electrodomesticos.
- Aplicaciones de audioeducativo o de idiomas (ingles): al soportar solo ingles, encaja en practicas de pronunciacion y generacion de clips de refuerzo auditivo, con salida a 24 kHz directamente reproducible en un reproductor estandar.
- Automatizacion de locuciones en pipelines de video o audio: scripts que generan narraciones por lotes desde texto, por ejemplo en herramientas de creacion de contenido, pueden invocar el CLI incluido `run_tts.py` y convertir texto a WAV a 24 kHz sin GPU, manteniendo el coste computacional en segundos para minutos de audio.
- Control de calidad y regresion de sistemas TTS: el script `eval_tts.py` sobre 68 clips y el benchmark de WER de la model card permiten validar cuantizaciones o cambios de runtime en CPU antes de desplegar.

## Benchmarks y rendimiento

La model card incluye dos evaluaciones: precision (WER, menor es mejor, con `faster-whisper` `base.en` sobre 68 clips de `eval_sentences.json`) y velocidad (tiempo mediano para una frase de 5,7 s, 10 ejecuciones alternas, Intel Core i5-13420H con AVX-VNNI). Los tamanos son solo del fichero `.onnx`.

Precision (WER):

| Modelo | ONNX Runtime | OpenVINO | Tamano |
|---|---:|---:|---:|
| Original | 1,00 % (8/804) | 1,00 % (8/804) | 21,39 MB |
| Kenosis | 1,12 % (9/804) | 1,49 % (12/804) | 5,39 MB |
| ORT `quantize_dynamic` | 0,87 % (7/804) | 0,87 % (7/804) | 8,12 MB |

Velocidad (tiempo mediano, menor es mejor; en parentesis, multiplos de tiempo real):

| Runtime | Modelo | 1 hilo | 4 hilos |
|---|---|---:|---:|
| ONNX Runtime | Original | 109,7 ms (51,7x) | 57,8 ms (98,1x) |
| ONNX Runtime | Kenosis | 69,8 ms (81,4x) | 32,1 ms (177,0x) |
| ONNX Runtime | ORT `quantize_dynamic` | 127,6 ms (45,1x) | 82,1 ms (70,1x) |
| OpenVINO | Original | 127,6 ms (44,5x) | 56,5 ms (100,5x) |
| OpenVINO | Kenosis | 89,4 ms (63,6x) | 39,4 ms (144,2x) |
| OpenVINO | ORT `quantize_dynamic` | 160,1 ms (35,9x) | 67,2 ms (85,6x) |

No se han publicado resultados de benchmarks adicionales (por ejemplo MOS o metricas de naturalidad) en la informacion disponible.

## Requisitos de hardware

- No requiere GPU: el modelo esta disenado para inferencia en CPU.
- VRAM estimada: no aplica; memoria del sistema ocupada no especificada, pero el artefacto es de 5,39 MB y el modelo original de 21,39 MB.
- GPU recomendadas: no aplica ni se indican.
- Cabe en cualquier CPU consumer; las mediciones publicadas se han hecho en un Intel Core i5-13420H con AVX-VNNI.
- Opciones de despliegue: ONNX Runtime (`CPUExecutionProvider`) y OpenVINO (`openvino.Core().compile_model(..., "CPU")`). No se mencionan vLLM, llama.cpp, Ollama ni TGI para este modelo.
- Latencia y throughput: 69,8 ms en 1 hilo y 32,1 ms en 4 hilos con ONNX Runtime (81,4x y 177,0x tiempo real); 89,4 ms en 1 hilo y 39,4 ms en 4 hilos con OpenVINO (63,6x y 144,2x), para una frase de 5,7 s en el equipo de referencia.
- Requiere conversiones y dependencias: `onnxruntime`, `numpy`, `soundfile`, `huggingface_hub` y la libreria `dizione` para fonemizar (o el CLI `run_tts.py` incluido).

## Comparativa con modelos similares

| Modelo | Tamano | WER (ONNX Runtime) | WER (OpenVINO) | Velocidad 4 hilos ORT | Licencia |
|---|---:|---:|---:|---:|---|
| tiny-voca original | 21,39 MB | 1,00 % | 1,00 % | 57,8 ms (98,1x) | Apache-2.0 |
| tiny-voca Kenosis (este) | 5,39 MB | 1,12 % | 1,49 % | 32,1 ms (177,0x) | Apache-2.0 sobre el derivado |
| tiny-voca + ORT `quantize_dynamic` | 8,12 MB | 0,87 % | 0,87 % | 82,1 ms (70,1x) | Apache-2.0 |

No se dispone de comparativa con otros modelos TTS de terceros en la informacion proporcionada. La comparacion disponible se limita a las tres variantes de tiny-voca evaluadas en la model card, donde Kenosis ofrece el menor tamano y la mayor velocidad, a cambio de un aumento de 12 a 49 puntos basicos de WER frente al original.

## Limitaciones y advertencias

- Solo soporta ingles; no es multilingue y el fonemizador (`dizione` o `phonemizer/`) esta orientado al ingles.
- El WER de Kenosis es ligeramente superior al original (1,12 % frente a 1,00 % en ONNX Runtime y 1,49 % frente a 1,00 % en OpenVINO); ORT `quantize_dynamic` obtiene el mejor WER (0,87 %) con un tamano de 8,12 MB.
- El modelo original emplea senal de ruido aleatoria, por lo que los recuentos de palabras pueden variar en una unidad entre ejecuciones y la salida no es completamente determinista.
- La evaluacion se ha hecho con `faster-whisper` `base.en` sobre 68 clips; no se han publicado metricas de naturalidad subjetiva (MOS) ni evaluaciones sobre dominios distintos al conjunto de evaluacion.
- El cuantizador Kenosis es propietario de Core Epoch LLC y la licencia Apache-2.0 no concede derechos sobre el; se debe distinguir entre el modelo derivado (Apache-2.0) y la herramienta de cuantizacion.
- `phonemizer/` conserva sus propias licencias de terceros (`LICENSE.cmudict`, `LICENSE.homograph-data`), que deben respetarse al redistribuir.
- La arquitectura y el numero de parametros no se detallan en la informacion de la model card, lo que dificulta hacer una auditoria formal del modelo base.
- El repo figura con tamano 0.0 GB en la ficha de Hugging Face y 62 descargas, lo que indica una adopcion muy baja y una validacion comunitaria practicamente inexistente.
- Para uso en produccion con frases largas no hay un limite documentado de longitud de fonemas; conviene trocear el texto en la aplicacion cliente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/CoreEpoch/tiny-voca-kenosis
- Modelo base: https://huggingface.co/n4ze3m/tiny-voca
- Pagina de Kenosis: https://coreepoch.dev/kenosis/
- Benchmarks de runtime: https://github.com/CoreEpoch/kenosis-runtime-benchmarks
- Modelos de CoreEpoch: https://huggingface.co/CoreEpoch
- Libreria de fonemizacion dizione: https://github.com/n4ze3m/dizione
- Contacto: contact@coreepoch.dev
