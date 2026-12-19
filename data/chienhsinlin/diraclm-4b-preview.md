# chienhsinlin/DiracLM-4B-preview

## Resumen

DiracLM-4B-preview es una publicacion de runtime de bitstar Inc (Taiwan) que no introduce pesos nuevos: reutiliza los pesos sin modificar de Qwen/Qwen3-4B y anade QSA (Quantum-inspired Sparse Attention), un mecanismo de atencion block-sparse orientado a acelerar el prefill de prompts muy largos. El modelo se distribuye como un paquete de transformers con licencia Apache-2.0 y se integra mediante un parche sobre vLLM 0.34 que activa el kernel block-sparse de FlashAttention-4.

La propuesta es ingenieril y experimental: QSA solo se aplica al prefill fresco de una unica peticion de al menos 32K tokens, manteniendo densas las ultimas 512 tokens del prompt (la "cola de pregunta"); por debajo de 32K y en toda la decodificacion se usa la atencion densa estandar. Con top-64 y ese tail denso, el autor reporta 1,27x de aceleracion a 32K tokens y 1,95x a 64K en una H100 con batch 1, a cambio de una perdida media de 3,0 puntos en tareas RULER a 65K.

Es relevante ahora porque documenta de forma inusual tanto los resultados positivos como los negativos (variantes sin tail denso que perdian 11-15 puntos, compresion con tensor networks que costaba 8,7 puntos de MMLU, seleccion de datos RL con QUBO que no alcanzaba el objetivo de 0,75x GPU-horas), y porque el autor declara explicitamente que no hay hardware cuantico ni ventaja cuantica implicados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Qwen3-4B) con atencion dispersa block-sparse QSA en prefill largo; atencion densa en decodificacion y prompts <32K |
| Parametros totales | 4B (pesos de Qwen/Qwen3-4B, sin modificar) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 128K tokens (via YaRN, factor 4.0 sobre 32K originales) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (formato nativo de transformers/vLLM, pesos de Qwen3-4B) |

## Arquitectura y entrenamiento

El modelo no se entrena: hereda integramente los pesos de Qwen/Qwen3-4B y anade una capa de software. QSA es una atencion block-sparse aplicada al prefill de prompts largos, con top-64 bloques seleccionados y las ultimas 512 tokens del prompt mantenidas en atencion densa para preservar la informacion de la pregunta. La extension de contexto a 128K se obtiene con YaRN (factor 4.0, rope_theta 1e6, max_position_embeddings 131072) configurado via hf_overrides en vLLM.

El entrenamiento reportado no existe para este modelo, pero el autor publica resultados de un bucle GRPO propio sobre Qwen3-0.6B-Base con GSM8K y 200 pasos: 68,8 frente a 67,9 de TRL GRPOTrainer, usando 0,39 frente a 1,18 H100-horas, con una sola semilla. Tambien se probo QSA sobre gpt-oss-20b con top-128 solo en capas de atencion completa: 1,28x a 64K con -3 puntos en RULER, y casi sin ganancia a 32K porque la mitad de sus capas ya usan sliding-window attention.

## Capacidades

- Generacion de texto y razonamiento heredados de Qwen3-4B.
- Prefill acelerado de prompts largos (32K-128K) mediante atencion block-sparse QSA.
- Procesamiento de contexto largo con YaRN a 128K tokens.
- Compatible con el ecosistema transformers (ruta de carga `phase4_llm.release.loader`) y con vLLM 0.34 mediante parche.
- Capacidades de codigo, matematicas y multilingues: no documentadas en la informacion disponible para este release (dependen del modelo base Qwen3-4B).
- Tool calling y agentes: no documentado en la informacion disponible.
- Modo thinking: no documentado en la informacion disponible.

## Casos de uso

- Analisis de documentos extensos en una sola pasada: con 128K de contexto via YaRN y QSA activo en prefill, el modelo puede ingerir informes, contratos o expedientes completos de decenas de miles de tokens reduciendo el tiempo de prefill hasta 1,95x a 64K frente a vLLM denso.
- Procesamiento de codigo de repositorios grandes: prompts con varios ficheros y contexto de proyecto por encima de 32K se benefician del prefill disperso, manteniendo densa la cola de pregunta para no degradar la respuesta.
- Revision de literatura cientifica o patentes: consultas que requieren localizar y cruzar multiples valores o claves dentro de un documento largo, con la advertencia de que las tareas multi-value pierden mas precision (-11 puntos a 65K).
- Evaluacion de metodos de atencion dispersa en investigacion: el release incluye scripts reproducibles (`scripts/runpod_g1c.sh` para velocidad, `scripts/runpod_g2b.sh` para precision) que permiten replicar los experimentos en una H100 en 15 y 45 minutos respectivamente.
- Servicio de inferencia con vLLM en produccion para cargas de batch 1 con prompts largos: el parche `qsa_vllm.install(topk=64, min_len=32768)` se integra en el motor vLLM existente sin cambiar pesos ni tokenizer.
- Investigacion sobre entrenamiento RL eficiente: el bucle GRPO de qweave sirve como referencia para recetas de RL con menor coste en GPU-horas (0,39 frente a 1,18 H100-horas en el caso GSM8K reportado).
- Estudio de resultados negativos en compresion de modelos: el repositorio documenta que la compresion con tensor networks a -20 % de parametros pierde 8,7 puntos de MMLU, util como referencia para descartar enfoques.

## Benchmarks y rendimiento

Rendimiento de prefill en vLLM 0.34, 1x H100, batch 1, QSA top-64 con cola densa de 512 tokens:

