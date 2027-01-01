# Lazm0/ScarletKc-3.0-Flash-EXL3-3.66bpw-MaxVoice

## Resumen

ScarletKc-3.0-Flash-EXL3-3.66bpw-MaxVoice es una cuantización EXL3 de 3,66 bits por peso del modelo ScarletKc-3.0-Flash, publicada por el usuario Lazm0 el 1 de enero de 2027. El modelo base es un checkpoint derivado de la familia Qwen4 (etiquetado como `qwen4_moe`), afinado para funcionar como asistente de programación y uso de herramientas con una personalidad conversacional orientada a compania emocional.

La cuantización emplea ExLlamaV3 v1.7.6 con codebook `mul1` y reparte los bits de forma no uniforme: protege con 8,00 bpw el `shared_expert` de 40 capas, con 6,00 bpw la atención, las capas Gated DeltaNet y el `lm_head`, y deja los 256 expertos enrutados de MoE entre 4,00 y 3,50 bpw. Todo ello para caber en una GPU de escritorio de 24 GB (probado en AMD Radeon RX 7900 XTX con ROCm 7.2) manteniendo 131K de contexto, visión y decodificación especulativa DFlash-2 con unos 4,0 GiB de VRAM libre en reposo.

Es relevante porque combina un modelo MoE de gran tamano con una cuantización quirúrgica que prioriza las capas siempre activas, el resultado más visible de la conversación, en lugar de aplicar una tasa uniforme. El repo ocupa 39,5 GB e incluye un drafter DFlash-2 cuantizado de 380,4 MiB. La licencia es Apache 2.0 y los idiomas declarados son inglés, chino y japonés.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE híbrido con capas Gated DeltaNet (`linear_attn`), expertos enrutados y `shared_expert` (familia `qwen4_moe`) |
| Parametros totales | 55,98B según la model card (el recuento no está verificado; no se infiere tamano de pesos ni VRAM a partir de él) |
| Parametros activos | No disponible de forma explícita; la model card lo identifica como 35B-A3B en el modelo comparable y menciona 256 expertos enrutados |
| Longitud de contexto | 131K (en Q4) según las pruebas del autor; la variante hermana permite 196K+ |
| Tipos de cuantizacion | EXL3, media de 3,66 bpw en el decodificador; reparto: `shared_expert` 8,00 bpw, atención/GDN/QSA y `lm_head` 6,00 bpw, expertos enrutados 4,00 bpw (capas 0, 1, 38, 39) y 3,50 bpw (capas 2 a 37); torre de visión 6,00 bpw; `embed_tokens` 8,00 bpw; tabla PLE/Engram 8,00 bpw; drafter DFlash-2 3,80 bpw |
| Idiomas soportados | en, zh, ja |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (EXL3, requiere ExLlamaV3 v1.7.6+ o TabbyAPI con ExLlamaV3 v1.7.6+) |

## Arquitectura y entrenamiento

El modelo base es un MoE de la familia Qwen4 con una arquitectura híbrida que combina atención clásica con capas Gated DeltaNet (etiquetadas `linear_attn` en las 30 capas del tronco), indexadores QSA, 256 expertos enrutados y un `shared_expert` presente en las 40 capas del tronco. Según la model card, la revisión v2 de ScarletKc-3.0-Flash modificó únicamente el 0,0290 % de los parámetros totales (16,22M de 55,98B), todos concentrados en atención, Gated DeltaNet y `shared_expert`, mientras que los 256 expertos enrutados, la tabla Engram/PLE de 20,5B, la torre de visión y la cabeza MTP permanecen idénticas a las del checkpoint OpenUncensored/Qwen4-35B-A3B-Uncensored.

La cuantización EXL3 se ha realizado con recetas YAML explícitas por componente y Hessians ponderados por afinidad de expertos (`--moe_affinity_eps 0.01`). El resultado declarado es una mediana de error RFN en el tronco de 40 capas de 0,01118 (48,10 dB de SQNR medio), frente a 0,01767 (45,30 dB) de la variante `3.41bpw-hq`; el `lm_head` pasa de 32,46 dB a 39,13 dB de SQNR. La torre de visión se mantiene fijada en RAM (`vision_offload`) y los pesos de la tabla PLE se leen desde NVMe, de modo que ninguno de los dos consume VRAM en reposo. Se desconoce el detalle de datos de entrenamiento, el número de tokens y si hubo RLHF o DPO.

