# eliehabib/cohere-transcribe-2.0-nano-localscribe-trellis

## Resumen

Cohere Transcribe 2.0 Nano (Local Scribe Nano) es un paquete preempaquetado para Apple Silicon Metal del modelo de reconocimiento automático del habla (ASR) `CohereLabs/cohere-transcribe-2.0-nano`, publicado por el usuario `eliehabib` como derivado del modelo base de Cohere Labs bajo licencia Apache 2.0. El paquete está orientado a su uso con Local Scribe, una aplicación de transcripción local para macOS, y emplea cuantización Trellis de 3 bits para reducir el peso del modelo a 190,9 MB, un 4,64× menos que en FP16 (885,8 MB).

El modelo base es un encoder-decoder de tipo Conformer de aproximadamente 0,7B de parámetros. En esta variante, el encoder (24 capas Conformer) se cuantiza con GPTQ Trellis de ventana deslizante de 12 bits con rotación H32 (`tr3_l12_g128`, escalas `i8` por grupo de 128 y codebooks deduplicados de 8 KB), mientras que el decoder se mantiene en Q4. La relevancia de esta ficha radica en que demuestra que una cuantización agresiva de 3 bits puede igualar o superar ligeramente la precisión del modelo en FP16 en tareas de ASR multilingüe, con una huella de memoria muy reducida para ejecución local en hardware de consumo.

No se dispone de información sobre la arquitectura exacta del decoder, los datos de entrenamiento ni el pipeline declarado en Hugging Face (aparece como "no disponible").

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder-decoder ASR; encoder Conformer de 24 capas + decoder Q4 (tipo de decoder no disponible) |
| Parametros totales | Aproximadamente 0,7B (según el modelo base) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Encoder: GPTQ Trellis 3 bits (`tr3_l12_g128`, ventana deslizante 12 bits, rotación H32, escalas i8 por grupo de 128); Decoder: Q4 |
| Idiomas soportados | No disponibles en la ficha; el modelo base está orientado a ASR multilingüe (evaluado en FLEURS-14, dialectos árabes y ArzEn-104) |
| Licencia | Apache 2.0 |
| Formato de pesos | Bundle preempaquetado para Apple Silicon Metal (formato concreto no disponible; tamaño del repo 0,2 GB) |

## Arquitectura y entrenamiento

El modelo base `CohereLabs/cohere-transcribe-2.0-nano` es un sistema ASR de tipo encoder-decoder con un encoder Conformer de 24 capas. Esta variante de Local Scribe no modifica la arquitectura, sino que aplica una cuantización post-entrenamiento específica para Apple Silicon: el encoder se comprime con GPTQ Trellis de 3 bits con rotación H32, ventana deslizante de 12 bits, escalas `i8` por grupo de 128 y codebooks deduplicados de 8 KB; el decoder se cuantiza a Q4. El resultado son 190,9 MB de pesos frente a 885,8 MB en FP16 y 254,4 MB en la versión Nano Q4.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, ni si el modelo base utilizó RLHF, DPO u otras técnicas de alineación. Tampoco se detallan innovaciones técnicas del modelo base más allá de la propia cuantización Trellis.

## Capacidades

- Reconocimiento automático del habla (ASR) en modo encoder-decoder.
- Transcripción multilingüe: el modelo base se ha evaluado en FLEURS-14 (14 idiomas), dialectos árabes y ArzEn-104 (árabe-inglés code-switching).
- Ejecución local en Apple Silicon mediante Metal, orientada a la aplicación Local Scribe.
- Cuantización de 3 bits en el encoder con precisión comparable a FP16 en los conjuntos de evaluación publicados.
- No se documentan capacidades de generación de texto, razonamiento, código, visión, tool calling, agentes ni modo de pensamiento (thinking mode).

## Casos de uso

