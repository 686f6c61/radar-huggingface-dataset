# FrameHold/filler-3class-v3-onnx

## Resumen

El modelo `FrameHold/filler-3class-v3-onnx` es un detector de muletillas del ingles a nivel de trama, entrenado por el autor FrameHold como componente de FrameHold, una aplicacion de coaching de llamadas para Windows 11. Clasifica cada 20 ms de audio en una de tres clases: `none`, `uh` o `um`, de modo que devuelve marcas temporales y recuentos de muletillas sin necesidad de un modelo de reconocimiento automatico del habla ni de una transcripcion.

Se distribuye como un unico fichero ONNX de 48,2 MB en FP16 con entradas y salidas en FP32, ejecutable con `onnxruntime` sobre CPU. La model card indica un rendimiento aproximado de 43x tiempo real en CPU, lo que permite su uso en tiempo real en maquinas sin GPU. Deriva de `ntu-spml/distilhubert` y se ha ajustado con pseudo-etiquetas obtenidas por alineamiento forzado sobre el corpus AMI Meeting de EdinburghCSTR.

Su relevancia practica es acotada pero clara: cubre el caso de quien solo necesita contar o localizar `uh` y `um` sin desplegar un modelo ASR de 600 M de parametros, a cambio de un alcance muy restringido (solo ingles, solo esas dos muletillas, sin otros marcadores de disfluencia).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer bidireccional (DistilHuBERT) con cabeza de clasificacion por trama; no causal |
| Parametros totales | no disponible (el fichero ONNX FP16 ocupa 48,2 MB) |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible; ventana dinamica de audio, 320 muestras (20 ms) por trama; un audio de 10 s produce 499 tramas |
| Tipos de cuantizacion | FP16 en pesos, con entrada y salida FP32; el softmax esta dentro del grafo |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (`filler_3class_v3_fp16.onnx`) ejecutable con `onnxruntime` |
| Entrada | `audio`, forma `(1, samples)`, `float32`, PCM mono a 16 kHz en `[-1.0, 1.0]`, longitud dinamica |
| Salida | `probs`, forma `(1, frames, 3)`, `float32`, probabilidades softmax `[none, uh, um]` |
| Tarea | Clasificacion de audio a nivel de trama (audio-classification) |
| Tamano del repositorio | 0,1 GB |

## Arquitectura y entrenamiento

El modelo parte de `ntu-spml/distilhubert`, un transformer bidireccional obtenido por destilacion de HuBERT, y le anade una cabeza de clasificacion por trama que emite una distribucion softmax de tres clases para cada 20 ms de audio (320 muestras a 16 kHz). La pila convolucional de entrada descarta una trama en el borde, por lo que el numero de tramas de salida es aproximadamente `samples / 320` menos una. Al ser bidireccional, el modelo no es causal: para inferencia en flujo continuo la model card recomienda una ventana deslizante.

El entrenamiento y la evaluacion se apoyan en el corpus `edinburghcstr/ami` (AMI Meeting Corpus). Las etiquetas de entrenamiento y de evaluacion son pseudo-etiquetas generadas por alineamiento forzado, no fronteras anotadas manualmente. Las particiones de test de AMI empleadas para la evaluacion declarada no se usaron en entrenamiento, seleccion de checkpoint ni calibracion, segun la model card. No se documentan el numero de tokens o horas de audio de entrenamiento, la composicion del dataset ni el uso de RLHF o DPO. El autor indica que el modelo dejo de utilizarse en FrameHold cuando la aplicacion paso a un stack ASR completo (NVIDIA Parakeet TDT 0.6B), y que lo publica para quien solo necesite deteccion de muletillas.

## Capacidades

