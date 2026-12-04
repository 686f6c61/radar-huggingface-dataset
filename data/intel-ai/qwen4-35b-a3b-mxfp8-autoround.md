# intel-ai/Qwen4-35B-A3B-MXFP8-AutoRound

## Resumen

Qwen4-35B-A3B-MXFP8-AutoRound es una version cuantizada del modelo multimodal Qwen/Qwen4-35B-A3B, publicada por el equipo de Intel AI mediante su herramienta AutoRound. Se trata de una cuantizacion MXFP8 (W8A8, con grupo de 32) generada por redondeo RTN que reduce el peso del modelo manteniendo el comportamiento numerico del original: la evaluacion del autor muestra una recuperacion media del 100,02 % respecto a BF16 en el conjunto PIQA, HellaSwag, MMLU y GSM8K. El pipeline declarado es image-text-to-text, por lo que conserva la torre de vision en BF16.

El modelo base es un MoE de Qwen con 56.823.261.843 parametros totales segun safetensors (el nombre comercial "35B-A3B" indica aproximadamente 35B de parametros con unos 3B activos por token, aunque el dato de parametros activos no se detalla en la informacion disponible). La cuantizacion afecta solo a los expertos enrutados de todas las capas del decoder y a la capa MTP, ademas de la tabla de embeddings n-gram PLE; el resto de componentes (atencion Gated DeltaNet y Qwen Sparse Attention, expertos compartidos, router, hyper-connections, torre de vision, embeddings de tokens, lm_head y modulos MTP no expertos) permanece en BF16.

La relevancia de esta ficha es doble: por un lado, demuestra que la cuantizacion MXFP8 con AutoRound es practicamente lossless para un MoE multimodal de este tamano; por otro, ofrece una ruta de despliegue directa en vLLM 0.34.0 con transformers 5.26.0 y licencia Apache 2.0, lo que facilita su adopcion en infraestructura Intel y en GPUs con soporte de tipos MXFP8.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE transformer multimodal (image-text-to-text) con Gated DeltaNet, Qwen Sparse Attention, hyper-connections y capa MTP; cuantizacion MXFP8 sobre expertos enrutados |
| Parametros totales | 56.823.261.843 (safetensors) |
| Parametros activos | no disponible (el nombre indica ~3B activos) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | MXFP8 W8A8, group_size 32 (RTN via AutoRound); resto de componentes en BF16 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (compressed-tensors), compatible con transformers y vLLM |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer de mezcla de expertos (MoE) con atencion hibrida: combina capas Gated DeltaNet (atencion lineal con estado recurrente) y Qwen Sparse Attention con un modulo indexer, ademas de hyper-connections para el flujo residual. Incluye una capa MTP (multi-token prediction) y una tabla de embeddings n-gram PLE (probablemente "PLE" como componente de lookup o n-gram embedding). Dispone de torre de vision, lo que confirma su naturaleza multimodal. Los detalles de entrenamiento (numero de tokens, composicion del dataset, RLHF/DPO) no estan disponibles en la informacion proporcionada.

La innovacion de esta publicacion es la cuantizacion: AutoRound aplica redondeo RTN con el esquema MXFP8 (formato de coma flotante de 8 bits con escala compartida por grupo de 32) exclusivamente a los expertos enrutados y a la tabla PLE, dejando en BF16 los componentes sensibles a la precision (atencion, router, expertos compartidos, vision, embeddings y lm_head). El resultado es un checkpoint de 61,8 GB en el repositorio, desplegable con `vllm serve` usando `--dtype bfloat16 --language-model-only`.

## Capacidades

- Generacion de texto y razonamiento multimodal (image-text-to-text): acepta imagenes y texto como entrada.
- Razonamiento matematico: GSM8K de 93,10 en MXFP8, ligeramente superior al BF16 (92,80).
- Conocimiento general y sentido comun: MMLU 81,86 y PIQA 79,87 en la version cuantizada.
- Comprension lectora y continuacion de texto: HellaSwag 65,33.
- Capacidad MoE con unos 3B parametros activos por token, lo que reduce el coste de inferencia frente a un denso de 35B.
- Soporte de tool calling / function calling: no confirmado en la informacion disponible.
- Soporte de agentes y razonamiento multi-paso: no confirmado explicitamente, aunque la capa MTP y la atencion hibrida son compatibles con decodificacion especulativa.
- Capacidades multilingues: no disponible.
- Modo thinking: no disponible en la informacion proporcionada.

## Casos de uso

