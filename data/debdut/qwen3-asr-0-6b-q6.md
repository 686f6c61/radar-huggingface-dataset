# debdut/qwen3-asr-0.6b-q6

## Resumen

`debdut/qwen3-asr-0.6b-q6` es una variante cuantizada del modelo de reconocimiento automático de voz `Qwen/Qwen3-ASR-0.6B`, publicada por el usuario debdut. Se trata de una cuantización de 6 bits (con una media de 6,54 bits por parámetro) orientada a MLX, el framework de Apple Silicon, lo que permite ejecutar el modelo en hardware de Apple con un consumo de memoria reducido. El repositorio ocupa 767,5 MB en disco y declara 208.651.776 parámetros de pesos completos en los metadatos del Hub.

El modelo resuelve transcripción de voz a texto multilingüe: cubre 30 idiomas (incluido español) más 22 dialectos del chino, con detección automática de idioma o forzado mediante `--lang`, prompt de contexto, streaming de tokens y control de longitud máxima. Su relevancia radica en que ofrece una alternativa ligera para ASR local en equipos Apple, con un pico de memoria Metal de 1286,5 MB y un RTFx de 13,6x, lo que lo hace viable para transcripción en tiempo real en portátiles sin GPU dedicada.

La información disponible procede exclusivamente de la model card del autor; no se detallan la arquitectura interna, el proceso de entrenamiento ni la licencia original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo de reconocimiento de voz `qwen3_asr`) |
| Parametros totales | 208.651.776 (metadatos del Hub) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | q6 (6 bits, avg_bits=6,54), formato MLX |
| Idiomas soportados | 30 idiomas (zh, en, yue, ar, de, fr, es, pt, id, it, ko, ru, th, vi, ja, tr, hi, ms, nl, sv, da, fi, pl, cs, fil, fa, el, ro, hu, mk) + 22 dialectos del chino |
| Licencia | no disponible |
| Formato de pesos | safetensors (variante MLX cuantizada) |

## Arquitectura y entrenamiento

No se ha publicado información sobre la arquitectura interna del modelo en la documentación disponible. El tag `qwen3_asr` y el nombre del modelo indican que se trata de un modelo de reconocimiento automático de voz de la familia Qwen3-ASR, pero no se especifican detalles como el tipo de encoder/decoder, el mecanismo de atención ni la longitud de contexto.

Tampoco se dispone de datos sobre el entrenamiento: número de tokens, composición del dataset, técnicas de alineación o ajuste (RLHF, DPO u otras) ni innovaciones técnicas. La única información técnica concreta es la relativa a la cuantización: variante `q6` de MLX con una media de 6,54 bits por parámetro, que reduce el tamaño en disco a 767,5 MB y el pico de memoria Metal a 1286,5 MB, con un tiempo de carga de 0,20 s.

## Capacidades

- Reconocimiento automático de voz (ASR) multilingüe en 30 idiomas, incluido español, más 22 dialectos del chino.
- Detección automática del idioma o forzado explícito mediante la opción `--lang`.
- Prompt de contexto (`--context`) para condicionar la transcripción.
- Streaming de tokens (`--stream`) para transcripción incremental.
- Control de longitud máxima de salida (`--max-tokens`).
- Ejecución local en Apple Silicon mediante MLX.
- No se documentan capacidades de tool calling, agentes, visión ni audio adicional más allá de la transcripción.

## Casos de uso

