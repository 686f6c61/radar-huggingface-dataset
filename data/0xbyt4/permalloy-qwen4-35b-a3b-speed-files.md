# 0xbyt4/permalloy-Qwen4-35B-A3B-speed-files

## Resumen

`permalloy-Qwen4-35B-A3B-speed-files` no es un modelo de lenguaje, sino un paquete de dos ficheros auxiliares publicados por el usuario 0xbyt4 para acelerar la inferencia de Qwen4-35B-A3B en Apple Silicon con el motor propio permalloy. Concretamente, contiene una cabeza de borrador (draft head) de 32,7 MB entrenada específicamente sobre la cuantización GSQ-RCO IQ3_XXS, y un fichero de pesos densos reformateados a 4,3 bits (530,5 MB) para el mismo pack.

El modelo subyacente es Qwen4-35B-A3B, desarrollado por el equipo Qwen de Alibaba Cloud, de arquitectura híbrida con componentes GatedDeltaNet/SSM y atención, con 35.000 millones de parámetros totales y 3.000 millones activos (es un modelo MoE). La versión empaquetada como GGUF GSQ-RCO proviene de ISTA-DASLab. Los ficheros de velocidad están publicados con licencia Apache 2.0 y se distribuyen como material complementario del motor permalloy, disponible en GitHub.

La relevancia de este paquete es práctica: aplica decodificación especulativa con una draft head afinada al pack concreto, lo que según las mediciones del autor aporta mejoras de entre el 1,6% y el 4,2% en velocidad, y reduce la fracción de probabilidad de los tokens que la cabeza no puede borrador (del 7,5% al 3,7% en chat en inglés). El uso de los ficheros requiere descargar previamente el pack GGUF completo de ISTA-DASLab.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible en esta ficha; el modelo base Qwen4-35B-A3B usa componentes GatedDeltaNet/SSM y atención (arquitectura híbrida) según se describe en el README |
| Parametros totales | 35.000 millones (modelo base); los ficheros de este repo suman 563,2 MB |
| Parametros activos | 3.000 millones (modelo base MoE, inferido de la nomenclatura A3B) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Draft head sin cuantizar explícita; pesos densos en 4,3 bits (layout 4-bit tipo GPTQ), pack base en IQ3_XXS |
| Idiomas soportados | La lista de ids del draft head está elegida para inglés y código; el resto de idiomas no obtienen ganancia |
| Licencia | apache-2.0 |
| Formato de pesos | Draft head en `.head` (formato propietario de permalloy); pesos densos en `.f2.owt`; pack base en GGUF (`-00001-of-00002.gguf`) |

## Arquitectura y entrenamiento

Los ficheros publicados no son pesos completos del modelo, sino dos artefactos de optimización. La draft head parte de la cabeza MTP (52 millones de parámetros) del modelo en formato 8 bits de `mlx-community/Qwen4-35B-A3B-oQ4e-mtp` y se entrena sobre respuestas generadas por el propio pack GSQ-RCO IQ3_XXS (prosa, explicaciones y código, mayoritariamente en inglés), usando las probabilidades del modelo como objetivos. Los últimos pasos del entrenamiento se ejecutan a través del redondeo a 4 bits (`q4_1`). La cabeza incluye un hash de la cabeza original del pack y una lista de 32.768 identificadores de token elegidos para inglés y código.

Los pesos densos consisten en 206 tensores redondeados al layout de 4 bits del motor mediante un método tipo GPTQ. Afecta a las hyper-connections y a tensores concretos (`ssm_out`, `attn_q`, `attn_output` y las proyecciones GatedDeltaNet que el pack tiene a 5 o 6 bits). El ajuste del redondeo se realiza sobre 48 textos de 1.025 tokens (respuestas y conversaciones con herramientas del pack, más manuales, documentación y código fuente públicos, en varios idiomas). Este fichero altera la salida del modelo de forma lossy.

No se dispone de información sobre el entrenamiento completo del modelo base Qwen4-35B-A3B (tokens, composición del dataset, RLHF/DPO) en la documentación proporcionada.

