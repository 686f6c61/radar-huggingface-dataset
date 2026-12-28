# Joakimpalm-Zen/NemoChonk-Nano-95B-A7B-Preview-Compact-GGUF

## Resumen

NemoChonk Nano 95B A7B Preview Compact GGUF es una cuantización comunitaria en formato GGUF del modelo base `mistralai/NemoChonk-Nano-95B-A7B-Preview`, publicada por el usuario Joakimpalm-Zen. El modelo original es un mixture-of-experts (MoE) de 95.192.439.439 parámetros totales con 7B activos (denominación A7B), orientado a generación de texto conversacional. Esta release no contiene los pesos en precisión nativa, sino dos variantes cuantizadas diseñadas para ejecutarse en Apple Silicon con Metal, repartiendo el cómputo de expertos entre GPU y CPU.

La publicación es relevante por su enfoque de ingeniería: en lugar de ofrecer una única cuantización homogénea, propone dos configuraciones con compromisos explícitos y medidos. N4B (Q4K-Embed-Q5K-Head, 54,4 GB) es la opción recomendada para Runner 1.30.0, con un rendimiento prácticamente idéntico al padre Q8_0 MXFP4. H104 (MXFP4-IQ3-H104, 39,7 GB) ahorra 15,37 GB en disco a costa de más memoria de dispositivo, menor velocidad y una pérdida medible de precisión, y exige un parche experimental del runtime.

El contexto declarado en las pruebas del autor es de 250.000 tokens con batch 256 en Metal, aunque la validación de recuperación no se ha medido a esa longitud: la comprobación más larga usó 2.048 tokens de entrada. La licencia es la Mistral 5 Ecosystem Open-Weight License, heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mixture-of-experts), con bloque MTP en el padre y en N4B; H104 omite el bloque MTP |
| Parametros totales | 95.192.439.439 |
| Parametros activos | 7B (denominación A7B del modelo base) |
| Longitud de contexto | Hasta 250.000 tokens declarados en la planificación de memoria del Runner; validación real limitada a 2.048 tokens de entrada |
| Tipos de cuantizacion | GGUF: Q8_0 MXFP4 (referencia), N4B con embedding Q4_K y head Q5_K sobre tronco y expertos MXFP4, H104 con MXFP4, IQ3_XXS en expertos mapeados a CPU y Q6_K en matrices densas seleccionadas |
| Idiomas soportados | No disponible |
| Licencia | mistral-5-ecosystem-open-weight (Mistral 5 Ecosystem Open-Weight License) |
| Formato de pesos | GGUF (tres ficheros: Q8_0 MXFP4 de 55.111.639.040 bytes, N4B de 54.406.995.968 bytes, H104 de 39.744.773.120 bytes) |

## Arquitectura y entrenamiento

El modelo base es un MoE de Mistral con 95,19 mil millones de parámetros totales y aproximadamente 7.000 millones activos por token. La distribución de expertos se gestiona explícitamente en esta release: el fichero H104 mantiene 104 slots de expertos nativos MXFP4 en Metal por cada capa MoE y mapea los 408 slots restantes a la permutación del padre usando el fichero IQ3_XXS de la release ISTA-DASLab GSQ-RCO, que ejecuta la CPU. N4B conserva el tronco, los pesos de expertos y el bloque MTP del padre Q8_0 MXFP4, y solo recuantiza el embedding a Q4_K y la salida a Q5_K, resultando en un fichero de precisión mixta.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni sobre si hubo RLHF, DPO u otras etapas de alineamiento, ya que la model card de esta release solo documenta el proceso de cuantización y los cambios respecto al padre. La innovación técnica destacable es el esquema de offload selectivo de expertos entre GPU y CPU con contabilidad explícita de memoria (planner del Runner), más un parche Apache-2.0 que modifica el loader, la previsión de memoria y los kernels de expertos en host para formatos mixtos.

## Capacidades

- Generación de texto conversacional y de respuesta a preguntas (pipeline `text-generation`, tag `conversational`).
- Ejecución de un MoE de 95B con solo 7B activos, lo que reduce el coste computacional por token frente a un modelo denso equivalente.
- Razonamiento y generación de código y matemáticas: no documentado específicamente en esta release; las capacidades del modelo base no se detallan aquí.
- Tool calling y function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponible.
- Modo de razonamiento extendido: el bloque MTP (multi-token prediction) está presente en N4B y en el padre, pero las instrucciones de ejecución recomendadas lo desactivan con `--no-mtp`.
- Reparto híbrido de cómputo GPU/CPU para expertos, con control del número de expertos "calientes" en GPU (`--hot-experts 60` en N4B, `--hot-experts 104` en H104).

## Casos de uso

