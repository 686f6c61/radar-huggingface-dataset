# debdut/fluid-speech-pro-mixed_4_8_tight

## Resumen

`fluid-speech-pro-mixed_4_8_tight` es una variante cuantizada en MLX del modelo `FluidVoice-Labs/fluid-speech-pro`, publicada por el usuario `debdut` en Hugging Face. Se trata de un modelo de reconocimiento automático del habla (ASR) basado en la arquitectura Parakeet TDT (Token-and-Duration Transducer), orientado a la transcripción de audio en 25 idiomas europeos.

El modelo conserva las capacidades del original: detección automática de idioma, restauración de puntuación y mayúsculas, marcas de tiempo a nivel de palabra y segmento, y soporte para audio de formato largo. La cuantización `mixed_4_8_tight` reduce el peso en disco a 401,2 MB con una media de 5,12 bits por parámetro, lo que permite ejecutarlo en Apple Silicon con un pico de memoria Metal de 884,4 MB.

Su relevancia radica en que ofrece una alternativa ligera y ejecutable localmente para transcripción multilingüe, con un RTFx de 87,0x y un WER global del 11,86 %. La ficha se centra en los datos disponibles en la model card y los metadatos del Hub; no se ha publicado información sobre licencia, arquitectura detallada ni datos de entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Parakeet TDT (Token-and-Duration Transducer) |
| Parametros totales | 116.115.902 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | MLX cuantizado, variante `mixed_4_8_tight` (avg_bits = 5,12) |
| Idiomas soportados | 25 idiomas europeos: bg, cs, da, de, el, en, es, et, fi, fr, hr, hu, it, lt, lv, mt, nl, pl, pt, ro, ru, sk, sl, sv, uk |
| Licencia | no disponible |
| Formato de pesos | safetensors (variante MLX) |

## Arquitectura y entrenamiento

El modelo emplea la arquitectura Parakeet TDT, un transductor (transducer) de tokens y duraciones que combina un encoder de audio con un predictor y un joint network para emitir tokens junto con su duración. Esta familia de modelos está diseñada específicamente para ASR y permite transcripción sin necesidad de un modelo de lenguaje externo en el bucle de decodificación.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron técnicas de RLHF o DPO. Tampoco se detallan innovaciones técnicas adicionales más allá de las propias de la arquitectura TDT y de la cuantización MLX aplicada. La variante `mixed_4_8_tight` es una cuantización mixta con una media de 5,12 bits por parámetro, que reduce el tamaño en disco a 401,2 MB manteniendo las funcionalidades del modelo original.

## Capacidades

- Transcripción automática del habla (ASR) en 25 idiomas europeos.
- Detección automática de idioma.
- Restauración de puntuación y mayúsculas en la salida.
- Marcas de tiempo a nivel de palabra y de segmento (opción `--timestamps`).
- Soporte para audio de formato largo.
- Inferencia optimizada para Apple Silicon mediante MLX.
- No se documentan capacidades de visión, audio generativo, tool calling ni razonamiento multi-paso.

## Casos de uso

- Transcripción de reuniones y videollamadas: el modelo puede procesar audio de formato largo y devolver marcas de tiempo por palabra y segmento, lo que facilita la generación de actas con referencias temporales.
- Subtitulado automático multilingüe: con 25 idiomas europeos y detección automática de idioma, es adecuado para generar subtítulos en plataformas de contenido con audiencias diversas.
- Indexación y búsqueda de archivos de audio: las marcas de tiempo permiten segmentar grabaciones largas (podcasts, entrevistas, clases) y construir índices buscables.
- Transcripción en dispositivos Apple: al ejecutarse con MLX y un pico de memoria Metal de 884,4 MB, puede integrarse en aplicaciones de escritorio para macOS sin depender de la nube.
- Procesamiento por lotes de archivos de audio: el RTFx de 87,0x indica que puede transcribir audio mucho más rápido que en tiempo real, lo que lo hace viable para pipelines de procesamiento masivo.
- Accesibilidad en tiempo real: la baja latencia de carga (0,02 s) y el rendimiento en Apple Silicon permiten integrarlo en herramientas de transcripción en vivo para personas con discapacidad auditiva.
- Análisis de llamadas de atención al cliente: la puntuación y las marcas de tiempo facilitan la extracción de métricas y la revisión de conversaciones en varios idiomas europeos.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Tamano en disco | 401,2 MB |
| Pico de memoria Metal | 884,4 MB |
| Tiempo de carga | 0,02 s |
| RTFx | 87,0x |
| WER global | 11,86 % |
| CER global | 3,00 % |

