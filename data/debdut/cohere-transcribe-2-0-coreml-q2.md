# debdut/cohere-transcribe-2.0-coreml-q2

## Resumen

`cohere-transcribe-2.0-coreml-q2` es una exportación a CoreML del modelo de reconocimiento automático de voz (ASR) CohereLabs/cohere-transcribe-2.0, publicada por el usuario debdut. El paquete combina un encoder Conformer por chunks ejecutado en la Apple Neural Engine (ANE) con un decoder en Metal, pensado para inferencia local en hardware Apple (Mac con chip de la serie M). No es un modelo nuevo: es un artefacto de cuantización y conversión de formato del modelo original de CohereLabs.

El autor advierte explícitamente en la model card de que la palettización uniforme de 2 bits con k-means aplicada a las 48 capas del encoder colapsa las activaciones del encoder y produce un WER de 762,77 %, lo que invalida el artefacto para uso real. Recomienda en su lugar las variantes `mixed_2_4` / `mixed_4_8_tight` en MLX o GGUF para inferencia precisa del modelo 2.0. El repositorio ocupa 610,1 MB en disco (606,2 MB de pesos) y declara soporte para 14 idiomas más detección automática.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder Conformer por chunks (48 capas, ejecutado en CoreML ANE) + decoder en Metal |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | Ventana ANE de 35 s (`T_mel=3520 -> T_enc=440`) |
| Tipos de cuantizacion | Palettización k-means uniforme de 2 bits (q2) en todas las capas del encoder |
| Idiomas soportados | 14 + auto: ar, de, el, en, es, fr, it, ja, ko, nl, pl, pt, vi, zh, más `unklang` (detección automática) |
| Licencia | no disponible |
| Formato de pesos | CoreML (ANE encoder) + Metal (decoder) |

## Arquitectura y entrenamiento

El artefacto exporta el encoder del modelo Cohere Transcribe 2.0 como un grafo CoreML segmentado en chunks para ejecutarse en la Apple Neural Engine, con una ventana de 35 segundos de audio (`T_mel=3520`, `T_enc=440`). El decoder se ejecuta en Metal. El encoder consta de 48 capas Conformer, todas ellas palettizadas a 2 bits mediante k-means uniforme en esta variante `q2`.

No se dispone de información sobre el entrenamiento del modelo original (número de tokens, composición del dataset, uso de RLHF/DPO) en la información proporcionada. El autor indica que la cuantización uniforme de 2 bits degrada gravemente las activaciones del encoder y recomienda usar las variantes `mixed_2_4` o `mixed_4_8_tight` en MLX o GGUF para obtener inferencia precisa del modelo 2.0.

## Capacidades

- Reconocimiento automático de voz (transcripción) en 14 idiomas: árabe, alemán, griego, inglés, español, francés, italiano, japonés, coreano, neerlandés, polaco, portugués, vietnamita y chino.
- Detección automática de idioma (`unklang`).
- Dos modos de transcripción: `verbatim` (literal) y `clean` (limpio).
- Procesamiento por ventanas de 35 segundos en la ANE.
- No se mencionan capacidades de tool calling, agentes, visión, audio generativo ni razonamiento multi-paso.

## Casos de uso

- Transcripción local en Mac con chip Apple: el artefacto está diseñado para ejecutarse en ANE + Metal, lo que permitiría transcripción sin conexión en equipos de la serie M, siempre que se use una variante de cuantización que no colapse el encoder.
- Dictado y notas de voz en aplicaciones macOS: integrable mediante CoreML para transcripción en tiempo real de audio corto (ventanas de 35 s).
- Subtitulado de reuniones y grabaciones: el modo `clean` puede producir transcripciones legibles para actas o subtítulos, con detección automática de idioma entre los 14 soportados.
- Procesamiento por lotes de audio multilingüe: el throughput declarado (RTFx de 12,8x) permitiría procesar archivos en cola en local, aunque los valores de WER actuales lo invalidan para producción.
- Evaluación comparativa de cuantizaciones: el repositorio incluye el CLI `CohereBench` y métricas por idioma, útil para investigar el impacto de la palettización de 2 bits frente a `mixed_2_4` o GGUF.
- Base para pipelines de ASR en investigación: sirve como referencia de exportación CoreML de un Conformer ASR y para reproducir los benchmarks de FLEURS de 28 muestras en 14 idiomas.

