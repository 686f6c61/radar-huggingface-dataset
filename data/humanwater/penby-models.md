# humanwater/penby-models

## Resumen

`humanwater/penby-models` no es un modelo entrenado por su autor, sino un repositorio espejo que agrupa los pesos que la aplicacion de escritorio Penby descarga en su primer arranque. Penby ejecuta reconocimiento de voz, separacion de hablantes y resumen de forma local en un Mac, y estos ficheros son los pesos que lee. El repositorio contiene tres artefactos de origen distinto, cada uno con su propia licencia: un modelo de lenguaje cuantizado en GGUF, un modelo de embeddings tambien en GGUF y un modelo de segmentacion de hablantes en ONNX.

El componente de mayor tamano es `kanana-1.5-2.1b-instruct-2505-Q5_K_M.gguf`, una conversion a GGUF y cuantizacion Q5_K_M de `kakaocorp/kanana-1.5-2.1b-instruct-2505`, un modelo instructivo de 2 100 millones de parametros publicado por Kakao Corp. bajo licencia Apache 2.0. Le acompanan `bge-m3-Q8_0.gguf`, version cuantizada Q8_0 del modelo de embeddings multilingue BGE-M3 de BAAI (licencia MIT), y `pyannote-segmentation-3.0.onnx`, exportacion ONNX del modelo de segmentacion de hablantes de pyannote (licencia MIT).

El dato de parametros totales que reporta la plataforma para el repositorio (566 703 104) corresponde a los tensores en formato safetensors presentes en el mismo, no al conjunto de los tres modelos. El interes practico del repositorio es acotado: sirve como espejo reproducible y verificado por SHA-256 para una aplicacion concreta, no como un modelo unificado que se pueda cargar y usar como tal.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Repositorio espejo con tres artefactos independientes: transformer decoder (Kanana 1.5 2.1B Instruct, en GGUF), encoder de embeddings (BGE-M3, en GGUF) y red de segmentacion de hablantes (pyannote segmentation-3.0, en ONNX) |
| Parametros totales | 566 703 104 (tensores safetensors reportados por la plataforma); el GGUF principal corresponde a un modelo de 2 100 millones de parametros |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | Q5_K_M (Kanana), Q8_0 (BGE-M3); el artefacto ONNX se distribuye sin cuantizar |
| Idiomas soportados | no disponible en la informacion proporcionada (BGE-M3 es multilingue por diseno del modelo original; Kanana 1.5 esta orientado a coreano e ingles segun su model card original) |
| Licencia | Mixta: Apache 2.0 (Kanana 1.5 2.1B Instruct) y MIT (BGE-M3 y pyannote segmentation-3.0); el campo `license` del repo es `other` con nombre `mixed-apache-2.0-and-mit` |
| Formato de pesos | GGUF (Kanana y BGE-M3) y ONNX (pyannote segmentation-3.0); el repo tambien contiene tensores safetensors |
| Tamano del repositorio | 2,4 GB |

## Arquitectura y entrenamiento

El repositorio no entrena ningun modelo. Cada fichero es una conversion de formato de un modelo preexistente, realizada con llama.cpp `b11977` mediante `convert_hf_to_gguf.py` y `llama-quantize` en el caso de los dos GGUF, y mediante extraccion del `model.onnx` del paquete `sherpa-onnx-pyannote-segmentation-3-0.tar.bz2` en el caso del ONNX. El autor declara explicitamente que los pesos no se han modificado mas alla de la conversion de formato y la cuantizacion.

- `kanana-1.5-2.1b-instruct-2505`: modelo instructivo de Kakao Corp. de 2 100 millones de parametros, afinado para instrucciones. La informacion disponible no detalla la composicion del dataset de entrenamiento ni si hubo RLHF o DPO.
- `bge-m3`: modelo de embeddings de BAAI que produce representaciones densas, dispersas y multi-vector, con soporte multilingue y de contexto largo en su version original.
- `pyannote segmentation-3.0`: red neuronal de segmentacion de hablantes de pyannote (CNRS), usada como componente de diarizacion.

No se documenta en la informacion proporcionada ninguna innovacion tecnica propia del autor del repositorio, ni detalles adicionales de arquitectura, numero de tokens de entrenamiento o tecnicas de alineacion.

## Capacidades

- Generacion de texto instructivo en coreano e ingles mediante el componente Kanana 1.5 2.1B Instruct (capacidad heredada del modelo original; no verificada en este repositorio).
- Generacion de embeddings de texto multilingues mediante BGE-M3, en sus variantes densa, dispersa y multi-vector.
- Segmentacion de hablantes (diarizacion) mediante pyannote segmentation-3.0.
- Integracion en una aplicacion de escritorio macOS que ejecuta todo el procesamiento en local, sin enviar audio a servidores externos.
- Verificacion de integridad por SHA-256 de cada fichero antes de su uso.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multimodales (vision, audio nativo en el LLM): no disponibles.

## Casos de uso