- Inferencia local en Apple Silicon de gran memoria: las cifras de memoria del planner (12,01 GB de dispositivo y 42,37 GB de host para N4B) indican que el modelo está pensado para equipos tipo Mac con 128 GB de memoria unificada, donde una GPU discreta no sería necesaria ni suficiente.
- Asistente de contexto largo en estación de trabajo: con una capacidad de contexto planificada de 250.000 tokens y batch 256 se puede plantear análisis de documentos extensos, aunque el autor advierte que no hay medición de recuperación a esa longitud y que la validación real llega a 2.048 tokens.
- Evaluación de cuantizaciones por equipos de investigación: la release incluye `evaluation.json` con hashes de referencia, KL de doble precisión sobre vocabulario completo y acuerdo top-1, lo que permite reproducir y auditar el compromiso precisión/tamaño entre Q8_0 MXFP4, N4B y H104.
- Prototipado de despliegue híbrido GPU/CPU: el mecanismo de expertos calientes en Metal y expertos remotos en CPU es directamente aplicable a arquitecturas MoE que no caben en memoria de dispositivo.
- Generación de texto por lotes moderados en local: las tasas medidas (N4B: 27,74 tok/s de decodificación con 512 tokens de prompt y 64 generados, mediana de tres procesos frescos) sirven como referencia para dimensionar un servicio de un solo slot.
- Experimentación con runtime: H104 exige aplicar el parche `tools/engine-nano.patch` sobre una copia exacta del repositorio xyntetik-runner (revisión `e8d4623a49e4ad082d38275fe9016be8e895c695`), lo que lo convierte en un caso de estudio de integración de kernels host para formatos mixtos.
- Comparativa de embeddings y heads de salida: N4B demuestra que recuantizar embedding a Q4_K y head a Q5_K no degrada apreciablemente el modelo (NLL media 2,47081 frente a 2,47203 del control), útil como referencia para otras reducciones de cabeceras y embeddings.

## Benchmarks y rendimiento

Los datos aportados son de la evaluación del autor frente a una referencia float32 de los pesos fuente, con KL de doble precisión sobre vocabulario completo y acuerdo top-1 en posiciones donde el margen de referencia supera 0,5. Las tasas son medianas de tres procesos frescos con 512 tokens de prompt y 64 generados, con las 40 capas del tronco en Metal y sin fallback.

| Variante | NLL media | KL media | Top-1 claro / 1.481 | Top-1 total / 2.047 | Prompt tok/s | Decode tok/s |
|---|---:|---:|---:|---:|---:|---:|
| Q8_0 MXFP4 (control) | 2,47203 | 0,006024 | 1.480 | 1.973 | 81,58 | 27,20 |
| N4B (Q4K-Embed-Q5K-Head) | 2,47081 | 0,006987 | 1.480 | 1.940 | 82,36 | 27,74 |
| H104 (MXFP4-IQ3-H104) | 2,50109 | 0,049400 | 1.445 | 1.796 | 22,33 | 16,86 |

No hay benchmarks de tareas estándar (MMLU, HumanEval, GSM8K u otros). El autor indica que H104 superó por poco el criterio de aceptación (KL media ≤ 0,05 y al menos 97% de acuerdo claro), que perdió 204 posiciones correctas y ganó 27, y que N4B reduce ligeramente la pérdida en esta muestra pero pierde 33 coincidencias netas top-1. Las tasas de H104 proceden de un prototipo con los mismos pesos antes de una corrección de etiqueta de tipo GGUF y de admitir el runtime con comprobaciones más estrictas; se recalificó el modelo H104 distribuido con el parche incluido y se reprodujeron las 2.047 probabilidades logarítmicas, listas top y valores de argmax.

## Requisitos de hardware

