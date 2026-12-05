# Mihai-LeanZero/MiMo-V2.6-Flash-MOPD-MLX-LeanZero

## Resumen

MiMo-V2.6-Flash-MOPD-MLX-LeanZero es una conversión a MLX del modelo multimodal MiMo-V2.6-Flash-MOPD de Xiaomi, empaquetada por LeanZero para su ejecución en Apple Silicon. Se trata de un modelo de imagen-texto a texto con arquitectura Mixture-of-Experts (MoE) de 309.507 millones de parámetros totales, cuyos expertos enrutados se conservan en el formato MXFP4 original de Xiaomi. El build está pensado para despliegues distribuidos sobre varios Mac equipados con chips M-series, no para una única máquina de consumo.

La relevancia de esta ficha radica en que demuestra la viabilidad de ejecutar un modelo de clase 300B en hardware de Apple mediante tensor splitting entre dos Mac Studio con M5 Max de 128 GB unidas por Thunderbolt 5, a unos 106 GiB por nodo. El repositorio ocupa 178,4 GB e incluye los ficheros drafter de Xiaomi (`model_mtp.safetensors` y `dflash/`) para motores que los aprovechen.

La conversión es fiel a los pesos originales: se verificaron los 154 ficheros del repositorio oficial contra los hashes de Xiaomi y se realizaron 479 comprobaciones de tensores con 0 fallos. No hay fine-tuning, merging ni calibración adicional. La licencia es MIT, heredada de Xiaomi.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE) con encoder de visión; tipo de modelo `mimo_v2` en MLX |
| Parametros totales | 309.507.375.296 (309,5B) |
| Parametros activos | no disponible |
| Longitud de contexto | 393.216 tokens (configuración usada en el benchmark); soporta al menos 524.288 en otros builds MLX |
| Tipos de cuantizacion | MXFP4 (grupo 32) en expertos enrutados; BF16 en atención, embeddings, cabeza de salida, primera capa densa, router, norms y encoder de visión |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (layout MLX, claves `language_model.*`) |

## Arquitectura y entrenamiento

El modelo base es MiMo-V2.6-Flash-MOPD de Xiaomi, un transformer MoE multimodal con encoder de visión. LeanZero no ha reentrenado ni modificado los pesos: mantiene los expertos enrutados (149,81 GiB, aproximadamente el 90% del modelo) en los bytes MXFP4 originales de Xiaomi con grupo 32, y desquantiza a BF16 las proyecciones de atención q, k y v que Xiaomi distribuye en FP8 con escalas de bloque. El error relativo máximo de esa desquantización frente a un dequant en float32 es de 0,00171. La proyección o, los embeddings de tokens, la cabeza de salida, la primera capa densa, el router, las norms y el encoder de visión (364 de 364 tensores) se conservan idénticos a los de Xiaomi.

La decisión de no ofrecer variantes de 6 u 8 bits es explícita: al publicar Xiaomi los expertos a 4 bits, un formato más ancho añadiría bytes sin información nueva, y solo los expertos ocuparían 229 GiB o más a 6 bits, sin dejar espacio para el resto de pesos ni para contexto en dos Mac de 128 GB. Se incluyen los ficheros drafter `model_mtp.safetensors` (1,11 GiB) y `dflash/` (2,73 GiB) byte a byte; el split de dos Mac de Elzi puede usar las capas MTP como cabezas de borrador, aunque en las pruebas con visión activada el motor falló al verificar tokens borrador y quedan desactivadas por defecto. Una prueba a nivel de operación sobre MLX 0.32.2 concluyó que la verificación exacta de DFlash no sería más rápida que la decodificación simple en contexto largo.

## Capacidades

- Generación de texto y razonamiento con modo thinking activable desde el motor (la ejecución de referencia usó el valor por defecto, sin esfuerzo de razonamiento configurado).
- Comprensión de imagen y texto combinados (pipeline `image-text-to-text`), con encoder de visión BF16 idéntico al de Xiaomi.
- Codificación agéntica: la ejecución de referencia resolvió tareas de construcción de escenas 3D, backend y notificaciones dentro de un benchmark de coding agéntico.
- Uso de herramientas y razonamiento multi-paso en el contexto de un agente autónomo (130 llamadas al modelo de 150 permitidas, parada autónoma).
- Capacidades multilingües: no disponibles en la información proporcionada.
- Ficheros drafter MTP y DFlash incluidos para motores que soporten decodificación especulativa.

## Casos de uso

- Agente de coding autónomo sobre Apple Silicon: el modelo puede ejecutar tareas de construcción de software de varios pasos con 393.216 tokens de contexto, como demuestra la ejecución de Gauntlet sb-7.2 con 130 llamadas y 377.262 tokens generados en 3 h 21 min. Adecuado para equipos que ya trabajan en macOS y quieren un agente local sin depender de la nube.
- Procesamiento de documentación técnica con imágenes: al aceptar entradas de imagen y texto, sirve para analizar diagramas, capturas de pantalla o esquemas junto a texto explicativo en un mismo prompt.
- Investigación en inferencia distribuida: el tensor split entre dos Mac Studio con Thunderbolt 5 y `iogpu.wired_limit_mb` elevado a 118000 constituye una referencia práctica para estudiar latencia y sincronización en clústeres de Apple Silicon.
- Evaluación de modelos MoE de gran tamaño en local: útil para comparar el comportamiento de un 309B en MXFP4 frente a alternativas en la nube usando el mismo benchmark (Gauntlet sb-7.2), con la ventaja de control total sobre los pesos y la privacidad de los datos.
- Desarrollo de agentes con razonamiento multi-paso: el modo thinking y la ventana de contexto larga permiten cadenas de razonamiento extensas para tareas de planificación y verificación, aunque conviene monitorizar el consumo de llamadas.
- Prototipado de asistentes multimodales en escritorio: integrable en aplicaciones de escritorio basadas en MLX (como Elzi) para asistentes que combinan visión y conversación multi-turno, siempre que el hardware cumpla los requisitos de memoria.

