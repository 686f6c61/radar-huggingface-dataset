# elsayedelmandoh/egyptian-dialect-asr-whisper-tiny

## Resumen

`elsayedelmandoh/egyptian-dialect-asr-whisper-tiny` es un fine-tuning de `openai/whisper-tiny` para reconocimiento automatico del habla (ASR) en arabe dialectal egipcio, entrenado sobre el corpus MGB-3 en su version espejo de Hugging Face. Lo publica Elsayed Elmandoh, ingeniero de NLP/LLM, como checkpoint de referencia del proyecto `egyptian-dialect-asr` alojado en GitHub, con el objetivo explicito de que los resultados del repositorio puedan verificarse en lugar de darse por buenos.

El modelo hereda la arquitectura Whisper encoder-decoder de tipo transformer con 37,76 M de parametros (37,8 M segun la model card) y se ha adaptado con 500 pasos de entrenamiento sobre 929 clips (6,42 horas) procedentes de 36 programas de emision. La motivacion es practica: `whisper-tiny` sin adaptar obtiene un WER del 88,45 % sobre este dominio de arabe egipcio, cifra que el fine-tuning reduce al 74,28 % en la misma muestra de evaluacion.

Su relevancia radica mas en la transparencia metodologica que en el rendimiento absoluto: es un experimento reproducible ejecutado en una sola CPU en unos 15 minutos, con codigo, datos, semilla y configuracion publicados. Sirve como linea base para evaluar adaptaciones dialectales de ASR y para documentar los limites de afinar un modelo tan pequeno con un corpus tan reducido.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Whisper encoder-decoder (transformer), `openai/whisper-tiny` |
| Parametros totales | 37.760.640 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | Ventana de audio de 30 segundos (estandar de Whisper; no se detalla en la model card) |
| Tipos de cuantizacion | No disponible (pesos en safetensors; el autor no documenta cuantizaciones) |
| Idiomas soportados | Arabe (`ar`), orientado al dialecto egipcio |
| Licencia | MIT para el checkpoint, el codigo de entrenamiento y la configuracion |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La base es `openai/whisper-tiny`, un transformer encoder-decoder para ASR con 37,8 M de parametros. Durante el fine-tuning se congelaron las capas 0 y 1 del encoder, las convoluciones de entrada y el embedding posicional; el resto de pesos se actualizo con AdamW, learning rate 1e-4, 50 pasos de warmup seguidos de decaimiento coseno y recorte de gradiente de 1,0. El entrenamiento consistio en 500 pasos, un clip por paso, muestreado con reemplazo, con semilla 7 y sobre una unica CPU sin GPU (unos 15 minutos).

El corpus empleado es `MightyStudent/Egyptian-ASR-MGB-3`, espejo del dataset MGB-3 de arabe egipcio: 929 clips de entrenamiento, 6,42 horas en total, procedentes de 36 programas. Se aplico aumento de datos con ruido de fondo de tipo rosa, un segundo hablante superpuesto, perturbacion de velocidad y ganancia aleatoria. La decodificacion en inferencia es greedy con `language="ar"` y `task="transcribe"`. No se documenta uso de RLHF ni de DPO, ni etapas de alineacion adicionales.

## Capacidades

- Transcripcion de voz a texto (ASR) en arabe con enfasis en dialecto egipcio y dominio de emision.
- Salida de texto plana mediante decodificacion greedy; soporta el resto de tareas de Whisper solo de forma implicita por herencia de la base, sin validacion reportada en la model card.
- Procesado de audio a 16 kHz monocanal mediante `WhisperProcessor`.
- Integracion directa con la libreria `transformers` (`WhisperForConditionalGeneration`).
- Reproducibilidad completa: preparacion de datos, entrenamiento, aumento y evaluacion publicados en el repositorio asociado.
- No dispone de tool calling, capacidades de agente, vision, audio mas alla de ASR ni modo de razonamiento explicito.

## Casos de uso

- Linea base reproducible para investigacion en ASR dialectal: el checkpoint y el repositorio permiten repetir el entrenamiento en CPU en unos 15 minutos, algo util para comparar tecnicas de adaptacion (congelado de capas, aumento de datos, decodificacion) con presupuesto minimo.
- Transcripcion de contenido de television egipcia con hardware modesto: el modelo procesa clips con la ventana de 30 segundos de Whisper y un footprint de 0,2 GB, por lo que puede ejecutarse en equipos sin GPU para prototipos.
- Generacion de subtitulos de archivo en contextos de archivo linguistico o investigacion sociolinguistica del dialecto egipcio, siempre que se acepte un WER alto y se revise manualmente.
- Punto de partida para fine-tunings adicionales de dialecto: al ser MIT y de tamano reducido, se puede reentrenar sobre corpus propios con coste de computo minimo.
- Evaluacion de robustez ante ruido y solapamiento de hablantes: el autor reporta resultados bajo ruido sintetico a 10 dB SNR y con solapamiento, lo que permite usar el modelo para reproducir esos escenarios de desplazamiento de dominio.
- Integracion en pipelines de `transformers` para pruebas unitarias de ASR: sirve como modelo de test en CI que valida carga, preprocesado y decodificacion sin consumir GPU.

