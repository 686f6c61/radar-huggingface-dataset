# latentport/LPCombine-Qwen3.5-9B

## Resumen

LPCombine-Qwen3.5-9B es un artefacto publicado por latentport (Simon P. Villani) que no constituye un modelo de lenguaje completo, sino un adaptador de estado (state-combination) para el modelo base Qwen/Qwen3.5-9B. Su funcion es combinar dos contextos capturados de forma independiente en un unico estado reanudable, anadiendo el contexto derecho a la cache izquierda en ese orden. El repositorio contiene un unico fichero `model.safetensors` con un readout FP32 de 8.392.704 parametros, entrenado sobre 18.432 tokens sinteticos con el modelo base congelado en NF4.

El problema que resuelve es la fusion de sesiones o contextos en inferencia con cache de atencion: permite prefillar dos contextos por separado y unirlos sin reenviar el texto completo al modelo. Con LatentPort 0.4.11 los snapshots almacenan activaciones de embedding de entrada, de modo que el modo cache-only recupera el contexto derecho comparando activaciones contra la tabla de embeddings del modelo activo y lo reproduce. Es relevante para pipelines que gestionan multiples ramas de contexto (agentes, sesiones paralelas) y quieren evitar el coste de un prefill completo.

La relevancia practica es limitada y muy especifica: requiere la libreria latentport (version 0.4.11 o superior), el mismo modelo, pesos, tokenizer, backend y politica de posiciones en ambos estados, y no aporta capacidades generativas propias. Los datos de descargas (64) y likes (0) indican una adopcion muy temprana.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | adaptador de combinacion de estados (state-combination) sobre Qwen/Qwen3.5-9B; readout FP32 |
| Parametros totales | 8.392.704 (readout del artefacto); el modelo base Qwen3.5-9B no se incluye en el repo |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (heredada de Qwen3.5-9B, no especificada en la informacion) |
| Tipos de cuantizacion | compatibilidad declarada con BF16, NF4 y GGUF (Q4_K_M verificado) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 (pesos del modelo base sujetos a sus terminos upstream) |
| Formato de pesos | safetensors (`model.safetensors`) |

## Arquitectura y entrenamiento

El artefacto no es un transformer generativo, sino un modulo de combinacion de estados que opera sobre la cache de atencion del modelo base. El mecanismo `combine()` concatena el contexto derecho a la cache izquierda respetando el orden, y en modo cache-only recupera el contexto derecho mapeando las activaciones de embedding almacenadas contra la tabla de embeddings del checkpoint activo. El readout FP32 se ajusto sobre 18.432 tokens sinteticos con el modelo Qwen3.5-9B congelado en NF4; los pines de perfil y checkpoint quedan registrados en `config.json`, junto con la revision del modelo base (c202236235762e1c871ad0ccb60c8ee5ba337b9a).

La innovacion tecnica es la captura de activaciones de embedding de entrada en los snapshots (a partir de LatentPort 0.4.11), que habilita la decodificacion cache-only sin conservar los tokens del contexto derecho. El modo con tokens retenidos (`model.live(retain_replay=True)`) sigue disponible para replay. No se documentan datos de RLHF, DPO ni composicion de dataset mas alla de los tokens sinteticos del readout.

## Capacidades

- Combinacion de dos contextos capturados independientemente en un unico estado reanudable, con orden izquierda-derecha.
- Decodificacion cache-only en BF16, NF4 y GGUF, con recuperacion exacta del contexto derecho sin metadatos de tokens ni texto.
- Replay con tokens retenidos mediante `model.live(retain_replay=True)`.
- Instalacion del estado combinado en una sesion activa con `session.combine(right)`.
- Operacion por linea de comandos: `latentport combine LEFT RIGHT OUTPUT --method cache` sobre estados guardados.
- Guardado y carga de snapshots verificados en los tres backends.
- No aporta generacion, razonamiento, codigo, vision, tool calling ni capacidades multilingues propias: todas ellas dependen del modelo base Qwen3.5-9B.

## Casos de uso

- Fusion de ramas de contexto en agentes: cuando un agente explora dos lineas de razonamiento en paralelo, cada una se prefillar por separado y se combinan con `combine()` para continuar en una sola sesion sin reenviar ambos textos completos al modelo.
- Sesiones multi-turno con contexto compartido: un contexto comun (por ejemplo, instrucciones de sistema o datos de cliente) capturado una vez se combina con el contexto especifico de cada conversacion, reduciendo el coste de prefill repetido.
- Recuperacion de estado en produccion: guardar snapshots de contexto y reanudarlos posteriormente en otro proceso o nodo, siempre que se use el mismo modelo, tokenizer, backend y politica de posiciones.
- Evaluacion de prompts divididos: repartir un prompt de HumanEval o GSM8K entre dos estados y comparar la salida combinada con el prefill nativo, util para validar la fidelidad del mecanismo antes de desplegarlo.
- Orquestacion de pipelines con LatentPort: integrar `combine` en flujos existentes que ya usan la libreria para gestionar caches de atencion entre etapas.
- Experimentacion con decodificacion cache-only: estudiar el comportamiento del modelo cuando el contexto derecho se recupera solo a partir de activaciones de embedding, sin tokens ni texto asociados.

