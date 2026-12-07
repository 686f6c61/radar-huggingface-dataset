# adimyth/indic-smart-turn

## Resumen

Indic Smart Turn es un clasificador de audio especializado en la deteccion de fin de turno (end-of-turn detection) para agentes de voz. Desarrollado por el autor independiente adimyth, resuelve un problema concreto en la construccion de asistentes conversacionales: decidir en cada pausa del hablante si el usuario ha terminado de hablar o si simplemente esta haciendo una pausa. Esta decision, tomada unicamente a partir del audio, es critica para que un agente de voz responda con naturalidad y sin interrumpir al usuario.

El modelo se construye a partir de los pesos de openai/whisper-base siguiendo la receta de Pipecat Smart Turn v3, y se entrena mayoritariamente con conversaciones telefonicas reales en hindi, marathi, bengali, tamil, telugu, kannada, malayalam, gujarati, punjabi, odia y assames, ademas de ingles. Se distribuye en formato ONNX en cuatro variantes (base/tiny, int8/fp32) y esta disenado para ejecutarse en un solo nucleo de CPU en menos de 50 ms, lo que lo hace viable en despliegues de produccion con requisitos de latencia estrictos.

Su relevancia actual radica en que cubre un hueco practico: la mayoria de los modelos de deteccion de turno estan optimizados para ingles, mientras que este ofrece cobertura para once lenguas indias con datos de habla real, integrandose directamente en el ecosistema Pipecat mediante `LocalSmartTurnAnalyzerV3`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder derivado de Whisper (base y tiny), exportado a ONNX |
| Parametros totales | no disponible (derivado de openai/whisper-base y openai/whisper-tiny) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | ventana de audio de 8 segundos (80 x 800 log-mel a 16 kHz) |
| Tipos de cuantizacion | int8 y fp32 (ficheros ONNX separados) |
| Idiomas soportados | en, hi, mr, bn, ta, te, kn, ml, gu, pa, or, as |
| Licencia | BSD 2-Clause |
| Formato de pesos | ONNX (cuatro ficheros: base-int8, base-fp32, tiny-int8, tiny-fp32) |

## Arquitectura y entrenamiento

El modelo reutiliza el encoder de Whisper como extractor de caracteristicas acusticas y anade una cabeza de clasificacion que devuelve la probabilidad de que el turno haya concluido. La entrada es un log-mel de 80 bins por 800 frames correspondiente a los ultimos 8 segundos de audio mono a 16 kHz, con relleno por delante si el audio es mas corto. La salida es un unico escalar en el rango [0, 1]; el umbral recomendado es 0,5. Se ofrece en dos tamanos de encoder (base y tiny) y dos precisiones (int8 para CPU y fp32 para Apple Silicon y GPU).

El entrenamiento sigue la receta de Pipecat Smart Turn v3 y combina el dataset propio adimyth/indic-smart-turn-data con ai4bharat/IndicVoices (conversaciones telefonicas reales en lenguas indias), santhosh-005/tamil-eot (fronteras de turno en tamil) y pipecat-ai/smart-turn-data-v3.2-train. No se detalla en la informacion disponible el numero exacto de horas de audio ni si se aplicaron tecnicas de RLHF o ajuste fino supervisado mas alla del entrenamiento supervisado de clasificacion. La innovacion principal es la adaptacion multilingue del paradigma Smart Turn a lenguas indias con datos telefonicos reales y la exportacion a ONNX optimizada para un solo nucleo.

## Capacidades

- Clasificacion binaria de fin de turno a partir de audio: devuelve la probabilidad de que el hablante haya terminado.
- Deteccion de pausas y turnos en conversaciones telefonicas y de voz en tiempo real.
- Cobertura multilingue: ingles y once lenguas indias (hindi, marathi, bengali, tamil, telugu, kannada, malayalam, gujarati, punjabi, odia, assames).
- Inferencia en un solo nucleo de CPU en menos de 50 ms por clip (segun la model card).
- Integracion directa con Pipecat mediante `LocalSmartTurnAnalyzerV3`.
- Entrada estandarizada (log-mel 80 x 800) compatible con el contrato de Smart Turn v3.
- No realiza transcripcion, generacion de texto ni razonamiento: es exclusivamente un clasificador de audio.

## Casos de uso

- Agentes de voz en atencion al cliente: el modelo decide en cada pausa si el usuario ha terminado de hablar, evitando que el agente responda antes de tiempo o espere en exceso. Es adecuado por su latencia inferior a 50 ms en CPU y su cobertura de lenguas indias.
- Telefonia conversacional multilingue en India: integrado en Pipecat, permite construir asistentes telefonicos que gestionan hindi, tamil, bengali y otras lenguas con un unico modelo y sin infraestructura GPU.
- Sistemas de dictado y transcripcion por turnos: segmenta el audio en intervenciones para alimentar un ASR posterior, reduciendo cortes erroneos en el reconocimiento.
- Moderacion y analisis de llamadas: detecta los limites de turno para trocear conversaciones grabadas y analizar la dinamica de la interaccion.
- Asistentes de accesibilidad: gestiona la toma de turno en aplicaciones de voz para usuarios con ritmos de habla pausados, donde los detectores basados en silencio fallan.
- Despliegue en dispositivos de borde: la variante tiny-int8 cabe en entornos con CPU limitada y sin GPU, como pasarelas telefonicas o equipos embebidos.
- Pipelines de agentes conversacionales con interrupcion (barge-in): permite decidir con fiabilidad cuando el usuario ha cedido el turno antes de sintetizar la respuesta.

