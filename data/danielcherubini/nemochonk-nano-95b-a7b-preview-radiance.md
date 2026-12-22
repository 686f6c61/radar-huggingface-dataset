# danielcherubini/NemoChonk-Nano-95B-A7B-Preview-Radiance

## Resumen

NemoChonk-Nano-95B-A7B-Preview-Radiance es un paquete de cuantizacion en formato Radiance (`.rad`) del modelo multimodal `mistralai/NemoChonk-Nano-95B-A7B-Preview`, publicado por el usuario danielcherubini. El modelo base es un transformer de mezcla de expertos (MoE) con 95.000 millones de parametros totales y 7.000 millones activos, 72 sublayers repartidas en 40 bloques, 512 expertos enrutados con top-10 y una ventana de contexto de 1 millon de tokens. Incluye una torre de vision Pixtral completa en BF16 (3,11 GiB) y un drafter DFlash2 para decodificacion especulativa.

El repositorio no contiene un modelo nuevo, sino una familia de contenedores cuantizados orientados a hardware AMD (ROCm, RDNA4) que van desde `IQ8R` sin doble cuantizacion (0,00479 de KLD frente al checkpoint nativo) hasta `IQ2R-XL` con 34,34 GiB, que cabe en una unica tarjeta de 32 GiB. La relevancia actual radica en que permite ejecutar un MoE de 95B con vision y contexto de 1M en GPUs de consumo o de gama profesional AMD, manteniendo los 28 expertos MoE en MXFP4 nativo byte a byte y preservando la calidad con divergencia KL medida.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (texto + vision Pixtral), 72 sublayers / 40 bloques, 512 expertos enrutados top-10 |
| Parametros totales | 95B |
| Parametros activos | 7B |
| Longitud de contexto | 1M tokens (hasta 2,11M verificados con KV FP8 en TP2) |
| Tipos de cuantizacion | MXFP4 nativo (expertos MoE), IQ8R, IQ5R-V4, IQ3R-L/S/XS, IQ2R-XL (trellis MAD Viterbi, `fwht128`), KV cache BF16 y FP8 |
| Idiomas soportados | no disponible |
| Licencia | mistral-5-ecosystem-open-weight-license (`other`) |
| Formato de pesos | Radiance (`.rad`), requiere `stilldeadcode/radiance:2.12.0` o superior |

## Arquitectura y entrenamiento

La arquitectura del modelo base es un transformer de mezcla de expertos con 72 sublayers y 40 bloques, donde 28 capas MoE enrutadas contienen 512 expertos con seleccion top-10. El tronco denso y la cabeza LM se distribuyen en BF16 en el checkpoint original, mientras que las 28 capas MoE se distribuyen ya en OCP MXFP4 (4,25 bits por peso). La torre de vision es Pixtral en BF16 completo (3,11 GiB) y los `tok_embeddings` en BF16 (1,50 GiB) se mantienen en RAM del host para no consumir VRAM.

Los contenedores Radiance aplican cuantizacion selectiva: los builds `iq8r-trunk` e `iq5r-trunk` dejan las 28 capas MoE en MXFP4 nativo byte a byte y solo cuantizan el tronco BF16 y la cabeza LM a int8. Los builds `iq3r-*` e `iq2r-xl` aplican calibracion Hessiana con gram matrices de activacion por capa (`EXPCALIB`, 1,04M tokens en 1.176 documentos disjuntos de `wikitext-2-raw-v1` test) y trellis MAD Viterbi con `fwht128`. En `iq3r-l` se promueven las 28 proyecciones `ffn_down_exps` a `u4` para eliminar cualquier proyeccion down de 3 bits. La decodificacion especulativa usa DFlash2 (`block_size=16`, Tree-DFlash2, `tap_mode: block_readout`) empaquetado en MXFP4 (~0,55 GiB), matematicamente sin perdida bajo verificacion del objetivo. No se dispone de datos sobre el entrenamiento del modelo base (tokens, composicion del dataset, RLHF/DPO).