## Benchmarks y rendimiento

Los resultados publicados en la model card son pruebas de validacion del mecanismo, no benchmarks de capacidad del modelo:

| Prueba | BF16 | NF4 | GGUF |
|---|---|---|---|
| Siguiente token greedy igual a append nativo | 4/4 | 4/4 | 4/4 |
| Guardado y carga de snapshot | superado | superado | superado |
| HumanEval/GSM8K: completions nativas coincidentes | no disponible | 4/4 | 4/4 |
| HumanEval/GSM8K: puntuacion de tarea con `combine()` | no disponible | 1/4 | 1/4 |
| HumanEval/GSM8K: puntuacion de tarea con prefill nativo | no disponible | 1/4 | 1/4 |

No se han publicado resultados de benchmarks de capacidad (MMLU, HumanEval, GSM8K) del modelo base en la informacion disponible.

## Requisitos de hardware

- El artefacto en si ocupa 0.0 GB en el repositorio y contiene un readout de 8,39 M de parametros; el coste real de VRAM lo determina el modelo base Qwen3.5-9B.
- Para Qwen3.5-9B en BF16 se requiere aproximadamente 18 GB de VRAM solo para pesos, mas cache y overhead; en NF4 el requisito baja a la horquilla de 6-8 GB, y en GGUF Q4_K_M a unos 5-6 GB.
- GPU recomendadas: A100 40/80 GB o H100 para BF16 con contextos largos; RTX 4090 (24 GB) para BF16 ajustado o NF4; GPUs consumer de 8-12 GB para NF4 o GGUF Q4_K_M.
- Cabe en GPU consumer: si, con cuantizacion NF4 o GGUF Q4_K_M; el archivo GGUF verificado es el de LM Studio Q4_K_M.
- Despliegue: la libreria latentport (extras `bf16`, `nf4` o `gguf`) es el unico runtime documentado; el backend GGUF usa el runtime nativo de LatentPort y un `model_path` local. No se documenta integracion con vLLM, TGI, llama.cpp u Ollama.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. LPCombine-Qwen3.5-9B no es un modelo generativo comparable a otros LLM, sino un adaptador de estado especifico de la libreria LatentPort y del checkpoint Qwen3.5-9B; no se han identificado en la informacion proporcionada alternativas equivalentes de combinacion de caches.

## Limitaciones y advertencias

- La operacion reproduce el contexto derecho; cada activacion almacenada debe mapear a un token unico en el checkpoint activo.
- Los snapshots antiguos deben recapturarse para obtener la cache de embeddings.
- Cualquier separador deseado debe insertarse antes de la captura.
- Requiere LatentPort 0.4.11 o superior y coincidencia exacta de modelo, pesos, tokenizer, backend y politica de posiciones entre ambos estados.
- En las pruebas de HumanEval/GSM8K con prompts divididos, la puntuacion de tarea fue 1/4 tanto con `combine()` como con prefill nativo, lo que sugiere que la division del prompt degrada el rendimiento con independencia del mecanismo.
- No se documentan sesgos, riesgo de alucinacion ni limitaciones de idioma del artefacto; los sesgos y alucinaciones del modelo base Qwen3.5-9B siguen aplicando.
- La licencia del artefacto es Apache-2.0, pero los pesos del modelo base quedan sujetos a sus terminos upstream, que deben verificarse antes de uso comercial.
- La adopcion es muy baja (64 descargas, 0 likes) y la documentacion de validacion es limitada; conviene tratar el artefacto como experimental.

## Enlaces

- Hugging Face: https://huggingface.co/latentport/LPCombine-Qwen3.5-9B
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Revision del modelo base: https://huggingface.co/Qwen/Qwen3.5-9B/tree/c202236235762e1c871ad0ccb60c8ee5ba337b9a
- Web del autor: https://latentport.com
- Codigo fuente: https://github.com/LatentPort/latentport
- Paquete PyPI: https://pypi.org/project/latentport/
- Perfil del autor: https://au.linkedin.com/in/simon-villani
- GGUF verificado (LM Studio Q4_K_M): https://huggingface.co/lmstudio-community/Qwen3.5-9B-GGUF/blob/1379f25c6b505a3fc737bd7818cb09389cf807c1/Qwen3.5-9B-Q4_K_M.gguf