- Clasificacion por trama a 20 ms en tres clases: `none`, `uh`, `um`.
- Deteccion de muletillas del ingles con marcas temporales de inicio y fin y duracion en milisegundos.
- Inferencia sobre CPU con `onnxruntime` (proveedor `CPUExecutionProvider`), sin GPU.
- Funcionamiento sobre audio PCM mono a 16 kHz de longitud dinamica; el script de ejemplo incluye remuestreo con `scipy.signal.resample_poly`.
- Decodificacion de tramas a eventos de palabra mediante umbral sobre `P(uh) + P(um)`, agrupacion con `min_frames` y `merge_gap`, y desambiguacion posterior de la etiqueta `uh` frente a `um` por probabilidad media en el span.
- Presets de decodificacion documentados: por defecto (`threshold=0.35`, `min_frames=4`, `merge_gap=3`, orientado a minimizar falsos positivos en tiempo real) y de alta recall (`threshold=0.35`, `min_frames=3`, `merge_gap=3`, orientado a recuento a posteriori).
- Comportamiento documentado sobre silencio digital puro: probabilidad maxima conjunta de muletilla de 0,0039.
- Incluye un script opcional `mic_test.py` para pruebas con microfono en directo o con ficheros WAV (probado en Windows).
- No soporta tool calling, no es un modelo generativo, no procesa vision ni audio mas alla de la clasificacion descrita.

## Casos de uso

- Recuento de muletillas en grabaciones de reunion: se pasa el WAV a 16 kHz mono por el modelo y se aplican los umbrales del preset de alta recall para obtener el numero de `uh` y `um` por participante sin desplegar un ASR completo.
- Retroalimentacion en tiempo real en aplicaciones de voz: el coste de 48 MB en CPU y un consumo muy inferior al de un ASR de 600 M de parametros permiten ejecutar el detector junto al stack principal y emitir avisos mientras el usuario habla.
- Analisis de calidad de locucion o doblaje: localizacion de marcas temporales de `uh` y `um` para revision manual de la edicion, con eventos devueltos en segundos y duracion en milisegundos.
- Segmentacion previa para pipelines de ASR: las marcas de muletilla se pueden usar para excluir o etiquetar tramos antes de transcribir, reduciendo el ruido en la transcripcion final.
- Telefonia y atencion al cliente con microfono de diadema: en condiciones IHM el modelo obtiene precisión 0,952 y F1 0,861 con el preset por defecto, adecuado para metricas agregadas por agente.
- Evaluacion de entrenamientos o cursos de comunicacion: procesado por lotes en CPU de horas de audio para generar series temporales de densidad de muletillas por minuto.
- Monitorizacion en entornos con hardware limitado: despliegue en portatiles o servidores sin GPU gracias al formato ONNX y al proveedor de ejecucion de CPU.

## Benchmarks y rendimiento

Evaluacion declarada en la model card sobre particiones de test reservadas de AMI Meeting Corpus, con el fichero ONNX FP16 y `CPUExecutionProvider`. IHM corresponde a microfonos de diadema individuales; SDM, a un microfono unico en sala con reverberacion y cruce de voces. Un evento predicho cuenta como acierto si solapa con la referencia en +-5 tramas (+-100 ms). FP/min se calcula solo sobre clips sin muletillas en la transcripcion de referencia.

| Split | Clips | Decodificador | Precision | Recall | F1 | UH/UM | FP/min |
|---|---|---|---|---|---|---|---|
| IHM | 2.552 | `mf=4, th=0,35` (por defecto) | 0,952 | 0,786 | 0,861 | 97,1 % | 0,17 |
| IHM | 2.552 | `mf=3, th=0,35` | 0,935 | 0,816 | 0,872 | 97,2 % | 0,31 |
| SDM | 2.466 | `mf=4, th=0,35` (por defecto) | 0,869 | 0,600 | 0,710 | 93,3 % | 0,41 |
| SDM | 2.466 | `mf=3, th=0,35` | 0,827 | 0,630 | 0,715 | 93,4 % | 0,66 |

Historial de versiones sobre los mismos clips de test:

| Version | Split | Decodificador | Precision | Recall | F1 | FP/min |
|---|---|---|---|---|---|---|
| V1 | IHM | `mf=3, th=0,35` | 0,951 | 0,752 | 0,840 | 0,16 |
| V2 | IHM | `mf=3, th=0,35` | 0,917 | 0,783 | 0,845 | 0,41 |
| V3 | IHM | `mf=4, th=0,35` | 0,952 | 0,786 | 0,861 | 0,17 |