## Capacidades

- Generacion de texto y razonamiento multimodal (entrada imagen + texto, pipeline `image-text-to-text`).
- Procesamiento de imagenes mediante la torre de vision Pixtral completa en BF16.
- Contexto largo de hasta 1M tokens, ampliable a 2,11M con KV cache FP8 en configuracion TP2.
- Decodificacion especulativa con DFlash2 Tree-DFlash2 para acelerar la generacion.
- Soporte de variantes con drafter nativo MTP (`u2`) ademas de DFlash2.
- Razonamiento multi-paso y agentes: no confirmado en la informacion disponible.
- Tool calling / function calling: no confirmado en la informacion disponible.
- Capacidades multilingues: no disponibles.

## Casos de uso

- Analisis de documentos extensos con imagenes: el contexto de 1M tokens permite procesar informes, contratos o manuales completos junto con sus figuras y tablas, usando la torre Pixtral para extraer informacion visual sin trocear el documento.
- Atencion al cliente multimodal: el modelo puede gestionar conversaciones multi-turno con capturas de pantalla o fotos de producto, manteniendo el historial completo gracias al contexto de 1M tokens.
- Generacion de codigo asistida por diagramas: al aceptar imagen y texto, puede convertir capturas de interfaces o diagramas de arquitectura en codigo, integrándose en flujos de desarrollo.
- Despliegue en estaciones de trabajo AMD: los contenedores `iq3r` e `iq2r-xl` permiten ejecutar el modelo en GPUs RDNA4 de 24 o 32 GiB, habilitando inferencia local de un MoE de 95B en hardware de consumo profesional.
- Procesamiento batch de alto rendimiento: con DFlash2 y TP2 se alcanzan 228,6 tok/s en `IQ2R-XL`, adecuado para pipelines de resumen o clasificacion de gran volumen.
- Investigacion sobre cuantizacion: la familia de contenedores con metricas KLD y PPL documentadas sirve como referencia reproducible para estudiar el impacto de distintos esquemas de cuantizacion en MoE.
- Evaluacion de calidad controlada: los datos de KLD por contenedor permiten elegir el punto de equilibrio entre VRAM y fidelidad (0,00479 KLD en `iq8r-trunk` frente a 0,0111 en `iq3r-l`).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K) en la informacion disponible. Si se documentan metricas de fidelidad de cuantizacion frente al checkpoint nativo (PPL de referencia 8,3130, 291.758 posiciones / 628 documentos de `wikitext-2-raw-v1` test):

| Contenedor | Tamano | KV | KLD mean | KLD p99 | Top-1 agree | PPL |
|---|---:|---|---:|---:|---:|---:|
| `mxfp4-iq8r-trunk-df2` | 53,96 GiB | bf16 | 0,00479 | 0,0454 | 96,79% | 8,3161 (+0,04%) |
| `mxfp4-iq8r-trunk-df2` | 53,96 GiB | fp8 | 0,00496 | 0,0464 | 96,75% | 8,3193 (+0,07%) |
| `iq3r-l-df2` | 49,31 GiB | bf16 | 0,01113 | 0,1071 | 95,21% | 8,3598 (+0,56%) |
| `iq3r-l-df2` | 49,31 GiB | fp8 | 0,01129 | 0,1091 | 95,16% | 8,3639 (+0,61%) |
| `mxfp4-iq5r-trunk-rtn-df2` | 52,84 GiB | bf16 | 0,01133 | 0,0930 | 95,01% | 8,3757 (+0,75%) |
| `mxfp4-iq5r-trunk-rtn-df2` | 52,84 GiB | fp8 | 0,01145 | no disponible | no disponible | no disponible |

## Requisitos de hardware

