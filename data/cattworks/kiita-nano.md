# cattworks/kiita-nano

## Resumen

Kiita Nano (450M) es un modelo de reconocimiento automatico del habla (ASR) multilingue desarrollado por cattworks, un fine-tune del modelo base CohereLabs/cohere-transcribe-2.0-nano. Se trata de un modelo puramente acustico, sin LLM externo de traduccion ni modulo de reconocimiento de entidades, que incorpora una tecnica de sesgo contextual mediante diccionario personalizado a traves de la etiqueta de inicio de contexto. El modelo resuelve el problema de la transcripcion precisa de entidades poco frecuentes (nombres propios, terminos tecnicos, jerga de videojuegos) sin sacrificar el rendimiento general en habla limpia.

La innovacion principal es la fusion de un adaptador LoRA de rango 24 (denominado Memory v2) directamente en el checkpoint, eliminando la sobrecarga en inferencia. El modelo conserva el encoder y la cabeza de alineamiento bit a bit respecto al modelo base, con marcas de tiempo y alineamiento forzado CTC identicos. Soporta 14 idiomas nativos y esta publicado bajo licencia Apache 2.0, lo que permite uso comercial sin restricciones adicionales.

Con 455.985.527 parametros y un tamano de repositorio de 0,9 GB, Kiita Nano se posiciona como una opcion ligera para despliegue en produccion con vLLM y transformers, con precision nativa BF16/F32 sin cuantizacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer acustico (derivado de Cohere transcribe 2.0 nano), sin LLM externo |
| Parametros totales | 455.985.527 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | No cuantizado en origen (BF16, F32, I64); cuantizacion posterior no documentada |
| Idiomas soportados | ar, de, el, en, es, fr, it, ja, ko, nl, pl, pt, vi, zh (14 idiomas) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (checkpoint fusionado 0,88 GiB + adaptador 5,07 MiB) |

## Arquitectura y entrenamiento

El modelo parte de CohereLabs/cohere-transcribe-2.0-nano, un transformer acustico de 450M parametros orientado a ASR. Sobre el se aplico un fine-tune con LoRA de rango 24 en el decoder (Memory v2), que posteriormente se fusiono en el checkpoint. La fusion preserva el encoder y la cabeza de alineamiento sin cambios (0 tensores modificados), manteniendo las marcas de tiempo de 10 ms y el alineamiento forzado CTC de 80 ms identicos al modelo base. El checkpoint resultante contiene 880 tensores en BF16, 33 en F32 y 24 en I64.

El entrenamiento se realizo exclusivamente con el split train de google/fleurs, sin incluir utterances de librispeech, y el modelo incorpora un mecanismo de sesgo contextual mediante la etiqueta de inicio de contexto que permite inyectar un diccionario personalizado de hasta 60 terminos. Se anade un guardia de repeticion (RepeatLoopGuardLogitsProcessor) que elimina los bucles de repeticion descontrolados. No se documenta el numero exacto de tokens de entrenamiento ni si hubo RLHF o DPO.

## Capacidades

- Reconocimiento automatico del habla multilingue en 14 idiomas (arabe, chino, neerlandes, ingles, frances, aleman, griego, italiano, japones, coreano, polaco, portugues, espanol y vietnamita).
- Sesgo contextual mediante diccionario personalizado con la etiqueta de inicio de contexto, con hasta 60 terminos.
- Reconocimiento puramente acustico, sin LLM traductor ni modulo GER externo.
- Marcas de tiempo precisas (10 ms de frontera) y alineamiento forzado CTC de 80 ms.
- Manejo de silencio y no-habla (SilH 0,0%).
- Modos de inferencia configurables: base, fast y precision (por defecto).
- Guardia de repeticion integrado para evitar bucles.
- Compatible con transformers y vLLM.
- Adaptador LoRA independiente incluido para reutilizacion.

## Casos de uso

