# arach/parakeet-coreml-recipe

## Resumen

`arach/parakeet-coreml-recipe` no es un modelo de pesos en si, sino una receta reproducible de cuatro scripts que convierte el checkpoint de reconocimiento de voz NVIDIA Parakeet TDT 0.6B v3 al formato Core ML, con el objetivo de ejecutarlo sobre la Neural Engine de los chips Apple Silicon. El autor publica el pipeline completo (exportación a TorchScript, conversión a Core ML, verificación numérica y cálculo de WER sobre LibriSpeech) junto con el modelo resultante, alojado en un repositorio aparte (`arach/parakeet-tdt-0.6b-v3-coreml`), una carpeta de 477 MB.

El interes practico esta en que resuelve un problema de despliegue: llevar un modelo ASR de 0,6 mil millones de parametros, originalmente entrenado en NeMo y dependiente de PyTorch, a un artefacto Core ML cuantizado con paletas de seis bits que corre en el Neural Engine de un Mac sin GPU dedicada. El pipeline se ejecuto en un M2 MacBook Air, con un tiempo de conversion de unos 20 minutos dominado por el clustering de pesos del encoder.

La relevancia es de nicho pero clara para quien quiera transcribir audio en local en macOS con latencia baja y sin depender de servicios en la nube. La receta incluye un paso opcional de limpieza de transcripciones mediante un BERT-Tiny afinado publicado por separado, y documenta una trampa relevante de NeMo: su metodo `transcribe()` deja el encoder en modo entrenamiento, lo que degrada el trazado si no se corrige.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Receta de conversion Core ML sobre NVIDIA Parakeet TDT 0.6B v3 (encoder-decoder con Token-and-Duration Transducer) |
| Parametros totales | 0,6 mil millones (modelo base) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (audio de entrada de hasta 15 segundos en los ejemplos de la receta) |
| Tipos de cuantizacion | Paletas de seis bits para el encoder; resto de piezas sin detallar |
| Idiomas soportados | no disponible |
| Licencia | MIT para los scripts; CC-BY-4.0 para el modelo NVIDIA convertido; Apache-2.0 para los pesos de limpieza |
| Formato de pesos | Core ML (artefacto final de 477 MB); TorchScript como paso intermedio |

## Arquitectura y entrenamiento

La receta no entrena ningun modelo: parte del checkpoint publicado por NVIDIA (`nvidia/parakeet-tdt-0.6b-v3`), un sistema ASR basado en transductores TDT (Token-and-Duration Transducer) con encoder y decoder. El script `export.py` descarga el checkpoint, traza cuatro piezas del modelo a TorchScript y guarda tensores de referencia; `build.py` convierte esos trazados a Core ML y comprime el encoder mediante clustering de pesos a paletas de seis bits; `check.py` compara cada pieza Core ML contra NeMo sobre los tensores de referencia; y `score.py` transcribe un subconjunto de test de LibriSpeech y reporta la tasa de error de palabras.

Una innovacion tecnica destacable del pipeline es el tratamiento del modo de evaluacion: NeMo deja el encoder en modo entrenamiento tras `transcribe()`, de modo que un trazado posterior registra dropout y estadisticas de batch, y el encoder puntua 0,74 frente a NeMo en lugar de 1,0. `export.py` traza primero y verifica que ninguna parte del modelo siga en modo entrenamiento, lo que garantiza equivalencia numerica con el original. La receta depende de `nemo_toolkit[asr]` 3.0.0 y `torch` 2.7.0 para la exportacion, y de `coremltools` 9.0, `numpy`, `soundfile` y `jiwer` para las fases posteriores, con macOS 15 o superior para ejecutar los modelos Core ML.

## Capacidades

- Reconocimiento automatico de voz (ASR) en local sobre Apple Silicon mediante Core ML y Neural Engine.
- Conversion reproducible de un checkpoint NeMo a Core ML con verificacion numerica por piezas.
- Cuantizacion del encoder a paletas de seis bits para reducir el tamano del artefacto a 477 MB.
- Evaluacion de calidad mediante WER sobre LibriSpeech test-clean.
- Limpieza opcional de transcripciones con un BERT-Tiny afinado (checkpoint separado de 17,48 MB) que actua como postproceso de texto.
- Ejecucion en CPU/Neural Engine de Mac, sin necesidad de GPU dedicada.
- No soporta tool calling, agentes ni razonamiento multi-paso: es una receta de despliegue ASR, no un modelo generativo de proposito general.

## Casos de uso

