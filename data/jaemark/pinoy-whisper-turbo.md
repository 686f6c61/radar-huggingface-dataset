# jaemark/pinoy-whisper-turbo

## Resumen

Pinoy Whisper Turbo es un ajuste fino de `openai/whisper-large-v3-turbo` orientado al reconocimiento automático del habla (ASR) en lenguas de Filipinas. Lo publica el usuario `jaemark` y se apoya en grabaciones del Philippine Languages Database, construido por el Digital Signal Processing Laboratory del Institute of Electrical and Electronics Engineering de la Universidad de Filipinas Diliman en el marco del programa ISIP. Cubre ocho lenguas regionales (bikolano, cebuano, hiligaynon, ilokano, kapampangan, pangasinan, tausug y waray-waray) además de filipino e inglés.

El problema que resuelve es la baja cobertura de Whisper en idiomas filipinos de bajos recursos: el modelo original obtiene una tasa de error de palabra (WER) media del 56,45 % en las ocho lenguas regionales evaluadas, y este ajuste la reduce al 25,14 %, lo que supone una disminución del 55 % en el error medio. El mayor salto se da en kapampangan, de 70,49 % a 27,51 %.

Se distribuye ya convertido a CTranslate2 (`model.bin`) para usarse directamente con `faster-whisper` en FP16 sobre GPU NVIDIA, sin necesidad de fusionar adaptadores ni cuantizar. El repositorio ocupa 3,2 GB y el modelo se creó el 28 de diciembre de 2026, sin descargas ni likes registrados en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Whisper), ajuste fino con LoRA/PEFT sobre `openai/whisper-large-v3-turbo` y exportado a CTranslate2 |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (ventana de audio de Whisper: 30 segundos por segmento) |
| Tipos de cuantizacion | FP16 (valor de referencia documentado); el resto de tipos de CTranslate2 no disponibles |
| Idiomas soportados | bik (bikolano), ceb (cebuano), hil (hiligaynon), ilo (ilokano), pam (kapampangan), pag (pangasinan), tsg (tausug), war (waray-waray), fil (filipino), en (ingles) |
| Licencia | no disponible |
| Formato de pesos | CTranslate2 (`model.bin`), safetensors |
| Libreria | ctranslate2 / faster-whisper |
| Tamano del repositorio | 3,2 GB |
| Metrica declarada | WER y CER |

## Arquitectura y entrenamiento

El modelo parte de `openai/whisper-large-v3-turbo`, un transformer encoder-decoder de reconocimiento de voz, y se ha ajustado mediante LoRA y PEFT mientras el repositorio mantiene la relacion `base_model_relation: finetune`. El resultado se convirtio a CTranslate2 para su uso con `faster-whisper`. No se documentan en la informacion disponible el numero de tokens de entrenamiento, la composicion exacta del dataset, ni si se aplicaron tecnicas de RLHF o DPO.

Los datos proceden del Philippine Languages Database, creado por el Digital Signal Processing Laboratory de la UP EEEI dentro del programa Interdisciplinary Signal Processing for Pinoys (ISIP). El conjunto de prueba quedo reservado antes del entrenamiento: 1.457 grabaciones de 100 hablantes leyendo frases en voz alta, con hablantes y frases distintos a los usados para entrenar y para la seleccion del mejor checkpoint. El modelo se entrenó con un unico ajuste de idioma (`language="tl"`) para las nueve lenguas filipinas, y con `language="en"` para el ingles. Los tags del repositorio apuntan a trabajos previos sobre la base de datos (`up-dsp-pld`) y al articulo de LoRA (`arxiv:2106.09685`).

## Capacidades

