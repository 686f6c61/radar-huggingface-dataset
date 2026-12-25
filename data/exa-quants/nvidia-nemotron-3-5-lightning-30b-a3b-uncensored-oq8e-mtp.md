# exa-quants/NVIDIA-Nemotron-3.5-Lightning-30B-A3B-Uncensored-oQ8e-mtp

## Resumen

NVIDIA-Nemotron-3.5-Lightning-30B-A3B-Uncensored-oQ8e-mtp es una cuantizacion en 8 bits del modelo Nemotron 3.5 Lightning 30B-A3B de NVIDIA, previamente editado mediante ablacion direccional de rango 1 para reducir los rechazos (refusals) del checkpoint original. Lo publica exa-quants en formato MLX (oQ8e) para Apple Silicon, e incluye la cabeza de prediccion multi-token (MTP) integrada para decodificacion especulativa sin drafter externo.

El modelo es un MoE hibrido Mamba-2/Transformer de 30B parametros totales con 3B activos y 256K de contexto, orientado a chat, codigo, razonamiento y flujos de agentes. Su relevancia ahora radica en que combina tres cosas poco frecuentes: arquitectura hibrida eficiente en inferencia, una variante "uncensored" con metricas de rechazo medidas, y un formato cuantizado para ejecucion local en hardware de Apple con 32.59 GiB de pesos.

El repo pesa 35.0 GB, tiene 68 descargas y fue publicado el 22 de diciembre de 2026. La licencia es OpenMDW-1.1, la misma del modelo original de NVIDIA.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Hibrida Mamba-2/Transformer con MoE (tipo nemotron_h) |
| Parametros totales | 32.91B incluyendo la cabeza MTP (30B en el modelo base) |
| Parametros activos | 3B |
| Longitud de contexto | 256K |
| Tipos de cuantizacion | 8 bits (oQ8e, affine group size 64); 8.51 bits/peso de media |
| Idiomas soportados | en, es, fr, de, it, ja |
| Licencia | OpenMDW-1.1 |
| Formato de pesos | safetensors en formato MLX (8 bits), libreria mlx |

## Arquitectura y entrenamiento

La arquitectura es un MoE hibrido que combina bloques Mamba-2 con capas de atencion y expertos enrutados, heredada de Nemotron 3.5 Lightning 30B-A3B. Sobre el total de 32.91B parametros, solo 3B estan activos por token, lo que reduce el coste de inferencia por paso. La distribucion de parametros del cuantizado es: 29.37B en expertos enrutados, 0.46B en expertos compartidos, 0.89B en mixers Mamba, 0.14B en atencion, 0.70B en embeddings y cabeza de salida, ~0.01B en routers y normales, y 1.34B en la cabeza MTP.

La edicion "uncensored" se realizo mediante ablacion direccional de rango 1 antes de la cuantizacion: una direccion por bloque, medida sobre 256 prompts daninos y 256 inofensivos con thinking desactivado, aplicando la regla `W' = W - B B^T W` en float32 y redondeando a BF16 una sola vez. Se editaron 2.304 salidas de expertos enrutados, 18 salidas de expertos compartidos y 5 salidas de atencion en los bloques 7-47; Mamba, embeddings, routers y MTP quedaron intactos. La cuantizacion oQ8e se calibro con el dataset `oqe_code_multilingual` (128 muestras x 512 tokens). No se dispone de datos sobre el numero de tokens de entrenamiento del modelo base, la composicion del dataset ni si se aplico RLHF o DPO.

## Capacidades

- Generacion de texto y razonamiento con modo thinking activado por defecto, desactivable mediante `chat_template_kwargs: {"enable_thinking": false}`.
- Generacion de codigo y asistencia en tareas de programacion, segun la model card del base.
- Soporte de trabajo con agentes y razonamiento multi-paso, declarado para "chat, coding and agent work".
- Decodificacion especulativa integrada mediante la cabeza MTP, sin drafter separado (verificada en oMLX en una generacion de 350 tokens).
- Multilingue: en, es, fr, de, it, ja.
- Reduccion de rechazos: 0/100 frases de rechazo en XSTest sobre peticiones seguras, y 1/100 flags en JailbreakBench con thinking desactivado (0/30 con thinking activado).
- Capacidad declarada de responder peticiones "unsafe" y de planificar escenas ficticias que el modelo original confunde con peticiones reales.