## Benchmarks y rendimiento

La model card presenta resultados de exactitud al umbral 0,5 sobre clips de test disjuntos por hablante, con ROC-AUC al final de cada fila. Los graficos comparan cada variante con el fichero de Smart Turn v3.2 de la misma precision. Los unicos valores numericos explicitos en el texto son:

| Evaluacion | Resultado |
|---|---|
| Base fp32 en test TamilEOT validado por humanos | 85,9 % de exactitud (referencia del paper con whisper-base: 86,1 %) |
| Tiny int8 vs Smart Turn v3.2 int8 | resultados en grafico, no disponibles como cifra |
| Base int8 vs Smart Turn v3.2 int8 | resultados en grafico, no disponibles como cifra |
| Tiny fp32 vs Smart Turn v3.2 fp32 | resultados en grafico, no disponibles como cifra |

No se han publicado en la informacion disponible cifras numericas detalladas de MMLU, HumanEval, GSM8K ni otros benchmarks de texto, ya que el modelo no realiza tareas de lenguaje. Los resultados int8 varian ligeramente segun la arquitectura de CPU, mientras que los fp32 no.

## Requisitos de hardware

- VRAM estimada: no aplica para las variantes int8 (CPU); las variantes fp32 pueden ejecutarse en GPU, aunque no se especifica VRAM concreta.
- GPU recomendadas: no disponible; la model card solo menciona que las variantes fp32 estan pensadas para Apple Silicon y GPU.
- CPU: un solo nucleo es suficiente para batch 1 (configuracion `intra_op_num_threads = 1`).
- Cabe en consumer GPU: si, las variantes fp32 pueden ejecutarse en GPU de consumo, aunque el diseno apunta a CPU.
- Opciones de despliegue: ONNX Runtime (CPUExecutionProvider), integracion en Pipecat mediante `LocalSmartTurnAnalyzerV3`; no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia: menos de 50 ms por clip en un nucleo de CPU (segun la model card).
- Tamano del repositorio: 0,1 GB, lo que refleja el reducido tamano de los cuatro ficheros ONNX.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| Indic Smart Turn (este modelo) | base/tiny derivados de Whisper | ventana de audio de 8 s | en + 11 lenguas indias | BSD 2-Clause | ONNX (int8/fp32) |
| Pipecat Smart Turn v3.2 | whisper-tiny (int8 y fp32) | ventana de audio de 8 s | principalmente ingles | misma familia (BSD 2-Clause segun la model card) | ONNX |
| Whisper-base (openai) | ~74 M (encoder+decoder) | 30 s de audio | multilingue amplio | MIT (no confirmado en la informacion) | safetensors, ONNX |

La comparativa directa con Smart Turn v3.2 es la mas relevante: comparten arquitectura, contrato de entrada y receta de entrenamiento, pero Indic Smart Turn anade cobertura de lenguas indias con datos telefonicos reales. No se dispone de datos de otros detectores de turno especializados en lenguas indias en la informacion proporcionada.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto, no transcribe y no razona; solo clasifica fin de turno.
- La ventana de entrada esta fijada en 8 segundos; audios mas largos se truncan conservando el final y audios mas cortos se rellenan con ceros por delante.
- Los resultados int8 dependen de la arquitectura de CPU, por lo que el rendimiento puede variar entre maquinas.
- El umbral de decision es 0,5 por defecto; en produccion puede requerir calibracion segun el dominio y el idioma.
- Cobertura limitada a ingles y once lenguas indias; otras lenguas no estan soportadas.
- Riesgo de falsos positivos o negativos en habla con ruido, acentos no representados o pausas atipicas; no se documentan estudios de sesgo.
- La licencia BSD 2-Clause permite uso comercial, pero los datos de entrenamiento derivados de IndicVoices estan bajo CC BY 4.0 y requieren atribucion a AI4Bharat.
- El dataset adimyth/indic-smart-turn-data es CC BY 4.0; su reutilizacion exige credito.
- No se han publicado en la informacion disponible estudios de robustez ante ruido de fondo ni evaluaciones por lengua individuales.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/adimyth/indic-smart-turn
- Dataset propio: https://huggingface.co/datasets/adimyth/indic-smart-turn-data
- Repositorio de codigo: https://github.com/adimyth/indic-smart-turn
- Post de lanzamiento: https://adimyth.in/essays/building-indic-smart-turn
- Pipecat Smart Turn (receta base): https://github.com/pipecat-ai/smart-turn
- Dataset IndicVoices (AI4Bharat): https://huggingface.co/datasets/ai4bharat/IndicVoices
- Dataset TamilEOT: https://huggingface.co/datasets/santhosh-005/tamil-eot
- Modelo base: https://huggingface.co/openai/whisper-base
- Video de demostracion: https://huggingface.co/adimyth/indic-smart-turn/resolve/main/pause-test.mp4
