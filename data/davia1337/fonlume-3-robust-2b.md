# davia1337/Fonlume-3-Robust-2B

## Resumen

Fonlume 3 Robust 2B es un adaptador LoRA experimental para reconocimiento automatico del habla (ASR) en portugues e ingles, publicado por el usuario davia1337 bajo licencia Apache 2.0. No se trata de un modelo completo, sino de un adaptador (relacion `adapter` en la model card) construido sobre el modelo base CohereLabs/cohere-transcribe-2.0, que actua como reconocedor subyacente. El adaptador se ha entrenado con 128,13 horas de lecturas publicas de audiolibros y su objetivo declarado es mejorar la robustez frente a ruido en la transcripcion de voz leida.

La relevancia del proyecto es acotada y deliberadamente experimental: el propio autor recomienda mantener el reconocedor base como opcion por defecto y emplear el adaptador S7 unicamente para comparar habla ruidosa frente a habla original. Los resultados publicados muestran diferencias de WER muy pequenas, con intervalos de confianza al 95% que incluyen cero en las seis comparaciones directas sobre habla leida, lo que impide afirmar una mejora estadisticamente significativa.

El modelo se distribuye en formato MLX (orientado a Apple Silicon) con pesos LoRA, y su repositorio aparece practicamente vacio en el momento de la consulta (0,0 GB, 0 descargas, 0 likes), lo que sugiere un estado muy temprano o un artefacto de publicacion incompleto. La informacion disponible no permite confirmar el tamano real de parametros del adaptador ni el contexto de audio soportado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA sobre CohereLabs/cohere-transcribe-2.0 (modelo base de ASR; arquitectura interna del base no detallada en la informacion disponible) |
| Parametros totales | no disponible (el nombre indica "2B", pero no se confirma en la model card) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (la evaluacion menciona chunks con limite de 192 tokens de salida) |
| Tipos de cuantizacion | no disponible (evaluado en BF16 sobre el modelo base) |
| Idiomas soportados | portugues (pt) e ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | MLX / LoRA (libreria `mlx`); no se detallan safetensors ni GGUF |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA (Low-Rank Adaptation) acoplado al reconocedor Cohere Transcribe 2.0 de Cohere Labs. Durante la evaluacion se congelo la salida del encoder del modelo base y se compartieron configuracion de idioma conocido, puntuacion, modo verbatim y decodificacion greedy, de modo que la unica variable introducida por el adaptador son los pesos LoRA entrenados. No se especifica en la informacion disponible el rango, el numero de capas adaptadas ni el numero de parametros entrenables del adaptador.

El entrenamiento utilizo 128,13 horas de lecturas publicas de audiolibros (dataset davia1337/Fonlume-3-Readings-128h), complementadas con corpus publicos de ASR como Multilingual LibriSpeech, LibriSpeech y FLEURS. No se documenta en la model card el uso de RLHF, DPO ni tecnicas de alineacion adicionales, ni el numero total de tokens de audio vistos. La auditoria de entrenamiento reportada no encontro identificadores de grabacion, hashes PCM, codigos de lector ni referencias normalizadas completas coincidentes entre entrenamiento y test, aunque el autor advierte que los codigos de lector son especificos de cada corpus y no permiten establecer identidad entre conjuntos de datos.

## Capacidades

- Reconocimiento automatico del habla (transcripcion) en portugues e ingles sobre voz leida y audiolibros.
- Transcripcion con puntuacion y modo verbatim, segun la configuracion compartida con el modelo base.
- Evaluacion comparativa de robustez frente a ruido: el adaptador se probo con ruido blanco gaussiano sintetico a una relacion senal-ruido de 12 dB.
- Manejo de secuencias de digitos en la transcripcion (aunque el adaptador no mejoro el numero de secuencias de digitos correctas en ninguna condicion).
- Integracion en pipelines MLX para Apple Silicon.
- No se documentan capacidades de tool calling, function calling, razonamiento multi-paso, vision, audio generativo ni modo thinking.

## Casos de uso

- Comparacion controlada de robustez ante ruido: usar el adaptador junto al base para medir el impacto del ruido en la transcripcion de audiolibros, replicando el protocolo de ruido blanco a 12 dB descrito por el autor.
- Investigacion en adaptacion LoRA para ASR: servir como punto de partida reproducible para experimentos de fine-tuning de bajo rango sobre Cohere Transcribe 2.0 en portugues e ingles.
- Transcripcion de audiolibros en portugues: el adaptador mostro 6 errores de palabra menos en las pruebas de audiolibros en portugues (MLS), aunque la diferencia no es concluyente.
- Transcripcion de audiolibros en ingles: reduccion de 4 errores de palabra en LibriSpeech test-other, util como referencia en proyectos de narracion o podcasting.
- Evaluacion de infraestructura MLX en Apple Silicon: probar el flujo de inferencia con adaptadores LoRA en hardware Apple para decidir si merece la pena frente a CUDA.
- Analisis de sensibilidad al ruido en pipelines de dictado: emplear el adaptador para estudiar como varia el WER entre habla limpia y habla con ruido sintetico antes de desplegar un sistema de dictado.
- Docencia y reproduccion de experimentos: el codigo de evaluacion publicado en GitHub permite replicar las metricas y el analisis de intervalos de confianza con bootstrap pareado.

## Benchmarks y rendimiento

Resultados de FLEURS (test completo: 919 grabaciones en portugues de Brasil y 647 en ingles de EE. UU.), evaluados en BF16 sobre RTX 5090:

