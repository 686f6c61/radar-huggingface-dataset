# alekringtonnn-ai/zubr-tts-2-multilingual

## Resumen

Zubr TTS 2 Multilingual es un sistema de síntesis de voz neuronal (text-to-speech) desarrollado por Zubr-AI, especializado en bielorruso y con soporte para otros diez idiomas (ingles, ruso, ucraniano, polaco, aleman, frances, espanol, italiano, portugues y turco). Se trata de un fine-tuning del modelo base `k2-fsa/OmniVoice` de 0,6B parametros (612.577.288 parametros totales segun los metadatos del Hub), empaquetado como una cascada de tres etapas que combina dos redes neuronales ligeras propias con el generador acustico principal.

La propuesta diferencial frente a un TTS convencional es el control neural de la prosodia: un predictor de acentos lexicos para bielorruso (`MiniStressNet`, ~32K parametros) y un predictor de duraciones de pausa (`ZubrPauseNet`, ~45K parametros) que sustituye los retardos fijos por puntuacion por estimaciones dinamicas entre 0,05 s y 0,85 s. El modelo soporta clonacion de voz zero-shot a partir de una muestra de 3 a 10 segundos y control de estilo mediante instrucciones en lenguaje natural (genero, tono, edad).

Es relevante porque cubre un idioma con pocos recursos TTS de calidad (bielorruso) dentro de un unico modelo multilingue con licencia Apache 2.0, lo que facilita su integracion en productos comerciales sin restricciones de uso.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Cascada TTS: `MiniStressNet` (CNN a nivel de caracter, ~32K parametros) + `ZubrPauseNet` (CNN 1D con pooling por self-attention, ~45K parametros) + modelo acustico generativo de 0,6B basado en `k2-fsa/OmniVoice` |
| Parametros totales | 612.577.288 (pesos del modelo acustico, metadatos del Hub); las dos redes auxiliares suman ~77K parametros adicionales |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No disponible (no se especifica ventana de contexto textual; `ZubrPauseNet` opera con `max_len = 64` caracteres por grupo de respiracion) |
| Tipos de cuantizacion | No disponible (pesos en safetensors; no se documentan variantes cuantizadas) |
| Idiomas soportados | be, en, ru, uk, pl, de, fr, es, it, pt, tr (11 idiomas) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (`model.safetensors`) mas dos checkpoints PyTorch (`stress_model.pt`, `pause_model.pt`) |

## Arquitectura y entrenamiento

El sistema es una cascada de tres etapas independientes. La primera, `MiniStressNet`, es una CNN a nivel de caracter (~32K parametros) que predice el acento lexico en palabras bielorrusas, resolviendo uno de los principales problemas de pronunciacion de ese idioma. La segunda, `ZubrPauseNet`, es una red de prosodia (~45K parametros) con dos capas `Conv1d` (`kernel_size = 5`, `hidden_dim = 64`, activacion GELU), pooling dual que combina self-attention global con el estado oculto del ultimo token (que captura la puntuacion terminal) y una cabeza de regresion `128 -> 32 -> 1` con activacion sigmoide escalada al rango 0,05-0,85 s. La tercera etapa es el modelo acustico: un generador de voz de 0,6B parametros afinado a partir de `k2-fsa/OmniVoice`.

En inferencia, `ZubrCascadeTTS` segmenta el texto en marcas de puntuacion y conectores discursivos propios de cada idioma (por ejemplo «а як», «але», «however», «mais», «aber»), predice la duracion de pausa de cada segmento con `ZubrPauseNet`, sintetiza cada fragmento con el modelo acustico usando una referencia de hablante fija (`ref_audio`) para mantener el timbre consistente, recorta el silencio final e inserta la pausa neural predicha.

Los detalles de entrenamiento del modelo acustico (numero de tokens, composicion del dataset, uso de RLHF o DPO) no estan disponibles en la informacion proporcionada. La model card si documenta el procedimiento para reentrenar `ZubrPauseNet` con datos propios: pares `(frase, duracion de pausa)` extraidos por alineamiento audio-texto, funcion de perdida `SmoothL1Loss`, optimizador Adam con `lr = 0.002-0.003`, `batch_size = 32` y entre 20 y 40 epocas.

## Capacidades

- Sintesis de voz (text-to-speech) en 11 idiomas: bielorruso, ingles, ruso, ucraniano, polaco, aleman, frances, espanol, italiano, portugues y turco.
- Prediccion automatica de acento lexico en bielorruso mediante `MiniStressNet`.
- Prediccion neural de duraciones de pausa y respiracion entre 0,05 s y 0,85 s, adaptada al ritmo de cada idioma.
- Control de estilo de voz mediante instrucciones en lenguaje natural: genero (`male`, `female`), tono (`low pitch`, `very low pitch`, `moderate pitch`) y edad (`elderly`, `young adult`, `teenager`).
- Clonacion de voz e imitacion de entonacion zero-shot a partir de una muestra de audio limpia de 3 a 10 segundos, con `ref_audio` y `ref_text`.
- Consistencia de timbre entre segmentos de una misma locucion gracias a la referencia de hablante bloqueada.
- Segmentacion sintactica automatica por puntuacion y conectores discursivos especificos de cada idioma.
- Reentrenamiento del predictor de pausas para adaptar el ritmo a un narrador concreto.
- No se documentan capacidades de tool calling, agentes, vision ni audio de entrada distinto de la referencia de voz.

