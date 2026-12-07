# naiss-se/tillsammans

## Resumen

Tillsammans es una release de reconocimiento automatico del habla (ASR) para sueco, publicada por NAISS (National Academic Infrastructure for Supercomputing in Sweden) y acompanada de un informe tecnico. No se trata de un unico modelo entrenado desde cero, sino de un sistema en cascada que combina varios artefactos: una exportacion CTranslate2 de `KBLab/kb-whisper-large` (variante "strict"), un adaptador LoRA de 82 MB sobre `Qwen/Qwen3.5-4B` para reordenacion (reranking), un modelo de embeddings semanticos (`naiss-se/sv-embed-saga-v2`) usado como puerta de escalado, y el ASR ligero `KlangAI/pianissimo-sv` como primer nivel de la cascada rapida.

El objetivo es doble: por un lado, ofrecer la mejor precision posible en sueco combinando modelos heterogeneos con ROVER a nivel de palabra y rescoring con un LLM; por otro, ofrecer un modo rapido que solo escala los fragmentos inciertos. La release esta pensada para reproducibilidad estricta, con licencias abiertas (Apache 2.0 y CC-BY 4.0) y resultados congelados medidos sobre hardware Berzelius (NVIDIA H100).

La relevancia actual reside en que demuestra que una cascada bien disenada con modelos abiertos puede superar al modelo base sin reentrenarlo, evitando el "olvido catastrofico" del fine-tuning directo, y manteniendo un coste de VRAM reducido gracias a la cuantizacion `int8_float16`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Cascada multi-modelo: Whisper (encoder-decoder transformer) exportado a CTranslate2 + FastConformer-TDT (Pianissimo) + LoRA sobre Qwen3.5-4B + embeddings semanticos |
| Parametros totales | No disponible como cifra unica (componentes: kb-whisper-large ~1.55B, pianissimo-sv 0.6B, Qwen3.5-4B, LoRA 21.2M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (Whisper procesa ventanas de 30 s por segmento) |
| Tipos de cuantizacion | `int8_float16` (CTranslate2), `fp16` |
| Idiomas soportados | Sueco (sv) |
| Licencia | Apache 2.0 (release); componentes CC-BY 4.0 (Pianissimo) |
| Formato de pesos | CTranslate2 (faster-whisper), safetensors (LoRA), paquete Python |

## Arquitectura y entrenamiento

El sistema es una cascada de varios niveles. El nivel base es una exportacion CTranslate2 de `KBLab/kb-whisper-large` en revision "strict", ejecutable con faster-whisper en `int8_float16` y `beam=5`. Sobre esa salida se anaden dos mecanismos: un ROVER a nivel de palabra que fusiona hipotesis de Whisper y de `KlangAI/pianissimo-sv` (FastConformer-TDT de 0.6B), y un rescoring con un LLM (ILME + Qwen3.5-4B) apoyado en un adaptador LoRA de rango 16 (21.2M parametros) entrenado sobre 8.988 pares de desacuerdo de ASR en sueco. La puerta de escalado usa `naiss-se/sv-embed-saga-v2` para decidir que fragmentos merecen pasar al nivel caro, con un coste de 0.34-1.11 ms por clip y una tasa de escalado de en torno al 9-11 %.

El enfoque evita el fine-tuning directo del modelo base (que provocaria deriva u olvido) y en su lugar compone modelos congelados. Los datos de evaluacion y entrenamiento citados incluyen `google/fleurs`, `KlangAI/klang-dialects`, `KBLab/rixvox-v2` y `KTH/nst`. El autor reporta resultados congelados sobre Berzelius H100; no se detalla el volumen total de tokens de entrenamiento del LoRA mas alla de los 8.988 pares de desacuerdo.

## Capacidades

- Transcripcion de voz a texto en sueco, con salida por segmentos y marcas de tiempo.
- Modo "sota" (precision primero): cascada completa con ROVER, puerta semantica y reranking LLM.
- Modo "fast" (velocidad primero): cascada conformal que arranca con Pianissimo (~15 ms) y escala solo los clips inciertos.
- Fusion de hipotesis a nivel de palabra (ROVER) entre arquitecturas distintas (Whisper y FastConformer).
- Rescoring con LLM (Qwen3.5-4B + LoRA) sobre pares de desacuerdo.
- Puerta semantica de bajo coste para decidir el escalado por clip.
- CLI (`tillsammans transcribe audio.wav --mode sota|fast`) y paquete Python instalable.
- Salida en JSON opcional para integracion en pipelines.
- No soporta vision, audio mas alla de ASR, ni tool calling; el LLM se usa solo como reranker.

## Casos de uso

- Subtitulado y transcripcion de archivos audiovisuales en sueco: la exportacion CT2 en `int8_float16` permite procesar lotes con `beam=5` a la mitad de VRAM, adecuada para pipelines de postproduccion.
- Transcripcion de reuniones y actas: la cascada "sota" con ROVER y reranking reduce errores en nombres propios y terminologia, util para generar actas automaticas.
- Investigacion linguistica sobre dialectos suecos: el benchmark sobre `KlangAI/klang-dialects` (2.288 % WER en cascada) lo hace apto para corpus dialectales.
- Atencion al cliente con voz: el modo "fast" arranca con Pianissimo (~15 ms) y solo escala clips dudosos, lo que permite latencia baja en conversaciones en tiempo real.
- Generacion de datos de entrenamiento ASR: usar la salida de la cascada como pseudo-etiquetas de alta calidad para otros modelos suecos.
- Evaluacion y reproducibilidad academica: los artefactos y el informe tecnico permiten reproducir los numeros congelados en H100, util para comparativas de investigacion.
- Transcripcion de audio de baja calidad o con ruido: la combinacion de dos arquitecturas distintas (Whisper y FastConformer) aporta robustez mediante la fusion ROVER.

## Benchmarks y rendimiento

Resultados congelados reportados por el autor sobre Berzelius H100:

| Sistema | FLEURS sv WER (CER) | Klang Dialects WER (CER) | Notas |
|---|---|---|---|
| Tillsammans CT2 (`int8_float16`, `beam=5`) | 4.815 % (1.625 %) | 2.347 % (0.913 %) | Mejor FLEURS, media VRAM |
| Tillsammans Cascade (`b5` + SagaV2 + ILME) | 4.945 % (1.708 %) | 2.288 % (0.891 %) | Mejor en dialectos |
| Tillsammans LoRA Cascade (`gate=0.96`) | 4.815 % (1.625 %) | 2.374 % (0.909 %) | Escala ~10 % de clips |
| KBLab/kb-whisper-large (greedy) | 5.166 % (1.652 %) | 2.492 % (0.985 %) | Baseline |
| KlangAI/pianissimo-sv (0.6B) | 6.498 % (2.303 %) | 4.892 % (1.737 %) | 710-737x RTFx |
| Qwen/Qwen3-ASR-1.7B (zero-shot) | 19.467 % (6.473 %) | 26.040 % (10.420 %) | Zero-shot |
| Oracle de 2 modelos (Whisper CT2 union Pianissimo) | 4.042 % | 1.622 % | Techo teorico |

El autor reporta ademas una aceleracion de ~28-40x por clip individual y 400x+ en modo batched para la exportacion CT2.

## Requisitos de hardware

- VRAM estimada: la exportacion CT2 en `int8_float16` ocupa aproximadamente la mitad que el modelo en fp16 (kb-whisper-large ronda los 1.5 GB en int8 frente a ~3 GB en fp16). La cascada completa anade Pianissimo (0.6B) y Qwen3.5-4B para reranking, por lo que el modo "sota" requiere bastante mas memoria que el modo rapido.
- GPU recomendadas: H100 (entorno de referencia, Berzelius); A100 y RTX 4090 son adecuadas para el modo CT2 y para la cascada si se dispone de VRAM suficiente para el LLM.
- Cabe en GPU de consumo: el modo CT2 solo si; la cascada completa con Qwen3.5-4B depende de la VRAM disponible y de la cuantizacion del LLM.
- Despliegue: faster-whisper / CTranslate2 para el ASR; el paquete `tillsammans` con CLI para la cascada; no se documenta integracion con vLLM, TGI, llama.cpp u Ollama para el reranker.
- Latencia y throughput: Pianissimo a 710-737x RTFx; CT2 ~28-40x por clip y 400x+ en batched; puerta semantica de 0.34-1.11 ms por clip.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | FLEURS sv WER | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Tillsammans CT2 | ~1.55B (Whisper) | 30 s/segmento | 4.815 % | Apache 2.0 | Hugging Face |
| KBLab/kb-whisper-large | ~1.55B | 30 s/segmento | 5.166 % | Apache 2.0 | Hugging Face |
| KlangAI/pianissimo-sv | 0.6B | No disponible | 6.498 % | CC-BY 4.0 | Hugging Face |
| Qwen/Qwen3-ASR-1.7B | 1.7B | No disponible | 19.467 % | Apache 2.0 | Hugging Face |

## Limitaciones y advertencias

- Solo sueco: no se ha validado para otros idiomas.
- El modo "sota" depende de varios componentes (Whisper, Pianissimo, embeddings, Qwen3.5-4B) y es sensible a la configuracion de la puerta y del reranker.
- Los numeros congelados se midieron en H100; el rendimiento puede variar en otras GPU o con otras cuantizaciones.
- Riesgo de alucinacion del LLM reranker en pasajes ambiguos; conviene validar la salida en produccion.
- Sesgos: no se documenta analisis de sesgos por acento, edad o genero.
- La licencia Apache 2.0 permite uso comercial, pero Pianissimo es CC-BY 4.0 y exige atribucion; revisar la cadena de licencias de todos los componentes.
- El "oracle ceiling" de 4.042 % FLEURS indica margen de mejora; los resultados actuales no son el limite teorico.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: ecosistema y soporte comunitario limitados.

## Enlaces

- Hugging Face: https://huggingface.co/naiss-se/tillsammans
- Informe tecnico (PDF): https://huggingface.co/naiss-se/tillsammans/blob/main/paper/tillsammans_neurips2026.pdf
- Modelo base ASR: https://huggingface.co/KBLab/kb-whisper-large
- Modelo ligero: https://huggingface.co/KlangAI/pianissimo-sv
- Embeddings semanticos: https://huggingface.co/naiss-se/sv-embed-saga-v2
- LLM reranker: https://huggingface.co/Qwen/Qwen3.5-4B
- Investigacion previa KTH: https://www.diva-portal.org/smash/get/diva2:1701482/FULLTEXT01.pdf
- faster-whisper: https://github.com/SYSTRAN/faster-whisper
