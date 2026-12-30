# arbo-team/arbo-tstt-id

## Resumen

ARBO TSTT ID es una familia de modelos de reconocimiento automático del habla (ASR) orientada al indonesio y, en sus variantes de mayor tamano, tambien bilingue indonesio-ingles. La desarrolla el equipo ARBO (`arbo-team`) y se distribuye en Hugging Face bajo licencia CC-BY-4.0. Su rasgo diferencial no es solo el modelo en si, sino el formato de despliegue: los pesos se exportan a `.tstt`, un formato pensado para el motor de inferencia `spelabs-ai/tstt`, escrito en C99 puro, sin dependencias externas y con soporte de WebAssembly SIMD128, ARM64 NEON/dotprod/FP16 y x86 AVX2/VNNI/AVX-512.

La familia se organiza en dos niveles. El Tier 1 Tiny emplea una arquitectura Conformer-CTC de 13 millones de parametros, con pesos de entre 13,94 y 14,17 MB en int8, y esta orientado a Android, sistemas embebidos y carga instantanea en navegador. El Tier 2 Accurate usa FastConformer CTC de 114 millones de parametros, con variantes de 62,54-62,83 MB en int4 y de 111,49-111,78 MB en int8 con rowsums, y esta pensado para escritorio, servidor y navegador. El modelo base declarado es `nvidia/parakeet-tdt_ctc-110m` (con `nvidia/stt_en_conformer_ctc_small` como base adicional en los metadatos).

La relevancia actual del proyecto reside en que demuestra ASR en el dispositivo con muy baja huella de memoria (desde 14 MB) y velocidades declaradas de hasta 366,6x tiempo real en la variante bilingue v6 sobre CPU de 4 hilos, lo que permite transcripcion local sin GPU y sin envio de audio a la nube. En el momento de redactar esta ficha el repositorio acumula 350 descargas y 1 like.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Conformer-CTC (Tier 1) y FastConformer-CTC (Tier 2) |
| Parametros totales | 13M (Tier 1 Tiny) / 114M (Tier 2 Accurate) |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible (modelo ASR por clip; no se declara ventana de audio maxima) |
| Tipos de cuantizacion | int8, int8 + rowsums, int4 |
| Idiomas soportados | indonesio (Tier 1 y Tier 2); indonesio + ingles (Tier 2 bilingue) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | `.tstt` (formato propio del motor spelabs-ai/tstt); no se publican safetensors ni GGUF |
| Libreria / runtime | NeMo para entrenamiento; `spelabs-ai/tstt` (C99 y WebAssembly) para inferencia |
| Memoria del repositorio | 1,1 GB |
| Tamano de ficheros | 13,94-14,17 MB (Tiny int8/int8+rowsums); 62,54-62,83 MB (Accurate int4); 111,49-111,78 MB (Accurate int8+rowsums) |
| Metricas evaluadas | WER y CER |

## Arquitectura y entrenamiento

Los modelos Tier 1 son Conformer-CTC de 13 millones de parametros, derivados de `nvidia/stt_en_conformer_ctc_small`. Los Tier 2 son FastConformer-CTC de 114 millones de parametros, derivados de `nvidia/parakeet-tdt_ctc-110m`. En ambos casos la cabeza de reconocimiento es CTC, que emite transcripciones sin decodificador autoregresivo, lo que explica en buena medida el rendimiento en tiempo real sobre CPU. Las variantes v6 anaden un juego de salida con digitos 0-9 en minusculas, mientras que las versiones Tiny v0.3 incorporan mayusculas, puntuacion y digitos.

Los datos de entrenamiento declarados en los metadatos son `speechcolab/gigaspeech2`, `google/fleurs`, `evanarlian/common_voice_11_0_id_filtered`, `boringtaskai/common_voice_13_0_id`, `openslr/librispeech_asr` y `espnet/yodas3`. La model card menciona para la variante bilingue v6 "1M GS2 + polish", es decir, del orden de un millon de horas de GigaSpeech2 mas una fase de refinamiento. No se documenta el uso de RLHF, DPO ni tecnicas de alineacion, algo esperable en un sistema ASR puro. Las horas de datos efectivas de entrenamiento varian segun la version: 718,85 h en v5 y 443,31 h en v4. Tampoco se aportan datos de decodificacion especulativa ni de attention linear.

## Capacidades

