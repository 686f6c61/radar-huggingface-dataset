# ltguoj/whisper-large-v3-sltamil-lora

## Resumen

`ltguoj/whisper-large-v3-sltamil-lora` es un adaptador LoRA (PEFT) sobre el modelo base `openai/whisper-large-v3`, desarrollado por el Language Technology Group de la Universidad de Jaffna (Sri Lanka) para reconocimiento automatico del habla (ASR) en tamil de Sri Lanka. El modelo aborda la baja disponibilidad de sistemas ASR precisos para variantes regionales del tamil, un idioma con recursos limitados en comparacion con lenguas de altos recursos.

Tecnicamente, se trata de un adaptador de bajo rango con `r=16`, `lora_alpha=32` y `lora_dropout=0.05`, aplicado sobre las proyecciones `q_proj` y `v_proj` del transformer Whisper, con 7.864.320 parametros entrenables (0,51 % del total del modelo base). El modelo base `whisper-large-v3` tiene aproximadamente 1.550 millones de parametros y una ventana de contexto de audio de 30 segundos por segmento.

Su relevancia radica en que demuestra una mejora sustancial en WER sobre el conjunto de test interno (de 55,85 % a 38,83 %) y en CER en todos los conjuntos evaluados, incluyendo corpus externos regionales como TaLK-Corpus, con un coste de entrenamiento minimo gracias a la adaptacion LoRA.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Whisper large-v3) con adaptador LoRA (PEFT) |
| Parametros totales | ~1.550 millones (modelo base) + 7.864.320 parametros entrenables del adaptador (0,51 %) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 30 segundos de audio por segmento (ventana estandar de Whisper); `max_length=448` tokens de salida |
| Tipos de cuantizacion | No disponible (el adaptador se distribuye en safetensors; el modelo base soporta fp16/fp32 y cuantizaciones estandar de Whisper) |
| Idiomas soportados | Tamil (`ta`), con enfasis en tamil de Sri Lanka |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (adaptador PEFT); requiere el modelo base `openai/whisper-large-v3` |

## Arquitectura y entrenamiento

El adaptador se aplica sobre `openai/whisper-large-v3`, un transformer encoder-decoder disenado para ASR y traduccion de voz, con un encoder convolucional seguido de bloques de atencion y un decoder autorregresivo. La adaptacion emplea LoRA con rango 16, `lora_alpha=32`, `lora_dropout=0.05` y modulos objetivo `q_proj` y `v_proj`, congelando el resto de los pesos del modelo base.

El entrenamiento se realizo sobre un corpus derivado de Ezhuna con 1.079 enunciados de entrenamiento (5,15 horas) y 200 de validacion (0,93 horas), particionados de forma disjunta por fuente. La configuracion incluye tasa de aprendizaje 1e-4, optimizador AdamW, 5 % de warmup, batch efectivo de 8 y semilla aleatoria 42. No se indica en la informacion disponible si hubo etapas de RLHF o DPO, ni el numero total de tokens de audio procesados.

## Capacidades

- Reconocimiento automatico del habla (ASR) en tamil de Sri Lanka, con transcripcion de audio a texto.
- Transcripcion de audio de hasta 30 segundos por segmento (ventana estandar de Whisper).
- Soporte de la tarea `transcribe` de Whisper con el token de idioma `ta`.
- Capacidad multilingue heredada del modelo base Whisper large-v3, aunque el adaptador esta especializado en tamil.
- No se documentan capacidades de tool calling, function calling, agentes ni razonamiento multi-paso, al ser un modelo de ASR.
- No se documentan capacidades de vision, audio generativo ni modo de razonamiento explicito.

## Casos de uso

- Transcripcion de reuniones y entrevistas en tamil de Sri Lanka: el modelo puede convertir grabaciones de audio en texto con una mejora de CER del 12,20 % al 7,70 % respecto al modelo base en el conjunto interno, lo que lo hace adecuado para actas y documentacion administrativa.
- Subtitulado y transcripcion de contenido audiovisual regional: con 30 segundos de ventana por segmento y soporte del token de idioma `ta`, puede integrarse en pipelines de generacion de subtitulos para medios en tamil.
- Atencion al ciudadano y servicios publicos: el adaptador permite transcribir llamadas o mensajes de voz en tamil de Sri Lanka para su posterior procesamiento, con una licencia Apache 2.0 que facilita su despliegue institucional.
- Investigacion linguistica y creacion de corpus: el modelo puede usarse para transcribir grabaciones de campo y alimentar corpus de tamil de Sri Lanka, aprovechando su mejora en CER en corpus externos como TaLK-Corpus (de 52,15 % a 45,57 %).
- Accesibilidad y dictado por voz: integracion en aplicaciones de dictado o lectores de pantalla para hablantes de tamil de Sri Lanka, con un coste de inferencia reducido al cargar solo el adaptador sobre el modelo base.
- Transcripcion de audiolibros y contenido largo: el modelo se evaluo sobre el audiolibro "Autobiography of a Yogi" (6.732 clips, 10,15 horas) con CER de 8,15 %, lo que respalda su uso en pipelines de transcripcion por lotes.
- Evaluacion comparativa de ASR en lenguas de bajos recursos: sirve como referencia reproducible (semilla 42, configuracion documentada) para estudios de adaptacion LoRA en variantes regionales del tamil.