| Longitud de prompt | vLLM denso | vLLM + QSA | Aceleracion |
|---|---|---|---|
| 32K tokens | 0,94 s | 0,74 s | 1,27x |
| 64K tokens | 2,90 s | 1,49 s | 1,95x |

Precision en tareas estilo RULER (single needle, multi-key, multi-value, variable tracking; 25 prompts por tarea), diferencia QSA menos denso:

| Longitud de prompt | Cambio medio | Peor tarea |
|---|---|---|
| 33K tokens | +0,4 puntos (equivalente a denso) | multi-value -5 |
| 65K tokens | -3,0 puntos | multi-value -11 (listar los 4 valores de una clave) |

Otros datos reportados: la primera version de QSA sin cola densa de pregunta era 2,0x mas rapida pero perdia 11-15 puntos en estas tareas aunque la perplejidad en WikiText solo subia un 0,69 %; a 128K esa version era 3,3x mas rapida con -16 puntos, sin remedicion tras el arreglo. La version v0.1 en transformers sin cola de pregunta lograba 1,48x en prefill de 64K frente a SDPA de transformers con +0,69 % de perplejidad de ventana. Sobre gpt-oss-20b, QSA top-128 en capas de atencion completa: 1,28x a 64K con -3 puntos en RULER. El margen de error por tarea es de aproximadamente ±5 puntos con 25 prompts; LongBench v2 no resulto informativo para un modelo de 4B (cerca de azar en ambos casos).

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; al tratarse de Qwen3-4B en precision nativa, el requisito depende de la cuantizacion elegida (no documentada en este release).
- GPU recomendadas: los experimentos se ejecutan en 1x H100; el kernel utilizado es FlashAttention-4 block-sparse de vLLM 0.34, por lo que se recomienda hardware Hopper para reproducir los numeros.
- Compatibilidad con GPU de consumo: no documentada en la informacion disponible.
- Opciones de despliegue: vLLM 0.34.0 con el parche `git+https://github.com/tonythetiger168/qweave@claude/qsa-vllm` (variable `VLLM_ENABLE_V1_MULTIPROCESSING=0` para que el parche se aplique en proceso); ruta alternativa en transformers via `phase4_llm.release.loader`.
- Latencia y throughput: prefill de 32K en 0,74 s y de 64K en 1,49 s con QSA en H100, batch 1; sin datos de throughput de decodificacion.
- Restricciones de ejecucion: QSA solo actua sobre el prefill fresco de una unica peticion de al menos `min_len` tokens; batches, chunked prefill y decodificacion usan el kernel denso normal de vLLM. `enable_prefix_caching=False` en el ejemplo de uso.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DiracLM-4B-preview | 4B | 128K (YaRN) | Qwen3-4B + QSA block-sparse en prefill | Apache-2.0 | Hugging Face, 0 descargas, 0 likes en el momento de la consulta |
| Qwen/Qwen3-4B | 4B | 32K nativo (ampliable con YaRN) | Transformer denso | Apache-2.0 | Hugging Face, modelo base ampliamente usado |
| openai/gpt-oss-20b | 20B (MoE, activos no disponibles) | no disponible | Mezcla de atencion completa y sliding-window | no disponible | Hugging Face; QSA top-128 reportado con 1,28x a 64K y -3 puntos RULER |
| Qwen3-0.6B-Base | 0,6B | no disponible | Transformer denso | Apache-2.0 | Usado como banco de pruebas del bucle GRPO de qweave (GSM8K 68,8 frente a 67,9 de TRL) |

## Limitaciones y advertencias

- No es un modelo nuevo: los pesos son identicos a Qwen3-4B, por lo que hereda todos sus sesgos, riesgos de alucinacion y limitaciones linguisticas.
- La aceleracion solo aplica a prefill de una unica peticion con al menos 32K tokens; en batches, chunked prefill y decodificacion no hay ganancia.
- Perdida de precision documentada: -3,0 puntos medios en RULER a 65K, con -11 puntos en tareas multi-value; a 128K no se ha remedido con el arreglo y el autor no reclama resultados.
- La perplejidad no es una metrica fiable para validar atencion dispersa: la primera version subia solo 0,69 % de perplejidad pero perdia 11-15 puntos en tareas de recuperacion.
- Los benchmarks RULER usan 25 prompts por tarea, con ±5 puntos de margen; LongBench v2 no discrimina en modelos de 4B.
- El parche de vLLM requiere fijar la version 0.34.0, desactivar el multiprocesado V1 y desactivar el prefix caching; es codigo de una rama de desarrollo (`claude/qsa-vllm`), no una integracion upstream.
- Licencia Apache-2.0 permite uso comercial, pero el modelo base Qwen3-4B tiene su propia licencia y condiciones que deben respetarse.
- El termino "quantum-inspired" no implica hardware cuantico ni ventaja cuantica; el autor lo declara explicitamente.
- El release se marca como preview (v0.1-preview) y no tiene descargas ni likes en el momento de la consulta, lo que indica ausencia de validacion por la comunidad.
- El resultado del bucle GRPO es de una sola semilla y el propio autor lo califica de ingenieria ordinaria, no de metodo cuantico.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/chienhsinlin/DiracLM-4B-preview
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B
- Repositorio qweave, PR 25 (scripts de reproduccion): https://github.com/tonythetiger168/qweave/pull/25
- Repositorio qweave, PR 26 (resultados sobre gpt-oss-20b): https://github.com/tonythetiger168/qweave/pull/26
- Rama del parche vLLM: https://github.com/tonythetiger168/qweave@claude/qsa-vllm
- gpt-oss-20b: https://huggingface.co/openai/gpt-oss-20b
