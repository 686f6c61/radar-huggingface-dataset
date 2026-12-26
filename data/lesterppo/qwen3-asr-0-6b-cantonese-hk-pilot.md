# lesterppo/Qwen3-ASR-0.6B-Cantonese-HK-pilot

## Resumen

Qwen3-ASR-0.6B-Cantonese-HK-pilot es un ajuste fino de parametros completos del modelo Qwen/Qwen3-ASR-0.6B (revision 5eb14417), publicado por el usuario lesterppo, orientado al reconocimiento automatico de habla (ASR) en cantonés de Hong Kong. El modelo genera chino tradicional de Hong Kong con caracteres coloquiales (係, 喺, 嘅, 咗) y mantiene las palabras inglesas en inglés cuando asi aparecen en los datos de entrenamiento. El problema que aborda es la transcripcion de habla cantonesa coloquial, donde el modelo base tiene un CER del 9,65 % en el conjunto de validacion interna del autor.

Es un piloto deliberadamente acotado: se entreno sobre unas 18,93 horas (15.787 clips, 649 hablantes) de habla cantonesa leida publica, en una GPU Colab T4 gratuita, con licencia Apache-2.0 heredada del modelo base. Su interes radica en que mejora el CER coloquial respecto al modelo stock (9,65 % a 8,71 %) a cambio de degradar ligeramente el habla formal o leida (FLEURS yue_hant_hk: 5,09 % a 7,95 %) y sin mejorar el code-switching cantonés-ingles. Se distribuye en formato transformers y tambien en GGUF cuantizados para llama.cpp, lo que permite ejecutarlo en hardware modesto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | qwen3_asr (transformers), fine-tune de parametros completos sobre Qwen/Qwen3-ASR-0.6B; proyector de audio separado en mmproj para GGUF |
| Parametros totales | ~0,6 B (segun denominacion del modelo base) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF Q8_0, Q6_K, Q4_K_M (y mmproj-Q8_0 obligatorio); pesos nativos en BF16 |
| Idiomas soportados | yue (cantonés, yue-HK), zh, en |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (transformers) y GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3-ASR-0.6B, un modelador ASR multimodal de la familia Qwen3-ASR, y aplica un ajuste fino de parametros completos (sin LoRA) con 8-bit AdamW, FP32 en los pesos, LR 1e-5 con coseno y warmup, batch efectivo 8, una epoca / 1.973 pasos y gradient checkpointing. El autor indica que la ruta FP16 autocast produce overflow y que AdamW estandar no cabe en memoria en una Colab T4, de ahi estas elecciones. Se parcheo un bug de enmascarado de perdida con left-padding del collator de qwen-asr y se verifico la decodificacion de etiquetas antes del entrenamiento.

Los datos suman ~18,93 horas (15.787 clips, 649 hablantes): Common Voice 16.1 cantonés (yue/zh-HK validado) obtenido mediante el espejo CC0 no restringido hon9kon9ize/commonvoice_16_1_bert_vits2, y CanCLID/zoengjyutgaai limitado a ~4 % de las horas (un solo hablante). No se usaron MDCC (licencia firmada) ni el Common Voice oficial con acceso restringido. El filtrado elimino clips fuera de 0,5-20 s y transcripciones con digitos ASCII, desespaciño transcripciones CJK, aplico un tope de repeticion de 3 por frase y 120 por hablante, y mantuvo las frases de entrenamiento disjuntas de todas las de evaluacion. No se entrenaron sesgos de hotwords ni glosarios.

## Capacidades

- Generacion de transcripciones ASR de audio en cantonés de Hong Kong en chino tradicional con caracteres coloquiales (係, 喺, 嘅, 咗).
- Deteccion y generacion de texto en chino (zh) e ingles (en), con indicacion de idioma forzable (`language="Cantonese"`).
- Preservacion de palabras inglesas en ingles cuando aparecen en los datos de entrenamiento (con limitaciones en code-switching).
- Devuelve texto transcrito mediante la API `Qwen3ASRModel` (paquete `qwen-asr`); el objeto resultado expone `.text`.
- No se ha entrenado hotword/context biasing ni glosarios al estilo de Koelony.
- No se reportan capacidades de traduccion, diarizacion, puntuacion, ni razonamiento multi-paso.

## Casos de uso

- Transcripcion de audio cantones de Hong Kong coloquial: el modelo esta afinado especificamente para habla coloquial (CER 8,71 % frente a 9,65 % del stock en el conjunto de prueba interno), por lo que es adecuado para pipelines que ya trabajan con audio en yue-HK y quieren reducir errores en caracteres coloquiales.
- Subtitulado de contenido audiovisual en yue-HK: su salida en chino tradicional con caracteres coloquiales reduce la post-edicion posterior; conviene alimentar audio limpio/leido y aceptar el sesgo hacia habla leida.
- Integracion como modelo ASR ligero en entornos transformadores: 0,6 B de parametros y licencia Apache-2.0 permiten desplegarlo en servicios de transcripcion con la libreria `qwen-asr`, con `max_new_tokens` y control de EOS para evitar bucles.
- Inferencia en CPU o GPU de gama media mediante GGUF: los ficheros Q8_0 (~805 MB), Q6_K (~623 MB) y Q4_K_M (~484 MB), con mmproj-Q8_0 (~214 MB), permiten ejecutar ASR en maquinas con poca VRAM o sin GPU mediante llama.cpp.
- Prototipado y evaluacion investigadora de ASR cantonés: el autor publica codigo de entrenamiento, resultados y notas de reproduccion en GitHub, lo que lo hace util como base reproducible para comparar tecnicas de filtrado y ajuste fino en habla de bajos recursos.
- Preprocesado de datos de voz en cantonés para construir datasets etiquetados: siempre que se anteponga un gate VAD/energia que descarte silencios y ruido estacionario (el modelo puede alucinar texto cantonés plausible en silencio).

