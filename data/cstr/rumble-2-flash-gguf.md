# cstr/rumble-2-flash-GGUF

## Resumen

Rumble-2-Flash es un modelo de reconocimiento automático del habla (ASR) desarrollado por Reson8, distribuido en este repositorio por el usuario cstr en formato GGUF para su uso con el motor CrispASR. Se trata de un fine-tune de Qwen3-ASR de aproximadamente 0,5 mil millones de parámetros (610.678.800 parámetros reales según safetensors) que combina un codificador de audio de 18 capas con un LLM Qwen3 de 14 capas y un vocabulario reindexado de 99.630 tokens. Cubre 45 idiomas y se publica bajo licencia Apache-2.0.

La relevancia de esta ficha reside en que ofrece una alternativa ligera y cuantizada para transcripción multilingüe en entornos con recursos limitados. El repositorio incluye tres cuantizaciones (F16, Q8_0 y Q4_K) con tamaños que van desde 1,23 GB hasta 468 MB, lo que permite desplegar ASR en CPU o GPU de consumo sin renunciar a una precisión razonable. La versión Q4_K fue re-cuantizada el 8 de diciembre de 2026 con una receta que preserva mayor precisión en tensores sensibles del LLM y del codificador de audio.

El modelo está pensado para integración con CrispASR mediante el backend `qwen3` (o el alias `-m rumble-2-flash`), y admite detección automática de idioma o forzado mediante el flag `-l`. No se incluye la cabeza CTC auxiliar del repositorio original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Codificador de audio de 18 capas + LLM Qwen3 de 14 capas (fine-tune Qwen3-ASR), ventanas de atención de 8 s en el codificador |
| Parametros totales | 610.678.800 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | F16, Q8_0, Q4_K (re-cuantizada el 2026-12-08) |
| Idiomas soportados | 45 idiomas (según model card) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (ggml) |
| Vocabulario | 99.630 tokens (reindexado) |
| Tamaño del repo | 2,8 GB |
| Tamaños de archivo | F16: 1,23 GB; Q8_0: 657 MB; Q4_K: 468 MB |
| Backend | CrispASR (`--backend qwen3`) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura Qwen3-ASR: un codificador de audio de 18 capas que procesa la señal con ventanas de atención de 8 segundos, conectado mediante proyecciones (`proj1`, `proj2`, `audio.conv_out`) a un LLM Qwen3 de 14 capas. El vocabulario fue reindexado a 99.630 tokens. Los tokens de control de Reson8 (`<digits><nofiller><verbatim>`, valores por defecto de la plantilla de chat) abren el turno de sistema; en el GGUF se registran como `qwen3asr.system_prefix`. El forzado de idioma se implementa prellenando el turno del asistente con `language <Name><asr_text>`.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF/DPO en la información proporcionada. La model card únicamente documenta el proceso de conversión a GGUF y la validación de las cuantizaciones, no los detalles del entrenamiento original de Reson8/Rumble-2-Flash. La cabeza CTC auxiliar del repositorio original no se incluye en esta conversión.

## Capacidades

- Reconocimiento automático del habla (ASR) multilingüe en 45 idiomas.
- Detección automática de idioma o forzado mediante el flag `-l` / opción `language` de la plantilla de chat.
- Transcripción de audio corto (clips) y de formato largo (se validó con una grabación de 3 minutos en inglés).
- Control de formato de salida mediante tokens de sistema: dígitos (`digits`), relleno (`filler`) y verbatim (`verbatim`), configurables vía `CRISPASR_QWEN3_SYSTEM_PREFIX`.
- Evaluación con CER para chino (zh), cantonés (yue) y japonés (ja), y WER para el resto de idiomas.
- No se documentan capacidades de tool calling, agentes, visión ni audio más allá de ASR.

## Casos de uso

- Transcripción de reuniones y notas de voz: el modelo procesa clips cortos y grabaciones de varios minutos (se validó con 3 minutos) con detección automática de idioma, adecuado para actas y resúmenes posteriores en pipelines de ASR.
- Subtitulado multilingüe: con 45 idiomas y forzado de idioma por flag, encaja en flujos de generación de subtítulos para vídeo donde se conoce el idioma de origen y se quiere evitar la detección automática.
- Asistentes de voz en dispositivos de consumo: la cuantización Q4_K de 468 MB permite ejecutar ASR en CPU o GPU modesta, habilitando dictado y comandos de voz locales sin depender de la nube.
- Indexación y búsqueda de archivos de audio: transcripción por lotes de archivos de audio para construir índices de texto buscables en archivos corporativos o personales.
- Atención al cliente con transcripción de llamadas: conversión de grabaciones de soporte a texto para análisis de calidad y extracción de entidades, con la opción de forzar el idioma del cliente.
- Investigación lingüística y evaluación de ASR: al ser Apache-2.0 y tener cuantizaciones ligeras, sirve como baseline reproducible para comparar WER/CER entre idiomas y para experimentar con los tokens de control de formato (dígitos, verbatim).

