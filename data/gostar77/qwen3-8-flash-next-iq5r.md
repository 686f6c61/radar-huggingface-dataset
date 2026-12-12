# gostar77/qwen3.8-flash-next-iq5r

## Resumen

Qwen3.8-Flash-Next IQ5R es una cuantización de precisión mixta del checkpoint BF16 Qwen3.8-Flash-Next, publicada por el usuario gostar77 bajo el formato propietario Radiance RAD2. El artefacto ocupa 188 GB en el repositorio (175 GiB declarados por el autor) y contiene 51.489 tensores de pesos. No es un modelo nuevo ni un fine-tuning: es una recompresión del modelo base orientada a reducir el espacio en disco y el ancho de banda de memoria manteniendo la fidelidad distribucional respecto al BF16 original.

El modelo base es un transformer con mezcla de expertos (MoE) de Qwen, del que la model card no detalla el número de parámetros totales ni activos, la longitud de contexto ni la composición del dataset de entrenamiento. La cuantización emplea GPTQ con trellis U5 en las puertas y proyecciones de subida de los expertos enrutados del tronco, GPTQ W5NL con grupos de 64 en las proyecciones de bajada, y deja diez expertos protegidos en BF16. Las partes PLE y de visión se conservan en BF16, y el bloque borrador MTP se cuantiza a GPTQ U4/W4NL.

Su relevancia es doble: por un lado, demuestra una receta de cuantización reproducible con métricas de fidelidad publicadas (KL medio de 0,10565 y 92,50 % de acuerdo top-1 frente al BF16); por otro, exige un runtime específico (Radiance 2.3.0 o superior) y un parche histórico contra los commits `2a2b7563` / `e52f8a0b`, lo que limita su uso a entornos que puedan aplicar esa infraestructura.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con mezcla de expertos (MoE), derivado de Qwen3.8-Flash-Next; incluye bloque MTP (multi-token prediction) y componentes SSM (`ssm_inz`) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GPTQ U5 trellis (gate/up de expertos enrutados), GPTQ W5NL grupo-64 (down), GPTQ U5 calibrado (`attn_qg`, `ssm_inz`), I8 en el resto de lineales del tronco, GPTQ U4/W4NL en el bloque MTP, BF16 en PLE, visión y diez expertos protegidos |
| Idiomas soportados | no disponible |
| Licencia | qwen-community-license-1.0 (etiquetada como `other` en Hugging Face) |
| Formato de pesos | Radiance RAD2 (artefacto propietario, 51.489 tensores, 175 GiB); no se distribuye en safetensors ni GGUF |

## Arquitectura y entrenamiento

El modelo base Qwen3.8-Flash-Next es un transformer con mezcla de expertos que incorpora atención con componentes de espacio de estados (`ssm_inz`) y un bloque de predicción multi-token (MTP) usado como borrador para decodificación especulativa. La model card de esta cuantización no aporta detalles sobre el número de tokens de entrenamiento, la composición del corpus ni si hubo RLHF o DPO en el modelo original; esa información corresponde a la model card del checkpoint BF16 de Qwen y no se reproduce aquí.

La innovación técnica de este artefacto es la receta de cuantización mixta: los expertos enrutados del tronco usan trellis U5 en gate/up y W5NL con grupos de 64 en down, con diez expertos preservados en BF16 para limitar la degradación; `attn_qg` y `ssm_inz` reciben GPTQ U5 calibrado y el resto de lineales del tronco van por la ruta I8. La calibración se realizó con 24.816 ficheros RADGRAM2 publicados en un dataset aparte, más 518 Gram del bloque MTP con seis alias de entrada compartida. El bloque MTP se cuantizó a U4/W4NL donde había calibración capturada y a codificaciones RTN en el resto, y el autor advierte que la especulación MTP no está validada: en una prueba corta de escritura se aceptaron 43 de 102 tokens borrador y la respuesta difirió de la ejecución sin especulación.

## Capacidades

