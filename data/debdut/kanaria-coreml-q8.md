# debdut/kanaria-coreml-q8

## Resumen

Kanaria v1.0 CoreML ANE (q8) es una distribucion cuantizada y empaquetada para Apple Neural Engine del modelo de reconocimiento automatico del habla `Parakeet-Inc/kanaria`, publicada por el usuario `debdut`. No es un modelo de lenguaje generativo sino un sistema ASR de tipo RNN-T (transducer) sin estado, con decodificador greedy y contexto de dos tokens, especializado en transcripcion de japones (`ja`).

El paquete separa el modelo en dos artefactos: un encoder compilado para ANE en formato `.mlmodelc` con cuantizacion W8A16 (`encoder_ane_0.mlmodelc`) y un decodificador en Metal (`decoder_metal.bin`). Conserva el frontend acustico original Kaldi de 80 bins fbank, lo que permite reutilizar exactamente el mismo pipeline de extraccion de caracteristicas que la version base.

Su relevancia practica es acotada: el repositorio ocupa unos 0.3 GB y esta disenado para inferencia local en hardware Apple con aceleracion ANE, con una carga de 0.38 s y un RTFx de 43.9 segun la propia model card. Sin embargo, las metricas de calidad reportadas son muy pobres (WER del 100 % y CER del 51.32 % en japones), lo que sugiere un artefacto experimental o roto mas que un modelo listo para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | RNN-T (transducer) sin estado, encoder + decoder con contexto de 2 tokens |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (contexto de 2 tokens en el decodificador RNN-T) |
| Tipos de cuantizacion | W8A16 en el encoder; decodificador en Metal sin cuantizacion especificada |
| Idiomas soportados | japones (`ja`) |
| Licencia | no disponible |
| Formato de pesos | CoreML `.mlmodelc` (encoder ANE) + binario Metal `decoder_metal.bin` |

## Arquitectura y entrenamiento

La arquitectura es un sistema de reconocimiento del habla de tipo RNN-T (Recurrent Neural Network Transducer) sin estado, con un decodificador que mantiene un contexto de dos tokens y decodificacion greedy. El frontend acustico es el clasico Kaldi 80-bin fbank, lo que implica que la entrada debe preprocesarse con ese extractor de caracteristicas y no con mel-spectrogramas arbitrarios.

El modelo base es `Parakeet-Inc/kanaria`, pero la informacion disponible no detalla el numero de parametros, el volumen de datos de entrenamiento, la composicion del dataset ni si hubo tecnicas de ajuste como RLHF o DPO (poco habituales en ASR). La innovacion tecnica de esta version concreta no esta en el algoritmo sino en el empaquetado: particionado encoder/decoder para ejecutar el encoder en Apple Neural Engine con cuantizacion W8A16 y el decoder en Metal, reduciendo el espacio en disco a 273.5 MB y el tiempo de carga a 0.38 s.

## Capacidades

- Reconocimiento automatico del habla en japones (`ja`) a partir de audio preprocesado con Kaldi 80-bin fbank.
- Decodificacion greedy con contexto de dos tokens en el decodificador RNN-T.
- Ejecucion acelerada en Apple Neural Engine (encoder) y Metal (decoder) via `coremltools`.
- Inferencia local sin dependencia de red una vez descargado el paquete.
- No dispone de generacion de texto, razonamiento, codigo, matematicas, vision, tool calling, capacidades de agente ni modo de razonamiento extendido.
- Capacidad multilingue limitada al japones segun la model card.

## Casos de uso

- Transcripcion de audio en local en equipos Apple Silicon: el encoder en ANE y el decoder en Metal permiten ejecutar ASR sin GPU dedicada ni conexion a internet, con un RTFx reportado de 43.9, adecuado para dictado o notas de voz en aplicaciones de escritorio.
- Prototipado de pipelines ASR en macOS/iOS: sirve como referencia para integrar un modelo RNN-T con `coremltools` y evaluar el coste real de mover el encoder a ANE con cuantizacion W8A16.
- Evaluacion de cuantizacion W8A16 en ASR: permite comparar la degradacion de calidad frente al modelo base `Parakeet-Inc/kanaria` en el mismo conjunto de evaluacion en japones.
- Investigacion sobre empaquetado hibrido ANE + Metal: util para estudiar el reparto de carga entre Neural Engine y GPU en modelos transducer de dos componentes.
- Benchmarking de latencia de carga y throughput en dispositivos Apple: con 0.38 s de carga y 273.5 MB en disco, es un caso de prueba reproducible para medir RTFx en distintos chips.
- No se recomienda su uso en produccion para transcripcion real en japones mientras el WER reportado sea del 100 %, ya que la salida no seria utilizable sin correccion manual.

