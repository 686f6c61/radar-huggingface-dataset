# diarizeapp/wav2vec2-aligner-ko

## Resumen

`diarizeapp/wav2vec2-aligner-ko` es un export ONNX del modelo `kresnik/wav2vec2-large-xlsr-korean`, preparado especificamente para alineamiento forzado (forced alignment) por tokenizacion CTC en coreano. Lo publica la organizacion diarizeapp como parte de la infraestructura del proyecto `diarize`, orientado a diarizacion y transcripcion de audio. No es un modelo entrenado desde cero: es una conversion verificada de pesos existentes a un grafo ONNX Runtime con cuantizacion INT8 limitada a las operaciones MatMul.

El problema que resuelve es concreto: obtener marcas temporales precisas a nivel de token sobre audio en coreano sin depender de PyTorch en produccion, con un artefacto unico de 361,5 MB que se puede ejecutar en CPU. La model card documenta paridad numerica frente a la referencia FP32 (coseno de logits 0,99951 y coincidencia de argmax del 100 % sobre una sonda de 5 segundos), lo que permite sustituir la inferencia original con garantias razonables.

Su relevancia es practica mas que arquitectonica: cubre el hueco de alineadores coreanos ligeros y desplegables en entornos sin GPU. La ficha se limita a lo documentado en la model card; el resto de campos se marca como no disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | wav2vec2-large (transformer convolucional + encoder self-attention), exportado a ONNX con cabeza CTC |
| Parametros totales | no disponible (modelo base: wav2vec2-large XLSR; el repo ocupa 0,4 GB) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo de audio; ventana de inferencia no documentada) |
| Tipos de cuantizacion | INT8 solo en operaciones MatMul; referencia FP32 |
| Idiomas soportados | coreano (derivado de `wav2vec2-large-xlsr-korean`); lista oficial no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (`wav2vec2_aligner_int8.onnx`), mas `vocab.json` y `metadata.json` |

## Arquitectura y entrenamiento

El modelo subyacente es `wav2vec2-large-xlsr-korean`, un wav2vec2 de tipo large con preentrenamiento multilingue XLSR y ajuste fino supervisado para reconocimiento de habla en coreano. Sobre esa base, diarizeapp anade una cabeza CTC para alineamiento forzado: dado un audio y su transcripcion, el grafo calcula logits por frame y permite derivar fronteras temporales por token mediante programacion dinamica CTC.

No se documento informacion sobre el proceso de entrenamiento original (numero de horas, composicion del corpus, uso de RLHF o DPO), por lo que esos datos se consideran no disponibles. La innovacion tecnica relevante esta en el export: cuantizacion INT8 restringida a MatMul para preservar la precision de las capas sensibles, verificacion de paridad logit a logit contra PyTorch FP32 y publicacion de un contrato de ejecucion en `metadata.json`. El vocabulario tiene 1207 tokens con `blank_id=1204` y `word_sep_id=859`.

## Capacidades

- Alineamiento forzado CTC de audio a transcripcion en coreano, con marcas temporales a nivel de token.
- Extraccion de logits por frame compatibles con decodificacion CTC (argmax y busqueda por prefijo).
- Ejecucion en CPU via ONNX Runtime, sin dependencia de PyTorch en inferencia.
- Integracion con pipelines de diarizacion: el identificador del repo lo vincula al proyecto `diarize`.
- Vocabulario y separador de palabra expuestos en `vocab.json` para mapear tokens a texto.
- No documenta tool calling, function calling, agentes, vision, audio generativo ni modo de razonamiento extendido.
- Capacidades multilingues: no disponibles mas alla del coreano del modelo base.

## Casos de uso

- Alineamiento de transcripciones en coreano para subtitulado: el modelo recibe audio y texto y devuelve fronteras por token, lo que permite generar subtitulos con tiempos por palabra sin GPU.
- Diarizacion con marcas temporales: combinado con un motor de segmentacion de hablantes, el alineador asigna cada token a un intervalo y facilita atribuir frases a interlocutores.
- Indexacion y busqueda en archivos de audio: al disponer de tiempos por token, se puede construir un indice que permita saltar al instante exacto donde se pronuncia una palabra.
- Analisis forense o de cumplimiento: la paridad documentada frente a FP32 (coseno 0,99951, argmax 100 %) hace viable usar el export en auditorias donde se exige trazabilidad numerica.
- Despliegue en dispositivos ARM64 sin GPU: el benchmark nativo reporta p50 de 3390,8 ms para una sonda de 5 s, adecuado para procesamiento por lotes en servidores de bajo coste.
- Preprocesado de datasets de voz: alinear automaticamente horas de audio coreano con sus transcripciones para generar corpus etiquetados a nivel de token.
- Prototipado rapido en Python con `onnxruntime`: al ser un unico artefacto de 361,5 MB con contrato en `metadata.json`, se integra en notebooks y servicios sin instalar el stack de Hugging Face.

