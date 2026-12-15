# KTrox/Rumble-2-Flash-a8t8-mlx

## Resumen

Rumble-2-Flash-a8t8-mlx es un checkpoint de reconocimiento automático del habla (ASR) multilingüe y en streaming, cuantizado y empaquetado por KTrox para Apple Silicon mediante MLX. Deriva de TypeWhisper/Rumble-2-Flash-8bit, que a su vez procede de Reson8/Rumble-2-Flash, un modelo podado y afinado a partir de Qwen/Qwen3-ASR-0.6B. La aportación de esta variante es cuantizar las capas lineales del `audio_tower` de BF16 a 8 bits afines con `group_size=64`, manteniendo el decodificador de texto también en 8 bits (de ahí "a8t8").

El resultado es un modelo de 545 MB en disco que alcanza un 5,80 % de tasa de error media en 12 idiomas no chinos y un 6,89 % en los 16 idiomas de FLEURS, prácticamente igual que Qwen3-1.7B-4bit (5,86 %) con menos de la mitad de huella de memoria. Está pensado para Macs de 8 GB o 16 GB que necesitan dictado multilingüe con baja latencia (54 ms de latencia de finalización y RTF de 0,0110 en FLEURS-50).

Es relevante porque demuestra que una cuantización agresiva y selectiva del encoder de audio apenas degrada la precisión (0,09 puntos porcentuales frente al upstream) mientras reduce el uso de memoria un 35 % en pico y acelera la inferencia un 27 %.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ASR basado en Qwen3-ASR-0.6B (encoder de audio `audio_tower` + decodificador de texto), podado y afinado |
| Parametros totales | No disponible (el recuento de parámetros del repo no está verificado; no se infiere del tamaño de pesos) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | 8-bit afín en `audio_tower` (`group_size=64`) y decodificador de texto en 8 bits; formato a8t8 |
| Idiomas soportados | ja, ko, es, fr, de, pt, ru, it, vi, th, id, tr, en, zh (14 idiomas) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (librería MLX) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura de Qwen3-ASR-0.6B: un encoder de audio (`audio_tower`) que procesa la señal de voz y un decodificador de texto que genera la transcripción. Sobre esa base, Reson8/Rumble-2-Flash aplicó poda y ajuste fino multilingüe, y TypeWhisper realizó la conversión inicial a MLX en 8 bits. KTrox añade únicamente la cuantización a 8 bits afines de las capas lineales del `audio_tower` con `group_size=64`.

No se dispone de datos sobre el número de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas de RLHF o DPO. La innovación técnica destacable es la cuantización selectiva del encoder de audio, que reduce el tamaño en disco de 715 MB a 545 MB (-23,9 %) y el pico de memoria en FLEURS-50 de 2.476 MB a 1.609 MB (-35,0 %), con una pérdida de precisión de solo 0,09 puntos porcentuales en los 12 idiomas no chinos.

## Capacidades

- Reconocimiento automático del habla en streaming con baja latencia (54 ms de latencia de finalización).
- Transcripción multilingüe en 14 idiomas: japonés, coreano, español, francés, alemán, portugués, ruso, italiano, vietnamita, tailandés, indonesio, turco, inglés y chino.
- Detección automática de idioma cuando el parámetro `language` se deja vacío, útil en flujos con mezcla de idiomas.
- Modo monolingüe con selección explícita de idioma para dictado.
- Inferencia acelerada en Apple Silicon mediante MLX.
- No soporta inyección de hotwords personalizadas: la arquitectura podada de Rumble-2-Flash se degrada con prompting de contexto, por lo que debe mantenerse desactivada.

## Casos de uso

- Dictado multilingüe en Macs de 8 GB o 16 GB: el modelo cabe en 1,23-1,61 GB de RAM pico y ofrece transcripción en tiempo real en japonés, coreano y lenguas europeas y del sudeste asiático, ideal para usuarios con equipos de memoria limitada.
- Subtitulado y transcripción de reuniones en streaming: con un RTF de 0,0110 y 54 ms de latencia de finalización, puede alimentar pipelines de subtítulos en directo con retardo imperceptible.
- Aplicaciones de voz en local sin nube: al ejecutarse íntegramente en Apple Silicon con MLX, permite procesar audio sensible sin enviar datos a servidores externos.
- Asistentes de voz para aplicaciones macOS: la integración con `mlx_audio.stt` y el empaquetado para Attunz facilitan el despliegue en apps de escritorio con descarga local en un clic.
- Transcripción de contenido multimedia multilingüe: cubre 14 idiomas con un error medio del 6,89 % en FLEURS, adecuado para indexar vídeos o pódcasts en varios idiomas.
- Sistemas de atención al cliente con entrada de voz: la detección automática de idioma permite atender consultas en distintos idiomas sin configurar el idioma manualmente.
- Prototipado e investigación en ASR de bajo consumo: sirve como referencia para estudiar el impacto de la cuantización del encoder de audio en la precisión, con métricas publicadas frente al upstream.

## Benchmarks y rendimiento

