# litert-community/decider-2b-vision-LiteRT

## Resumen

decider-2b-vision-LiteRT es la conversión al formato LiteRT-LM de Mapika/decider-2b-vision, un modelo de visión-lenguaje de 2.000 millones de parámetros orientado a un caso de uso muy concreto: dado un frame de imagen y una pregunta con opciones etiquetadas con letras, devolver una distribución de probabilidad sobre cada opción en lugar de texto generado. El autor original es Mapika; esta conversión la mantiene litert-community y no altera los pesos, solo el contenedor.

Arquitectura derivada de Qwen3.5-2B-Base: decoder híbrido de 24 capas (18 de atención lineal gated-delta y 6 de atención completa) y codificador visual de 24 bloques con un fusionador 2×2 que reduce una imagen de 256×256 píxeles a 64 tokens. Se publica en tres variantes de precisión (fp16, fp16 con vocabulario int8 e int8 dinámico) que cubren desde GPUs de escritorio hasta móviles.

Su relevancia práctica está en el formato de salida estructurado: al leer directamente los logits de las letras en una única posición de respuesta, evita la generación autoregresiva y da probabilidades calibradas, lo que lo hace adecuado para agentes que deben elegir entre acciones discretas con un coste de inferencia bajo y una latencia mucho menor que un modelo generativo equivalente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido con decoder de 24 capas (18 capas de atención lineal gated-delta y 6 de atención completa) y codificador visual de 24 bloques con merger 2×2 |
| Parametros totales | 2B (derivado de Qwen3.5-2B-Base) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | Cache de 4096 tokens configurada en los bundles; una imagen de 256×256 consume 64 tokens |
| Tipos de cuantizacion | fp16, fp16 con vocabulario int8 y salida int8 dinámica, int8 dinámico; en el paquete int8 las capas fully connected se cuantizan dinámicamente y el embedding de tokens a int8 (channelwise) |
| Idiomas soportados | Inglés (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | `.litertlm` (bundles LiteRT-LM individuales de 5,51 GB fp16, 4,50 GB fp16-int8vocab y 3,17 GB int8) |

## Arquitectura y entrenamiento

El decoder sigue un diseño híbrido de atención: 18 de las 24 capas emplean atención lineal gated-delta, de coste lineal con la longitud de secuencia, y las 6 restantes usan atención completa estándar. El codificador de visión tiene 24 bloques y un merger 2×2, de modo que una imagen de 256×256 píxeles se comprime a 64 tokens antes de entrar al decoder. Los pesos derivan de Qwen3.5-2B-Base y del modelo base Mapika/decider-2b-vision, revisión `863e290863655f1d6b69324d77d09ac972d21609`.

La innovación funcional no está en la arquitectura sino en la cabeza de decisión: el modelo lee los logits de las letras de opción en una única posición de respuesta por pregunta y los normaliza a probabilidades. No genera respuesta textual, lo que elimina el coste de la decodificación autoregresiva y típicamente la variabilidad introducida por el muestreo. Los bundles incluyen un tokenizer compartido con plantilla de identidad (sin marcadores de rol), sin token de inicio y token de parada 248044; además, ExecutorMetadata para los 48 buffers de estado. El autor de la conversión no detalla en la información disponible los datos de entrenamiento, el número de tokens ni si hubo fases de RLHF o DPO; esa información se remite a la model card del modelo base.

## Capacidades

- Clasificación visual con salida de probabilidades: dado un frame y una pregunta con opciones letradas, devuelve la probabilidad de cada opción.
- Salida estructurada determinista: no genera texto libre, lo que permite leer directamente la distribución de opciones.
- Comprensión de imagen (image-text-to-text): el codificador visual procesa 256×256 píxeles por imagen.
- Decisión de un solo paso por pregunta; no enruta entre varias preguntas en una misma generación.
- Soporte de múltiples opciones por pregunta (el ejemplo publicado usa tres opciones: "move paddle up", "move paddle down" y "stay").
- Ejecución nativa en LiteRT-LM: soporta backend de CPU y GPU, con pruebas en Mac (CPU y GPU) y en Galaxy S26 con LiteRT-LM v0.16.0.
- Lectura de logits mediante la pasada de lectura de referencia (`reference/decider_litert.py`).
- No dispone de: tool calling, planificación multi-paso, generación de código, modo de razonamiento extendido, visión de alta resolución ni capacidades de audio.

## Casos de uso

- **Agentes de decisión en videojuegos o entornos interactivos**: dado un frame del juego, seleccionar una acción discreta entre opciones. El modelo devuelve la distribución de probabilidad en una sola pasada en lugar de generar texto, lo que reduce la latencia por paso de decisión en un bucle de agente.
- **Robótica de bajo nivel**: lectura de un frame de cámara (256×256) y selección entre acciones predefinidas (avanzar, girar, parar) con probabilidad asociada para implementar un umbral de seguridad.
- **Automatización de UI en móvil**: procesar capturas de pantalla en el dispositivo y elegir entre toques o gestos discretos etiquetados por la aplicación; el bundle int8 de 3,17 GB está probado en Galaxy S26.
- **Clasificación de imágenes con etiquetas definidas en tiempo de inferencia**: las opciones se envían como pregunta, por lo que el modelo sirve como clasificador configurable sin reentrenar, útil para etiquetado de datos en lotes.
- **Selección de candidatos en un pipeline RAG o de reranking visual**: dado un fragmento visual y opciones candidatas, ordenar por probabilidad y filtrar por umbral.
- **Evaluación de agentes con métricas calibradas**: al devolver probabilidades en lugar de texto, permite medir confianza del agente (log-loss, calibración) sin parsear respuestas generadas.
- **Demostraciones en dispositivo**: paquetes `.litertlm` con tokenizer, metadatos e imagen de 256×256 empaquetados para demostraciones en Mac, PCs y móviles Android con LiteRT-LM.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El único dato publicado es el ejemplo cualitativo del frame de Pong: la variante fp16 aplicada a la imagen `game_pong_atari_up_160x210.png` con la pregunta "What should you do right now?" y las opciones "move paddle up", "move paddle down" y "stay" devuelve 0,999861 de probabilidad para "move paddle up", coincidiendo con el modelo base en fp32 en cinco dígitos.

Consistencia medida entre variantes y el modelo base en ese ejemplo (row 51/53 en int8 CPU y 52/53 en fp16-int8vocab GPU):

| Variante | Respuestas coincidentes | Max \|Δp\| | p95 \|Δp\| | Condiciones |
|---|---|---|---|---|
| fp16 | 5 dígitos de coincidencia | No disponible | No disponible | Mac CPU |
| fp16-int8vocab | No disponible | 0,0085 | No disponible | Mac GPU, un chunk por slot |
| int8 | 51/53 | 0,429 | 0,164 | Mac CPU (activaciones cuantizadas al vuelo, dependiente del trozeado en chunks) |
| int8 | 52/53 | 0,032 | 0,011 | Mac GPU Metal (int8 computado en float, un chunk por slot), sobre 53 filas del ejemplo |

## Requisitos de hardware

- **VRAM estimada**: el peso del bundle fp16 ocupa 5,51 GB en disco, pero XNNPACK lo expande a 7,5 GB en memoria cuando lo ejecuta en CPU. Para fp16-int8vocab, el pico de RSS en GPU de Mac es de 7,0 GB frente a 15,6 GB en fp16. El bundle int8 ocupa 3,17 GB en disco y es el diseñado para móvil.
- **GPU recomendadas**: en la documentación se han probado Mac (CPU y GPU con Metal) y Galaxy S26 (CPU y GPU, con LiteRT-LM v0.16.0). Para GPU de escritorio no se detalla modelo de tarjeta; el bundle fp16-int8vocab está pensado para aproximadamente la mitad de memoria del fp16 (7,0 GB de pico).
- **Cabida en GPU consumer**: el bundle int8 y fp16-int8vocab caben en GPUs de consumo de 8 GB o más; el fp16 completo es más apretado y se probó en Mac con 7,0 GB de pico pero en fp16 los pesos no cuantizados son mayores. La variante fp16 no está recomendada para móviles (XNNPACK expande los pesos a 7,5 GB).
- **Opciones de despliegue**: LiteRT-LM 0.17.1 para Mac (CPU y GPU), LiteRT-LM v0.16.0 para Galaxy S26 (CPU y GPU). La lectura de referencia usa `ai-edge-litert==2.2.0`, `numpy`, `Pillow` y `tokenizers<1`, sin `torch` ni `transformers`.
- **Latencia y throughput**: no se han publicado datos de latencia ni throughput en la información disponible. Se documenta el tamaño de las cachés generadas: 7,54 GB (fp16), 6,02 GB (fp16-int8vocab) y 1,90 GB (int8) de decoder, más 1,31 GB de encoder y adaptador; en GPU, la caché de programa del decoder crecía 270,66 MB por creación de motor (821,63 MB tras tres) y 508,56 MB para la cabeza int8.
- **Galaxy S26**: con int8, el primer token fue la letra correcta en 6/6 filas en ambos backends; no se midieron probabilidades en el dispositivo porque el runtime devuelve solo texto.

## Comparativa con modelos similares

Los datos disponibles permiten comparar las tres variantes del propio bundle; no hay datos de modelos comparables en la información proporcionada.

| Modelo / bundle | Parámetros | Contexto | Peso en disco | Licencia | Uso |
|---|---|---|---|---|---|
| decider-2b-vision fp16 | 2B | 4096 tokens | 5,51 GB | Apache 2.0 | Escritorio (CPU/GPU), más cercano al modelo base |
| decider-2b-vision fp16-int8vocab | 2B | 4096 tokens | 4,50 GB | Apache 2.0 | GPU de escritorio, ~mitad de memoria que fp16 |
| decider-2b-vision int8 | 2B | 4096 tokens | 3,17 GB | Apache 2.0 | Móvil (Galaxy S26 CPU y GPU) |

## Limitaciones y advertencias

- Modelo de un solo paso por pregunta: no genera texto libre ni enruta entre preguntas complejas; solo lee logits en una posición de respuesta por opción.
- Idioma exclusivamente inglés (`en`).
- Longitud de contexto efectiva corta: la cache tiene 4096 tokens y una imagen de 256×256 consume 64, por lo que caben pocas fracciones adicionales; el tamaño de imagen es fijo en 256×256 en los bundles.
- La cuantización int8 en CPU degrada la calibración de forma notable: máximo Δp de 0,429 con 51/53 coincidencias, y además depende del trozeado en chunks (máximo Δp 0,233 con un chunk relleno). En GPU Metal (int8 computado en float) la degradación baja a 0,032 (52/53).
- Las probabilidades en el dispositivo (Galaxy S26) no se midieron porque el runtime devuelve solo texto; solo se verificó la letra del primer token en 6/6 filas.
- La variante fp16 no debe usarse en móvil: XNNPACK expande los pesos a 7,5 GB y no fue probada en Galaxy S26.
- No se han publicado datos de entrenamiento, sesgos ni evaluaciones cuantitativas de alucinación; la información se remite a la model card del modelo base.
- El paquete es una conversión de terceros (litert-community) que cambia el formato pero no los pesos; planes de soporte y evaluciones dependen del modelo original y del runtime LiteRT-LM.
- No dispone de tool calling, generación de código, agentes multi-paso ni otras capacidades típicas de modelos generativos.
- Licencia Apache 2.0 en los pesos de esta conversión; el uso de los pesos del modelo base y del runtime LiteRT-LM puede tener términos adicionales que conviene revisar antes de producción.

## Enlaces

- Hugging Face: https://huggingface.co/litert-community/decider-2b-vision-LiteRT
- Modelo base: https://huggingface.co/Mapika/decider-2b-vision
- Modelo de texto base: https://huggingface.co/Qwen/Qwen3.5-2B-Base
- Bundle fp16: https://huggingface.co/litert-community/decider-2b-vision-LiteRT/blob/main/decider-2b-vision_fp16.litertlm
- Bundle int8: https://huggingface.co/litert-community/decider-2b-vision-LiteRT/blob/main/decider-2b-vision_int8.litertlm
- Checksums: https://huggingface.co/litert-community/decider-2b-vision-LiteRT/blob/main/SHA256SUMS
- Imagen de ejemplo: `reference/fixtures/images/game_pong_atari_up_160x210.png`
- Script de lectura de referencia: `reference/decider_litert.py`
- Petición de ejemplo: `reference/example_request.json`