## Benchmarks y rendimiento

Datos reportados en la model card del autor:

| Metrica | Valor |
|---|---:|
| Tamano en disco (MB) | 273.5 |
| Tiempo de carga (s) | 0.38 |
| RTFx | 43.9 |
| WER en `ja` (%) | 100.00 |
| CER en `ja` (%) | 51.32 |

No se han publicado resultados comparativos con otros modelos ASR en la informacion disponible. El WER del 100 % indica que la transcripcion no coincide con la referencia en ninguna palabra del conjunto evaluado, lo que apunta a un fallo de exportacion, de preprocesado o de decodificacion mas que a una limitacion esperable de la cuantizacion W8A16.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: no disponible de forma explicita; el paquete ocupa 273.5 MB en disco, por lo que la huella en memoria deberia ser del orden de cientos de MB, aunque no se especifica.
- GPU recomendadas: no aplica GPU CUDA; el encoder requiere Apple Neural Engine y el decoder Metal, es decir, hardware Apple Silicon (serie M) o dispositivos Apple compatibles con CoreML.
- Cabe en hardware de consumo Apple: si, en cualquier Mac con chip de la serie M o dispositivo iOS compatible con CoreML y ANE.
- Opciones de despliegue: `coremltools` (`ct.models.CompiledMLModel` con `ComputeUnit.ALL`), descarga via `hf download` con `HF_ENDPOINT` configurable. No hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI, ya que no es un modelo de lenguaje.
- Latencia y throughput: tiempo de carga de 0.38 s y RTFx de 43.9 segun la model card; no se detalla el hardware exacto empleado en la medicion.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Kanaria v1.0 CoreML ANE (q8) | RNN-T ASR | no disponible | contexto de 2 tokens en decoder | `ja` | no disponible | Hugging Face, CoreML |
| `Parakeet-Inc/kanaria` (base) | RNN-T ASR | no disponible | no disponible | `ja` | no disponible | Hugging Face |
| Whisper (variantes) | Encoder-decoder transformer | 39M a 1.55B | 30 s de audio | multilingue | MIT (segun variante) | Hugging Face, amplia difusion |
| wav2vec 2.0 / MMS | CTC / self-supervised | 95M a 1B+ | no aplica | multilingue | MIT / CC-BY-NC segun variante | Hugging Face |

La comparativa es aproximada: no hay datos publicados de parametros ni de calidad para Kanaria en la informacion disponible, y las cifras de Whisper y wav2vec 2.0 corresponden a conocimiento general de esos modelos, no a mediciones de esta ficha.

## Limitaciones y advertencias

- Calidad muy baja reportada: WER del 100 % y CER del 51.32 % en japones, lo que invalida su uso en produccion sin una revision previa del pipeline de exportacion y decodificacion.
- Solo soporta japones (`ja`); no hay evidencia de funcionamiento en otros idiomas.
- Requiere el frontend Kaldi 80-bin fbank exacto; usar otro extractor de caracteristicas producira resultados incorrectos.
- Dependencia de hardware Apple: el encoder esta compilado para ANE y el decoder para Metal, por lo que no es portable a Linux, Windows o GPUs CUDA sin reexportar el modelo.
- Licencia no disponible: no se puede confirmar si el uso comercial esta permitido; conviene consultar la licencia del modelo base `Parakeet-Inc/kanaria` antes de cualquier despliegue.
- Repositorio con 0 descargas y 0 likes, creado y actualizado en diciembre de 2026, sin pipeline declarado ni idiomas declarados en metadatos: senales de un artefacto experimental sin validacion externa.
- Riesgo de alucinacion y de transcripciones corruptas: en ASR, un WER del 100 % implica salidas sin relacion con el audio, no solo errores puntuales.
- No hay informacion sobre sesgos, dominio de entrenamiento, condiciones acusticas soportadas ni duracion maxima de audio.

## Enlaces

- Hugging Face: https://huggingface.co/debdut/kanaria-coreml-q8
- Modelo base: `Parakeet-Inc/kanaria` (referenciado en la model card, sin URL directa en la informacion disponible)
- No se han encontrado papers, blogs, repositorios adicionales ni demos en la informacion proporcionada.
