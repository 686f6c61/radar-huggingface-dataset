# intel-ai/Qwen3.8-Flash-Next-MXFP8-CT-AutoRound

## Resumen

Qwen3.8-Flash-Next-MXFP8-CT-AutoRound es una version cuantizada del modelo multimodal Qwen3.8-Flash-Next de Alibaba Qwen, publicada por el equipo de Intel AI. Se trata de una cuantizacion MXFP8 (W8A8, con grupo de tamano 32) generada con la herramienta AutoRound de Intel mediante el metodo RTN (round-to-nearest). El objetivo es reducir el peso del modelo base (179.999.981.459 parametros, repo de 240,4 GB) manteniendo una calidad practicamente identica a la del modelo en BF16, de modo que pueda desplegarse en infraestructura con memoria y ancho de banda limitados.

El modelo conserva la arquitectura del original, orientada a tareas de image-text-to-text, con componentes de atencion lineal y expertos enrutados (MoE). La cuantizacion se aplica a los expertos enrutados, la atencion, la atencion lineal y los expertos compartidos, mientras que las embeddings, el lm_head, la torre de vision, el MTP, el PLE y el router se mantienen en BF16. Esta estrategia mixta busca preservar la precision en las capas mas sensibles a la cuantizacion, especialmente las relacionadas con vision y enrutamiento.

Es relevante porque demuestra que un modelo de casi 180.000 millones de parametros puede cuantizarse a 8 bits con una recuperacion media del 99,68% en benchmarks de razonamiento y conocimiento, y desplegarse con vLLM usando el backend Marlin para MoE. La licencia es qwen-community-1.0, heredada del modelo base, lo que condiciona su uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal con atencion lineal y MoE (expertos enrutados) |
| Parametros totales | 179.999.981.459 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | MXFP8 (W8A8, group_size 32); embeddings, lm_head, torre de vision, MTP, PLE y router en BF16 |
| Idiomas soportados | no disponible |
| Licencia | qwen-community-1.0 (licencia del modelo base) |
| Formato de pesos | safetensors (compressed-tensors) |

## Arquitectura y entrenamiento

El modelo es una cuantizacion del Qwen3.8-Flash-Next original, no un entrenamiento desde cero. La arquitectura del base combina atencion estandar con atencion lineal (componentes in_proj_a e in_proj_b) y una capa MoE con expertos enrutados y expertos compartidos, ademas de una torre de vision para el procesamiento de imagenes. La cuantizacion MXFP8 se aplica a los expertos enrutados, la atencion, la atencion lineal y los expertos compartidos, mientras que se mantienen en BF16 las embeddings, el lm_head, la torre de vision, el MTP (multi-token prediction), el PLE, el router y las capas de conexion hipergrafo (hyper_connection), asi como las puertas de los expertos.

El proceso de cuantizacion se realizo con AutoRound de Intel usando el esquema MXFP8 y el metodo RTN, con el formato llm_compressor. El comando de generacion documentado permite reproducir el proceso, ignorando explicitamente las capas visuales, lm_head, embed_tokens, puertas MoE, in_proj_a, in_proj_b, block_inject_weight, ple, mtp y hyper_connection. No se dispone de informacion sobre el numero de tokens de entrenamiento del modelo base, la composicion del dataset ni si hubo fases de RLHF o DPO. El paper de AutoRound (arXiv:2309.05516) describe la optimizacion del redondeo de pesos mediante descenso de gradiente con signo, aunque en este caso se uso RTN.

## Capacidades

- Generacion de texto y razonamiento conversacional multi-turno, con pipeline image-text-to-text.
- Procesamiento de imagenes y texto combinados, gracias a la torre de vision conservada en BF16.
- Razonamiento matematico y resolucion de problemas (GSM8K con 97,04 en MXFP8).
- Conocimiento general y respuesta a preguntas (MMLU con 85,14 en MXFP8).
- Inferencia de sentido comun y completado de frases (PIQA, HellaSwag).
- Soporte de modo de razonamiento mediante el parser `qwen3` en vLLM, que gestiona las etiquetas think.
- Compatibilidad con endpoints y despliegue en vLLM con backend Marlin para MoE.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.

## Casos de uso

- Asistente multimodal en atencion al cliente: el modelo puede procesar capturas de pantalla, documentos escaneados o fotos de producto junto con texto, y responder en conversaciones multi-turno. La torre de vision en BF16 preserva la calidad de interpretacion de imagenes.
- Analisis de documentos tecnicos con imagenes: ingenieros pueden enviar diagramas, esquemas o tablas y obtener explicaciones textuales, aprovechando la combinacion de vision y razonamiento del modelo.
- Generacion de codigo asistida con contexto visual: a partir de capturas de interfaces o errores en pantalla, el modelo puede proponer correcciones o explicar el fallo, integrable en pipelines de desarrollo.
- Razonamiento matematico y verificacion de calculos: con un 97,04 en GSM8K, es adecuado para tutoria automatica, resolucion de problemas paso a paso y validacion de resultados numericos.
- Despliegue en produccion con vLLM: el formato compressed-tensors y el backend Marlin permiten servir el modelo con `vllm serve`, lo que facilita su integracion en infraestructura existente de inferencia a gran escala.
- Evaluacion comparativa de cuantizaciones: investigadores pueden usar esta version para medir la perdida de calidad frente al BF16 en tareas concretas, ya que se publican resultados de recuperacion por benchmark.
- Sistemas de razonamiento con modo thinking: el parser `qwen3` permite activar cadenas de razonamiento internas para tareas que requieren pasos intermedios verificables, como diagnostico tecnico o analisis de datos.

