# KTrox/Rumble-2-Flash-a8t8-mlx

## Resumen

Rumble-2-Flash-a8t8-mlx es un checkpoint de reconocimiento automatico del habla (ASR) multilingue y en streaming, cuantizado a 8 bits y empaquetado para Apple Silicon mediante la libreria MLX. Lo publica el usuario KTrox y se deriva de la cadena TypeWhisper/Rumble-2-Flash-8bit, Reson8/Rumble-2-Flash y, en ultima instancia, Qwen/Qwen3-ASR-0.6B, del que hereda la arquitectura base podada y ajustada.

El modelo aplica cuantizacion afin de 8 bits (group_size=64) a las capas lineales del audio_tower, partiendo de BF16, y mantiene el decodificador de texto tambien en 8 bits. Con 545 MB en disco y un pico de 1,23-1,61 GB de RAM, alcanza un 5,80% de tasa de error media en 12 idiomas no chinos y un 6,89% en los 16 idiomas de FLEURS, muy cerca de Qwen3-1.7B-4bit (5,86%) con menos de la mitad de memoria.

Su relevancia actual radica en la eficiencia: reduce un 35% el pico de RAM y un 23,9% el tamano en disco respecto al upstream BF16, con un RTF de 0,0110 (27% mas rapido) y 54 ms de latencia stop-to-final, lo que lo hace apto para Macs de 8 GB en dictado multilingue en tiempo real.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ASR basado en Qwen3-ASR-0.6B (audio_tower + decodificador de texto), podado y ajustado; cuantizacion MLX 8-bit |
| Parametros totales | No disponible (el recuento de parametros del repo no esta verificado y no debe inferirse) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | 8-bit afin (group_size=64) en audio_tower y decodificador de texto |
| Idiomas soportados | ja, ko, es, fr, de, pt, ru, it, vi, th, id, tr, en, zh (14 idiomas) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (MLX) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3-ASR-0.6B, sobre el que Reson8 aplico poda y ajuste fino multilingue para producir Rumble-2-Flash. TypeWhisper realizo la conversion inicial a MLX en 8 bits, y KTrox anadio la cuantizacion afin de 8 bits (group_size=64) a las capas lineales del audio_tower, pasando de BF16 a 8 bits. El resultado es un checkpoint de 545 MB con audio_tower y decodificador de texto ambos en 8 bits.

No se dispone de datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO. La innovacion tecnica destacable es la cuantizacion selectiva del audio_tower que reduce el pico de memoria un 35% y mejora el RTF un 27% respecto al upstream BF16, con una perdida de precision practicamente nula (+0,09 pp en los 12 idiomas no chinos). El modelo esta orientado a streaming ASR y requiere un runtime MLX que respete las entradas de cuantizacion por capa del audio_tower.

## Capacidades

- Reconocimiento automatico del habla multilingue en 14 idiomas (japones, coreano, espanol, frances, aleman, portugues, ruso, italiano, vietnamita, tailandes, indonesio, turco, ingles y chino).
- Streaming ASR con respuesta en tiempo real: RTF de 0,0110 y 54 ms de latencia stop-to-final.
- Deteccion automatica de idioma cuando no se especifica el parametro language, o fijacion explicita para dictado monolingue.
- Flujos de trabajo monolingues o con mezcla de idiomas.
- No soporta inyeccion de hotwords personalizadas: la arquitectura podada de Rumble-2-Flash degrada con context hotword prompting y debe mantenerse desactivada.
- No compatible con el drafter DFlash 1.7B (orientado solo a la arquitectura de 1.7B).
- No dispone de capacidades de vision, audio generativo ni tool calling; es exclusivamente un modelo ASR.

## Casos de uso

- Dictado en tiempo real en Macs de 8 o 16 GB: el modelo cabe en 1,23-1,61 GB de RAM pico y ofrece 54 ms de latencia stop-to-final, adecuado para aplicaciones de dictado nativas en Swift con streaming continuo.
- Transcripcion de reuniones multilingues: con deteccion automatica de idioma o fijacion explicita, puede transcribir conversaciones que mezclan espanol, ingles, frances o aleman en una misma sesion.
- Subtitulado y transcripcion de contenido audiovisual en idiomas europeos y del sudeste asiatico: su cobertura de 14 idiomas y el bajo consumo de memoria permiten procesar audio en dispositivos consumer sin GPU dedicada.
- Asistentes de voz en local para privacidad: al ejecutarse integramente en Apple Silicon con MLX, permite dictado sin enviar audio a la nube, relevante en entornos sanitarios o corporativos.
- Aplicaciones de notas de voz en movilidad: el tamano de 545 MB en disco y el RTF de 0,0110 facilitan la integracion en apps de macOS con requisitos de bateria y memoria ajustados.
- Pipeline de transcripcion por lotes en equipos Apple: el bajo pico de RAM (1,13 GB mediana) permite procesar colas largas de audio en paralelo sin agotar la memoria del sistema.
- Evaluacion comparativa de ASR en investigacion: sirve como referencia de eficiencia precision/memoria para estudiar el impacto de la cuantizacion 8-bit en audio_tower frente a modelos BF16 o de mayor tamano.

## Benchmarks y rendimiento

Medido en Apple M5 Max (128 GB, macOS 27.2.1) sobre FLEURS-50 (16 idiomas, 800 enunciados):