## Benchmarks y rendimiento

| Dataset | Split / Muestras | WER preentrenado (%) | WER fine-tuned (%) | CER preentrenado (%) | CER fine-tuned (%) |
|---|---|---|---|---|---|
| Ezhuna Internal Test | Held-out (180 clips, 0,85 h) | 55,85 | 38,83 | 12,20 | 7,70 |
| TaLK-Corpus | Externo regional (1.214 clips, 22 distritos) | 87,67 | 88,72 | 52,15 | 45,57 |
| Google FLEURS (`ta_in`) | Externo (582 clips <= 30 s) | 53,74 | 59,49 | 13,89 | 17,86 |
| Autobiography of a Yogi | Audiolibro externo (6.732 clips, 10,15 h) | 43,33 | 43,03 | 8,40 | 8,15 |

Los resultados muestran mejora en CER en los cuatro conjuntos y mejora en WER en el conjunto interno y en el audiolibro, con un empeoramiento de WER en TaLK-Corpus y FLEURS `ta_in`, lo que sugiere un cierto sobreajuste a la variante de Sri Lanka frente a otras variantes del tamil.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 3-4 GB en fp16 para el modelo base Whisper large-v3 (~1,55 B parametros) mas el adaptador LoRA (7,86 M parametros, despreciable). En cuantizacion de 8 bits o 4 bits puede reducirse a 1-2 GB.
- GPU recomendadas: NVIDIA A100, H100 o L40S para despliegue de alto rendimiento; RTX 4090 o RTX 3090 para inferencia individual.
- Cabe en GPU de consumo: si, en tarjetas con 6 GB o mas de VRAM (RTX 3060, RTX 4060 Ti, RTX 4090) en fp16; en cuantizacion de 8 bits puede caber en GPUs de 4 GB.
- Opciones de despliegue: transformers con PEFT (`PeftModel.from_pretrained`), vLLM (soporte de Whisper en versiones recientes), Hugging Face TGI, y conversiones a CTranslate2/faster-whisper si se fusiona el adaptador con el modelo base. No se documenta soporte directo en llama.cpp ni Ollama.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | WER / CER relevante | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `ltguoj/whisper-large-v3-sltamil-lora` | ~1,55 B + 7,86 M LoRA | 30 s de audio | WER 38,83 % / CER 7,70 % (Ezhuna); CER 45,57 % (TaLK) | Apache 2.0 | Hugging Face (adaptador PEFT) |
| `openai/whisper-large-v3` (base) | ~1,55 B | 30 s de audio | WER 55,85 % / CER 12,20 % (Ezhuna) | Apache 2.0 | Hugging Face |
| `openai/whisper-large-v3-turbo` | ~809 M | 30 s de audio | No disponible en la informacion | Apache 2.0 | Hugging Face |
| `ai4bharat/indicwhisper` (variantes tamil) | No disponible | 30 s de audio | No disponible en la informacion | No disponible | Hugging Face |

La principal ventaja diferencial del adaptador es la mejora especifica en tamil de Sri Lanka frente al Whisper large-v3 base, con un coste de almacenamiento y entrenamiento minimo (adaptador de ~7,86 M parametros entrenables). Frente a alternativas como IndicWhisper, no hay datos comparativos directos en la informacion disponible.

## Limitaciones y advertencias

- El adaptador se entreno con solo 5,15 horas de audio (1.079 enunciados), lo que limita la cobertura de acentos, dominios y condiciones acusticas.
- Empeoramiento de WER en TaLK-Corpus (87,67 % a 88,72 %) y en Google FLEURS `ta_in` (53,74 % a 59,49 %), lo que indica posible sobreajuste a la variante de Sri Lanka y menor generalizacion a otras variantes del tamil.
- La ventana de audio es de 30 segundos por segmento; audios mas largos requieren segmentacion previa, con riesgo de cortes en palabras.
- Riesgo de alucinacion inherente a los modelos Whisper en segmentos con ruido, silencios o audio no vocal.
- El modelo esta especializado en tamil; su uso en otros idiomas no esta garantizado y no se evaluo.
- Requiere cargar el modelo base `openai/whisper-large-v3` ademas del adaptador, por lo que el despliegue no es autocontenido en un unico repositorio.
- La licencia Apache 2.0 permite uso comercial, pero se recomienda revisar las condiciones del modelo base y de los corpus de entrenamiento (Ezhuna) para usos derivados.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, sin validacion comunitaria extensa.

## Enlaces

- Hugging Face: https://huggingface.co/ltguoj/whisper-large-v3-sltamil-lora
- Modelo base: https://huggingface.co/openai/whisper-large-v3
- Repositorio PEFT: https://github.com/huggingface/peft
- Documentacion de Whisper en transformers: https://huggingface.co/docs/transformers/model_doc/whisper
- No se proporcionaron enlaces adicionales (papers, blogs, demos) en la informacion disponible.