## Benchmarks y rendimiento

| Run | Configuración | Gauntlet sb-7.2 |
|---|---|---|
| Este build | Dos M5 Max 128 GB, MLX tensor split, contexto 393.216 | 0,7077 |
| EigenLabs/MiMo-V2.6-Flash-MOPD-MLX-4bit-mtp | M3 Ultra 96 GB + M5 Max 128 GB, MLX, contexto 524.288 | 0,6644 |
| xiaomi/mimo-v2.6-flash-20260921 vía OpenRouter | Nube, checkpoint de septiembre, scorer sb-7.2 anterior | 0,7909 |

En la ejecución de este build, la puntuación bruta antes de los topes fue de 0,9741; cuatro comprobaciones fallidas sobre la escena 3D construida (`t_coast_identity`, `t_coast_reality`, `q_overview_legibility`, `q_inspector_framing`) limitan la puntuación a 0,709, y dos fallos de recuperación de backend (`r_b6_outbox_atomic`, `r_notifier_exactly_once`) la habrían limitado a 0,869. La ejecución usó los ficheros de inicio del benchmark y el aviso de cierre por presupuesto de llamadas. No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks estándar en la información disponible.

## Requisitos de hardware

- VRAM/memoria unificada estimada: 166,16 GiB en disco; unos 106 GiB por nodo en el split de dos Mac. No cabe en un único Mac de 128 GB.
- GPU recomendadas: dos Apple M5 Max de 128 GB unidas por Thunderbolt 5 (configuración probada); también se ha ejecutado en M3 Ultra 96 GB + M5 Max 128 GB con el build de EigenLabs.
- Cabe en GPU de consumo: no. Requiere al menos dos máquinas Apple Silicon de gama alta con memoria unificada suficiente.
- Opciones de despliegue: motor MLX de Elzi (app de escritorio de LeanZero), con layout `language_model.*` y tipo `mimo_v2`. mlx-lm 0.32.2 estándar no incluye `mimo_v2` y no puede cargarlo; no se han probado otros cargadores MLX. Requiere elevar `iogpu.wired_limit_mb` a 118000 en ambos Mac.
- Latencia y throughput: no disponibles de forma agregada; la ejecución de referencia generó 377.262 tokens en 3 h 21 min con 130 llamadas, incluyendo 19 peticiones con imágenes.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Gauntlet sb-7.2 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MiMo-V2.6-Flash-MOPD-MLX-LeanZero (este) | 309,5B | 393.216 | 0,7077 | MIT | Hugging Face, MLX |
| EigenLabs/MiMo-V2.6-Flash-MOPD-MLX-4bit-mtp | no disponible | 524.288 | 0,6644 | no disponible | Hugging Face, MLX |
| xiaomi/mimo-v2.6-flash-20260921 (OpenRouter) | no disponible | no disponible | 0,7909 | no disponible | Nube vía OpenRouter |

## Limitaciones y advertencias

- No cabe en un solo Mac de 128 GB: el despliegue requiere dos máquinas y una interconexión Thunderbolt 5 estable; el fallo de sincronización entre nodos requirió un parche incluido en Elzi 4.1.29.
- El motor MLX estándar (mlx-lm 0.32.2) no soporta el tipo `mimo_v2`; la carga depende del motor de Elzi y no se han validado otros cargadores.
- Las cabezas MTP están desactivadas por defecto por un bug del motor al verificar tokens borrador con visión activada; DFlash no se usa porque su verificación exacta no resulta más rápida en contexto largo.
- El encoder de audio y los embeddings de voz no están incluidos, por lo que no hay capacidades de audio.
- `dflash/mask_embedding.pt` es un pickle de PyTorch de Xiaomi: cargarlo solo con código de confianza.
- La puntuación de 0,7077 corresponde a una única ejecución y está limitada por fallos concretos en comprobaciones de escena 3D y recuperación de backend; no debe interpretarse como el techo del modelo.
- Riesgo de alucinación, sesgos conocidos y cobertura idiomática: no disponibles en la información proporcionada.
- La licencia MIT permite uso comercial, pero el despliegue práctico exige hardware de gama alta y un motor específico, lo que condiciona su viabilidad en producción.

## Enlaces

- Hugging Face: https://huggingface.co/Mihai-LeanZero/MiMo-V2.6-Flash-MOPD-MLX-LeanZero
- Modelo base: https://huggingface.co/XiaomiMiMo/MiMo-V2.6-Flash-MOPD
- LeanZero: https://leanzero.net
- Benchmark Gauntlet: https://leanzero.net/agentic-benchmarks
- Ejecución de este build: https://leanzero.net/agentic-benchmarks/run/brun-18a16947-ce1b-431b-861a-822db7967540
- Ejecución de EigenLabs: https://leanzero.net/agentic-benchmarks/run/brun-be687be0-20da-4306-9b3e-091986a48c4f
- Ejecución en la nube vía OpenRouter: https://leanzero.net/agentic-benchmarks/run/brun-029b6e80-82b5-49e1-83f9-e501cd296cb8
- Build de EigenLabs: https://huggingface.co/EigenLabs/MiMo-V2.6-Flash-MOPD-MLX-4bit-mtp