- Transcripcion de audio a texto en diez idiomas: ocho lenguas regionales filipinas, filipino e ingles.
- Deteccion automatica de idioma mediante `language=None`, o forzado con `language="tl"` para lenguas filipinas y `language="en"` para ingles.
- Generacion de subtitulos con marcas de tiempo (`without_timestamps=False`, lectura de `segment.start`, `segment.end` y `segment.text`), aunque el autor advierte de que la precision temporal no se ha evaluado.
- Salida con `beam_size=5`, `temperature=0.0` y `condition_on_previous_text=False` en el ejemplo documentado, orientada a transcripcion de grabaciones cortas.
- Ejecucion en FP16 sobre GPU NVIDIA sin fusion de adaptadores ni cuantizacion adicional.
- No se documentan tool calling, modo de razonamiento, vision ni audio de entrada mas alla de la transcripcion.

## Casos de uso

- Transcripcion de audiencias, llamadas o entrevistas en lenguas regionales filipinas: el modelo reduce la WER media del 56,45 % al 25,14 % frente a Whisper Turbo, lo que lo hace viables para archivos que antes exigian revision humana casi completa.
- Generacion de subtitulos para medios locales en cebuano, ilokano o hiligaynon: con `without_timestamps=False` se obtienen segmentos con inicio y fin, utiles como base para flujos de postprocesado, siempre con verificacion manual de tiempos.
- Servicios publicos y atencion ciudadana en Filipinas: transcripcion de llamadas en filipino y en la lengua regional del hablante, usando deteccion automatica de idioma.
- Indexado y busqueda de archivos de audio: convertir horas de grabaciones radiofonicas en texto para busqueda posterior, aprovechando la mejora en kapampangan (de 70,49 % a 27,51 % de WER).
- Investigacion linguistica y documentacion de lenguas minoritarias: el modelo sirve de linea base para corpus de tausug, pangasinan o waray-waray, aunque el autor advierte que para tausug y pangasinan solo se evaluaron tres hablantes.
- Integracion en pipelines existentes de `faster-whisper`: al distribuirse en CTranslate2, basta con cambiar la ruta del modelo a la carpeta con `model.bin` y reutilizar el codigo de inferencia ya en produccion.
- Prototipado de asistentes de voz con salida en ingles y filipino: la WER en ingles es del 4,91 % y en filipino del 8,63 %, util para modulos de dictado o transcripcion de soporte.

## Benchmarks y rendimiento

El autor reporta WER y CER sobre el conjunto reservado (1.457 grabaciones, 100 hablantes) comparando el modelo base `openai/whisper-large-v3-turbo` con Pinoy Whisper Turbo.

| Idioma | Grabaciones | Hablantes | WER base (%) | WER Pinoy (%) | CER base (%) | CER Pinoy (%) |
|---|---:|---:|---:|---:|---:|---:|
| Bikolano | 325 | 20 | 42,09 | 19,04 | 10,31 | 4,52 |
| Cebuano | 167 | 13 | 55,54 | 33,63 | 15,30 | 9,25 |
| Hiligaynon | 107 | 9 | 46,84 | 14,01 | 11,85 | 3,06 |
| Ilokano | 161 | 12 | 58,72 | 23,33 | 13,11 | 4,98 |
| Kapampangan | 243 | 17 | 70,49 | 27,51 | 19,36 | 6,96 |
| Pangasinan | 42 | 3 | 62,25 | 32,12 | 17,99 | 9,51 |
| Tausug | 42 | 3 | 60,86 | 31,80 | 15,89 | 6,26 |
| Waray-Waray | 95 | 7 | 54,85 | 19,70 | 12,82 | 5,28 |
| Media de las ocho lenguas | 1.182 | 84 | 56,45 | 25,14 | 14,58 | 6,23 |
| Filipino | 217 | 13 | 12,75 | 8,63 | 5,28 | 2,50 |
| Ingles | 58 | 3 | 6,22 | 4,91 | 3,04 | 2,16 |

La media de las ocho lenguas regionales se pondera por igual, de modo que las 42 grabaciones de tausug pesan lo mismo que las 325 de bikolano. El autor indica que, globalmente, el ajuste elimino 3.801 errores de palabra en las ocho lenguas regionales. No se publican resultados en benchmarks estandar como MMLU, HumanEval o GSM8K, que no aplican a un modelo ASR.

