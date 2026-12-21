# Beling86/Qwen4-35B-A3B-W8A8-INT8

## Resumen

Beling86/Qwen4-35B-A3B-W8A8-INT8 es una cuantizacion W8A8 INT8 del modelo MoE Qwen/Qwen4-35B-A3B, publicada por el usuario Beling86 sobre la libreria compressed-tensors. El objetivo es reducir el coste de memoria y acelerar la inferencia en GPUs Ampere (sm80) manteniendo una fidelidad alta frente al modelo en BF16: los pesos de los expertos de 36 de las 40 capas MoE se cuantizan a INT8, mientras que el resto de pesos (no expertos, hyper-connection y MTP) permanecen en BF16.

El modelo base es un transformer MoE de Qwen con 35B de parametros nominales y 3B activos por token, con soporte de contexto largo (hasta 262.144 tokens segun la configuracion de vLLM de la model card), decodificacion especulativa mediante MTP y una tabla PLE (parameter lookup embedding) de 38 GB en BF16. El repositorio ocupa 83,9 GB y los metadatos del Hub indican 56.376.690.595 parametros de pesos completos.

Es relevante porque permite desplegar un MoE de gran tamano en hardware Ampere con vLLM, con una perdida de fidelidad medida (KL medio de 0,0349 en el conjunto core y 0,0650 en contexto largo) y una tasa de acuerdo top-1 superior al 92 %. La torre de vision se ha eliminado, por lo que el modelo resultante es solo texto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (qwen4_moe), 40 capas MoE |
| Parametros totales | 56.376.690.595 (metadatos del Hub); 35B nominales en el nombre del modelo |
| Parametros activos | 3B (A3B) |
| Longitud de contexto | Hasta 262.144 tokens (configuracion de vLLM de la model card) |
| Tipos de cuantizacion | W8A8 INT8 (compressed-tensors) en 36 de 40 capas MoE; W8A16 disponible via humming; resto en BF16 |
| Idiomas soportados | Ingles, chino, multilingue |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria transformers, compatible con vLLM) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer con arquitectura Mixture-of-Experts: 40 capas MoE, de las cuales 36 estan cuantizadas a W8A8 INT8 en esta version y 4 (capas 0, 6, 7 y 22) se mantienen en BF16. Todos los pesos no expertos, los de hyper-connection y los de MTP (multi-token prediction) permanecen en BF16. La cuantizacion se ha realizado con compressed-tensors y esta orientada a hardware Ampere sm80.

El modelo incorpora decodificacion especulativa mediante MTP (la configuracion de vLLM usa 3 tokens especulativos con index_share_for_mtp_iteration), atencion con sparsity QSA activa en contexto largo, y una tabla PLE de 38 GB en BF16. La torre de vision del modelo base se ha eliminado, de modo que esta variante es exclusivamente de texto. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO en el modelo base.

## Capacidades

- Generacion de texto en ingles, chino y multilingue.
- Razonamiento multi-paso y modo de razonamiento (la configuracion de vLLM usa --reasoning-parser qwen4).
- Tool calling y function calling (--enable-auto-tool-choice y --tool-call-parser qwen4).
- Soporte de agentes y razonamiento multi-paso.
- Decodificacion especulativa con MTP para acelerar la generacion.
- Contexto largo de hasta 262.144 tokens con chunked prefill y prefix caching.
- Solo texto: la torre de vision ha sido eliminada respecto al modelo base.

## Casos de uso

- Atencion al cliente automatizada: el modelo gestiona conversaciones multi-turno con contexto de hasta 262.144 tokens, lo que permite mantener historiales largos y documentos de referencia en la misma ventana sin truncar.
- Generacion de codigo en produccion: al soportar tool calling y function calling con el parser qwen4, puede integrarse en pipelines de CI/CD para generar parches, ejecutar herramientas y validar cambios de forma automatica.
- Agentes autonomos multi-paso: la combinacion de modo de razonamiento, tool calling y MTP lo hace adecuado para tareas que requieren planificacion y ejecucion de acciones encadenadas.
- Analisis de documentos largos en ingles y chino: la ventana de 262.144 tokens permite resumir, extraer entidades y responder preguntas sobre contratos, informes o codigo extenso.
- Servicio de inferencia en hardware Ampere: la cuantizacion W8A8 INT8 esta disenada para GPUs sm80, lo que reduce el coste de despliegue frente al modelo en BF16.
- Asistentes de programacion con contexto de repositorio: el contexto largo y el soporte de tool calling permiten indexar y consultar ficheros de un proyecto completo.
- Traduccion y generacion multilingue: el soporte de ingles, chino y multilingue cubre casos de localizacion y atencion en varios idiomas.