- Transcripcion de reuniones y actas: el modelo gestiona habla multilingue con marcas de tiempo precisas de 10 ms, adecuado para generar subtitulos y resumenes sincronizados en entornos corporativos con participantes de varios idiomas.
- Subtitulado de videojuegos y streaming: los slices en_gaming y ja_homophone_gaming muestran WER de 11,2% y 5,8% respectivamente, lo que lo hace idoneo para transcribir jerga y nombres de personajes con diccionario personalizado.
- Reconocimiento de entidades en atencion al cliente: con Entity Precision del 100% y FPR del 0,0%, puede transcribir nombres de productos, referencias y datos de clientes sin falsos positivos, integrable en pipelines de CRM.
- Transcripcion de contenido tecnico y cientifico: el slice en_tech alcanza un WER de 12,8% con F1 de 84,9%, util para documentar ponencias y clases con terminologia especializada.
- Despliegue en produccion de bajo coste: con 0,9 GB de checkpoint y precision nativa BF16, cabe en GPUs de consumo y se sirve con vLLM, reduciendo costes frente a modelos ASR de mayor tamano.
- Transcripcion de contenido audiovisual multilingue para plataformas OTT: los resultados en eu_es (WER 1,0%) y eu_fr (WER 1,8%) lo hacen adecuado para localizacion de series y peliculas europeas.
- Asistentes de voz embebidos: el modelo es autocontenido y sin LLM externo, lo que permite integrarlo en dispositivos con recursos limitados para dictado y comandos por voz.

## Benchmarks y rendimiento

Resultados medidos sobre el checkpoint fusionado recargado en NVIDIA L40S (transformers 5.28.0.dev0, torch 2.15.0+cu132, sin LLM traductor), 228 ejecuciones multilingues:

| Modo / configuracion | WER | CER | U-WER | B-WER | Entity P | Entity F1 | Exact-Form | Neg-Trap FPR | SilH | p50 Lat |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Base congelado baseline_greedy (referencia) | 19,3% | 7,7% | 2,8% | 48,1% | 100,0% | 61,0% | 32,9% | 0,0% | 0,0% | 457 ms (L4) |
| base (greedy sin condicionar + guardia) | 20,9% | 9,0% | 2,9% | 52,7% | 100,0% | 57,6% | 29,6% | 0,0% | 0,0% | 302 ms |
| fast (greedy 60 terminos space + snap + guardia) | 15,3% | 6,9% | 2,8% | 37,2% | 100,0% | 72,8% | 56,9% | 0,0% | 0,0% | 322 ms |
| precision (por defecto, comma + Dual Rescorer + guardia) | 10,8% | 5,5% | 2,9% | 24,8% | 100,0% | 85,4% | 74,3% | 0,0% | 0,0% | 789 ms |
| precision (space, comparacion) | 11,3% | 5,5% | 2,8% | 26,3% | 100,0% | 84,5% | 72,8% | 0,0% | 0,0% | 790 ms |

Desglose por slice con precision (comma, 228 ejecuciones):

| Slice | WER | U-WER | B-WER | Precision | F1 | Exact-Form |
|---|---:|---:|---:|---:|---:|---:|
| en_gaming | 11,2% | 3,4% | 21,6% | 100,0% | 89,2% | 80,6% |
| en_novel_oov | 17,4% | 2,1% | 50,0% | 100,0% | 73,9% | 58,6% |
| en_tech | 12,8% | 4,5% | 29,6% | 100,0% | 84,9% | 73,8% |
| eu_de | 5,6% | 3,0% | 12,5% | 100,0% | 92,7% | 86,4% |
| eu_es | 1,0% | 0,0% | 3,1% | 100,0% | 97,9% | 95,8% |
| eu_fr | 1,8% | 0,0% | 4,3% | 100,0% | 97,9% | 95,8% |
| ja_en_codeswitch | 56,0% | 0,0% | 171,1% | 100,0% | 44,4% | 28,6% |
| ja_homophone_gaming | 5,8% | 2,1% | 10,3% | 100,0% | 90,1% | 82,0% |
| ko_gaming_tech | 1,9% | 2,8% | 0,0% | 100,0% | 100,0% | 100,0% |
| negative_trap | 1,4% | 1,4% | — | — | — | FPR 0,0% |
| short_utterance | 22,9% | 10,7% | 40,0% | 100,0% | 66,7% | 50,0% |
| silence_nonspeech | — | — | — | — | — | SilH 0,0% |
| vi_en_codeswitch | 33,3% | 9,6% | 69,7% | 100,0% | 58,6% | 41,5% |
| vi_entities | 3,2% | 1,0% | 5,5% | 100,0% | 94,7% | 86,7% |
| zh_homophone_gaming | 2,3% | 1,8% | 3,0% | 100,0% | 96,8% | 93,8% |

Validacion en habla humana real (pre-fusion, 136 clips, sin librispeech en entrenamiento):

