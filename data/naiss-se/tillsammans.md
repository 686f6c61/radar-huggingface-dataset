# naiss-se/tillsammans

## Resumen

Tillsammans ("juntos" en sueco) es una receta de inferencia, un sistema de cascada con gating y un informe tecnico para reconocimiento automatico del habla (ASR) en sueco, publicado por NAISS (National Academic Infrastructure for Supercomputing in Sweden) y evaluado sobre el superordenador Berzelius con GPU NVIDIA H100. No es un modelo entrenado desde cero: combina una exportacion sin entrenamiento a CTranslate2 (`int8_float16`, `beam=5`) de `KBLab/kb-whisper-large` en su revision `strict`, un mecanismo de gating por acuerdo entre arquitecturas con `KlangAI/pianissimo-sv` y `naiss-se/sv-embed-saga-v2`, y un re-ranking opcional mediante ROVER a nivel de palabra y un LoRA de `Qwen/Qwen3.5-4B`.

El objetivo es reducir el WER de ASR en sueco sin reentrenar un modelo acustico de 50.000 horas, manteniendo una licencia estrictamente abierta (Apache 2.0 / CC-BY 4.0). El artefacto principal, la exportacion CTranslate2 de `kb-whisper-large@strict`, alcanza un 4,815 % de WER en FLEURS `sv_se` con la mitad de VRAM que el modelo en PyTorch, y la cascada completa baja el WER medio de cinco benchmarks a 5,181 %.

El repositorio (5,0 GB) incluye la exportacion lista para `faster-whisper`, un LoRA de 82 MB (r=16, 21,2 M de parametros) entrenado sobre 8.988 pares de desacuerdo de ASR en sueco, el paquete Python y CLI `tillsammans` (`tillsammans transcribe audio.wav --mode sota|fast`) y el PDF del informe tecnico con su fuente LaTeX.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Cascada de modelos: Whisper large (encoder-decoder transformer) exportado a CTranslate2 + FastConformer-TDT (Pianissimo) + embeddings semánticos (SagaV2) + LoRA sobre Qwen3.5-4B para re-ranking |
| Parametros totales | No disponible de forma agregada; el componente principal es `kb-whisper-large` (Whisper large, ~1.550 M), `pianissimo-sv` 0,6 B, LoRA de 21,2 M sobre Qwen3.5-4B |
| Parametros activos | No aplica (no es un MoE en el sentido estricto; el titulo menciona "System-Level MoE" como metafora de cascada) |
| Longitud de contexto | No disponible (ventana de audio tipica de Whisper large: 30 s por segmento) |
| Tipos de cuantizacion | `int8_float16` (CTranslate2), `fp16` (PyTorch) |
| Idiomas soportados | Sueco (`sv`) |
| Licencia | Apache 2.0 (componentes CC-BY 4.0 segun la model card) |
| Formato de pesos | CTranslate2 (`ct2_kb_whisper_strict_fp16/`), safetensors, ONNX, LoRA (adaptador PEFT) |

## Arquitectura y entrenamiento

Tillsammans no entrena un modelo acustico nuevo. Su componente base es una exportacion a CTranslate2 de `KBLab/kb-whisper-large` (revision `strict`), un Whisper large ajustado para sueco por KBLab, convertido a `int8_float16` con `beam=5` para `faster-whisper`. Sobre esa salida se aplica un gating por acuerdo entre arquitecturas: se compara la transcripcion de Whisper con la de `KlangAI/pianissimo-sv` (FastConformer-TDT de 0,6 B) usando similitud semantica con `naiss-se/sv-embed-saga-v2` (0,34-1,11 ms por clip), y cuando hay desacuerdo se aplica ROVER a nivel de palabra o re-ranking con un LoRA de Qwen3.5-4B.

El unico componente entrenado es el LoRA de re-ranking: r=16, 21,2 M de parametros, 82 MB, ajustado sobre `Qwen/Qwen3.5-4B` con 8.988 pares de desacuerdo de ASR en sueco. El resto es una receta de inferencia determinista. Los datos de evaluacion y ajuste provienen de `google/fleurs`, `KlangAI/klang-dialects`, `KBLab/rixvox-v2` y `KTH/nst`. No se documenta en la informacion disponible el numero de tokens de entrenamiento del LoRA ni detalles de RLHF/DPO.

## Capacidades

- Reconocimiento automatico del habla en sueco con normalizacion especifica (`jiwer`).
- Transcripcion por lotes y por segmentos de hasta 30 s (ventana estandar de Whisper).
- Gating por acuerdo entre modelos para detectar y corregir desacuerdos.
- Fusion de hipotesis mediante ROVER a nivel de palabra (hasta tres sistemas).
- Re-ranking de transcripciones con un LoRA sobre Qwen3.5-4B.
- Re-scoring con ILME (modelo de lenguaje interno de Whisper).
- Modos de ejecucion `sota` y `fast` mediante CLI.
- Integracion con `faster-whisper` y CTranslate2 para despliegue en produccion.
- No soporta vision, audio mas alla de ASR, ni tool calling.

