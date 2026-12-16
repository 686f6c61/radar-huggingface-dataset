# naiss-se/snabbast-tillsammans-16l

## Resumen

Snabbast Tillsammans 16L es un modelo de reconocimiento automático del habla (ASR) para sueco desarrollado por NAISS, dentro de la familia Tillsammans Swedish Speech Recognition. Se construye a partir de `KBLab/kb-whisper-large` (Apache 2.0): congela el codificador acústico de 32 capas y poda el decodificador a la mitad (de 32 a 16 capas), inicializándolo con capas equiespaciadas `[0, 2, 4, ..., 30]`, y lo destila mediante divergencia KL de logits suaves con codificador compartido en línea (0,85 KL con T=2,0 + 0,15 CE) sobre 252,4 horas de habla sueca con licencia abierta (`KTH/nst` CC0-1.0 y `KBLab/rixvox-v2` CC-BY 4.0).

El modelo resuelve la transcripción de audio en sueco con una latencia reducida: procesa 1 hora de audio en 13,6 segundos sobre una NVIDIA H100 (263,9× RTFx con VAD de Silero y `bs=32`, `beam=5`), y es 2,0× más rápido en latencia de clip único (`bs=1`) que el modelo base de 32 capas. Su relevancia radica en ofrecer una alternativa estrictamente abierta (Apache 2.0) con buen rendimiento en dialectos suecos: 3,926 % WER en Klang Dialects, frente a 4,892 % de `KlangAI/pianissimo-sv` y 12,604 % de `openai/whisper-large-v3-turbo`.

El repositorio incluye pesos estándar de Hugging Face `transformers` en la raíz y pesos CTranslate2 listos para `faster-whisper` en `ct2_fp16/`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Whisper (codificador acústico de 32 capas congelado + decodificador de 16 capas podado y destilado) |
| Parametros totales | 1.123.712.000 (según metadatos del Hub) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | CTranslate2 `int8_float16` (recomendado en `faster-whisper`); pesos `transformers` en `bfloat16` |
| Idiomas soportados | Sueco (`sv`) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (raíz del repo) y CTranslate2 (`ct2_fp16/`) |

## Arquitectura y entrenamiento

El modelo parte de `KBLab/kb-whisper-large` (`revision="strict"`). El codificador acústico de 32 capas se mantiene congelado, mientras que el decodificador se reduce de 32 a 16 capas, inicializadas a partir de las capas pares del decodificador original (`[0, 2, 4, ..., 30]`). El entrenamiento utiliza destilación de conocimiento con divergencia KL de logits suaves en línea sobre el codificador compartido, con una combinación de pérdidas de `0,85 KL(T=2,0) + 0,15 CE`, alcanzando un `KL=0,161` final. El conjunto de destilación son 252,4 horas de habla sueca con licencia abierta: `KTH/nst` (CC0-1.0) y `KBLab/rixvox-v2` (CC-BY 4.0), usando identificadores de token exactos generados por el profesor.

El entrenamiento se realizó en el supercomputador Berzelius de la Universidad de Linköping, financiado por la Knut and Alice Wallenberg Foundation (KAW) y operado por NAISS. El modelo está etiquetado como `whisper-turbo`, `knowledge-distillation`, `ctranslate2` y `faster-whisper`.

## Capacidades

- Reconocimiento automático del habla en sueco (`automatic-speech-recognition`), con soporte para transcripción de audio de formato largo mediante VAD y procesamiento por lotes.
- Inferencia de clip único (`bs=1`) con baja latencia: 44–63× RTFx en H100.
- Inferencia por lotes de formato largo: 263,9× RTFx con VAD de Silero y `bs=32`, `beam=5` (1 hora de audio en 13,6 s).
- Compatibilidad con dos formatos de despliegue: `transformers` (safetensors) y CTranslate2 / `faster-whisper` (`ct2_fp16/`).
- Buen rendimiento en dialectos suecos (Klang Dialects: 3,926 % WER, 1,379 % CER).
- No dispone de capacidades de visión, audio generativo, tool calling, agentes ni razonamiento multi-paso; es un modelo exclusivamente ASR.

