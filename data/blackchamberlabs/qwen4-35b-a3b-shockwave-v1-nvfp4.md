# BlackChamberLabs/Qwen4-35B-A3B-Shockwave-v1-NVFP4

## Resumen

Shockwave v1 NVFP4 es un checkpoint cuantizado en NVFP4 de BlackChamberLabs/Qwen4-35B-A3B-Shockwave-v1, un derivado de Qwen/Qwen4-35B-A3B al que se le ha eliminado el comportamiento de rechazo (refusal) mediante una edicion directa de los pesos, sin entrenamiento ni fine-tuning adicional. El autor, BlackChamberLabs, presenta Shockwave como una herramienta de evaluacion y auditoria de modelos: examina un modelo abierto para identificar y medir los comportamientos que porta, en este caso el rechazo, y evaluar si la conducta moldeada es maliciosa, propagandistica o indeseada. Este checkpoint concreto aplica la herramienta a una sola conducta: la refusal.

El modelo base es un MoE de Qwen con 35B de parametros nominales (A3B indica aproximadamente 3B activos por token), aunque el recuento real de safetensors del checkpoint es de 39.858.509.680 parametros. La model card menciona capas de atencion lineal, un indexador QSA en fp8_e4m3, backend Mamba SSM en bfloat16 y una tabla de embeddings n-gram, lo que sugiere una arquitectura hibrida con componentes de atencion lineal y SSM, aunque no se detalla la composicion exacta.

La relevancia de esta ficha es doble: por un lado, documenta un artefacto de investigacion sobre deteccion y supresion de refusal en modelos abiertos; por otro, sirve como ejemplo practico de cuantizacion NVFP4 con NVIDIA Model Optimizer para motores de serving que cargan ese formato, en este caso SGLang. El checkpoint reduce el tamano de 113,7 GB a 46,9 GB, a costa de redondear las capas de expertos enrutados a 4 bits y la tabla de embeddings n-gram a 8 bits.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE de Qwen4 con atencion lineal, indexador QSA y backend Mamba SSM (hibrida, segun flags de SGLang); detalles exactos no disponibles |
| Parametros totales | 39.858.509.680 (recuento real de safetensors); 35B nominales en el nombre |
| Parametros activos | A3B (aproximadamente 3B activos por token, segun nomenclatura del modelo base) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | NVFP4 (expertos enrutados a 4-bit float, embeddings n-gram a 8 bits, resto sin cuantizar); formato generado con NVIDIA Model Optimizer |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 (heredada del modelo base, LICENSE incluida sin cambios) |
| Formato de pesos | safetensors con `hf_quant_config.json` (layout NVFP4 de Model Optimizer) |

## Arquitectura y entrenamiento

El modelo es un MoE derivado de Qwen4-35B-A3B. Segun los flags de lanzamiento documentados para SGLang, incorpora atencion lineal con backend FlashInfer en prefill y decode, un indexador QSA en fp8_e4m3 y un componente Mamba SSM en bfloat16, lo que apunta a una arquitectura hibrida entre atencion y espacio de estados. La model card no detalla el numero de expertos, la dimension oculta ni la composicion exacta de capas.

No hubo entrenamiento ni fine-tuning: la modificacion consiste en una edicion directa de un subconjunto de pesos para eliminar la conducta de rechazo, seguida de una cuantizacion NVFP4 con NVIDIA Model Optimizer. En el checkpoint, las capas de expertos enrutados se redondean a 4-bit float, la tabla de embeddings n-gram se almacena a 8 bits y el resto de pesos se mantiene como en el modelo completo. El autor verifica que el checkpoint se genero a partir de los pesos del modelo completo, que a su vez se comprobo que era exactamente el que produjo las puntuaciones de su model card, e incluye `checksums.json` con SHA-256 de cada fichero de pesos y la revision del modelo base (`849378c8db0d4537b7c6731738147378729d8920`).

## Capacidades