- Generación de texto y razonamiento en modo thinking, con `enable_thinking` y `reasoning_effort` configurables (el autor evalúa con `xhigh`).
- Generación de código: el conjunto de evaluación incluye los 164 problemas de HumanEval con ejecución de tests oficiales sobre la función extraída.
- Razonamiento matemático: evaluación sobre los 500 problemas de test de MATH-500 comparando la última respuesta en `\boxed{}`.
- Tool calling y function calling: evaluación sobre las 400 llamadas simples de BFCL v3, con esquemas JSON Schema normalizados (`dict`→`object`, `float`→`number`, `tuple`→`array`, `any`→`string`).
- Decodificación especulativa mediante el bloque MTP incluido, aunque sin validación de paridad declarada.
- Capacidades de visión: los pesos de visión se conservan en BF16, aunque la model card no documenta tareas multimodales concretas.
- Capacidades multilingües: no documentadas en la información disponible.

## Casos de uso

- Evaluación de recetas de cuantización: el artefacto sirve como referencia reproducible para comparar KL, acuerdo top-1 y perplejidad frente al BF16, con ficheros de puntuación y manifiesto de corpus en `evaluation/`.
- Despliegue en servidores con VRAM limitada: al reducir el checkpoint a 175 GiB con expertos parcialmente en BF16, permite servir el modelo con tensor parallelism en nodos que no admitirían el BF16 completo.
- Generación de código asistida con verificación automática: el modelo resuelve el 92,7 % de HumanEval en la evaluación del autor, por lo que encaja en pipelines que extraen la función generada y ejecutan tests unitarios.
- Agentes con tool calling: el 89,0 % de acierto en BFCL simple permite integrarlo en orquestadores que emiten llamadas JSON Schema a APIs internas.
- Razonamiento matemático por lotes: el 84,6 % en MATH-500 con decodificación greedy lo hace apto para generación de soluciones paso a paso en entornos educativos o de verificación simbólica previa.
- Investigación sobre decodificación especulativa: el bloque MTP cuantizado permite experimentar con borradores internos, aunque el autor reporta ausencia de paridad y conviene medir la aceptación en cada carga de trabajo.
- Replicación de benchmarks en hardware propio: los scripts de evaluación, los intervalos bootstrap y los hashes SHA-256 permiten reproducir la clasificación por tareas con TP=2 y KV en BF16.

## Benchmarks y rendimiento

Comparación distribucional frente al BF16 de referencia (106.851 posiciones de 64 documentos empaquetados de chat, código, tool-use y matemáticas, sin especulación):

| Modelo | KL medio | Acuerdo top-1 con BF16 | PPL (referencia BF16: 5,1333) |
|---|---:|---:|---:|
| Este IQ5R | 0,10565 | 92,50 % | 5,2482 (+2,24 %) |
| StillDeadcode IQR-V4 | 0,11941 | 91,90 % | 5,1442 (+0,21 %) |

Clasificación por tareas (prompts desempaquetados, greedy, KV BF16, sin especulación, thinking `xhigh`, tope de 4.096 tokens):

| Modelo | HumanEval | MATH-500 | BFCL simple | Media macro | Runtime |
|---|---:|---:|---:|---:|---|
| Este IQ5R | 152/164 (92,7 %) | 423/500 (84,6 %) | 356/400 (89,0 %) | 88,8 % | Radiance combined-466-469 |
| StillDeadcode IQR-V4 | 151/164 (92,1 %) | 420/500 (84,0 %) | 358/400 (89,5 %) | 88,5 % | Radiance combined-466-469 |
| W5 | 149/164 (90,9 %) | 421/500 (84,2 %) | 355/400 (88,8 %) | 87,9 % | Radiance v1.7.0 |

Intervalos bootstrap del 95 % (10.000 remuestreos, semilla 20261116): HumanEval 88,4–96,3 %, MATH-500 81,4–87,8 %, BFCL simple 85,8–92,0 %, media macro 86,7–90,7 % para este IQ5R. Los intervalos se solapan en todas las tareas, por lo que el orden por estimación puntual no constituye una separación estadística. Este IQ5R alcanzó el tope de 4.096 tokens en 15 de 164 respuestas de HumanEval y en 42 de 500 de MATH.

## Requisitos de hardware

