# ghostwriter-app/canary-180m-flash-gguf

## Resumen

Canary 180M Flash es un modelo de reconocimiento automatico del habla (ASR) y traduccion de voz desarrollado por NVIDIA, publicado originalmente como `nvidia/canary-180m-flash`. Esta ficha cubre la conversion a formato GGUF realizada por el usuario `ghostwriter-app`, pensada para su uso con el runtime `transcribe.cpp`. El modelo resuelve dos tareas: transcripcion de audio en ingles, aleman, espanol y frances, y traduccion bidireccional entre ingles y esos tres idiomas, con o sin puntuacion y mayusculas.

Arquitectonicamente es un modelo encoder-decoder: un encoder FastConformer de 17 capas y un decoder Transformer de 4 capas, con 189 millones de parametros totales. Su interes principal es la eficiencia: NVIDIA reporta mas de 1200 RTFx en los conjuntos del Open ASR Leaderboard, lo que lo situa como una opcion muy rapida para transcripcion offline incluso en hardware modesto. La version GGUF reduce el peso a entre 139 MB (Q4_K_M) y 756 MB (F32), lo que permite ejecutarlo en CPU y en GPUs de consumo.

La licencia CC-BY-4.0 del modelo base permite uso comercial con atribucion. No es un modelo de streaming, no expone marcas de tiempo en este port y no realiza deteccion automatica de idioma, por lo que el idioma de origen debe indicarse explicitamente en cada peticion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder-decoder: FastConformer (17 capas) + Transformer decoder (4 capas), multitask AED |
| Parametros totales | 189.083.776 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (audio de entrada a 16 kHz mono WAV; no se especifica limite maximo) |
| Tipos de cuantizacion | F32, F16, Q8_0, Q6_K, Q5_K_M, Q4_K_M |
| Idiomas soportados | en, de, es, fr (ASR); traduccion EN↔DE, EN↔ES, EN↔FR |
| Licencia | CC-BY-4.0 |
| Formato de pesos | GGUF (runtime transcribe.cpp) |
| Tamano del repo | 1,8 GB |
| Entrada de audio | WAV mono a 16 kHz |
| Streaming | no |
| Marcas de tiempo | no expuestas en el port v1 (experimentales en upstream) |
| Deteccion de idioma | no |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura Canary: un encoder FastConformer de 17 capas extrae caracteristicas del audio y un decoder Transformer de 4 capas genera el texto. La generacion se controla mediante tokens de tarea que se inyectan al decoder: idioma objetivo, tarea (transcribir o traducir), activacion de puntuacion y mayusculas, y activacion de marcas de tiempo. El tokenizador es una concatenacion de tokenizadores SentencePiece individuales por idioma, un diseno que facilita anadir lenguas nuevas sin redisenar el vocabulario.

No se dispone de informacion detallada sobre el volumen de datos de entrenamiento, la composicion del dataset ni si hubo fases de RLHF o DPO; la model card upstream no los detalla en el fragmento disponible. La innovacion tecnica mas relevante es la eficiencia del encoder FastConformer, que permite alcanzar mas de 1200 RTFx segun NVIDIA. La conversion a GGUF valida numericamente el port contra la implementacion de referencia de NeMo: en LibriSpeech test-clean, el port F32 obtiene 1,94 % de WER frente al 1,93 % de NeMo (una unica sustitucion de diferencia sobre unas 27.000 palabras), lo que situa la discrepancia en el nivel de ruido.

## Capacidades

- Transcripcion de voz (ASR) en ingles, aleman, espanol y frances.
- Traduccion bidireccional entre ingles y aleman, espanol y frances.
- Generacion de transcripciones con o sin puntuacion y mayusculas (PnC).
- Decodificacion greedy sin modelo de lenguaje externo.
- Inferencia offline sobre ficheros WAV mono a 16 kHz.
- Ejecucion en CPU y en GPU via el runtime transcribe.cpp (backend Metal y Vulkan disponibles).
- No soporta streaming.
- No realiza deteccion automatica de idioma.
- No expone marcas de tiempo a nivel de palabra o segmento en este port.
- No soporta tool calling, function calling ni razonamiento multi-paso (no es un modelo de lenguaje generativo general).