## Benchmarks y rendimiento

Los unicos datos publicados son los de paridad y latencia del export, no benchmarks de calidad ASR:

| Build | Coseno de logits vs PyTorch FP32 | Coincidencia de argmax | p50 en CPU ARM64 (sonda 5 s) | Tamano |
|---|---:|---:|---:|---:|
| FP32 de referencia | 1.0 | 100,00 % | 6657,8 ms | no disponible |
| INT8 solo MatMul | 0,99951 | 100,00 % | 3390,8 ms | 361,5 MB |

No se han publicado resultados de benchmarks estandar (WER, MMLU, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM: no requiere GPU; el artefacto esta pensado para CPU via ONNX Runtime.
- Memoria RAM estimada: no documentada; el fichero ONNX pesa 361,5 MB y el modelo base es wav2vec2-large, por lo que se espera un consumo de varios GB durante la inferencia.
- GPU recomendadas: no aplica segun la model card; el benchmark publicado es de CPU ARM64.
- Cabe en GPU de consumo: si, en teoria, al ejecutarse como grafo ONNX, aunque no se han publicado mediciones en GPU.
- Opciones de despliegue: ONNX Runtime (unico runtime documentado); no se mencionan vLLM, llama.cpp, Ollama ni TGI, que ademas no aplican a un alineador CTC.
- Latencia: p50 de 3390,8 ms para una sonda de 5 s en CPU ARM64 con INT8, frente a 6657,8 ms en FP32.
- Throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `diarizeapp/wav2vec2-aligner-ko` | wav2vec2-large + CTC, ONNX INT8 | no disponible | no disponible | Apache 2.0 | Hugging Face, 0 descargas |
| `kresnik/wav2vec2-large-xlsr-korean` | wav2vec2-large ASR coreano | no disponible | no disponible | no disponible | Hugging Face (modelo base) |
| Alineadores tipo MFA (Montreal Forced Aligner) | GMM-HMM clasico | no aplica | no aplica | MIT | Codigo abierto |

La comparativa con alternativas de la misma categoria es limitada porque no se han publicado metricas de calidad (WER, precision de fronteras) para este export. Frente al modelo base, la diferencia es el formato ONNX INT8 y la verificacion de paridad; frente a MFA, la diferencia es el enfoque neuronal y la dependencia de un vocabulario CTC fijo.

## Limitaciones y advertencias

- Solo cubre coreano; no se documenta soporte para otros idiomas.
- El vocabulario esta fijado a 1207 tokens con `blank_id=1204` y `word_sep_id=859`; cualquier transcripcion con caracteres fuera del vocabulario no podra alinearse correctamente.
- La paridad se verifico sobre una unica sonda de 5 segundos; no hay garantia de que se mantenga en audio de mayor duracion, ruido o dominios distintos.
- No hay benchmarks de calidad de alineamiento publicados, por lo que el rendimiento real en produccion es incierto.
- Riesgo de alucinacion: no aplica en el sentido generativo, pero el argmax CTC puede producir alineamientos erroneos en segmentos con silencio o solapamiento de hablantes.
- El repo tiene 0 descargas y 0 likes, y fue creado y actualizado el mismo dia; no hay evidencia de uso en produccion por terceros.
- La licencia Apache 2.0 permite uso comercial, pero conviene verificar la licencia del modelo base `kresnik/wav2vec2-large-xlsr-korean` antes de redistribuir.
- No se documentan sesgos especificos; al derivar de un corpus coreano, es probable que tenga peor rendimiento en variedades dialectales o speech espontaneo no representado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/diarizeapp/wav2vec2-aligner-ko
- Modelo base: https://huggingface.co/kresnik/wav2vec2-large-xlsr-korean
- Proyecto diarize (referenciado en la model card): no disponible
- Paper de wav2vec 2.0: no disponible en la informacion proporcionada
- Documentacion de ONNX Runtime: no disponible en la informacion proporcionada
