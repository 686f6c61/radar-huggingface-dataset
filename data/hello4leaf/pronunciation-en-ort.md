# hello4leaf/pronunciation-en-ort

## Resumen

`hello4leaf/pronunciation-en-ort` es una redistribucion del modelo `vksbhandary/pronunciation-en` en formato ONNX Runtime `.ort`, optimizado con estilo de optimizacion fijo y plataforma objetivo ARM para su uso en dispositivos moviles con compilaciones minimas de ORT (iOS/Android). El modelo realiza reconocimiento de fonemas en ingles sobre audio de entrada mediante una arquitectura wav2vec2 con cabeza CTC, partiendo del checkpoint afinado `nrshoudi/speech_ocean_wav2vec_mdd` y, en ultima instancia, del modelo base `facebook/wav2vec2-large-xlsr-53`.

El valor diferencial de este repositorio no es nuevo entrenamiento, sino la conversion y el parcheado de compatibilidad: se han reescrito los 8 nodos `ConvInteger` de `model.int8.onnx` desplazando sus pesos y zero-points de `int8` a `uint8` (+128) para que el EP de CPU de ONNX Runtime en ARM64 los acepte, y se ha convertido el grafo a `.ort` con `--optimization_style Fixed --target_platform arm`. La verificacion reportada indica una diferencia maxima absoluta de logits de 0.0 frente al ONNX parcheado, con salida `logits` de forma `[1, 49, 127]` para una entrada dummy de `[1, 16000]` float32.

Es relevante porque permite ejecutar evaluacion de pronunciacion y transcripcion fonemica en ingles completamente en dispositivo, sin dependencias de framework de alto nivel, en un paquete de 0.3 GB con licencia Apache 2.0, lo que facilita la integracion en aplicaciones moviles de aprendizaje de idiomas o asistencia a la pronunciacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | wav2vec2 (transformer convolucional y autoatencion) con cabeza CTC; inferencia en ONNX Runtime `.ort` |
| Parametros totales | no disponible (pesos derivados de `wav2vec2-large-xlsr-53`; repo de 0.3 GB con cuantizacion int8) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica en el sentido de texto; ventana de audio procesada por inferencia (validado con 1.0 s -> `[1, 49, 127]` y 3.0 s -> `[1, 149, 127]`) |
| Tipos de cuantizacion | int8 (post-entrenamiento, con nodos `ConvInteger` U8U8 tras desplazamiento +128) |
| Idiomas soportados | en |
| Licencia | apache-2.0 |
| Formato de pesos | `.ort` (ONNX Runtime, `Fixed`, target ARM); el repo tambien incluye `vocab.json` y `model_config.json` |
| Vocabulario de salida | 127 clases (dimensión logits = 127) |
| Tarea / pipeline | Reconocimiento de fonemas / evaluacion de pronunciacion (CTC) |
| Runtime requerido | `onnxruntime==1.23.2` (verificado tambien con `1.32.0`) |
| Entrada | tensor float32 `[1, 16000]` (audio 16 kHz, 1 s) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura wav2vec2, que combina un extractor convolucional de caracteristicas sobre la forma de onda con una pila de bloques de autoatencion y una cabeza de clasificacion CTC que emite una secuencia de fonemas (127 clases segun la dimension de `logits`). La cadena de procedencia es: `facebook/wav2vec2-large-xlsr-53` como modelo base, `nrshoudi/speech_ocean_wav2vec_mdd` como checkpoint afinado (asociado a deteccion de errores de pronunciacion / MDD) y `vksbhandary/pronunciation-en` como version ONNX redistribuida.

Este repositorio **no entrena ni afina pesos**. La unica modificacion sobre el ONNX upstream es instrumental: se desplazan +128 los inicializadores de pesos (`int8`) y el zero-point escalar (`int8`, 0) de los 8 nodos `ConvInteger` a `uint8` (zero-point 128), preservando semanticamente el resultado (desplazamiento U8S8 a U8U8 sin perdida), y despues se convierte el grafo a `.ort` con `python3 -m onnxruntime.tools.convert_onnx_models_to_ort ... --optimization_style Fixed --target_platform arm`. No se dispone de informacion sobre volumen de dataset, composicion, duracion de audio de entrenamiento, ni sobre uso de RLHF/DPO; dichos datos corresponden al modelo original y no estan documentados en la model card de esta redistribucion.

## Capacidades

- Reconocimiento automatico de fonemas en ingles a partir de audio 16 kHz, emitido como secuencia de etiquetas CTC sobre 127 clases.
- Evaluacion de pronunciacion (pronunciation assessment) y deteccion de errores de pronunciacion (MDD) derivada del fine-tuning base.
- Inferencia en dispositivo (on-device) via ONNX Runtime con compilacion minima para iOS y Android sobre ARM64.
- Salida de logits por frame (p.ej. 49 frames para 1 s, 149 para 3 s) que permite construir alineamientos forzados y puntuaciones de confianza.
- Ejecucion de bajo nivel sin dependencias de PyTorch o TensorFlow en produccion.
- No se documentan capacidades de tool calling, agentes, vision, audio generativo, razonamiento o multilingue (solo `en`).

## Casos de uso

