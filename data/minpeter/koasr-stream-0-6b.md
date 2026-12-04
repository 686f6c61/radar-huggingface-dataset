# minpeter/koasr-stream-0.6b

## Resumen

KoASR-Stream-0.6B es un modelo de reconocimiento automático del habla (ASR) en coreano, publicado por el desarrollador minpeter, especializado en transcripción en streaming de baja latencia. Se trata de un ajuste fino (fine-tuning) del checkpoint `nvidia/nemotron-3.5-asr-streaming-0.6b` de NVIDIA, orientado a entornos de producción que requieren transcripción en tiempo real con latencias configurables en tiempo de ejecución.

El modelo emplea una arquitectura Cache-Aware FastConformer con aproximadamente 0,6 mil millones de parámetros y soporta tres configuraciones de lookahead o contexto de anticipación: 80 ms, 320 ms y 1120 ms, ajustables mediante el parámetro `att_context_size`. Forma parte de la suite KoASR Commercial-Safe Korean ASR Suite, que el autor presenta como entrenada al 100 % con datos de licencia comercialmente permisiva, sin uso de AI Hub ni de material CC-BY-NC.

Su relevancia radica en dos factores: por un lado, ofrece una mejora sustancial frente al modelo base de NVIDIA en coreano (por ejemplo, 3.689 % frente a 14.195 % en FLEURS con contexto de 1120 ms bajo el mismo arnés de evaluación), y por otro, su licencia OpenMDW-1.1 permite uso comercial, algo crítico para despliegues empresariales de transcripción en directo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Cache-Aware FastConformer (NeMo) |
| Parametros totales | aproximadamente 0,6 mil millones |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (contexto de streaming configurable: 80 ms / 320 ms / 1120 ms de lookahead; `att_context_size` [56,0] / [56,3] / [56,13]) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | coreano (ko) |
| Licencia | OpenMDW-1.1 (heredada del modelo base; no es Apache-2.0) |
| Formato de pesos | archivo `.nemo` (2,55 GB); requiere `nemo_toolkit[asr]` o cargador NeMo/FastConformer compatible en `transformers` |

## Arquitectura y entrenamiento

El modelo se basa en la arquitectura Cache-Aware FastConformer de NVIDIA NeMo, un diseño de conformer con atención en caché que permite procesar audio en fragmentos (chunks) manteniendo estado entre ellos, lo que habilita la transcripción en streaming con latencia controlada. El ajuste fino parte del checkpoint `nvidia/nemotron-3.5-asr-streaming-0.6b` y conserva la capacidad de configurar el contexto de anticipación en tiempo de ejecución mediante `att_context_size`.

El entrenamiento se realizó exclusivamente con datos de licencia comercialmente segura: `espnet/yodas2` (CC-BY-3.0), `kresnik/zeroth_korean` (CC-BY-4.0), `google/fleurs` (CC-BY-4.0), Common Voice (CC0-1.0), `PolyAI/minds14` (CC-BY-4.0) y `FBK-MT/Speech-MASSIVE` (CC-BY-4.0), complementados con aumento de datos telefónicos a 8 kHz y ruido. No se especifica en la información disponible el número exacto de horas de audio ni si se aplicaron técnicas de RLHF o DPO (no aplicables habitualmente en ASR). La model card menciona una ronda 2 (R2) del checkpoint, con métricas sincronizadas entre `eval_report.json` y `metrics.json` tras corregir un registro de validación obsoleto.

## Capacidades

- Transcripción de voz a texto en coreano en modo streaming con latencia configurable (80 ms, 320 ms o 1120 ms de lookahead).
- Procesamiento por fragmentos con atención en caché, adecuado para audio continuo en directo.
- Evaluación sobre audio telefónico a 8 kHz (G.711 μ-law), lo que indica robustez ante canales de banda estrecha.
- Manejo de múltiples dominios de audio: lectura de laboratorio (zeroth), voz abierta (Common Voice), habla multilingüe de FLEURS, dominios de asistente (MASSIVE, MINDS-14).
- No se documenta soporte de tool calling, agentes, visión, audio de entrada más allá del propio ASR ni modo de razonamiento extendido.
- Capacidad multilingüe limitada al coreano; no se reporta code-switching coreano-inglés en este modelo (el autor lo atribuye a la variante `koasr-1.7b`).

## Casos de uso

- Subtitulado en directo de retransmisiones: con lookahead de 80 ms o 320 ms, el modelo puede generar subtítulos casi simultáneos al habla, adecuado para eventos, webinars o televisiones en coreano.
- Atención al cliente telefónica: la evaluación específica sobre audio de 8 kHz (G.711 μ-law) con tasas de error del 6,6-7,3 % lo hace apto para transcribir llamadas en centros de contacto.
- Asistentes de voz embebidos: el tamaño de 0,6 B y el archivo `.nemo` de 2,55 GB permiten despliegue en infraestructura moderada con `nemo_toolkit`, útil para dictado o comandos por voz.
- Transcripción de reuniones en tiempo real: aunque el autor recomienda su variante offline `koasr-1.7b` para máxima precisión, este modelo puede emplearse en actas en vivo donde la latencia importa más que la exactitud absoluta.
- Anotación y búsqueda de archivos de audio: la transcripción por chunks permite indexar contenido hablado para motores de búsqueda o sistemas de compliance.
- Investigación en ASR coreano: sirve como referencia de ajuste fino comercialmente seguro sobre un modelo base de NVIDIA, con métricas reproducibles sobre el conjunto `TeamUNIVA/ko_asr_benchmarks`.

## Benchmarks y rendimiento