No se han publicado resultados de MMLU, HumanEval u otros benchmarks genericos, que no aplican a este tipo de modelo. Tampoco se ofrecen cifras comparativas frente a otros detectores de muletillas.

## Requisitos de hardware

- VRAM: no requiere GPU. El modelo corre en CPU con `onnxruntime` (`CPUExecutionProvider`).
- Huella en disco: un unico fichero de 48,2 MB (`filler_3class_v3_fp16.onnx`); el repositorio completo ocupa 0,1 GB.
- Memoria de trabajo: no disponible de forma explicita; depende de la longitud del audio, ya que la entrada es dinamica.
- GPU recomendadas: no aplica. Cabe en cualquier CPU de consumo actual; la model card no publica requisitos minimos de CPU.
- Consumo: aproximadamente 43x tiempo real en CPU segun la model card, sin especificar la maquina de referencia ni el numero de hilos.
- Despliegue: `onnxruntime` en Python es la via documentada, con dependencias `onnxruntime`, `numpy`, `soundfile` y `scipy`. No se documentan integraciones con vLLM, llama.cpp, Ollama o TGI, que no son aplicables a un clasificador ONNX.
- Latencia: no disponible como medida absoluta; el factor de 43x tiempo real sobre 20 ms de trama implica un coste muy por debajo del tiempo real, pero la cifra no se ha detallado.

## Comparativa con modelos similares

No se dispone de datos publicados de otros detectores de muletillas a nivel de trama en la informacion proporcionada, por lo que la comparativa cuantitativa esta no disponible. Como referencia estructural:

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| frameHold/filler-3class-v3 | Clasificador por trama ONNX sobre DistilHuBERT | no disponible (48,2 MB FP16) | Ventana dinamica, 20 ms/trama | Apache 2.0 | Hugging Face |
| NVIDIA Parakeet TDT 0.6B | ASR completo citado en la model card | ~600 M | no disponible | no disponible | no disponible |
| Detectores de muletillas basados en ASR mas post-procesado | Pipeline ASR + alineamiento | dependiente del ASR | dependiente del ASR | dependiente del ASR | no disponible |

## Limitaciones y advertencias

- Alcance restringido: solo detecta `uh` y `um` en ingles. No detecta "like", "you know", "so", repeticiones, tartamudeos, "er" ni "hmm".
- Etiquetas debiles: las etiquetas de entrenamiento y evaluacion son pseudo-etiquetas de alineamiento forzado, no fronteras anotadas a mano, lo que acota la precision real de los limites temporales.
- Sensibilidad al canal: el recall cae de 0,786 en IHM a 0,600 en SDM, y F1 baja de 0,861 a 0,710; en grabaciones de sala con reverberacion y cruce de voces el rendimiento es notablemente menor.
- Tasa de falsos positivos: entre 0,17 y 0,66 eventos falsos por minuto segun split y decodificador, medida solo en clips sin muletillas de referencia.
- Modelo no causal: no es apto para flujo continuo sin ventana deslizante; un uso en streaming requiere diseno adicional de solapamiento.
- Riesgo de falso positivo sobre silencio: se documenta una probabilidad maxima conjunta de muletilla de 0,0039 en silencio digital puro, lo que conviene tener en cuenta al fijar umbrales.
- Sin soporte multilingue: el entrenamiento es solo en ingles; usarlo con otros idiomas produce resultados no validados.
- Licencia Apache 2.0: permite uso comercial con atribucion y avisos de licencia; no hay restricciones adicionales conocidas, pero deben conservarse los ficheros de licencia.
- El modelo no esta en uso activo por su propio autor en la aplicacion FrameHold, que migro a un stack ASR; se publica como utilidad independiente sin garantia de mantenimiento.
- Repositorio recien creado (0 descargas y 0 likes en la informacion disponible) y sin validacion de terceros conocida.

## Enlaces

- Hugging Face: https://huggingface.co/FrameHold/filler-3class-v3-onnx
- Aplicacion del autor: https://framehold.app
- Modelo base: https://huggingface.co/ntu-spml/distilhubert
- Dataset de entrenamiento y evaluacion: https://huggingface.co/datasets/edinburghcstr/ami
