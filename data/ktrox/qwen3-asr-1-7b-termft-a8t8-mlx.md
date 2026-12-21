# KTrox/Qwen3-ASR-1.7B-TermFT-a8t8-mlx

## Resumen

Qwen3-ASR-1.7B-TermFT-a8t8-mlx es un checkpoint de reconocimiento automatico del habla (ASR) en streaming para Apple Silicon, empaquetado en formato MLX con cuantizacion mixta de 8 bits (encoder de audio en 8 bits y decoder de texto en 8 bits). Lo publica el usuario KTrox y deriva de `MoYoYoTech/Qwen3-ASR-1.7B-TermFT-MLX-8bit`, a su vez ajustado sobre el modelo base `Qwen/Qwen3-ASR-1.7B` de Qwen. Su proposito es ofrecer transcripcion multilingue de alta precision en hardware Apple con memoria unificada limitada, reduciendo el pico de memoria de inferencia en 1,28 GB (-28,2%) y el tamano en disco en 293 MB (-11,9%) respecto al checkpoint upstream, sin perdida medible de precision.

La innovacion principal es cuantizar las capas lineales del `audio_tower` de BF16 a 8 bits afines (`group_size=64`), algo que la conversion estandar a MLX suele omitir y que inflaba tanto los pesos como las activaciones del encoder. El modelo cubre 16 idiomas, soporta hotwords personalizados y decodificacion especulativa DFlash de 8 bits, y esta pensado para dictado tecnico y cambio de codigo chino-ingles en Macs con 16 GB o mas de memoria unificada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3-ASR (encoder de audio + decoder de texto, tipo transformer) |
| Parametros totales | 1,7B (segun nombre del modelo base; recuento sin verificar) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 8 bits afines en `audio_tower` (`group_size=64`) y 8 bits afines en el decoder de texto |
| Idiomas soportados | zh, en, ja, ko, es, fr, de, pt, ru, it, ar, hi, vi, th, id, tr |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (formato MLX) |
| Tamano en disco | 2,17 GB (repo de 2,2 GB) |
| Libreria | mlx (`mlx-audio`) |
| Modelo base | MoYoYoTech/Qwen3-ASR-1.7B-TermFT-MLX-8bit, Qwen/Qwen3-ASR-1.7B |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura Qwen3-ASR, compuesta por un encoder de audio (`audio_tower`) y un decoder de texto. Sobre los pesos originales de Qwen, el linaje incluye un ajuste fino de terminologia (`TermFT`) realizado por MoYoYoTech y una conversion posterior a MLX en 8 bits. Esta variante de KTrox aplica cuantizacion afines de 8 bits (`group_size=64`) a las capas lineales del encoder de audio cuyas dimensiones son divisibles por 64, manteniendo el decoder de texto ya cuantizado a 8 bits.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni el uso de RLHF o DPO en la informacion proporcionada. La innovacion tecnica documentada es la cuantizacion del encoder de audio, que recupera mas de 1,2 GB de RAM en el pico de inferencia sin degradar la calidad del decoder de texto. El modelo es compatible con un drafter DFlash de 8 bits (`qwen3-asr-1.7b-dflash-8bit`, 368 MiB) para decodificacion especulativa.

## Capacidades

- Reconocimiento automatico del habla multilingue en 16 idiomas (chino, ingles, japones, coreano, espanol, frances, aleman, portugues, ruso, italiano, arabe, hindi, vietnamita, tailandes, indonesio y turco).
- ASR en streaming con baja latencia de parada a resultado final (163 ms de mediana con DFlash en Swift).
- Soporte de hotwords personalizados y terminologia de dominio (tasa de acierto de terminologia del 76,9% en grabaciones reales de dictado).
- Deteccion automatica de idioma (`language=None`), con 110/110 pruebas superadas en FLEURS.
- Decodificacion especulativa compatible con el drafter DFlash de 8 bits (3,69x de aceleracion, 88,4% de tasa de aceptacion en audio de 41 s).
- Dictado tecnico y cambio de codigo chino-ingles.
- Supresion de alucinacion en silencio (0,0% de falsos disparos en silencio puro).
- No se documentan capacidades de vision, audio generativo, tool calling ni agentes.

## Casos de uso

- Dictado tecnico en Mac: desarrolladores e investigadores que dictan nombres de frameworks, identificadores de codigo y jerga de dominio; el modelo alcanza un 84,6% de precision con hotwords en grabaciones reales, 7,9 puntos por encima de la variante de 4 bits.
- Transcripcion en streaming de reuniones multilingues: con 16 idiomas y deteccion automatica, puede transcribir conversaciones en tiempo real con latencia de 163 ms de parada a final en Swift.
- Subtitulado y transcripcion de contenido en chino-ingles con cambio de codigo: el ajuste TermFT y los hotwords permiten mantener la terminologia correcta en contenido mixto.
- Asistentes de voz en macOS con memoria unificada de 16 GB: el pico de 3,26 GB en FLEURS-50 permite ejecutar el modelo junto con otras aplicaciones en Macs de gama media.
- Procesamiento por lotes de audio multilingue en Apple Silicon: la cuantizacion de 8 bits reduce el consumo de memoria en un 28,2%, facilitando pipelines de transcripcion en lote sobre M1/M2/M3 Pro, M4 y M5.
- Integracion en aplicaciones nativas Swift: el modelo se carga con un loader MLX que respete las entradas de cuantizacion por capa, y funciona con el drafter DFlash para acelerar la decodificacion.
- Filtrado de silencio en sistemas de captura continua: la tasa de 0,0% de falsos disparos en silencio evita transcripciones espurias en microfonos siempre activos.

