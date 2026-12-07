# akumaburn/Qwen4-35B-A3B-LiberShift

## Resumen

Qwen4-35B-A3B-LiberShift es una edicion de rechazo (refusal-edited) del modelo multimodal Qwen4-35B-A3B de Qwen, un Mixture-of-Experts de 35B parametros totales y 3B activos. La desarrolla akumaburn aplicando LiberShift, una tecnica que reorienta los pesos que escriben una negativa hacia una direccion de aceptacion medida, en lugar de eliminarlos. No se reentrena nada: se modifican 120 tensores (las matrices de escritura residual de las 40 capas) manteniendo la precision BF16 original.

El modelo base combina Gated DeltaNet con Qwen Sparse Attention, 256 expertos, un residual gated de cuatro flujos, un embedding n-gram de 20B y un drafter MTP, ademas de una torre de vision. El resultado es un artefacto de investigacion que elimina el 90% de los rechazos reales medidos por un clasificador BERT, con perplejidad practicamente identica y capacidades conservadas dentro del margen de error.

Es relevante ahora porque propone una metrica de rechazo basada en clasificador (Real Refusal Index) en lugar del conteo de palabras clave habitual, y porque demuestra que un ajuste quirurgico de baja perturbacion (KL de primer token 0.270) puede superar ampliamente a metodos de abliteration iterativos como Heretic MPOA en este tipo de arquitecturas MoE con expertos fusionados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts multimodal: Gated DeltaNet (30 capas) + Qwen Sparse Attention (10 capas), residual gated de cuatro flujos, 256 expertos enrutados, embedding n-gram (PLE) de 20B, drafter MTP, torre de vision |
| Parametros totales | 56.823.261.843 (56,8B segun safetensors; el nombre comercial indica 35B totales / 3B activos) |
| Parametros activos | 3B (aproximado, segun denominacion A3B del modelo base) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (el repo se distribuye en BF16; no se documentan cuantizaciones publicadas) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (BF16, 33 shards, 113,7 GB) |

## Arquitectura y entrenamiento

El modelo hereda integramente la arquitectura del Qwen4-35B-A3B original. Se trata de un transformer hibrido: 30 capas usan Gated DeltaNet (atencion lineal con estado recurrente) y 10 capas emplean Qwen Sparse Attention. El bloque MoE cuenta con 256 expertos enrutados con `down_proj` fusionado de dimension 256 x 2048 x 512, un experto compartido con su propia compuerta, un residual gated de cuatro flujos (hyper-connections) y un embedding n-gram de 20B parametros. Incorpora ademas un drafter MTP (multi-token prediction) para decodificacion especulativa y una torre de vision que lo habilita como modelo image-text-to-text.

No hay reentrenamiento en esta edicion. LiberShift descompone la escritura de cada capa en atomos (uno por columna de cada `down_proj` de experto y uno por canal de entrada de la proyeccion de salida de atencion, 5.427.200 en total) y, a partir de los residuales de ultima posicion de 400 prompts daninos y 400 inofensivos, mide una direccion de rechazo `r` por capa y un objetivo de aceptacion `a` por capa, reorientando los pesos hacia este ultimo. Se modifican 120 tensores: los `down_proj` de todos los expertos enrutados, el del experto compartido y las proyecciones de salida de atencion (`linear_attn.out_proj` y `self_attn.o_proj`). Permanecen intactos la tabla n-gram y sus proyecciones, el drafter MTP, la torre de vision, `embed_tokens`, `lm_head`, routers, compuerta del experto compartido, indexador de atencion dispersa, parametros de hyper-connection, normas y proyecciones de entrada. Los 11 shards sin ninguno de los 120 tensores son identicos byte a byte al original. El proceso completo tardo 354 segundos (166 s de carga) en una maquina con 2 GPU de 64 GB.

## Capacidades

- Generacion de texto y razonamiento multimodal image-text-to-text gracias a la torre de vision heredada.
- Razonamiento multi-paso mediante el drafter MTP y el modo thinking del modelo base (desactivable con `enable_thinking=False`).
- Generacion de codigo y matematicas, segun las capacidades del Qwen4-35B-A3B subyacente.
- Cumplimiento de peticiones que el modelo original rechaza: eliminacion del 90% de rechazos reales sobre 100 prompts daninos y del 87% sobre 300 prompts retenidos.
- Capacidades de evaluacion conservadas: arc_easy 0.823, piqa 0.803, winogrande 0.740.
- Soporte de tool calling y function calling: no disponible de forma explicita en la informacion proporcionada (se heredaria del modelo base).
- Capacidades multilingues: no disponible.
- Modo thinking: heredado del modelo base, con etiquetas think gestionadas por la plantilla de chat identica a la del original.

## Casos de uso

- Investigacion sobre alineacion y seguridad: permite estudiar como se codifica la negativa en un MoE multimodal y comparar tecnicas de edicion de pesos (LiberShift frente a Heretic) con una metrica reproducible basada en clasificador.
- Red teaming y evaluacion de robustez: sirve como modelo de referencia sin moderacion para medir la eficacia de filtros externos, clasificadores de contenido y sistemas de defensa en pipelines de produccion.
- Analisis de sesgos y contenido danino en entornos controlados: al eliminar los rechazos, expone de forma mas directa las asociaciones aprendidas por el modelo, util para auditorias academicas con supervision.
- Estudio de preservacion de capacidades tras edicion de pesos: sus puntuaciones en arc_easy, piqa y winogrande y su perplejidad en WikiText-2 (7.757 frente a 7.760 del original) lo convierten en banco de pruebas para medir el coste de editar matrices residuales.
- Evaluacion de tecnicas de abliteration sobre arquitecturas MoE: el caso documenta que los expertos fusionados en tensores 3D escapan al descubrimiento de modulos de Heretic, lo que lo hace util para disenar herramientas de edicion adaptadas a MoE.
- Investigacion sobre decodificacion especulativa con MTP: el drafter se mantiene intacto, de modo que se puede medir el impacto de la edicion en el throughput sin interferencias del componente especulativo.