## Capacidades

- Generación de texto y conversación multi-turno con base de modelo `image-text-to-text`: el pipeline declarado incluye entrada de imagen junto con texto.
- Razonamiento y generación de código, con énfasis declarado del autor en fidelidad de formato de llamadas a herramientas.
- Uso de herramientas y seguimiento de instrucciones en varios pasos; la model card lo describe como asistente capaz de programar y usar herramientas.
- Capacidad de acompañamiento emocional y adherencia de persona, reforzada por la cuantización a 8,00 bpw del `shared_expert`.
- Decodificación especulativa DFlash-2 mediante un drafter EXL3 de 380,4 MiB incluido en el repositorio.
- Hardware AMD RDNA3: la model card indica resultados medidos en `gfx1100` (RX 7900 XTX) con ROCm 7.2 y una rama de ExLlamaV3 concreta.
- Idiomas: inglés, chino y japonés.
- Modo MTP opcional (`draft_mode: mtp`) como alternativa a DFlash-2.
- No se mencionan capacidades de audio ni de modo de razonamiento explícito con etiquetas think.

## Casos de uso

- Asistente conversacional de larga duración en escritorio: con 131K de contexto y la protección a 8,00 bpw del `shared_expert`, mantiene hilos multi-turno extensos y una persona estable, que es lo que el autor declara haber optimizado.
- Copiloto de programación integrado en IDE: los expertos enrutados a 4,00 bpw en las capas superior e inferior y el `lm_head` a 6,00 bpw (39,13 dB de SQNR) buscan reducir errores de formato en llamadas a herramientas.
- Automatización de tareas con tool calling y varios pasos: el soporte declarado de uso de herramientas permite encadenar lecturas de ficheros, ejecución y parcheo en pipelines de desarrollo.
- Agente local privado en una estación de trabajo: al ejecutarse en una sola GPU de 24 GB con ExLlamaV3 o TabbyAPI, permite desplegar sin servicios en la nube.
- Análisis de imágenes conversacional: la torre de visión a 6,00 bpw descargada en RAM se carga bajo demanda, útil para preguntas sobre capturas o documentos en sesiones ya iniciadas.
- Atención al cliente o asistencia en inglés, chino y japonés: tres idiomas admitidos oficialmente; conviene validar la calidad real en zh y ja antes de producción.
- Servir varias peticiones con decodificación especulativa: el drafter DFlash-2 incluido apunta a tasas de 140–280+ tok/s según el autor, útil para aplicaciones interactivas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

La model card no incluye MMLU, HumanEval ni GSM8K; sí aporta métricas internas de la cuantización: SQNR medio de 48,10 dB en el tronco, mediana de error RFN de 0,01118, peor capa con 70,74 dB, y `lm_head` con 39,13 dB de SQNR, RFN 0,01131 y error coseno 0,000076.

## Requisitos de hardware

