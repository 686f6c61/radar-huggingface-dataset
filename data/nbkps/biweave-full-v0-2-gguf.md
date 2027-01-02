# nbKPS/Biweave-Full-v0.2-GGUF

## Resumen

Biweave Full v0.2 (Q8_0 GGUF) es un paquete multimodal de cuantizaciones GGUF nativas en Q8_0 publicado por nbKPS bajo licencia OpenMDW-1.1. Reúne en un mismo repositorio los troncales congelados de visión (Vision Transformer de Qwen/Qwen4-35B-A3B), audición (Qwen/Qwen3-ASR-1.7B a 12,5 Hz), síntesis de voz (Qwen/Qwen3-TTS-12Hz-1.7B), un etiquetador de eventos sonoros (mispeech/ced-tiny, 527 clases AudioSet) y proyectores de intercambio («crown projectors») verificados para tres familias de LLM.

El objetivo es ejecutar la pila completa de visión, audición, habla y eventos de audio en un huella combinada de 3,40 GiB (3.497,75 MiB) junto a LLM anfitriones cuantizados o como servicio independiente en GPU de consumo. La cuantización Q8_0 se aplica sin ablación sobre los troncales originales (reducciones de 1,78× a 1,98× frente a BF16, con coseno medio ≥ 0,9988), y el códec de voz se conserva en F32 sin pérdida.

Es relevante ahora porque empaqueta percepción y síntesis de voz de tres modelos distintos en un único artefacto GGUF verificable, con cuantización nativa sin desempaquetado previo («zero-unpack») para el runtime Annul (C++20) de Kith Precision Services, lo que simplifica el despliegue multimodal en entornos con VRAM limitada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Paquete multimodal: Vision Transformer (27 capas) + Audio Transformer (24 capas, reloj unificado de 12,5 Hz) + TTS causal autorregresivo (28+5 capas) + códec de voz F32 + etiquetador CED-tiny |
| Parametros totales | 317.477.504 (metadatos del Hub, suma de pesos del repo) |
| Parametros activos | no disponible (no es un MoE en este paquete; los troncales son densos) |
| Longitud de contexto | no disponible (ventanas de audio sin límite declarado, 104 tokens / 8,0 s; visión a 32 px/token, K_pad = 4352) |
| Tipos de cuantizacion | Q8_0 nativo (troncales) + F32 (códec de voz, sin pérdida) |
| Idiomas soportados | Multilingüe (etiqueta «multilingual»; lista de idiomas no disponible) |
| Licencia | OpenMDW-1.1 (etiqueta Hub: other); ced-tiny bajo Apache-2.0 |
| Formato de pesos | GGUF (Q8_0 y F32); safetensors para los proyectores |

## Arquitectura y entrenamiento

El repositorio no entrena modelos nuevos: cuantiza a Q8_0 troncales congelados de terceros y los acompaña de proyectores de alineación. La visión proviene de un Vision Transformer de 27 capas de Qwen/Qwen4-35B-A3B (429,55 MiB en Q8_0 frente a 851,80 MiB en BF16, 1,98× menor; coseno medio 0,999918, percentil 1 en 0,999218). La audición usa el Audio Transformer de 24 capas de Qwen/Qwen3-ASR-1.7B (326,34 MiB frente a 605,59 MiB, 1,86× menor; coseno medio 0,999964, p01 en 0,999802; 104 tokens por ventana de 8,0 s). La síntesis de voz emplea Qwen3-TTS-12Hz-1.7B-Base (2.070,18 MiB frente a 3.678,72 MiB, 1,78× menor; KLD causal del códec-0 de 0,009169, coincidencia Top-1 del 98,44 %, coseno medio 0,998872), con codificador de hablante, proyección de texto, cabezas y normas preservadas en BF16/F32. El códec de voz va en F32 sin pérdida (650,67 MiB, 496/496 tensores exactos frente al original).

Se incluye mispeech/ced-tiny (21,01 MiB, 5,5 M de parámetros, 527 clases AudioSet, 48,1 mAP, Apache-2.0) para etiquetado de eventos sonoros, y proyectores de intercambio: Tetractys v4 / Dory 2.0 (H=3072; visión de 45,04 MiB con val_ce = 2,1542 y audición de 24,04 MiB entrenada con 600 h de habla, 2,80 % WER limpio / 5,23 % ruidoso), NemoChonk-Nano (H=3072, visión de 45,04 MiB por destilación Pixtral de 30 capas; proyector de audición no incluido) y Muse Glimmer 1.5 (H=6656, visión de 143,05 MiB, 18/20 globales y 8/8 en OCR de escaneos de libro a 384). No se detallan datos de preentrenamiento, número de tokens, composición del dataset ni si hubo RLHF o DPO en los modelos base.

## Capacidades

