# IteraCompute/IteraCoder-0.8B-Adaptive-NVFP4

## Resumen

IteraCoder-0.8B-Adaptive-NVFP4 es la version cuantizada a 4 bits en formato NVFP4 del modelo IteraCoder-0.8B-Adaptive, desarrollado por IteraCompute. Se trata de una cuantizacion W4A16 realizada con la libreria compressed-tensors sobre el checkpoint BF16 del modelo base, que a su vez es un fine-tune en dos etapas (LoRA SFT + ORPO) de Qwen/Qwen3.5-0.8B. El objetivo es reducir el peso en disco y memoria del modelo para facilitar su despliegue en GPUs de consumo con 8 GB o mas de VRAM sin renunciar a las capacidades de codigo, tool calling y razonamiento adaptativo del modelo original.

El modelo emplea una arquitectura hibrida basada en Qwen3.5, que combina atencion transformer con capas Gated-DeltaNet (state gates) y capas de decodificacion especulativa MTP. La cuantizacion NVFP4 aplica FP4 con grupo de tamano 16 y escalas de bloque FP8-E4M3 mas escalas globales FP32 compartidas para los operadores fusionados de vLLM, alcanzando un SQNR medio de reconstruccion de 20.476 dB. El resultado es un export de 0.96 GiB, un 40.9% menos que el BF16 original.

La relevancia de esta variante radica en que preserva el 100% de la precision BF16 nativa en subsistemas criticos (los 27 bloques del codificador visual, las puertas de estado de Gated-DeltaNet, los embeddings, las normas y las capas MTP), mientras comprime las 150 matrices lineales del backbone de lenguaje. Esto permite ejecutar un agente de codigo con tool use y razonamiento adaptativo en hardware Blackwell de gama consumer, manteniendo la ventana de contexto de 32.768 tokens.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Hibrida Qwen3.5 (transformer con capas Gated-DeltaNet y MTP), vision-language |
| Parametros totales | 873.438.784 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 32.768 tokens (segun comando de despliegue vLLM) |
| Tipos de cuantizacion | NVFP4 W4A16, group_size=16, escalas de bloque FP8-E4M3 + escalas globales FP32 compartidas; subsistemas criticos en BF16 |
| Idiomas soportados | en, zh |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (compressed-tensors, nvfp4-pack-quantized), 1 shard, 788 tensores |

## Arquitectura y entrenamiento

El modelo base IteraCoder-0.8B-Adaptive se construye sobre Qwen/Qwen3.5-0.8B mediante un pipeline de dos etapas: LoRA SFT seguido de ORPO, entrenado con el dataset IteraCompute/IteraCoder-Adaptive-Agent-SFT-ORPO. La arquitectura subyacente es hibrida: combina atencion transformer clasica con capas Gated-DeltaNet (con puertas de decaimiento de estado, `in_proj_a/b`, `conv1d`, `A_log` y `dt_bias`) y capas MTP para decodificacion especulativa. Incluye ademas un codificador visual de 27 bloques, lo que habilita la modalidad image-text-to-text.

La cuantizacion NVFP4 se aplica exclusivamente a las 150 matrices lineales del backbone de lenguaje (0.26 GiB), manteniendo en BF16 nativo los subsistemas sensibles (0.70 GiB): `model.visual.*`, `mtp.*`, `embed_tokens`, normas y componentes de Gated-DeltaNet. Las escalas globales FP32 se comparten entre operadores fusionados de vLLM (`gate_up_proj`, `qkv_proj`, `in_proj_qkvz`) para maximizar la eficiencia de los kernels. El checkpoint cuantizado se verifico con SHA256SUMS y presenta un SQNR medio de reconstruccion de 20.476 dB (minimo 20.44 dB, RMSE relativo ~9.47%).

## Capacidades

- Generacion de texto y codigo, con especializacion en tareas de programacion y agentes SWE.
- Razonamiento adaptativo con etiquetas think: el modelo ajusta la longitud de su cadena de razonamiento segun la tarea, con una reduccion media del 26.4% en tokens de razonamiento (32.8% en tareas rapidas de un solo paso).
- Tool calling / function calling, con soporte nativo en vLLM mediante parser `qwen3_xml` y modo auto tool choice.
- Razonamiento multi-paso y uso como agente (swe-agent, tool-use).
- Capacidades multimodales image-text-to-text gracias al codificador visual de 27 bloques preservado en BF16.
- Decodificacion especulativa mediante capas MTP para acelerar la generacion.
- Multilingue limitado a ingles y chino.
- Modo de razonamiento controlable mediante parser `qwen3` en vLLM.

## Casos de uso

- Agente de codigo en produccion: el modelo puede integrarse en pipelines de CI/CD como agente SWE que interpreta issues, propone parches y ejecuta tool calls, aprovechando su fine-tune sobre datos de agentes y su soporte nativo de function calling en vLLM.
- Asistente de programacion en IDE: con 32.768 tokens de contexto y razonamiento adaptativo, puede mantener conversaciones multi-turno sobre un repositorio y reducir la latencia en consultas rapidas al recortar la cadena de pensamiento.
- Automatizacion de atencion al cliente tecnica: gestiona conversaciones multi-turno con contexto largo y puede invocar herramientas externas (consulta de estado, creacion de tickets) mediante tool calling.
- Procesamiento de documentacion con imagenes: al conservar el codificador visual en BF16, puede extraer informacion de capturas, diagramas o documentacion escaneada y responder preguntas sobre ella.
- Despliegue en estaciones de trabajo con GPU consumer: al ocupar 0.96 GiB de pesos, cabe holgadamente en 8 GB de VRAM con espacio para cache KV, lo que permite ejecutarlo en RTX 5060 Ti, 5070, 5080 o 5090 para prototipado local de agentes.
- Servicio de inferencia de alto rendimiento en servidores Blackwell: con vLLM y NVFP4, se puede servir con alta concurrencia en B200/GB200 o RTX PRO 6000 para cargas de generacion de codigo y agentes.
- Analisis de codigo multilingue (en/zh): util para equipos con documentacion y bases de codigo en ingles y chino que necesiten resumen, revision o generacion de tests.