Medidos en Apple M5 Max (128 GB, macOS 27.2.1) sobre FLEURS-50 (16 idiomas, 800 enunciados):

| Metrica | Upstream Rumble-2-Flash-8bit (audio BF16) | Qwen3-0.6B-a8t4 (misma RAM) | Este modelo (Rumble-a8t8) | Delta vs. upstream |
|---|---:|---:|---:|---|
| Tamano en disco | 715 MB | 538 MB | 545 MB | -171 MB (-23,9 %) |
| Memoria pico FLEURS-50 | 2.476 MB | 1.623 MB | 1.609 MB | -867 MB (-35,0 %) |
| Memoria mediana FLEURS-50 | 1.954 MB | 1.000 MB | 1.133 MB | -821 MB (-42,0 %) |
| Real-time factor (RTF) | 0,0151 | 0,0154 | 0,0110 | 27,2 % más rápido |
| Error medio 12 idiomas no-ZH | 5,71 % | 11,93 % | 5,80 % | +0,09 pp |
| Error medio 16 idiomas | 6,79 % | 13,05 % | 6,89 % | +0,10 pp |
| WER inglés / CER chino | 5,20 % / 8,60 % | 5,93 % / 7,29 % | 5,38 % / 8,55 % | ZH ligeramente mejor |

Por idioma, el CER en chino es del 8,55 % (frente al 7,29 % de Qwen3-0.6B-a8t4 y el 6,43 % de Qwen3-1.7B-TermFT-a8t8), el error en árabe es del 13,24 % y en hindi del 13,55 %.

## Requisitos de hardware

- Memoria pico en inferencia: 1,23 GB en streaming nativo Swift Release; 1,61 GB en FLEURS-50.
- Memoria mediana: 1,13 GB en FLEURS-50.
- Tamaño en disco: 545 MB.
- GPU recomendadas: Apple Silicon (M5 Max fue el hardware de medición); no se reportan datos para GPUs NVIDIA o AMD.
- Compatibilidad con GPU de consumo: diseñado para Macs de 8 GB y 16 GB de memoria unificada.
- Opciones de despliegue: MLX (`mlx_audio.stt`), app Attunz para macOS; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: RTF de 0,0110 en FLEURS-50 y 54 ms de latencia de finalización.

## Comparativa con modelos similares

| Modelo | Tamano en disco | Memoria pico FLEURS-50 | Error 16 idiomas | Licencia |
|---|---:|---:|---:|---|
| Rumble-2-Flash-8bit (upstream) | 715 MB | 2.476 MB | 6,79 % | Apache-2.0 |
| Qwen3-0.6B-a8t4 | 538 MB | 1.623 MB | 13,05 % | Apache-2.0 (base) |
| Rumble-2-Flash-a8t8-mlx (este) | 545 MB | 1.609 MB | 6,89 % | Apache-2.0 |
| Qwen3-1.7B-4bit | No disponible | No disponible | 5,86 % (12 idiomas no-ZH) | Apache-2.0 (base) |
| Qwen3-1.7B-TermFT-a8t8 | No disponible | No disponible | CER chino 6,43 % | Apache-2.0 (base) |

## Limitaciones y advertencias

- No admite inyección de hotwords personalizadas; para sesgo de terminología debe usarse KTrox/Qwen3-ASR-0.6B-a8t4-mlx o KTrox/Qwen3-ASR-1.7B-TermFT-a8t8-mlx.
- La precisión en chino es inferior a la de los modelos Qwen3 (CER 8,55 % frente a 7,29 % y 6,43 %).
- Árabe (13,24 %) e hindi (13,55 %) son más débiles que en Qwen3-1.7B-TermFT-a8t8.
- No es compatible con el drafter DFlash 1.7B, que solo apunta a la arquitectura de 1,7B.
- Requiere un runtime MLX que respete las entradas de cuantización por capa del `audio_tower`.
- No se dispone de información sobre sesgos, riesgo de alucinación o limitaciones de contexto más allá de lo indicado.
- Licencia Apache-2.0: permite uso comercial con las obligaciones de atribución correspondientes.

## Enlaces

- Hugging Face: https://huggingface.co/KTrox/Rumble-2-Flash-a8t8-mlx
- Modelo base (conversión MLX): https://huggingface.co/TypeWhisper/Rumble-2-Flash-8bit
- Modelo base (podado y afinado): https://huggingface.co/Reson8/Rumble-2-Flash
- Arquitectura base: https://huggingface.co/Qwen/Qwen3-ASR-0.6B
- Alternativa con hotwords: https://huggingface.co/KTrox/Qwen3-ASR-0.6B-a8t4-mlx
- Alternativa 1.7B con fine-tuning de terminología: https://huggingface.co/KTrox/Qwen3-ASR-1.7B-TermFT-a8t8-mlx
- Alternativa para chino de bajo consumo: https://huggingface.co/KTrox/VoxNexus-ASR-zh-28M-v1-mnn
- Sitio oficial de Attunz: https://attunz.com/