- Aplicacion movil de aprendizaje de ingles: integracion del `.ort` en una app iOS/Android para comparar la transcripcion fonemica del alumno con el fonema objetivo y mostrar correcciones de articulacion.
- Evaluacion de pronunciacion offline: puntuacion de lecturas de palabras o frases cortas sin conexion a red, aprovechando el tamano reducido (repo 0.3 GB) y la ausencia de dependencias pesadas.
- Sistemas de ayuda a la logopedia: procesamiento local de grabaciones cortas para detectar sustituciones o omisiones de fonemas en terapia de rehabilitacion del habla, manteniendo el audio en el dispositivo.
- Analisis de grabaciones de formacion corporativa: transcripcion fonemica en lote de mensajes de voz en ingles para auditoria de pronunciacion y calidad de datos de entrenamiento de asistentes de voz.
- Investigacion en MDD (mispronunciation detection and diagnosis): uso de los logits por frame como caracteristicas para sistemas de diagnostico de errores foneticos en corpus en ingles.
- Prototipado de pipelines de reconocimiento fonetico para sistemas ASR hibridos: utilizacion del modelo como componente acustico-CTC de bajo coste en entornos embebidos o Raspberry Pi con ARM64.
- Alineamiento forzado y evaluacion de calidad de TTS: comparar la salida fonemica esperada de una sintesis con la transcrita del audio resultante para control de calidad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM: no disponible de forma explicita; el repo pesa 0.3 GB y el archivo `model.int8.ort` es int8, por lo que la huella esperada en ejecucion es del orden de cientos de MB (no confirmado en documentacion).
- GPU: no requiere GPU; el formato `.ort` con target ARM esta optimizado para CPU ARM64 (EP de CPU de ONNX Runtime).
- Dispositivos objetivo: iOS y Android con compilaciones minimas de ORT; tambien verificado con `onnxruntime` Python 1.23.2 y 1.32.0 en plataforma.
- Despliegue: ONNX Runtime (`model.int8.ort`); no se documentan exportaciones a GGUF, llama.cpp, Ollama, vLLM ni TGI.
- Latencia y throughput: no disponibles; la model card solo informa de una pasada de verificacion con entrada dummy `[1, 16000]` sin tiempos.
- Entrada: audio mono 16 kHz, tensor float32 `[1, 16000]` por ventana de 1 s.

## Comparativa con modelos similares

| Modelo | Formato principal | Cuantizacion | Contexto audio | Licencia | Uso movil / ARM | Notas |
|---|---|---|---|---|---|---|
| `hello4leaf/pronunciation-en-ort` | `.ort` (ONNX Runtime) | int8, ConvInteger U8U8 | Ventanas de 1-3 s verificadas | Apache-2.0 | Si (target arm, compilacion minima) | Sin reentrenamiento; solo formato y compatibilidad |
| `vksbhandary/pronunciation-en` | ONNX | int8 | no disponible | Apache-2.0 | Parcial (requiere ORT estandar) | Modelo upstream de este repo |
| `nrshoudi/speech_ocean_wav2vec_mdd` | PyTorch (checkpoint) | no disponible | no disponible | Apache-2.0 | No orientado a movil | Checkpoint afinado para MDD |
| `facebook/wav2vec2-large-xlsr-53` | PyTorch / safetensors | no cuantizado en origen | ~25 s de audio tipico (segun documentacion upstream, no citada aqui) | Apache-2.0 | No orientado a movil | Modelo base multilingue |

## Limitaciones y advertencias

- Solo soporta ingles (`en`); no hay soporte multilingue documentado.
- No se han publicado benchmarks (WER, PER, F1 de MDD, etc.), por lo que el rendimiento real frente a alternativas no esta verificada.
- El modelo no ha sido reentrenado: cualquier sesgo o limitacion del checkpoint original se hereda sin cambios.
- Requiere una version de ONNX Runtime compatible con el formato `.ort` generado (validado en 1.23.2 y 1.32.0); versiones anteriores pueden no cargar el archivo.
- El proceso de cuantizacion int8 introduce error numerico potencial frente al modelo en float, aunque en la verificacion del cambio U8S8 -> U8U8 la diferencia maxima de logits fue 0.0 respecto al ONNX parcheado.
- Las formas de salida dependen de la duracion del audio (49 frames para 1 s, 149 para 3 s); no se documentan ventanas maximas admitidas.
- No se documenta el vocabulario fonemico concreto (127 clases) ni las convenciones de etiquetado; es necesario consultar `vocab.json` y el modelo upstream.
- Riesgo de alucinacion en el sentido de transcripciones foneticas plausibles para audio ruidoso o fuera de dominio, no cuantificado.
- La licencia Apache 2.0 permite uso comercial, pero deben respetarse las obligaciones de atribucion (existen `LICENSE` y `NOTICE` en el repo).
- El modelo tiene 0 descargas y 1 like en el momento de la consulta; no hay evidencia de uso en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/hello4leaf/pronunciation-en-ort
- Modelo upstream ONNX: https://huggingface.co/vksbhandary/pronunciation-en
- Checkpoint afinado: https://huggingface.co/nrshoudi/speech_ocean_wav2vec_mdd
- Modelo base: https://huggingface.co/facebook/wav2vec2-large-xlsr-53