WER % / CER % por idioma:

| bg | cs | da | de | el | en | es | et | fi | fr | hr | hu | it | lt | lv | mt | nl | pl | pt | ro | ru | sk | sl | sv | uk |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 13,0/3,4 | 7,5/1,2 | 18,8/4,6 | 3,2/0,7 | 36,2/7,6 | 3,2/0,9 | 5,1/2,4 | 14,6/3,2 | 7,4/0,6 | 8,2/1,8 | 10,0/2,6 | 10,8/3,6 | 0,0/0,0 | 15,3/2,7 | 26,9/6,3 | 20,7/3,6 | 2,7/0,6 | 12,9/4,8 | 8,7/3,3 | 8,2/1,6 | 0,0/0,0 | 9,6/3,2 | 24,6/4,7 | 25,0/8,6 | 0,0/0,0 |

No se han publicado resultados de benchmarks comparativos con otros modelos en la información disponible. Los valores de WER y CER corresponden a la evaluación del propio autor en la model card.

## Requisitos de hardware

- VRAM estimada: 884,4 MB de pico de memoria Metal según la model card; el tamaño en disco es de 401,2 MB.
- GPU recomendadas: Apple Silicon (M1, M2, M3, M4 y superiores) con soporte Metal, dado que la variante está cuantizada en MLX.
- Cabe en GPU de consumo: sí, en cualquier Mac con Apple Silicon; no se documenta soporte para GPU NVIDIA o AMD en esta variante.
- Opciones de despliegue: inferencia MLX mediante el script `parakeet_tdt_mlx_infer.py` incluido en el repositorio; no se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: tiempo de carga de 0,02 s y RTFx de 87,0x en el entorno de evaluación del autor.

## Comparativa con modelos similares

No se dispone de datos de modelos comparables en la información proporcionada. No obstante, por categoría (ASR multilingüe ligero), alternativas habituales serían Whisper (small/medium) o modelos Parakeet de NVIDIA, pero no se han encontrado métricas comparativas en la model card para establecer una comparación rigurosa.

## Limitaciones y advertencias

- La licencia no está especificada en el Hub ni en la model card; no puede asumirse uso comercial sin verificar con el autor original (`FluidVoice-Labs/fluid-speech-pro`).
- El rendimiento es muy desigual entre idiomas: el WER en griego (36,2 %), letón (26,9 %), sueco (25,0 %) y esloveno (24,6 %) es notablemente peor que en inglés (3,2 %), neerlandés (2,7 %) o italiano (0,0 %).
- Los valores de WER de 0,0 % en italiano, rumano y ucraniano deben interpretarse con cautela, ya que pueden reflejar conjuntos de evaluación muy pequeños o poco representativos.
- Es una cuantización mixta de 5,12 bits de media; puede haber una degradación adicional respecto al modelo original no cuantizado, no documentada en la model card.
- Solo se documenta ejecución en MLX (Apple Silicon); no hay soporte confirmado para otras plataformas o backends.
- No se documentan sesgos conocidos, pero al ser un modelo ASR entrenado en idiomas europeos, es probable que tenga un rendimiento inferior en acentos no estándar o en audio con ruido.
- El repositorio tiene 0 descargas y 0 likes, y fue creado en diciembre de 2026; se trata de una publicación reciente sin validación comunitaria.
- No se dispone de información sobre la longitud máxima de audio procesable en una sola pasada.

## Enlaces

- Hugging Face: https://huggingface.co/debdut/fluid-speech-pro-mixed_4_8_tight
- Modelo original referenciado: `FluidVoice-Labs/fluid-speech-pro` (no se proporciona URL directa en la información disponible)
