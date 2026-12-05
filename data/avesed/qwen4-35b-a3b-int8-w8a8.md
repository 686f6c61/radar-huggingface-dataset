# Avesed/Qwen4-35B-A3B-INT8-W8A8

## Resumen

Qwen4-35B-A3B-INT8-W8A8 es una cuantizacion INT8 de pesos y activaciones (W8A8) del modelo Qwen4-35B-A3B, un Mixture-of-Experts multimodal desarrollado por Alibaba Qwen y distribuido por el usuario Avesed. El modelo base emplea 256 expertos enrutados con top-8 mas un experto compartido, lo que da lugar a unos 3B de parametros activos por token sobre un total de 56.800 millones de parametros reales en safetensors. Combina 30 capas Gated DeltaNet con 10 capas de atencion QSA, hyper-connections, una tabla de embeddings n-gram de aproximadamente 20B parametros, una cabeza MTP y una torre de vision.

La relevancia de esta ficha reside en que ofrece una via de despliegue en precision casi BF16 con pesos de 8 bits, manteniendo la tabla n-gram en FP8 original y dejando intactos atencion, router, experto compartido y torre de vision. El resultado son 61,0 GB de repositorio, de los cuales 20,5 GB corresponden a la tabla n-gram, y 18,7 GiB de pesos por GPU en tensor parallel 2.

Esta pensado para entornos con suficiente memoria por tarjeta, ya que en GPUs de 24 GB el margen para KV cache es muy reducido y la variante INT4 resulta mas adecuada. La licencia es Apache 2.0 y el pipeline declarado es image-text-to-text, con soporte de ingles y chino.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE híbrida: 30 capas Gated DeltaNet + 10 capas QSA, hyper-connections, MTP head, vision tower |
| Parametros totales | 56.823.261.843 (56,8B) |
| Parametros activos | ~3B (256 expertos enrutados, top-8, mas experto compartido) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | INT8 W8A8 (pesos simetricos per-channel + activaciones dinamicas per-token), AWQ; tabla n-gram en FP8 |
| Idiomas soportados | en, zh |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors, compressed-tensors (int-quantized) |

## Arquitectura y entrenamiento

El modelo base es un transformer MoE con 256 expertos enrutados y top-8 mas un experto compartido, lo que produce aproximadamente 3B de parametros activos sobre 56,8B totales. La pila alterna 30 capas Gated DeltaNet (estado lineal) con 10 capas de atencion QSA e incorpora hyper-connections, una cabeza MTP para decodificacion especulativa y una torre de vision para entrada de imagen. Una parte significativa del presupuesto de parametros corresponde a una tabla de embeddings n-gram de unos 20B parametros, liberada en FP8.

Esta version concreta aplica cuantizacion AWQ con observador MSE sobre los FFN de los expertos enrutados, con pesos INT8 simetricos per-channel y activaciones INT8 dinamicas per-token. La busqueda AWQ fake-cuantiza las activaciones INT8. Se mantienen sin tocar la atencion QSA y su indexer, Gated DeltaNet, el experto compartido, el router, las hyper-connections, la cabeza MTP, la torre de vision, los embeddings y `lm_head`. La calibracion uso 400 muestras de chat (182k tokens) con codigo, chat en ingles, chino y matematicas. Las escalas de los expertos enrutados se pliegan exactamente en los pesos de mezcla de las hyper-connections.

## Capacidades

- Generacion de texto y razonamiento con modo thinking controlable desde el parser `qwen4` de vLLM.
- Procesamiento de imagen y texto (pipeline image-text-to-text) mediante torre de vision.
- Razonamiento matematico y resolucion de problemas multi-paso.
- Generacion de codigo y comprension de lenguaje tecnico.
- Capacidades multilingues limitadas a ingles y chino.
- Decodificacion especulativa mediante cabeza MTP (no evaluada en este checkpoint).
- Compatibilidad con servidor OpenAI en vLLM y ejecucion de expertos con activaciones INT8 reales (`TritonExperts [w=int8, a=int8]`).
- Soporte de tool calling y agentes: no disponible en la informacion proporcionada.

## Casos de uso

- Razonamiento matematico asistido: el modelo alcanza un 99,0% en GSM8K (200 muestras) con thinking activado, por lo que es adecuado para tutoria y verificacion de problemas aritmeticos en produccion.
- Asistencia tecnica en ingles y chino: al estar entrenado y calibrado en ambos idiomas, sirve para atencion al cliente bilingue con contexto de conversacion.
- Analisis de documentos con imagen: la torre de vision permite extraer informacion de capturas, diagramas o formularios combinando texto e imagen en la misma peticion.
- Generacion de codigo en pipelines internos: su rendimiento en MMLU-Pro (83,0%) y la calibracion con muestras de codigo lo hacen util para autocompletado y revision en repositorios.
- Despliegue en servidor con vLLM y API compatible con OpenAI: la configuracion TP2 sobre 2x RTX 3090 con 18,7 GiB por GPU permite servir el modelo en entornos con memoria suficiente.
- Evaluacion de calidad de cuantizacion: con una divergencia KL de 0,062 nats/token frente a BF16, es una opcion para comparar pipelines INT8 frente a BF16 sin perder fidelidad apreciable.
- Investigacion sobre arquitecturas hibridas: las capas Gated DeltaNet y QSA permiten estudiar el comportamiento de modelos con estado lineal combinado con atencion clasica.