## Benchmarks y rendimiento

Resultados medidos en Apple M5 Max (128 GB, macOS 27.2.1) con FLEURS-50 (800 enunciados) y reproduccion en streaming nativa en Swift:

| Metrica | Upstream TermFT-MLX-8bit (audio BF16) | Baseline Qwen3-1.7B-4bit (audio BF16) | Este modelo (TermFT-a8t8) |
|---|---:|---:|---:|
| Tamano en disco | 2,46 GB | 1,60 GB | 2,17 GB |
| Memoria pico FLEURS-50 | 4.539 MB | 3.656 MB | 3.258 MB |
| Memoria mediana FLEURS-50 | 4.008 MB | 3.141 MB | 2.911 MB |
| Error medio 16 idiomas FLEURS-50 | 5,42% | 6,65% | 5,42% |
| FLEURS-50 ZH / EN | 6,48% / 3,65% | 7,14% / 3,92% | 6,43% / 3,65% |
| Precision streaming Swift (con hotwords) | no disponible | 76,7% | 84,6% |
| Tasa de acierto de terminologia | no disponible | 65,4% | 76,9% |
| Mediana parada-final con DFlash | no disponible | 188 ms | 163 ms |

Otros datos de la model card: 5,52% CER en FLEURS chino completo, 3,00% WER en FLEURS ingles completo, 0,0% de falsos disparos en silencio puro, y 3,69x de aceleracion con DFlash (88,4% de tasa de aceptacion) en audio de 41 s.

## Requisitos de hardware

- Memoria pico en inferencia: 3.258 MB en FLEURS-50; el proceso nativo completo con buffer de streaming y drafter DFlash alcanza aproximadamente 3,5 a 3,8 GB.
- GPU recomendadas: Apple Silicon con 16 GB o mas de memoria unificada (M1/M2/M3 Pro, M4, M5 con ancho de banda de 100 GB/s o superior).
- No cabe en Macs de 8 GB bajo multitarea intensa; para esos equipos el autor recomienda alternativas como `KTrox/Qwen3-ASR-0.6B-a8t4-mlx` (1,5 GB), `KTrox/Rumble-2-Flash-a8t8-mlx` (1,4 GB) o `Alkd/Qwen3-ASR-1.7B-audio8-text4-mlx` (2,6 GB).
- Despliegue: libreria `mlx-audio` (Python) o un loader MLX en Swift que respete las entradas de cuantizacion por capa. Los loaders MLX antiguos que omiten la cuantizacion de `audio_tower` no pueden cargar los pesos de audio de 8 bits.
- Latencia: 163 ms de mediana de parada a final en streaming Swift con DFlash; 3,69x de aceleracion con decodificacion especulativa.
- Throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Memoria pico FLEURS-50 | Error medio 16 idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| KTrox/Qwen3-ASR-1.7B-TermFT-a8t8-mlx | 1,7B | 3.258 MB | 5,42% | Apache 2.0 | MLX 8 bits |
| MoYoYoTech/Qwen3-ASR-1.7B-TermFT-MLX-8bit | 1,7B | 4.539 MB | 5,42% | Apache 2.0 | MLX 8 bits (audio BF16) |
| mlx-community/Qwen3-ASR-1.7B-4bit | 1,7B | 3.656 MB | 6,65% | Apache 2.0 | MLX 4 bits |
| KTrox/Qwen3-ASR-0.6B-a8t4-mlx | 0,6B | no disponible | no disponible | no disponible | MLX 8/4 bits |

## Limitaciones y advertencias

- No es adecuado para Macs de 8 GB con multitarea intensa: el proceso nativo completo alcanza aproximadamente 3,5 a 3,8 GB.
- Caso limite de deteccion automatica de idioma: aunque supera 110/110 pruebas en FLEURS con `language=None`, mostro una deteccion erronea con bucle en una muestra de audiolibro en ingles de 23,3 s. Se recomienda especificar `language` cuando se conozca y mantener guardas de truncado por repeticion.
- Requisito de compatibilidad en tiempo de ejecucion: los loaders MLX antiguos que omiten la cuantizacion de `audio_tower` no pueden cargar los pesos de audio de 8 bits; es necesario usar una version actual de `mlx-audio` o un loader Swift que respete la cuantizacion por capa.
- Cobertura de benchmarks limitada: todas las mediciones se realizaron en un M5 Max de 128 GB; no se han probado latencias de swap bajo presion severa de memoria en Macs de 8 GB.
- Licencia Apache 2.0: permite uso comercial, pero conviene verificar las condiciones de los modelos base y del ajuste TermFT upstream.
- No se dispone de datos sobre sesgos, tasas de alucinacion fuera de silencio puro ni rendimiento en contextos de audio muy largos.
- El recuento de parametros de 1,7B procede del nombre del modelo base y no esta verificado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/KTrox/Qwen3-ASR-1.7B-TermFT-a8t8-mlx
- Modelo base TermFT: https://huggingface.co/MoYoYoTech/Qwen3-ASR-1.7B-TermFT-MLX-8bit
- Modelo base original: https://huggingface.co/Qwen/Qwen3-ASR-1.7B
- Baseline de 4 bits: https://huggingface.co/mlx-community/Qwen3-ASR-1.7B-4bit
- Alternativa para 8 GB: https://huggingface.co/KTrox/Qwen3-ASR-0.6B-a8t4-mlx
- Alternativa para 8 GB: https://huggingface.co/KTrox/Rumble-2-Flash-a8t8-mlx
- Alternativa para 8 GB: https://huggingface.co/Alkd/Qwen3-ASR-1.7B-audio8-text4-mlx
- Web oficial de Attunz: https://attunz.com/