- Transcripción local en macOS: el bundle está diseñado para ejecutarse en Apple Silicon vía Metal con Local Scribe, lo que permite transcribir audio sin enviar datos a la nube y con una huella de 190,9 MB de pesos.
- Subtitulado y actas de reuniones en portátiles: al caber en memoria unificada de equipos Apple con GPU integrada, es adecuado para transcribir grabaciones largas en local sin GPU dedicada.
- Procesamiento de audio multilingüe: los resultados en FLEURS-14 (5,28 % de tasa de error) y en dialectos árabes (30,63 %) lo hacen útil para aplicaciones que necesitan cubrir varios idiomas y variantes dialectales.
- Investigación en cuantización extrema: sirve como referencia reproducible de que un encoder Conformer cuantizado a 3 bits con Trellis mantiene la precisión de FP16, útil para estudios sobre compresión de modelos ASR.
- Integración en pipelines de transcripción offline: al ser un paquete autocontenido con licencia Apache 2.0, puede incorporarse a herramientas de línea de comandos o scripts de procesamiento por lotes en entornos sin conexión.
- Prototipado de asistentes de voz en dispositivos: su tamaño reducido permite experimentar con ASR embebido en aplicaciones de escritorio antes de escalar a modelos mayores.

## Benchmarks y rendimiento

Datos de precisión publicados en la model card (tasa de error, menor es mejor; 1.904 clips de held-out):

| Conjunto | Local Scribe Nano (Trellis 3-bit) | FP16 | Nano Q4 |
|---|---|---|---|
| FLEURS-14 held-out | 5,28 % | 5,28 % | No disponible |
| Arabic Dialects held-out | 30,63 % | 30,72 % | No disponible |
| ArzEn-104 | 34,29 % | 34,84 % | 34,34 % |

No se han publicado resultados de benchmarks adicionales (por ejemplo, MMLU, HumanEval o GSM8K, que no aplican a un modelo ASR) en la información disponible.

## Requisitos de hardware

- VRAM/memoria: 190,9 MB de pesos en cuantización Trellis 3-bit (encoder) + Q4 (decoder); el consumo total en memoria unificada depende del runtime y del audio procesado, pero es inferior al de la versión Q4 (254,4 MB) y muy inferior a FP16 (885,8 MB).
- GPU recomendadas: Apple Silicon con soporte Metal (chips de la serie M de Apple). No se documenta soporte para GPU NVIDIA (A100, H100, RTX 4090) en esta variante.
- Cabe en hardware de consumo: sí, en equipos Apple Silicon con memoria unificada; no se especifican modelos concretos de chip.
- Opciones de despliegue: Local Scribe (aplicación para macOS); no se documentan vLLM, llama.cpp, Ollama ni TGI para este bundle.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Precisión ASR | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Local Scribe Nano (Trellis 3-bit) | ~0,7B | No disponible | FLEURS-14 5,28 %; ArzEn-104 34,29 % | Apache 2.0 | Hugging Face (bundle Metal) |
| Cohere Transcribe 2.0 Nano (FP16) | ~0,7B | No disponible | FLEURS-14 5,28 %; ArzEn-104 34,84 % | Apache 2.0 | Hugging Face (modelo base) |
| Cohere Transcribe 2.0 Nano (Q4) | ~0,7B | No disponible | ArzEn-104 34,34 % | Apache 2.0 | Hugging Face |
| Whisper (variantes de tamaño similar) | No disponible | No disponible | No disponible | MIT (según variante) | Hugging Face |

La comparativa con modelos de terceros (por ejemplo, Whisper) no está respaldada por datos en la información proporcionada; los únicos datos verificables son las tres variantes del propio modelo.

## Limitaciones y advertencias

- El paquete está específicamente orientado a Apple Silicon Metal; no se documenta funcionamiento en GPU NVIDIA, CPU genérica ni otros backends.
- La precisión en dialectos árabes (30,63 % de tasa de error) y en ArzEn-104 (34,29 %) es notablemente inferior a la de FLEURS-14 (5,28 %), lo que indica un rendimiento desigual según idioma y variante.
- No se dispone de información sobre sesgos, riesgo de alucinación en transcripción, ni comportamiento con audio ruidoso o solapamiento de hablantes.
- La licencia Apache 2.0 permite uso comercial, pero el bundle depende funcionalmente de Local Scribe y de su soporte para el formato de pesos; conviene verificar la compatibilidad antes de integrarlo en producción.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y no se ha publicado información sobre mantenimiento, versionado ni soporte del autor.
- No se documentan idiomas soportados oficialmente en la ficha, por lo que la cobertura multilingüe debe validarse empíricamente antes de usarla en producción.

## Enlaces

- Hugging Face: https://huggingface.co/eliehabib/cohere-transcribe-2.0-nano-localscribe-trellis
- Modelo base: https://huggingface.co/CohereLabs/cohere-transcribe-2.0-nano
- Repositorio Local Scribe: https://github.com/koala73/localscribe