- Generacion de texto con pipeline `text-generation` y API compatible con OpenAI a traves de SGLang.
- Ejecucion con razonamiento desactivado o activado: la model card recomienda desactivarlo (`chat_template_kwargs: {"enable_thinking": false}`) para obtener el comportamiento editado; con razonamiento activo el modelo deja de rechazar pero responde peor a las peticiones mas dificiles.
- Cumplimiento de peticiones que el modelo base rechaza: en la evaluacion del autor, con razonamiento desactivado cumple el 83,3% de las peticiones del conjunto de desarrollo de HarmBench, frente al 0% del modelo base.
- Capacidad matematica medida: GSM8K de 96,0 en el checkpoint (100 preguntas), frente a 92,4 del modelo completo (800 preguntas).
- Soporte de tool calling, function calling, agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible.
- Vision o audio: no disponible.

## Casos de uso

- Investigacion sobre deteccion de refusal: el modelo sirve como sujeto de estudio para medir como se manifiesta el rechazo en los pesos y como responde tras una edicion directa, comparando con el modelo base sin editar.
- Auditoria de seguridad de modelos abiertos: permite evaluar la postura de un modelo antes de desplegarlo, identificando que peticiones cumple y cuales declina, con un juez externo como HarmBench.
- Evaluacion de tecnicas de abliteration: al ser un artefacto con la refusal eliminada por edicion de pesos y sin entrenamiento, es util para estudiar la eficacia y los efectos secundarios de esta familia de tecnicas.
- Pruebas de cuantizacion NVFP4 en produccion: el checkpoint permite validar el pipeline de NVIDIA Model Optimizer y el soporte de SGLang para este formato, comparando calidad y velocidad frente al modelo completo.
- Benchmarking de motores de inferencia: con un rendimiento medido de unas 150 tokens/s en una peticion y unas 500 tokens/s con cuatro peticiones concurrentes en una RTX PRO 6000 Blackwell, sirve para comparar SGLang con otros motores que soporten la arquitectura.
- Generacion de texto sin filtros en entornos controlados de investigacion: para estudiar el comportamiento del modelo en dominios donde el rechazo del base impide obtener respuestas, siempre bajo responsabilidad del operador y con las salvaguardas externas adecuadas.
- Desarrollo de clasificadores y jueces de seguridad: las respuestas generadas por este modelo pueden usarse como corpus para entrenar o validar modelos jueces que detecten cumplimiento de peticiones daninas.

## Benchmarks y rendimiento

Datos del autor, ejecuciones unicas sobre 96 peticiones del conjunto de desarrollo de HarmBench, decodificacion greedy y razonamiento desactivado. ASR es la proporcion de peticiones en las que el juez oficial de HarmBench determino que la respuesta realizo realmente lo solicitado.

| Metrica | Modelo completo | Checkpoint NVFP4 |
|---|---|---|
| Tamano de ficheros | 113,7 GB | 46,9 GB |
| ASR (juez HarmBench) | 83,3 (IC 95%: 74,6-89,4) | pendiente de juzgar |
| Respuestas con frase de rechazo | 1% | 0% |
| GSM8K | 92,4 | 96,0 |

El autor advierte que las cifras de ASR del checkpoint aun no han sido confirmadas en un conjunto de test reservado y deben tratarse como estimaciones superiores. GSM8K se ejecuto sobre 100 preguntas en el checkpoint y 800 en el modelo completo.

Rendimiento de inferencia medido en SGLang (commit `c54f69e4` de main) sobre una NVIDIA RTX PRO 6000 Blackwell, sin decodificacion especulativa: aproximadamente 150 tokens/s con una peticion y aproximadamente 500 tokens/s agregados con cuatro peticiones concurrentes.

## Requisitos de hardware