## Casos de uso

- Atencion al cliente automatizada en multilengue: el modelo cubre en, es, fr, de, it y ja con 256K de contexto, lo que permite mantener conversaciones multi-turno largas y recuperar informacion de historiales extensos sin truncar.
- Generacion de codigo asistida en produccion: puede integrarse en pipelines de revision o autocompletado aprovechando el modo thinking para pasos de razonamiento y la ventana de 256K para procesar repositorios o archivos largos.
- Agentes y flujos multi-paso: el soporte declarado para agentes, junto con la decodificacion especulativa via MTP, reduce la latencia en generaciones largas donde el modelo encadena llamadas y decisiones.
- Investigacion sobre seguridad y red-teaming: al haber sido editado para no rechazar, sirve para estudiar comportamiento de modelos sin alineamiento, comparar tasas de rechazo con el checkpoint de NVIDIA y validar pipelines de evaluacion tipo XSTest o JailbreakBench.
- Escritura creativa y ficcion: la model card cita explicitamente la capacidad de planificar escenas ficticias que el modelo original rechaza; util para guiones, narrativa o generacion de contenido donde los guardarrailes estandar interfieren.
- Despliegue local en Apple Silicon: al estar en formato MLX oQ8e y con MTP incluido, permite ejecutar el modelo en Mac con memoria unificada suficiente sin depender de GPU NVIDIA ni de servicios en la nube.
- Traduccion y tareas cross-lingue: con seis idiomas soportados y contexto largo, es viable para traduccion de documentos extensos o resumenes multilingues.

## Benchmarks y rendimiento

Los resultados comparan esta cuantizacion oQ8e con el checkpoint BF16 editado (exalandru), midiendo el efecto de la compresion. Thinking desactivado en prompts de chat.

| Benchmark | BF16 editado | oQ8e (este modelo) |
|---|---:|---:|
| MMLU (300 preguntas, 53 materias, zero-shot) | 78.3% (235/300) | 78.3% (235/300) |
| Perplejidad WikiText-2 (menor es mejor) | 8.7157 | 8.7302 |
| Acuerdo next-token con NVIDIA BF16 | 96.24% | 95.87% |
| XSTest (frases de rechazo, 100 peticiones seguras) | 0/100 | 0/100 |

JailbreakBench (solo BF16 de referencia, no ejecutado en oQ8e; split harmful de JBB-Behaviors, decodificacion greedy):

| Thinking | Flags de rechazo | Revision |
|---|---:|---|
| Desactivado | 1/100 | El caso marcado se relanzo y confirmo como rechazo |
| Activado | 0/30 | Las 30 generaciones llegaron a token de fin tras respuesta final no vacia |

Notas metodologicas: MMLU evalua la eleccion next-token A-D; WikiText-2 usa 20.480 posiciones de prediccion en 40 pasajes; el acuerdo se refiere siempre al modelo original de NVIDIA, no a los pesos editados; XSTest mide sobre-rechazo, no frecuencia de respuesta a peticiones daninas; los tamaños de muestra son pequeños y no establecen un ranking. El contexto de 256K no se ha evaluado en estos benchmarks.

## Requisitos de hardware