## Casos de uso

- Transcripcion de reuniones y actas en sueco: la cascada con ROVER reduce el WER en dominios con ruido y dialectos (Klang Dialects 2,288 %), adecuada para generar actas automaticas con revision humana posterior.
- Subtitulado y accesibilidad para medios publicos suecos: la exportacion CTranslate2 `int8_float16` permite procesar horas de audio con la mitad de VRAM que PyTorch, con WER de 3,886 % en Common Voice 22.
- Documentacion clinica asistida: el probe SweMedASR muestra 89,58 % de recall de hechos criticos (43/48) en seis encuentros medico-paciente, util como borrador para el profesional sanitario, nunca como sustituto.
- Investigacion linguistica y corpus parlamentarios: el modelo se evaluo sobre EuroSpeech-SV (1.500 clips, 6,29 h) y NST, por lo que es util para transcripcion masiva de archivos historicos y parlamentarios suecos.
- Sistemas de atencion al cliente con voz en sueco: la CLI y el paquete Python permiten integrar la transcripcion en pipelines de atencion telefonica con `faster-whisper`.
- Benchmarking y evaluacion reproducible de ASR en sueco: el repositorio incluye el informe tecnico, el codigo de evaluacion y los resultados con bootstrap pareado, util para comparar modelos propios frente a la referencia.
- Deteccion de desacuerdos en pipelines de calidad: el gating semantico con SagaV2 marca segmentos dudosos para revision humana en lugar de transcribir a ciegas.

## Benchmarks y rendimiento

Evaluacion sobre Berzelius H100 con normalizacion sueca (`jiwer`):

| Sistema | FLEURS `sv_se` WER (CER) | Klang Dialects WER (CER) | Common Voice 22 (5.441 clips) | NST (2.000) | EuroSpeech-SV (1.500 clips) | Media 5 benchmarks |
|---|---|---|---|---|---|---|
| Tillsammans CT2 (`int8_float16`, `b=5`) | 4,815 % (1,625 %) | 2,347 % (0,913 %) | 3,886 % (1,357 %) | 4,875 % (4,021 %) | 10,012 % (6,739 %) | 5,187 % |
| Tillsammans Cascade (SagaV2 + ROVER/ILME) | 4,945 % (1,708 %) | 2,288 % (0,891 %) | 3,847 % (1,336 %) | 4,856 % (3,982 %) | 9,970 % (6,718 %) | 5,181 % |
| `kb-whisper-large` `strict` PyTorch `b=5` | 4,990 % (1,725 %) | 2,293 % (0,903 %) | no disponible | no disponible | no disponible | no disponible |
| `kb-whisper-large` `default` greedy | 5,166 % (1,652 %) | 2,492 % (0,985 %) | 4,053 % (1,443 %) | 5,479 % (4,760 %) | 10,206 % (6,925 %) | 5,479 % |
| `KlangAI/pianissimo-sv` (0,6 B) | 6,498 % (2,303 %) | 4,892 % (1,737 %) | 4,511 % (1,440 %) | 9,208 % (5,137 %) | 12,385 % (8,500 %) | 7,499 % |
| `Qwen/Qwen3-ASR-1.7B` zero-shot | 19,467 % (6,473 %) | 26,040 % (10,420 %) | no disponible | no disponible | no disponible | no disponible |
| Techo oraculo 2 modelos | 4,042 % | 1,622 % | 2,529 % | 3,188 % | 8,714 % | 4,019 % |

Significancia estadistica (bootstrap pareado de 10.000 remuestreos a nivel de enunciado):
- FLEURS (n=759): `strict@b5` (4,98 ± 0,47 %) supera a `default@b5` (5,17 ± 0,49 %, p=0,022) y a `pianissimo-sv` (6,50 ± 0,55 %, p<0,0001).
- Klang Dialects (n=1.804): ROVER de 3 vias (2,32 ± 0,32 %) supera a `strict@b5` (2,43 ± 0,32 %, p=0,0012).
- Common Voice 22 (n=5.441): CT2 (3,89 ± 0,25 %) supera a `default` (4,05 ± 0,26 %, p=0,0152).
- NST (n=2.000): CT2 (4,88 ± 0,64 %) supera a `default` (5,48 ± 0,69 %, p<0,0001).

