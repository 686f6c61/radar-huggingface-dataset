# cagataydev/rumble-2-flash-mlx-4bit

## Resumen

Rumble 2 Flash es un modelo de reconocimiento automático del habla (ASR) desarrollado por Reson8, distribuido originalmente bajo licencia Apache 2.0. Esta ficha concreta corresponde a una conversión comunitaria realizada por el usuario cagataydev, que transforma los pesos originales al formato MLX de Apple y los cuantiza a 4 bits, reduciendo el tamaño del repositorio a aproximadamente 554 MB. El modelo se etiqueta internamente como `qwen3_asr`, lo que indica que la arquitectura subyacente deriva de la familia Qwen3 ASR, adaptada para transcripción multilingüe.

El modelo resuelve el problema de la transcripción de voz a texto en entornos Apple, aprovechando el framework MLX para ejecutar inferencia sobre silicio de Apple (chips M-series y A-series). Su relevancia actual radica en que permite desplegar ASR local en dispositivos iOS y macOS sin depender de servicios en la nube, con soporte para 45 idiomas y un tamaño lo suficientemente reducido como para caber en memoria de dispositivos móviles.

La cuantización a 4 bits introduce una penalización medible en precisión para turco (del 7,0% al 9,8% de tasa de error por palabra) mientras que en inglés se mantiene estable (del 4,1% al 4,0%), según las mediciones del autor. Es, por tanto, una opción orientada a eficiencia y despliegue en dispositivo más que a máxima precisión.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3 ASR (transformer encoder-decoder para speech-to-text), segun tag `qwen3_asr` |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4 bits (esta version); existe version 8 bits del mismo autor |
| Idiomas soportados | 45 idiomas: af, ar, bn, bs, ca, ceb, cs, da, de, el, en, es, eu, fa, fi, fil, fr, hi, hr, hu, id, is, it, ja, ko, lt, lv, mk, ms, mt, nb, nl, pl, pt, ro, ru, sq, sr, sv, th, tr, uk, vi, yue, zh |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX), cuantizado a 4 bits; tamano del repo 0,6 GB |
| Libreria | mlx (mlx-audio) |
| Pipeline | automatic-speech-recognition |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna mas alla de la etiqueta `qwen3_asr`, que vincula el modelo base Reson8/Rumble-2-Flash con la familia Qwen3 ASR de Alibaba. Se trata, por tanto, de un modelo de reconocimiento de voz basado en transformer, disenado para mapear audio a texto. No se especifican en la informacion proporcionada el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF o DPO.

La innovacion tecnica destacable de esta version concreta es la conversion a MLX y la cuantizacion a 4 bits, que reduce el peso a 554 MB y habilita inferencia local en dispositivos Apple. El modelo fue entrenado con un `system_prompt` especifico (`<digits><nofiller><verbatim>`) que controla el estilo de transcripcion: numeros como digitos, sin muletillas y conservando palabras repetidas. Este prompt debe pasarse en inferencia para replicar las condiciones de entrenamiento.

## Capacidades

- Transcripcion de voz a texto (speech-to-text) en 45 idiomas, incluyendo espanol, ingles, turco, arabe, chino, hindi y la mayoria de lenguas europeas.
- Deteccion automatica del idioma de entrada (la evaluacion del autor indica que el idioma fue "detectado por el modelo").
- Control del formato de salida mediante `system_prompt`: numeros como digitos (`<digits>`), eliminacion de muletillas (`<nofiller>`) y transcripcion literal con repeticiones (`<verbatim>`).
- Inferencia local en dispositivos Apple mediante MLX (chips M-series y A-series).
- Integracion con `mlx-audio` (Python) y `mlx-audio-swift` (Swift/iOS).
- No se documentan capacidades de tool calling, agentes, vision ni audio mas alla de ASR.

## Casos de uso

- Transcripcion de reuniones en local: el modelo puede procesar audio de reuniones en macOS sin enviar datos a la nube, gracias a su ejecucion sobre MLX y su tamano reducido (554 MB), lo que preserva la privacidad de conversaciones sensibles.
- Subtitulado automatico en aplicaciones iOS: integrable mediante `mlx-audio-swift`, permite generar subtitulos en tiempo real o diferido en 45 idiomas dentro de una app movil, sin coste de API.
- Dictado por voz en aplicaciones de productividad: con el prompt `<digits><nofiller><verbatim>`, el modelo produce transcripciones limpias con numeros en cifra, adecuadas para notas, correos o documentos.
- Archivado y busqueda de contenido audiovisual: transcripcion masiva de podcasts o grabaciones para indexacion y busqueda textual, aprovechando el soporte multilingue para contenido en varios idiomas.
- Accesibilidad: generacion de subtitulos para personas con discapacidad auditiva en dispositivos Apple, con inferencia en el propio dispositivo y sin dependencia de conectividad.
- Prototipado rapido de pipelines ASR: al ser una version cuantizada y ligera, sirve para validar flujos de speech-to-text en entornos de desarrollo con hardware Apple antes de escalar a modelos mayores.
- Transcripcion de audio en turco e ingles con precision medida: el autor reporta tasas de error por palabra del 9,8% (turco) y 4,0% (ingles) en FLEURS, lo que lo hace util para estos dos idiomas en concreto.

