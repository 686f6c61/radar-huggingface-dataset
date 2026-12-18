# debdut/nemotron-3.5-asr-streaming-0.6b-q6

## Resumen

Nemotron-3.5-ASR-Streaming-0.6B MLX (q6) es una conversión cuantizada en formato MLX Safetensors del modelo de reconocimiento automático de voz `nvidia/nemotron-3.5-asr-streaming-0.6b`, publicada por el usuario de Hugging Face `debdut`. El modelo base es un sistema ASR en streaming basado en arquitectura FastConformer-RNNT, diseñado para transcribir audio en tiempo real con latencia controlable mediante el parámetro `lookahead`.

La versión publicada aplica cuantización de 6 bits con `group_size=64`, reduciendo el peso en disco a 537,1 MB (0,5 GB en el repositorio) y un uso pico de memoria de 1009,7 MB, con un rendimiento de 56,5 RTFx. Está orientada a despliegue local en Apple Silicon mediante MLX, e incluye soporte multilingüe con acondicionamiento por idioma (`--lang`) y modo streaming.

El interés de esta ficha radica en que documenta una variante cuantizada de un modelo ASR en streaming de NVIDIA, con métricas de WER/CER publicadas por el autor de la conversión, aunque con calidad muy desigual entre idiomas y con datos de licencia no disponibles en el repositorio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | FastConformer-RNNT (streaming, `sliding_window=57`) |
| Parametros totales | 151.798.688 (metadatos del Hub) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (ventana deslizante de 57 frames en streaming) |
| Tipos de cuantizacion | MLX q6 (`group_size=64`, media 6,73 bits) |
| Idiomas soportados | Multilingüe (`en`, `hi`, `ja`, `zh`; europeos/árabe vía `prompt_dictionary`; `bn`, `kn`, `ml`, `mr`, `ta`, `te`, `th` fuera del vocabulario SentencePiece) |
| Licencia | no disponible |
| Formato de pesos | safetensors (MLX) |

## Arquitectura y entrenamiento

El modelo base es un sistema de reconocimiento automático de voz en streaming con arquitectura FastConformer-RNNT. FastConformer es una variante del encoder Conformer con downsampling de 8x que reduce la longitud de secuencia antes de la capa de atención, lo que permite procesar audio con menor coste computacional. La cabeza RNNT (Recurrent Neural Network Transducer) permite decodificación incremental sin necesidad de segmentar el audio en bloques completos, lo que habilita la transcripción en streaming.

El modo streaming se controla mediante `sliding_window=57` y un parámetro `lookahead` con valores permitidos en `[0, 3, 6, 13]`, que ajusta el compromiso entre latencia y precisión. El modelo acepta acondicionamiento por idioma mediante `--lang` y un `prompt_dictionary` para idiomas adicionales. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO en la información proporcionada.

La versión publicada por `debdut` es una cuantización MLX de 6 bits con `group_size=64`, que preserva las funcionalidades de streaming y acondicionamiento por idioma del modelo original.

## Capacidades

- Reconocimiento automático de voz en streaming con latencia configurable mediante `lookahead` en `[0, 3, 6, 13]`.
- Transcripción multilingüe: inglés (`en`), hindi (`hi`), japonés (`ja`) y chino (`zh`) como subconjunto soportado; idiomas europeos y árabe mediante `prompt_dictionary`.
- Acondicionamiento por idioma mediante el parámetro `--lang` (por ejemplo, `en-US`).
- Modo streaming activable con `--stream`.
- Decodificación RNNT incremental, adecuada para audio continuo.
- No se documentan capacidades de tool calling, agentes, visión ni audio más allá de la transcripción ASR.

## Casos de uso

