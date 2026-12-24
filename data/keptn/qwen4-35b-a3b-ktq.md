# keptn/qwen4-35b-a3b-ktq

## Resumen
`keptn/qwen4-35b-a3b-ktq` es un repositorio de contenedores cuantizados en precisión mixta del modelo base `Qwen/Qwen4-35B-A3B`, un modelo de mezcla de expertos (MoE) multimodal. La cuantización, denominada KTQ-v1 (Knapsack Trellis Quant) con formato EXL3-V3 `mad`, la mantiene el usuario `keptn` y está pensada exclusivamente para el runtime Radiance (`2.9.0+`) junto con el plugin externo `radiance-ktq` (`ktq-2.9.0-r0.6.11+`).

El objetivo del repositorio es reducir el tamaño del modelo base de aproximadamente 35 000 millones de parámetros totales a contenedores que puedan ejecutarse en GPUs consumer o de estación de trabajo con 24 o 32 GB de memoria, manteniendo las torres multimodales (visión y vídeo) en BF16 y el decodificador especulativo (cabeza MTP nativa `1207` con `k=6` o el drafter `DBlaze-FT` con `n=7`).

Es relevante ahora porque demuestra una ruta alternativa de cuantificación agresiva para MoE multimodal sobre hardware AMD ROCm/RDNA4, con 15 contenedores auditados y métricas KLD/Top-1 frente al modelo BF16 de referencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE) multimodal (transformador con torres de visión y vídeo) |
| Parametros totales | 35 000 millones (según nombre del modelo base `Qwen4-35B-A3B`) |
| Parametros activos | No disponible (la etiqueta A3B sugiere ~3 000 millones, sin confirmar en la documentación) |
| Longitud de contexto | Hasta 1M de tokens en configuración TP2 y 256k en TP1 de 32 GB (según la model card) |
| Tipos de cuantizacion | KTQ-v1 (Knapsack Trellis Quant, EXL3-V3 `mad`) en precisión mixta; torres multimodales en BF16; PLE en `i8` o cuantizado a 4 bits |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Contenedores `.rad` (formato específico del runtime Radiance; no safetensors ni GGUF) |

Otros detalles: el repositorio ocupa 1585.5 GB en disco e incluye 15 ficheros (8 con `-mtp` y 7 con `-dflash2`). Tamaños on-disk individuales entre 29.92 GiB y 69.32 GiB.

## Arquitectura y entrenamiento
La arquitectura subyacente es `Qwen/Qwen4-35B-A3B`, un modelo MoE multimodal de aproximadamente 35 000 millones de parámetros que incluye torres de visión y vídeo independientes. No se ha publicado en la información disponible el detalle del entrenamiento (tokens, composición del dataset, fases de RLHF/DPO o similar) ni innovaciones técnicas del modelo base más allá de las inferibles por su nombre.

Sobre esta base, la cuantización KTQ-v1 emplea una asignación de precisión mixta por capa mediante un problema de mochila resuelto con programación dinámica (`c1-blend50`), con precisión asimétrica `down_proj > gate_up`. Cada contenedor conserva la torre multimodal en BF16 (`852 MiB` para la torre de visión) y se acompaña de un decodificador especulativo: bien la cabeza nativa MTP `1207` con `k=6`, o bien el drafter DFlash2 (`nxtlvltech/DBlaze-FT-Qwen4-35B-A3B`, `n=7`). El runtime Radiance soporta además evaluación con speculative decoding y casillas de fusión `exact` (`BF16-HC`) para el all-reduce en TP2.

## Capacidades
- Generación de texto multilingüe (idiomas concretos no declarados).
- Razonamiento multimodal con visión: procesamiento de imágenes en BF16.
- Procesamiento de vídeo multifotograma.
- Modo think con etiquetas think habilitable o deshabilitable.
- Tool calling y función calling.
- Atención de contexto largo (hasta 1M de tokens en TP2; 256k en TP1 si se coloca la torre de visión en RAM).
- Decodificación especulativa integrada (MTP nativo o drafter DFlash2).
- Gestión de rol `system` y prompts de sistema.
- Ejecución sobre ROCm/RDNA4 y en configuraciones tensor-parallel TP1/TP2.

## Casos de uso
- Atención al cliente multimodal: el modelo acepta imágenes y contexto de hasta 256k–1M de tokens, lo que permite arrastrar el historial completo de una conversación con documentos o capturas adjuntas sin truncar.
- Generación de código asistida en un IDE: con tool calling y modo think, puede encadenar lecturas de fichero, ediciones y ejecución de pruebas en un bucle de agente si se conecta a herramientas de sistema.
- Análisis de vídeo en pipelines internos: la torre de vídeo BF16 funciona en tiempo real sobre una GPU de 32 GB (colocando la torre de visión en RAM si se agota VRAM), por lo que es útil para etiquetado de clips, resumen automático o detección de eventos.
- Asistentes de investigación sobre corpus largos: los 1M de tokens de contexto en TP2 permiten pasar libros o documentación extensa con búsqueda en el propio contexto (needle retrieval verificado hasta 34.5k en los gates de publicación).
- Despliegue en estaciones de trabajo con GPUs AMD Radeon R9700 (RDNA4): los contenedores están construidos y validados para ROCm/RDNA4 y compilan con `radiance-ktq`, lo que evita depender de CUDA.
- Servicio multi-cliente de bajo consumo: las versiones `-mtp` de la familia m464 alcanzan 404.5 t/s combinados a 300 W y 991.8 t/s a c=8 en TP2, por lo que es viable servir varios usuarios simultáneos con un consumo eléctrico moderado.
- Prototipado de agentes con razonamiento en cadena: en el contenedor `-dflash2` el drafter está optimizado para razonamiento, resumen y edición de archivos, lo que reduce la latencia en tareas de varios pasos.

