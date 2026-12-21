# balllvin/NVIDIA-Nemotron-3.5-Transcribe-30B-A4B-NVFP4-MLX

## Resumen

`balllvin/NVIDIA-Nemotron-3.5-Transcribe-30B-A4B-NVFP4-MLX` es una conversion a formato MLX del modelo de reconocimiento automatico del habla (ASR) `nvidia/NVIDIA-Nemotron-3.5-Transcribe-30B-A4B-NVFP4`, publicado por el usuario `balllvin` en Hugging Face. El modelo original pertenece a la familia Nemotron de NVIDIA y sigue la arquitectura NeMo SpeechLM con mezcla de expertos (MoE), segun indican las etiquetas del repositorio (`nemotron_transcribe`, `nemo_speechlm`, `moe`). La conversion esta cuantizada a 4 bits en formato NVFP4 y empaquetada en safetensors para su ejecucion con la libreria MLX de Apple.

El interes practico de esta ficha radica en que permite ejecutar en hardware Apple Silicon un modelo ASR de gran tamano (el identificador sugiere 30B parametros totales y 4B activos, aunque el recuento de parametros no esta verificado) sin depender de CUDA. El repositorio tiene un tamano de 24,3 GB, coherente con un modelo MoE de esa escala cuantizado a 4 bits, y su acceso esta restringido: requiere aceptar condiciones en Hugging Face antes de la descarga.

Se trata de un artefacto de terceros con muy baja adopcion (10 descargas, 0 likes en el momento de la consulta) y con informacion tecnica escasa en la model card, por lo que muchos campos de esta ficha figuran como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | NeMo SpeechLM con mezcla de expertos (MoE), segun etiquetas del repositorio; detalles internos no disponibles |
| Parametros totales | 30B segun el identificador del modelo (recuento no verificado) |
| Parametros activos | 4B segun el identificador del modelo (recuento no verificado) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4 bits NVFP4 (cuantizacion del modelo base); conversion a MLX |
| Idiomas soportados | Ingles (`en` en las etiquetas); no disponible informacion adicional |
| Licencia | openmdw-1.1 (etiqueta `license:other`) |
| Formato de pesos | safetensors, libreria MLX |
| Tarea | automatic-speech-recognition |
| Tamano del repositorio | 24,3 GB |
| Modelo base | nvidia/NVIDIA-Nemotron-3.5-Transcribe-30B-A4B-NVFP4 |
| Acceso | Restringido (gated), requiere aceptar condiciones |

## Arquitectura y entrenamiento

La informacion disponible indica que el modelo original es un NeMo SpeechLM con arquitectura MoE, orientado a transcripcion de voz (automatic-speech-recognition). El identificador `30B-A4B` sugiere 30.000 millones de parametros totales con 4.000 millones activos por token, un patron habitual en modelos MoE que buscan reducir el coste de inferencia manteniendo capacidad. No se dispone de datos sobre el numero de tokens de entrenamiento, la composicion del dataset, el uso de RLHF/DPO ni innovaciones tecnicas concretas (decodificacion especulativa, atencion lineal, etc.).

Esta variante concreta es una conversion comunitaria a MLX con cuantizacion NVFP4 de 4 bits realizada por `balllvin` sobre el checkpoint oficial de NVIDIA. No se documenta el procedimiento de conversion, la calibracion de la cuantizacion ni las posibles perdidas de calidad asociadas. Tampoco se especifica si el modelo procesa audio mediante un encoder dedicado y un decoder de lenguaje, aunque la etiqueta `nemo_speechlm` apunta a ese esquema.

## Capacidades

- Reconocimiento automatico del habla (transcripcion de audio a texto), segun la pipeline declarada.
- Soporte de cuantizacion de 4 bits NVFP4 para reducir huella de memoria.
- Ejecucion en Apple Silicon mediante la libreria MLX.
- Idiomas: ingles segun las etiquetas; no hay informacion sobre otros idiomas.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multimodales adicionales (vision, audio generativo): no disponible.
- Modo de razonamiento o etiquetas think: no disponible.