| Dataset / idioma | Metrica | Greedy sin condicionar (Err / EM) | Greedy con prompt 60 terminos (Err / EM) |
|---|---|---:|---:|
| librispeech_test.other (n=40) | WER | 2,60% / 90,4% | 2,97% / 97,9% |
| google/fleurs en test (n=12) | WER | 4,55% / 88,9% | 4,55% / 91,7% |
| google/fleurs vi test (n=12) | WER | 5,98% / 76,5% | 5,41% / 100,0% |
| google/fleurs ja test (n=12) | CER | 4,66% / 74,4% | 3,58% / 82,1% |
| google/fleurs ko test (n=12) | WER | 11,43% / 82,9% | 7,43% / 88,6% |
| google/fleurs zh test (n=12) | CER | 6,16% / 83,3% | 7,11% / 86,1% |
| google/fleurs de test (n=12) | WER | 3,40% / 91,9% | 3,40% / 97,3% |
| google/fleurs fr test (n=12) | WER | 8,12% / 88,6% | 7,84% / 94,3% |
| google/fleurs es test (n=12) | WER | 3,09% / 94,6% | 2,75% / no disponible |

## Requisitos de hardware

- VRAM estimada para inferencia: 0,94 GB en NVIDIA L40S con precision nativa (BF16/F32/I64), segun la model card.
- GPU recomendadas: NVIDIA L40S (medida), NVIDIA L4 (medida en baseline, 457 ms p50), A100, H100.
- Cabe en GPU de consumo: si, dado el tamano de checkpoint de 0,88 GiB; se espera que quepa en RTX 4090, RTX 3090 y GPUs con 4 GB o mas de VRAM.
- Opciones de despliegue: transformers (version 5.28.0.dev0 probada), vLLM (etiqueta vllm), endpoints compatibles.
- Latencia estimada: p50 de 302 ms en modo base, 322 ms en modo fast y 789 ms en modo precision sobre L40S; 457 ms p50 en L4 con baseline greedy.
- Throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Enfoque |
|---|---|---|---|---|---|
| Kiita Nano (este) | 455.985.527 | no disponible | 14 | Apache 2.0 | ASR acustico con sesgo contextual |
| CohereLabs/cohere-transcribe-2.0-nano (base) | 450M | no disponible | no disponible | no disponible | ASR acustico base |
| Whisper large-v3 (referencia de categoria) | 1.550M | 30 s de audio | ~99 | MIT | ASR transformer con encoder-decoder |
| Whisper small | 244M | 30 s de audio | ~99 | MIT | ASR transformer con encoder-decoder |

La comparativa con Whisper se ofrece como referencia de categoria; no se dispone de resultados de benchmarks directos entre ambos en la informacion proporcionada.

## Limitaciones y advertencias

- El cambio de codigo de idioma (code-switching) presenta un rendimiento deficiente: ja_en_codeswitch alcanza WER del 56,0% y B-WER del 171,1%; vi_en_codeswitch alcanza WER del 33,3%.
- Las utterances cortas muestran un WER elevado del 22,9% (short_utterance), con Exact-Form del 50,0%.
- El rendimiento en entidades fuera de vocabulario (en_novel_oov) es limitado: WER del 17,4% y Exact-Form del 58,6%.
- El modelo depende del diccionario personalizado para obtener su maxima precision; sin el, el WER sube al 20,9% en modo base.
- No se documentan sesgos especificos, pero al entrenarse solo con google/fleurs puede heredar los sesgos de dominio y acento de ese corpus.
- Riesgo de alucinacion o bucles de repeticion mitigado por el guardia integrado, pero no eliminado en todos los escenarios.
- El entrenamiento excluyo librispeech, lo que puede limitar la generalizacion a dominio de lectura de libros.
- Aunque la licencia es Apache 2.0, el modelo base CohereLabs/cohere-transcribe-2.0-nano debe verificarse para uso comercial en produccion.
- No se documenta la longitud de contexto de audio soportada, lo que requiere validacion propia para audios largos.

## Enlaces

- Hugging Face: https://huggingface.co/cattworks/kiita-nano
- Modelo base: https://huggingface.co/CohereLabs/cohere-transcribe-2.0-nano
- Dataset de entrenamiento: https://huggingface.co/datasets/google/fleurs
- No se han encontrado papers, blogs, repositorios o demos adicionales en la informacion proporcionada.