## Capacidades

- Generación de texto y código en inglés, con soporte multilingüe parcial en el modelo base (la lista de ids de la draft head solo está optimizada para inglés y código).
- Decodificación especulativa mediante draft head compatible con el pack GSQ-RCO IQ3_XXS.
- Conversaciones con herramientas (tool calling) observadas en las mediciones: 12 turnos de 3 conversaciones con herramientas.
- Tareas con respuestas verificables: se evaluaron 2.304 filas de tareas difíciles con respuestas comprobables.
- Razonamiento y matemáticas: no disponible en esta documentación.
- Capacidades de visión y audio: no disponible.
- No es un modelo ejecutable por sí mismo: los ficheros solo los lee el motor permalloy.

## Casos de uso

- Inferencia local en Apple Silicon con permalloy: el caso principal es ejecutar Qwen4-35B-A3B cuantizado en IQ3_XXS en un Mac con chip M5 o posterior, usando la draft head para decodificación especulativa. El perfil `fast` del motor detecta la cabeza automáticamente.
- Aceleración de generación de código en local: la draft head está entrenada con respuestas de código del pack y una lista de ids orientada a código; en 11 respuestas de prosa y código se midió 155,2 tok/s frente a 149,1 tok/s (+4,1% ± 0,8).
- Chat en inglés con ventana de contexto amplia: la lista de ids cubre 32.768 tokens y reduce los fallos de borrador del 7,5% al 3,7% en chat en inglés, mejorando la tasa de aceptación en conversaciones largas.
- Agentes con uso de herramientas: las mediciones en 12 turnos de 3 conversaciones con herramientas muestran 209,7 tok/s frente a 206,5 tok/s (+1,6% ± 1,2), útil para pipelines de agentes en local.
- Servicio de generación reproducible con pesos densos alternativos: con `--weights` se puede sustituir el redondeo del pack por uno de 4,3 bits ajustado a las entradas reales (167,1 tok/s frente a 159,6 tok/s en 16 prompts fijos), asumiendo una pérdida de 0,016 en loss por token en textos humanos y mantener 82,2% frente a 82,9% en tareas verificables.
- Ajuste de la lista de ids para otros idiomas: mediante `tools/draft_head.py pack --ids` en el repositorio del motor se puede construir una lista adaptada a un idioma distinto del inglés, ya que la lista publicada no aporta ganancia en otras lenguas.

## Benchmarks y rendimiento

Mediciones realizadas en un M5 Pro con 48 GB y macOS 27, temperatura 1, `top_p` 0,95, `top_k` 20, perfil `fast` y una única conversación. Los ratios se calculan a partir de los borradores aceptados y los tiempos medidos de un forward, no de respuestas cronometradas.

| Texto | Cabeza del pack | Cabeza entrenada | Cambio |
|---|---|---|---|
| 11 respuestas, prosa y código | 149,1 tok/s | 155,2 tok/s | +4,1% ± 0,8 |
| 8 respuestas a otros prompts | 159,4 tok/s | 166,1 tok/s | +4,2% ± 0,6 |
| 12 turnos de 3 conversaciones con herramientas | 206,5 tok/s | 209,7 tok/s | +1,6% ± 1,2 |

Nota: esta tabla se midió antes de añadir la lista de ids.

Cobertura de la lista de ids (probabilidad del modelo sobre tokens que la cabeza no puede borrador):

| Texto | Sin lista (ids < 32.768) | Con esta lista |
|---|---|---|
| Chat en inglés | 7,5% | 3,7% |
| Prosa y código en inglés | 5,0% | 2,9% |
| Conversaciones con herramientas | 1,9% | 0,9% |

Pesos densos: 16 prompts fijos, dos pasadas cada uno, con cabeza entrenada y un fichero adicional no publicado, en una build del 23-12-2026: 167,1 tok/s frente a 159,6 tok/s con los pesos del pack. Coste medido: la loss por token sube 0,016 (error estándar 0,005) en diez textos humanos y 0,057 (0,016) en seis textos generados por el pack; en 2.304 filas de tareas duras con respuestas comprobables, 82,2% correctas frente a 82,9% (error estándar 0,6).

