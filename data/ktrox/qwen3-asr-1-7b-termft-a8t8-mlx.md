# KTrox/Qwen3-ASR-1.7B-TermFT-a8t8-mlx

## Resumen

Qwen3-ASR-1.7B-TermFT-a8t8-mlx es un checkpoint de reconocimiento automático del habla (ASR) en streaming, empaquetado en formato MLX para Apple Silicon y optimizado con cuantización mixta de 8 bits (encoder de audio en 8 bits afín con `group_size=64` y decoder de texto en 8 bits afín). Lo publica el usuario KTrox sobre los pesos de MoYoYoTech/Qwen3-ASR-1.7B-TermFT-MLX-8bit, que a su vez derivan del modelo base Qwen/Qwen3-ASR-1.7B. El modelo está pensado para el runtime Attunz y para dictado técnico multilingüe en Macs con memoria unificada.

Su relevancia radica en que la conversión estándar a MLX omite la cuantización del bloque `audio_tower`, manteniendo el encoder en BF16 y disparando el consumo de memoria. Al cuantizar las capas lineales divisibles por 64 del encoder a 8 bits, este build reduce la memoria pico de inferencia en 1,28 GB (-28,2 %) y el tamaño en disco en 293 MB (-11,9 %) sin pérdida de precisión medible (0,00 % de pérdida en la tasa de error media de 16 idiomas sobre FLEURS-50). Además, incorpora compatibilidad con hotwords y con decodificación especulativa DFlash de 8 bits.