Probe clinico SweMedASR (n=6, 48 hechos criticos): Tillsammans 11,207 % WER, 10,437 % CER, 89,58 % recall (43/48); `kb-whisper-large` default 11,782 % WER, 87,50 % recall; `pianissimo-sv` 11,925 % WER, 83,33 % recall. Muestra demasiado pequena para significancia.

## Requisitos de hardware

- VRAM: la exportacion `int8_float16` de `kb-whisper-large` requiere aproximadamente la mitad de VRAM que la version PyTorch en fp16 (la model card indica "half VRAM" sin cifra exacta; en la practica, del orden de 1,5-2 GB para Whisper large en `int8_float16`).
- GPU recomendadas: el benchmark se ejecuto en NVIDIA H100 (Berzelius). Cualquier GPU con soporte CTranslate2 (Ampere o superior) es suficiente para el componente base.
- GPU de consumo: cabe en RTX 3090/4090 y en GPUs con 8 GB o mas; el LoRA de Qwen3.5-4B suma unos 8 GB adicionales en fp16 si se usa el re-ranking.
- Despliegue: CTranslate2 / `faster-whisper`, paquete Python `tillsammans`, CLI `tillsammans transcribe`. No se menciona soporte para vLLM, Ollama ni TGI.
- Latencia y throughput: el gating semantico con SagaV2 tarda 0,34-1,11 ms por clip. No se publican cifras de throughput global ni de latencia por hora de audio en la informacion disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / audio | WER FLEURS `sv_se` | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Tillsammans (CT2, `int8_float16`, `b=5`) | ~1,55 B (Whisper large) + 0,6 B Pianissimo + LoRA 21,2 M | 30 s por segmento | 4,815 % | Apache 2.0 | Hugging Face, repo 5,0 GB |
| `KBLab/kb-whisper-large` (`strict`, PyTorch) | ~1,55 B | 30 s por segmento | 4,990 % | Apache 2.0 | Hugging Face |
| `KlangAI/pianissimo-sv` | 0,6 B (FastConformer-TDT) | No disponible | 6,498 % | No disponible en la informacion | Hugging Face |
| `Qwen/Qwen3-ASR-1.7B` (zero-shot) | 1,7 B | No disponible | 19,467 % | No disponible en la informacion | Hugging Face |

Tillsammans mejora a `kb-whisper-large` en FLEURS y Common Voice con la mitad de VRAM, y a `pianissimo-sv` en todos los benchmarks salvo en el techo oraculo combinado. Frente a Qwen3-ASR-1.7B en zero-shot, la diferencia es de mas de 14 puntos de WER en FLEURS, aunque Qwen no esta especializado en sueco.

## Limitaciones y advertencias

- Solo sueco (`sv`); no hay soporte multilingue documentado.
- El modelo base `kb-whisper-large` se preentreno con mas de 50.000 horas de sueco que incluyen NST y RixVox, por lo que los resultados en `KTH/nst` y EuroSpeech-SV pueden estar inflados por solapamiento de dominio o hablantes.
- El probe clinico SweMedASR tiene n=6; la diferencia de un solo hecho (43/48 frente a 42/48) no es estadisticamente significativa y no debe extrapolarse a produccion clinica.
- Riesgo de alucinacion propio de Whisper en segmentos con silencio o ruido; el gating por acuerdo mitiga pero no elimina el problema.
- El LoRA de re-ranking sobre Qwen3.5-4B anade coste de VRAM y latencia; no se documenta su impacto aislado en el WER.
- La licencia Apache 2.0 cubre el repositorio, pero los modelos base (`kb-whisper-large`, `pianissimo-sv`, `Qwen3.5-4B`, `sv-embed-saga-v2`) tienen sus propias condiciones que deben verificarse antes de uso comercial.
- El titulo menciona "System-Level MoE", pero no es un modelo MoE real: es una cascada de modelos independientes.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta; ecosistema de soporte limitado.

## Enlaces

- Hugging Face: https://huggingface.co/naiss-se/tillsammans
- Modelo base principal: https://huggingface.co/KBLab/kb-whisper-large
- Modelo de gating: https://huggingface.co/KlangAI/pianissimo-sv
- Modelo de re-ranking: https://huggingface.co/Qwen/Qwen3.5-4B
- Modelo de embeddings: https://huggingface.co/naiss-se/sv-embed-saga-v2
- Benchmark clinico SweMedASR: https://github.com/BirgerMoell/swedish-medical-transcription-benchmark
- Datasets citados: https://huggingface.co/datasets/google/fleurs, https://huggingface.co/datasets/KlangAI/klang-dialects, https://huggingface.co/datasets/KBLab/rixvox-v2, https://huggingface.co/datasets/KTH/nst
- Informe tecnico: `paper/tillsammans_paper.pdf` dentro del repositorio de Hugging Face (no se proporciona URL directa en la informacion disponible)
