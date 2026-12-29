# kataguru/Hy4.1-Flash-QuantWise-v4.1-GGUF

## Resumen
Hy4.1-Flash-QuantWise-v4.1-GGUF es una cuantizacion GGUF del modelo base tencent/Hy4.1-flash, publicado por el usuario kataguru en Hugging Face el 28 de diciembre de 2026. El modelo original emplea una arquitectura LatentMoE combinada con un bloque Engram y un draft especulativo MTP, con 218.938.353.741 parametros de pesos completos (aproximadamente 155,5B en capas LatentMoE y 63,5B en Engram, con unos 11,3B activos segun la model card) y una ventana de contexto de 1M tokens.

La relevancia de esta publicacion radica en su metodo de cuantizacion: aplica una rotacion Hadamard Paley-Sylvester exacta (H_1536 = H_12 Paley(q=11) x H_128 Sylvester) de doble lado sobre el 100% de los 41 x 512 expertos latentes enrutados, explotando identidades arquitectonicas del modelo original para reducir el tamano en disco hasta 71,05-105,08 GiB frente a los 126-157 GiB de los GGUF estandar, sin poda (0% pruning) y sin coste adicional en tiempo de ejecucion.

Se distribuye en tres niveles de calidad (Good, Medium y Small), todos ellos orientados a despliegue con llama.cpp y LM Studio, incluyendo soporte para ejecucion hibrida GPU+RAM que permite cargar los expertos MoE enrutados y la tabla Engram en memoria del sistema.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LatentMoE + Engram + MTP (draft especulativo); transformer con 41 capas LatentMoE x 512 expertos |
| Parametros totales | 218.938.353.741 (~218,9B: ~155,5B LatentMoE + 63,5B Engram) |
| Parametros activos | ~11,3B |
| Longitud de contexto | 1M tokens (soporte completo segun model card) |
| Tipos de cuantizacion | GGUF con rotacion Paley H_1536: IQ4_NL, IQ3_S, IQ2_S, IQ1_M, MXFP4 (tres recetas: Good, Medium, Small) |
| Idiomas soportados | No disponibles (la model card menciona pruebas especificas en finlandes e ingles) |
| Licencia | tencent-hy-license (categoria "other" en Hugging Face) |
| Formato de pesos | GGUF (shards de menos de 40 GiB: 3 shards para Good, 3 para Medium, 2 para Small) |

## Arquitectura y entrenamiento
El modelo base tencent/Hy4.1-flash es un transformer de tipo LatentMoE con 41 capas de expertos latentes, cada una con 512 expertos enrutados, complementado con un bloque Engram de 63,5B parametros y un draft especulativo MTP (Multi-Token Prediction). La model card describe identidades arquitectonicas exactas: no existe normalizacion entre ffn_routed_down (3072 a 1536) y ffn_gate_exps/ffn_up_exps (1536 x 1536), ni entre ffn_down_exps (1536 x 1536) y ffn_routed_up (1536 a 3072). Esta propiedad permite aplicar una rotacion ortogonal bilateral sin alterar la funcion matematica del modelo.

La cuantizacion QuantWise v4.1 aplica una rotacion Hadamard H_1536 = H_12 Paley(q=11) x H_128 Sylvester con error de ortogonalidad maximo |Q^T Q - I| de 2,66 x 10^-15, calibrada con una imatrix de 80 fragmentos rotados y una asignacion asimetrica de precision DOWN > UP (los tensores down en mayor precision que los gate/up). Segun la model card, no se requiere parchear llama.cpp ni se introduce sobrecoste en tiempo de ejecucion. No se proporcionan datos sobre el dataset de entrenamiento original, numero de tokens, RLHF/DPO u otros detalles del proceso de entrenamiento del modelo base.

## Capacidades
- Generacion de texto y razonamiento conversacional multi-turno.
- Generacion de codigo verificado en pruebas (la model card reporta una funcion fib(n) iterativa correcta con validacion de errores en los tres niveles).
- Razonamiento prolongado mediante plantilla oficial con etiquetas think (modo de pensamiento).
- Redaccion tecnica multilingue (se verifican textos tecnicos en finlandes sobre rotacion Hadamard).
- Decodificacion especulativa integrada mediante el bloque MTP incluido en los GGUF (1380 tensores totales).
- Respuestas factuales sin censura en pruebas de historia contemporanea (comprobacion en Medium y Small).
- Modulo de vision (vit.*) presente en el modelo original pero no soportado todavia por el convertidor hy_v4_flash.py de llama.cpp; se omite en esta publicacion.