## Casos de uso

- Transcripcion de reuniones y entrevistas: el modelo convierte grabaciones WAV de 16 kHz en texto con puntuacion en cuatro idiomas, adecuado para generar actas o resumenes posteriores con otro modelo.
- Subtitulado de contenido audiovisual: dado su rendimiento en RTFx, puede procesar lotes grandes de audio en CPU sin GPU dedicada, lo que abarata el subtitulado masivo de catalogos.
- Traduccion de voz para atencion al cliente: permite transcribir una llamada en aleman, frances o espanol y traducirla al ingles en una sola pasada, facilitando la revision por equipos que no dominan el idioma original.
- Procesamiento por lotes en servidores sin GPU: con cuantizaciones Q4_K_M (139 MB) o Q5_K_M (159 MB), cabe en cualquier maquina y permite pipelines de transcripcion en segundo plano con consumo de memoria minimo.
- Aplicaciones de escritorio y moviles: el peso reducido de las cuantizaciones Q6_K y Q8_0 permite integrar transcripcion local en aplicaciones de notas de voz sin depender de la nube.
- Investigacion en ASR multilingue: sirve como baseline ligero para comparar tecnicas de cuantizacion o para validar ports de runtime, dado que su WER en LibriSpeech test-clean esta bien caracterizado (1,90-1,94 %).
- Generacion de datos de entrenamiento: transcripcion de corpus de audio para construir datasets de texto alineados en los cuatro idiomas soportados.

## Benchmarks y rendimiento

Resultados de WER publicados en la model card del port GGUF:

| Benchmark | F32 | F16 | Q8_0 | Q6_K | Q5_K_M | Q4_K_M |
|---|---:|---:|---:|---:|---:|---:|
| LibriSpeech test-clean (WER %) | 1,94 | 1,94 | 1,93 | 1,93 | 1,90 | 1,93 |

WER por idioma en FLEURS con cuantizacion Q8_0:

| Idioma | WER (%) |
|---|---:|
| Ingles (en) | 5,98 |
| Aleman (de) | 7,33 |
| Espanol (es) | 6,54 |
| Frances (fr) | 8,53 |

Rendimiento (RTFx, mayor es mejor):

| Plataforma | Backend | RTFx |
|---|---|---:|
| Apple M4 Max | CPU | 78,91 |
| Apple M4 Max | Metal | 153,46 |
| AMD Ryzen 7 4750U | CPU | 21,73 |
| AMD Ryzen 7 4750U | Vulkan | 33,09 |

NVIDIA reporta en la model card upstream mas de 1200 RTFx en los conjuntos del Open ASR Leaderboard y un WER de 1,87 % en LibriSpeech test-clean; la diferencia con el 1,94 % del port se atribuye al ruido de implementacion.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en todas las cuantizaciones; Q4_K_M ocupa 139 MB en disco y Q8_0 218 MB, por lo que la huella en memoria es minima.
- GPU recomendadas: cualquier GPU con soporte Metal (Apple Silicon) o Vulkan (AMD, Intel, NVIDIA) funciona; no requiere GPUs de datacenter.
- Cabe en cualquier GPU de consumo e incluso en CPU integradas; el modelo esta disenado para ejecucion en CPU.
- Opciones de despliegue: runtime transcribe.cpp (CLI `transcribe-cli`), compilado desde fuente con CMake. No se mencionan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 153,46 RTFx en Metal sobre M4 Max, 78,91 RTFx en CPU sobre M4 Max, 33,09 RTFx en Vulkan y 21,73 RTFx en CPU sobre Ryzen 7 4750U. Esto implica que en un M4 Max con Metal se procesan mas de 150 segundos de audio por segundo de computo.
- Conversion de audio previa: se requiere WAV mono a 16 kHz; el ejemplo de la model card usa `ffmpeg -i input.mp3 -ar 16000 -ac 1 output.wav`.

