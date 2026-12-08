# GetmanY1/wav2vec2-base-18l-fi-471k-finetuned

## Resumen

wav2vec2-base-18l-fi-471k-finetuned es un modelo de reconocimiento automatico del habla (ASR) para finlandes, desarrollado por Yaroslav Getman y colaboradores del grupo de investigacion en tecnologia del habla de la Universidad Aalto (autores del paper "From 2.1M Hours of Raw Broadcast Audio to Finnish Speech SSL"). Se trata de un wav2vec 2.0 Base con encoder Transformer de 18 capas, preentrenado de forma auto-supervisada sobre 471.000 horas de audio en finlandes y posteriormente ajustado con CTC para transcripcion.

El modelo resuelve el problema de la transcripcion de voz en finlandes, un idioma con recursos limitados en comparacion con el ingles, aprovechando audio de archivo broadcast de gran escala (radio y television publicas finlandesas, corpus parlamentario, VoxPopuli y Lahjoita puhetta). Con 95 millones de parametros, es un modelo compacto pensado para despliegue eficiente y para servir como linea base arquitectonica en investigacion de modelos fundacionales de voz monolingues.

Su relevancia actual radica en que forma parte de una comparativa sistematica de arquitecturas (Transformer, Conformer y E-Branchformer) a escala de 471.000 horas, demostrando que un Transformer de 18 capas mejora a la linea base de 12 capas en todos los conjuntos de evaluacion manteniendo practicamente el mismo numero de parametros. La licencia Apache 2.0 facilita su uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | wav2vec 2.0 (encoder Transformer, 18 capas, dim. 768, FFN 1536) con CNN feature encoder |
| Parametros totales | 94.430.114 (95,1 M segun la model card) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (audio de entrada a 16 kHz; sin limite explicito documentado) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; cuantizacion no documentada por el autor) |
| Idiomas soportados | finlandes (fi) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (transformers) y checkpoint fairseq original (`fairseq/checkpoint.pt` con `fairseq/dict.ltr.txt`) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura wav2vec 2.0: un encoder convolucional que transforma la forma de onda de 16 kHz en representaciones latentes, seguido de un encoder Transformer de 18 capas con dimension de modelo 768 y dimension feed-forward 1536. El preentrenamiento es auto-supervisado (objetivo wav2vec 2.0 con enmascaramiento y cuantizacion contrastiva) sobre 471.000 horas de audio finlandes: el archivo de radio y television de la Agencia Finlandesa de Arte y Cultura (KUVI, antes KAVI), junto con los conjuntos de entrenamiento de Finnish VoxPopuli, el corpus del Parlamento finlandes y Lahjoita puhetta. Las 2,1 millones de horas de audio broadcast bruto pasaron por deteccion de actividad de voz, deduplicacion basada en transcripciones y filtrado por confianza de ASR (τ = −0,10).

El preentrenamiento duro 125.000 actualizaciones con learning rate 6e-4 sobre 512 GPUs (unos 3 minutos de audio por GPU). El ajuste fino fue con CTC sobre 4.600 horas de habla transcrita (Parlamento finlandes y Lahjoita puhetta) durante 16.000 actualizaciones sobre 128 GPUs (unos 2,5 minutos de audio por GPU), con el encoder convolucional congelado. La entrada es audio mono a 16 kHz con `do_normalize=False`. El codigo y las configuraciones estan en el repositorio aalto-speech/large-scale-monolingual-speech-foundation-models.

## Capacidades

- Reconocimiento automatico del habla (transcripcion) en finlandes, con salida a nivel de caracter (CTC).
- Procesamiento de audio mono a 16 kHz; no requiere normalizacion de la senal (`do_normalize=False`).
- Modelo acustico puro: no genera texto libre ni razona; su unica funcion es mapear audio a secuencias de caracteres.
- No soporta tool calling, function calling ni razonamiento multi-paso.
- No dispone de modo thinking, vision ni audio generativo.
- Capacidad multilingue limitada al finlandes; no se documenta transferencia a otros idiomas.
- Compatible con la libreria transformers (`AutoModelForCTC`, `Wav2Vec2Processor`) y con fairseq mediante el checkpoint original.

## Casos de uso

- Transcripcion de archivos audiovisuales broadcast: el modelo esta entrenado sobre el archivo de radio y television finlandes (KUVI), por lo que es adecuado para digitalizar y transcribir material de archivo con dominios acusticos similares (entrevistas, programas, noticias).
- Subtitulado automatico de contenido en finlandes: al ser un modelo CTC compacto (95 M de parametros), puede ejecutarse en tiempo casi real en GPU de gama media para generar subtitulos de videos y retransmisiones.
- Transcripcion de sesiones parlamentarias: parte del ajuste fino uso el corpus del Parlamento finlandes, lo que lo hace apropiado para diarios de sesiones y actas con vocabulario politico y formal.
- Investigacion en modelos fundacionales de voz: sirve como linea base reproducible para comparar arquitecturas (Transformer vs. Conformer vs. E-Branchformer) a escala de cientos de miles de horas, con codigo y configuraciones publicos.
- Preprocesamiento de corpus para entrenamiento de modelos de lenguaje: transcripcion masiva de audio finlandes para generar datos textuales o pares audio-texto destinados a otros sistemas.
- Asistentes de voz y dictado en finlandes: integrable en aplicaciones de toma de notas o comandos de voz donde se requiera un modelo ligero y con licencia permisiva.
- Analisis de llamadas o atencion al cliente en finlandes: transcripcion por lotes de grabaciones para mineria de texto y control de calidad, con la advertencia de que el rendimiento dependera del dominio y la calidad del audio.

## Benchmarks y rendimiento