- Reconocimiento automatico del habla en indonesio, con soporte adicional de ingles en las variantes bilingues Tier 2.
- Transcripcion en minusculas y con digitos en v6; mayusculas, puntuacion y digitos en las variantes Tiny v0.3.
- Inferencia 100 % en el dispositivo, con ejecucion en navegador mediante WebAssembly SIMD128 y en Android y sistemas embebidos via C99 con NEON y dotprod.
- Optimizacion especifica para CPU x86 con AVX2, AVX-VNNI y AVX-512.
- Cuantizacion int4 e int8 con variante rowsums para CPUs de gama alta x86.
- Seleccion de modelo por perfil de huella y precision: modelos de 14 MB para movil o carga instantanea y de 63 MB o 112 MB para mayor precision.
- Decodificacion CTC; en la variante más precisa se reportan resultados con beam y hotwords ("beam+hw").
- No soporta generacion de texto, razonamiento, codigo, vision, tool calling ni agentes: es un modelo exclusivamente ASR.

## Casos de uso

- Transcripcion offline en Android: con 14 MB de pesos int8, el modelo Tiny puede integrarse en una aplicacion movil para subtitular notas de voz o dictado sin conexion, evitando latencia de red y problemas de privacidad al no salir el audio del dispositivo.
- Subtitulacion en navegador sin servidor: la demo publica client-side y la compatibilidad WebAssembly SIMD128 permiten transcribir audio en una pagina web con coste cero de backend, util para formularios de accesibilidad o transcripcion de reuniones en entornos privados.
- Atencion al cliente en indonesio: las variantes bilingues v6 con salida de digitos permiten transcribir llamadas o mensajes de voz que contienen numeros de pedido, importes o telefonos, con la precision medida sobre el corpus FLEURS de 100 clips.
- Sistemas embebidos y kioscos: con 13,94 MB de huella, el Tier 1 Tiny cabe en dispositivos con memoria muy limitada para comandos de voz o transcripcion de corta duracion en terminales de venta o paneles interactivos.
- Servidores CPU de transcripcion masiva: la variante `arbo-tstt-id-en-accurate-v6.q8rs.tstt` reporta 366,6x tiempo real en 4 hilos de un Ryzen 5 7600, lo que permite procesar lotes de audio archivado en infraestructura sin GPU.
- Doblaje y localizacion de contenido indonesio: el Tier 2 en int8 ofrece la mejor precision declarada en indonesio (9,76 % en el conjunto ID100nd) para generar guiones o subtitulos de video a partir de pistas de audio.
- Analitica de audio bilingue indonesio-ingles: la variante v5 declara el mejor resultado en el conjunto EN200 (3,71 %) sobre 718,85 h, adecuada para contenido mixto donde el hablante alterna ambos idiomas.
- Prototipado rapido en CPU de escritorio: los modelos int4 de 63 MB permiten ejecutar pruebas de ASR en portatiles sin GPU, utiles para evaluar viabilidad antes de desplegar en servidor.

## Benchmarks y rendimiento

La model card incluye resultados en la suite FLEURS ID de 100 clips (1.197,84 s, unos 20 minutos de audio) medidos con 4 hilos de CPU en un AMD Ryzen 5 7600 bajo WSL2 Ubuntu-2, con referencias limpiadas el 26 de diciembre de 2026 tras corregir dos filas corruptas. La tabla completa del README esta truncada en la informacion disponible, por lo que solo se recogen los datos explicitamente legibles:

| Modelo o version | Datos declarados | Resultado |
|---|---|---|
| `arbo-tstt-id-en-accurate-v6.q8rs.tstt` | Tier 2 v6, 1M GS2 + polish | 9,76 % en ID100nd; 366,6x tiempo real |
| `arbo-tstt-id-en-accurate-v5.q8rs.tstt` | 718,85 h | Mejor resultado EN200: 3,71 % |
| `arbo-tstt-id-tiny-v0.3.1.q8.tstt` | Tier 1 Tiny v0.3.1 | Mejor tiny: 28,62 % con puntuacion / 23,87 % normalizado |
| `arbo-tstt-id-tiny-v0.3.1.q8rs.tstt` | Tier 1 Tiny v0.3.1, AVX-VNNI/AVX-512 | 541,6x tiempo real; 27,90 % con beam+hw |
| `arbo-tstt-id-tiny-v0.3.q8rs.tstt` | Tier 1 Tiny v0.3 | 352,6x tiempo real |

No se dispone en la informacion proporcionada de los valores completos de WER y CER por modelo en la tabla FLEURS ID, ni de comparaciones frente a Whisper, MMS o modelos de NeMo de referencia.

## Requisitos de hardware