## Benchmarks y rendimiento

Evaluacion realizada en 2x RTX 3090 con tensor parallel 2, vLLM sobre API OpenAI, thinking on, muestreo con temperatura 1,0, top-p 0,95 y top-k 20.

| Benchmark | Este modelo |
|---|---:|
| GSM8K (200) | 99,0% |
| MMLU-Pro (500) | 83,0% |
| KL a BF16, nats/token (acuerdo top-1) | 0,062 (93,7%) |

La KL se calcula sobre vocabulario completo en 280 muestras de chat retenidas (138k tokens). El autor indica que la version W8A16 obtiene 0,060, por lo que esta variante se situa en el suelo de perturbacion. La version INT4 obtiene 0,114 y midio lo mismo que BF16 en GPQA-Diamond. No se evaluaron la entrada de imagen ni la cabeza MTP con este checkpoint.

## Requisitos de hardware

- VRAM estimada: 18,7 GiB de pesos por GPU con tensor parallel 2; en 2 tarjetas de 24 GB quedan unos 55k tokens de KV cache con `--gpu-memory-utilization 0.95`.
- GPU recomendadas: tarjetas con mas de 24 GB por unidad para aprovechar la ventana de contexto; 2x RTX 3090 es el minimo medido por el autor, aunque con poco margen de KV.
- Cabe en consumer GPU: si, en configuracion TP2 sobre 2x RTX 3090 o superiores, con limitaciones de contexto.
- Opciones de despliegue: vLLM con soporte Qwen4 (main posterior a v0.35.0rc1 o imagen `vllm/vllm-openai:qwen4`), con `--tensor-parallel-size 2 --trust-remote-code --reasoning-parser qwen4`.
- Memoria de host: vLLM mantiene la tabla n-gram en RAM del host por defecto, unos 35 GB para el servidor.
- Throughput: aproximadamente 125 tok/s de decodificacion, similar a la variante INT4 en la misma configuracion.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Notas |
|---|---|---|---|---|---|
| Avesed/Qwen4-35B-A3B-INT8-W8A8 | 56,8B totales, ~3B activos | no disponible | INT8 W8A8 | apache-2.0 | KL 0,062, GSM8K 99,0%, MMLU-Pro 83,0% |
| Avesed/Qwen4-35B-A3B-INT4-W4A16 | 56,8B totales, ~3B activos | no disponible | INT4 W4A16 | apache-2.0 | KL 0,114, mejor encaje en 24 GB |
| Avesed/Qwen4-35B-A3B-INT4-W4A16-Engram-NVFP4 | 56,8B totales, ~3B activos | no disponible | INT4 W4A16 con tabla n-gram NVFP4 | apache-2.0 | Variante con tabla n-gram en NVFP4 |
| Qwen/Qwen4-35B-A3B (BF16) | 56,8B totales, ~3B activos | no disponible | BF16 | apache-2.0 | Referencia de calidad; KL 0 por definicion |

## Limitaciones y advertencias

- La evaluacion se limita a GSM8K y MMLU-Pro; no hay datos publicados de HumanEval, GPQA ni otros benchmarks en la informacion disponible.
- La entrada de imagen y la cabeza MTP no fueron evaluadas con este checkpoint, por lo que su comportamiento multimodal no esta verificado.
- Solo soporta ingles y chino; no se declaran otros idiomas.
- La licencia Apache 2.0 permite uso comercial, pero conviene revisar las condiciones del modelo base Qwen4-35B-A3B.
- En GPUs de 24 GB el margen de KV cache es muy reducido (~55k tokens), lo que limita contextos largos; para esos casos el autor recomienda la variante INT4.
- El servidor vLLM requiere unos 35 GB de RAM de host para mantener la tabla n-gram, lo que puede ser un cuello de botella en maquinas modestas.
- Riesgo de alucinacion y sesgos: no disponible en la informacion proporcionada.
- Requiere una version de vLLM con soporte Qwen4 (posterior a v0.35.0rc1 o imagen `vllm/vllm-openai:qwen4`); versiones anteriores no cargaran el modelo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Avesed/Qwen4-35B-A3B-INT8-W8A8
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Variante INT4-W4A16: https://huggingface.co/Avesed/Qwen4-35B-A3B-INT4-W4A16
- Variante INT4-W4A16 con tabla n-gram NVFP4: https://huggingface.co/Avesed/Qwen4-35B-A3B-INT4-W4A16-Engram-NVFP4
- PR de soporte Qwen4 en vLLM: https://github.com/vllm-project/vllm/pull/71659
