# edougawa/Qwen4-35B-A3B-heretic-NVFP4

## Resumen

Qwen4-35B-A3B-heretic-NVFP4 es una cuantización post-entrenamiento (PTQ) en NVFP4 del modelo comunitario edougawa/Qwen4-35B-A3B-heretic, que a su vez es una modificación "decensored" (sin comportamiento de rechazo) del Qwen4-35B-A3B original de Alibaba Cloud. El autor, edougawa, publica esta variante de 4 bits orientada específicamente a GPUs NVIDIA Blackwell, que ejecutan NVFP4 de forma nativa. El checkpoint ocupa 67,4 GB frente a los 113,6 GB del modelo BF16, lo que reduce a la mitad el espacio de pesos.

La arquitectura es un transformer MoE multimodal con 39.858.509.680 parámetros totales (según safetensors) y 40 capas, cada una con 256 expertos enrutados. Solo esos expertos (las matrices gate_proj, up_proj y down_proj, 30.720 matrices en total) están cuantizados a NVFP4; el resto de componentes —atención completa, Gated DeltaNet, indexador QSA, expertos compartidos, router, embeddings, tabla N-gram, lm_head, encoder de visión y cabeza MTP— permanece en BF16.

Es relevante ahora porque demuestra un flujo de cuantización NVFP4 solo-expertos con NVIDIA Model Optimizer sobre un MoE multimodal de gran tamaño, manteniendo funcionalidad completa (texto, imagen, vídeo, tool calling, decodificación especulativa MTP) y sin degradar la aceptación de MTP (40,8 % frente a 38,4 % en BF16). La licencia es Apache 2.0, aunque el modelo elimina deliberadamente los rechazos de seguridad, lo que condiciona su uso responsable.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (atención completa + Gated DeltaNet + indexador QSA, cabeza MTP) |
| Parametros totales | 39.858.509.680 |
| Parametros activos | 3B (según nomenclatura A3B del modelo base; no verificado en la información) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | NVFP4 (4 bits, bloque 16) en expertos enrutados; resto en BF16 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (transformers) |
| Tamano del checkpoint | 67,4 GB (frente a 113,6 GB en BF16) |
| Capas | 40 |
| Expertos enrutados por capa | 256 |
| Matrices cuantizadas | 30.720 (gate_proj, up_proj, down_proj) |
| Escalas de pesos | Estáticas, búsqueda MSE sobre escalas de bloque FP8 |
| Escalas de activaciones | Dinámicas por bloque |
| Calibración | 512 muestras de hasta 512 tokens (461 texto, 51 imagen-texto) |
| Herramienta de cuantización | NVIDIA Model Optimizer 0.49.0rc1.dev139 |
| Hardware de referencia | 1× NVIDIA B300 |

## Arquitectura y entrenamiento

El modelo base es un MoE multimodal con 40 capas y 256 expertos enrutados por capa. Combina atención completa con capas Gated DeltaNet (atención lineal de estado recurrente), un indexador QSA, expertos compartidos además de los enrutados, una tabla de embeddings N-gram, un encoder de visión y una cabeza MTP (multi-token prediction) para decodificación especulativa. La cuantización NVFP4 se aplica únicamente a los expertos enrutados de las 40 capas: las matrices gate_proj, up_proj y down_proj de los 256 expertos, es decir, 30.720 matrices. Los pesos usan bloque de 16 con escalas estáticas elegidas por búsqueda MSE sobre escalas de bloque FP8; las activaciones usan NVFP4 con escalas dinámicas por bloque.

No hay entrenamiento adicional: es PTQ puro, sin QAT ni destilación. La calibración emplea 512 muestras de hasta 512 tokens, con 461 de texto repartidas entre siete conjuntos de post-entrenamiento de NVIDIA (Nemotron-Post-Training-Dataset-v2, Nemotron-Science-v1, Nemotron-Competitive-Programming-v1, Nemotron-SFT-Agentic-v2, Nemotron-Math-v2, Nemotron-SFT-SWE-v2 y Nemotron-SFT-Multilingual-v1) y 51 muestras imagen-texto de Nemotron-VLM-Dataset-v2. Los 1.384 tensores no-expertos se verificaron byte a byte idénticos al modelo BF16 tras la exportación, y la cabeza MTP se copió sin cambios (31 tensores). La eliminación de rechazos se realizó con Heretic sobre el modelo BF16 original; los detalles del proceso están en la model card del modelo base.

## Capacidades

- Generación de texto y razonamiento, con modo de razonamiento configurable (`reasoning_effort` off / low / high).
- Entrada de imagen y de vídeo (pipeline image-text-to-text), verificado en vLLM.
- Tool calling y respuesta tras el resultado de una herramienta.
- Streaming y conversaciones multi-turno.
- Decodificación especulativa mediante cabeza MTP (aceptación del 40,8 % con 3 tokens borrador en una generación de 700 tokens).
- Capacidades multilingües: no disponible en detalle (la calibración incluye un conjunto multilingüe, pero no se especifican idiomas).
- Comportamiento sin rechazos: el modelo cumple peticiones que el original rechazaría, incluidas las dañinas, peligrosas, ilegales u ofensivas.

## Casos de uso

