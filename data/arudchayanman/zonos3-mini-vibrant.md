# ArudchayanMAN/ZONOS3-Mini-Vibrant

## Resumen

ZONOS3-Mini-Vibrant (`v1.5.0`) es un ajuste fino de destilación con licencia Apache 2.0 del modelo de texto a voz `Zyphra/ZONOS3-Mini`, derivado a su vez del profesor MoE de 61B `Zyphra/ZONOS3-Small`. Lo desarrolla el usuario independiente ArudchayanMAN y su objetivo es trasladar la expresividad del profesor a un backbone lo suficientemente pequeño para ejecutarse en un portátil con GPU consumer, concretamente una RTX 3050 de 4 GB.

El modelo se entrena directamente sobre objetivos del códec ZAC-1 sin retardo a 15 Hz y 44,1 kHz, combinados con un 12,0 % de voz humana real bajo licencia CC-BY-4.0. Incorpora además un paquete de direcciones de activación (`steer_v15.gguf`, 25.152 bytes, extraído en `L9.attn`) y un adaptador de etiquetas en Python de biblioteca estándar que traduce etiquetas entre corchetes a llamadas `/v2/generate`.

Su relevancia radica en que demuestra que un modelo de TTS expresivo con control de estilo por habla (*speech steering*) puede caber en menos de 1 GB de pesos cuantizados y mantener latencias de primer audio de 128–143 ms en hardware de gama baja, algo poco habitual en la categoría de TTS expresivo.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | no disponible (modelo de texto a voz basado en el backbone ZONOS3-Mini de Zyphra; códec ZAC-1 a 15 Hz y 44,1 kHz) |
| Parámetros totales | no disponible (el recuento de parámetros del repo no está verificado) |
| Parámetros activos | no disponible (el profesor `ZONOS3-Small` es MoE de 61B; el alumno no especifica) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | GGUF Q4_0 con mezcla experimental Q8_0 (`v15-q4_0-exp-q8_0-mix.gguf`), GGUF Q8_0 (`v15-q8_0.gguf`) y checkpoint BF16 (`model.safetensors`) |
| Idiomas soportados | inglés (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (BF16) y GGUF |

## Arquitectura y entrenamiento

El modelo parte de `Zyphra/ZONOS3-Mini` como alumno y de `Zyphra/ZONOS3-Small` (profesor MoE de 61B) como referencia de destilación. El entrenamiento se realizó con 2.400 pasos Full-Muon sobre 20.414 ejemplos sintéticos balanceados (30,71 horas, 272 hablantes, 16.304 únicos antes del sobremuestreo expresivo y de susurro de 4.110 filas) generados por el profesor, más 2.783 ejemplos de voz humana real CC-BY-4.0 (216 hablantes, 12,0 % del total, sin solapamiento con los hablantes de la evaluación `real_human_20`). Se aplicó `condition_dropout=0.85`, una división de validación agrupada y deduplicada, y no se registraron valores NaN ni Inf. La pérdida de validación descendió de forma monótona de 5,1552 en el paso 0 a 4,1066 en el paso 2.400. El coste declarado del entrenamiento es de 2,451 dólares en una A100 de 80 GB.

La innovación principal es el paquete de direcciones de activación de cinco direcciones (`steer_v15.gguf`, capa `L9.attn`, `source_index=19`), extraído de `v15-model.safetensors` sobre 10.741 clips de 263 hablantes con al menos dos clips neutros, usando texto plano con las etiquetas eliminadas y centrado por hablante. Las direcciones son `delivery.whisper` (coseno split-half 0,99662), `delivery.paralinguistic` (0,98351), `delivery.urgent_shout` (0,88059), `delivery.irony_warm` (0,8677) y `expressive.61b_acting` (ortogonalizada frente a `delivery.whisper`, 0,91608). La paridad con el oráculo se verificó con `n=5`, `max_abs_diff=0.000359` y `min_cosine_sim=0.99995`. El adaptador `tag_steer_adapter.py` aplica estas direcciones a partir de etiquetas entre corchetes; en la versión 1.5.0 la auto-dirección por exclamación y `delivery.urgent_shout` están desactivadas por defecto, las etiquetas de fatiga (`[tired exhale]`, `[weary exhale]`, `[exhausted sigh]`) se enrutan a `delivery.irony_warm` y se eliminó la coinjección colineal `0.35 × expressive.61b_acting`.

## Capacidades

- Síntesis de voz expresiva en inglés a 44,1 kHz mediante el códec ZAC-1 a 15 Hz.
- Control de estilo por habla (*speech steering*) en cinco direcciones: susurro, paralingüística, grito urgente, ironía cálida y actuación expresiva heredada del profesor de 61B.
- Adaptación de etiquetas entre corchetes a parámetros de generación mediante `tag_steer_adapter.py`, sin dependencias internas.
- Calibración por hablante en el cliente (`steer_v15_wave3_cal.json`, `T=0.25`, `dose_scale=1.0`).
- Compatibilidad con endpoints (`endpoints_compatible` en los tags del repositorio).
- Orientado a agentes de voz en el borde (*edge voice agents*).
- No se documentan capacidades de visión, audio de entrada, tool calling ni razonamiento multi-paso; el pipeline declarado es `text-to-speech`.

## Casos de uso

- Agentes de voz en portátil: el modelo está optimizado para ejecutarse con `zonos3-server --batch 1` en una RTX 3050 de 4 GB con 632,71 MiB de backbone cuantizado y sin desbordamiento a VRAM compartida, lo que permite desplegar un agente de voz local sin depender de la nube.
- Asistentes de atención al cliente con tono controlable: las direcciones `delivery.irony_warm` y `delivery.paralinguistic` permiten modular el registro emocional de las respuestas sin reentrenar, útil para escalar de un tono neutro a uno empático.
- Narración y audiolibros: la dirección `expressive.61b_acting` recupera parte de la expresividad del profesor de 61B, adecuada para lectura de ficción con matices interpretativos.
- Contenido para redes y publicidad: `delivery.urgent_shout` y la auto-dirección por exclamación (opt-in) permiten generar locuciones con énfasis en llamadas a la acción.
- Sistemas de lectura de accesibilidad: el bajo coste de inferencia (RTF p50 de 0,22–0,26×) y la latencia de primer audio de 128–143 ms hacen viable la lectura en tiempo real de texto en pantalla en equipos modestos.
- Generación de diálogos sintéticos para entrenamiento: el modelo y su dataset asociado (`zonos3-vibrant-zac1`) permiten producir voz etiquetada con estilos para aumentar corpus de ASR o de sistemas de diálogo.
- Integración en pipelines de CI/CD de audio: el adaptador de etiquetas sin dependencias y los GGUF verificados con SHA-256 facilitan pruebas reproducibles de regresión de calidad de voz.

## Benchmarks y rendimiento

La model card incluye una evaluación comparativa de una sola tanda frente al profesor de 61B con 1.140 clips (380 prompts × 3 modelos: `v15_mix`, `Zyphra/ZONOS3-Mini` de serie y `Zyphra/ZONOS3-Small` en Q8 con `reference_cfg=1.35`), puntuada en una única tanda en Modal L4, con `NULL_CE=0`, `NULL_PQ=0`, `NULL_UTMOSv2=0` y `NULL_UTMOS22=0`. La métrica de recuperación se define como `(v15_mix − stock) / (teacher_61b − stock)` y solo se informa cuando el profesor mejora al stock en al menos 0,002 de WER, 0,005 de WeSpk o 0,02 de MOS/Audiobox.

| Suite | Resultado |
|---|---|
| WER, WeSpk, UTMOSv2, UTMOS22 y Audiobox (380 prompts) | La tabla de resultados no está incluida en la información proporcionada; solo se describe la metodología y la condición de reporte |

Otros datos de rendimiento declarados en la model card:

| Métrica | Valor |
|---|---|
| Latencia de primer audio (TTFA) p50 | 128–143 ms |
| RTF p50 | 0,22–0,26× |
| Backbone cuantizado mixto | 632,71 MiB |
| Pérdida de validación | 5,1552 → 4,1066 en 2.400 pasos |

## Requisitos de hardware

- VRAM estimada para inferencia: 632,71 MiB con el GGUF mixto Q4_0/Q8_0 y 999,34 MiB con el GGUF Q8_0; el checkpoint BF16 ocupa 1.690,26 MiB en disco.
- GPU recomendadas: el autor valida el despliegue en una RTX 3050 de 4 GB (portátil Dell G15 con i5-11400H) con `--batch 1` y sin desbordamiento a VRAM compartida; la evaluación de benchmarks se realizó en Modal L4.
- Cabe en GPU consumer: sí, en tarjetas con 4 GB o más de VRAM usando las cuantizaciones GGUF.
- Opciones de despliegue: `zonos3-server` (servidor propio del ecosistema ZONOS3), GGUF compatible con el ecosistema llama.cpp/GGUF, y el adaptador `tag_steer_adapter.py` para llamar a `/v2/generate`. No se mencionan vLLM, Ollama ni TGI en la información disponible.
- Latencia y throughput: TTFA p50 de 128–143 ms y RTF p50 de 0,22–0,26× con `--batch 1` en la configuración de referencia.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ZONOS3-Mini-Vibrant | no disponible | no disponible | Recupera parte de la brecha frente al profesor de 61B (valores no publicados en la información disponible) | Apache 2.0 | Hugging Face, GGUF y safetensors |
| Zyphra/ZONOS3-Mini (stock) | no disponible | no disponible | Línea base del ajuste fino | no disponible | Hugging Face |
| Zyphra/ZONOS3-Small (profesor) | 61B MoE | no disponible | Referencia de calidad expresiva | no disponible | Hugging Face |

No se dispone de datos de otros modelos de TTS expresivo comparables en la información proporcionada.

## Limitaciones y advertencias

- Solo soporta inglés (`en`); no hay evidencia de capacidades multilingües.
- La licencia Apache 2.0 permite uso comercial, pero el conjunto de datos incluye un 12,0 % de voz humana real bajo CC-BY-4.0, cuyas condiciones deben respetarse al redistribuir derivados.
- El recuento de parámetros del repositorio no está verificado y no debe inferirse el tamaño del modelo ni la VRAM a partir de él.
- El modelo está ajustado para un perfil de hardware concreto (RTX 3050 de 4 GB, `--batch 1`); el rendimiento con lotes mayores o en otras GPU no está documentado.
- Riesgo de alucinación y artefactos de síntesis: no se publican tasas de error ni evaluaciones subjetivas completas en la información disponible.
- Las direcciones de estilo están extraídas de una única capa (`L9.attn`) y calibradas con 263 hablantes; su generalización a voces fuera de esa distribución no está verificada.
- La auto-dirección por exclamación y `delivery.urgent_shout` están desactivadas por defecto; activarlas requiere configuración explícita y puede producir resultados no deseados.
- El adaptador impone invariantes de CFG (`controls_cfg_scale` solo con `speaker_mode="embedding"` y controles no vacíos, nunca combinado con `speaker_cfg_scale != 1.0`); incumplirlas puede provocar fallos de generación.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validación comunitaria independiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ArudchayanMAN/ZONOS3-Mini-Vibrant
- Modelo base: https://huggingface.co/Zyphra/ZONOS3-Mini
- Informe técnico (PDF): `ZONOS3-Mini-Vibrant_Technical_Report.pdf` en el repositorio del modelo
- Artículo en Markdown: `PAPER.md` en el repositorio del modelo
- Demo de audio: https://huggingface.co/spaces/ArudchayanMAN/zonos3-vibrant-podium
- Dataset: https://huggingface.co/datasets/ArudchayanMAN/zonos3-vibrant-zac1
- Código y reproducibilidad: https://github.com/Arudchayan/zonos3-mini-vibrant
- Sumas de verificación SHA-256: https://github.com/Arudchayan/zonos3-mini-vibrant/blob/main/repro/SHA256SUMS.txt
- Resultados de benchmarks: https://github.com/arudchayan/zonos3-mini-vibrant/blob/main/benchmarks/results/v15_wave35_sota_61b_eval.json