| Metrica | Upstream Rumble-2-Flash-8bit (BF16 audio) | Qwen3-0.6B-a8t4 (mismo RAM) | Rumble-a8t8 (este modelo) | Delta vs. upstream |
|---|---:|---:|---:|---|
| Tamano en disco | 715 MB | 538 MB | 545 MB | -171 MB (-23,9%) |
| Pico de memoria FLEURS-50 | 2.476 MB | 1.623 MB | 1.609 MB | -867 MB (-35,0%) |
| Memoria mediana FLEURS-50 | 1.954 MB | 1.000 MB | 1.133 MB | -821 MB (-42,0%) |
| RTF (menor es mas rapido) | 0,0151 | 0,0154 | 0,0110 | 27,2% mas rapido |
| Error medio 12 idiomas no-ZH | 5,71% | 11,93% | 5,80% | +0,09 pp |
| Error medio 16 idiomas | 6,79% | 13,05% | 6,89% | +0,10 pp |
| WER ingles / CER chino | 5,20% / 8,60% | 5,93% / 7,29% | 5,38% / 8,55% | ZH ligeramente mejor |

Datos adicionales por idioma en FLEURS-50: arabe 13,24% e hindi 13,55%, por detras de Qwen3-1.7B-TermFT-a8t8 (8,47% / 12,48%).

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: 1,23-1,61 GB de RAM pico en streaming nativo Swift Release; 1,13 GB de mediana en FLEURS-50.
- GPU recomendadas: Apple Silicon (M1 en adelante); el benchmark se realizo en Apple M5 Max de 128 GB.
- Cabe en consumer GPU: si, en Macs de 8 GB o 16 GB de memoria unificada; el modelo esta disenado explicitamente para equipos de 8 GB.
- Opciones de despliegue: runtime MLX (libreria mlx_audio.stt) y la aplicacion Attunz para macOS; requiere un runtime MLX que respete las entradas de cuantizacion por capa del audio_tower.
- Latencia y throughput: RTF de 0,0110 y 54 ms de latencia stop-to-final; 27% mas rapido que el upstream BF16.

## Comparativa con modelos similares

| Modelo | Tamano en disco | Pico RAM | Error 16 idiomas | Error 12 no-ZH | Licencia | Disponibilidad |
|---|---:|---:|---:|---:|---|---|
| Rumble-2-Flash-a8t8-mlx | 545 MB | 1.609 MB | 6,89% | 5,80% | Apache-2.0 | Hugging Face (MLX) |
| Qwen3-0.6B-a8t4 | 538 MB | 1.623 MB | 13,05% | 11,93% | Apache-2.0 (base) | Hugging Face (MLX) |
| Rumble-2-Flash-8bit (upstream) | 715 MB | 2.476 MB | 6,79% | 5,71% | Apache-2.0 | Hugging Face (MLX) |
| Qwen3-1.7B-4bit | No disponible | No disponible | ~5,86% (12 idiomas reportado) | No disponible | Apache-2.0 (base) | Hugging Face |

## Limitaciones y advertencias

- No admite inyeccion de hotwords personalizadas: la arquitectura podada degrada con context hotword prompting y debe mantenerse desactivada; si se necesita sesgo de terminologia, el autor recomienda KTrox/Qwen3-ASR-0.6B-a8t4-mlx o KTrox/Qwen3-ASR-1.7B-TermFT-a8t8-mlx.
- Precision en chino inferior a los modelos Qwen3: CER de 8,55% frente a 7,29% de Qwen3-0.6B-a8t4 y 6,43% de Qwen3-1.7B-TermFT-a8t8.
- Arabe (13,24%) e hindi (13,55%) son mas debiles que en Qwen3-1.7B-TermFT-a8t8 (8,47% / 12,48%).
- No compatible con el drafter DFlash 1.7B, orientado exclusivamente a la arquitectura de 1.7B.
- Requiere un runtime MLX que honre las entradas de cuantizacion por capa del audio_tower; otros runtimes pueden no cargar correctamente el checkpoint.
- El recuento de parametros del repositorio no esta verificado y no debe usarse para inferir tamano de pesos ni VRAM.
- Riesgo de alucinacion y sesgos: no se han publicado analisis especificos en la informacion disponible; al ser un modelo ASR, los errores se manifiestan como transcripciones incorrectas en audio ruidoso o con acentos no representados.
- Licencia Apache-2.0: permite uso comercial, pero se recomienda revisar las condiciones de los modelos base (Qwen3-ASR-0.6B, Reson8/Rumble-2-Flash y TypeWhisper/Rumble-2-Flash-8bit) antes de desplegar en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/KTrox/Rumble-2-Flash-a8t8-mlx
- Modelo base MLX upstream: https://huggingface.co/TypeWhisper/Rumble-2-Flash-8bit
- Modelo podado y ajustado upstream: https://huggingface.co/Reson8/Rumble-2-Flash
- Arquitectura base: https://huggingface.co/Qwen/Qwen3-ASR-0.6B
- Alternativa con hotwords: https://huggingface.co/KTrox/Qwen3-ASR-0.6B-a8t4-mlx
- Alternativa 1.7B con ajuste de terminologia: https://huggingface.co/KTrox/Qwen3-ASR-1.7B-TermFT-a8t8-mlx
- Alternativa ultra-baja RAM en chino: https://huggingface.co/KTrox/VoxNexus-ASR-zh-28M-v1-mnn
- Aplicacion Attunz (macOS): https://attunz.com/
- Web oficial: https://attunz.com/
