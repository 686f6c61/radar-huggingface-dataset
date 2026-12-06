# intel-ai/Qwen3.6-35B-A3B-MXFP8-CT-AutoRound

## Resumen

Qwen3.6-35B-A3B-MXFP8-CT-AutoRound es una version cuantizada del modelo multimodal Qwen/Qwen3.6-35B-A3B, publicada por el equipo de Intel AI. No se trata de un modelo entrenado desde cero, sino de una compresion mediante cuantizacion MXFP8 (formato de coma flotante de 8 bits con bloque de escala de grupo 32) generada con la herramienta AutoRound de Intel usando el algoritmo RTN (round-to-nearest). Su proposito es reducir el coste de memoria y el ancho de banda de pesos del modelo original manteniendo practicamente intacta la calidad.

El modelo hereda la arquitectura del Qwen3.6-35B-A3B: un transformer MoE (mezcla de expertos) con atencion hibrida que combina atencion completa y atencion linear, torre de vision para entrada image-text-to-text y un modulo MTP (multi-token prediction). El identificador comercial indica 35B de parametros totales y 3B activos por token, aunque el recuento real de tensores en safetensors es de 2.894.927.216 parametros, dato que conviene contrastar con la model card original.

La relevancia de esta ficha es doble: por un lado, demuestra que la cuantizacion MXFP8 con AutoRound conserva el 99,81 % de la calidad media del BF16 en los benchmarks publicados; por otro, es una pieza practica para desplegar un modelo multimodal de gran tamano en infraestructura Intel y en vLLM 0.31.0, con licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con atencion hibrida (full + linear attention), torre de vision y MTP; clase `qwen3_5_moe` |
| Parametros totales | 35B segun denominacion del modelo base; 2.894.927.216 segun safetensors del repo |
| Parametros activos | 3B (segun denominacion A3B del modelo base) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | MXFP8 W8A8 con group_size 32 (RTN); resto de capas en BF16 |
| Idiomas soportados | no disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors con `compressed-tensors`; compatible con transformers y vLLM |

## Arquitectura y entrenamiento

El modelo base Qwen3.6-35B-A3B es un transformer de mezcla de expertos con atencion hibrida: alterna capas de atencion completa con capas de atencion linear, lo que reduce el coste computacional en contextos largos. Incluye ademas una torre de vision (de ahi el pipeline image-text-to-text), expertos compartidos, un router/gate para el enrutamiento MoE y un modulo MTP para prediccion multi-token. No se dispone de informacion sobre el volumen de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO en el modelo base.

Esta version concreta no reentrena el modelo: aplica cuantizacion post-entrenamiento con AutoRound en modo RTN (sin iteraciones de ajuste, `--iters 0`). Se cuantizan unicamente los expertos enrutados a MXFP8; se mantienen en BF16 la atencion, la atencion linear, los expertos compartidos, el router/gate, los embeddings, el lm_head, la torre de vision y el MTP. Esta decision de diseno preserva las capas mas sensibles a la precision (atencion, vision, router) y concentra la compresion donde mas pesa en memoria: los expertos del MoE.

## Capacidades

- Generacion de texto conversacional multi-turno.
- Razonamiento y matematicas, con resultados de GSM8K del 95,22 % en MXFP8.
- Comprension y generacion a partir de imagen y texto (pipeline image-text-to-text).
- Conocimiento general y sentido comun (MMLU 83,82; PIQA 82,21; HellaSwag 63,31).
- Soporte de tool calling y function calling: no confirmado en la informacion disponible, aunque es habitual en la familia Qwen3.
- Capacidades de agente y razonamiento multi-paso: no confirmadas explicitamente en la informacion proporcionada.
- Capacidades multilingues: no disponibles.
- Modo thinking: no confirmado en esta ficha; la model card no lo menciona.

## Casos de uso

- Asistente conversacional multimodal: el modelo acepta imagen y texto, por lo que puede emplearse en interfaces de soporte que reciban capturas, documentos escaneados o fotografias junto con la consulta del usuario.
- Procesamiento de documentos con vision: extraccion de informacion de facturas, formularios o tickets combinando la torre de vision con generacion de texto estructurado.
- Razonamiento matematico asistido: con un 95,22 % en GSM8K, es adecuado para tutoria, verificacion de calculos y generacion de explicaciones paso a paso.
- Despliegue en infraestructura Intel: al estar generado con AutoRound y pensado para vLLM, encaja en servidores con CPU/GPU Intel donde el ahorro de memoria del MXFP8 reduce el numero de GPUs necesarias.
- Clasificacion y respuesta sobre conocimiento general: con MMLU cercano al 84 %, sirve para sistemas de preguntas y respuestas de dominio amplio.
- Evaluacion comparativa de tecnicas de cuantizacion: util como referencia para medir la perdida de calidad de MXFP8 frente a BF16 en un MoE multimodal de 35B.
- Fine-tuning ligero o adaptadores sobre la version cuantizada: al conservar en BF16 las capas de atencion y vision, permite adaptar la cabeza y las capas sensibles sin descomprimir todo el modelo.

