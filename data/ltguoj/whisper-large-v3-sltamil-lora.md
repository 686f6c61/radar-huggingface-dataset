# ltguoj/whisper-large-v3-sltamil-lora

## Resumen

Whisper Large-v3 Tamil LoRA es un adaptador LoRA (PEFT) publicado por el usuario ltguoj sobre el modelo base `openai/whisper-large-v3` de OpenAI. Su proposito es mejorar el reconocimiento automatico del habla (ASR) en tamil de Sri Lanka, una variante del tamil con caracteristicas foneticas y lexicas propias que el modelo base no cubre de forma optima. El adaptador se entrena sobre el corpus de voz Ezhuna (1.079 enunciados, 5,15 horas) y anade 7,86 millones de parametros entrenables mediante LoRA de rango 16 y alpha 32 aplicado a las proyecciones `q_proj` y `v_proj`.

El modelo resuelve un problema muy concreto: la degradacion del rendimiento de Whisper large-v3 cuando se transcribe tamil de Sri Lanka frente a tamil estandar de India. Los resultados reportados muestran una reduccion del WER del 55,85 % al 38,83 % en el conjunto de test interno de Ezhuna, aunque el efecto sobre otros corpus es mixto. Es relevante porque demuestra una via de bajo coste (adaptadores LoRA de apenas unos megas) para adaptar modelos ASR multilingues de gran tamano a variantes linguisticas y dialectos con pocos datos etiquetados.

Al ser un adaptador y no un modelo completo, su uso exige cargar el modelo base `openai/whisper-large-v3` (aproximadamente 1.550 millones de parametros) junto con los pesos del adaptador. El repositorio incluye los pesos PEFT (`adapter_model.safetensors`), el tokenizer y la configuracion del extractor de caracteristicas a 16 kHz.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Whisper large-v3 (transformer encoder-decoder para ASR) con adaptador LoRA (PEFT) |
| Parametros totales | No disponible (modelo base Whisper large-v3, ~1.550 M; adaptador LoRA de 7,86 M parametros entrenables) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (Whisper large-v3 procesa ventanas de audio de 30 s; max_length de generacion 448 tokens) |
| Tipos de cuantizacion | No disponible (el adaptador se distribuye en safetensors; la cuantizacion depende del modelo base) |
| Idiomas soportados | Tamil (ta), orientado a tamil de Sri Lanka |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT); requiere el modelo base `openai/whisper-large-v3` |
| Libreria | PEFT (compatible con transformers) |
| Configuracion LoRA | Rank 16, alpha 32, modulos `q_proj` y `v_proj` |
| Frecuencia de muestreo | 16 kHz (feature extractor) |

## Arquitectura y entrenamiento

El modelo base es Whisper large-v3, un transformer encoder-decoder disenado para reconocimiento automatico del habla y traduccion de voz, que opera sobre espectrogramas Mel de 80 canales extraidos de audio a 16 kHz. Sobre esa arquitectura se aplico un adaptador LoRA con rango 16 y alpha 32 en las proyecciones de consulta (`q_proj`) y valor (`v_proj`) de los mecanismos de atencion, lo que deja congelados los pesos originales y entrena unicamente 7,86 millones de parametros adicionales.

El entrenamiento se realizo sobre 1.079 enunciados (5,15 horas) del corpus de voz Ezhuna de tamil de Sri Lanka. No se especifican en la informacion disponible el numero total de tokens, la composicion detallada del dataset ni si se emplearon tecnicas de RLHF o DPO (poco habituales en ASR). La innovacion tecnica principal es el propio enfoque de adaptacion parametrizada eficiente: con un corpus muy pequeno se consigue una mejora sustancial en el dominio objetivo sin reentrenar el modelo completo.

## Capacidades

- Transcripcion de voz a texto en tamil (especialmente tamil de Sri Lanka) a partir de audio de 16 kHz.
- Reconocimiento automatico del habla (pipeline `automatic-speech-recognition`).
- Generacion de transcripciones con tokens especiales de idioma (`language="ta"`) y tarea (`task="transcribe"`).
- Capacidad multilingue heredada del modelo base Whisper large-v3 (aunque el adaptador esta especializado en tamil).
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso: es un modelo puramente ASR.
- No incluye modo de vision, audio de salida ni capacidades multimodales mas alla de la entrada de audio.

## Casos de uso