Resultados sobre `TeamUNIVA/ko_asr_benchmarks` (1.395 clips: zeroth 449, common_voice_ko 564, fleurs_ko 382) con métrica `kocer` (caracteres), más prueba telefónica a 8 kHz. Menor es mejor.

| Modelo y contexto | zeroth | common_voice_ko | fleurs_ko | Media Gold 3 conjuntos | 8 kHz telefono | RTFx (BS=16, A100-80GB) |
|---|---|---|---|---|---|---|
| koasr-stream-0.6b R2 (1120 ms, [56,13]) | no disponible | no disponible | no disponible | 4,948 % | 6,587 % | 281,1x |
| koasr-stream-0.6b R2 (320 ms, [56,3]) | 3,304 % | 10,841 % | 3,689 % | 5,233 % | 6,938 % | 292,7x |
| koasr-stream-0.6b R2 (80 ms, [56,0]) | 3,531 % | 11,116 % | 3,870 % | 5,455 % | 7,306 % | 300,0x |
| koasr-stream-0.6b R1 (1120/320/80 ms) | 4,324 / 4,593 / 4,819 % | 11,258 / 11,862 / 12,351 % | 3,710 / 3,942 / 4,208 % | 5,748 / 6,083 / 6,386 % | 7,601 / 8,117 / 8,578 % | 277,2-330,4x |
| nemotron-3.5-asr-streaming-0.6b base (1120 ms) | 13,702 % | 29,391 % | 14,195 % | 17,606 % | 17,986 % | 292,9x |
| nemotron-3.5-asr-streaming-0.6b base (80 ms) | 14,525 % | 34,132 % | 15,229 % | 19,436 % | 20,619 % | 330,4x |
| koasr-1.7b offline (referencia, Apache-2.0) | 1,478 % | 6,525 % | 1,559 % | 2,705 % | 3,884 % | 42-55x |
| qwen3_asr_1.7b_ko offline (referencia, Apache-2.0) | 1,882 % | 5,806 % | 1,045 % | 2,510 % | 3,940 % | 42-53x |

Nota del autor: la cifra oficial de NVIDIA para FLEURS coreano es 7,12 % bajo su propio arnés; la tabla reporta 14,195 % porque el checkpoint base se evaluó con el mismo arnés de streaming y métrica `kocer` que el modelo ajustado, para permitir una comparación conservadora.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; el archivo `.nemo` ocupa 2,55 GB, por lo que la inferencia en FP32 requiere del orden de varios GB de VRAM y en FP16 aproximadamente la mitad del peso más memoria de activaciones.
- GPU de referencia en las evaluaciones: NVIDIA A100-80GB con `batch_size=16`.
- El autor advierte que el rendimiento en GPU de consumo (TITAN RTX, RTX 3090/4090, T4) será inferior en latencia y throughput a los valores RTFx reportados, que corresponden a procesamiento por lotes.
- Cabe en GPU de consumo con memoria suficiente (por ejemplo, RTX 3090/4090) para inferencia de un solo flujo, aunque no se publican cifras de latencia BS=1.
- Opciones de despliegue: `nemo_toolkit[asr]` (Python 3.11+) o cargador NeMo/FastConformer compatible en `transformers`. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Throughput: 281,1x-300,0x RTFx con BS=16 en A100-80GB; latencia de un solo flujo pendiente de publicación en el `eval_report.json` v3.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / streaming | Media Gold 3 conjuntos | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| koasr-stream-0.6b (este) | ~0,6 B | 80/320/1120 ms lookahead | 4,948-5,455 % | OpenMDW-1.1 | Hugging Face |
| nemotron-3.5-asr-streaming-0.6b (base) | ~0,6 B | 80/320/1120 ms lookahead | 17,606-19,436 % | OpenMDW-1.1 | Hugging Face (NVIDIA) |
| koasr-1.7b | ~1,7 B | offline | 2,705 % | Apache-2.0 | Hugging Face |
| qwen3_asr_1.7b_ko | ~1,7 B | offline | 2,510 % | Apache-2.0 | Hugging Face |

## Limitaciones y advertencias

- Solo soporta coreano; no se documenta code-switching ni otros idiomas.
- La licencia OpenMDW-1.1 no es Apache-2.0; es necesario revisar el archivo `LICENSE` antes de un despliegue comercial.
- Las cifras de RTFx corresponden a `batch_size=16` en A100-80GB; el rendimiento en un solo flujo y en GPU de consumo no está publicado.
- Los desgloses por conjunto para la configuración de 1120 ms no están disponibles todavía (marcados con daga en la model card).
- Riesgo de alucinación en silencios: el autor atribuye al modelo offline `koasr-1.7b` la propiedad de 0,0 % de alucinación en silencio, sin indicar que este modelo de streaming la tenga.
- Se corrigió un registro de validación obsoleto en `metrics.json`; conviene verificar que las métricas consultadas correspondan a la ronda 2.
- No se publican datos de sesgo, robustez ante acentos regionales ni evaluación de dominios fuera de los conjuntos citados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/minpeter/koasr-stream-0.6b
- Modelo base: https://huggingface.co/nvidia/nemotron-3.5-asr-streaming-0.6b
- Variante offline 1.7B: https://huggingface.co/minpeter/koasr-1.7b
- Variante offline 0.6B: https://huggingface.co/minpeter/koasr-0.6b
- Colección KoASR Commercial-Safe Korean ASR Suite: https://huggingface.co/collections/minpeter/koasr-commercial-safe-korean-asr-suite
- Conjunto de evaluación: https://huggingface.co/datasets/TeamUNIVA/ko_asr_benchmarks