- VRAM: no aplica; los modelos estan disenados para inferencia en CPU y no se declara requisito de GPU.
- Memoria de proceso: la huella del modelo va de 13,94 MB (Tier 1 Tiny int8) a 111,78 MB (Tier 2 Accurate v6 int8 + rowsums); a ello se suma el buffer de audio y el runtime C99.
- CPU recomendadas: los modelos `q8rs` rinden mejor en x86 con AVX-VNNI o AVX-512; las variantes `q8` estandar estan pensadas para uso general y ARM. En ARM se usan NEON, dotprod y FP16.
- Portatiles y moviles: si, el Tier 1 Tiny cabe en Android y en sistemas embebidos; el Tier 2 int4 de 62,83 MB es el recomendado por el autor para Android y WASM.
- GPU: no es un requisito; no se aportan datos de rendimiento en GPU.
- Opciones de despliegue: motor `spelabs-ai/tstt` en C99 puro y WebAssembly; NeMo para carga y entrenamiento. No se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput declarados: 366,6x tiempo real (Tier 2 v6 q8rs, 4 hilos, Ryzen 5 7600); 541,6x y 352,6x tiempo real en las variantes Tiny v0.3.1 y v0.3 q8rs.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Idiomas | Licencia | Formato / runtime |
|---|---|---|---|---|---|
| arbo-tstt-id Tier 2 v6 | FastConformer CTC | 114M | indonesio + ingles | CC-BY-4.0 | `.tstt`, runtime C99/WASM |
| arbo-tstt-id Tier 1 v0.3.1 | Conformer CTC | 13M | indonesio | CC-BY-4.0 | `.tstt`, runtime C99/WASM |
| nvidia/parakeet-tdt_ctc-110m (modelo base) | NeMo ASR | no disponible | no disponible | no disponible | no disponible |
| nvidia/stt_en_conformer_ctc_small (modelo base) | Conformer CTC | no disponible | ingles | no disponible | no disponible |

No se han proporcionado resultados comparativos frente a otros ASR (por ejemplo, Whisper o MMS) en la informacion disponible, por lo que la comparativa se limita a los modelos base declarados y a los propios niveles de la familia.

## Limitaciones y advertencias

- Cobertura linguistica limitada: solo indonesio, y en los Tier 2 tambien ingles; no hay soporte declarado de otras lenguas, por lo que hablantes con acento indonesio marcado en ingles pueden sufrir caidas de precision.
- Riesgo de alucinacion y de transcripcion erronea en CTC ante audio ruidoso, solapamientos de habla o terminologia fuera del dominio de los datos de entrenamiento (voz tecnica, nombres propios, jerga regional).
- Las variantes anteriores a v6 no emiten digitos por defecto, lo que degrada la transcripcion de numeros, codigos postales o importes si no se elige v6 o Tiny v0.3.
- Licencia CC-BY-4.0: es permitido el uso comercial, pero exige atribucion; conviene revisar tambien los terminos de los datasets de entrenamiento (Common Voice, FLEURS, GigaSpeech2) y del modelo base de NVIDIA, cuya licencia no aparece detallada en la ficha.
- Dependencia de un formato propietario `.tstt`: no hay pesos en safetensors ni GGUF, de modo que el modelo no es directamente utilizable en ecosistemas estandar como Hugging Face Transformers, vLLM o llama.cpp sin conversion previa.
- Los resultados publicados se han medido en un unico hardware (Ryzen 5 7600, 4 hilos, WSL2); el rendimiento en otros entornos puede diferir y no hay datos de servidor con GPU.
- El repositorio tiene una antiguedad corta (creado en diciembre de 2026) y una adopcion muy baja (1 like en el momento de la consulta), lo que aumenta el riesgo de que las rutas de descarga o el soporte del runtime cambien.
- La documentacion de benchmarks esta truncada en la informacion disponible: no se pueden verificar los valores completos de WER y CER de la tabla FLEURS ID.

## Enlaces

- Hugging Face: https://huggingface.co/arbo-team/arbo-tstt-id
- Demo en navegador (WebAssembly, client-side): https://arbo-team.github.io/arbo-tstt-id-demo/
- Codigo y scripts de entrenamiento: https://github.com/ARBO-TEAM/arbo-tstt-id
- Motor de inferencia `.tstt`: https://github.com/spelabs-ai/tstt
- Modelo base parakeet-tdt_ctc-110m: https://huggingface.co/nvidia/parakeet-tdt_ctc-110m
- Modelo base stt_en_conformer_ctc_small: https://huggingface.co/nvidia/stt_en_conformer_ctc_small
- Datasets citados: https://huggingface.co/datasets/speechcolab/gigaspeech2, https://huggingface.co/datasets/google/fleurs, https://huggingface.co/datasets/evanarlian/common_voice_11_0_id_filtered, https://huggingface.co/datasets/boringtaskai/common_voice_13_0_id, https://huggingface.co/datasets/openslr/librispeech_asr, https://huggingface.co/datasets/espnet/yodas3