## Casos de uso

- Audiolibros y narracion en bielorruso: el modelo resuelve el acento lexico con `MiniStressNet` y genera pausas naturales por frase con `ZubrPauseNet`, lo que produce una lectura menos mecanica que un TTS con retardos fijos por puntuacion.
- Locucion multilingue con una sola voz: al mantener una referencia de hablante fija entre segmentos, se puede generar un mismo guion en los 11 idiomas con timbre consistente, util para doblaje y contenido corporativo internacional.
- Clonacion de voz para preservacion de patrimonio oral: a partir de una grabacion de 3 a 10 segundos de un hablante se puede sintetizar texto nuevo con su timbre y ritmo, aplicable a archivos de lengua bielorrusa.
- Asistentes de voz y atencion al cliente: la cascada permite controlar el estilo (por ejemplo, voz femenina joven o narrador mayor) mediante instrucciones textuales, sin reentrenar el modelo.
- Accesibilidad y lectura de contenido: conversion de articulos, documentacion o avisos a audio en cualquiera de los 11 idiomas soportados, con pausas ajustadas al ritmo del idioma.
- Produccion de contenido y publicidad: ajuste del ritmo de habla reentrenando `ZubrPauseNet` con pares `(frase, pausa)` extraidos de un narrador de referencia, por ejemplo para lectura rapida de noticias o recitado pausado de poesia.
- Prototipado de interfaces de voz: el modelo se distribuye con un script de inferencia (`inference_prosody.py`) descargable desde el Hub y dependencias estandar (`omnivoice`, `soundfile`, `librosa`, `torch`), lo que permite integrarlo en un pipeline Python en pocas lineas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita. El modelo acustico tiene 612.577.288 parametros; en precision completa (fp32) los pesos ocupan aproximadamente 2,45 GB, y el repositorio completo ocupa 7,4 GB. Las redes auxiliares (`MiniStressNet` y `ZubrPauseNet`) suman ~77K parametros y se ejecutan en CPU en menos de 1 ms segun la model card.
- GPU recomendadas: no disponibles en la informacion proporcionada. Por tamano de pesos, el modelo es compatible con GPU de consumo con al menos 8 GB de VRAM en fp32, aunque no se confirma en la documentacion.
- Cabe en GPU de consumo: previsiblemente si, dado el tamano de 0,6B parametros, pero no se documenta de forma explicita.
- Opciones de despliegue: la model card solo documenta inferencia en Python mediante `omnivoice`, `torch`, `soundfile`, `librosa` y `huggingface_hub`, cargando el script `inference_prosody.py` con `importlib`. No se mencionan vLLM, llama.cpp, Ollama ni TGI (son herramientas orientadas a modelos de lenguaje, no a TTS).
- Latencia y throughput: no disponibles. Solo se indica que `ZubrPauseNet` se ejecuta en menos de 1 ms en CPU.
- Frecuencia de muestreo de salida en los ejemplos: 24.000 Hz.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye datos de rendimiento ni comparativas con otros sistemas TTS, por lo que no es posible establecer una comparacion cuantitativa con alternativas de la misma categoria.

## Limitaciones y advertencias

- No se han publicado resultados de benchmarks, por lo que no hay evidencia cuantitativa de calidad (MOS, inteligibilidad, similitud de hablante) frente a otros TTS.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; no hay validacion externa de la comunidad.
- El acento lexico automatico (`MiniStressNet`) esta documentado especificamente para bielorruso; para el resto de idiomas no se describe un mecanismo equivalente.
- `ZubrPauseNet` esta entrenado para un rango de pausas de 0,05 s a 0,85 s; pausas fuera de ese rango no estan cubiertas por el diseno.
- La clonacion de voz zero-shot plantea riesgos de uso indebido (suplantacion, deepfakes de audio); la licencia Apache 2.0 no impone restricciones de uso etico, por lo que la responsabilidad recae en el desplegador.
- La licencia Apache 2.0 permite uso comercial, modificacion y redistribucion con atribucion y sin garantia; conviene revisar las obligaciones de aviso de cambios.
- Los detalles de entrenamiento del modelo acustico (datos, tokens, alineamiento, posible RLHF/DPO) no estan disponibles, lo que dificulta evaluar sesgos o cobertura de dominios.
- El ejemplo de uso de la model card apunta al repositorio `Zubr-AI/zubr-tts-2-multilingual`, mientras que el identificador del Hub es `alekringtonnn-ai/zubr-tts-2-multilingual`; es necesario verificar cual es la ruta correcta antes de integrarlo.
- No se documentan cuantizaciones ni formatos optimizados para despliegue en produccion, solo pesos safetensors y checkpoints PyTorch.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/alekringtonnn-ai/zubr-tts-2-multilingual
- Modelo base: https://huggingface.co/k2-fsa/OmniVoice
- Repositorio citado en la model card (a verificar): https://huggingface.co/Zubr-AI/zubr-tts-2-multilingual
- Script de inferencia citado: `inference_prosody.py` (descargable via `hf_hub_download` desde el repositorio del modelo)
- No se han encontrado en la informacion proporcionada papers, blogs, repositorios de codigo ni demos adicionales.
