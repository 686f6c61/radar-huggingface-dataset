# IteraCompute/IteraCoder-9B-Adaptive-NVFP4

## Resumen

IteraCoder-9B-Adaptive-NVFP4 es la version cuantizada en NVFP4 de IteraCoder-9B-Adaptive, un modelo de lenguaje y vision orientado a programacion, agentes de software y tool calling, desarrollado por IteraCompute. El modelo parte de Qwen/Qwen3.5-9B como base y se afina en dos etapas mediante LoRA SFT y ORPO sobre el dataset IteraCoder-Adaptive-Agent-SFT-ORPO, incorporando un modo de razonamiento adaptativo que reduce el coste en tokens de las etiquetas think en tareas sencillas.

Esta variante concreta aplica una cuantizacion W4A16 en formato compressed-tensors nvfp4-pack-quantized, con group_size=16, escalas de bloque FP8-E4M3 y escalas globales compartidas en FP32. Solo se cuantizan 200 matrices lineales del tronco linguistico; el codificador visual, las puertas Gated-DeltaNet, los embeddings, las normas y las capas de decodificacion especulativa MTP se mantienen en BF16 nativo. El resultado reduce el peso de 17,98 GiB a 8,73 GiB (-51,5 %) con una SQNR media de reconstruccion de 20,470 dB.

La relevancia actual del modelo reside en que permite ejecutar un modelo de 9B con vision, tool calling y decodificacion especulativa en GPUs de consumo con 12 GB o mas de VRAM, siempre que sean arquitecturas Blackwell compatibles con NVFP4. Para GPUs Ampere, Ada o ROCm existe una variante gemela en MXFP4.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrido con atencion y Gated-DeltaNet, capas MTP de decodificacion especulativa y codificador visual (derivado de Qwen3.5) |
| Parametros totales | 9B (nominal, segun nombre del modelo; recuento sin verificar) |
| Parametros activos | no disponible (no es MoE segun la informacion disponible) |
| Longitud de contexto | 32.768 tokens (valor usado en el comando de despliegue vLLM; contexto nativo del modelo base no disponible) |
| Tipos de cuantizacion | NVFP4 W4A16, group_size=16, escalas de bloque FP8-E4M3 y escalas globales FP32; subsistemas protegidos en BF16 |
| Idiomas soportados | Ingles (en) y chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors con compressed-tensors (nvfp4-pack-quantized), 2 shards, 1.175 tensores, SHA256SUMS verificado |

## Arquitectura y entrenamiento

El modelo base IteraCoder-9B-Adaptive se construye sobre Qwen/Qwen3.5-9B, un transformer que combina capas de atencion con capas Gated-DeltaNet (mecanismo de estado recurrente con puertas de decaimiento) y un codificador visual para entrada image-text-to-text. Incorpora ademas capas mtp.* de decodificacion especulativa multitoken, que aceleran la generacion al proponer varios tokens por paso. El afinado se realizo en dos etapas: LoRA SFT seguido de ORPO, sobre el dataset IteraCoder-Adaptive-Agent-SFT-ORPO, orientado a tareas de agente, codigo y uso de herramientas. El entrenamiento introduce un comportamiento de razonamiento adaptativo que ajusta la longitud de las etiquetas think segun la dificultad de la tarea.

La cuantizacion NVFP4 se aplica exclusivamente a 200 matrices lineales del tronco linguistico (3,62 GiB), compartiendo escalas globales FP32 exactas entre operadores fusionados de vLLM como gate_up_proj, qkv_proj e in_proj_qkvz. Los 5,11 GiB restantes corresponden a subsistemas que se conservan en BF16: model.visual.*, mtp.*, embed_tokens, normas, in_proj_a/b de DeltaNet, conv1d, A_log y dt_bias. Esta preservacion selectiva busca mantener intactas las capacidades de vision, el control de las puertas recurrentes y la decodificacion especulativa, que son especialmente sensibles a la cuantizacion agresiva.

