# GetmanY1/wav2vec2-base-12l-fi-471k-finetuned

## Resumen

El modelo `GetmanY1/wav2vec2-base-12l-fi-471k-finetuned` es un sistema de reconocimiento automático del habla (ASR) para finlandés, desarrollado por Yaroslav Getman y colaboradores del grupo de investigación en voz de la Universidad Aalto (equipo de Mikko Kurimo). Se trata de un wav2vec 2.0 Base con encoder Transformer de 12 capas y 95 millones de parámetros, preentrenado de forma auto-supervisada sobre 471.000 horas de audio finlandés y posteriormente ajustado con CTC sobre 4.600 horas de habla transcrita.

El modelo forma parte de una familia más amplia publicada junto al artículo "From 2.1M Hours of Raw Broadcast Audio to Finnish Speech SSL: Confidence Filtering and Architectural Analysis at Scale" (arXiv 2610.13102), que explora cómo escalar el preentrenamiento auto-supervisado monolingüe a partir de 2,1 millones de horas de audio de radiodifusión en bruto. La innovación principal es el uso de un pipeline de filtrado por confianza del ASR (τ = −0,10) para seleccionar las horas efectivas de preentrenamiento, además de VAD y deduplicación basada en transcripciones.

Es relevante porque demuestra que un Transformer de 12 capas y 95M de parámetros, entrenado con datos masivos y filtrado cuidadoso, alcanza un rendimiento competitivo en ASR finlandés frente a arquitecturas más modernas como Conformer o E-Branchformer, con una ventana de contexto de audio de aproximadamente 10 segundos por inferencia. Su licencia Apache 2.0 y su formato safetensors lo hacen directamente desplegable en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | wav2vec 2.0 Base con encoder Transformer (12 capas, dim. 768, FFN 3072) + CNN feature encoder |
| Parametros totales | 94.397.858 (~95M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (audio de entrada a 16 kHz; ventana típica de ~10 s por inferencia) |
| Tipos de cuantizacion | no disponible (pesos safetensors en fp32; cuantización posible vía herramientas externas) |
| Idiomas soportados | finlandés (fi) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (transformers), además de checkpoint original fairseq (`fairseq/checkpoint.pt`) |

## Arquitectura y entrenamiento

La arquitectura sigue el diseño estándar de wav2vec 2.0 Base: un encoder convolucional que transforma la forma de onda de 16 kHz en representaciones latentes, seguido de un encoder Transformer de 12 capas con dimensión de modelo 768 y dimensión feed-forward 3072. El preentrenamiento se realizó durante 125.000 actualizaciones con learning rate 6e-4, procesando unos 3 minutos de audio por GPU en un clúster de 512 GPUs. Los datos de preentrenamiento provienen de 471.000 horas de habla finlandesa: el archivo de radio y televisión de la Agencia Finlandesa de Arte y Cultura (KUVI, antes KAVI), junto con los conjuntos de entrenamiento de Finnish VoxPopuli, el corpus del Parlamento finlandés y Lahjoita puhetta. Las 2,1 millones de horas originales se filtraron mediante VAD, deduplicación basada en transcripciones y filtrado por confianza del ASR con umbral τ = −0,10.

El ajuste fino se hizo con CTC sobre 4.600 horas de habla transcrita (Parlamento finlandés y Lahjoita puhetta) durante 16.000 actualizaciones, con el encoder convolucional congelado, usando 128 GPUs y unos 2,5 minutos de audio por GPU. La entrada es audio mono a 16 kHz con `do_normalize=False`. Los pesos son idénticos a los de `GetmanY1/wav2vec2-base-fi-conf010-filter-finetuned`, correspondiente al modelo τ = −0,10 del ablation de filtrado del paper.

## Capacidades

- Reconocimiento automático del habla (ASR) en finlandés a partir de audio mono a 16 kHz.
- Decodificación CTC con vocabulario de caracteres finlandeses (greedy decoding soportado; decodificación con LM externo no incluida en el repo).
- Manejo de habla espontánea y de radiodifusión (dominios Parlamento, Lahjoita puhetta, KAVI, Common Voice, FLEURS).
- Robustez frente a audio del mundo real gracias al preentrenamiento con 471K horas de audio de radiodifusión filtrado.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso (es un modelo puramente acústico).
- No soporta visión, audio generativo ni thinking mode.
- Capacidad multilingüe limitada: solo finlandés; no se ha entrenado ni evaluado en otros idiomas.

## Casos de uso

- Transcripción de archivos de radiodifusión finlandeses: el modelo está preentrenado sobre audio de radio y TV de KUVI/KAVI y obtiene 24,85 % WER en el conjunto KAVI, por lo que es adecuado para digitalizar y transcribir archivos audiovisuales finlandeses a escala.
- Subtitulado automático de contenido en finlandés: con ~10 s de ventana y 16 kHz de entrada, se puede integrar en pipelines de generación de subtítulos para vídeo bajo demanda o emisiones en directo con baja latencia.
- Transcripción de sesiones parlamentarias: el ajuste fino incluye el corpus del Parlamento finlandés (10,72 % y 8,70 % WER en FP'16 y FP'20), lo que lo hace idóneo para diarización y actas automáticas de debates políticos.
- Análisis de encuestas y entrevistas de campo (Lahjoita puhetta): útil para proyectos de investigación sociolingüística o de salud pública que requieran transcribir grandes volúmenes de habla espontánea finlandesa.
- Asistentes de voz para atención al ciudadano en finlandés: al ser un modelo acústico ligero (95M parámetros), se puede desplegar en servidores modestos para transcripción en tiempo real de llamadas o formularios habilitados por voz.
- Investigación en ASR de bajos recursos: sirve como baseline reproducible (pesos, configs y checkpoint fairseq publicados) para comparar arquitecturas (Transformer vs Conformer vs E-Branchformer) en finlandés.
- Evaluación de calidad de audio y filtrado de datasets: el propio modelo se usó como filtro por confianza (τ = −0,10) en el pipeline de preentrenamiento, por lo que puede reutilizarse para puntuar y filtrar corpus de habla finlandesa.

## Benchmarks y rendimiento

Resultados de WER (%) en test para modelos Base con parámetros equiparables (Tabla III del paper). LP = Lahjoita puhetta, FP = Parlamento finlandés, CV = Common Voice 16.1, KAVI = habla de radiodifusión real.

| Modelo | Params | LP | FP'16 | FP'20 | CV | FLEURS | KAVI |
|---|---|---|---|---|---|---|---|
| Transformer 12 capas (baseline previo, 158K h) | 95,0M | 22,27 | 10,92 | 8,42 | 10,61 | 13,27 | 27,45 |
| **Transformer 12 capas (este modelo)** | 95,0M | 22,28 | 10,72 | 8,70 | 9,74 | 13,02 | 24,85 |
| Transformer 18 capas | 95,1M | 21,33 | 10,64 | 8,66 | 8,99 | 12,71 | 23,91 |
| Conformer 12 capas | 96,7M | 18,89 | 10,08 | 8,07 | 6,46 | 11,20 | 23,71 |
| Conformer 17 capas | 96,5M | **18,50** | 9,83 | 7,94 | **5,69** | **10,56** | 22,71 |
| E-Branchformer 12 capas | 98,4M | 19,14 | 10,10 | **7,80** | 6,91 | 11,53 | 22,89 |
| E-Branchformer 17 capas | 96,6M | 18,80 | **9,54** | 7,85 | 6,19 | 11,09 | **22,44** |

El modelo mejora al baseline previo de 158K horas en CV (9,74 vs 10,61) y KAVI (24,85 vs 27,45), pero queda por detrás de las variantes Conformer y E-Branchformer en LP, CV y FLEURS.

## Requisitos de hardware

- VRAM estimada para inferencia: ~0,4 GB en fp32 (95M parámetros × 4 bytes), ~0,2 GB en fp16, ~0,1 GB en int8. El cuello de botella es el audio de entrada, no los pesos.
- GPU recomendadas: cualquier GPU con ≥2 GB de VRAM es suficiente; A100, H100, RTX 4090, RTX 3090, RTX 2080 o incluso GPUs integradas modernas funcionan sin problema.
- Cabe en cualquier GPU de consumo e incluso en CPU para transcripción offline de audio corto.
- Opciones de despliegue: transformers (`AutoModelForCTC` + `Wav2Vec2Processor`), fairseq (checkpoint original), ONNX Runtime, o servidores de inferencia como TGI/vLLM (soporte ASR limitado; verificar compatibilidad con CTC). Para CPU, `optimum` con ONNX es la vía más eficiente.
- Latencia y throughput estimados: no disponibles en la información proporcionada. Dado el tamaño (95M), se espera throughput alto en GPU (cientos de veces más rápido que tiempo real con batch), pero no se han publicado cifras.

## Comparativa con modelos similares

| Modelo | Params | Contexto (audio) | WER KAVI | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| **Este modelo (Transformer 12 capas, 471K h)** | 95,0M | ~10 s por inferencia | 24,85 | Apache 2.0 | Hugging Face + fairseq |
| Conformer 17 capas (mismo paper) | 96,5M | ~10 s por inferencia | 22,71 | Apache 2.0 (presumible) | Hugging Face (familia del paper) |
| E-Branchformer 17 capas (mismo paper) | 96,6M | ~10 s por inferencia | 22,44 | Apache 2.0 (presumible) | Hugging Face (familia del paper) |
| wav2vec2-base finlandés (baseline 158K h) | 95,0M | ~10 s por inferencia | 27,45 | Apache 2.0 | Hugging Face |

Dentro de la familia del paper, las arquitecturas Conformer y E-Branchformer superan a este Transformer en todos los conjuntos, con diferencias de 1–4 puntos de WER. La ventaja de este modelo es su simplicidad arquitectónica y su compatibilidad directa con el ecosistema transformers/fairseq.

## Limitaciones y advertencias

- Solo reconoce finlandés; no es multilingüe ni traduce.
- Es un modelo acústico CTC: no genera texto libre, no razona, no hace tool calling ni agentes.
- WER significativamente peor que Conformer/E-Branchformer en LP, CV y FLEURS (hasta 3,8 puntos en LP).
- Rendimiento en habla espontánea (LP: 22,28 % WER) notablemente inferior al de habla leída o parlamentaria.
- No incluye modelo de lenguaje externo para decodificación; el WER podría mejorar con un LM finlandés, pero no se proporciona en el repo.
- Riesgo de alucinación acústica: como todo CTC, puede producir transcripciones plausibles pero incorrectas en audio ruidoso o con acentos no representados.
- Sesgos potenciales derivados del corpus: sobrerrepresentación de habla parlamentaria, radiofónica y de donaciones voluntarias (Lahjoita puhetta), con posible infrarepresentación de habla dialectal, infantil o de hablantes no nativos.
- La licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantías sobre el rendimiento en dominios no evaluados.
- El checkpoint fairseq requiere configuración manual del `data` path con `dict.ltr.txt`; no es plug-and-play fuera de transformers.
- No se han publicado cifras de latencia ni throughput, por lo que el dimensionamiento en producción debe medirse empíricamente.

## Enlaces

- Hugging Face: https://huggingface.co/GetmanY1/wav2vec2-base-12l-fi-471k-finetuned
- Modelo base: https://huggingface.co/GetmanY1/wav2vec2-base-12l-fi-471k
- Pesos equivalentes (τ = −0,10): https://huggingface.co/GetmanY1/wav2vec2-base-fi-conf010-filter-finetuned
- Paper: https://arxiv.org/abs/2610.13102
- Código y configs: https://github.com/aalto-speech/large-scale-monolingual-speech-foundation-models
- Perfil del autor: https://huggingface.co/GetmanY1
- LinkedIn del autor: https://www.linkedin.com/in/yaroslav-getman/
- LinkedIn del coautor: https://www.linkedin.com/in/tam%C3%A1s-gr%C3%B3sz-950a049a/