## Requisitos de hardware

- El repositorio pesa 3,2 GB y esta listo para ejecutarse en FP16 sobre GPU NVIDIA sin fusionar adaptadores ni cuantizar. La VRAM necesaria en FP16 no esta documentada explicitamente; por el tamano de pesos debe ser del orden de varios GB mas el margen de activaciones y el buffer de audio.
- Se confirma ejecucion con `device="cuda"` y `compute_type="float16"` mediante `faster-whisper`; no se documentan GPU concretas recomendadas ni versiones minimas de CUDA.
- Al distribuirse en CTranslate2, es desplegable con `faster-whisper` y CTranslate2. No se documentan planes de conversiones a GGUF, Ollama, vLLM ni TGI.
- El ejemplo oficial requiere PyTorch con CUDA y `faster-whisper` instalados, y en Windows recomienda cargar `torch` primero para inicializar las bibliotecas CUDA.
- No se publican datos de latencia ni de throughput.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / audio | Rendimiento en lenguas filipinas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Pinoy Whisper Turbo | no disponible | 30 s por segmento | WER 25,14 % en la media de las ocho lenguas regionales; 8,63 % en filipino | no disponible | CTranslate2 en Hugging Face |
| openai/whisper-large-v3-turbo | no disponible | 30 s por segmento | WER 56,45 % en la media de las ocho lenguas regionales; 12,75 % en filipino | no disponible en la informacion disponible | Hugging Face |
| Otros ASR open source multilingues | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparativa se limita al modelo base porque no hay en la informacion proporcionada otros modelos ajustados a lenguas filipinas ni resultados de terceros.

## Limitaciones y advertencias

- Las muestras de pangasinan, tausug e ingles provienen de solo tres hablantes cada una; el autor advierte de que esos resultados pueden cambiar sustancialmente con otro grupo de hablantes y que la diferencia en ingles es demasiado pequena para asegurar que el modelo sea sistematicamente mejor que el base.
- La licencia no aparece en la informacion disponible, por lo que no se puede confirmar su uso comercial sin consultar el repositorio.
- La precision temporal de los subtitulos no se ha evaluado: las mediciones se hicieron con grabaciones cortas y el autor pide contrastar los tiempos con el audio.
- La WER en cebuano es la mas alta de las ocho lenguas regionales (33,63 %) y en pangasinan y tausug supera el 31 %; en esos casos sigue siendo necesario que un hablante revise la transcripcion.
- El ejemplo recomendado usa `condition_on_previous_text=False`, lo que limita la coherencia entre segmentos en grabaciones largas.
- No se documentan sesgos, datos de alucinacion ni cobertura de acentos o registros concretos distintos del corpus de lectura de frases en voz alta del que proceden las pruebas.
- En produccion conviene activar control de alucinaciones por la naturaleza de los modelos Whisper, aunque el autor no lo menciona de forma especifica para este ajuste.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/jaemark/pinoy-whisper-turbo
- Modelo base: https://huggingface.co/openai/whisper-large-v3-turbo
- Philippine Languages Database (Mozilla Data Collective): https://mozilladatacollective.com/datasets/cmmxhw46c00tqnw07xyr94zjk
- Digital Signal Processing Laboratory, UP EEEI: https://eee.upd.edu.ph/research/research-laboratories/digital-signal-processing-laboratory/
- Programa ISIP (DOST-PCIEERD): https://pcieerd.dost.gov.ph/news/dost-leads-charge-for-natural-language-research-roadmap/
- Articulo sobre la base de datos (SIGUL 2024): https://aclanthology.org/2024.sigul-1.32.pdf
- Articulo de LoRA: https://arxiv.org/abs/2106.09685
- Prof. Rhandley D. Cajote: https://eee.upd.edu.ph/about/faculty/rhandley-cajote/
- Prof. Rowena Cristina L. Guevara: https://eee.upd.edu.ph/empowered-women-of-eeei-dr-rowena-cristina-guevara/
