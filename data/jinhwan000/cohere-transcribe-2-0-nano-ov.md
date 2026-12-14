# jinhwan000/cohere-transcribe-2.0-nano-ov

## Resumen

cohere-transcribe-2.0-nano-ov es una exportación a OpenVINO IR del modelo de reconocimiento automático del habla CohereLabs/cohere-transcribe-2.0-nano (450M de parámetros), desarrollado originalmente por Cohere Labs y convertido por el usuario jinhwan000. Resuelve el problema de ejecutar ASR multilingüe de forma eficiente sobre hardware Intel (CPU, iGPU Arc y GPU Arc dedicadas) sin depender de PyTorch en tiempo de inferencia, manteniendo la fidelidad numérica respecto al modelo original.

La conversión se realiza directamente desde los módulos de PyTorch mediante `openvino.convert_model`, sin paso intermedio por ONNX. El grafo IR contiene únicamente el encoder y un paso de decoder; el bucle greedy, la extracción de log-mel, el chunking de 35 segundos y la decodificación de tokens permanecen en el host a través del procesador de transformers (`CohereAsrV2Processor`, transformers ≥ 5.27).

Es relevante porque ofrece cuatro variantes de pesos (fp16, fp32, int8 y fp32 con cabecera de timestamps por palabra) validadas contra PyTorch fp32 en Intel Arc B580, Intel Arc 130V iGPU y CPU con OpenVINO 2026.5.1, con cifras concretas de VRAM y latencia que permiten planificar despliegues de ASR en producción sobre hardware Intel.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | FastConformer (encoder) + decoder transformer de 4 capas con cross-attention y RoPE |
| Parametros totales | 450M |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | chunking de audio de 35 s; 1.024 posiciones RoPE en encoder y decoder; max_length en meta.json |
| Tipos de cuantizacion | fp16, fp32, INT8_ASYM (NNCF compress_weights, solo MatMul + Embedding; conv en f16, sin cuantizacion de activaciones) |
| Idiomas soportados | ar, de, el, en, es, fr, it, ja, ko, nl, pl, pt, vi, zh (14 idiomas) |
| Licencia | apache-2.0 |
| Formato de pesos | OpenVINO IR (.xml/.bin); procesador y tokenizer en formato transformers |

## Arquitectura y entrenamiento

El modelo base es un sistema ASR con encoder FastConformer que aplica subsampling 8x sobre las features log-mel normalizadas (128 dimensiones de entrada) y produce estados ocultos de 768 dimensiones. El decoder consta de 4 capas con 4 cabezas de self-attention y 8 cabezas de cross-attention, con dimensión de cabeza 128 y vocabulario de 16.384 tokens. La exportación separa el encoder (que además calcula y expone las K/V de cross-attention de cada capa del decoder) del decoder de un solo paso, cuyas K/V de self-attention son entradas y salidas explícitas sin estado interno.

Dos decisiones técnicas destacan en la conversión: las tablas cos/sin de RoPE se materializan en fp32 (1.024 posiciones para encoder y decoder) para evitar errores de fase en ejecución f16, y el encoder construye la máscara de longitud sin división entera, sustituyendo `(L - 1) // 2 + 1` por `stride^k · j < L`, porque en el plugin de CPU de OpenVINO 2026.5.1 la cadena `Divide` + `Floor` se redondea en lugar de truncar y provoca decodificaciones distintas con longitudes pares. La variante `fp32_align/` añade una cabecera de timestamps por palabra (`align.xml`) con salidas `word_timestamp_logits` (B, S, 14965) y `word_boundary_logits` (B, T, 2); el alineamiento forzado CTC y el refinamiento de fronteras quedan en el host. No se dispone de información sobre el dataset de entrenamiento, número de tokens ni si hubo RLHF o DPO.

## Capacidades

- Reconocimiento automático del habla multilingüe en 14 idiomas (árabe, alemán, griego, inglés, español, francés, italiano, japonés, coreano, neerlandés, polaco, portugués, vietnamita y chino).
- Decodificación greedy token a token con gestión explícita de caché K/V en el host.
- Procesamiento de audio en chunks de 35 segundos con chunking gestionado por el procesador.
- Timestamps por palabra mediante la variante `fp32_align/` (cabecera CTC y de fronteras).
- Ejecución en CPU, iGPU Intel Arc y GPU Intel Arc con el mismo IR.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso: es un modelo puramente ASR.
- No dispone de modo thinking, visión ni audio generativo.

## Casos de uso