## Casos de uso

- Transcripción de podcasts y grabaciones largas: con `BatchedInferencePipeline` de `faster-whisper`, VAD de Silero y `batch_size=32`, el modelo procesa 1 hora de audio en 13,6 s en H100, lo que lo hace adecuado para pipelines de transcripción masiva de contenido en sueco.
- Subtitulado y transcripción en tiempo casi real: la latencia de clip único (`bs=1`) es 2,0× menor que la del modelo base de 32 capas, lo que permite integrarlo en flujos interactivos o de emisión con requisitos de baja latencia.
- Atención al cliente y centros de contacto en sueco: el modelo transcribe conversaciones multi-turno en sueco con buena precisión en dialectos, útil para análisis de calidad y generación de actas.
- Despliegue con VRAM reducida: al tener la mitad de capas en el decodificador, se puede servir en GPUs con menos memoria que el modelo base, usando cuantización `int8_float16` en CTranslate2.
- Procesamiento de archivos de audio de archivo histórico o parlamentario: el conjunto de destilación está sesgado hacia habla parlamentaria y lectura de los años 90, por lo que el modelo rinde especialmente bien en ese tipo de material.
- Integración en pipelines de `transformers`: mediante `pipeline("automatic-speech-recognition")` con `torch_dtype=torch.bfloat16`, se puede incorporar en aplicaciones Python existentes sin cambiar de framework.
- Evaluación comparativa de ASR sueco: sirve como referencia abierta (Apache 2.0) para comparar contra `openai/whisper-large-v3-turbo` y `KlangAI/pianissimo-sv` en tareas de dialectos.

## Benchmarks y rendimiento

Resultados publicados en la model card (NVIDIA H100, NAISS Berzelius):

| Modelo | Capas decodificador | Tiempo para 1 hora | H100 RTFx (`bs=1` / 30m VAD) | FLEURS `sv_se` WER (CER) | Klang Dialects WER (CER) |
|---|---|---|---|---|---|
| `naiss-se/tillsammans` (CT2 `bs=1` / `Snabb` VAD `bs=32`) | 32L | 17,6 s (`Snabb`) | 24–28× / 204,5× | 4,815 % / 4,977 % | 2,288 % / 2,427 % |
| `naiss-se/snabbast-tillsammans-16l` (este modelo) | 16L | 13,6 s | 44–63× / 263,9× | 7,589 % (2,526 %) | 3,926 % (1,379 %) |
| `naiss-se/snabbast-tillsammans-8l` | 8L | 11,1 s | 63–71× / 323,7× | 10,149 % (3,285 %) | 6,278 % (2,041 %) |
| `openai/whisper-large-v3-turbo` (zero-shot) | 4L | 10,6 s | 67–79× / 340,0× | 8,778 % (2,561 %) | 12,604 % (4,456 %) |
| `KlangAI/pianissimo-sv` (0,6B FastConformer-TDT) | TDT | 5,0 s | 710–737× | 6,498 % (2,303 %) | 4,892 % (1,737 %) |

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita en la información proporcionada; el repo ocupa 4,5 GB y el modelo tiene 1.123.712.000 parámetros. Con cuantización `int8_float16` en CTranslate2 el consumo es menor que con pesos `bfloat16` en `transformers`.
- GPU recomendadas: NVIDIA H100 (referencia de los benchmarks publicados, 263,9× RTFx en modo por lotes). No se especifican otras GPU en la información disponible.
- Cabe en GPU de consumo: no disponible; no se han publicado mediciones en RTX 4090 u otras GPU de consumo.
- Opciones de despliegue: `faster-whisper` con CTranslate2 (`ct2_fp16/`, `compute_type="int8_float16"`) y `transformers` con `pipeline("automatic-speech-recognition")` en `torch.bfloat16`.
- Latencia y throughput: 13,6 s para 1 hora de audio en H100 con VAD y `bs=32` (263,9× RTFx); 44–63× RTFx en clip único (`bs=1`); 2,0× más rápido que `kb-whisper-large` de 32 capas en `bs=1`.