## Benchmarks y rendimiento
Los datos proceden de los propios tests del autor sobre el conjunto interno `eval160_v2` frente al modelo BF16 de referencia:

| Contenedor | Tamaño | Top-1 vs BF16 | Mean KLD | Decode b=1 |
|---|---:|---:|---:|---:|
| `m365-w4nlple-mtp` | 29.92 GiB | 93.32% (-2.33 pp) | 0.03306 | 224.8 t/s (TP1, 230 W) |
| `m575-bf16lite-mtp` | 46.54 GiB | 95.38% (-0.27 pp) | 0.01540 | 198.0 t/s (TP1, vis=ram) |
| `m650-bf16lite-i8ple-mtp` | 49.36 GiB | 95.48% (-0.17 pp) | 0.01461 | 266.1 t/s (TP2, 230 W) |
| `m650-bf16trunk-bf16ple-mtp` | 69.32 GiB | 95.55% (-0.10 pp) | 0.01412 | No disponible (TP2) |

Además, con flags turbo sobre `m464-mtp` en TP2 a 300 W se alcanzan 404.5 t/s combinados y 991.8 t/s con concurrencia 8; a 210 W, 378.5 t/s. El drafter `-dflash2` sobre el mismo target alcanza 376.3 t/s combinados en b=1. No se han publicado resultados de benchmarks públicos (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware
- VRAM estimada: entre ~30 GiB (versión `m365-w4nlple`) y ~69 GiB (versión `bf16trunk-bf16ple`) según la variante; las configuraciones se diseñan para 24 GB, 32 GB y 64 GB+ de memoria de GPU.
- GPUs recomendadas: AMD Radeon R9700 (RDNA4) en TP1 o TP2, con soporte ROCm; no se mencionan GPUs NVIDIA en la documentación, aunque el runtime podría soportarlas no confirmado.
- Cabe en GPU consumer: sí, en 24 GB (variante `m365-w4nlple-mtp`, 29.92 GiB con host RAM adicional) y en 32 GB (variante `m575-bf16lite-mtp` con la torre de visión en RAM para desbloquear 256k de contexto).
- Host RAM: desde ~20.3 GiB hasta ~39.1 GiB según contenedor, principalmente por el PLE y buffers estáticos.
- Opciones de despliegue: runtime Radiance (`2.9.0+`) con el plugin `radiance-ktq` (`ktq-2.9.0-r0.6.11+`); no se indica soporte de vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: los datos tabulados arriba (por ejemplo 224.8 t/s en TP1 a 230 W y 404.5 t/s combinados en TP2 a 300 W); cifras de latencia de prefill y de actualización de estado deben consultarse en la tabla de flags de la model card.

## Comparativa con modelos similares
No disponible. La información proporcionada no incluye comparativas con otras cuantizaciones (AWQ, GPTQ, GGUF/Q4_K_M) ni con otros modelos MoE de tamaño similar; únicamente se mide frente al modelo base `Qwen/Qwen4-35B-A3B` en BF16.

## Limitaciones y advertencias
- Sesgos: no se documentan sesgos específicos; hereda los del modelo base `Qwen4-35B-A3B` sobre idiomas y dominios.
- Alucinación: el modelo es un cuantizado agresivo de un LLM; la pérdida de KLD aumenta en variantes de 4 bits (por ejemplo 0.03306 frente a 0.01412 en las de mayor tamaño), con un riesgo ligeramente mayor de error en tareas de precisión.
- Contexto e idioma: los idiomas soportados no están declarados; la ventana de contexto efectiva depende del contenedor y de si la torre de visión se coloca en RAM.
- Licencia: Apache 2.0 para el contenedor, pero ninguna mención adicional a términos de uso de Radiance ni del drafter `DBlaze-FT`, cuyo licenciamiento no queda documentado en la información disponible.
- Dependencia dura del ecosistema Radiance y del plugin `radiance-ktq`; los ficheros `.rad` no se pueden cargar en otras herramientas de inferencia (vLLM, llama.cpp, Ollama o TGI).
- Los benchmarks mostrados son internos (`eval160_v2`) y no públicos; no existe validación independiente.
- Las etiquetas think han de gestionarse en el prompt como en el modelo base; las métricas se calcularon sobre configuración concreto.
- Los contenedores `-dflash2` y `-mtp` no comparten el mismo drafter; su rendimiento difiere según la tarea.
- Tamaño del repositorio: 1585.5 GB en disco, lo que exige espacio y tiempo de descarga considerables.

## Enlaces
- Hugging Face: https://huggingface.co/keptn/qwen4-35b-a3b-ktq
- Runtime Radiance: https://codeberg.org/StillDeadcode/radiance
- Plugin `radiance-ktq`: https://codeberg.org/keptn42/radiance-ktq
- Releases del plugin: https://codeberg.org/keptn42/radiance-ktq/releases
- Configuración TP2 por defecto: https://codeberg.org/keptn42/radiance-ktq/src/branch/main/examples/qwen4-35b-a3b-tp2.yaml
- Configuración TP2 max-speed: https://codeberg.org/keptn42/radiance-ktq/src/branch/main/examples/qwen4-35b-a3b-tp2-fast.yaml
- Configuración TP1 32 GB: https://codeberg.org/keptn42/radiance-ktq/src/branch/main/examples/qwen4-35b-a3b-tp1.yaml
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Drafter alternativo: https://huggingface.co/nxtlvltech/DBlaze-FT-Qwen4-35B-A3B