- Transcripcion y diarizacion local en macOS: Penby combina el modelo de segmentacion de hablantes (ONNX) con un motor de reconocimiento de voz para etiquetar quien habla en cada tramo de una reunion, sin salir del equipo.
- Resumen de reuniones y notas de voz: el componente Kanana 1.5 2.1B Instruct, cuantizado a Q5_K_M (1,74 GB), permite generar resumenes de transcripciones en el propio Mac con un consumo de memoria moderado.
- Busqueda semantica sobre transcripciones: BGE-M3 en Q8_0 (634 MB) genera embeddings para indexar y recuperar fragmentos de audio transcrito por similitud semantica, con soporte multilingue.
- Prototipado de pipelines de voz offline: un desarrollador puede descargar los tres ficheros y montar su propio pipeline de segmentacion, transcripcion y resumen sin depender de APIs en la nube.
- Distribucion reproducible de pesos en aplicaciones de escritorio: el esquema de tags inmutables y verificacion SHA-256 sirve como referencia para empaquetar modelos en apps que deben garantizar que el binario descargado es exactamente el esperado.
- Evaluacion comparativa de cuantizaciones: al estar disponibles los mismos modelos en Q5_K_M y Q8_0, resulta util para medir la perdida de calidad frente a la reduccion de tamano en un Mac de gama consumer.
- Cumplimiento y privacidad: organizaciones que no pueden enviar audio a terceros pueden auditar los pesos y ejecutar todo el proceso en local.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria unificada estimada: el GGUF principal ocupa 1,74 GB en disco y requiere del orden de 2 a 3 GB de memoria al cargarse con contexto moderado; BGE-M3 Q8_0 ocupa 634 MB; el ONNX de segmentacion ocupa unos 6 MB.
- GPU recomendadas: no se especifican; el caso de uso declarado es un Mac con memoria unificada (Apple Silicon).
- Cabe en GPU consumer: si, en cualquier Mac con Apple Silicon y en GPUs con 4 GB o mas de VRAM para el componente de lenguaje.
- Opciones de despliegue: llama.cpp (formato nativo de los GGUF), Ollama y otros runners compatibles con GGUF para Kanana y BGE-M3; sherpa-onnx u ONNX Runtime para el modelo de segmentacion.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Kanana 1.5 2.1B Instruct (Q5_K_M, este repo) | 2 100 M | no disponible | GGUF | Apache 2.0 | Orientado a coreano e ingles; conversion sin cambios de pesos |
| Qwen2.5-1.5B-Instruct | 1 500 M | no disponible | safetensors, GGUF | Apache 2.0 | Alternativa de tamano similar con amplio soporte de cuantizaciones |
| Gemma 3 1B Instruct | 1 000 M | no disponible | safetensors, GGUF | Terminos propios de Google | Alternativa consumer con licencia no permisiva |
| BGE-M3 (Q8_0, este repo) | no disponible | no disponible | GGUF | MIT | Referencia habitual en embeddings multilingues; comparar con e5-mistral o multilingual-e5 |
| pyannote segmentation-3.0 (ONNX, este repo) | no disponible | no disponible | ONNX | MIT | Componente estandar de diarizacion; alternativa: NeMo diarization |

Los datos de rendimiento de los modelos alternativos no se incluyen porque no estan disponibles en la informacion proporcionada.

## Limitaciones y advertencias

- El repositorio no es un modelo unico: no se puede cargar como un solo artefacto ni usar directamente con `transformers` o `vLLM`; cada fichero requiere su propio runner.
- La licencia es mixta y el campo `license` del repo figura como `other`. El uso comercial exige respetar por separado Apache 2.0 (Kanana) y MIT (BGE-M3, pyannote), y revisar los terminos originales de cada modelo.
- La cuantizacion Q5_K_M introduce perdida de calidad respecto al modelo original en punto flotante; no se han publicado evaluaciones de esa perdida en este repositorio.
- No se documentan los idiomas soportados ni la longitud de contexto; el modelo Kanana 1.5 esta orientado a coreano e ingles, por lo que su rendimiento en castellano no esta garantizado.
- Riesgo de alucinacion inherente a un modelo de lenguaje de 2 100 millones de parametros; no apto para tareas que exijan exactitud factual sin verificacion.
- Los modelos de embeddings y diarizacion no generan texto: no deben usarse como sustitutos del LLM.
- El autor no proporciona soporte ni garantias; el repositorio se mantiene unicamente como espejo de una aplicacion concreta.
- No se detallan sesgos conocidos en la informacion proporcionada.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/humanwater/penby-models
- Kanana 1.5 2.1B Instruct (origen): https://huggingface.co/kakaocorp/kanana-1.5-2.1b-instruct-2505
- BGE-M3 (origen): https://huggingface.co/BAAI/bge-m3
- pyannote segmentation-3.0 (origen): https://huggingface.co/pyannote/segmentation-3.0
- Exportacion ONNX de sherpa-onnx: https://github.com/k2-fsa/sherpa-onnx/releases/tag/speaker-segmentation-models
- llama.cpp: https://github.com/ggml-org/llama.cpp