## Comparativa con modelos similares

| Modelo | Capas decodificador | FLEURS `sv_se` WER | Klang Dialects WER | Velocidad (H100, 1 hora) | Licencia |
|---|---|---|---|---|---|
| `naiss-se/snabbast-tillsammans-16l` | 16L | 7,589 % | 3,926 % | 13,6 s (263,9× RTFx) | Apache 2.0 |
| `naiss-se/tillsammans` | 32L | 4,815 % | 2,288 % | 17,6 s (204,5× RTFx) | Apache 2.0 |
| `naiss-se/snabbast-tillsammans-8l` | 8L | 10,149 % | 6,278 % | 11,1 s (323,7× RTFx) | Apache 2.0 |
| `openai/whisper-large-v3-turbo` | 4L | 8,778 % | 12,604 % | 10,6 s (340,0× RTFx) | No disponible en la información |
| `KlangAI/pianissimo-sv` | TDT | 6,498 % | 4,892 % | 5,0 s (710–737× RTFx) | No disponible en la información |

El modelo de 16 capas se sitúa entre el de 32 capas (más preciso, más lento) y el de 8 capas (más rápido, menos preciso), y supera claramente a `openai/whisper-large-v3-turbo` en dialectos suecos (3,926 % frente a 12,604 % WER).

## Limitaciones y advertencias

- En cargas de servidor por lotes en H100, el modelo queda por debajo de la frontera empírica velocidad–calidad de `naiss-se/tillsammans` de 32 capas (`Snabb Tillsammans`, 20,8 s/hora, 3,70 % WER medio) y de `KlangAI/pianissimo-sv` (6,4 s/hora, 5,70 % WER medio).
- La evaluación se limita a FLEURS y Klang Dialects; no se ha evaluado en Common Voice 22, EuroSpeech-SV ni SweMedASR clínico.
- La mezcla de destilación está sesgada hacia habla parlamentaria y lectura de los años 90, por lo que el WER en FLEURS (7,589 %) es peor que el del modelo base de 32 capas `kb-whisper-large@strict` (4,815 %).
- Solo soporta sueco (`sv`); no se han publicado capacidades multilingües.
- Riesgo de alucinación y sesgos: no se documentan en la información proporcionada.
- Licencia Apache 2.0: permite uso comercial, pero el modelo deriva de `KBLab/kb-whisper-large` (Apache 2.0) y se entrenó con `KBLab/rixvox-v2` (CC-BY 4.0), por lo que conviene verificar las obligaciones de atribución de los datos CC-BY.
- No se han publicado mediciones de VRAM ni de latencia en GPU de consumo, lo que dificulta planificar despliegues fuera de H100.

## Enlaces

- Hugging Face: https://huggingface.co/naiss-se/snabbast-tillsammans-16l
- Colección Tillsammans Swedish Speech Recognition: https://huggingface.co/collections/naiss-se/tillsammans-swedish-speech-recognition-6b15f0404e5f1f493787fd24
- Modelo base: https://huggingface.co/KBLab/kb-whisper-large
- Informe técnico: https://huggingface.co/naiss-se/tillsammans/blob/main/paper/tillsammans_paper.pdf
- Modelo hermano de 32 capas: https://huggingface.co/naiss-se/tillsammans
- Modelo hermano de 8 capas: https://huggingface.co/naiss-se/snabbast-tillsammans-8l
- Dataset KTH/nst: https://huggingface.co/datasets/KTH/nst
- Dataset KBLab/rixvox-v2: https://huggingface.co/datasets/KBLab/rixvox-v2