- Transcripcion de audio en tamil de Sri Lanka: el adaptador mejora el WER del modelo base en el dominio Ezhuna (del 55,85 % al 38,83 %), por lo que es adecuado para transcribir grabaciones de hablantes de esta variante.
- Subtitulado y archivado de contenido audiovisual en tamil ceilanes: se puede integrar en un pipeline que extraiga audio a 16 kHz y genere transcripciones para videos, podcasts o entrevistas.
- Atencion al cliente en tamil: transcripcion de llamadas o mensajes de voz para su posterior analisis o indexacion, aprovechando la mejora en precision sobre el modelo base.
- Investigacion linguistica y creacion de corpus: generacion de transcripciones para estudios de dialectologia o para ampliar corpus de tamil de Sri Lanka.
- Accesibilidad: conversion de audio a texto para personas con discapacidad auditiva en comunidades tamil de Sri Lanka.
- Sistemas de busqueda sobre audio: indexacion de grabaciones mediante transcripciones para busqueda por texto en archivos de audio historicos o periodisticos.

## Benchmarks y rendimiento

Resultados de evaluacion reportados en la model card (WER y CER, en porcentaje):

| Dataset | Muestras | WER preentrenado (%) | WER fine-tuned (%) | CER preentrenado (%) | CER fine-tuned (%) |
|---|---:|---:|---:|---:|---:|
| Ezhuna Internal Test | 180 | 55,85 | 38,83 | 12,20 | 7,70 |
| TaLK-Corpus | 1.214 | 87,67 | 88,72 | 52,15 | 45,57 |
| Google FLEURS (`ta_in`) | 582 | 53,74 | 59,49 | 13,89 | 17,86 |
| Autobiography of a Yogi | 6.732 | 43,33 | 43,03 | 8,40 | 8,15 |

Observaciones: la mejora es clara en el test interno de Ezhuna (tanto WER como CER). En TaLK-Corpus el WER empeora ligeramente pero el CER mejora de forma notable. En FLEURS (`ta_in`, tamil de India) ambos empeoran, lo que sugiere sobreajuste al dominio de Sri Lanka. En Autobiography of a Yogi las diferencias son minimas.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo base Whisper large-v3 en fp16 requiere aproximadamente 3-4 GB de VRAM; el adaptador LoRA anade un consumo despreciable (unos pocos MB).
- GPU recomendadas: cualquier GPU con al menos 6-8 GB de VRAM (RTX 3060, RTX 4070, RTX 4090, A100, H100). En fp16 cabe holgadamente en GPUs de consumo.
- Cabe en GPU de consumo: si, en tarjetas con 6 GB o mas de VRAM (por ejemplo RTX 3060 6 GB, RTX 4060 8 GB, RTX 4090 24 GB).
- Opciones de despliegue: transformers + peft (segun el ejemplo de la model card), potencialmente integrable en servidores de inferencia compatibles con Whisper (no se documentan configuraciones especificas para vLLM, llama.cpp, Ollama o TGI en la informacion disponible).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / audio | Rendimiento tamil Sri Lanka | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ltguoj/whisper-large-v3-sltamil-lora | Adaptador 7,86 M sobre base ~1.550 M | Ventanas de 30 s (Whisper) | WER 38,83 % en Ezhuna Internal Test | Apache 2.0 | Hugging Face (31 descargas) |
| openai/whisper-large-v3 (base) | ~1.550 M | Ventanas de 30 s | WER 55,85 % en Ezhuna Internal Test | Apache 2.0 (modelo base de OpenAI) | Hugging Face |
| Whisper large-v3 fine-tuned completo en tamil | ~1.550 M | Ventanas de 30 s | No disponible | Depende del autor | No disponible |

La comparativa directa mas relevante es frente al modelo base, ya que el adaptador esta disenado para mejorarlo en tamil de Sri Lanka. No se dispone de datos de otros adaptadores o modelos competidores especificos para esta variante en la informacion proporcionada.

## Limitaciones y advertencias

- El adaptador se entrena con solo 5,15 horas de audio, por lo que puede sobreajustar al dominio Ezhuna y degradar el rendimiento en otras variantes del tamil (como muestra el empeoramiento en FLEURS `ta_in`).
- Requiere cargar el modelo base `openai/whisper-large-v3` completo; no es un modelo autonomo.
- Riesgo de alucinacion en pasajes de audio con ruido, silencios o habla no tamil, comportamiento heredado de Whisper.
- Limitacion de contexto: Whisper procesa ventanas de 30 segundos; audios mas largos deben segmentarse.
- Licencia Apache 2.0 permite uso comercial, pero conviene revisar tambien las condiciones del modelo base y del corpus de entrenamiento (Ezhuna) si se usa en produccion.
- El numero de descargas (31) y likes (0) indica un modelo poco validado por la comunidad; se recomienda evaluar en el dominio propio antes de desplegarlo.
- No se documentan sesgos especificos ni evaluaciones de robustez frente a acentos o ruido.

## Enlaces

- Hugging Face: https://huggingface.co/ltguoj/whisper-large-v3-sltamil-lora
- Modelo base: https://huggingface.co/openai/whisper-large-v3
- Repositorio PEFT: https://github.com/huggingface/peft
- Documentacion de Whisper en transformers: https://huggingface.co/docs/transformers/model_doc/whisper