| Idioma y entrada | WER base | WER S7 | Errores de palabra (base a S7) | Cambio en puntos porcentuales con IC 95% |
|---|---:|---:|---:|---:|
| Portugues, original | 2,906% | 2,911% | 624 a 625 | +0,005 [−0,019, +0,029] |
| Ingles, original | 3,637% | 3,665% | 530 a 534 | +0,027 [−0,007, +0,075] |
| Portugues, 12 dB | 3,144% | 3,139% | 675 a 674 | −0,005 [−0,053, +0,029] |
| Ingles, 12 dB | 4,001% | 3,939% | 583 a 574 | −0,062 [−0,147, +0,007] |

Resultados en particiones completas de audiolibros:

| Test | Clips | Errores de palabra (base a S7) | WER (base a S7) | CER (base a S7) | Cambio WER en pp con IC 95% |
|---|---:|---:|---:|---:|---:|
| MLS portugues | 871 | 1.073 a 1.067 | 3,375% a 3,356% | 1,218% a 1,206% | −0,019 [−0,046, +0,007] |
| LibriSpeech ingles | 2.939 | 1.549 a 1.545 | 2,921% a 2,914% | 1,026% a 1,017% | −0,008 [−0,024, +0,010] |

En ruido ingles, 5 grabaciones mejoraron, 2 empeoraron y 640 empataron; S7 produjo 7 sustituciones menos, 3 deleciones menos y 1 insercion mas. En ruido portugues, 2 grabaciones mejoraron y 4 empeoraron, con una grabacion concentrando la mayor parte de la mejora. En audiolibros, 10 grabaciones portuguesas mejoraron, 7 empeoraron y 854 empataron; en ingles, 8 mejoraron, 4 empeoraron y 2.927 empataron. El adaptador no mejoro el numero de secuencias de digitos correctas en ninguna condicion.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma especifica; el adaptador se evaluo sobre el modelo base en BF16 en NVIDIA RTX 5090.
- GPU recomendadas: NVIDIA RTX 5090 (usada en la evaluacion); el formato MLX esta orientado a Apple Silicon (chips M-series).
- Cabe en GPU de consumo: presumiblemente si, dado el tamano declarado de 2B y el uso de BF16 en una RTX 5090, aunque no se confirma el peso real del adaptador.
- Opciones de despliegue: MLX (libreria declarada); no se documentan vLLM, llama.cpp, Ollama ni TGI para este adaptador.
- Latencia y throughput: no disponibles. La evaluacion menciona decodificacion greedy y chunks con limite de 192 tokens de salida, sin datos de velocidad.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato | Notas |
|---|---|---|---|---|---|---|
| Fonlume 3 Robust 2B | no confirmado (~2B por nombre) | no disponible | pt, en | Apache 2.0 | MLX/LoRA | Adaptador experimental, mejoras no significativas |
| CohereLabs/cohere-transcribe-2.0 | no disponible | no disponible | no disponible | no disponible en la informacion | no disponible | Modelo base; reconocedor por defecto recomendado por el autor |
| Whisper (variantes) | no disponible en la informacion | no disponible | no disponible | no disponible en la informacion | no disponible | Alternativa ASR multilingue habitual; sin datos comparativos en la informacion |

No se dispone de datos de benchmarks comparativos con otros modelos ASR en la informacion proporcionada.

## Limitaciones y advertencias

- Las seis comparaciones directas de WER sobre habla leida tienen intervalos de confianza al 95% que incluyen cero: no se puede afirmar mejora estadisticamente significativa.
- El adaptador no mejoro el numero de secuencias de digitos correctas en ninguna condicion evaluada.
- El autor recomienda mantener el reconocedor base como opcion por defecto y revisar nombres, numeros y fechas contra el audio antes de confiar en una transcripcion.
- Los tests no establecen rendimiento en reuniones, voces superpuestas, silencios ni ingles con acento brasileno.
- El numero reducido de lectores en portugues (10) limita la estimacion de los intervalos.
- El ruido sintetico es ruido blanco gaussiano a 12 dB; no representa condiciones reales de ruido de calle, oficina o sala.
- La exposicion del modelo base a los datos de test durante el preentrenamiento es desconocida.
- Las particiones FLEURS se usaron en experimentos anteriores, lo que puede introducir sesgo de seleccion.
- El repositorio figura con 0,0 GB, 0 descargas y 0 likes: no se puede verificar la integridad ni la disponibilidad real de los pesos.
- La licencia Apache 2.0 permite uso comercial, pero el caracter experimental y la ausencia de garantias de rendimiento desaconsejan su uso en produccion sin validacion propia.
- No se documentan sesgos demograficos ni linguisticos especificos mas alla de la advertencia sobre acentos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/davia1337/Fonlume-3-Robust-2B
- Modelo base Cohere Transcribe 2.0: https://huggingface.co/CohereLabs/cohere-transcribe-2.0
- Dataset de entrenamiento: https://huggingface.co/datasets/davia1337/Fonlume-3-Readings-128h
- Dataset FLEURS: https://huggingface.co/datasets/google/fleurs
- Dataset Multilingual LibriSpeech: https://huggingface.co/datasets/facebook/multilingual_librispeech
- Dataset LibriSpeech: https://huggingface.co/datasets/openslr/librispeech_asr
- Codigo de evaluacion: https://github.com/davi-1337/nexo-model
- Resultados FLEURS audio original: benchmarks/fleurs-clean.json (ruta relativa en el repo)
- Resultados FLEURS 12 dB: benchmarks/fleurs-noise12.json (ruta relativa en el repo)
- Comparacion de penalizacion por ruido: benchmarks/comparison.json (ruta relativa en el repo)
- Resultados agregados de audiolibros: benchmarks/audiobooks.json (ruta relativa en el repo)