- Transcripción en tiempo real en Apple Silicon: el modelo se ejecuta con MLX y un pico de memoria de aproximadamente 1 GB, lo que permite integrarlo en aplicaciones de escritorio en macOS para dictado o subtitulado en directo con latencia controlada mediante `lookahead`.
- Subtitulado de video con baja latencia: el modo streaming con `lookahead` ajustable permite generar subtítulos incrementales mientras se reproduce el audio, equilibrando retardo y precisión según el caso.
- Procesamiento por lotes de audio en inglés e hindi: con WER de 7,7% en inglés y 10,6% en hindi, el modelo es adecuado para transcripción de grabaciones en estos idiomas en entornos con recursos limitados.
- Integración en pipelines locales de ASR: al ocupar 537,1 MB en disco y cargar en 0,01 s, puede desplegarse en flujos de procesamiento de audio en local sin depender de servicios en la nube.
- Prototipado de sistemas de voz para idiomas europeos o árabe: mediante `prompt_dictionary` se pueden explorar transcripciones en idiomas no incluidos en el subconjunto principal, aunque sin métricas de calidad publicadas para esos casos.
- Evaluación comparativa de cuantizaciones: el repositorio publica métricas de bits medios, memoria, RTFx y WER/CER, lo que permite usar esta variante como referencia en estudios de compresión de modelos ASR.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---:|
| Bits medios | 6,73 |
| Tamano en disco (MB) | 537,1 |
| Memoria pico (MB) | 1009,7 |
| Tiempo de carga (s) | 0,01 |
| RTFx | 56,5 |
| WER global 11 idiomas (%) | 72,16 |
| CER global 11 idiomas (%) | 72,77 |

Desglose por idioma del subconjunto soportado:

| Idioma | WER (%) | CER (%) |
|---|---:|---:|
| `en` | 7,7 | 3,7 |
| `hi` | 10,6 | 3,4 |
| `ja` | 95,5 | 18,2 |
| `zh` | 75,0 | 25,1 |

## Requisitos de hardware

- VRAM/memoria estimada para inferencia: aproximadamente 1009,7 MB de pico según la model card (equivalente a unos 1 GB).
- Tamaño en disco: 537,1 MB para los pesos cuantizados en q6.
- GPU recomendadas: no se especifican GPU concretas; el formato MLX está orientado a Apple Silicon (chips M1, M2, M3, M4 y posteriores).
- Cabe en GPU de consumo: sí, en equipos Apple Silicon con memoria unificada; no se documenta compatibilidad con GPU NVIDIA o AMD en esta variante.
- Opciones de despliegue: inferencia mediante MLX con el script `scripts/nemotron_mlx_infer.py` incluido en el repositorio; descarga mediante `hf download` con `HF_ENDPOINT` configurable.
- Latencia y throughput: RTFx de 56,5 y tiempo de carga de 0,01 s según la model card; la latencia en streaming depende del valor de `lookahead` elegido.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / streaming | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Nemotron-3.5-ASR-Streaming-0.6B MLX (q6) | 151.798.688 | Streaming, `sliding_window=57`, `lookahead` en `[0,3,6,13]` | WER en 7,7%, hi 10,6%, ja 95,5%, zh 75,0% | no disponible | Hugging Face (`debdut/...`) |
| `nvidia/nemotron-3.5-asr-streaming-0.6b` (base) | no disponible en la información | Streaming FastConformer-RNNT | no disponible | no disponible | Hugging Face (NVIDIA) |
| Otras variantes ASR en streaming | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos suficientes en la información proporcionada para comparar con alternativas concretas de la misma categoría (por ejemplo, Whisper o modelos ASR en streaming de otros proveedores). La única comparación posible es con el modelo base del que deriva, cuyas métricas de rendimiento no están incluidas en la información disponible.

## Limitaciones y advertencias

- Calidad muy desigual entre idiomas: el WER global de 72,16% en 11 idiomas está muy por encima del 7,7% en inglés, con japonés en 95,5% y chino en 75,0%, lo que indica un rendimiento deficiente en esos idiomas.
- Idiomas fuera del vocabulario SentencePiece: `bn`, `kn`, `ml`, `mr`, `ta`, `te` y `th` están marcados como OOV, por lo que no deben usarse en producción.
- Licencia no disponible: no se especifica la licencia del modelo ni de la conversión, lo que impide confirmar si el uso comercial está permitido.
- Riesgo de alucinación en ASR: como todo modelo RNNT, puede generar transcripciones plausibles pero incorrectas en audio ruidoso o con acentos no representados en el entrenamiento.
- Dependencia de MLX: esta variante está orientada a Apple Silicon; no se documenta compatibilidad con otros backends de inferencia.
- Datos de entrenamiento no disponibles: no se conoce el número de tokens, la composición del dataset ni si hubo ajuste con RLHF/DPO, lo que limita la evaluación de sesgos.
- Repositorio con 0 descargas y 0 likes: no hay evidencia de uso comunitario ni validación externa de las métricas publicadas.

## Enlaces

- Hugging Face: https://huggingface.co/debdut/nemotron-3.5-asr-streaming-0.6b-q6
- Modelo base: https://huggingface.co/nvidia/nemotron-3.5-asr-streaming-0.6b