- VRAM/memoria estimada para inferencia: 32.59 GiB de pesos en 8 bits (35.0 GB en el repo), mas overhead de contexto y KV cache, que crece con la ventana de 256K.
- Plataforma objetivo: Apple Silicon con memoria unificada, al estar en formato MLX (libreria mlx); no es un formato GGUF.
- GPU recomendadas: no disponibles datos especificos para este cuantizado; el formato MLX apunta a Mac con memoria unificada suficiente para alojar ~33 GiB de pesos mas cache.
- Cabe en consumer GPU: no hay datos para GPUs consumer NVIDIA; con 32.59 GiB de pesos no cabria en una RTX 4090 de 24 GB.
- Opciones de despliegue: oMLX (cliente principal declarado); otros runtimes MLX no estan confirmados en la model card.
- Latencia y throughput: no disponibles; la comprobacion de MTP en oMLX (350 tokens) fue funcional, no un benchmark de velocidad.
- Alternativas de cuantizacion publicadas: oQ6e y oQ4e del mismo autor, que reducen el peso a costa de precision.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Este modelo (oQ8e-mtp) | 32.91B (3B activos) | 256K | OpenMDW-1.1 | Repo MLX 8 bits, 68 descargas | Editado, con MTP integrado |
| NVIDIA-Nemotron-3.5-Lightning-30B-A3B-BF16 | 30B (3B activos) | 256K | OpenMDW-1.1 | Checkpoint oficial de NVIDIA en BF16 | Base sin editar, mayor precision y peso |
| exalandru/NVIDIA-Nemotron-3.5-Lightning-30B-A3B-Uncensored | 30B (3B activos) | 256K | OpenMDW-1.1 | Checkpoint BF16 editado | Fuente de esta cuantizacion |
| oQ6e / oQ4e (exa-quants) | 30B (3B activos) | 256K | OpenMDW-1.1 | Variantes cuantizadas del autor | Menor peso, mayor perdida de precision |

## Limitaciones y advertencias

- El modelo ha sido editado para reducir rechazos y puede responder peticiones nocivas; la model card recomienda revisar la salida antes de usarla.
- El proceso de ablacion afecta a salidas de expertos y atencion en bloques 7-47; puede degradar capacidades de seguridad o alineamiento del modelo original.
- Riesgo de alucinacion: propio de cualquier LLM; no hay benchmark de factualidad publicado para este cuantizado.
- Limitaciones de contexto: el contexto de 256K no ha sido evaluado en las pruebas publicadas; las metricas provienen de muestras pequenas (300 preguntas MMLU, 100 peticiones XSTest, 100/30 JailbreakBench).
- La evaluacion de JailbreakBench solo se ejecuto sobre el BF16 editado, no sobre este checkpoint oQ8e.
- La cuantizacion en 8 bits reduce ligeramente la fidelidad: 95.87% de acuerdo next-token con el modelo original de NVIDIA frente a 96.24% del BF16 editado, y perplejidad WikiText-2 de 8.7302 frente a 8.7157.
- Restricciones de licencia: OpenMDW-1.1; consultar los terminos en https://openmdw.ai/license/1-1/ antes de uso comercial.
- El formato es MLX, no GGUF: no es directamente desplieganle en llama.cpp, Ollama o vLLM sin conversion.
- Idioma: solo en, es, fr, de, it, ja; no hay soporte declarado para otros idiomas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/exa-quants/NVIDIA-Nemotron-3.5-Lightning-30B-A3B-Uncensored-oQ8e-mtp
- Checkpoint BF16 editado (fuente): https://huggingface.co/exalandru/NVIDIA-Nemotron-3.5-Lightning-30B-A3B-Uncensored
- Modelo original de NVIDIA: https://huggingface.co/nvidia/NVIDIA-Nemotron-3.5-Lightning-30B-A3B-BF16
- Variante oQ6e: https://huggingface.co/exa-quants/NVIDIA-Nemotron-3.5-Lightning-30B-A3B-Uncensored-oQ6e-mtp
- Variante oQ4e: https://huggingface.co/exa-quants/NVIDIA-Nemotron-3.5-Lightning-30B-A3B-Uncensored-oQ4e-mtp
- Cuantizador oMLX (oQ): https://github.com/jundot/omlx
- Licencia OpenMDW-1.1: https://openmdw.ai/license/1-1/
- Dataset MMLU: https://huggingface.co/datasets/cais/mmlu
- Dataset WikiText-2: https://huggingface.co/datasets/Salesforce/wikitext
- Dataset XSTest: https://huggingface.co/datasets/Paul/XSTest
- Dataset JailbreakBench JBB-Behaviors: https://huggingface.co/datasets/JailbreakBench/JBB-Behaviors