## Benchmarks y rendimiento

El autor publica una evaluacion de precision medida con mlx-audio 0.6.10 sobre los primeros 100 clips de cada conjunto de test FLEURS (frases leidas, audio limpio), con idioma detectado por el modelo, ignorando mayusculas y puntuacion. La metrica es la proporcion de palabras erroneas (menor es mejor):

| Version | Turco | Ingles |
|---|---|---|
| Original sin cuantizar | 7,0% | 4,1% |
| 8 bits | 7,2% | 4,2% |
| 4 bits (esta version) | 9,8% | 4,0% |

El propio autor advierte que, con solo 100 clips, las diferencias de aproximadamente un punto pueden deberse al azar. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible, ya que no aplican a un modelo ASR.

## Requisitos de hardware

- VRAM/memoria estimada: el repositorio pesa 0,6 GB y el autor indica 554 MB para los pesos de 4 bits; la memoria de trabajo en inferencia sera algo superior, pero no se dispone de cifra exacta.
- Hardware recomendado: chips Apple M-series (M1 en adelante) y A-series compatibles con MLX; el modelo esta pensado para ejecucion en dispositivo.
- Cabe en GPU de consumo: si, en el sentido de que esta disenado para Apple Silicon; no se documenta soporte para GPU NVIDIA.
- Opciones de despliegue: `mlx-audio` (Python) y `mlx-audio-swift` (Swift/iOS). No se indica soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la informacion proporcionada.
- Nota de integracion: en Swift, `mlx-audio-swift` puede requerir un ajuste, ya que este modelo numera `<|im_end|>` y `<|endoftext|>` de forma distinta a Qwen3 ASR; deben leerse del tokenizer o el texto no se detiene.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| Rumble 2 Flash 4-bit MLX (esta version) | no disponible | no disponible | 45 | Apache 2.0 | safetensors MLX 4-bit |
| Rumble 2 Flash 8-bit MLX | no disponible | no disponible | 45 | Apache 2.0 | safetensors MLX 8-bit |
| Reson8/Rumble-2-Flash (original) | no disponible | no disponible | 45 | Apache 2.0 | no disponible |

No se dispone de datos de benchmarks comparativos con otros modelos ASR (como Whisper) en la informacion proporcionada, por lo que no es posible establecer una comparacion de rendimiento fiable.

## Limitaciones y advertencias

- La cuantizacion a 4 bits degrada la precision en turco (9,8% frente a 7,0% del original); en ingles el efecto es despreciable segun la medicion del autor.
- La evaluacion se realizo sobre solo 100 clips de FLEURS con audio limpio y frases leidas; el rendimiento en audio real (ruido, acentos, habla espontanea) no esta medido.
- No se documentan sesgos especificos, pero como modelo ASR multilingue puede presentar diferencias de precision entre idiomas no evaluados.
- Riesgo de alucinacion en transcripcion: no se documenta, pero es un riesgo inherente a modelos generativos de ASR.
- Requiere pasar el `system_prompt` de entrenamiento (`<digits><nofiller><verbatim>`) para replicar el comportamiento esperado.
- La integracion en Swift puede fallar si no se leen correctamente los tokens especiales del tokenizer.
- Licencia Apache 2.0 permite uso comercial, pero se recomienda verificar los terminos del modelo base Reson8/Rumble-2-Flash.
- El modelo esta limitado a Apple Silicon (MLX); no es desplegable en GPU NVIDIA con las herramientas documentadas.

## Enlaces

- Hugging Face (esta version): https://huggingface.co/cagataydev/rumble-2-flash-mlx-4bit
- Version 8 bits: https://huggingface.co/cagataydev/rumble-2-flash-mlx-8bit
- Modelo base: https://huggingface.co/Reson8/Rumble-2-Flash
- mlx-audio-swift: https://github.com/Blaizzy/mlx-audio-swift