- Asistencia multimodal en atencion al cliente: el modelo puede procesar capturas de pantalla o fotos de producto junto con texto para resolver incidencias, aprovechando la torre de vision conservada en BF16 y la ventana de contexto del modelo base (no especificada).
- Analisis de documentos con imagenes: extraccion de informacion de facturas, formularios o diagramas combinando OCR implicito con razonamiento textual, adecuado por su pipeline image-text-to-text.
- Generacion de codigo asistida: aunque no se confirma tool calling, el rendimiento en MMLU (81,86) y GSM8K (93,10) sugiere capacidad suficiente para tareas de programacion y matematicas en pipelines de CI/CD con vLLM.
- Razonamiento matematico en produccion: resolucion de problemas de varios pasos y verificacion de calculos, con una recuperacion del 100,33 % en GSM8K respecto a BF16, lo que permite sustituir el modelo completo sin perdida apreciable.
- Despliegue en infraestructura Intel: al estar optimizado por AutoRound y soportar MXFP8, encaja en servidores con aceleradores Intel (Gaudi, Xeon con AMX) y en GPUs con soporte de tipos MXFP8, reduciendo huella de memoria frente a BF16.
- Servicio de inferencia de alto rendimiento con vLLM: el checkpoint comprimido permite servir el modelo con `vllm serve` y `--language-model-only`, reduciendo VRAM y aumentando throughput en comparacion con el BF16 original.
- Prototipado de asistentes visuales: demos y pruebas de concepto que requieren entrada de imagen y texto con licencia Apache 2.0, sin restricciones de uso comercial.

## Benchmarks y rendimiento

Resultados publicados por el autor (BF16 vs MXFP8, recuperacion relativa):

| Benchmark | BF16 | MXFP8 | Recuperacion |
|---|---:|---:|---:|
| PIQA | 80,20 | 79,87 | 99,59 % |
| HellaSwag | 65,14 | 65,33 | 100,29 % |
| MMLU | 81,95 | 81,86 | 99,89 % |
| GSM8K | 92,80 | 93,10 | 100,33 % |
| Media | 80,02 | 80,04 | 100,02 % |

No se han publicado resultados de benchmarks adicionales (HumanEval, MATH, MMMU, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio ocupa 61,8 GB en safetensors, por lo que se necesita al menos ~62 GB de VRAM para cargar los pesos en MXFP8/BF16 mixto; con overhead de KV cache y activaciones, se recomienda 80 GB o mas.
- GPU recomendadas: H100 80 GB, A100 80 GB, Intel Gaudi 2/3 (con soporte de MXFP8), y GPUs con soporte nativo de MXFP8 (por ejemplo, Blackwell o posteriores).
- Cabe en consumer GPU: no de forma completa; una RTX 4090 (24 GB) no puede alojar los 61,8 GB del checkpoint. Seria necesario un esquema de cuantizacion adicional (por ejemplo, GGUF de 4 bits) no publicado en este repositorio.
- Opciones de despliegue: vLLM 0.34.0 con transformers 5.26.0 (ruta oficial documentada); llama.cpp/Ollama no estan soportados por el formato compressed-tensors MXFP8; TGI no confirmado.
- Latencia y throughput: no disponibles en la informacion proporcionada. La naturaleza MoE (~3B activos) y MXFP8 sugieren una mejora significativa frente al BF16, pero no se aportan cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-MXFP8-AutoRound (este) | 56,8B totales, ~3B activos | no disponible | Apache 2.0 | safetensors MXFP8/BF16 | Cuantizado, multimodal, MMLU 81,86, GSM8K 93,10 |
| Qwen/Qwen4-35B-A3B (base) | 56,8B totales, ~3B activos | no disponible | Apache 2.0 | safetensors BF16 | Referencia sin cuantizar, MMLU 81,95, GSM8K 92,80 |
| Alternativas MoE de tamano similar | no disponible | no disponible | no disponible | no disponible | No se dispone de datos verificables en la informacion proporcionada |

La comparativa con otros modelos de la misma categoria (por ejemplo, otros MoE multimodales de ~30-60B) no puede completarse con rigor porque la informacion proporcionada solo cubre el modelo base y esta version cuantizada.

## Limitaciones y advertencias

- El autor advierte que el modelo puede producir salidas factualmente incorrectas y no debe usarse como fuente de informacion veraz; riesgo de alucinacion inherente al modelo base.
- Posibilidad de generar contenido soez, sesgado u ofensivo por las limitaciones del preentrenamiento y de los datasets de ajuste; se recomienda realizar pruebas de seguridad antes de desplegar.
- La cuantizacion MXFP8 solo cubre expertos enrutados y la tabla PLE; el resto en BF16 implica que el ahorro de memoria es parcial (61,8 GB) y no equivale a un modelo de 8 bits completo.
- Idiomas soportados y longitud de contexto no estan documentados en esta ficha; verificar en la model card del modelo base antes de usarlo en produccion multilingue o con contextos largos.
- Licencia Apache 2.0 permite uso comercial, pero el autor recomienda consultar a un abogado antes de explotacion comercial y no ofrece garantias legales.
- El despliegue esta atado a versiones concretas (vLLM 0.34.0, transformers 5.26.0); otras versiones pueden no soportar el formato compressed-tensors MXFP8.
- No hay soporte documentado para llama.cpp, Ollama o GGUF, lo que limita el despliegue en hardware de consumo.
- El repositorio tiene 0 descargas y 1 like en el momento de la consulta, por lo que la validacion comunitaria es practicamente nula.

## Enlaces

- Hugging Face: https://huggingface.co/intel-ai/Qwen4-35B-A3B-MXFP8-AutoRound
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- AutoRound (GitHub): https://github.com/intel/auto-round
- Intel Neural Compressor (GitHub): https://github.com/intel/neural-compressor