- VRAM estimada: modelo en GPU de unos 17,01 GiB para los shards; en la prueba del autor sobre RX 7900 XTX con contexto 131K en Q4, DFlash-2 y visión en `vision_offload`, el uso queda en 19,90 GiB en reposo y 20,52 GiB en pico a 122K, con 4,09 y 3,46 GiB libres respectivamente.
- GPUs probadas: AMD Radeon RX 7900 XTX (`gfx1100`) con ROCm 7.2 y la rama `lazm0/exllamav3@rdna3-gguflash`.
- GPUs recomendadas: cualquier GPU de 24 GB o más; la model card cita CUDA o ROCm/HIP como backend de ExLlamaV3. Otras GPU concretas (A100, H100, RTX 4090) no se mencionan en la información disponible.
- Cabe en GPU de consumo: sí, en tarjetas de 24 GB de VRAM según las mediciones del autor; al requerir unos 20,5 GiB en pico no cabe en tarjetas de 16 GB.
- Despliegue: ExLlamaV3 v1.7.6+ o TabbyAPI con ExLlamaV3 v1.7.6+.
- Latencia y throughput: el autor declara 140–280+ tok/s en decodificación especulativa con el drafter DFlash-2.
- Almacenamiento y RAM: el repositorio ocupa 39,5 GB; la tabla PLE/Engram de 20,5B puede ir en NVMe (`ngram_ram: false`) y la torre de visión queda fijada en RAM. Se requiere espacio adicional en disco para el drafter (380,4 MiB).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion / formato | Licencia | Rendimiento comparado |
|---|---|---|---|---|---|
| Lazm0/ScarletKc-3.0-Flash-EXL3-3.66bpw-MaxVoice (este repo) | 55,98B totales declarados | 131K en Q4 | EXL3 3,66 bpw medio; 17,01 GiB en GPU | apache-2.0 | SQNR medio 48,10 dB; 0,01118 RFN mediano |
| Lazm0/ScarletKc-3.0-Flash-EXL3-3.41bpw-hq | El mismo modelo base | 196K+ | EXL3 3,41 bpw; 15,94 GiB en GPU | apache-2.0 | SQNR medio 45,30 dB; 0,01767 RFN mediano; pico 19,55 GiB a 122K |
| ScarletKc/ScarletKc-3.0-Flash | El mismo modelo base | No disponible | No cuantizado (checkpoint original) | No disponible | No disponible |
| RadixArk/Qwen4-35B-A3B-Dflash2 | 35B-A3B (por su nombre) | No disponible | Su drafter se cuantiza aquí a 3,80 bpw; BF16 original no disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Cuantización agresiva: la media del decodificador es 3,66 bpw y los expertos enrutados de las capas intermedias están a 3,50 bpw, lo que puede degradar tareas sensibles a precisión más allá de lo que refleja la SQNR.
- Dependencia estricta del runtime: requiere ExLlamaV3 v1.7.6+ o TabbyAPI con esa versión; la configuración probada para AMD RDNA3 usa una rama específica del repositorio de ExLlamaV3.
- Limitaciones de hardware: con 19,90 GiB en reposo sobre una GPU de 24 GB queda un margen de unos 4 GiB, insuficiente para otras cargas concurrentes según el propio autor; para 196K+ conviene la variante `3.41bpw-hq`.
- Idiomas limitados a en, zh y ja; no hay evaluación publicada de calidad en cada uno.
- No hay benchmarks de referencia (MMLU, HumanEval, GSM8K) que permitan comparar el rendimiento frente a los modelos originales.
- El checkpoint base procede de OpenUncensored/Qwen4-35B-A3B-Uncensored y se describe como orientado a compañía emocional sin censura; los sesgos y el comportamiento de la persona no están documentados.
- La model card no detalla sesgos conocidos, riesgo de alucinación ni política de uso comercial más allá de la licencia Apache 2.0.
- La cifra de 55,98B de parámetros no está verificada y no debe usarse para derivar el tamano de pesos o la VRAM real.
- Pipeline declarado `image-text-to-text`: aunque el repositorio incluye la torre de visión, esta no está cargada en VRAM hasta que se demanda; conviene medir el impacto en latencia en el primer turno con imagen.
- El modelo es de un autor individual (Lazm0) y con 0 descargas y 1 like en el momento del registro: no hay evidencia comunitaria de robustez en producción.
- Cualquier despliegue en producción debe validar por su cuenta el formato de llamadas a herramientas y la adherencia de persona, ya que no se han publicado pruebas reprodu cibles.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Lazm0/ScarletKc-3.0-Flash-EXL3-3.66bpw-MaxVoice
- Modelo base: https://huggingface.co/ScarletKc/ScarletKc-3.0-Flash
- Commit del checkpoint v2: https://huggingface.co/ScarletKc/ScarletKc-3.0-Flash/commit/53302238166e
- Commit de pesos: https://huggingface.co/ScarletKc/ScarletKc-3.0-Flash/commit/285da6f2bc91
- Variante hermana: https://huggingface.co/Lazm0/ScarletKc-3.0-Flash-EXL3-3.41bpw-hq
- Modelo origen sin censura: https://huggingface.co/OpenUncensored/Qwen4-35B-A3B-Uncensored
- Drafter DFlash-2 de referencia: https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2
- Cuantización de referencia de turboderp: https://huggingface.co/turboderp/Qwen4-35B-A3B-exl3
- ExLlamaV3: https://github.com/turboderp-org/exllamav3
- Rama para RDNA3: https://github.com/lazm0/exllamav3/tree/rdna3-gguflash
- TabbyAPI: https://github.com/theroyallab/tabbyAPI/