## Capacidades

- Generacion de texto y codigo en ingles y chino, con enfasis en tareas de programacion y reparacion de software (swe-agent).
- Razonamiento adaptativo con etiquetas think: el modelo modula la longitud del razonamiento segun la tarea, con una reduccion media del 9,5 % en tokens de pensamiento y del 22,4 % en tareas rapidas de un solo paso con herramientas o codigo.
- Tool calling y function calling nativos, con parser qwen3_xml para vLLM y soporte de eleccion automatica de herramienta.
- Capacidades de agente multi-paso y razonamiento encadenado orientadas a flujos de trabajo con herramientas.
- Entrada multimodal image-text-to-text mediante codificador visual conservado en BF16.
- Decodificacion especulativa multitoken (MTP) para reducir latencia de generacion.
- Multilingue limitado a ingles y chino.

## Casos de uso

- Agente de reparacion de software (SWE-agent): el modelo puede recibir un issue, inspeccionar el repositorio mediante tool calling y proponer parches; su entrenamiento especifico en tareas swe-agent y su contexto de 32.768 tokens lo hacen adecuado para recorrer varios ficheros en una misma sesion.
- Asistente de codigo en IDE: con 8,73 GiB de pesos y cabida en 12 GB de VRAM, puede desplegarse en una estacion de trabajo con RTX 5070 o superior para autocompletado, explicacion y refactorizacion en local, sin enviar codigo a la nube.
- Automatizacion de pipelines CI/CD: integrado via vLLM con --enable-auto-tool-choice, puede invocarse como paso de revision de pull requests o de generacion de pruebas, usando el parser qwen3_xml para estructurar las llamadas a herramientas.
- Agentes de atencion al cliente tecnica: la ventana de 32.768 tokens permite mantener conversaciones multi-turno con historial extenso y documentacion adjunta, y el modo de razonamiento adaptativo reduce la latencia en consultas simples.
- Procesamiento de documentacion con capturas de pantalla: al conservar el codificador visual en BF16, puede interpretar diagramas, errores en pantalla o interfaces para generar explicaciones o codigo de correccion.
- Despliegue de bajo coste en servidores Blackwell: con 8,73 GiB de pesos, una GPU B200 o RTX PRO 6000 puede alojar varias instancias concurrentes con amplio margen de cache KV para cargas de agentes.
- Generacion de codigo en produccion con latencia ajustada: la decodificacion especulativa MTP y la reduccion de tokens de razonamiento del 9,5 % permiten un throughput mayor por peticion en servicios interactivos.

## Benchmarks y rendimiento

| Metrica | IteraCoder-9B-Adaptive-NVFP4 | Qwen/Qwen3.5-9B (base) |
|---|---|---|
| Benchmark determinista de 36 tareas, Pass@1 (max_new_tokens=512) | 52,8 % | 52,8 % (+0,0 pp) |
| Sobrecoste medio de tokens think | -9,5 % global; -22,4 % en tareas rapidas | referencia |
| Latencia de completado por peticion unica | 0,97x (aprox. 3 % mas rapido) | 1,00x |
| SQNR media de reconstruccion lineal | 20,470 dB (min. 20,44 dB; RMSE relativo ~9,47 %) | no aplica |
| Tamano de pesos | 8,73 GiB (-51,5 %) | 17,98 GiB |

No se han publicado en la informacion disponible resultados de MMLU, HumanEval, GSM8K ni otros benchmarks estandar para esta variante cuantizada.

## Requisitos de hardware