El modelo cubre 16 idiomas (chino, inglés, japonés, coreano, español, francés, alemán, portugués, ruso, italiano, árabe, hindi, vietnamita, tailandés, indonesio y turco) y se distribuye con licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (modelo ASR basado en Qwen3-ASR, con `audio_tower` y decoder de texto; detalles internos no especificados en la información proporcionada) |
| Parametros totales | 1,7B (según el nombre del modelo; el recuento de parámetros no está verificado) |
| Parametros activos | No aplica (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | 8 bits afín en encoder de audio (`group_size=64`) y 8 bits afín en decoder de texto |
| Idiomas soportados | zh, en, ja, ko, es, fr, de, pt, ru, it, ar, hi, vi, th, id, tr |
| Licencia | Apache 2.0 |
| Formato de pesos | MLX safetensors (librería `mlx`; tamaño del repo 2,2 GB) |

## Arquitectura y entrenamiento

No se dispone de detalles sobre la arquitectura interna más allá de que el modelo es un ASR con un componente `audio_tower` (encoder de audio) y un decoder de texto, ambos cuantizados a 8 bits en este checkpoint. El modelo base es Qwen/Qwen3-ASR-1.7B, sobre el que se aplicó un ajuste fino (TermFT) y posteriormente una cuantización MLX de 8 bits por MoYoYoTech. Este repositorio de KTrox realiza únicamente la cuantización adicional del `audio_tower` a 8 bits afín.

No se especifican en la información proporcionada el número de tokens de entrenamiento, la composición del dataset ni si hubo etapas de RLHF o DPO. Como innovación técnica destacable, el build es compatible con decodificación especulativa DFlash de 8 bits mediante un drafter de 368 MiB (`qwen3-asr-1.7b-dflash-8bit`), que alcanza una aceleración de 3,69x con una tasa de aceptación del 88,4 % en audio de 41 s. También incorpora mecanismos de supresión de alucinación en silencio (0,0 % de falsos disparos en silencio puro, frente al 100 % de checkpoints Qwen3-ASR sin gating).

## Capacidades

- Reconocimiento automático del habla en streaming y en modo offline.
- Soporte multilingüe en 16 idiomas, con detección automática de idioma (`language=None`) y opción de fijar el idioma explícitamente.
- Dictado técnico con hotwords personalizadas y terminología de dominio (tasa de acierto de terminología del 76,9 % en pruebas de dictado real).
- Code-switching chino-inglés en dictado técnico.
- Compatibilidad con decodificación especulativa DFlash de 8 bits para reducir la latencia de parada a final.
- Supresión de alucinaciones en silencio puro.
- Integración con el runtime Attunz y con `mlx-audio` (API `mlx_audio.stt`).
- No se documentan capacidades de tool calling, agentes ni visión en la información proporcionada.

## Casos de uso

- Dictado técnico para desarrolladores: el modelo reconoce nombres de frameworks, identificadores de código y jerga de dominio gracias al ajuste fino TermFT y a las hotwords personalizadas, con una precisión del 84,6 % en grabaciones reales de dictado.
- Transcripción en streaming en tiempo real en macOS: con el drafter DFlash de 8 bits, la latencia mediana de parada a texto final es de 163 ms, adecuada para aplicaciones de dictado interactivo en Swift.
- Subtitulado y transcripción multilingüe: cubre 16 idiomas con una tasa de error media del 5,42 % en FLEURS-50, útil para pipelines de transcripción de contenido audiovisual en varios idiomas.
- Atención al cliente con transcripción de llamadas: la supresión de alucinaciones en silencio (0,0 % de falsos disparos) evita transcripciones espurias en segmentos sin voz, importante en grabaciones telefónicas con pausas.
- Aplicaciones de accesibilidad en Apple Silicon: el modelo cabe en Macs con 16 GB o más de memoria unificada y reduce el consumo pico a 3,26 GB, lo que facilita su integración en herramientas de dictado locales sin conexión.
- Procesamiento de audio en dispositivos con memoria limitada: la reducción del 28,2 % en memoria pico respecto al upstream permite ejecutar el modelo en equipos donde la versión BF16 del encoder no cabría.
- Evaluación de terminología especializada: el soporte de hotwords y la métrica de tasa de acierto de terminología permiten usarlo en dominios con vocabulario cerrado (médico, legal, técnico) siempre que se configuren las listas de términos.

## Benchmarks y rendimiento

Los datos provienen de mediciones del autor en un Apple M5 Max (128 GB, macOS 27.2.1) con FLEURS-50 (800 enunciados) y replay de streaming en Swift Release.

| Metrica | Upstream TermFT-MLX-8bit (audio BF16) | Baseline Qwen3-1.7B-4bit (audio BF16) | Este modelo (TermFT-a8t8) |
|---|---:|---:|---:|
| Tamano en disco | 2,46 GB | 1,60 GB | 2,17 GB |
| Memoria pico FLEURS-50 | 4.539 MB | 3.656 MB | 3.258 MB |
| Memoria mediana FLEURS-50 | 4.008 MB | 3.141 MB | 2.911 MB |
| Error medio 16 idiomas FLEURS-50 | 5,42 % | 6,65 % | 5,42 % |
| FLEURS-50 ZH / EN | 6,48 % / 3,65 % | 7,14 % / 3,92 % | 6,43 % / 3,65 % |
| Precision streaming Swift (con hotwords) | — | 76,7 % | 84,6 % |
| Tasa de acierto de terminologia (Swift) | — | 65,4 % | 76,9 % |
| Latencia mediana parada-final (con DFlash) | — | 188 ms | 163 ms |

Otros datos del autor: 5,52 % CER en FLEURS chino completo y 3,00 % WER en FLEURS inglés completo; 110/110 aciertos en pruebas de autodetección de idioma sobre FLEURS; aceleración de 3,69x con tasa de aceptación del 88,4 % usando el drafter DFlash en audio de 41 s.

## Requisitos de hardware

- VRAM/memoria unificada estimada: memoria pico de 3.258 MB en FLEURS-50; proceso nativo completo con buffer de streaming y drafter DFlash entre 3,5 y 3,8 GB.
- GPU recomendadas: Apple Silicon con memoria unificada de 16 GB o más, especialmente M1/M2/M3 Pro, M4 y M5 con ancho de banda de 100 GB/s o superior.
- No cabe en GPUs consumer NVIDIA: el formato es MLX, exclusivo de Apple Silicon.
- En Macs de 8 GB no se recomienda bajo multitarea intensa; el autor sugiere alternativas como KTrox/Qwen3-ASR-0.6B-a8t4-mlx (1,5 GB), KTrox/Rumble-2-Flash-a8t8-mlx (1,4 GB) o Alkd/Qwen3-ASR-1.7B-audio8-text4-mlx (2,6 GB).
- Opciones de despliegue: `mlx-audio` (API `mlx_audio.stt.load`) o un loader MLX en Swift que respete las entradas de `quantization` por capa. Los loaders MLX antiguos que omiten la cuantización de `audio_tower` no pueden cargar estos pesos.
- Latencia: 163 ms de mediana de parada a final en streaming Swift con DFlash; 188 ms para el baseline de 4 bits.
- Throughput: no disponible (solo se reporta la aceleración relativa de 3,69x con DFlash).

## Comparativa con modelos similares

| Modelo | Parametros | Idiomas | Memoria pico (FLEURS-50) | Error medio 16 idiomas | Licencia | Formato |
|---|---|---|---|---|---|---|
| KTrox/Qwen3-ASR-1.7B-TermFT-a8t8-mlx (este) | 1,7B | 16 | 3.258 MB | 5,42 % | Apache 2.0 | MLX 8-bit |
| MoYoYoTech/Qwen3-ASR-1.7B-TermFT-MLX-8bit | 1,7B | 16 | 4.539 MB | 5,42 % | Apache 2.0 | MLX 8-bit (audio BF16) |
| mlx-community/Qwen3-ASR-1.7B-4bit | 1,7B | 16 | 3.656 MB | 6,65 % | Apache 2.0 | MLX 4-bit (audio BF16) |
| Alkd/Qwen3-ASR-1.7B-audio8-text4-mlx | 1,7B | no disponible | no disponible | no disponible | no disponible | MLX (audio 8-bit, texto 4-bit) |
| KTrox/Qwen3-ASR-0.6B-a8t4-mlx | 0,6B | zh + hotwords | no disponible | no disponible | no disponible | MLX (audio 8-bit, texto 4-bit) |

Frente al upstream TermFT-MLX-8bit, este modelo mantiene la misma precisión (5,42 % de error medio) con 1,28 GB menos de memoria pico y 293 MB menos de disco. Frente al baseline de 4 bits, gana 1,23 puntos porcentuales de error medio y 7,9 puntos de precisión en dictado real con hotwords, a costa de unos 400 MB adicionales de memoria pico.

## Limitaciones y advertencias

- En Macs de 8 GB con multitarea intensa el proceso completo puede alcanzar 3,5-3,8 GB; el autor recomienda modelos más pequeños en ese escenario.
- Se detectó un caso de error de autodetección de idioma o bucle en una muestra de audiolibro en inglés de 23,3 s; conviene fijar `language` cuando se conozca y mantener guardas de truncado por repetición.
- Los loaders MLX antiguos que omiten la cuantización de `audio_tower` no pueden cargar los pesos de 8 bits; se requiere una versión actual de `mlx-audio` o un loader Swift que respete la configuración por capa.
- Todas las mediciones se realizaron en un M5 Max de 128 GB; no se ha probado la latencia de swap bajo presión de memoria en Macs de 8 GB.
- El recuento de parámetros no está verificado y no debe inferirse el tamaño de los pesos ni la VRAM a partir de él.
- No se documentan sesgos conocidos ni riesgos de alucinación en voz distinta del silencio puro; el riesgo de alucinación en audio con ruido o música no está cuantificado en la información proporcionada.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar las condiciones de los modelos base (Qwen3-ASR-1.7B y el ajuste TermFT) antes de desplegar en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/KTrox/Qwen3-ASR-1.7B-TermFT-a8t8-mlx
- Modelo base intermedio: https://huggingface.co/MoYoYoTech/Qwen3-ASR-1.7B-TermFT-MLX-8bit
- Modelo base original: https://huggingface.co/Qwen/Qwen3-ASR-1.7B
- Baseline de 4 bits: https://huggingface.co/mlx-community/Qwen3-ASR-1.7B-4bit
- Alternativa para 8 GB (0,6B): https://huggingface.co/KTrox/Qwen3-ASR-0.6B-a8t4-mlx
- Alternativa para 8 GB (Rumble-2-Flash): https://huggingface.co/KTrox/Rumble-2-Flash-a8t8-mlx
- Alternativa audio8-text4: https://huggingface.co/Alkd/Qwen3-ASR-1.7B-audio8-text4-mlx
- Sitio oficial de Attunz: https://attunz.com/
