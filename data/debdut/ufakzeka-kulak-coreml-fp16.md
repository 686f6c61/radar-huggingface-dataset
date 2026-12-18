# debdut/ufakzeka-kulak-coreml-fp16

## Resumen

`ufakzeka-kulak-coreml-fp16` es una conversión a CoreML del modelo de reconocimiento automático de voz (ASR) `ufakai/ufakzeka-kulak`, empaquetada para ejecutarse sobre la Apple Neural Engine (ANE) en precisión FP16. El autor del repositorio es el usuario de Hugging Face `debdut`, mientras que el modelo original procede de `ufakai`. Está orientado exclusivamente al idioma turco (`tr`).

La arquitectura subyacente es FastConformer-TDT (Transducer), un modelo de reconocimiento de voz end-to-end que combina un encoder FastConformer con un decoder y un joint network de tipo Transducer. La conversión a CoreML permite desplegar el modelo en dispositivos Apple (macOS, iOS) aprovechando la aceleración por hardware de la Neural Engine, con un tamaño en disco de 66,5 MB y un rendimiento medido de 159,7 RTFx.

El repositorio tiene un tamaño aproximado de 0,1 GB y no cuenta con descargas ni likes en el momento de redactar esta ficha. La información disponible es limitada: no se especifican la licencia, los parámetros totales ni detalles del entrenamiento más allá de lo que indica la model card.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | FastConformer-TDT (Transducer) compilado para CoreML ANE |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | FP16 (encoder CoreML ANE + LSTM/Joint en FP16) |
| Idiomas soportados | Turco (`tr`) |
| Licencia | no disponible |
| Formato de pesos | CoreML (`encoder.mlmodelc`) + `decoder_joint.safetensors` |

## Arquitectura y entrenamiento

El modelo se basa en FastConformer-TDT, una variante del architecture Conformer optimizada para reconocimiento de voz con decodificación Transducer (TDT, Token-and-Duration Transducer). El encoder FastConformer procesa las características acústicas y el decoder-joint genera las hipótesis de texto junto con las duraciones de los tokens. En esta conversión, el encoder se compila a formato CoreML (`encoder.mlmodelc`) para ejecutarse en la Apple Neural Engine, mientras que el decoder y el joint se distribuyen en FP16 como `decoder_joint.safetensors`.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron técnicas de RLHF o DPO. Tampoco se detallan innovaciones técnicas adicionales más allá de la compilación para ANE y el uso de FP16. La model card cita la decodificación TDT como característica principal del modelo upstream.

## Capacidades

- Reconocimiento automático de voz (ASR) end-to-end en turco.
- Decodificación Transducer con predicción conjunta de tokens y duraciones (TDT).
- Ejecución acelerada en Apple Neural Engine mediante CoreML.
- Inferencia en FP16 para reducir el uso de memoria y el tamaño en disco.
- No se documentan capacidades de generación de texto, razonamiento, código, matemáticas, visión, tool calling ni agentes.
- Capacidad multilingüe limitada al turco (`tr`), según la model card.

## Casos de uso

- Transcripción de audio en aplicaciones iOS/macOS: el modelo puede integrarse en apps nativas de Apple usando CoreML para transcribir voz en turco con aceleración por ANE, lo que reduce el consumo energético y la latencia en dispositivos.
- Subtitulado y actas de reuniones en turco: gracias a su naturaleza de ASR end-to-end y su reducido tamaño (66,5 MB), es adecuado para procesar grabaciones de audio localmente sin depender de servicios en la nube.
- Asistentes de voz offline en turco: al ejecutarse en ANE, permite construir asistentes que funcionan sin conexión en dispositivos Apple, con una huella de memoria baja.
- Dictado por voz en editores de texto: el modelo puede alimentar funcionalidades de dictado en aplicaciones de productividad para usuarios turcohablantes.
- Análisis de llamadas y atención al cliente: se puede emplear para transcribir grabaciones de call centers en turco y alimentar pipelines de análisis de sentimiento o búsqueda.
- Accesibilidad: generación de subtítulos en tiempo real para contenido en turco en dispositivos Apple, aprovechando el rendimiento de 159,7 RTFx.
- Procesamiento por lotes de audio en macOS: integración en scripts o servicios locales que transcriban ficheros de audio en turco con un modelo ligero.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Tamano en disco | 66,5 MB |
| Memoria pico | no disponible |
| Tiempo de carga | 9,41 s |
| RTFx | 159,7 |
| WER global | 10,95 % |
| CER global | 2,64 % |
| WER/CER por idioma (`tr`) | 10,95 % WER / 2,64 % CER |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K, etc.) en la información disponible, ya que el modelo es específico de ASR.

## Requisitos de hardware

- VRAM/RAM estimada: no disponible de forma explícita; el repositorio ocupa 0,1 GB y el modelo en disco 66,5 MB, por lo que la huella de memoria es reducida.
- GPU recomendadas: no aplica GPU convencional; el modelo está compilado para Apple Neural Engine (ANE) en chips Apple Silicon (M-series) y dispositivos iOS compatibles.
- Cabe en hardware consumer Apple: sí, en equipos con Apple Silicon y en dispositivos iOS con Neural Engine.
- Opciones de despliegue: CoreML mediante `coremltools.models.CompiledMLModel` con `compute_units=ct.ComputeUnit.ALL`, cargando `encoder.mlmodelc` y `decoder_joint.safetensors`. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, al no ser un modelo de lenguaje.
- Latencia y throughput: RTFx de 159,7 y tiempo de carga de 9,41 s según la model card. No se detallan latencias por token ni throughput en tiempo real.

## Comparativa con modelos similares

No se dispone de datos suficientes para establecer una comparativa con alternativas concretas. El modelo pertenece a la categoría de ASR en turco basado en FastConformer-TDT, pero la información proporcionada no incluye parámetros, contexto ni resultados de modelos comparables. Se indica "no disponible".

## Limitaciones y advertencias

- Licencia no especificada: no se puede confirmar si el uso comercial está permitido; es necesario consultar el repositorio upstream `ufakai/ufakzeka-kulak`.
- Soporte limitado a un único idioma (turco); no se garantiza un rendimiento adecuado en otros idiomas.
- WER del 10,95 % en turco: puede ser insuficiente para aplicaciones que requieran alta precisión sin post-procesado.
- Riesgo de alucinación y errores de transcripción en audio con ruido, acentos marcados o vocabulario técnico.
- Dependencia de hardware Apple: el formato CoreML ANE no es portable a GPUs NVIDIA/AMD ni a servidores Linux estándar.
- Información incompleta: no se documentan parámetros totales, contexto, datos de entrenamiento ni memoria pico.
- El repositorio no presenta descargas ni likes, lo que puede indicar un modelo poco validado por la comunidad.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/debdut/ufakzeka-kulak-coreml-fp16
- Modelo upstream: `ufakai/ufakzeka-kulak` (referenciado en la model card; no se proporciona URL directa en la información disponible)
- No se han encontrado papers, blogs, repositorios adicionales ni demos en la información disponible.
