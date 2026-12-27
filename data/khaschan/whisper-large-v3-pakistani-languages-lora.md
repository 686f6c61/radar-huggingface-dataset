# khaschan/whisper-large-v3-pakistani-languages-lora

## Resumen

`whisper-large-v3-pakistani-languages-lora` es un adaptador LoRA (PEFT) sobre `openai/whisper-large-v3` desarrollado por el usuario khaschan. Anade reconocimiento automatico del habla (ASR) para cuatro idiomas de Pakistan y zonas limítrofes —pastun (ps), urdu (ur), balti (bft) y balochi oriental (bgp)— con un unico conjunto de pesos. El adaptador se entrena sobre aproximadamente 50 horas de audio transcrito y se evalua sobre unas 4,3 horas de clips reservados.

El problema que aborda es el bajo rendimiento de Whisper en idiomas de bajos recursos: el modelo base registra errores de palabra del 92,9 % en pastun y del 101,8 % en balti. Con el adaptador, esas cifras bajan al 41,4 % y al 27,7 % respectivamente, y el promedio no ponderado de los cuatro idiomas pasa del 80,9 % al 40,6 % de WER. El repositorio ocupa 0,1 GB y la licencia es Apache 2.0.

Su relevancia radica en que Pakistan tiene mas de 70 idiomas, unos 30 de ellos en riesgo de desaparicion, y estos suelen quedar fuera de las herramientas ASR comerciales. Un adaptador ligero permite acercarse a transcripcion, subtitulado o busqueda de audio en esos idiomas sin reentrenar el modelo base completo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA sobre Whisper large-v3 (transformer encoder-decoder con atencion) |
| Parametros totales | No disponible (adaptador de 0,1 GB; el modelo base whisper-large-v3 tiene unos 1550 M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (Whisper procesa ventanas de 30 s de audio) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Pastun (`ps`), urdu (`ur`), balti (`bft`), balochi oriental (`bgp`) |
| Licencia | Apache 2.0 |
| Formato de pesos | PEFT/safetensors (adaptador LoRA); requiere el modelo base `openai/whisper-large-v3` |

## Arquitectura y entrenamiento

El adaptador aplica LoRA (Low-Rank Adaptation, segun "Low-rank adaptation 2021", arXiv:2106.09685) sobre los pesos de `openai/whisper-large-v3` (referenciado en arXiv:2212.04356). Whisper es un modelo de secuencia a secuencia con encoder y decoder transformer, entrenado originalmente por OpenAI para transcripcion y traduccion multilingue. Al ser un adaptador PEFT, los pesos publicados no contienen el modelo completo: hay que cargar el base y aplicar encima el adaptador.

El entrenamiento se llevo a cabo con aproximadamente 50 horas de habla transcrita en los cuatro idiomas y se valido con unas 4,3 horas de clips reservados. La informacion disponible no detalla la composicion exacta del dataset, si se aplicaron tecnicas de RLHF/DPO (no aplicables de forma habitual en ASR) ni hiperparametros concretos como rango de LoRA, tasa de aprendizaje o epocas. Tampoco se indica si se congelo el encoder o el decoder, ni si hubo aumentacion de datos.

## Capacidades

- Reconocimiento automatico del habla (ASR) para pastun, urdu, balti y balochi oriental.
- Transcripcion en escritura perso-arabe para los cuatro idiomas (el balti historicamente se escribio en escritura tibetana, pero el adaptador trabaja con la perso-arabe actual).
- Un unico adaptador cubre los cuatro idiomas sin cambiar de modelo.
- Hereda las capacidades generales de Whisper large-v3 sobre el modelo base (transcripcion multilingue, deteccion de idioma, timestamps), aunque las metricas publicadas solo cubren los cuatro idiomas objetivo.
- No se documenta soporte de tool calling, function calling, comportamiento de agente ni modo de razonamiento, por tratarse de un modelo ASR y no de un LLM conversacional.

## Casos de uso

- **Transcripcion asistida para periodistas y radios comunitarias**: generar un borrador de transcripcion en pastun o urdu que despues se corrige manualmente; el WER del 41,4 % en pastun y del 21,0 % en urdu hace viable revisar en lugar de teclear desde cero.
- **Archivo y busqueda de patrimonio oral**: convertir entrevistas, historia oral, poesia popular o sermones en texto indexable, especialmente valioso para balti, que apenas cuenta con recursos digitales.
- **Subtitulado y accesibilidad**: producir subtitulos en tiempo casi real para videos en urdu y pastun, mejorando el acceso de personas con discapacidad auditiva.
- **Dictado y entrada de voz**: permitir escribir por voz a usuarios que encuentran dificil teclear en escritura perso-arabe o Nastaliq, sobre todo en urdu.
- **Lineas de informacion local y asistentes de servicios publicos**: base para asistentes de salud, agricultura o administracion en idiomas locales, combinando el adaptador ASR con un LLM posterior que interprete el texto transcrito.
- **Investigacion linguistica**: generacion de corpus textuales a partir de grabaciones para analisis fonetico, lexico o de variantes dialectales en los cuatro idiomas.
- **Prototipado rapido por desarrolladores**: punto de partida de bajo coste (0,1 GB de adaptador) para sistemas de voz en idiomas sin soporte comercial, sin necesitar entrenar un ASR desde cero.

## Benchmarks y rendimiento

Resultados declarados por el autor sobre los clips reservados (WER y CER en %, menor es mejor). La comparacion "antes" corresponde a `openai/whisper-large-v3` sin adaptador y "despues" al mismo modelo con este LoRA, medidos sobre el mismo conjunto.

| Idioma | Codigo | WER antes | WER despues | CER antes | CER despues |
|---|---|---|---|---|---|
| Pastun | `ps` | 92,9 | 41,4 | 41,5 | 14,3 |
| Urdu | `ur` | 24,4 | 21,0 | 8,9 | 6,9 |
| Balti | `bft` | 101,8 | 27,7 | 93,5 | 8,3 |
| Balochi oriental | `bgp` | 104,5 | 72,3 | 62,5 | 36,5 |
| Promedio de los cuatro | — | 80,9 | 40,6 | 51,6 | 16,5 |

El promedio es no ponderado (cada idioma cuenta igual). Estas cifras no estan verificadas de forma independiente ni proceden del model-index con validacion externa; son resultados autoinformados por el autor.

## Requisitos de hardware

- **Adaptador**: 0,1 GB; al ser un LoRA, debe descargarse tambien el modelo base `openai/whisper-large-v3` (unos 1550 M de parametros, aproximadamente 3 GB en fp16).
- **VRAM estimada**: no disponible de forma oficial; de forma orientativa, Whisper large-v3 en fp16 necesita del orden de 6-10 GB de VRAM segun el tamano de lote y la longitud de audio, y menos con cuantizacion de 8 o 4 bits.
- **GPU recomendadas**: no hay recomendaciones publicadas por el autor. El modelo base large-v3 encaja en GPU profesionales (A100, H100, L40S) y en consumer de gama alta como RTX 4090 o RTX 3090; en GPU consumer de gama media conviene usar cuantizacion o reducir el lote.
- **Opciones de despliegue**: la model card no especifica un stack concreto; por tratarse de PEFT sobre Whisper, es cargable mediante la libreria `peft` de Hugging Face y `transformers`, y desplegable con servidores compatibles con Whisper (por ejemplo TGI o vLLM con soporte multimodal/audio, o llama.cpp/whisper.cpp si se convierte a GGUF).
- **Latencia y throughput**: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / audio | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| whisper-large-v3-pakistani-languages-lora | Adaptador 0,1 GB + base (unos 1550 M) | Ventanas de 30 s (Whisper) | LoRA sobre Whisper large-v3 para `ps`, `ur`, `bft`, `bgp` | Apache 2.0 | Hugging Face |
| openai/whisper-large-v3 | Unos 1550 M | Ventanas de 30 s | ASR multilingue generico | Apache 2.0 | Hugging Face |
| Whisper large-v3-turbo | Unos 809 M | Ventanas de 30 s | Variante destilada mas rapida | Apache 2.0 | Hugging Face |
| Alternativas especificas para urdu/pastun | No disponible | No disponible | ASR afinado para esos idiomas | No disponible | No disponible |

No se dispone de datos publicados de otros modelos comparables para los cuatro idiomas concretos, ni de cifras de los benchmark en Whisper large-v3-turbo sobre estos mismos conjuntos.

## Limitaciones y advertencias

- **Balochi oriental sigue siendo debil**: un WER del 72,3 % implica que la transcripcion es poco util sin revision humana; no es adecuado para produccion en ese idioma.
- **Pastun tambien es limitado**: el 41,4 % de WER hace necesaria correccion manual en la mayoria de usos.
- **No sustituye a un transcriptor humano**, tal como advierte el propio autor en la model card.
- **Metricas autoinformadas y no verificadas**: los resultados proceden del autor sobre clips reservados propios; no hay validacion independiente ni detalles de las condiciones de evaluacion (dominio, ruido, acentos, duracion de clips).
- **Dependencia del modelo base**: no es autosuficiente; requiere `openai/whisper-large-v3` y la libreria `peft`, lo que complica despliegues sencillos.
- **Sesgos y cobertura**: las 50 horas de entrenamiento pueden no representar todos los dialectos, acentos ni hablantes; el rendimiento fuera del dominio de los clips de prueba es incierto.
- **Licencia**: Apache 2.0 permite uso comercial, pero no se detallan condiciones adicionales sobre el dataset de entrenamiento.
- **Contexto de audio**: al heredar la arquitectura de Whisper, trabaja con ventanas de 30 s y no con audio largo continuo sin segmentacion previa.

## Enlaces

- Hugging Face: https://huggingface.co/khaschan/whisper-large-v3-pakistani-languages-lora
- Modelo base: https://huggingface.co/openai/whisper-large-v3
- Paper de Whisper: https://arxiv.org/abs/2212.04356
- Paper de LoRA: https://arxiv.org/abs/2106.09685
- Repositorio PEFT: no disponible en la informacion proporcionada