- Presupuesto de memoria según el planner del Runner (un slot, contexto 250.000, batch 256, Metal, GB decimales): Q8_0 MXFP4 referencia 12,72 GB de dispositivo y 42,37 GB de host (55,09 GB combinado); N4B 12,01 GB de dispositivo y 42,37 GB de host (54,38 GB combinado); H104 15,36 GB de dispositivo y 26,16 GB de host (41,52 GB combinado).
- Equipo de pruebas del autor: Mac con chip M5 y 128 GB de memoria unificada. No hay medición de encaje en GPU discreta.
- No cabe en GPU de consumo convencional tipo RTX 4090 de 24 GB: el modelo requiere, como mínimo, 41,52 GB combinados con el esquema más agresivo y reparte el resto en memoria de host (26,16 GB). No hay datos para A100, H100 u otras GPU de centro de datos.
- Despliegue: Runner 1.30.0 de xyntetik-runner para N4B; para H104, una copia limpia del repositorio en la revisión fija `e8d4623a49e4ad082d38275fe9016be8e895c695` con el parche `tools/engine-nano.patch` aplicado y compilado con `make STRICT=1 runner test-nemochonk-metal`. El Runner estándar no puede ejecutar el layout de H104.
- Parámetros de ejecución recomendados: `--gpu auto -c 250000 -b 256 --temp 0 -s 1 -n 64`, con `--hot-experts 60` y `--no-mtp` para N4B, y `--hot-experts 104` y `--no-mtp` para H104. La variable `RUNNER_GPU_FALLBACK=fail` evita el fallback silencioso.
- Rendimiento medido: N4B 82,36 tok/s de prompt y 27,74 tok/s de decodificación; Q8_0 MXFP4 81,58 y 27,20; H104 22,33 y 16,86. N4B está dentro del ruido respecto al control; H104 es aproximadamente 2,7 veces más lento en prompt y 0,61 veces en decodificación.
- Restricciones operativas de H104: solo está soportada la configuración de un slot en Metal sobre Apple Silicon, con exactamente 104 expertos calientes y MTP desactivado; se desaconsejan adaptadores, offload por PCIe y warm sharing.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento de referencia | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NemoChonk Nano 95B A7B Preview Q8_0 MXFP4 (padre en la cadena de derivación) | 95,19B totales, 7B activos | No disponible | NLL 2,47203; KL 0,006024; 81,58 / 27,20 tok/s | Mistral 5 Ecosystem Open-Weight | Hugging Face, Joakimpalm-Zen |
| NemoChonk Nano 95B A7B Preview Compact N4B | 95,19B totales, 7B activos | 250.000 (planificado) | NLL 2,47081; KL 0,006987; 1.480 top-1 claro; 82,36 / 27,74 tok/s | Mistral 5 Ecosystem Open-Weight | Hugging Face, esta release |
| NemoChonk Nano 95B A7B Preview Compact H104 | 95,19B totales, 7B activos | 250.000 (planificado) | NLL 2,50109; KL 0,049400; 1.445 top-1 claro; 22,33 / 16,86 tok/s | Mistral 5 Ecosystem Open-Weight | Hugging Face, esta release |
| ISTA-DASLab NemoChonk-Nano-95B-A7B-Preview-GSQ-RCO-GGUF | 95,19B totales, 7B activos | No disponible | No disponible | No disponible | Hugging Face, ISTA-DASLab |

No hay datos de benchmarks de tarea ni de otros modelos de la misma categoría en la información disponible, por lo que la comparación se limita a las variantes del propio NemoChonk.

## Limitaciones y advertencias

- H104 está en estado de prototipo: requiere un parche Apache-2.0 sobre una revisión exacta del runtime, el Runner estándar no lo ejecuta y sus tasas de throughput proceden de un prototipo previo a la corrección de etiqueta de tipo GGUF.
- La validación de calidad es una muestra, no un benchmark completo: el autor indica explícitamente que los resultados son de una muestra y que las pequeñas diferencias de N4B justifican repetir las pruebas.
- No existe medición de recuperación a 250.000 tokens: la comprobación más larga usó 2.048 tokens de entrada, de modo que el rendimiento en el contexto máximo declarado es una estimación del planner de memoria, no una medición efectiva.
- No hay medición de encaje ni de rendimiento en GPU discreta; todos los presupuestos de memoria corresponden a Metal en Apple Silicon.
- Las cifras de memoria son estimaciones del planner y no incluyen el espacio de runtime, sistema operativo y otras asignaciones: el autor pide reservar margen adicional.
- Riesgo de alucinación, sesgos y comportamiento multilingüe: no documentados en esta release y en general no disponibles; la licencia solo cubre los términos del modelo base.
- Restricciones de licencia: la Mistral 5 Ecosystem Open-Weight License no es una licencia open source de permisos plenos; su uso comercial debe revisarse en el archivo `LICENSE.md` del repositorio antes de desplegar en producción.
- El número de idiomas soportados no está declarado en esta release, por lo que no se puede garantizar cobertura multilingüe.
- La release tiene 0 descargas y 0 likes en el momento de la consulta, y los ficheros de evaluación se distribuyen por digest y de forma externa a la release, lo que complica la verificación independiente.
- El tamaño del repositorio es de 94,2 GB porque contiene los tres ficheros GGUF; descargar solo uno de ellos es imprescindible para economizar disco, y el autor lo indica explícitamente.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Joakimpalm-Zen/NemoChonk-Nano-95B-A7B-Preview-Compact-GGUF
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Pesos originales del modelo base (revisión fijada): https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview/tree/9cd610c3f4de49ebdaed5ca745acee74757713d6
- Padre Q8_0 MXFP4 usado como punto de partida: https://huggingface.co/Joakimpalm-Zen/NemoChonk-Nano-95B-A7B-Preview-Q8_0-MXFP4-GGUF/tree/c9f422c4295c5980382bf16da7179d6a467ac3a9
- Release ISTA-DASLab GSQ-RCO (fichero IQ3_XXS): https://huggingface.co/ISTA-DASLab/NemoChonk-Nano-95B-A7B-Preview-GSQ-RCO-GGUF/tree/e91443894077fb5c48c426c242fe05e277bf9137
- Runtime xyntetik-runner, release 1.30.0: https://github.com/Joakimpalm-Zen/xyntetik-runner/releases/tag/v1.30.0
- Licencia: LICENSE.md (incluido en el repositorio de Hugging Face)
- Ficheros de evaluación y sumas de verificación: evaluation.json y SHA256SUMS (incluidos en el repositorio de Hugging Face)