- VRAM por contenedor en TP2: 25,12 GiB/card (`iq8r-trunk`), 24,54 GiB/card (`iq5r-trunk`), 21,96 GiB/card (`iq3r-l`), 19,90 GiB/card (`iq3r-s`), 17,46 GiB/card (`iq3r-xs`), 14,84 GiB/card (`iq2r-xl`).
- `IQ2R-XL` cabe en una unica tarjeta de 32 GiB en TP1 (28,68 GiB de VRAM).
- GPU objetivo: AMD RDNA4 (ROCm), incluidas R9700 de 32 GiB; configuraciones de 2×16 GiB, 2×24 GiB y 2×32 GiB segun contenedor.
- Contexto KV FP8 en R9700 32 GiB: 619K–640K tokens (`iq8r-trunk`), 715K (`iq5r-trunk`), 1.068.224 (`iq3r-l`), 1.369.120 (`iq3r-s`), 1.724.720 (`iq3r-xs`), 148K en TP1 / 2,11M en TP2 (`iq2r-xl`).
- Despliegue: runtime Radiance `stilldeadcode/radiance:2.12.0` o superior, sin plugins de terceros; soporta `expert-split: width` en TP2.
- Throughput medido: `IQ2R-XL` alcanza 141,9 tok/s en TP1 y 228,6 tok/s en TP2.
- Los embeddings BF16 (1,50 GiB) se mantienen en RAM del host con 0 GiB de sobrecoste en VRAM.
- No se dispone de datos de compatibilidad con vLLM, llama.cpp, Ollama o TGI.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| NemoChonk-Nano-95B-A7B-Preview-Radiance (este) | 95B totales / 7B activos | 1M | mistral-5-ecosystem-open-weight-license | Radiance (`.rad`) | Hugging Face, 65 descargas |
| `mistralai/NemoChonk-Nano-95B-A7B-Preview` (base) | 95B totales / 7B activos | 1M | no disponible | safetensors (MXFP4 + BF16) | Hugging Face |
| `TensorFold/NemoChonk-Nano-95B-A7B-DFlash2` (drafter) | no disponible | no disponible | no disponible | no disponible | Hugging Face |

No se dispone de datos de rendimiento de tareas para comparar con alternativas de la misma categoria.

## Limitaciones y advertencias

- El repositorio es una cuantizacion de terceros (danielcherubini), no el modelo oficial; la calidad depende del esquema de cuantizacion elegido, con KLD creciente desde 0,00479 (`iq8r-trunk`) hasta los builds `iq3r` e `iq2r`.
- Requiere el runtime Radiance `2.12.0` o superior; no hay confirmacion de soporte en vLLM, llama.cpp, Ollama o TGI.
- Orientado a hardware AMD con ROCm y RDNA4; el uso en GPUs NVIDIA no esta documentado.
- Los builds `iq3r-*` e `iq2r-xl` aplican cuantizacion agresiva (2-3 bits en proyecciones MoE) con calibracion sobre `wikitext-2-raw-v1`, lo que puede degradar tareas fuera de ese dominio.
- La licencia `mistral-5-ecosystem-open-weight-license` impone restricciones de uso comercial que deben revisarse en `LICENSE.md` antes de produccion.
- Idiomas soportados no disponibles; no se puede garantizar cobertura multilingue.
- Riesgo de alucinacion y sesgos del modelo base: no documentados en la informacion disponible.
- El tamano del repo es de 387,0 GB, lo que exige almacenamiento considerable para descargar la familia completa de contenedores.
- La fecha de creacion (2026-12-21) y el bajo numero de descargas (65) indican un artefacto reciente con validacion comunitaria limitada.

## Enlaces

- Hugging Face: https://huggingface.co/danielcherubini/NemoChonk-Nano-95B-A7B-Preview-Radiance
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Drafter DFlash2: https://huggingface.co/TensorFold/NemoChonk-Nano-95B-A7B-DFlash2
- Runtime Radiance: https://codeberg.org/StillDeadcode/radiance
- Checksums: `SHA256SUMS` en el repositorio