## Comparativa con modelos similares

| Modelo | Parametros | Idiomas | Tarea | Licencia | Formato |
|---|---|---|---|---|---|
| canary-180m-flash (este port) | 189 M | en, de, es, fr | ASR + traduccion | CC-BY-4.0 | GGUF |
| nvidia/canary-180m-flash (upstream) | 182 M | en, de, es, fr | ASR + traduccion | CC-BY-4.0 | NeMo (.nemo) |
| Whisper small | 244 M | multilingue (99 idiomas) | ASR + traduccion a ingles | MIT | safetensors, GGUF, etc. |
| Whisper base | 74 M | multilingue (99 idiomas) | ASR + traduccion a ingles | MIT | safetensors, GGUF, etc. |

El port GGUF mantiene las capacidades del modelo upstream con una ligera penalizacion de WER (1,94 % frente a 1,87 % reportado por NVIDIA). Frente a Whisper small, Canary 180M Flash ofrece menos idiomas pero traduccion bidireccional con los tres idiomas europeos y un rendimiento en RTFx muy superior segun las cifras publicadas. No se dispone de comparaciones directas de WER entre Canary 180M Flash y Whisper en los mismos conjuntos dentro de la informacion proporcionada.

## Limitaciones y advertencias

- Solo cubre cuatro idiomas (en, de, es, fr); no es un modelo multilingue amplio como Whisper.
- No soporta streaming: requiere el fichero de audio completo y no puede transcribir en tiempo real por fragmentos.
- No realiza deteccion automatica de idioma: el idioma de origen debe especificarse en cada peticion.
- Las marcas de tiempo a nivel de palabra y segmento son experimentales en upstream y no estan expuestas en este port.
- La decodificacion es greedy sin modelo de lenguaje externo, lo que puede producir errores en audio con ruido, acentos marcados o vocabulario tecnico.
- Riesgo de alucinacion en pasajes de silencio o audio ininteligible, comun en modelos encoder-decoder de ASR.
- El WER en FLEURS es notablemente peor que en LibriSpeech (5,98-8,53 % frente a 1,90-1,94 %), lo que refleja la dificultad de audio espontaneo frente a lectura de libros.
- La licencia CC-BY-4.0 exige atribucion; es compatible con uso comercial pero debe conservarse el aviso de licencia y el NOTICE del repositorio.
- El port ha sido validado contra NeMo en un commit concreto (db53eda de transcribe.cpp, upstream b12ab41); cambios en el runtime pueden alterar los resultados.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia de uso en produccion a gran escala de esta conversion concreta.

## Enlaces

- Repositorio Hugging Face del port: https://huggingface.co/ghostwriter-app/canary-180m-flash-gguf
- Modelo base upstream: https://huggingface.co/nvidia/canary-180m-flash
- Commit upstream de referencia: https://huggingface.co/nvidia/canary-180m-flash/commit/b12ab41
- Runtime transcribe.cpp: https://github.com/handy-computer/transcribe.cpp
- Commit de validacion de transcribe.cpp: https://github.com/handy-computer/transcribe.cpp/tree/db53eda
- Documentacion del modelo en transcribe.cpp: https://github.com/handy-computer/transcribe.cpp/blob/main/docs/models/canary-180m-flash.md
- Licencia del repositorio: https://huggingface.co/handy-computer/canary-180m-flash-gguf/blob/main/LICENSE
- NOTICE del repositorio: https://huggingface.co/handy-computer/canary-180m-flash-gguf/blob/main/NOTICE
- Paper de FastConformer (arXiv:2409.13523): https://arxiv.org/abs/2409.13523
- Paper de Canary (arXiv:2503.05931): https://arxiv.org/abs/2503.05931
- Paper de Transformer (arXiv:1706.03762): https://arxiv.org/abs/1706.03762
- Paper de SentencePiece (arXiv:2104.02821): https://arxiv.org/abs/2104.02821