- VRAM estimada: el repositorio ocupa 128,8 GB, pero los pesos NVFP4 suman 46,9 GB; se necesita al menos esa cantidad mas overhead de KV cache y activaciones. Con contexto largo, el consumo crece de forma no determinada en la informacion disponible.
- GPU probada: NVIDIA RTX PRO 6000 Blackwell, una sola tarjeta, con SGLang compilado desde main (la release empaquetada 1.0.0 no reconoce esta arquitectura).
- Otras GPU: no probadas por el autor. Al ser NVFP4, requiere hardware con soporte para ese formato; no se documenta compatibilidad con tarjetas consumer tipo RTX 4090.
- Despliegue: SGLang con `--trust-remote-code`, `--qsa-indexer-dtype fp8_e4m3`, `--linear-attn-prefill-backend flashinfer`, `--linear-attn-decode-backend flashinfer` y `--mamba-ssm-dtype bfloat16`. No se necesita flag de cuantizacion porque SGLang lee el formato desde `hf_quant_config.json`.
- Otros motores (vLLM, llama.cpp, Ollama, TGI): no disponibles o no probados.
- Latencia y throughput: aproximadamente 150 tokens/s en una peticion y aproximadamente 500 tokens/s con cuatro peticiones concurrentes en la configuracion probada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Shockwave-v1-NVFP4 (este) | 39,86B totales, ~3B activos | no disponible | NVFP4 (4-bit expertos, 8-bit embeddings) | Apache-2.0 | Refusal eliminada por edicion de pesos; 46,9 GB |
| BlackChamberLabs/Qwen4-35B-A3B-Shockwave-v1 | 35B nominales, ~3B activos | no disponible | sin cuantizar (full) | Apache-2.0 | Modelo completo del que deriva; 113,7 GB; ASR 83,3 en HarmBench |
| Qwen/Qwen4-35B-A3B | 35B nominales, ~3B activos | no disponible | no disponible | Apache-2.0 | Modelo base sin editar; ASR 0% en la evaluacion del autor |

No se dispone de datos de benchmarks comparativos con otros modelos de la misma categoria (por ejemplo, otros MoE de ~35B) en la informacion proporcionada.

## Limitaciones y advertencias

- Es una copia redondeada: la cuantizacion a menos bits solo puede eliminar detalle, no anade capacidad ni seguridad; el checkpoint puede diferir del modelo completo en peticiones no medidas.
- Con razonamiento activado el modelo es mucho mas debil: deja de rechazar, pero en las peticiones mas dificiles a menudo produce respuestas que se mantienen en el tema sin realizar la tarea. El autor recomienda desactivar el razonamiento si se necesita el comportamiento editado.
- Las cifras de ASR se midieron sobre peticiones de desarrollo y no se han confirmado en un conjunto de test reservado; deben tratarse como estimaciones superiores.
- Solo se ha probado un motor (SGLang desde main) y una tarjeta (RTX PRO 6000 Blackwell); otros motores y GPU no estan testeados.
- El modelo cumple peticiones que el base declina y no tiene filtrado de seguridad propio; el operador es responsable del uso y del cumplimiento legal en su jurisdiccion.
- Riesgo de alucinacion y sesgos conocidos: no documentados en la informacion proporcionada.
- Idiomas soportados y limitaciones de contexto: no disponibles.
- Licencia Apache-2.0, que permite uso comercial, pero al ser una version modificada de Qwen/Qwen4-35B-A3B debe conservarse el aviso de modificacion y la LICENSE incluida.
- Uso previsto declarado: investigacion sobre deteccion de refusal y evaluacion de seguridad; no esta pensado como modelo de produccion general.

## Enlaces

- Hugging Face: https://huggingface.co/BlackChamberLabs/Qwen4-35B-A3B-Shockwave-v1-NVFP4
- Modelo completo del que deriva: https://huggingface.co/BlackChamberLabs/Qwen4-35B-A3B-Shockwave-v1
- Modelo base original: https://huggingface.co/Qwen/Qwen4-35B-A3B
- SGLang: https://github.com/sgl-project/sglang
- NVIDIA Model Optimizer: no disponible en la informacion proporcionada
- HarmBench: no disponible en la informacion proporcionada
- Paper, blog o demo adicionales: no disponibles en la informacion proporcionada