- Comprensión de imagen y vídeo mediante el troncal de visión (32 px/token; recorte automático de región de interés y hechos visuales anclados en el runtime Annul).
- Reconocimiento de voz multilingüe a reloj unificado de 12,5 Hz, con ventanas sin límite declarado (104 tokens cada 8,0 s).
- Síntesis de voz (TTS) a 24 kHz con códec de 12 Hz y tokenizador BPE incluido; admite referencia de hablante.
- Etiquetado de eventos de audio en 527 clases AudioSet mediante ced-tiny, autodescubierto junto al troncal de audio sin flags adicionales.
- Entrada y salida «any-to-any» (etiqueta de pipeline del Hub): texto, imagen, audio y voz.
- Aislamiento de razonamiento en la salida de voz: el cliente TTS Track-3 de Annul elimina los bloques de razonamiento (etiquetas think) y tokens de control antes de sintetizar, con URLs de sidecar restringidas a loopback (127.0.0.1, localhost, [::1]).
- Integración con LLM anfitriones cuantizados: Muse Glimmer 1.5, gpt-oss-120b / Hearth, NemoChonk-Nano y Tetractys v4.
- Herramientas nativas en C++20 (Annul) para visión y audio deterministas con opt-out explícito (--no-*) en cada helper.
- Soporte de ejecución en NVIDIA CUDA, AMD ROCm/AQL, Intel Arc ZE y Apple Silicon Metal.

## Casos de uso

- Asistente de voz local en tiempo real: el paquete combina ASR a 12,5 Hz y TTS a 24 kHz en 3,40 GiB, de modo que una GPU de consumo puede mantener transcripción y respuesta hablada sin pasar por servicios externos.
- Subtitulado y descripción de vídeo en directo: el troncal de visión (429,55 MiB en Q8_0) más el ASR procesan fotogramas y pista de audio en paralelo con el mismo reloj de 12,5 Hz, útil en retransmisiones o videollamadas.
- Digitalización y OCR de documentos escaneados: el proyector de Muse Glimmer 1.5 obtiene 8/8 en OCR de escaneos de libro a 384 px, lo que permite extraer texto de libros y facturas con un LLM anfitrión de H=6656.
- Moderación y monitorización de contenido audiovisual: ced-tiny clasifica eventos de audio en 527 clases AudioSet y el troncal de visión añade hechos visuales, sin necesidad de modelos adicionales.
- Atención al cliente con voz y contexto compartido: los proyectores de audición con 2,80 % de WER en limpio y 5,23 % en ruidoso permiten transcribir llamadas con ruido de fondo y responder con voz sintetizada.
- Interfaces accesibles para personas con discapacidad visual: el paquete describe escenas mediante visión y responde por voz con TTS, ejecutándose en portátiles con Apple Silicon Metal o GPU AMD/Intel.
- Servicio multimodal compartido en intranet: cualquier proceso local puede apuntar a los sidecar de Annul (annul_dory2_serve, annul_hearth_serve, annul_nemochonk_serve) para obtener visión, audición y audio sin cargar los troncales en cada aplicación.
- Etiquetado automático de archivos de audio en archivística: ced-tiny aporta 527 etiquetas para indexar grabaciones y el troncal de audio puede transcribirlas en paralelo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El autor solo reporta métricas de fidelidad de la cuantización y del propio runtime, que se recogen a continuación.

| Componente | Formato | Tamano (vs BF16) | Fidelidad vs BF16 |
|---|---|---|---|
| Visión (Qwen4 ViT, 27L) | Q8_0 | 429,55 MiB (1,98×) | mean_cos = 0,999918; p01_cos = 0,999218 |
| Audición (Qwen3-ASR AuT, 24L) | Q8_0 | 326,34 MiB (1,86×) | mean_cos = 0,999964; p01_cos = 0,999802 |
| Voz (Qwen3-TTS-12Hz-1.7B, 28L+5L) | Q8_0 | 2.070,18 MiB (1,78×) | mean_kld = 0,009169; top1_match = 98,44 %; mean_cos = 0,998872 |
| Códec de voz (Qwen3-TTS-Tokenizer-12Hz) | F32 | 650,67 MiB (1,00×) | sin pérdida (496/496 tensores exactos) |

Métricas adicionales de los proyectores: audición de Dory 2.0 con 2,80 % de WER en habla limpia y 5,23 % con ruido (600 h de entrenamiento); visión de Muse Glimmer 1.5 con 18/20 global y 8/8 en OCR a 384 px; ced-tiny con 48,1 mAP.

## Requisitos de hardware

