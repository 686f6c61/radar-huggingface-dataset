# lewismac/Qwen4-35B-A3B-Uncensored-W4A16-FP8PLE

## Resumen

Qwen4-35B-A3B-Uncensored-W4A16-FP8PLE es una cuantizacion comunitaria del modelo multimodal Qwen4-35B-A3B de Alibaba Qwen, publicada por el usuario lewismac. Combina tres fuentes: los pesos base originales bajo licencia Apache-2.0, una ablacion direccional aplicada por OpenUncensored para eliminar los mecanismos de rechazo, y la tabla n-gram (PLE) extraida byte a byte del checkpoint oficial FP8. El resultado es un modelo de arquitectura MoE con capacidades de imagen-a-texto que acepta entradas visuales y texto, pensado para despliegue en produccion con vLLM.

La relevancia de esta ficha radica en su naturaleza hibrida: no es un modelo nuevo, sino una receta de cuantizacion mixta que mantiene los expertos enrutados en INT4 (grupo 32, simetrico) mientras preserva en BF16 la cabeza MTP, los expertos compartidos, la atencion, los routers, las hyper-connections, los embeddings y el lm_head, y deja la tabla n-gram en FP8 E4M3. Esa mezcla busca minimizar la perdida de calidad frente al BF16 original manteniendo un tamano manejable (45,7 GB en 34 shards).