## Casos de uso
- Despliegue local en estaciones de trabajo con GPU de 16 GB y 96-128 GB de RAM: cargando solo capas densas, expertos compartidos, proyecciones latentes y KV cache en GPU (12-16 GB) y los expertos MoE enrutados y la tabla Engram en RAM del sistema, se logran 10-17 tok/s con llama.cpp o LM Studio.
- Asistencia tecnica multilingue y documentacion: la ventana de 1M tokens y los parametros activos de 11,3B permiten procesar manuales extensos y generar resumenes o explicaciones tecnicas coherentes en varios idiomas.
- Generacion de codigo asistida con validacion en pipelines: el bloque MTP habilita decodificacion especulativa y los modelos GGUF se integran en scripts de llama-server o entornos LM Studio para tareas de autocompletado y generacion de funciones.
- Prototipado de agentes con ventanas largas: la ventana de 1M tokens permite mantener estado de conversacion extenso sin truncar historial, util para agentes multi-paso en local.
- Investigacion sobre cuantizacion y rotaciones ortogonales: los pesos rotados Paley H_1536 y la receta asimetrica DOWN>UP son publicados junto con paper en Zenodo, lo que sirve como referencia reproducible para experimentos de cuantizacion.
- Evaluacion de modelos abiertos sensibles a censura: la model card verifica respuestas neutrales ante temas historicos, lo que resulta util para laboratorios que necesitan evaluar el comportamiento del modelo base con menos intervenciones de seguridad.
- Ejecucion en Mac Studio de 96-128 GB de memoria unificada: el nivel Small (71,05 GiB) es ejecutable integramente en memoria unificada de Apple Silicon con velocidades estimadas de 14-17 tok/s.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible (la model card no incluye MMLU, HumanEval, GSM8K ni evaluaciones cuantitativas estandar).

## Requisitos de hardware
- VRAM estimada para inferencia (100% GPU): Good ~120 GB VRAM; Medium ~100 GB VRAM; Small ~80-96 GB VRAM.
- GPU recomendadas para 100% GPU: Good con 2x RTX PRO 6000; Medium con GPU de 100 GB; Small con 1x H100, 1x RTX PRO 6000 o 3x RTX 5090.
- Configuracion hibrida GPU+RAM (recomendada): 12-16 GB de VRAM en GPU (RTX 5070 Ti, RTX 5060 Ti, etc.) mas 64-128 GB de RAM del sistema; los expertos MoE y la tabla Engram se descargan a CPU con las opciones -ot "\.ffn_.*_exps\.=CPU" y -ot "per_layer_token_embd\.weight=CPU".
- Apple Silicon: Mac Studio con 128-192 GB de memoria unificada para Good y Medium; Mac Studio o MacBook Pro con 96 GB para Small.
- Opciones de despliegue: llama.cpp (binario llama-b13709 probado), LM Studio (detecta shards automaticamente), llama-server; no se mencionan vLLM ni TGI en la informacion disponible.
- Rendimiento medido en hardware de escritorio (1x RTX 5070 Ti 16 GB + 2x RTX 5060 Ti 16 GB, 122 GiB DDR5, llama-b13709, -ngl 99, -t 16): Good 10,0-10,8 tok/s; Medium 10,2-14,3 tok/s; Small 14,4-17,3 tok/s en modo hibrido CPU+GPU.

## Comparativa con modelos similares

| Aspecto | Hy4.1-Flash QuantWise v4.1 | GGUF estandar de Hy4.1-flash | Modelos densos de ~70B (no disponible en detalle) |
|---|---|---|---|
| Parametros totales | ~218,9B (155,5B LatentMoE + 63,5B Engram), ~11,3B activos | ~218,9B mismo conjunto | ~70B (no disponible) |
| Contexto | 1M tokens | 1M tokens | 128K-1M (no disponible) |
| Tamano en disco | 71,05-105,08 GiB | 126-157 GiB | 30-50 GiB cuantizado |
| Metodo | Rotacion Hadamard Paley H_1536 exacta, 0% poda | Sin rotacion, sobreasignacion | Cuantizacion estandar |
| Licencia | tencent-hy-license (other) | tencent-hy-license | Variables (no disponible) |
| Disponibilidad | Hugging Face kataguru, 28/12/2026 | Hugging Face, tencent/Hy4.1-flash | No disponible |

No se dispone de resultados numericos de comparacion con otros modelos en la informacion suministrada.

## Limitaciones y advertencias
- El modulo de vision (vit.*) no esta soportado en esta conversion y se omite hasta que llama.cpp incluya soporte mmproj para Hy4.1.
- La licencia tencent-hy-license es de tipo "other"; es necesario consultar sus terminos para uso comercial, ya que no se especifican condiciones concretas en la ficha.
- El modelo base es de origen oficial (tencent/Hy4.1-flash); la cuantizacion se presenta como "Official-Origin Only" con 0% de poda, pero no se dispone de verificacion independiente externa.
- El rendimiento en modo hibrido depende de la velocidad de la memoria RAM del sistema y del ancho de banda de la conexion CPU-GPU; las cifras de tok/s se obtuvieron en un hardware especifico y pueden variar.
- Requiere usar la plantilla de chat oficial con etiquetas think y temperaturas de 0,6-0,9; el uso sin plantilla puede producir degradacion en las respuestas.
- El repo ocupa 283,7 GB en total (tres niveles de calidad), por lo que la descarga debe planificarse por shards.
- No se publican benchmarks estandar, por lo que no hay datos reproducibles de calidad frente a alternativas.
- Riesgo de alucinacion: como cualquier modelo de lenguaje sin verificacion factual en la model card, no se proporcionan metricas especificas sobre este comportamiento.

## Enlaces
- Repositorio Hugging Face: https://huggingface.co/kataguru/Hy4.1-Flash-QuantWise-v4.1-GGUF
- Modelo base: https://huggingface.co/tencent/Hy4.1-flash
- Paper en Zenodo (DOI 10.5281/zenodo.25700661): https://zenodo.org/record/25700661