- VRAM estimada: los pesos ocupan 8,73 GiB; con cache KV para 32.768 tokens se recomienda un minimo de 12 GB de VRAM, segun el propio autor.
- GPUs recomendadas: NVIDIA Blackwell (RTX 5060 Ti, 5070, 5080, 5090, RTX PRO 6000, B200/GB200), que soportan NVFP4 de forma nativa.
- GPUs no compatibles: en Ampere (RTX 30), Ada (RTX 40) o ROCm debe usarse la variante gemela IteraCoder-9B-Adaptive-MXFP4.
- Cabe en GPU de consumo: si, en RTX 5060 Ti de 16 GB o superiores de la familia Blackwell; en modelos con 12 GB el margen para cache KV es limitado.
- Despliegue: vLLM con --quantization compressed-tensors, --enable-auto-tool-choice, --tool-call-parser qwen3_xml, --reasoning-parser qwen3 y --max-model-len 32768. No se documentan opciones para llama.cpp u Ollama.
- Latencia y throughput: el autor reporta 0,97x de latencia frente al modelo base (aproximadamente un 3 % mas rapido) gracias a la reduccion de tokens de razonamiento; no se publican cifras absolutas de tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Notas |
|---|---|---|---|---|---|
| IteraCoder-9B-Adaptive-NVFP4 | 9B | 32.768 | NVFP4 W4A16 (8,73 GiB) | Apache 2.0 | Requiere Blackwell; vision y MTP en BF16 |
| IteraCoder-9B-Adaptive-MXFP4 | 9B | 32.768 | MXFP4 | Apache 2.0 | Variante gemela para Ampere, Ada y ROCm |
| IteraCoder-9B-Adaptive (BF16) | 9B | 32.768 | BF16 (17,98 GiB) | Apache 2.0 | Modelo padre sin cuantizar |
| Qwen/Qwen3.5-9B | 9B | no disponible | BF16 | no disponible en la informacion | Modelo base del afinado; mismo Pass@1 en el benchmark de 36 tareas |

## Limitaciones y advertencias

- La cuantizacion NVFP4 solo es compatible de forma nativa con GPUs Blackwell; en otras arquitecturas hay que recurrir a la variante MXFP4.
- La perdida de precision de la cuantizacion es medible: SQNR media de 20,470 dB y RMSE relativo de aproximadamente el 9,47 % en las matrices lineales cuantizadas, aunque el autor reporta paridad de Pass@1 con el modelo base.
- El soporte linguistico se limita a ingles y chino; no se garantiza un rendimiento adecuado en castellano.
- Riesgo de alucinacion inherente a los modelos de 9B en tareas de codigo y agentes, especialmente en razonamientos multi-paso largos; conviene validar las salidas con pruebas automatizadas.
- El benchmark reportado (36 tareas deterministas, Pass@1 del 52,8 %) es limitado y no cubre benchmarks estandar como MMLU o HumanEval, por lo que la evaluacion real en produccion puede diferir.
- Aunque la licencia es Apache 2.0, deben revisarse las condiciones del modelo base Qwen3.5-9B y del dataset de afinado antes de un uso comercial.
- El recuento de parametros figura como no verificado en la informacion disponible; el tamano nominal de 9B procede del nombre del modelo.

## Enlaces

- Hugging Face: https://huggingface.co/IteraCompute/IteraCoder-9B-Adaptive-NVFP4
- Modelo padre BF16: https://huggingface.co/IteraCompute/IteraCoder-9B-Adaptive
- Variante gemela MXFP4: https://huggingface.co/IteraCompute/IteraCoder-9B-Adaptive-MXFP4
- Modelo base Qwen3.5-9B: https://huggingface.co/Qwen/Qwen3.5-9B
- Dataset de afinado: https://huggingface.co/datasets/IteraCompute/IteraCoder-Adaptive-Agent-SFT-ORPO
- Coleccion de la familia IteraCoder: https://huggingface.co/collections/IteraCompute/iteracoder-adaptive-release-family-08b-2b-4b-6b18fca94c0b2c3f98c28deb
- Web de IteraCompute: https://iteracompute.com/
- Plataforma API: https://iteracompute.com/models/
- IteraBot Desktop: https://iteracompute.com/harness/
