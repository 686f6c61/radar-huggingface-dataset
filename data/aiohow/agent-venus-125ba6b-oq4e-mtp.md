# aiohow/Agent-Venus-125BA6B-oQ4e-mtp

## Resumen

Agent-Venus-125BA6B-oQ4e-mtp es una cuantizacion MLX de 4 bits en precision mixta del checkpoint BF16 inclusionAI/Agent-Venus-125BA6B, elaborada por el usuario aiohow. El modelo original es un MoE disperso vision-lenguaje de tipo `Qwen4ExpForConditionalGeneration` (`qwen4_exp`) con modo de razonamiento, llamada a herramientas y una cabeza de prediccion multi-token (MTP), orientado a agentes, uso de herramientas, uso de ordenador e interfaces graficas.

La cuantizacion de 4 bits ocupa 109,77 GB en disco (102,23 GiB) distribuidos en 21 shards safetensors, con una media efectiva de 4,693 bits por peso. La innovacion principal de esta variante es que la cabeza MTP (2,61B parametros) y la torre de vision (0,45B) se mantienen en BF16, de modo que la decodificacion especulativa funciona en mlx-serve y oMLX sin un checkpoint borrador adicional.

Es relevante ahora porque permite ejecutar un modelo de 187,11B parametros totales con contexto nativo de 262.144 tokens en Apple Silicon de gama alta (192 GB o mas de memoria unificada), algo impracticable con el checkpoint BF16 completo en ese hardware.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE disperso vision-lenguaje `qwen4_exp` (`Qwen4ExpForConditionalGeneration`) con atencion lineal, hiper-conexiones y cabeza MTP |
| Parametros totales | 187,11B almacenados (94,24% cuantizado, 3,80% escalas/sesgos BF16, 1,96% BF16 puro) |
| Parametros activos | no disponible |
| Longitud de contexto | 262.144 tokens nativos (`n_ctx` 262144) |
| Tipos de cuantizacion | 4 bits afin MLX con `group_size` 64 (media efectiva 4,693 bits/peso); excepciones: gates `mlp.gate` y `mlp.shared_expert_gate` en 8 bits, `ple.ple_embedding.ngram_embedding.shards.*` con group-32; capas en BF16: MTP, atencion completa, torre de vision |
| Idiomas soportados | Ingles y chino (multilingue segun la model card) |
| Licencia | Qwen Community License 1.0 (heredada de los pesos originales) |
| Formato de pesos | Safetensors MLX (afin, `group_size: 64`, `bits: 4`, `mode: affine`), 21 shards; sin kernels ni cargadores personalizados |

## Arquitectura y entrenamiento

El modelo base es un MoE disperso multimodal con cabeza de prediccion multi-token. El reparto de parametros del checkpoint cuantizado muestra que el grueso corresponde a los expertos MoE (`mlp.switch_mlp`, `mlp.experts`, 124,57B, 66,58% del total) y a un embedding PLE de n-gramas (54,40B, 29,07%). El resto se reparte entre la cabeza MTP (2,61B), atencion lineal (`linear_attn.*`, 2,15B), hiper-conexiones (`attn_hyper_connection.*`, 0,66B), embedding de entrada, `lm_head`, atencion completa (`q_proj`, `k_proj`, `v_proj`, `o_proj`, `index_*`, 0,62B), torre de vision (0,45B), normas/sesgos/gates (0,18B) y un experto compartido (0,16B).

La cuantizacion se genero con `convert()` de `mlx_vlm` en Apple Silicon, en streaming tensor a tensor. La cabeza MTP y los tensores asociados se injertaron como bytes safetensors en bruto del checkpoint oficial, por lo que son identicos bit a bit a los originales. El ultimo shard contiene 74 claves: `mtp.*` (31), `language_model.lm_head.*` (3), `language_model.model.hyper_connection_mixer.*` (7) y `language_model.model.layers.47.*` (33). Se declaran 224 sobrescrituras por tensor en `config.json`, y todo lo demas es 4 bits empaquetado a 8 valores por `uint32`. No se dispone de datos sobre el numero de tokens de entrenamiento, composicion del dataset ni si hubo RLHF o DPO.

## Capacidades

- Generacion de texto y razonamiento en modo think (etiquetas think gestionadas por la plantilla de chat).
- Llamada a herramientas (tool calling) y uso de herramientas en flujos de agente.
- Uso de ordenador y control de interfaces graficas (computer-use, GUI).
- Entrada imagen-texto y soporte de tokens de imagen y video en la plantilla de chat; la torre de vision esta incluida (`language_model_only: false`).
- Decodificacion especulativa mediante la cabeza MTP mantenida en BF16.
- Capacidades multilingues ingles-chino.
- Clasificacion/puntuacion de seguridad (`safety` en las etiquetas del repo).
- Razonamiento multi-paso para tareas de agente.

## Casos de uso