## Casos de uso

- Transcripcion de reuniones y notas de voz en local: al ejecutarse con MLX en Apple Silicon, permite transcribir audio sin enviar datos a servicios en la nube, lo que resulta adecuado para entornos con requisitos de privacidad.
- Subtitulado de contenido audiovisual: el modelo puede generar transcripciones de videos o podcasts en ingles para posteriormente sincronizarlas como subtitulos.
- Prototipado de aplicaciones de voz en macOS: desarrolladores que trabajan con Swift o Python en Mac pueden integrar el modelo via MLX para experimentar con ASR de gran escala sin GPU NVIDIA.
- Analisis de llamadas de atencion al cliente: transcripcion por lotes de grabaciones para alimentar pipelines de analisis de sentimiento o busqueda, siempre que el volumen y la ventana de contexto del modelo lo permitan (contexto no disponible).
- Accesibilidad: generacion de transcripciones en tiempo casi real para personas con discapacidad auditiva en entornos controlados, sujeto a la latencia real del modelo en el hardware disponible.
- Investigacion en ASR: servir como punto de partida para experimentos de ajuste fino o evaluacion comparativa de modelos MoE de transcripcion en plataformas Apple.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- El repositorio ocupa 24,3 GB en safetensors con cuantizacion de 4 bits; se requiere memoria unificada suficiente para cargar los pesos mas el estado de inferencia. La cifra exacta de VRAM/RAM no esta verificada.
- Al estar en formato MLX, el despliegue esta orientado a Apple Silicon (chips de la serie M); no se indica compatibilidad con GPU NVIDIA o AMD.
- No cabe en GPU de consumo convencionales con 24 GB o menos salvo que el modelo cargue parcialmente, dado el tamano del repositorio; no hay datos confirmados de requisitos minimos.
- Opciones de despliegue: libreria MLX (unico runtime indicado). No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones detalladas de modelos comparables en la informacion proporcionada. Como referencia estructural, el modelo base oficial `nvidia/NVIDIA-Nemotron-3.5-Transcribe-30B-A4B-NVFP4` comparte arquitectura y cuantizacion, pero se distribuye en formato distinto (no MLX) y con acceso sujeto a las condiciones de NVIDIA. No se dispone de informacion sobre alternativas ASR comparables (por ejemplo, Whisper o modelos NeMo de menor tamano) en el material consultado.

## Limitaciones y advertencias

- Artefacto de terceros: la conversion MLX no esta avalada por NVIDIA; la calidad tras la cuantizacion NVFP4 a 4 bits no esta verificada.
- Acceso restringido: es necesario aceptar condiciones en Hugging Face, lo que puede limitar el uso automatizado o en entornos corporativos.
- Licencia `openmdw-1.1` con etiqueta `license:other`: deben revisarse los terminos exactos antes de cualquier uso comercial.
- Idioma: solo se declara ingles; el rendimiento en castellano u otros idiomas no esta documentado.
- Adopcion muy baja (10 descargas, 0 likes): no hay evidencia comunitaria de estabilidad ni de calidad de transcripcion.
- Riesgo de alucinacion y errores de transcripcion en audio ruidoso: no hay evaluaciones publicadas que lo cuantifiquen.
- Sesgos conocidos: no disponibles.
- Contexto maximo y comportamiento con audios largos: no disponibles.
- El recuento de parametros no esta verificado; no deben inferirse requisitos de memoria a partir del identificador del modelo.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/balllvin/NVIDIA-Nemotron-3.5-Transcribe-30B-A4B-NVFP4-MLX
- Modelo base: https://huggingface.co/nvidia/NVIDIA-Nemotron-3.5-Transcribe-30B-A4B-NVFP4
- Licencia OpenMDW 1.1: https://openmdw.ai/ (referencia de la licencia declarada)