## Requisitos de hardware

- Unidad medida: Apple M5 Pro, 48 GB, macOS 27. El autor indica que las GPUs sin unidades matriciales (anteriores a M5) no han ejecutado estos ficheros.
- No hay datos de VRAM para GPUs discretas (A100, H100, RTX 4090): no disponible.
- Tamaño de los ficheros: 563,2 MB en total (32,7 MB de draft head y 530,5 MB de pesos densos), más el pack base GGUF IQ3_XXS de dos partes, que es imprescindible.
- Motor: exclusivamente permalloy (instalación desde GitHub). No lo leen vLLM, llama.cpp, Ollama ni TGI.
- Commandos de uso: descarga del `.head` con `curl`, verificación con `shasum -a 256 -c` y arranque de `permalloy Qwen4-35B-A3B-GSQ-RCO-IQ3_XXS-00001-of-00002.gguf`; los pesos densos se cargan con `--weights`.
- Throughput medido: 155,2 a 209,7 tok/s según el caso, con la cabeza entrenada en M5 Pro.

## Comparativa con modelos similares

| Aspecto | permalloy speed files (este repo) | Pack GSQ-RCO IQ3_XXS (ISTA-DASLab) | Cabeza MTP oQ4e (mlx-community) |
|---|---|---|---|
| Tipo | Ficheros auxiliares de aceleración | Pack cuantizado GGUF del modelo | Modelo con cabeza MTP 8 bits |
| Motor | permalloy | permalloy (vía GGUF) | MLX |
| Tamaño | 563,2 MB (sin modelo base) | No disponible | No disponible |
| Efecto | +1,6% a +4,2% tok/s; 4,3 bits con pérdida | Baseline de la comparativa | Origen del entrenamiento de la cabeza |
| Licencia | apache-2.0 | no disponible | no disponible |

No hay otros modelos comparables de la misma categoría documentados en la información proporcionada.

## Limitaciones y advertencias

- No es un modelo: solo funciona dentro de permalloy y únicamente con el pack `Qwen4-35B-A3B-GSQ-RCO-IQ3_XXS`.
- El fichero de pesos densos altera la salida del modelo (lossy); el motor no comprueba a qué pack pertenece un `--weights`, por lo que usar el fichero equivocado puede degradar la generación.
- La lista de ids no aporta mejora en idiomas distintos del inglés; se recomienda generar una lista propia con `tools/draft_head.py pack --ids`.
- Las mediciones provienen de una sola máquina (M5 Pro, 48 GB, macOS 27) y de una única conversación; no hay datos de latencia ni throughput en hardware discreto.
- Los ficheros no han sido revisados ni respaldados por Qwen ni por ISTA-DASLab; es un proyecto independiente.
- Riesgo de alucinación y sesgos: no evaluados en la documentación proporcionada.
- El modelo base se ha cuantizado a IQ3_XXS, lo que ya introduce degradación; el fichero de pesos densos añade una pérdida adicional medible (0,016 de loss en textos humanos).

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/0xbyt4/permalloy-Qwen4-35B-A3B-speed-files
- Motor permalloy: https://github.com/0xbyt4/permalloy
- Documentación de la draft head: https://github.com/0xbyt4/permalloy/blob/main/docs/DRAFT_HEAD.md
- Documentación de los pesos densos: https://github.com/0xbyt4/permalloy/blob/main/docs/DENSE_WEIGHTS.md
- Modelo base Qwen4-35B-A3B: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Pack GSQ-RCO GGUF: https://huggingface.co/ISTA-DASLab/Qwen4-35B-A3B-GSQ-RCO-GGUF
- Modelo MLX con MTP 8 bits (origen de la cabeza): https://huggingface.co/mlx-community/Qwen4-35B-A3B-oQ4e-mtp
- Papers referenciados en las etiquetas: arxiv:2604.18556 y arxiv:2605.00649 (enlaces completos no disponibles en la información proporcionada)
