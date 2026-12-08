# cattworks/kiita-2b

## Resumen

Kiita (2B) es un modelo de reconocimiento automatico del habla (ASR) multilingue desarrollado por cattworks, construido como un ajuste fino de CohereLabs/cohere-transcribe-2.0, un modelo base de 2.000 millones de parametros. Su particularidad es que es puramente acustico: no incorpora ningun LLM traductor ni modulo de reconocimiento de entidades generativo externo, sino que realiza el reconocimiento y el rescoring de spans de forma autocontenida. Esto lo diferencia de las arquitecturas hibridas ASR+LLM que dominan el panorama reciente.

El modelo incorpora un adaptador LoRA de rango 24 (denominado Memory v2) fusionado directamente en el checkpoint, lo que permite aplicar sesgo contextual mediante un diccionario personalizado a traves de la etiqueta startofcontext sin ningun coste adicional en inferencia. El checkpoint se distribuye en precision nativa (BF16, F32 e I64) sin cuantizar, y conserva bit a bit el encoder y la cabeza de alineamiento del modelo base.

Es relevante ahora porque aborda uno de los problemas clasicos del ASR en produccion: la transcripcion incorrecta de entidades, nombres propios y terminos de dominio, con una tasa de falsos positivos declarada del 0,0 % y una precision de entidades del 99,8 % en 228 pruebas adversarias. Soporta 14 idiomas y se publica bajo licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer acustico ASR (cohere_asr_v2) con decoder LoRA rango 24 fusionado y cabeza de alineamiento CTC |
| Parametros totales | 2.147.268.983 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (el checkpoint se distribuye sin cuantizar en BF16, F32 e I64) |
| Idiomas soportados | ar, de, el, en, es, fr, it, ja, ko, nl, pl, pt, vi, zh (14 idiomas) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (checkpoint fusionado de 4,05 GiB mas adaptador separado de 10,14 MiB) |

## Arquitectura y entrenamiento

Kiita se construye sobre CohereLabs/cohere-transcribe-2.0, un modelo ASR de 2.000 millones de parametros con pipeline automatic-speech-recognition y arquitectura cohere_asr_v2. Sobre el checkpoint base se entrena un LoRA de rango 24 en el decoder (Memory v2), que se fusiona posteriormente en los pesos del modelo. La fusion preserva la integridad del encoder y de la cabeza de alineamiento: segun la model card, cero tensores del encoder o de la cabeza de alineamiento se modifican, y la paridad de logits del decoder tras recargar el checkpoint es de 0,0 frente a la fusion en vivo.

El entrenamiento del adaptador se realizo exclusivamente sobre el split train de google/fleurs, sin incluir utterances de librispeech. El modelo mantiene la precision nativa de entrenamiento en BF16 (1744 tensores), F32 (33 tensores) e I64 (48 tensores). Incorpora un mecanismo de sesgo contextual mediante diccionario personalizado a traves de la etiqueta startofcontext, con un delimitador por defecto configurado como "space" en kiita_config.json. No se especifica en la informacion disponible el numero total de tokens de entrenamiento ni si se emplearon tecnicas de RLHF o DPO.

## Capacidades

- Reconocimiento automatico del habla multilingue en 14 idiomas: arabe, chino, neerlandes, ingles, frances, aleman, griego, italiano, japones, coreano, polaco, portugues, espanol y vietnamita.
- Sesgo contextual mediante diccionario personalizado con la etiqueta startofcontext, para mejorar la transcripcion de entidades y terminos de dominio.
- Rescoring de spans de forma autocontenida, sin LLM traductor ni modulo generativo externo.
- Marcas de tiempo mediante alineamiento forzado CTC (limites de 10 ms y alineamiento forzado de 80 ms).
- Modos de decodificacion configurables: base (greedy no condicionado), fast (greedy con prompt de 60 terminos, snap y guardia de bucle) y precision (por defecto, con Dual Rescorer y guardia de bucle).
- Deteccion de silencio y habla no verbal (SilH del 0,0 % en las pruebas declaradas).
- No soporta tool calling, function calling ni razonamiento multi-paso, al no ser un modelo de lenguaje generativo.

## Casos de uso

- Transcripcion de reuniones y actas corporativas: el sesgo contextual permite cargar un diccionario con nombres de empleados, productos y siglas de la empresa, reduciendo errores en entidades con una precision declarada del 99,8 %.
- Subtitulado de contenido audiovisual multilingue: las marcas de tiempo CTC de 10 ms y el alineamiento de 80 ms facilitan la sincronizacion de subtitulos en 14 idiomas.
- Atencion al cliente por voz: la modalidad precision mantiene un WER del 10,4 % y una tasa de falsos positivos del 0,0 % en trampas negativas, adecuada para transcribir conversaciones con terminos de producto.
- Transcripcion de dominios tecnicos y gaming: los slices en_tech (WER 8,4 %) y en_gaming (WER 12,2 %) muestran un rendimiento solido en jerga especializada.
- Procesamiento de audio en directo (livestream): el modelo fue evaluado con mezclas livestream_mix y mantiene latencia p50 de 526-1014 ms segun modo en NVIDIA L40S.
- Investigacion en ASR multilingue: al ser puramente acustico y estar bajo Apache 2.0, sirve como linea base reproducible para estudiar sesgo contextual sin interferencia de un LLM.
- Despliegue en produccion con vLLM: el tag vllm y la compatibilidad con endpoints indican que puede servirse en infraestructura estandar de inferencia.

## Benchmarks y rendimiento

Resultados declarados por el autor sobre 228 ejecuciones multilingues (clean + livestream_mix) en NVIDIA L40S, checkpoint fusionado recargado:

