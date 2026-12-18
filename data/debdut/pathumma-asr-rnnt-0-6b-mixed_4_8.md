# debdut/pathumma-asr-rnnt-0.6b-mixed_4_8

## Resumen

Pathumma ASR RNNT 0.6B (MLX Mixed 4/8) es una conversion cuantizada del modelo de reconocimiento automatico del habla `nectec/Pathumma-asr-rnnt-0.6b`, publicado por el usuario debdut en Hugging Face. Se trata de un modelo FastConformer-RNNT de aproximadamente 184,7 millones de parametros de pesos (denominado "0.6B" en el nombre del repositorio) orientado a transcripcion de voz en tailandes e ingles con soporte de code-switching, y empaquetado en formato MLX con cuantizacion mixta de 4 y 8 bits para su ejecucion en hardware Apple Silicon.

El modelo resuelve la transcripcion de audio con marcas de tiempo mediante decodificacion greedy RNN-T, y su interes principal es la eficiencia: ocupa 546,7 MB en disco y alcanza un pico de memoria de 812,6 MB con un RTFx de 36,9, lo que permite inferencia local en un portatil. Es relevante como ejemplo de distribucion optimizada de un modelo ASR de NECTEC para entornos sin GPU dedicada.

No obstante, la informacion publicada es muy limitada: el repositorio no declara licencia ni metadatos de pipeline, y el rendimiento en tailandes es claramente deficiente (77,78 % de WER), por lo que debe evaluarse con cautela antes de cualquier uso en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | FastConformer-RNNT (encoder Conformer + decoder RNN-T) |
| Parametros totales | 184.709.121 (segun metadatos del Hub); el nombre del repo indica "0.6B" |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo ASR, no LLM) |
| Tipos de cuantizacion | MLX mixed 4/8 bits |
| Idiomas soportados | Tailandes (`th`), ingles (`en`, con code-switching) |
| Licencia | no disponible |
| Formato de pesos | MLX (safetensors); tamano de repo 0,5 GB (546,7 MB en disco) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura FastConformer-RNNT, un encoder Conformer de procesamiento rapido combinado con un decoder RNN-T (Recurrent Neural Network Transducer) que permite decodificacion greedy y emision de marcas de tiempo mediante la opcion `--timestamps`. El modelo original es `nectec/Pathumma-asr-rnnt-0.6b`, desarrollado por NECTEC (Tailandia), y esta version concreta es una conversion a formato MLX con cuantizacion mixta de 4 y 8 bits realizada por el autor del repositorio.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, el uso de tecnicas de ajuste como RLHF o DPO, ni innovaciones adicionales mas alla de la cuantizacion MLX y el soporte de marcas de tiempo. La model card no documenta el proceso de conversion ni los criterios de cuantizacion aplicados.

## Capacidades

- Transcripcion de voz a texto en tailandes e ingles, con soporte de code-switching entre ambos idiomas.
- Generacion de marcas de tiempo por segmento mediante la opcion `--timestamps`.
- Decodificacion greedy RNN-T, adecuada para inferencia de baja latencia.
- Ejecucion local en formato MLX, optimizado para Apple Silicon.
- No se documentan capacidades de traduccion, diarizacion de hablantes, puntuacion automatica, tool calling ni razonamiento multi-paso.

## Casos de uso

- Transcripcion de reuniones en tailandes e ingles: el modelo puede procesar audio mixto con code-switching gracias a su soporte declarado de ambos idiomas, aunque el WER en tailandes limita su fiabilidad.
- Subtitulado con marcas de tiempo: la opcion `--timestamps` permite generar subtitulos sincronizados para video en entornos locales sin GPU dedicada.
- Prototipado en portatiles Apple Silicon: con 546,7 MB en disco y 812,6 MB de pico de memoria, es viable ejecutar transcripcion en un MacBook sin infraestructura adicional.
- Procesamiento por lotes de audio en edge: el RTFx de 36,9 indica que puede transcribir audio mas rapido que en tiempo real, util para archivado de grabaciones.
- Evaluacion comparativa de cuantizacion: sirve como referencia para medir el impacto de la cuantizacion mixta 4/8 bits frente al modelo upstream en precision y velocidad.
- Integracion en pipelines de investigacion ASR: al estar en safetensors y MLX, puede cargarse en scripts Python para experimentos de reconocimiento de voz en tailandes.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Tamano en disco | 546,7 MB |
| Pico de memoria | 812,6 MB |
| Tiempo de carga | 0,01 s |
| RTFx | 36,9 |
| WER global | 15,30 % |
| CER global | 4,63 % |
| WER / CER en ingles (`en`) | 4,49 % / 2,62 % |
| WER / CER en tailandes (`th`) | 77,78 % / 6,55 % |

No se han publicado resultados de benchmarks comparativos con otros modelos en la informacion disponible. Los datos anteriores son los reportados por el autor en la model card y no se acompanan de descripcion del conjunto de evaluacion.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: pico de 812,6 MB segun la model card, compatible con cuantizacion MLX 4/8 bits.
- GPU recomendadas: hardware Apple Silicon (entorno MLX); no se documentan requisitos para GPU NVIDIA.
- Cabe en GPU consumer: si, en equipos con Apple Silicon y en cualquier GPU con al menos 1 GB de memoria libre, aunque el formato MLX esta orientado a Apple.
- Opciones de despliegue: script propio `scripts/nemo_rnnt_mlx_infer.py` incluido en el repositorio; descarga mediante `hf download` con `HF_ENDPOINT` configurable. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: RTFx de 36,9 y tiempo de carga de 0,01 s reportados por el autor.

## Comparativa con modelos similares

| Modelo | Parametros | Idiomas | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Pathumma ASR RNNT 0.6B (MLX Mixed 4/8) | 184,7 M | th, en | MLX safetensors | no disponible | Hugging Face (0 descargas) |
| nectec/Pathumma-asr-rnnt-0.6b (upstream) | no disponible | th, en | no disponible | no disponible | Hugging Face |
| Whisper (variantes pequenas) | no disponible | multilingue | safetensors/GGUF | no disponible en esta ficha | Hugging Face |

No se dispone de datos suficientes para una comparativa cuantitativa con alternativas; los modelos listados se incluyen solo como referencia de categoria y sus cifras no estan verificadas en la informacion proporcionada.

## Limitaciones y advertencias

- Rendimiento muy bajo en tailandes: 77,78 % de WER, lo que hace inviable su uso en produccion para ese idioma sin ajuste o sustitucion.
- Licencia no declarada: no se especifican condiciones de uso comercial; debe consultarse el repositorio upstream antes de cualquier despliegue.
- Metadatos incompletos: el Hub no declara pipeline, idiomas ni licencia, lo que dificulta la integracion automatizada.
- Riesgo de alucinacion en transcripcion: como todo modelo ASR, puede generar texto plausible no presente en el audio, especialmente con ruido o acentos.
- Dependencia de MLX: el formato esta orientado a Apple Silicon, lo que limita su portabilidad a servidores con GPU NVIDIA.
- Sin documentacion de entrenamiento ni de evaluacion: no se conoce el dataset de prueba ni la metodologia de las metricas reportadas.
- Repositorio sin traccion (0 descargas, 0 likes) y creado en diciembre de 2026: no hay evidencia de mantenimiento ni soporte de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/debdut/pathumma-asr-rnnt-0.6b-mixed_4_8
- Modelo upstream: https://huggingface.co/nectec/Pathumma-asr-rnnt-0.6b