## Benchmarks y rendimiento

| Benchmark | BF16 | MXFP8 | Recuperacion |
|---|---:|---:|---:|
| PIQA | 81,94 | 82,10 | 100,20% |
| HellaSwag | 69,27 | 69,13 | 99,80% |
| MMLU | 86,52 | 85,14 | 98,40% |
| GSM8K | 96,74 | 97,04 | 100,31% |
| **Media** | **83,62** | **83,35** | **99,68%** |

Los datos muestran que la cuantizacion MXFP8 mantiene practicamente intacto el rendimiento del modelo base, con una recuperacion media del 99,68%. La mayor perdida se observa en MMLU (98,40%), mientras que PIQA y GSM8K incluso mejoran ligeramente. No se han publicado resultados de benchmarks adicionales (HumanEval, MMMU u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el repo ocupa 240,4 GB en safetensors; con pesos MXFP8 y componentes BF16, se requiere aproximadamente esa cifra para cargar el modelo completo, mas overhead de KV cache y activaciones. Para despliegue en una sola GPU se necesitan aceleradores con 256 GB o mas de memoria (por ejemplo, H200 o B200).
- GPU recomendadas: H100 (80 GB) en configuracion multi-GPU con tensor parallelism, H200, B200; A100 de 80 GB requeriria varias unidades.
- Cabe en consumer GPU: no. Un modelo de 180.000 millones de parametros en 8 bits no cabe en GPUs de consumo como RTX 4090 (24 GB) ni en configuraciones multi-GPU domesticas razonables.
- Opciones de despliegue: vLLM 0.28.1rc1.dev312 o superior con `--moe-backend marlin`, `--dtype bfloat16`, `--language-model-only` y `--reasoning-parser qwen3`; requiere transformers 5.16.1, compressed-tensors 0.17.0 y flashinfer-python 0.6.18. No se documenta soporte para llama.cpp, Ollama o TGI en la informacion disponible.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.8-Flash-Next-MXFP8-CT-AutoRound | 179.999.981.459 | no disponible | MXFP8 W8A8 | qwen-community-1.0 | Hugging Face (intel-ai) |
| Qwen/Qwen3.8-Flash-Next (base) | 179.999.981.459 | no disponible | BF16 | qwen-community-1.0 | Hugging Face (Qwen) |
| Otras cuantizaciones del mismo base | no disponible | no disponible | no disponible | qwen-community-1.0 | no disponible |

La comparacion principal es con el modelo base en BF16, del que se diferencia unicamente por la cuantizacion y el consiguiente ahorro de memoria, con una recuperacion media del 99,68%. No se dispone de informacion sobre otras alternativas comparables de la misma categoria en la documentacion proporcionada.

## Limitaciones y advertencias

- El modelo puede producir salidas factualmente incorrectas; no debe usarse como fuente de informacion veraz sin verificacion.
- Riesgo de generar contenido obsceno, sesgado u ofensivo debido a las limitaciones del modelo preentrenado y de los datasets de ajuste fino.
- Se recomienda realizar pruebas de seguridad antes de cualquier despliegue en produccion.
- La licencia qwen-community-1.0 condiciona el uso comercial; es necesario revisar sus terminos y, segun el aviso del autor, consultar a un abogado antes de un uso comercial.
- La cuantizacion introduce una perdida de calidad measurable (por ejemplo, 98,40% de recuperacion en MMLU), por lo que en tareas sensibles a la precision conviene validar frente al BF16.
- No se dispone de informacion sobre idiomas soportados, longitud de contexto ni parametros activos, lo que limita la planificacion de despliegues multilingues o de contexto largo.
- El despliegue requiere versiones muy especificas de vLLM, transformers, compressed-tensors y flashinfer, lo que puede complicar la integracion en entornos existentes.
- El modelo esta pensado para inferencia con `--language-model-only` en el ejemplo de vLLM, lo que sugiere que el modo multimodal puede requerir configuracion adicional no documentada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/intel-ai/Qwen3.8-Flash-Next-MXFP8-CT-AutoRound
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-Flash-Next
- Repositorio AutoRound: https://github.com/intel/auto-round
- Intel Neural Compressor: https://github.com/intel/neural-compressor
- Paper de AutoRound: https://arxiv.org/abs/2309.05516
- Indice de wheels de vLLM usado en las instrucciones: https://wheels.vllm.ai/41848caa63b131f931618055d3ece0b487ce8edb/cu130
- Licencia: LICENSE (referenciada en la model card, no se proporciona URL directa)