- Transcripción de call centers: el modelo se ha validado con 39 locuciones cortas de call center en coreano (78 s totales, mediana 1,4 s), lo que lo hace adecuado para transcripción por turnos con latencia mediana de 25 ms en Arc B580 con buckets estáticos.
- Subtitulado y generación de actas multilingües: con soporte de 14 idiomas y timestamps por palabra en la variante `fp32_align/`, se puede alinear el texto transcrito con el audio para generar subtítulos sincronizados.
- Despliegue en equipos de sobremesa con iGPU Intel: la variante int8 (430 MB) o fp16 (848 MB) cabe en un Intel Arc 130V iGPU con 1,3-1,5 GB de VRAM usando un único modelo dinámico alimentado solo con longitudes de bucket.
- Procesamiento por lotes en servidores con CPU: la variante fp32 (1.692 MB) con formas dinámicas y `INFERENCE_PRECISION_HINT=f32` permite transcribir archivos de audio en pipelines sin GPU, manteniendo la fidelidad de referencia.
- Integración en aplicaciones de escritorio o edge: el IR sin dependencia de PyTorch en inferencia y el decodificador greedy de unas 100 líneas (`example.py`) facilitan empaquetar el modelo en aplicaciones nativas.
- Análisis de reuniones y notas de voz: el chunking de 35 s y la ventana de 1.024 posiciones RoPE permiten transcribir segmentos largos concatenando chunks con el procesador de transformers.
- Preprocesado para pipelines de NLP: la salida de transcripción con timestamps puede alimentar sistemas de búsqueda, resumen o análisis de sentimiento sobre audio.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card incluye métricas de latencia y VRAM medidas en Intel Arc B580 con f16 sobre 39 locuciones coreanas (78 s, mediana 1,4 s), sin extracción de features (unos 4 ms adicionales por locución):

| Esquema | VRAM | RTF | Latencia mediana |
|---|---|---|---|
| Buckets estáticos (7 buckets) | 6,7 GB | 0,016 | 25 ms |
| Buckets estáticos (3 buckets: 320, 1024, 3520) | 3,0 GB | 0,017 | 25 ms |
| Padded (un modelo dinámico, longitudes de bucket) | 1,3-1,5 GB | 0,024 | 37 ms |
| Dinámico (longitudes arbitrarias) | 0,9-1,2 GB | 0,030 en segunda pasada | primera pasada 5,1 s para 78 s de audio |

Cada modelo compilado estáticamente mantiene su propia copia de los pesos (unos 0,9 GB por bucket de encoder). En GPU, cada longitud no vista cuesta 0,28-0,44 s en Arc B580 y 0,45-0,67 s en Arc 130V.

## Requisitos de hardware

- VRAM estimada: 0,9-1,2 GB en modo dinámico, 1,3-1,5 GB con padding a buckets, 3,0 GB con 3 buckets estáticos y 6,7 GB con 7 buckets estáticos (Arc B580, f16).
- GPU validadas: Intel Arc B580 (dedicada) e Intel Arc 130V (iGPU). No se han validado GPU NVIDIA ni AMD en la información disponible.
- CPU: validado con OpenVINO 2026.5.1 en fp32 con formas dinámicas; se recomienda dejar el CPU en dinámico y no usar buckets.
- Cabe en iGPU Intel Arc 130V con 1,3-1,5 GB usando el esquema padded.
- Opciones de despliegue: OpenVINO Runtime con `openvino.convert_model`; no es una exportación de optimum-intel ni de OpenVINO GenAI, y `generate` no está en el grafo, por lo que el bucle greedy se ejecuta en el host con `example.py` (unas 100 líneas) y el procesador de transformers ≥ 5.27.
- Latencia y throughput: RTF de 0,016-0,030 en Arc B580 según esquema; latencia mediana de 25-37 ms por locución de 1,4 s.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| cohere-transcribe-2.0-nano-ov | 450M | chunks de 35 s, 1.024 pos. RoPE | 14 | apache-2.0 | OpenVINO IR |
| CohereLabs/cohere-transcribe-2.0-nano (base) | 450M | chunks de 35 s | 14 | apache-2.0 | PyTorch/safetensors |
| cohere-transcribe-2.0-ov (hermano mayor) | no disponible | no disponible | no disponible | apache-2.0 | OpenVINO IR |
| Whisper large-v3 | no disponible en la información | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks que permitan comparar el rendimiento de este modelo con alternativas de la misma categoría.

## Limitaciones y advertencias

- No es una exportación de optimum-intel ni de OpenVINO GenAI: `generate` no está en el grafo y el bucle de decodificación debe implementarse en el host.
- En GPU, alimentar longitudes arbitrarias provoca recompilaciones costosas (0,28-0,67 s por longitud nueva); es necesario usar padding a buckets (128, 320, 640, 1024, 2048, 3008, 3520 frames).
- En CPU con OpenVINO 2026.5.1, la máscara de longitud original tiene un bug de redondeo que afecta a longitudes pares; la exportación lo corrige, pero reexportaciones propias deben verificarlo.
- Cada modelo compilado estáticamente duplica los pesos (unos 0,9 GB por bucket de encoder), lo que limita el número de buckets por memoria.
- La variante `fp32_align/` solo incluye los logits de la cabecera de timestamps; el alineamiento forzado CTC y el refinamiento de fronteras deben implementarse en el host.
- No se dispone de información sobre sesgos, riesgo de alucinación ni limitaciones idiomáticas específicas más allá de los 14 idiomas declarados.
- La licencia apache-2.0 permite uso comercial, pero se recomienda verificar la licencia del modelo base CohereLabs/cohere-transcribe-2.0-nano y de los datos de entrenamiento originales.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validación comunitaria independiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/jinhwan000/cohere-transcribe-2.0-nano-ov
- Modelo base: https://huggingface.co/CohereLabs/cohere-transcribe-2.0-nano
- Hermano mayor: https://huggingface.co/jinhwan000/cohere-transcribe-2.0-ov
- Script de ejemplo incluido en el repo: `example.py` (decodificador greedy de unas 100 líneas)
- OpenVINO: https://docs.openvino.ai
- Transformers (procesador CohereAsrV2Processor): https://huggingface.co/docs/transformers