Resultados de WER (%) en test de los modelos Base ajustados, segun la Tabla III del paper. LP = Lahjoita puhetta, FP = Parlamento finlandes, CV = Common Voice 16.1, KAVI = habla broadcast real. Mejores resultados a esta escala en negrita.

| Modelo | Parametros | LP | FP'16 | FP'20 | CV | FLEURS | KAVI |
|---|---|---|---|---|---|---|---|
| Transformer, 12 capas (linea base previa, 158K horas) | 95,0 M | 22,27 | 10,92 | 8,42 | 10,61 | 13,27 | 27,45 |
| Transformer, 12 capas | 95,0 M | 22,28 | 10,72 | 8,70 | 9,74 | 13,02 | 24,85 |
| **Transformer, 18 capas (este modelo)** | 95,1 M | 21,33 | 10,64 | 8,66 | 8,99 | 12,71 | 23,91 |
| Conformer, 12 capas | 96,7 M | 18,89 | 10,08 | 8,07 | 6,46 | 11,20 | 23,71 |
| Conformer, 17 capas | 96,5 M | **18,50** | 9,83 | 7,94 | **5,69** | **10,56** | 22,71 |
| E-Branchformer, 12 capas | 98,4 M | 19,14 | 10,10 | **7,80** | 6,91 | 11,53 | 22,89 |
| E-Branchformer, 17 capas | 96,6 M | 18,80 | **9,54** | 7,85 | 6,19 | 11,09 | **22,44** |

## Requisitos de hardware

- VRAM estimada para inferencia: en fp32, los 95 M de parametros ocupan aproximadamente 0,4 GB; con overhead de activaciones y procesador de audio, se puede ejecutar con menos de 2 GB de VRAM.
- GPU recomendadas: cualquier GPU con al menos 2-4 GB de VRAM es suficiente; A100, H100 o RTX 4090 no son necesarias y quedarian infrautilizadas.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU consumer moderna (GTX 1650, RTX 3060, RTX 4090) e incluso en CPU para inferencia por lotes pequenos.
- Opciones de despliegue: transformers (`AutoModelForCTC`), fairseq (checkpoint original), y exportacion a otros runtimes como ONNX o TorchScript (no documentada por el autor). No se documenta soporte especifico para vLLM, llama.cpp, Ollama o TGI, que estan orientados a modelos de lenguaje.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada; al ser un modelo de 95 M de parametros, se espera inferencia muy rapida en GPU, pero no se aportan cifras medidas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto/entrada | WER (KAVI) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| wav2vec2-base-18l-fi-471k-finetuned (este) | 95,1 M | audio 16 kHz | 23,91 | Apache 2.0 | Hugging Face |
| Conformer, 17 capas (mismo paper) | 96,5 M | audio 16 kHz | 22,71 | no disponible en la informacion | mismo repositorio de codigo |
| E-Branchformer, 17 capas (mismo paper) | 96,6 M | audio 16 kHz | 22,44 | no disponible en la informacion | mismo repositorio de codigo |
| Transformer, 12 capas (linea base previa, 158K h) | 95,0 M | audio 16 kHz | 27,45 | no disponible en la informacion | no disponible |

Dentro de la misma familia y escala de parametros, las arquitecturas Conformer y E-Branchformer obtienen WER inferiores en la mayoria de conjuntos (especialmente en Common Voice y FLEURS), mientras que este Transformer de 18 capas mejora de forma consistente a la linea base Transformer de 12 capas. No se dispone de comparacion con modelos ASR finlandeses externos a este paper en la informacion proporcionada.

## Limitaciones y advertencias

- Solo soporta finlandes; el rendimiento en otros idiomas o en habla con acento no finlandes no esta documentado y previsiblemente sera deficiente.
- Es un modelo acustico CTC: no incluye modelo de lenguaje externo, por lo que la salida puede contener errores ortograficos o palabras inexistentes que un decoder con LM mitigaria.
- El WER en habla broadcast real (KAVI) es de 23,91 %, notablemente superior al de dominios leidos o parlamentarios; en audio ruidoso o espontaneo la calidad puede degradarse.
- Riesgo de alucinacion en el sentido de transcripciones erroneas: el CTC puede producir secuencias plausibles pero incorrectas, especialmente en segmentos con silencio, ruido o solapamiento de hablantes.
- No se documentan sesgos demograficos ni dialectales especificos, pero el entrenamiento sobre archivo broadcast y corpus parlamentario puede infrarepresentar determinados registros o variedades del finlandes.
- Licencia Apache 2.0: permite uso comercial y modificacion con atribucion; no obstante, el checkpoint fairseq y los datos de origen (KUVI, Lahjoita puhetta, VoxPopuli) pueden tener condiciones propias que conviene revisar antes de un uso comercial.
- Requiere audio mono a 16 kHz con `do_normalize=False`; un preprocesado incorrecto degrada el rendimiento.
- Modelo con solo 41 descargas y sin likes en el momento de la consulta: ecosistema de soporte y validacion externa muy limitados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/GetmanY1/wav2vec2-base-18l-fi-471k-finetuned
- Modelo base: https://huggingface.co/GetmanY1/wav2vec2-base-18l-fi-471k
- Paper: https://arxiv.org/abs/2610.13102
- Codigo y configuraciones: https://github.com/aalto-speech/large-scale-monolingual-speech-foundation-models
- Perfil del autor: https://huggingface.co/GetmanY1
- LinkedIn de Yaroslav Getman: https://www.linkedin.com/in/yaroslav-getman/
- Perfil de Tamas Grosz: https://huggingface.co/Grosy
- LinkedIn de Tamas Grosz: https://www.linkedin.com/in/tam%C3%A1s-gr%C3%B3sz-950a049a/