- VRAM estimada para inferencia: el artefacto pesa 175 GiB, de modo que no cabe en una sola GPU de 80 GB; requiere tensor parallelism (el autor evalúa con TP=2, lo que implica al menos dos aceleradores de 80 GB o más).
- GPU recomendadas: H100 80 GB o A100 80 GB en configuraciones multi-GPU con TP=2 o superior; no se documenta soporte en GPUs de consumo.
- GPU de consumo: no cabe en RTX 4090 (24 GB) ni en configuraciones multi-GPU de consumo habituales por el tamaño del checkpoint y la dependencia del runtime Radiance.
- Opciones de despliegue: exclusivamente Radiance 2.3.0 o superior, con el parche `runtime.patch` aplicado sobre los commits `2a2b7563` / `e52f8a0b`; no hay soporte declarado para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; el autor solo reporta el tiempo de ejecución de los benchmarks en la compilación combined-466-469 sin cifras absolutas.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | HumanEval | MATH-500 | BFCL simple | Licencia | Formato |
|---|---|---|---|---|---|---|---|
| Este IQ5R | no disponible | no disponible | 92,7 % | 84,6 % | 89,0 % | qwen-community-license-1.0 | Radiance RAD2 |
| StillDeadcode IQR-V4 | no disponible | no disponible | 92,1 % | 84,0 % | 89,5 % | no disponible | Radiance |
| W5 (mismo autor) | no disponible | no disponible | 90,9 % | 84,2 % | 88,8 % | qwen-community-license-1.0 | Radiance |

Las tres alternativas derivan del mismo checkpoint BF16 y comparten limitaciones de runtime; las diferencias en las métricas caen dentro de los intervalos bootstrap solapados.

## Limitaciones y advertencias

- El bloque MTP no está validado: el autor reporta 43/102 tokens borrador aceptados en una prueba corta y una respuesta distinta a la ejecución sin especulación, por lo que no debe asumirse paridad.
- Las métricas publicadas son distribucionales y de tareas, no una evaluación exhaustiva; la propia model card advierte que la tabla de KL y la clasificación por tareas pueden no coincidir.
- La comparación frente a la variante W5 no pudo completarse porque el baseline W5 no arrancó en el intento de comparación.
- Dependencia estricta del runtime Radiance 2.3.0+ y de un parche contra commits concretos; cualquier actualización del runtime puede romper la compatibilidad.
- El formato RAD2 es propietario y no exportable a safetensors ni GGUF, lo que impide usar el ecosistema estándar de inferencia.
- Licencia qwen-community-license-1.0: conviene revisar sus términos antes de cualquier uso comercial, ya que impone condiciones específicas de la comunidad Qwen.
- Riesgo de alucinación y sesgos: no documentados en la información disponible; al ser una cuantización, hereda los del modelo base, pero el autor no publica análisis al respecto.
- Idiomas soportados y longitud de contexto no declarados, lo que dificulta planificar despliegues multilingües o de contexto largo.
- El repositorio tiene 14 descargas y 5 likes en el momento de la consulta, con un ecosistema de validación muy reducido fuera del propio autor.

## Enlaces

- [Modelo en Hugging Face](https://huggingface.co/gostar77/qwen3.8-flash-next-iq5r)
- [Variante IQ5R v4-u5-w5-bf16ple-radiance](https://huggingface.co/gostar77/qwen3.8-flash-next-iq5r-v4-u5-w5-bf16ple-radiance)
- [Licencia Qwen Community 1.0](https://huggingface.co/gostar77/qwen3.8-flash-next-iq5r-v4-u5-w5-bf16ple-radiance/blob/main/LICENSE)
- [Dataset de calibración Radiance](https://huggingface.co/datasets/gostar77/qwen3.8-flash-next-radiance-q5-w5dn64-grams)
- [Calibración del bloque MTP](https://huggingface.co/datasets/gostar77/qwen3.8-flash-next-radiance-q5-w5dn64-grams/tree/main/mtp-draft-calibration)
- [StillDeadcode IQR-V4 (comparativa)](https://huggingface.co/StillDeadcode/qwen3.8-next-flash-iqr-v4)
- [Variante W5 del mismo autor](https://huggingface.co/gostar77/qwen3.8-flash-next-radiance-q5-w5dn64-bf16ple)
- [Modelo base Qwen3.8-Flash-Next](https://huggingface.co/Qwen/Qwen3.8-Flash-Next)