## Benchmarks y rendimiento

Decodificacion greedy, `language="Cantonese"` forzado, CER agrupado por clips tras normalizacion NFKC y eliminacion de espacios y puntuacion (sin conversion OpenCC). Los conjuntos de prueba son disjuntos por frase del entrenamiento.

| Conjunto de prueba | n | Qwen3-ASR-0.6B stock | Este modelo |
|---|---|---|---|
| Held-out coloquial (Common Voice yue) | 160 | 9,65 % | 8,71 % |
| Subconjunto code-switching del anterior | 20 | 18,44 % | 18,99 % (sin mejora) |
| FLEURS yue_hant_hk validacion (control de olvido) | 32 | 5,09 % | 7,95 % |

Clips marcados en chino simplificado: 0/160 en el conjunto coloquial.

Verificacion GGUF sobre 5 clips coloquiales held-out (incluidos clips code-switched con "GitHub", "email" y "Deep Speech"): transcripciones Q8_0 identicas al modelo BF16 en 5/5 clips; Q6_K en 4/5 (una variante de caracter, 稱為 frente a 稱爲); CER agrupado en esos 5 clips del 16,49 % para BF16 y Q8_0.

## Requisitos de hardware

- VRAM estimada: muy baja. El modelo es de ~0,6 B de parametros; en BF16 ocupa del orden de decenas de MB a algo mas de 1 GB incluyendo el codificador de audio y el proyector (no se detalla el desglose en la informacion disponible).
- Almacenamiento en disco segun cuantizacion GGUF: Q8_0 804.755.840 B, Q6_K 622.735.744 B, Q4_K_M 484.222.336 B, mmproj-Q8_0 214.392.928 B (requerido con cualquiera de los tres).
- Cabe ampliamente en GPUs de consumo (RTX 3060, RTX 4090, etc.) y en CPU via llama.cpp; el entrenamiento se realizo en una Colab T4 gratuita con gradient checkpointing, 8-bit AdamW y pesos FP32.
- Opciones de despliegue: `qwen-asr` (libreria transformers) con `dtype=torch.bfloat16`, `device_map="cuda:0"`, `max_new_tokens=256`; llama.cpp (commit 336d459 para la conversion de Qwen3ASRForConditionalGeneration) con los ficheros GGUF y el mmproj; endpoints compatibles segun los tags del repositorio.
- Latencia y throughput: no disponibles. Nota operativa: `generation_config.json` fija `eos_token_id: [151643, 151645]`; usar solo uno puede provocar que la generacion entre en bucle hasta el limite de tokens.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento relevante | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este modelo (lesterppo/Qwen3-ASR-0.6B-Cantonese-HK-pilot) | ~0,6 B | no disponible | CER coloquial 8,71 % (n=160, test propio); FLEURS yue_hant_hk 7,95 % | Apache-2.0 | HF (transformers + GGUF) |
| Qwen/Qwen3-ASR-0.6B (base) | ~0,6 B | no disponible | CER coloquial 9,65 %; FLEURS yue_hant_hk 5,09 % | Apache-2.0 | HF |
| koelony/Qwen3-ASR-0.6B-Cantonese-HK | ~0,6 B | no disponible | FLEURS yue_hant_hk 5,70 %; Common Voice yue 5,12 %; MDCC 3,29 %; MCE 6,98 % (test sets y normalizacion distintos, no directamente comparables) | no disponible en la informacion suministrada | HF |

El autor advierte explicitamente de que las cifras de Koelony corresponden a conjuntos de prueba y normalizaciones diferentes y no reclama paridad con ese modelo, entrenado con multiples corpus (MDCC, LegCo, MCE).

## Limitaciones y advertencias

- Code-switching no mejorado: 18,44 % a 18,99 % CER en n=20; por ejemplo, "GitHub" puede transcribirse como 結合, por falta de mezcla cantonés-ingles natural en los datos de habla leida.
- Olvido de habla formal o leida: FLEURS yue_hant_hk empeora de 5,09 % a 7,95 %. Otros idiomas no se evaluaron y probablemente esten degradados frente al modelo multilingue original.
- Sesgo hacia habla leida y con guion: los datos son mayoritariamente habla leida inducida, no conversacion espontanea, audio ruidoso ni habla en campo lejano.
- Alucinacion en silencio: igual que el modelo stock, puede generar texto cantonés plausible sobre silencio o ruido estacionario; es obligatorio emparejar la inferencia con un gate VAD o de energia.
- Sin sesgo de hotwords ni glosarios: no se entreno esta funcion, a diferencia del modelo de Koelony.
- Restricciones de licencia: Apache-2.0 siguiendo al modelo base; los datos de entrenamiento son CC0 (Common Voice y CanCLID zoengjyutgaai en el espejo indicado). Sin afiliacion ni respaldo por parte de Koelony, CanCLID ni el equipo Qwen.
- Advertencia de produccion: revisar `generation_config.json` (ambos EOS ids) para evitar bucles de generacion hasta `max_new_tokens`.

## Enlaces

- Hugging Face: https://huggingface.co/lesterppo/Qwen3-ASR-0.6B-Cantonese-HK-pilot
- Modelo base: https://huggingface.co/Qwen/Qwen3-ASR-0.6B
- Modelo comparable de Koelony: https://huggingface.co/koelony/Qwen3-ASR-0.6B-Cantonese-HK
- Codigo de entrenamiento, resultados y notas de reproduccion: https://github.com/lesterppo/qwen3-asr-cantonese-hk-pilot
- Espejo CC0 de Common Voice 16.1: https://huggingface.co/hon9kon9ize/commonvoice_16_1_bert_vits2