- Transcripción de reuniones y notas de voz en local: el modelo puede convertir audio en texto en un Mac sin depender de servicios en la nube, con 767,5 MB en disco y 1286,5 MB de pico de memoria Metal, lo que permite ejecutarlo junto a otras aplicaciones.
- Subtitulado y transcripción en tiempo real: el soporte de `--stream` y un RTFx de 13,6x permiten procesar audio por encima de tiempo real en Apple Silicon, adecuado para generar subtítulos incrementales.
- Atención al cliente con grabaciones multilingües: al cubrir 30 idiomas con detección automática, puede transcribir llamadas o mensajes de voz de usuarios en distintos idiomas sin configurar el idioma manualmente.
- Procesado de audio en idiomas europeos concretos: para español (WER 4,3 %, CER 1,2 %), alemán (WER 5,4 %, CER 1,0 %) o italiano (WER 5,6 %, CER 0,8 %), el modelo ofrece tasas de error bajas, adecuado para transcripción de calidad en esos idiomas.
- Integración en pipelines de accesibilidad: transcripción de contenido audiovisual para generar subtítulos o texto alternativo en aplicaciones de accesibilidad, aprovechando el bajo consumo de memoria.
- Prototipado de aplicaciones de voz en Mac: por su tiempo de carga de 0,20 s y su tamaño reducido, es adecuado para entornos de desarrollo y pruebas rápidas de ASR antes de desplegar en producción.
- Transcripción con contexto específico: el prompt `--context` permite sesgar la transcripción hacia vocabulario técnico o nombres propios, útil en dominios como medicina o soporte técnico.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Tamano en disco | 767,5 MB |
| Pico de memoria Metal | 1286,5 MB |
| Tiempo de carga | 0,20 s |
| RTFx | 13,6x |
| WER global | 27,07 % |
| CER global | 10,22 % |

Tasas por idioma (WER % / CER %):

| Idioma | WER / CER | Idioma | WER / CER | Idioma | WER / CER |
|---|---|---|---|---|---|
| ar | 25,3 / 6,5 | cs | 40,3 / 17,4 | da | 45,0 / 17,6 |
| de | 5,4 / 1,0 | el | 52,1 / 20,9 | en | 4,5 / 2,0 |
| es | 4,3 / 1,2 | fa | 50,0 / 22,5 | fi | 51,9 / 14,8 |
| fil | 31,1 / 10,2 | fr | 17,9 / 5,5 | hi | 18,8 / 9,7 |
| hu | 56,6 / 23,4 | id | 1,9 / 0,3 | it | 5,6 / 0,8 |
| ja | 86,7 / 19,7 | ko | 32,1 / 7,0 | mk | 33,3 / 7,8 |
| ms | 15,5 / 3,7 | nl | 10,8 / 1,4 | pl | 35,5 / 12,3 |
| pt | 14,1 / 7,2 | ro | 37,6 / 19,6 | ru | 3,2 / 1,6 |
| sv | 47,2 / 19,6 | th | 86,7 / 10,3 | tr | 25,4 / 9,0 |
| vi | 5,6 / 4,4 | yue | 44,4 / 9,8 | zh | 77,8 / 20,1 |

No se han publicado resultados comparativos con otros modelos en la información disponible.

## Requisitos de hardware

- VRAM/memoria estimada: pico de 1286,5 MB de memoria Metal durante la inferencia (dato del autor).
- Hardware objetivo: Apple Silicon con soporte MLX (no se especifican modelos concretos).
- No se dispone de datos sobre compatibilidad con GPUs NVIDIA (A100, H100, RTX 4090) ni sobre ejecución en CPU.
- Opciones de despliegue: el autor documenta inferencia con MLX mediante `scripts/qwen3_asr_mlx_infer.py`. No se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: RTFx de 13,6x y tiempo de carga de 0,20 s según el autor.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye datos de modelos comparables ni resultados de benchmarks frente a alternativas.

## Limitaciones y advertencias

- Las tasas de error varían mucho entre idiomas: mientras que español, alemán, inglés o indonesio presentan WER por debajo del 6 %, idiomas como japonés (86,7 %), tailandés (86,7 %) o chino (77,8 %) muestran WER muy elevados, lo que limita su uso en esos idiomas.
- El WER global es del 27,07 %, alto para aplicaciones de producción que requieran transcripción precisa en todos los idiomas.
- La licencia no está disponible en la información proporcionada, por lo que no se puede confirmar si permite uso comercial.
- La cuantización a 6 bits puede degradar la precisión respecto al modelo original `Qwen/Qwen3-ASR-0.6B`; no se ofrecen comparativas con la versión sin cuantizar.
- El modelo está orientado a MLX (Apple Silicon); no se documenta compatibilidad con otros backends.
- No se dispone de información sobre sesgos, alucinaciones o comportamiento en audio con ruido.
- El repositorio tiene 0 descargas y 0 likes, y no hay evidencia de validación por parte de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/debdut/qwen3-asr-0.6b-q6
- Modelo base referenciado en la model card: `Qwen/Qwen3-ASR-0.6B` (no se proporciona URL directa en la información disponible)