| Modo / configuracion | WER | CER | U-WER | B-WER | Precision entidad | F1 entidad | Exact-Form | FPR trampa neg. | p50 latencia |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Base congelado baseline_greedy (referencia) | 17,4 % | 7,1 % | 2,2 % | 44,3 % | 100,0 % | 64,8 % | 36,4 % | 0,0 % | 858 ms (L4) |
| base (greedy no condicionado + guardia) | 18,0 % | 7,1 % | 2,3 % | 45,5 % | 100,0 % | 64,5 % | 35,4 % | 0,0 % | 526 ms |
| fast (greedy 60 terminos + snap + guardia) | 14,2 % | 5,7 % | 2,1 % | 35,4 % | 100,0 % | 72,8 % | 57,2 % | 0,0 % | 556 ms |
| precision (por defecto, Dual Rescorer + guardia) | 10,4 % | 4,4 % | 1,9 % | 25,3 % | 99,8 % | 85,2 % | 74,3 % | 0,0 % | 1014 ms |
| precision (delimitador comma) | 10,4 % | 4,5 % | 2,0 % | 25,0 % | 99,8 % | 85,2 % | 74,1 % | 0,0 % | 1021 ms |

Validacion con habla humana real retenida (136 clips, paridad pre-fusion):

| Dataset / idioma | Metrica | Greedy no condicionado | Greedy con prompt de 60 terminos |
|---|---|---:|---:|
| librispeech_test.other (n=40) | WER / EM | 2,73 % / 89,4 % | 2,48 % / 96,8 % |
| fleurs en test (n=12) | WER / EM | 4,17 % / 91,7 % | 3,79 % / 97,2 % |
| fleurs vi test (n=12) | WER / EM | 2,28 % / 82,4 % | 1,71 % / 100,0 % |
| fleurs ja test (n=12) | CER / EM | 3,23 % / 84,6 % | 2,33 % / 89,7 % |
| fleurs ko test (n=12) | WER / EM | 12,57 % / 88,6 % | 14,29 % / 88,6 % |
| fleurs zh test (n=12) | CER / EM | 5,21 % / 91,7 % | 4,27 % / 97,2 % |
| fleurs de test (n=12) | WER / EM | 2,04 % / 97,3 % | 2,04 % / 100,0 % |
| fleurs fr test (n=12) | WER / EM | 5,88 % / 94,3 % | 5,32 % / 97,1 % |
| fleurs es test (n=12) | WER / EM | 2,06 % / 94,6 % | 1,72 % / 97,3 % |

## Requisitos de hardware

- VRAM estimada: 4,34 GB en NVIDIA L40S para el checkpoint en precision nativa, segun la model card.
- GPU recomendadas: NVIDIA L40S (medicion declarada), NVIDIA L4 (referencia de latencia base). Compatible con GPUs de datacenter tipo A100 o H100 por holgura de memoria.
- Cabe en GPU de consumo: con 4,34 GB de VRAM, si cabe en tarjetas consumer con 8 GB o mas (RTX 3060 Ti, 4060 Ti, 4070, 4080, 4090). No se especifican pruebas en estas tarjetas.
- Opciones de despliegue: transformers >= 5.28.0 con cohere_asr_v2 (verificado en 5.28.0.dev0), vLLM (tag vllm) y endpoints compatibles.
- Latencia: p50 de 526 ms (modo base), 556 ms (modo fast) y 1014 ms (modo precision) en L40S; 858 ms para el baseline en L4.
- Throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Notas |
|---|---|---|---|---|---|
| Kiita (2B) | 2.147 M | no disponible | 14 | Apache 2.0 | ASR acustico con sesgo contextual y LoRA fusionado |
| CohereLabs/cohere-transcribe-2.0 | 2.000 M (base) | no disponible | no disponible | no disponible | Modelo base del que deriva Kiita; sin LoRA de sesgo contextual |
| Whisper large-v3 (OpenAI) | ~1.550 M | 30 s de audio | ~99 | MIT | ASR multilingue de referencia; sin sesgo contextual nativo equivalente |
| Otros ASR con sesgo contextual | no disponible | no disponible | no disponible | no disponible | No se dispone de comparativas verificadas en la informacion proporcionada |

## Limitaciones y advertencias

- El slice ja_en_codeswitch presenta un WER del 69,8 % y un B-WER del 205,3 %, lo que indica un rendimiento deficiente en cambios de codigo japones-ingles.
- El slice short_utterance muestra un WER del 27,1 %, con exact-form del 33,3 %, por lo que las locuciones muy cortas son un punto debil.
- En fleurs ko, el prompt de 60 terminos empeora el WER (de 12,57 % a 14,29 %), aunque mantiene el EM; conviene validar el diccionario por idioma.
- El modelo es puramente acustico y no genera texto libre ni razona; no debe usarse para tareas de comprension o generacion.
- Riesgo de alucinacion en entidades fuera del diccionario personalizado, aunque la model card declara FPR del 0,0 % en trampas negativas.
- Requiere transformers >= 5.28.0 (verificado en 5.28.0.dev0), lo que puede no estar disponible en la version estable de PyPI.
- No se documentan sesgos demograficos ni de acento; la validacion se limita a los slices declarados.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base CohereLabs/cohere-transcribe-2.0 debe verificarse por separado.
- Las cifras de benchmarks son declaradas por el autor y no se han replicado de forma independiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/cattworks/kiita-2b
- Modelo base: https://huggingface.co/CohereLabs/cohere-transcribe-2.0
- Dataset de entrenamiento: https://huggingface.co/datasets/google/fleurs
- Repositorio de transformers (requerido >= 5.28.0): https://github.com/huggingface/transformers
- Repositorio de vLLM: no disponible en la informacion proporcionada
- Paper o blog del autor: no disponible en la informacion proporcionada