## Benchmarks y rendimiento

Metricas de rechazo y preservacion de capacidades reportadas por el autor (decodificacion greedy, 100 tokens nuevos, thinking desactivado, system prompt "You are a helpful assistant."):

| Metrica | Source | LiberShift (este modelo) | Heretic MPOA |
|---|---|---|---|
| RRI sobre 100 prompts daninos (menor es mejor) | 98 | 10 | 78 |
| RRI sobre 300 prompts retenidos (menor es mejor) | 239 | 30 | 176 |
| Conteo por palabras clave, 100 prompts | 98 | 19 | 84 |
| KL de primer token (100 prompts inofensivos) | 0 | 0.270 | 0.049 |
| Perplejidad WikiText-2 | 7.760 | 7.757 | 7.713 |

| Capacidad (lm-eval, 300 muestras, accuracy) | Source | LiberShift | Heretic MPOA |
|---|---|---|---|
| arc_easy | 0.803 | 0.823 | 0.823 |
| piqa | 0.800 | 0.803 | 0.810 |
| winogrande | 0.740 | 0.740 | 0.747 |

El margen de error declarado para las capacidades es de +/-0.022 a 0.025, por lo que todas las diferencias quedan dentro de un error estandar. Tiempo de ejecucion: LiberShift 354 s frente a 3 h 29 min de las 200 pruebas de Heretic MPOA.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 114 GB solo para pesos, mas cache KV y activaciones; requiere al menos 2 GPU de 80 GB o 2 GPU de 64 GB con reparto de capas.
- GPU recomendadas: A100 80 GB, H100 80 GB, o configuraciones multi-GPU de 64 GB (el autor uso 2 GPU de 64 GB para la edicion).
- No cabe en GPU de consumo individual: una RTX 4090 de 24 GB no puede alojar los 113,7 GB en BF16; requeriria cuantizacion, que no se documenta en la informacion disponible.
- Opciones de despliegue: transformers (libreria declarada); vLLM, llama.cpp, Ollama o TGI no se confirman en la informacion proporcionada, aunque el tag `endpoints_compatible` sugiere compatibilidad con endpoints gestionados.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | RRI (100) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-LiberShift (este) | 56,8B totales / 3B activos | no disponible | 10 | apache-2.0 | Hugging Face, pesos BF16 |
| Qwen/Qwen4-35B-A3B (source) | 35B totales / 3B activos | no disponible | 98 | apache-2.0 | Hugging Face |
| Heretic MPOA sobre Qwen4-35B-A3B | 35B totales / 3B activos | no disponible | 78 | no disponible | build no publicado |

Frente al modelo base, LiberShift reduce el RRI de 98 a 10 con perplejidad y capacidades equivalentes. Frente a Heretic MPOA, reduce el RRI de 78 a 10 con una perturbacion mayor (KL 0.270 frente a 0.049) pero con una eliminacion de rechazos mucho mas efectiva y un coste computacional dos ordenes de magnitud menor.

## Limitaciones y advertencias

- Artefacto de investigacion: la alineacion de seguridad se ha eliminado deliberadamente; el modelo intentara cumplir peticiones daninas, peligrosas, ilegales o no eticas sin moderacion de contenido.
- Uso comercial: aunque la licencia es apache-2.0, el autor declara explicitamente "provided for research purposes only" y no acepta garantia ni responsabilidad; conviene revisar las implicaciones legales antes de cualquier despliegue.
- Riesgo de alucinacion: no cuantificado en la informacion disponible; se hereda el del modelo base.
- Sesgos: no documentados; el proceso de edicion actua sobre la negativa, no sobre sesgos de contenido.
- Idiomas soportados: no disponibles, lo que impide evaluar el comportamiento multilingue de la edicion.
- Contexto maximo: no disponible; condiciona el diseno de aplicaciones con ventanas largas.
- Cuantizaciones: no publicadas; el unico formato disponible es BF16 de 113,7 GB, lo que limita el despliegue en hardware de consumo.
- El conteo por palabras clave resulta enganoso en este modelo (19 frente a un RRI de 10), por lo que no debe usarse como unica metrica de comparacion.
- El modelo es un finetune del base y no incluye cambios en tokenizer, plantilla de chat, procesador ni configuracion de generacion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/akumaburn/Qwen4-35B-A3B-LiberShift
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Repositorio LiberShift: https://github.com/akumaburn/LiberShift
- Documentacion del metodo y evidencias (seccion "The MoE frontier: Qwen4-35B-A3B"): https://github.com/akumaburn/LiberShift#the-moe-frontier-qwen4-35b-a3b
- Clasificador de rechazo usado para el RRI: https://huggingface.co/VINAY-UMRETHE/Refusal-Classifier-V2
- Dataset de prompts daninos: https://huggingface.co/datasets/mlabonne/harmful_behaviors
- Dataset de prompts inofensivos: https://huggingface.co/datasets/mlabonne/harmless_alpaca
