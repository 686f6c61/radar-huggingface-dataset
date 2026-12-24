# bleugreen/Muse-Glimmer-1.5-30B-oQ3h

## Resumen

Muse-Glimmer-1.5-30B-oQ3h es una cuantizacion de 3 bits en formato MLX del modelo multimodal meta-models/Muse-Glimmer-1.5-30B, publicada por el usuario bleugreen. No es un modelo entrenado desde cero, sino un checkpoint derivado que reduce el peso del modelo base a 15,89 GiB (17,06 GB) mediante cuantizacion trellis v2 con rotacion Hadamard y retroalimentacion de error Hessiana (block-LDLQ), generada con la herramienta oMLX.

El modelo es relevante porque demuestra que un modelo de 30.000 millones de parametros con codificador de vision puede ejecutarse en memoria unificada de Apple Silicon con un consumo activo de GPU de 12,35 GiB en modo solo texto (15,93 GiB con vision completa), manteniendo una divergencia KL media de 0,0204 frente a los pesos BF16 originales. La cuantizacion combina tiles trellis de 3 a 6 bits por capa, embeddings en 4 bits y `lm_head` en 6 bits.

La ficha se centra en las capacidades verificadas en la model card: inferencia multimodal imagen-texto, decodificacion especulativa opcional con un drafter DFlash-2 y despliegue exclusivo mediante oMLX en hardware Apple. El modelo base declara licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (decoder con vision encoder y projector); detalles internos no disponibles |
| Parametros totales | 30B (segun el nombre del modelo base; recuento no verificado) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Trellis v2 (`omlx_oqh`, tiles t3/t4/t5/t6), affine g64 4-bit (embeddings) y 6-bit (`lm_head`), BF16 en vision encoder y projector |
| Idiomas soportados | no disponible (el imatrix usado se denomina `oqe_code_multilingual`) |
| Licencia | Apache 2.0 |
| Formato de pesos | MLX safetensors (4 shards, 15,89 GiB / 17,06 GB) |

## Arquitectura y entrenamiento

El checkpoint deriva del modelo base meta-models/Muse-Glimmer-1.5-30B y no incluye entrenamiento adicional: la model card solo documenta el proceso de cuantizacion. Se aplico cuantizacion trellis v2 (`omlx_oqh`, formato v2) sobre 416 de 416 lineales del decoder, con 98.295.808 tiles Viterbi y 0 capas omitidas. La asignacion de bits por modulo es: `mlp.down_proj` con 46 tiles t4 y 6 t5; `mlp.gate_proj` y `mlp.up_proj` con 37 t3 y 15 t4; `self_attn.o_proj` con 46 t4 y 6 t5; `self_attn.q_proj` con 52 t4; `self_attn.gate_proj` con 37 t3 y 15 t4; `self_attn.k_proj` con 40 t4 y 12 t5; y `self_attn.v_proj` con 40 t4, 8 t5 y 4 t6.

La cuantizacion emplea rotacion Hadamard y retroalimentacion de error Hessiana block-LDLQ, con un imatrix en streaming de 128 muestras denominado `oqe_code_multilingual`. El desglose de almacenamiento es: MLP 8,612 GiB (54,2%), vision encoder y projector en BF16 3,451 GiB (21,7%, omitibles con el interruptor `skip_vision_encoder`), atencion 1,973 GiB (12,4%), embeddings y `lm_head` 1,722 GiB (10,8%) y normas 0,131 GiB (0,8%). Requiere una build de oMLX con soporte `muse_glimmer` oQh v2 trellis (commit 26033a0b8 del repositorio bleugreen/omlx).

## Capacidades

- Generacion de texto e inferencia multimodal imagen-texto (pipeline `image-text-to-text`).
- Procesamiento de codigo en varios lenguajes: la evaluacion se realizo sobre secuencias de Rust, Python, sistemas ML y sistemas distribuidos.
- Decodificacion especulativa opcional mediante un drafter DFlash-2 con `block_size=8` en modo adaptativo, que eleva el throughput de 54,8 a 152,0 tok/s.
- Modo solo texto con omision del codificador de vision (`skip_vision_encoder`), que reduce la memoria activa de GPU a 12,35 GiB.
- Capacidades conversacionales (etiqueta `conversational` en los metadatos).
- Soporte multilingue: no confirmado; el imatrix se denomina `oqe_code_multilingual`, pero no se detallan idiomas.
- Tool calling, agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.

## Casos de uso

- Asistente de codigo local en Mac con Apple Silicon: el modelo puede generar y completar codigo Rust y Python con 152 tok/s usando DFlash-2, y cabe en 14,09 GiB de memoria activa de GPU, lo que permite mantener un asistente de desarrollo en un portatil sin conexion a la nube.
- Analisis de imagenes y documentos en local: al incluir vision encoder y projector, puede procesar capturas, diagramas o paginas escaneadas y responder preguntas sobre ellas, con 15,93 GiB de memoria activa y 2,05 s de carga.
- Revision de codigo en pipelines offline: con una divergencia KL de 0,0204 frente a BF16 y un 96,0% de acuerdo top-1 (99,0% en Rust, 98,7% en Python), es adecuado para tareas de revision estatica o generacion de parches donde no se requiere el modelo completo en precision nativa.
- Prototipado de agentes multimodales en entornos de desarrollo: la etiqueta `conversational` y el pipeline imagen-texto permiten construir prototipos de chat con entrada visual usando oMLX como servidor local.
- Despliegue en equipos con memoria unificada limitada: el modo solo texto de 12,35 GiB permite ejecutar un modelo de 30B en Macs con 16 GB de memoria unificada, algo inviable con cuantizaciones de 4 bits (14,60 GiB).
- Evaluacion comparativa de tecnicas de cuantizacion: el checkpoint sirve como referencia reproducible para medir el impacto de trellis v2 frente a QAD INT4 en tareas de codigo, gracias a las metricas KL y de acuerdo top-1 publicadas.
- Generacion de texto general en modo conversacional sin vision: con `skip_vision_encoder` se liberan 3,451 GiB, lo que permite dedicar mas memoria a contexto o a un drafter especulativo.