## Benchmarks y rendimiento

Los datos disponibles provienen del modelo base BF16 y de la evaluacion de cuantizacion, no de una evaluacion independiente del checkpoint NVFP4.

| Metrica | IteraCoder-0.8B-Adaptive (BF16) | Qwen/Qwen3.5-0.8B (base) |
|---|---|---|
| Benchmark determinista de 36 tareas, Pass@1 | 33.3% | 30.6% |
| Sobrecarga media de tokens think | -26.4% (vs base) | referencia |
| Sobrecarga de tokens think en tareas rapidas de tool/codigo | -32.8% | referencia |
| Aceleracion de latencia en peticion unica | 1.18x | referencia |

| Metrica de cuantizacion | Valor |
|---|---|
| SQNR medio de reconstruccion lineal | 20.476 dB (min 20.44 dB) |
| RMSE relativo | ~9.47% |
| Reduccion de tamano vs BF16 | -40.9% (1.63 GiB a 0.96 GiB) |

No se han publicado resultados de benchmarks especificos del checkpoint NVFP4 (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: los pesos ocupan 0.96 GiB; con cache KV para 32.768 tokens y overhead de runtime, cabe comodamente en 8 GB o mas de VRAM.
- GPU recomendadas: NVIDIA Blackwell (RTX 5060 Ti, 5070, 5080, 5090, RTX PRO 6000, B200/GB200) por el soporte nativo de NVFP4.
- Para GPUs Ampere/Ada (RTX 30/40-series) o AMD ROCm, el autor recomienda la variante hermana MXFP4 (IteraCoder-0.8B-Adaptive-MXFP4) con kernels Marlin.
- Cabe en GPU consumer: si, en toda la gama Blackwell con 8 GB o mas.
- Opciones de despliegue: vLLM con `--quantization compressed-tensors`, `--enable-auto-tool-choice`, `--tool-call-parser qwen3_xml`, `--reasoning-parser qwen3` y `--max-model-len 32768`.
- Latencia y throughput: el modelo base reporta 1.18x de aceleracion en latencia de peticion unica frente a Qwen3.5-0.8B gracias a la reduccion de tokens de razonamiento; no se proporcionan cifras absolutas de throughput para el checkpoint NVFP4.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Hardware objetivo |
|---|---|---|---|---|---|
| IteraCoder-0.8B-Adaptive-NVFP4 | 873 M | 32.768 | NVFP4 W4A16 | Apache 2.0 | Blackwell, 8 GB+ |
| IteraCoder-0.8B-Adaptive-MXFP4 | 873 M | 32.768 | MXFP4 | Apache 2.0 | Ampere/Ada, ROCm |
| IteraCoder-0.8B-Adaptive (BF16) | 873 M | 32.768 | BF16 | Apache 2.0 | GPU con suficiente VRAM |
| Qwen/Qwen3.5-0.8B | ~0.8 B | no disponible | BF16 | no disponible en la informacion | GPU generica |

La comparativa de rendimiento entre estas variantes se limita al Pass@1 del benchmark de 36 tareas (33.3% para el fine-tune frente a 30.6% del base) y a la reduccion de tamano de la cuantizacion. No se dispone de datos de benchmarks de terceros para comparar con otras familias de modelos de tamano similar.

## Limitaciones y advertencias

- Idiomas limitados a ingles y chino; el rendimiento en castellano no esta documentado y probablemente sea inferior.
- Riesgo de alucinacion inherente a modelos de 0.8 B de parametros, especialmente en tareas de razonamiento complejo o contextos largos.
- La cuantizacion NVFP4 introduce un error de reconstruccion (SQNR 20.476 dB, RMSE relativo ~9.47%) que puede degradar ligeramente tareas sensibles a precision numerica; no hay evaluacion publicada del impacto exacto en benchmarks del checkpoint cuantizado.
- Requiere hardware Blackwell para aprovechar los kernels NVFP4; en Ampere/Ada o ROCm debe usarse la variante MXFP4.
- El modo de razonamiento adaptativo depende de parsers especificos de vLLM (`qwen3`); otros runtimes pueden no interpretar correctamente las etiquetas think.
- Licencia Apache 2.0 permite uso comercial, pero se recomienda verificar las condiciones del modelo base Qwen3.5 subyacente.
- Modelo con 0 descargas y 1 like en el momento de la consulta: ecosistema y validacion comunitaria practicamente inexistentes.

## Enlaces

- Hugging Face: https://huggingface.co/IteraCompute/IteraCoder-0.8B-Adaptive-NVFP4
- Modelo base BF16: https://huggingface.co/IteraCompute/IteraCoder-0.8B-Adaptive
- Variante MXFP4: https://huggingface.co/IteraCompute/IteraCoder-0.8B-Adaptive-MXFP4
- Dataset de entrenamiento: https://huggingface.co/datasets/IteraCompute/IteraCoder-Adaptive-Agent-SFT-ORPO
- Modelo Qwen3.5-0.8B: https://huggingface.co/Qwen/Qwen3.5-0.8B
- Repositorio GitHub de entrenamiento y cuantizacion: https://github.com/IteraCompute/iteracoder-4b-adaptive
- Sitio web de IteraCompute: https://iteracompute.com/