El checkpoint declara 56.823.261.843 parametros totales en safetensors (aproximadamente 56,8 mil millones), aunque el nombre comercial "35B-A3B" sugiere 35 mil millones totales y 3 mil millones activos; la discrepancia no se aclara en la informacion disponible. Requiere una build especifica de vLLM (`vllm/vllm-openai:qwen4`, PR #71659) porque la arquitectura no esta en ninguna release etiquetada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (qwen4_moe) con atencion lineal hibrida, hyper-connections y cabeza MTP |
| Parametros totales | 56.823.261.843 (segun safetensors); el nombre indica 35B, discrepancia no aclarada |
| Parametros activos | no disponible (el nombre "A3B" sugiere 3B, sin confirmacion en la informacion) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Expertos enrutados INT4 group 32 simetrico (compressed-tensors pack-quantized); tabla n-gram FP8 E4M3; resto en BF16 |
| Idiomas soportados | en |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (34 shards, 95.849 tensores, 45,7 GB / 42,6 GiB) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B emplea una arquitectura MoE con atencion lineal hibrida (combinacion de capas de atencion lineal y atencion completa), hyper-connections y una cabeza MTP (multi-token prediction) para decodificacion especulativa. Esta ficha no modifica la arquitectura: aplica sobre ella una cuantizacion mixta. Los expertos enrutados se cuantizan a INT4 con grupo 32 simetrico usando el observador MSE de compressed-tensors; la tabla n-gram (PLE) se conserva en FP8 E4M3, copiada byte a byte del checkpoint oficial Qwen/Qwen4-35B-A3B-FP8; y el resto de componentes (cabeza MTP, expertos compartidos, atencion, routers, hyper-connections, embeddings, lm_head) permanecen en BF16.

El proceso de "uncensoring" proviene de OpenUncensored/Qwen4-35B-A3B-Uncensored, que aplica una ablacion direccional desde `edit.safetensors` para suprimir la direccion de rechazo en el espacio de activaciones. No hay informacion sobre el dataset de entrenamiento original, el numero de tokens, ni si hubo RLHF o DPO. La model card solo documenta el cambio de la cabeza MTP: se sustituyo por la de la revision `e45bb9529f2e6c3f4c2c91926a3e1619f296d` ("Update MTP weights (1207)", 7 de diciembre de 2026), manteniendo los pesos objetivo sin cambios.

## Capacidades

- Generacion de texto y razonamiento multimodal: el pipeline declarado es image-text-to-text, por lo que acepta imagenes y texto como entrada.
- Razonamiento multi-paso y cadenas de pensamiento (la arquitectura Qwen4 incluye cabeza MTP para decodificacion especulativa).
- Generacion de codigo y matematicas (capacidades heredadas del modelo base, no verificadas en esta cuantizacion).
- Soporte de tool calling / function calling: no confirmado explicitamente en la informacion.
- Soporte de agentes: no confirmado explicitamente.
- Capacidades multilingues: limitadas a ingles segun el campo `language`.
- Modo "uncensored": la ablacion direccional reduce los rechazos, lo que cambia el comportamiento en prompts sensibles.
- Compatible con endpoints (tag `endpoints_compatible`).

## Casos de uso

- Despliegue multimodal en produccion con vLLM: el checkpoint esta disenado para `vllm/vllm-openai:qwen4` y TP4, lo que permite servir imagen-a-texto con throughput medido de 317 tokens/s en decode C=1 y 2.134 tokens/s en C=16 sobre 4x RTX 3090.
- Investigacion sobre cuantizacion mixta: util para estudiar el impacto de INT4 en expertos frente a FP8 en la tabla PLE, con metricas de KL de primer token (7,16e-02) y top-1 (19/24) frente al BF16.
- Generacion de descripciones de imagenes a gran escala: el pipeline image-text-to-text permite procesar lotes de imagenes en pipelines de anotacion o accesibilidad.
- Analisis de documentos con componentes visuales: al aceptar imagenes y texto, puede extraer informacion de capturas, diagramas o formularios en flujos de automatizacion.
- Estudio de alineacion y seguridad: la ablacion direccional permite comparar comportamientos con y sin mecanismos de rechazo en entornos controlados de investigacion.
- Prototipado de asistentes conversacionales sin filtros: para casos donde se necesita explorar respuestas sin sesgo de rechazo, siempre con supervision humana y en entornos de laboratorio.
- Evaluacion comparativa de checkpoints cuantizados: la tabla de la model card ofrece datos de decode y prefill para comparar W4A16 frente a W8A16 en el mismo hardware.

## Benchmarks y rendimiento

La model card proporciona metricas de fidelidad frente al BF16 y throughput medido en 4x RTX 3090 (VLLM, TP4, PCIe4+Peer-to-Peer, tarjetas limitadas a 250 W, MTP con 2 drafts, prompts de prosa):

| Modelo | Expertos enrutados | KL primer token vs BF16 | Top-1 vs BF16 | Decode C=1 | Decode C=4 | Decode C=8 | Decode C=16 | Prefill @10K |
|---|---|---:|---:|---:|---:|---:|---:|---:|
| W8A16G32-FP8PLE | int8, group 32 | 2,29e-02 | 23/24 | 334 | 833 | 1.159 | 1.773 | 11.660 |
| W8A16-FP8PLE | int8, per-channel | 2,00e-02 | 24/24 | 320 | 738 | 1.183 | 1.789 | 11.627 |
| **W4A16-FP8PLE (este)** | int4, group 32 | 7,16e-02 | 19/24 | 317 | 892 | 1.318 | 2.134 | 12.227 |

No se han publicado resultados de benchmarks academicos (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el repo ocupa 45,7 GB (42,6 GiB) en 34 shards; se necesita al menos esa cantidad mas overhead de KV cache y activaciones. En la practica, la model card lo ejecuta en 4x RTX 3090 (24 GB cada una, 96 GB totales) con TP4.
- GPU recomendadas: 4x RTX 3090 (configuracion validada), o alternativas con VRAM agregada equivalente como 2x A100 80GB, 2x H100 80GB o 4x L40S.
- Cabe en consumer GPU: si, en 4x RTX 3090 con tensor parallelism; no cabe en una sola GPU consumer de 24 GB.
- Opciones de despliegue: exclusivamente vLLM con la build `vllm/vllm-openai:qwen4` (PR #71659). No hay soporte en llama.cpp, Ollama ni TGI segun la informacion disponible.
- Latencia y throughput: decode de 317 tokens/s (C=1), 892 (C=4), 1.318 (C=8) y 2.134 (C=16); prefill de 12.227 tokens/s a 10K de contexto, medido en 4x RTX 3090 a 250 W con MTP de 2 drafts.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Calidad vs BF16 | Licencia | Formato |
|---|---|---|---|---|---|
| W4A16-FP8PLE (este) | 56,8B (safetensors) | no disponible | KL 7,16e-02; top-1 19/24 | apache-2.0 | safetensors INT4/BF16/FP8 |
| W8A16G32-FP8PLE | no disponible | no disponible | KL 2,29e-02; top-1 23/24 | apache-2.0 | safetensors INT8/BF16/FP8 |
| W8A16-FP8PLE | no disponible | no disponible | KL 2,00e-02; top-1 24/24 | apache-2.0 | safetensors INT8/BF16/FP8 |
| Qwen/Qwen4-35B-A3B (base) | 35B (nominal) | no disponible | referencia BF16 | apache-2.0 | safetensors BF16 |

Las tres variantes comparten el mismo modelo base y la misma tabla PLE en FP8; la diferencia esta en la cuantizacion de los expertos enrutados. La W4A16 ofrece mayor throughput en C=8 y C=16 a costa de peor fidelidad (top-1 19/24 frente a 24/24 en W8A16 per-channel).

## Limitaciones y advertencias

- La ablacion direccional elimina los rechazos de forma no selectiva, lo que puede degradar la coherencia en dominios sensibles y aumentar la probabilidad de contenido danino; no es apta para produccion orientada al publico sin filtros externos.
- Riesgo de alucinacion inherente al modelo base, agravado por la cuantizacion INT4 en los expertos (KL de primer token de 7,16e-02, el mas alto de las tres variantes).
- Idiomas: solo ingles declarado; el rendimiento en castellano no esta verificado.
- Longitud de contexto no documentada; no se puede garantizar el comportamiento en ventanas largas.
- Requiere una build no etiquetada de vLLM (PR #71659); no hay soporte en llama.cpp, Ollama ni TGI, lo que limita las opciones de despliegue.
- La discrepancia entre el nombre "35B-A3B" y los 56,8B parametros en safetensors no se aclara; verificar antes de dimensionar hardware.
- Licencia Apache-2.0 permite uso comercial, pero la naturaleza "uncensored" puede incumplir politicas de plataformas o legislacion local; la responsabilidad recae en el desplegador.
- Solo 199 descargas y 2 likes en el momento de la consulta: ecosistema de validacion muy limitado.

## Enlaces

- Hugging Face: https://huggingface.co/lewismac/Qwen4-35B-A3B-Uncensored-W4A16-FP8PLE
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Checkpoint FP8 oficial (fuente de la tabla n-gram): https://huggingface.co/Qwen/Qwen4-35B-A3B-FP8
- Variante uncensored (ablacion direccional): https://huggingface.co/OpenUncensored/Qwen4-35B-A3B-Uncensored
- Variante W8A16G32: https://huggingface.co/lewismac/Qwen4-35B-A3B-Uncensored-W8A16G32-FP8PLE
- Variante W8A16: https://huggingface.co/lewismac/Qwen4-35B-A3B-Uncensored-W8A16-FP8PLE
- Licencia: https://huggingface.co/Qwen/Qwen4-35B-A3B/blob/main/LICENSE
- vLLM PR #71659: no disponible (referenciado en la model card sin URL directa)