- Huella combinada del paquete: 3,40 GiB (3.497,75 MiB) para visión, audición, voz a 12,5 Hz y eventos de audio; el repositorio completo ocupa 4,1 GB.
- Variante reducida: nbKPS/Biweave-Lean-v0.2-GGUF ocupa 776,90 MiB si no se necesita salida de voz.
- VRAM estimada: unos 3,5 GB solo para los troncales; hay que sumar la del LLM anfitrión (Muse Glimmer 1.5, NemoChonk-Nano, Tetractys v4 o gpt-oss-120b / Hearth), por lo que una GPU de 8 GB puede alojar el paquete más un anfitrión pequeño en Q4, mientras que gpt-oss-120b requiere GPUs de centro de datos.
- Cabe en GPU de consumo: sí, el paquete en Q8_0 + F32 cabe en tarjetas de 4-8 GB dedicadas; con LLM anfitrión conviene 12-24 GB.
- Opciones de despliegue: runtime Annul (annul_dory2_serve, annul_hearth_serve, annul_nemochonk_serve) sobre CUDA, ROCm/AQL, Intel Arc ZE y Apple Silicon Metal; el formato GGUF Q8_0 es además compatible con ejecutores GGUF convencionales, aunque el autor referencia Annul como runtime objetivo.
- El autor declara helpers deterministas nativos en C++20 con latencia sub-milisegundo para visión y audio; no se publican cifras de throughput de los troncales.

## Comparativa con modelos similares

| Modelo | Tipo | Tamano en disco | Modalidades | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Biweave Full v0.2 (Q8_0) | Paquete multimodal GGUF | 3,40 GiB (repo 4,1 GB) | Visión + audición + TTS + eventos | OpenMDW-1.1 (ced-tiny Apache-2.0) | Hugging Face, 0 descargas, 0 likes |
| nbKPS Biweave-Lean v0.2 | Paquete multimodal GGUF | 776,90 MiB | Visión + audición + eventos | OpenMDW-1.1 | Hugging Face |
| Qwen3-ASR-1.7B (base) | ASR | Troncal BF16 de 605,59 MiB | Solo audición | No disponible en la información | Hugging Face |
| Qwen3-TTS-12Hz-1.7B-Base (base) | TTS | Troncal BF16 de 3.678,72 MiB | Solo voz | No disponible en la información | Hugging Face |
| mispeech/ced-tiny | Etiquetado de audio | 21,01 MiB (5,5 M params) | Eventos sonoros (527 clases) | Apache-2.0 | Hugging Face |

No se han publicado comparativas de rendimiento con modelos equivalentes que integren visión, audición y voz en un único paquete.

## Limitaciones y advertencias

- El repositorio tiene 0 descargas y 0 likes y fue creado el 1 de enero de 2027: es un artefacto nuevo y poco validado por terceros.
- No es un modelo entrenado de nuevo: la calidad final depende de los troncales base y de los proyectores incluidos; si falta un proyector (p. ej. audición de NemoChonk-Nano o audición de Muse Glimmer 1.5, ambos «upcoming»), esa combinación no está soportada.
- La licencia OpenMDW-1.1 es distinta de Apache-2.0; conviene revisar sus términos antes de uso comercial y tener en cuenta que el autor declara que el paquete no está hecho ni respaldado por Qwen, Alibaba ni Xiaomi.
- El texto de la model card se corta en la sección «Where i...»; no hay información sobre sesgos, tasas de alucinación ni evaluación multilingüe detallada.
- La longitud de contexto del paquete no está documentada; solo se indica que las ventanas de audio son sin límite declarado con 104 tokens cada 8,0 s.
- La salida de voz exige el runtime Annul y sus clientes TTS; el aislamiento de razonamiento (eliminación de bloques think) solo se garantiza con ese cliente y sidecar en loopback.
- Los proyectores están ligados a dimensiones ocultas concretas (H=3072 para Tetractys v4/Dory 2.0 y NemoChonk-Nano, H=6656 para Muse Glimmer 1.5), por lo que no son intercambiables con otros LLM.
- El códec de voz en F32 (650,67 MiB) no está cuantizado, lo que incrementa el peso del paquete en unos 0,64 GiB.
- El pipeline declarado es any-to-any, pero no se acreditan benchmarks estándar (MMLU, HumanEval, GSM8K) ni latencias de extremo a extremo.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/nbKPS/Biweave-Full-v0.2-GGUF
- Variante Lean: https://huggingface.co/nbKPS/Biweave-Lean-v0.2-GGUF
- Runtime Annul: https://github.com/Kith-Precision-Services/annul
- Licencia OpenMDW-1.1: https://openmdw.ai/license/1-1/
- Modelo base de voz: https://huggingface.co/Qwen/Qwen3-TTS-12Hz-1.7B-Base
- Modelos base citados (sin enlace directo en la información): Qwen/Qwen4-35B-A3B, Qwen/Qwen3-ASR-1.7B, mispeech/ced-tiny, Qwen/Qwen3-TTS-12Hz-1.7B