## Benchmarks y rendimiento

Datos publicados en la model card, medidos sobre 42 clips (FLEURS test, primeros 4 archivos de cada uno de 10 idiomas, `jfk.wav` y una grabación de 3 minutos en inglés), CER para zh/yue/ja y WER para el resto, con idioma autodetectado:

| Metrica | F16 | Q4_K anterior | Q4_K actual |
|---|---|---|---|
| Error medio, 41 clips cortos | 0,116 | 0,146 | 0,128 |
| Grabación de 3 minutos | 0,059 | 0,069 | 0,069 |
| Transcripciones vacías | 0 | 0 | 0 |

Validación adicional contra transformers en fp32 sobre `jfk.wav` (inglés), `ko-369.wav` (coreano) y `paraformer_zh.wav` (chino), con idioma autodetectado y forzado: F16 coincide con transformers en todas las etapas de `crispasr-diff` (mel, conv, las 18 bloques del codificador, proyector, ids de prompt, logits del primer paso) con coseno 1,000000 en los tres clips. Las 18 transcripciones (3 cuantizaciones × 6 casos) son idénticas byte a byte a la salida de transformers; el WER de JFK es 0. La puerta de re-cuantización de CrispASR exige: sin salida vacía, media dentro de 0,02, cada idioma dentro de 0,10 y formato largo dentro de 0,05.

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible, dado que es un modelo ASR y no un LLM de propósito general.

## Requisitos de hardware

- VRAM estimada para inferencia: F16 ≈ 1,23 GB de pesos; Q8_0 ≈ 657 MB; Q4_K ≈ 468 MB (más overhead de contexto y buffers de audio).
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM para F16; las cuantizaciones Q8_0 y Q4_K caben en GPU integradas y de gama baja.
- Cabe en GPU de consumo: sí, en todas las cuantizaciones; Q4_K es viable incluso en CPU.
- Opciones de despliegue: CrispASR (`--backend qwen3` o `-m rumble-2-flash`); el formato GGUF es compatible con el ecosistema ggml, aunque la model card solo documenta CrispASR.
- Latencia y throughput: no disponibles en la información proporcionada; la CI de CrispASR validó en `heavy-cpu` (run 48053599403) sin publicar cifras de rendimiento.

## Comparativa con modelos similares

| Modelo | Parametros | Idiomas | Cuantizaciones | Licencia | Notas |
|---|---|---|---|---|---|
| Rumble-2-Flash (este) | 610,7 M | 45 | F16, Q8_0, Q4_K | Apache-2.0 | Fine-tune Qwen3-ASR, backend CrispASR |
| Qwen3-ASR (base) | no disponible | no disponible | no disponible | no disponible | Modelo base del que deriva el fine-tune |
| Whisper (variantes pequeñas) | no disponible | no disponible | no disponible | no disponible | Alternativa ASR ampliamente usada; sin datos comparativos en la información disponible |

No se dispone de datos de benchmarks comparativos con alternativas en la información proporcionada; la model card solo compara las cuantizaciones del propio modelo entre sí y contra transformers en fp32.

## Limitaciones y advertencias

- No se documentan sesgos conocidos del modelo en la información disponible.
- Riesgo de alucinación: no evaluado en la model card; en ASR, la alucinación se manifiesta como transcripciones plausibles pero incorrectas, especialmente en audio ruidoso o con acentos no cubiertos.
- La cuantización Q4_K anterior producía una precisión notablemente peor que F16 (error medio 0,146 frente a 0,116) y, en otros modelos Qwen3-ASR, transcripciones vacías con detección automática de idioma; se recomienda usar la Q4_K actual (sha256 `c5cd5bc1...`) o Q8_0/F16 si la precisión es crítica.
- El forzado de idioma requiere conocer el idioma de antemano; la detección automática puede fallar en clips muy cortos o con cambio de idioma.
- La cabeza CTC auxiliar del repositorio original no está incluida en esta conversión.
- No se especifican limitaciones de longitud de contexto en la información disponible.
- Licencia Apache-2.0: permite uso comercial, pero se debe conservar el aviso de licencia y atribuir a Reson8 y cstr según corresponda.
- El repositorio tiene muy baja adopción (1 like, 1337 descargas) y fue creado en noviembre de 2026; la validación se limita a los clips documentados.

## Enlaces

- Repositorio GGUF: https://huggingface.co/cstr/rumble-2-flash-GGUF
- Modelo base: https://huggingface.co/Reson8/Rumble-2-Flash
- CrispASR (repositorio): https://github.com/CrispStrobe/CrispASR
- Run de validación en CI: https://github.com/CrispStrobe/CrispASR/actions/runs/48053599403
- Revisión anterior de Q4_K: revisión `780b1265` del repositorio GGUF