## Benchmarks y rendimiento

Los resultados se obtienen sobre 12 clips reservados (5,05 minutos, 5 programas) fuera del particionado de entrenamiento, comparando con `openai/whisper-tiny` sin adaptar:

| Condicion de prueba | WER base | WER checkpoint | CER base | CER checkpoint |
|---|---:|---:|---:|---:|
| Tal como se publica | 88,45 % | 74,28 % | 50,83 % | 45,46 % |
| Ruido sintetico, 10 dB SNR | 100,00 % | 124,21 % | 70,69 % | 73,31 % |
| Solapamiento y ruido sinteticos | 108,25 % | 131,50 % | 82,00 % | 85,71 % |

Notas del autor: la primera ejecucion de la misma receta dio 74,42 % en limpio y 131,09 % con solapamiento; una palabra sobre 727 palabras de referencia mueve la cifra limpia 0,14 puntos, por lo que el segundo decimal debe tratarse como ruido entre ejecuciones. Las dos filas sinteticas miden desplazamiento de dominio y no constituyen una comparacion justa, ya que la adaptacion no se entreno sobre esas condiciones. En ambos escenarios sinteticos el checkpoint empeora respecto a la base.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la documentacion; con 37,76 M de parametros los pesos en fp32 ocupan unos 150 MB y en fp16 unos 75 MB, mas el estado de activaciones y la cache del decoder.
- GPU recomendadas: no se especifican; el entrenamiento se realizo en una unica CPU sin GPU, lo que indica que el modelo es viable en equipos muy modestos.
- Cabe en GPU de consumo: si, en principio en cualquier GPU con al menos 1 GB de VRAM, aunque el autor no publica mediciones.
- Opciones de despliegue: `transformers` es la via documentada; no se mencionan vLLM, llama.cpp, Ollama, TGI ni otras.
- Latencia y throughput: no disponibles; no se reportan tiempos de inferencia ni mediciones de RTF.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en arabe egipcio | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `elsayedelmandoh/egyptian-dialect-asr-whisper-tiny` | 37,76 M | Audio de 30 s | WER 74,28 % / CER 45,46 % (12 clips propios) | MIT | Hugging Face |
| `openai/whisper-tiny` (base) | 37,76 M | Audio de 30 s | WER 88,45 % / CER 50,83 % en la misma muestra | MIT | Hugging Face |
| Otros fine-tunings de Whisper para arabe dialectal | No disponible | No disponible | No disponible | No disponible | No disponible |

No se han identificado en la informacion disponible alternativas directamente comparables con mediciones sobre el mismo conjunto de evaluacion. Los numeros del checkpoint no son comparables con los de otros modelos salvo que se evaluen sobre estos mismos 12 clips.

## Limitaciones y advertencias

- WER y CER muy elevados en todas las condiciones (74,28 % de WER en limpio), lo que descarta el uso directo en produccion sin revision humana.
- Degrada respecto al modelo base bajo ruido sintetico a 10 dB SNR y con solapamiento de hablantes, escenarios habituales en emision real.
- Evaluacion sobre solo 12 clips y 5,05 minutos: la muestra es demasiado pequena para conclusiones robustas; una unica palabra altera 0,14 puntos de WER.
- Dominio limitado: 6,42 horas de 36 programas de emision egipcia; probable sesgo hacia registro de locucion y hacia los temas cubiertos.
- No se documentan sesgos, riesgos de alucinacion en la transcripcion ni comportamiento en genero, acento o nivel sociolecto; en ASR, los modelos Whisper pueden producir transcripciones plausibles inventadas ante audio ininteligible.
- Restricciones de licencia: MIT se aplica a este checkpoint, su codigo de entrenamiento y configuracion; `openai/whisper-tiny` y el corpus MGB-3 mantienen sus propios terminos, que deben revisarse antes de un uso comercial.
- No hay informacion sobre cuantizacion, latencia ni throughput, por lo que no se puede planificar un despliegue en produccion con las garantias habituales.
- La model card no detalla la ventana de contexto en tokens ni la longitud maxima de audio; se asume el estandar de Whisper de 30 segundos.
- Sin descargas ni likes en el Hub en el momento de la consulta, lo que implica ausencia de validacion externa por la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/elsayedelmandoh/egyptian-dialect-asr-whisper-tiny
- Repositorio GitHub del proyecto: https://github.com/elsayedelmandoh/egyptian-dialect-asr
- Dataset de entrenamiento: https://huggingface.co/datasets/MightyStudent/Egyptian-ASR-MGB-3
- Modelo base: https://huggingface.co/openai/whisper-tiny
- Sitio del autor: https://elsayedelmandoh.github.io/