## Benchmarks y rendimiento

Resultados publicados en la model card, comparando BF16 con MXFP8:

| Benchmark | BF16 | MXFP8 | Recuperacion |
|---|---:|---:|---:|
| PIQA | 82,37 | 82,21 | 99,80 % |
| HellaSwag | 63,49 | 63,31 | 99,72 % |
| MMLU | 83,66 | 83,82 | 100,20 % |
| GSM8K | 95,68 | 95,22 | 99,52 % |
| Media | 81,30 | 81,14 | 99,81 % |

No se han publicado en la informacion disponible resultados de HumanEval, MBPP ni benchmarks multimodales (MMMU, DocVQA, etc.).

## Requisitos de hardware

- VRAM estimada: el repo ocupa 40,7 GB en safetensors; en inferencia con MXFP8 y capas BF16 se puede estimar un consumo cercano a 35-45 GB de pesos, mas cache KV y activaciones, por lo que conviene reservar 48-80 GB de VRAM segun longitud de contexto.
- GPU recomendadas: Intel Gaudi, GPU Intel Arc Pro / Data Center GPU Max, NVIDIA A100 80 GB, H100 80 GB; en configuraciones multi-GPU tambien L40S o A6000.
- GPU de consumo: no cabe en una RTX 4090 de 24 GB en MXFP8 sin offload o sin una cuantizacion adicional (por ejemplo, GGUF de 4 bits), no disponible en este repo.
- Opciones de despliegue: vLLM 0.31.0 (soporte oficial segun la model card), transformers con `compressed-tensors`; llama.cpp/Ollama no soportan MXFP8 de forma nativa en esta publicacion.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| intel-ai/Qwen3.6-35B-A3B-MXFP8-CT-AutoRound | 35B totales / 3B activos | no disponible | Apache 2.0 | safetensors MXFP8 | Version cuantizada del Qwen3.6-35B-A3B |
| Qwen/Qwen3.6-35B-A3B | 35B totales / 3B activos | no disponible | Apache 2.0 | safetensors BF16 | Modelo base sin cuantizar; mayor VRAM |
| Qwen3-30B-A3B (generacion anterior) | 30B totales / 3B activos | 128K (segun familia Qwen3) | Apache 2.0 | safetensors, GGUF | Referencia MoE de tamano similar; sin vision confirmada |
| Otros MoE cuantizados de la familia Qwen3 | variable | variable | Apache 2.0 | GGUF, AWQ, GPTQ | Alternativas de cuantizacion con mayor ecosistema en consumer GPU |

## Limitaciones y advertencias

- La model card advierte de que el modelo puede producir salidas factualmente incorrectas y no debe usarse como fuente de verdad.
- Riesgo de sesgos y contenido ofensivo heredado del modelo base y de sus datasets de preentrenamiento y ajuste.
- La cuantizacion MXFP8 puede degradar tareas no cubiertas por los benchmarks publicados (codigo, vision, contextos muy largos); no hay datos al respecto.
- El recuento real de parametros en safetensors (2,89B) no coincide con la denominacion 35B del modelo base; conviene verificar la configuracion antes de dimensionar infraestructura.
- Requiere vLLM 0.31.0 o superior y `compressed-tensors`; no es compatible con llama.cpp, Ollama ni la mayoria de runtimes de consumer sin conversion adicional.
- La licencia Apache 2.0 permite uso comercial, pero la model card recomienda consultar a un abogado antes de un despliegue comercial y realizar pruebas de seguridad previas.
- No hay informacion sobre idiomas soportados, por lo que el rendimiento en castellano no esta garantizado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/intel-ai/Qwen3.6-35B-A3B-MXFP8-CT-AutoRound
- Modelo base: https://huggingface.co/Qwen/Qwen3.6-35B-A3B
- Licencia del modelo base: https://huggingface.co/Qwen/Qwen3.6-35B-A3B/blob/main/LICENSE
- Repositorio AutoRound: https://github.com/intel/auto-round
- Intel Neural Compressor: https://github.com/intel/neural-compressor
- Paper AutoRound: https://arxiv.org/abs/2309.05516