## Benchmarks y rendimiento

Evaluación FLEURS de 28 muestras en 14 idiomas mediante `CohereBench`:

| Metrica | Valor |
|---|---|
| Overall WER | 762,77 % |
| Overall CER | 542,39 % |
| RTFx | 12,8x |
| Tiempo de carga | 0,24 s |
| Peak Phys Footprint | 136,1 MB |
| Metal Alloc | 227,2 MB |
| Tamano en disco | 610,1 MB (pesos: 606,2 MB) |

WER% / CER% por idioma:

| ar | de | el | en | es | fr | it | ja | ko | nl | pl | pt | vi | zh |
|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 100,0/214,9 | 980,9/317,2 | 591,1/269,5 | 758,1/462,9 | 890,0/1117,4 | 101,2/176,3 | 895,4/377,1 | 12828,6/3764,9 | 111,1/519,4 | 548,8/325,4 | 100,0/100,0 | 773,4/666,4 | 1288,2/708,8 | 6785,7/2128,2 |

Estos valores reflejan el colapso del encoder por la cuantización uniforme de 2 bits y no son representativos del modelo original Cohere Transcribe 2.0.

## Requisitos de hardware

- VRAM / memoria: footprint físico pico de 136,1 MB y asignación Metal de 227,2 MB durante la inferencia; 610,1 MB en disco.
- Hardware objetivo: Apple Neural Engine (ANE) para el encoder y Metal para el decoder, es decir, equipos Apple con chip de la serie M.
- GPU dedicadas (A100, H100, RTX 4090): no aplica; el artefacto es específico de CoreML/ANE/Metal.
- Despliegue: CoreML para el encoder y Metal para el decoder, con el CLI `CohereBench` incluido en el repositorio. Para otras plataformas, el autor recomienda variantes MLX o GGUF.
- Latencia y throughput: RTFx de 12,8x y tiempo de carga de 0,24 s según la model card.

## Comparativa con modelos similares

| Modelo | Formato | Cuantizacion | Idiomas | WER | Licencia |
|---|---|---|---|---|---|
| cohere-transcribe-2.0-coreml-q2 | CoreML + Metal | 2 bits uniforme | 14 + auto | 762,77 % (colapsado) | no disponible |
| cohere-transcribe-2.0 (MLX `mixed_2_4`) | MLX | Mixta 2/4 bits | 14 + auto | no disponible | no disponible |
| cohere-transcribe-2.0 (GGUF `mixed_4_8_tight`) | GGUF | Mixta 4/8 bits | 14 + auto | no disponible | no disponible |

No se dispone de datos de benchmarks de las variantes MLX o GGUF en la información proporcionada; el autor solo indica que son la opción recomendada frente a esta exportación `q2`.

## Limitaciones y advertencias

- El artefacto `q2` está funcionalmente roto: el WER global de 762,77 % y el colapso de activaciones del encoder lo hacen inutilizable para transcripción real.
- La palettización uniforme de 2 bits en las 48 capas del encoder es la causa del fallo; no debe confundirse con una limitación del modelo original.
- Exclusivo de hardware Apple (ANE + Metal); no es portable a GPU NVIDIA/AMD ni a CPU genérica sin reconversión.
- Ventana de audio limitada a 35 segundos por chunk en la ANE; audios más largos requieren segmentación.
- Licencia no disponible: no se puede confirmar el uso comercial.
- No se dispone de información sobre sesgos, alucinaciones o calidad en dominios específicos (audio con ruido, acentos, jerga técnica).
- El repositorio tiene 0 descargas y 0 likes; no hay evidencia de validación por la comunidad.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/debdut/cohere-transcribe-2.0-coreml-q2
- Modelo original: https://huggingface.co/CohereLabs/cohere-transcribe-2.0