## Benchmarks y rendimiento

Resultados publicados en la model card, medidos en un M5 Ultra con oMLX 0.8.9 frente al checkpoint BF16 base y a Muse-Glimmer-1.5-30B-QAD-INT4-MLX-4bit:

| Metrica | Muse-Glimmer-1.5-30B-oQ3h | Muse-Glimmer-1.5-30B-QAD-INT4 |
|---|---:|---:|
| RAM activa de GPU solo texto | 12,35 GiB | 14,60 GiB |
| RAM activa de GPU VLM completo | 15,93 GiB (carga 2,05 s) | ~18,0 GiB |
| RAM activa solo texto + DFlash-2 | 14,09 GiB | 16,34 GiB |
| KL media frente a BF16 | 0,0204 (1,53x menor) | 0,0312 |
| Acuerdo top-1 frente a BF16 | 96,0% (99,0% Rust, 98,7% Python) | 94,0% |
| Decodificacion mono-stream (M=1) | 54,8 tok/s | 59,0 tok/s |
| Decodificacion mono-stream + DFlash-2 (block=8) | 152,0 tok/s | 228,5 tok/s |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- Almacenamiento: 17,06 GB en disco (4 shards safetensors).
- Memoria activa de GPU: 12,35 GiB en modo solo texto, 15,93 GiB con vision completa y 14,09 GiB en modo solo texto con DFlash-2.
- Hardware verificado: Apple M5 Ultra con oMLX 0.8.9. No hay datos para GPU NVIDIA ni AMD.
- Cabe en equipos Apple Silicon con 16 GB de memoria unificada en modo solo texto; con vision completa se recomienda al menos 24 GB.
- Opciones de despliegue: exclusivamente oMLX (`omlx serve --model-dir ~/models`). No es compatible con vLLM, llama.cpp, Ollama ni TGI por el formato MLX y el requisito de soporte `muse_glimmer` oQh v2 trellis.
- Latencia y throughput: 54,8 tok/s en decodificacion mono-stream y 152,0 tok/s con DFlash-2 (`block_size=8`, modo adaptativo); carga de 2,05 s con vision completa.

## Comparativa con modelos similares

Comparativa con la cuantizacion QAD INT4 del mismo modelo base, unica alternativa documentada:

| Modelo | Cuantizacion | RAM activa solo texto | KL vs BF16 | Throughput + DFlash-2 | Licencia |
|---|---|---:|---:|---:|---|
| Muse-Glimmer-1.5-30B-oQ3h | Trellis v2 3-bit (t3-t6) | 12,35 GiB | 0,0204 | 152,0 tok/s | Apache 2.0 |
| Muse-Glimmer-1.5-30B-QAD-INT4 | INT4 | 14,60 GiB | 0,0312 | 228,5 tok/s | Apache 2.0 |

El modelo oQ3h ocupa 2,25 GiB menos que QAD INT4 y reduce la KL un factor de 1,53, a cambio de un throughput inferior con decodificacion especulativa (152,0 frente a 228,5 tok/s). No se dispone de comparativas con otros modelos de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Dependencia fuerte de oMLX: requiere una build con soporte `muse_glimmer` oQh v2 trellis (formato `omlx_oqh` v2); no es portable a otros runners MLX ni a llama.cpp.
- Exclusivo para Apple Silicon: no hay soporte documentado para GPU NVIDIA, AMD ni CPU.
- Rendimiento inferior con decodificacion especulativa frente a QAD INT4 (152,0 frente a 228,5 tok/s), aunque superior en fidelidad y memoria.
- Riesgo de alucinacion no evaluado: no se publican tasas de alucinacion ni evaluaciones de seguridad.
- Sesgos conocidos: no disponibles.
- Idiomas soportados no confirmados; el imatrix sugiere enfoque en codigo multilingue, pero no hay listado de idiomas.
- Longitud de contexto no especificada, lo que impide garantizar casos de uso con ventanas largas.
- Parametros totales tomados del nombre del modelo (30B) sin recuento verificado, segun advierte la propia ficha de Hugging Face.
- El modelo es un derivado cuantizado; para produccion con maxima fidelidad conviene validar contra el checkpoint BF16 base.
- Licencia Apache 2.0 con un archivo adicional USAGE_POLICY.md que debe revisarse antes de uso comercial.

## Enlaces

- Hugging Face: https://huggingface.co/bleugreen/Muse-Glimmer-1.5-30B-oQ3h
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Repositorio oMLX (bleugreen): https://github.com/bleugreen/omlx
- Commit de construccion: https://github.com/bleugreen/omlx/commit/26033a0b8
- Repositorio oMLX (jundot): https://github.com/jundot/omlx
- Drafter DFlash-2: https://huggingface.co/seudonym/Muse-Glimmer-1.5-30B-QAT-INT4-DFlash2-MLX-4bit
