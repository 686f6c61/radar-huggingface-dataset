# AmphionLive/AmphionLive-1.0-9B-FP8

## Resumen

AmphionLive-1.0-9B-FP8 es la version cuantizada en FP8 del modelo de interaccion de voz full-duplex AmphionLive-1.0-9B, desarrollado por AmphionLive sobre el backbone Xiaomi MiMo-V2.6-Distill-Qwen-9B. Procesa audio entrante en tramas de 80 ms mientras habla, lo que permite conversacion simultanea (full-duplex) en lugar del esquema tradicional de turnos con deteccion de fin de habla.

La arquitectura se organiza en tres etapas (Perception, Thinker y Talker) y la ficha empaqueta solo el Thinker de 9B en precision FP8 E4M3FN con escalas FP32 por matriz, reduciendo los tensores del backbone de 16,68 GiB en BF16 a 10,23 GiB. El modelo base tiene 8.953.803.264 parametros y el repositorio ocupa 11,5 GB.

Su relevancia practica es que permite servir una sesion completa de voz en una unica GPU de 24 GiB: la medicion publicada reporta 22,83 GiB de pico en una A100-SXM4-80GB con presupuesto de 24 GiB, mientras que la misma configuracion con cuantizacion al vuelo desde BF16 agota la memoria. La licencia es Apache 2.0 para las contribuciones de AmphionLive, con los terminos MIT del backbone MiMo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Backbone transformer Qwen3.5/MiMo (tag `qwen3_5_text`) con etapas Perception, Thinker y Talker para voz full-duplex |
| Parametros totales | 8.953.803.264 (Thinker 9B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | FP8 E4M3FN con una escala FP32 por matriz (248 matrices de proyeccion); embeddings, cabeza de salida y pesos especificos de voz en precision original |
| Idiomas soportados | no disponible (el modelo base se describe como multilingue) |
| Licencia | Apache 2.0 (contribuciones AmphionLive); MIT para el backbone Xiaomi MiMo y su plantilla de chat |
| Formato de pesos | safetensors (bundle SGLang-Omni) |

## Arquitectura y entrenamiento

El modelo es un sistema de interaccion de voz full-duplex compuesto por tres etapas que se ejecutan en la misma GPU: Perception (codificador de audio en streaming), Thinker (backbone de 9B derivado de Xiaomi MiMo-V2.6-Distill-Qwen-9B) y Talker (sintesis de voz con decodificacion ODE, 10 pasos en la medicion publicada). La entrada se procesa en tramas de 80 ms de forma continua, de modo que el modelo puede escuchar y hablar a la vez. La salida de audio se entrega como PCM a 48 kHz.

Esta revision no reentrena el modelo: cuantiza el Thinker del checkpoint BF16 a FP8 E4M3FN. Las 248 matrices de proyeccion cuantizadas almacenan un unico tensor de escala FP32 cada una; embeddings, cabeza de salida y pesos especificos de voz mantienen su precision de origen. La cuantizacion se probo con Marlin weight-only FP8 en Ampere. No se dispone de datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon RLHF o DPO; el dataset asociado publicado es EmiliaDuplex (y su edicion compacta EmiliaDuplex-Compact).

## Capacidades

- Interaccion de voz full-duplex: procesa audio entrante en tramas de 80 ms mientras genera respuesta hablada.
- Audio-to-audio: entrada de voz y salida de voz (PCM 48 kHz en la medicion publicada).
- Razonamiento y calculo sencillo en dominio hablado: en la prueba publicada, una pregunta aritmetica hablada de 3,33 s produjo la respuesta "Two plus three equals five." y 1,92 s de audio.
- Multilingue segun la descripcion del modelo base; la lista concreta de idiomas no esta disponible.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Modo de razonamiento explicito (etiquetas think): no disponible.
- Vision o audio de entrada distinto de voz: no disponible.

## Casos de uso

- Asistente de voz en tiempo real para atencion al cliente: el procesamiento en tramas de 80 ms permite detectar y responder sin esperar a que el usuario termine de hablar, lo que reduce la latencia percibida en conversaciones multi-turno.
- Agente telefonico o de call center en una unica GPU de 24 GiB: el checkpoint FP8 cabe con 22,83 GiB de pico medidos, lo que habilita despliegues en tarjetas de gama profesional de 24 GB sin recurrir a BF16.
- Interaccion por voz en dispositivos o entornos con presupuesto de memoria ajustado: la reduccion de 16,68 GiB a 10,23 GiB en los tensores del backbone libera margen para el codificador de streaming y el Talker en la misma tarjeta.
- Prototipos de investigacion sobre dialogo full-duplex: el modelo y el dataset EmiliaDuplex permiten reproducir experimentos de interaccion simultanea y evaluar tecnicas de barge-in.
- Tutoria o asistencia educativa hablada: la prueba publicada con una pregunta aritmetica muestra que el modelo puede resolver y verbalizar operaciones sencillas en una conversacion natural.
- Evaluacion de pipelines de sintesis de voz en streaming: la etapa Talker con 10 pasos ODE y salida PCM a 48 kHz sirve para medir latencia extremo a extremo en entornos de servidor.
- Integracion en aplicaciones de voz con SGLang-Omni: el endpoint `/v1/realtime` y el endpoint `/health` permiten conectar el modelo a clientes de audio en tiempo real.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La unica medicion publicada es de memoria y latitud de una llamada:

| Configuracion | Memoria / resultado |
|---|---|
| Checkpoint FP8, orden de etapas por defecto, 24 GiB disponibles | 22,83 GiB de pico, 1.195 MiB libres en el pico |
| BF16 cuantizado a FP8 al cargar, 24 GiB disponibles | Sin memoria al cargar el Thinker |
| BF16 cuantizado a FP8 al cargar, A100 sin limite | 28,09 GiB de pico |

La prueba se realizo en una A100-SXM4-80GB con Marlin weight-only FP8, una sesion, las tres etapas en la misma GPU y 10 pasos ODE del Talker. Las fracciones de memoria asignadas a Perception, Thinker y Talker fueron 0,03028251, 0,16655382 y 0,07570628 para respetar presupuestos de 24 GiB por etapa. La VRAM se muestreo cada 100 ms y se resto la linea base previa al lanzamiento.

## Requisitos de hardware

- VRAM estimada: 22,83 GiB de pico medidos para una sesion completa con las tres etapas en GPU y 10 pasos ODE del Talker, con 24 GiB disponibles.
- GPU recomendadas: A100-SXM4-80GB es la plataforma validada; cualquier GPU con al menos 24 GiB de VRAM deberia poder alojar la configuracion medida, aunque no se han publicado pruebas en otras arquitecturas.
- GPU de consumo: no hay datos publicados sobre RTX 4090 u otras tarjetas consumer; el limite de 24 GiB medido deja poco margen en tarjetas de 24 GB.
- Despliegue: integracion de AmphionLive para SGLang-Omni (probada en el commit `a48a2b53db40fb77bf0d20a98ff03752a4e71fa3`), con `sgl-omni serve --enable-realtime` y configuracion `quantization: fp8`, `max_sessions: 1`. El servidor nativo BF16 de AmphionLive y el runtime Apple MLX usan cargadores distintos.
- Preparacion: es necesario un export completo 9B de SGLang-Omni con codificador de streaming, Talker y referencias de voz; el script `prepare_sglang_bundle.py` enlaza esos activos y los shards FP8 por symlink.
- Latencia y throughput: no se han publicado cifras de latencia ni de throughput; el arranque en frio en A100 requiere compilacion de kernels Marlin en el primer uso, con un timeout de arranque de 2400 s en el ejemplo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| AmphionLive-1.0-9B-FP8 | 8.953.803.264 (Thinker) | no disponible | Apache 2.0 + MIT (backbone) | Hugging Face, bundle SGLang-Omni |
| AmphionLive-1.0-9B (BF16) | 9B | no disponible | Apache 2.0 + MIT | Hugging Face |
| AmphionLive-1.0-9B-MLX-4bit | 9B | no disponible | Apache 2.0 + MIT | Hugging Face, Apple Silicon |
| Xiaomi MiMo-V2.6-Distill-Qwen-9B | 9B | no disponible | MIT | Hugging Face |

No se dispone de datos de benchmarks comparativos entre estas variantes en la informacion proporcionada.

## Limitaciones y advertencias

- La cuantizacion FP8 solo se ha validado en Ampere con Marlin weight-only FP8; el rendimiento con computo FP8 nativo en otras arquitecturas no se ha evaluado.
- Las pruebas cubren una unica llamada y una sesion; no se han evaluado llamadas concurrentes ni benchmarks de calidad mas amplios.
- La integracion de AmphionLive para SGLang-Omni usada en la prueba esta en un repositorio con acceso controlado, lo que limita la reproducibilidad directa.
- El despliegue exige un export completo 9B de SGLang-Omni con codificador de streaming, Talker y referencias de voz; ambos directorios deben permanecer disponibles durante toda la vida del servicio.
- La compilacion de kernels Marlin en el primer uso alarga el arranque; el ejemplo recomienda un timeout de 2400 s.
- La lista de idiomas soportados no esta disponible, por lo que no se puede garantizar cobertura multilingue concreta.
- Riesgo de alucinacion en respuestas habladas: no se han publicado evaluaciones de fidelidad o de tasas de error.
- Sesgos conocidos: no disponible.
- Restricciones de licencia: las contribuciones de AmphionLive son Apache 2.0, pero el backbone Xiaomi MiMo y la plantilla de chat mantienen terminos MIT; deben conservarse los archivos de licencia y aviso originales.

## Enlaces

- Hugging Face: https://huggingface.co/AmphionLive/AmphionLive-1.0-9B-FP8
- Modelo base BF16: https://huggingface.co/AmphionLive/AmphionLive-1.0-9B
- Bundle Apple Silicon: https://huggingface.co/AmphionLive/AmphionLive-1.0-9B-MLX-4bit
- Talker compartido: https://huggingface.co/AmphionLive/AmphionLive-1.0-Talker
- Repositorio GitHub: https://github.com/AmphionTeam/AmphionLive
- Pagina del proyecto: https://amphionlive.github.io/
- Demo EmiliaDuplex: https://emiliaduplex.github.io/
- Dataset EmiliaDuplex: https://huggingface.co/datasets/AmphionLive/EmiliaDuplex
- Dataset EmiliaDuplex-Compact: https://huggingface.co/datasets/AmphionLive/EmiliaDuplex-Compact
- Paper (arXiv): https://arxiv.org/abs/2612.13684
- Paper en Hugging Face: https://huggingface.co/papers/2612.13684
- Modelo fuente Xiaomi MiMo: https://huggingface.co/XiaomiMiMo/MiMo-V2.6-Distill-Qwen-9B