## Benchmarks y rendimiento

Fidelidad de la cuantizacion frente a la referencia BF16 (KLD en FP32 sobre el vocabulario completo):

| Conjunto | Modo | Mean KL | Median KL | P99 KL | Top-1 agreement |
|---|---|---|---|---|---|
| Core held-out (48 x 512 = 24.528 posiciones) | W8A8 INT8 (triton) | 0,0349 | 0,00696 | 0,455 | 93,77 % |
| Core held-out (48 x 512 = 24.528 posiciones) | W8A16 (humming) | 0,0345 | 0,00658 | 0,448 | 93,83 % |
| Contexto largo (4 x 4096 = 16.380 posiciones, QSA activa) | W8A8 INT8 (triton) | 0,0650 | no disponible | no disponible | 92,23 % |
| Contexto largo (4 x 4096 = 16.380 posiciones, QSA activa) | W8A16 (humming) | 0,0567 | no disponible | no disponible | 92,80 % |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio ocupa 83,9 GB; la model card indica un total de 78 GB, de los cuales 38 GB corresponden a la tabla PLE en BF16. Con KV cache en fp8 y offload de disco de engram (--engram-config '{"disk_offload":true}'), el consumo en GPU se reduce respecto a cargar todo en memoria.
- GPU recomendadas: hardware Ampere (sm80), como A100 80 GB o A10G/A100 40 GB con offload. La cuantizacion esta optimizada explicitamente para sm80.
- Cabe en consumer GPU: no de forma completa; el tamano de pesos (78-83,9 GB) supera la VRAM de una RTX 4090 (24 GB) incluso con cuantizacion, por lo que requeriria offload a disco o CPU.
- Opciones de despliegue: vLLM (configuracion proporcionada en la model card con --trust-remote-code, --language-model-only, --dtype bfloat16, --kv-cache-dtype fp8, --max-model-len 262144, decodificacion especulativa MTP, prefix caching y chunked prefill). Tambien es compatible con transformers.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Beling86/Qwen4-35B-A3B-W8A8-INT8 | 56.376.690.595 (35B nominales, 3B activos) | Hasta 262.144 tokens | W8A8 INT8 (compressed-tensors) | Apache 2.0 | Hugging Face, 785 descargas |
| Qwen/Qwen4-35B-A3B (base) | 35B nominales, 3B activos | No disponible | BF16 | Apache 2.0 | Hugging Face |
| W8A16 (humming) del mismo modelo | 35B nominales, 3B activos | Hasta 262.144 tokens | W8A16 | Apache 2.0 | Variante descrita en la model card |

No se dispone de datos de benchmarks estandar para comparar el rendimiento frente a alternativas de la misma categoria.

## Limitaciones y advertencias

- La cuantizacion introduce perdida de fidelidad: KL medio de 0,0349 en el conjunto core y 0,0650 en contexto largo, con acuerdo top-1 del 93,77 % y 92,23 % respectivamente.
- Solo texto: la torre de vision del modelo base ha sido eliminada, por lo que no admite entradas de imagen pese a que el pipeline del Hub figure como text-generation.
- Riesgo de alucinacion: no se han publicado evaluaciones de alucinacion en la informacion disponible.
- Sesgos conocidos: no disponible.
- Idiomas: soporte declarado de ingles, chino y multilingue; no se detalla la cobertura del resto de idiomas.
- Licencia Apache 2.0: permite uso comercial, pero al ser un derivado de Qwen/Qwen4-35B-A3B conviene conservar la atribucion y las notas de licencia del modelo base.
- Requiere --trust-remote-code en vLLM, lo que implica ejecutar codigo remoto del repositorio.
- El despliegue necesita hardware Ampere (sm80) o superior y, por el tamano de pesos, offload de disco o CPU en configuraciones con menos de 80 GB de VRAM.

## Enlaces

- Hugging Face: https://huggingface.co/Beling86/Qwen4-35B-A3B-W8A8-INT8
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Libreria compressed-tensors: no disponible
- Paper, blog o demo adicionales: no disponible