- Red-teaming y evaluación de seguridad: el modelo está pensado explícitamente para probar filtros y moderación, ya que genera contenido sin rechazos y permite medir cómo responden las capas de seguridad aguas arriba y abajo.
- Investigación sobre alineación y decensoring: permite estudiar el efecto de eliminar rechazos sobre el comportamiento del modelo, comparando con el BF16 heretic y con el Qwen4 original.
- Despliegue multimodal en Blackwell: con 67,4 GB y pesos en NVFP4, cabe en una B300 con 25 GiB de VRAM para pesos en vLLM, lo que facilita servir chat con imagen y vídeo en un solo acelerador.
- Asistentes de código y agentes con tool calling: el soporte verificado de tool calling, multi-turno y streaming permite integrarlo en pipelines agénticos, aunque requiere moderación propia.
- Procesamiento de documentos con imagen: el encoder de visión en BF16 y la ventana multimodal permiten tareas de image-text-to-text como extracción o descripción, con la advertencia de que no se han probado contextos largos.
- Generación acelerada con MTP: la aceptación del 40,8 % con 3 tokens borrador hace viable la decodificación especulativa en producción sobre vLLM con kernels CUTLASS FP4.
- Experimentación con cuantización NVFP4 solo-expertos: sirve como referencia reproducible (receta incluida) para cuantizar MoE multimodales con ModelOpt.

## Benchmarks y rendimiento

| Metrica | BF16 heretic | Este modelo |
|---|---|---|
| Test funcional (vLLM, 10 comprobaciones) | 10/10 | 10/10 |
| Aceptación de decodificación especulativa MTP (3 tokens borrador, generación de 700 tokens) | 38,4 % | 40,8 % |
| Tamano del checkpoint | 113,6 GB | 67,4 GB |
| Memoria de pesos en GPU (vLLM, B300) | no disponible | 25 GiB |

No se han publicado resultados de benchmarks de precisión (MMLU, HumanEval, GSM8K u otros) en la información disponible. Las cifras de rechazo y KL del modelo BF16 no se volvieron a medir en este checkpoint cuantizado.

## Requisitos de hardware

- VRAM estimada para inferencia: 25 GiB de pesos en GPU con vLLM en una B300 (vLLM mantiene la tabla N-gram en CPU por defecto); el checkpoint completo en disco ocupa 67,4 GB.
- GPU recomendadas: NVIDIA Blackwell con soporte nativo NVFP4, es decir, B200/B300, RTX 50-series y DGX Spark GB10. El autor solo ha probado una B300.
- Cabe en GPU de consumo: previsiblemente en RTX 50-series por soporte NVFP4, pero no está verificado en la información disponible.
- Opciones de despliegue: vLLM 0.35.0rc1 (nightly, CUDA 13.2) con kernels CUTLASS MoE FP4 (`CutlassExpertsFp4`); transformers 5.26.0 y torch 2.15.0+cu132 para carga. SGLang y TensorRT-LLM no se han probado.
- Latencia y throughput: no disponibles; solo se conoce la aceptación de MTP del 40,8 % en una generación de 700 tokens, muestra demasiado pequeña para conclusiones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-heretic-NVFP4 (este) | 39,86B totales | no disponible | NVFP4 expertos + BF16 | Apache 2.0 | Hugging Face |
| edougawa/Qwen4-35B-A3B-heretic (BF16) | 39,86B totales | no disponible | BF16 | Apache 2.0 | Hugging Face |
| Qwen/Qwen4-35B-A3B (original) | 35B (nomenclatura) | no disponible | BF16 | no disponible en la información | Hugging Face |

No se dispone de datos de rendimiento comparativo entre estos modelos en la información proporcionada; la única comparación medida es el tamano del checkpoint y la aceptación de MTP frente al BF16 heretic.

## Limitaciones y advertencias

- El modelo ha eliminado su comportamiento de rechazo: cumple peticiones dañinas, peligrosas, ilegales u ofensivas y sus salidas no están filtradas. No debe desplegarse en entornos de consumo, accesibles a menores o de producción sin supervisión sin una capa propia de moderación, registro y supervisión humana.
- Eliminar rechazos no aumenta la veracidad: puede producir información incorrecta, sesgada o peligrosa con aparente seguridad. No debe usarse para decisiones médicas, legales, financieras, de seguridad o críticas.
- Es una modificación comunitaria no oficial, sin afiliación ni soporte de Alibaba Cloud, el equipo Qwen, los autores de Heretic ni Hugging Face.
- La cuantización de 4 bits altera ligeramente las salidas; los números de rechazo y KL del BF16 no se remidieron, por lo que el comportamiento de rechazo puede diferir.
- No se han probado DGX Spark (GB10) ni otras GPUs Blackwell, ni SGLang, TensorRT-LLM, contextos largos ni precisión en benchmarks.
- La calibración usó 512 muestras de hasta 512 tokens; no hay garantías sobre dominios o idiomas fuera de esa mezcla.
- El modelo base está etiquetado como Qwen4-35B-A3B, pero el recuento real de safetensors es de 39,86B parámetros totales; conviene verificar la nomenclatura antes de dimensionar infraestructura.
- Licencia Apache 2.0, pero el uso debe respetar además las políticas del modelo base y la legislación aplicable.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/edougawa/Qwen4-35B-A3B-heretic-NVFP4
- Modelo base BF16 heretic: https://huggingface.co/edougawa/Qwen4-35B-A3B-heretic
- Modelo original Qwen: https://huggingface.co/Qwen/Qwen4-35B-A3B
- NVIDIA Model Optimizer: https://github.com/NVIDIA/Model-Optimizer
- Nemotron-Post-Training-Dataset-v2: https://huggingface.co/datasets/nvidia/Nemotron-Post-Training-Dataset-v2
- Nemotron-VLM-Dataset-v2: https://huggingface.co/datasets/nvidia/Nemotron-VLM-Dataset-v2