- Transcripcion local en macOS: usar el artefacto Core ML resultante para convertir notas de voz o reuniones en texto sin enviar audio a la nube, aprovechando que el modelo corre en el Neural Engine del Mac.
- Aplicaciones de dictado en tiempo real: integrar el modelo en una app de escritorio para macOS con entrada de audio de hasta 15 segundos por fragmento, con carga posterior a la primera compilacion en menos de dos segundos.
- Prototipado de pipelines ASR en Apple Silicon: emplear `score.py` y el conjunto de referencia de LibriSpeech para medir el WER antes de adoptar el modelo en produccion.
- Postproceso de transcripciones: encadenar el modelo con el checkpoint de limpieza (`arach/transcript-cleanup-tiny`) para corregir puntuacion y formato en el texto resultante, en un entorno Python separado por las versiones de PyTorch fijadas.
- Reproduccion y auditoria de conversiones Core ML: usar la receta como plantilla para convertir otros checkpoints NeMo a Core ML, siguiendo el patron de trazado en modo evaluacion y verificacion por tensores.
- Investigacion sobre cuantizacion: estudiar el efecto del clustering a seis bits en el encoder comparando las salidas Core ML contra NeMo con `check.py`.
- Despliegue offline en equipos de campo: llevar la transcripcion a portatiles Mac sin conectividad, con un artefacto de 477 MB facil de distribuir.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La receta menciona que `score.py` calcula el WER sobre LibriSpeech test-clean, pero no incluye cifras concretas en la model card. Si se documentan tiempos operativos: la conversion en `build.py` tarda unos 20 minutos en un M2 MacBook Air, la primera compilacion del encoder por macOS tarda aproximadamente un minuto y medio, y las cargas posteriores menos de dos segundos.

## Requisitos de hardware

- El artefacto final ocupa 477 MB en disco y esta pensado para ejecutarse en la Neural Engine de chips Apple Silicon.
- Hardware de referencia del autor: M2 MacBook Air (pasos 2 a 4); el paso 1 se ejecuto en Linux.
- Sistema operativo: macOS 15 o superior para los modelos Core ML.
- No requiere GPU dedicada; se apoya en CPU y Neural Engine del Mac.
- Software: Python 3.11 o 3.12, `nemo_toolkit[asr]` 3.0.0, `torch` 2.7.0, `coremltools` 9.0, `numpy`, `soundfile` y `jiwer`.
- Latencia y throughput: no disponibles mas alla de los tiempos de carga y compilacion indicados.

## Comparativa con modelos similares

| Modelo | Parametros | Formato | Licencia | Enfoque |
|---|---|---|---|---|
| arach/parakeet-coreml-recipe | 0,6 B (base) | Core ML (via TorchScript) | MIT (scripts) / CC-BY-4.0 (modelo) | Receta de conversion ASR para Apple Silicon |
| nvidia/parakeet-tdt-0.6b-v3 | 0,6 B | NeMo / PyTorch | CC-BY-4.0 | Modelo ASR original en PyTorch |
| arach/parakeet-tdt-0.6b-v3-coreml | 0,6 B | Core ML | no disponible en la informacion | Artefacto Core ML ya convertido |
| arach/transcript-cleanup-tiny | BERT-Tiny afinado | no disponible | Apache-2.0 | Limpieza de texto posterior a la transcripcion |

No se dispone de datos comparativos de rendimiento (WER, latencia) frente a alternativas en la informacion proporcionada.

## Limitaciones y advertencias

- La receta no es un modelo autonomo: requiere ejecutar los scripts y descargar el checkpoint de NVIDIA para obtener el artefacto Core ML.
- Los ejemplos de la receta asumen grabaciones de 16 kHz y menos de 15 segundos; no se documenta el comportamiento con audio mas largo.
- El paso de trazado debe hacerse en modo evaluacion; si se traza tras `transcribe()`, el encoder puntua 0,74 frente a NeMo en lugar de 1,0.
- La limpieza de transcripciones es experimental, se evaluo con texto sintetico y no forma parte de una funcionalidad integrada de Vox ni Talkie; requiere un entorno Python separado por versiones de PyTorch incompatibles.
- Licencias mixtas: los scripts son MIT, el modelo convertido hereda CC-BY-4.0 de NVIDIA y los pesos de limpieza son Apache-2.0. Verificar la atribucion antes de uso comercial.
- Dependencia estricta de macOS 15 o superior y de versiones concretas de `coremltools`, `torch` y `nemo_toolkit`, lo que limita la portabilidad.
- No hay informacion sobre sesgos, idiomas soportados ni riesgo de alucinacion del modelo base en la documentacion proporcionada.
- El repositorio tiene 0 descargas y 1 like en el momento de la consulta, lo que sugiere poca validacion externa.

## Enlaces

- Repositorio de la receta: https://huggingface.co/arach/parakeet-coreml-recipe
- Modelo Core ML resultante: https://huggingface.co/arach/parakeet-tdt-0.6b-v3-coreml
- Checkpoint de limpieza de transcripciones: https://huggingface.co/arach/transcript-cleanup-tiny
- Modelo base NVIDIA: https://huggingface.co/nvidia/parakeet-tdt-0.6b-v3
- Tutorial paso a paso: https://talkie.to/blog/parakeet-recipe