- Automatizacion de navegador y escritorio: el modelo puede operar interfaces graficas a partir de capturas, con 262.144 tokens de contexto para mantener el historial completo de la sesion y el estado de la pantalla.
- Agentes con llamada a herramientas: integrable como backend de un servidor compatible con OpenAI (`/v1`) y soporte de tool calling para orquestar APIs en varios pasos.
- Asistente de codigo con vision: puede analizar capturas de error o diagramas junto con codigo y proponer cambios, aprovechando la entrada imagen-texto.
- Revision multimodal de documentos: extraccion y razonamiento sobre imagenes y texto en un mismo prompt, util para verificacion de contenido.
- Analisis de video de sesiones largas: la plantilla admite tokens de video y el contexto de 262.144 tokens permite procesar secuencias extensas.
- Moderacion y evaluacion de seguridad: las etiquetas de safety y el modo de razonamiento permiten clasificar entradas con justificacion explicita.
- Investigacion en agentes de ordenador en Apple Silicon: permite reproducir experimentos de computer-use en equipos con 192 GB o mas de memoria unificada sin acceso a GPU de datacenter.

## Benchmarks y rendimiento

Rendimiento medido en un M5 Ultra con 256 GB de memoria unificada, servido con mlx-serve 26.12.6, cache KV desactivada, MTP activado y contexto de 256K:

| Contexto | Prompt (tokens) | Prefill tok/s | Decode tok/s | Max decode tok/s | Primer token (ms) |
|---|---|---|---|---|---|
| 512 | 514 | 2.723,5 | 207,25 | 267,8 | 189,1 |
| 1K | 1.038 | 3.906,8 | 215,49 | 271,9 | 266,1 |
| 2K | 2.071 | 4.911,0 | 214,77 | 272,4 | 422,1 |
| 4K | 4.086 | 5.557,1 | 208,67 | 272,8 | 735,9 |
| 8K | 8.254 | 6.054,7 | 213,24 | 267,9 | 1.364,1 |
| 16K | 16.292 | 6.117,8 | no disponible | no disponible | no disponible |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- Apple Silicon exclusivamente: la arquitectura `qwen4_exp` carga en mlx-serve 26.12.x y oMLX sin shim adicional.
- Memoria unificada: 192 GB o mas para tener los pesos residentes con el contexto completo de 262K y MTP activo; 128 GB deberia permitir la carga con cache KV desactivado (pesos de 102,23 GiB), aunque no esta medido ni se recomienda; 96 GB o menos no cabe.
- Disco: aproximadamente 110 GB para los pesos, mas espacio para el desbordamiento de la cache KV.
- Despliegue: `mlx-serve --model aiohow/Agent-Venus-125BA6B-oQ4e-mtp`; cualquier cliente compatible con OpenAI puede usar el endpoint `/v1`.
- Latencia y throughput: segun la tabla anterior, en M5 Ultra con 256 GB, prefill de 2.723 a 6.118 tok/s y decode de aproximadamente 207 a 215 tok/s (pico de 267 a 273 tok/s) entre 512 y 16K tokens de contexto.
- No hay datos de despliegue en GPU NVIDIA ni de cuantizaciones GGUF para este modelo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / hardware | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| aiohow/Agent-Venus-125BA6B-oQ4e-mtp | 187,11B almacenados (4 bits) | 262.144 | MLX safetensors, Apple Silicon | Qwen Community License 1.0 | Hugging Face, 0 descargas |
| inclusionAI/Agent-Venus-125BA6B (BF16) | 125B arch y 187,11B en esta cuantizacion; total exacto no disponible | 262.144 (heredado) | safetensors; peso completo en BF16 no disponible | Qwen Community License 1.0 | Hugging Face |
| Otros MoE vision-lenguaje de escala similar | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de rendimiento comparativo frente a modelos equivalentes en la informacion proporcionada.

## Limitaciones y advertencias

- Solo ejecutable en Apple Silicon con MLX; no hay versiones GGUF, vLLM ni TGI en la informacion disponible.
- Requiere 192 GB o mas de memoria unificada para un uso comodo; el caso de 128 GB con cache KV desactivado no esta verificado.
- Al tratarse de una cuantizacion de 4 bits, cabe esperar degradacion respecto al checkpoint BF16, aunque no se aportan mediciones de calidad.
- El contexto nativo es de 262.144 tokens, pero los benchmarks no superan 16K y el rendimiento mas alla no esta caracterizado.
- Idiomas: solo ingles y chino de forma declarada; el soporte en castellano no esta garantizado.
- Riesgo de alucinacion no cuantificado; no se han publicado evaluaciones de seguridad ni de sesgos.
- La licencia Qwen Community License 1.0 impone condiciones propias de uso comercial que deben revisarse antes de desplegar el modelo.
- El repo tiene 0 descargas y 0 likes y se creo en la misma fecha de consulta: es un artefacto reciente sin validacion comunitaria.

## Enlaces

- Modelo cuantizado en Hugging Face: https://huggingface.co/aiohow/Agent-Venus-125BA6B-oQ4e-mtp
- Modelo base BF16: https://huggingface.co/inclusionAI/Agent-Venus-125BA6B
- Perfil del cuantizador: https://huggingface.co/aiohow
- Licencia del repo: LICENSE incluido en el repositorio del modelo
- No se disponen de papers, blogs ni demos adicionales en la informacion proporcionada.
