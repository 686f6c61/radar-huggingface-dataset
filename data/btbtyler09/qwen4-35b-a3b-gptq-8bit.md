# btbtyler09/Qwen4-35B-A3B-GPTQ-8bit

## Resumen

Qwen4-35B-A3B-GPTQ-8bit es una cuantizacion GPTQ de 8 bits del modelo multimodal Qwen/Qwen4-35B-A3B, un Mixture-of-Experts (MoE) de aproximadamente 35 mil millones de parametros que activa unos 3 mil millones por token. La cuantizacion la ha realizado el usuario btbtyler09 y se distribuye con licencia Apache 2.0, heredada del modelo base desarrollado por el equipo Qwen (Alibaba). El modelo procesa texto e imagen (pipeline image-text-to-text) y esta pensado para servir en vLLM, en particular sobre GPUs AMD Instinct MI100 mediante un fork especifico.

La relevancia de esta version radica en que reduce el peso en disco de 114 GB (BF16) a 84 GB manteniendo una calidad practicamente identica: la perplejidad varia menos de un 0,2% en los conjuntos de prueba reportados y el GSM8K 8-shot alcanza el 89,6%. La reduccion es menor de lo habitual porque la tabla de embeddings n-gram de aproximadamente 41 GB se mantiene en BF16, al igual que el codificador de vision, el modulo MTP y las capas de atencion lineal.

El modelo base combina 40 capas con un patron 3:1 de atencion lineal y atencion completa, 256 expertos por capa mas un experto compartido, y soporta tool calling y parsing de razonamiento mediante los parsers `qwen4` de vLLM. Es una opcion interesante para despliegues multimodales con contexto largo (hasta 65.536 tokens en la configuracion de referencia) en hardware AMD de generacion anterior.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen4MoeForConditionalGeneration (transformer MoE multimodal, texto + vision) |
| Parametros totales | 56.823.261.843 (segun safetensors); ~35B segun la model card |
| Parametros activos | ~3B por token (8 de 256 expertos por token) |
| Longitud de contexto | 65.536 tokens (configuracion usada en las pruebas de vLLM) |
| Tipos de cuantizacion | GPTQ INT8 (8 bits), grupo 32, simetrica, desc_act desactivado; componentes en BF16 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (compatible con transformers; servido con vLLM) |

## Arquitectura y entrenamiento

El modelo base es un transformer MoE multimodal con 40 capas que alternan atencion lineal y atencion completa en un patron 3:1 (30 capas de atencion lineal y 10 de atencion completa). Cada capa contiene 256 expertos mas un experto compartido, y enrutamiento top-8 por token, lo que resulta en unos 3B parametros activos sobre un total de aproximadamente 35B. Incluye un codificador de vision, un modulo MTP (Multi-Token Prediction) de una capa para decodificacion especulativa y una tabla de embeddings n-gram de gran tamano (unos 41 GB en BF16).

La cuantizacion GPTQ se aplico con GPTQModel v7.15.0 sobre 2.048 muestras de calibracion mezclando evol-codealpaca-v1 (codigo) y C4 (texto general). Se cuantizaron a INT8 los expertos MoE (30.720 modulos), los expertos compartidos (120 modulos) y las proyecciones de atencion completa (40 modulos); el resto (atencion lineal, embeddings n-gram, vision, MTP, router, LM head y normas) permanece en BF16. Se uso true_sequential, act_group_aware, damping 0,05 y busqueda de clipping MSE de 2,0. Para 2.178 de 30.880 modulos (aproximadamente el 7,1%) con baja cobertura de calibracion se aplico un failsafe RTN. Los pesos de atencion lineal se cuantizaron durante la calibracion y despues se restauraron a BF16. No se dispone de informacion sobre el dataset de preentrenamiento del modelo base ni sobre fases de RLHF o DPO.

## Capacidades

- Generacion de texto y razonamiento multi-paso, con soporte de modo de razonamiento (reasoning parser `qwen4` en vLLM).
- Comprension de imagenes (pipeline image-text-to-text) mediante codificador de vision en BF16.
- Tool calling / function calling nativo, con parser `qwen4` en vLLM (`--enable-auto-tool-choice`).
- Razonamiento matematico: 89,6% en GSM8K 8-shot greedy.
- Generacion de codigo, respaldada por calibracion con datos de codigo y perplejidad de 2,2853 en el conjunto de codigo.
- Contexto largo de hasta 65.536 tokens, util para documentos extensos o conversaciones multi-turno.
- Decodificacion especulativa mediante modulo MTP (Multi-Token Prediction).
- Capacidades multilingues: no disponible (no se especifican idiomas en la informacion).

## Casos de uso

- Atencion al cliente multimodal: el modelo puede procesar capturas de pantalla o fotos enviadas por el usuario junto con texto y mantener conversaciones multi-turno gracias a su ventana de 65.536 tokens.
- Analisis de documentos e imagenes tecnicas: extraccion de informacion de manuales, diagramas o facturas combinando vision y contexto largo en una sola pasada.
- Asistentes de codigo en produccion: el soporte de tool calling y el 89,6% en GSM8K lo hacen adecuado para pipelines que requieren ejecutar funciones y resolver tareas de logica; se integra en vLLM con parsers dedicados.
- Agentes autonomos multi-paso: el modo de razonamiento y el parser `qwen4` permiten separar el razonamiento de la respuesta final en flujos agenticos con llamadas a herramientas.
- Despliegue en infraestructura AMD existente: al funcionar sobre 4x MI100 con tensor parallel 4, es una opcion para organizaciones con GPUs AMD Instinct que quieran servir un MoE multimodal sin migrar a NVIDIA.
- Generacion aumentada por recuperacion (RAG) sobre corpus extensos: la ventana de 65.536 tokens permite inyectar muchos fragmentos recuperados sin truncar.
- Prototipado e investigacion: al ser una cuantizacion de 8 bits con perdida minima de calidad (<0,2% de perplejidad), sirve para experimentar con un MoE multimodal de 35B en hardware mas modesto que el BF16 original.

## Benchmarks y rendimiento

Datos reportados por el autor, ejecutados con vLLM sobre 4x AMD Instinct MI100 (tensor parallel 4), una peticion a la vez:

| Prueba | BF16 | GPTQ 8-bit | Cambio |
|---|---|---|---|
| Perplejidad wikitext-2 (64 ventanas x 2048 tokens) | 6,6201 | 6,6173 | -0,04% |
| Perplejidad codigo (32 ventanas x 2048 tokens) | 2,2884 | 2,2853 | -0,14% |
| Perplejidad wikitext-2 largo (8 ventanas x 4096 tokens) | 5,5160 | 5,5067 | -0,17% |
| GSM8K, 8-shot, greedy (500 preguntas) | no disponible | 89,6% | no disponible |
| Coincidencia top-1 con BF16 (wikitext-2) | - | 94,3% | - |
| Coincidencia top-1 con BF16 (codigo) | - | 98,0% | - |
| Coincidencia top-1 con BF16 (largo) | - | 94,3% | - |

No se han publicado resultados de MMLU, HumanEval ni otros benchmarks estandar en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el repo pesa 84,3 GB; con `--gpu-memory-utilization 0.90` y tensor parallel 4 sobre MI100, cada GPU asume una fraccion de los pesos mas la cache KV.
- La tabla de embeddings n-gram (unos 41 GB en BF16) se mantiene en memoria de host fijada (pinned), aproximadamente 9,5 GiB por GPU; se recomienda planificar unos 100 GB de RAM de host para un servidor de 4 GPUs.
- GPUs probadas: 4x AMD Instinct MI100 (gfx908) con tensor parallel 4. No hay datos de despliegue en NVIDIA (A100, H100, RTX 4090) en la informacion disponible.
- No cabe en una GPU de consumo individual: el peso total de 84 GB supera la VRAM de cualquier RTX consumer actual.
- Opciones de despliegue: vLLM (fork especifico para MI100 gfx908; la imagen publica para Qwen4 esta en desarrollo). No se confirma soporte en llama.cpp, Ollama ni TGI.
- Configuracion recomendada de vLLM: `--dtype bfloat16`, `--attention-backend TRITON_ATTN` (obligatorio en MI100; la eleccion automatica es unas 10 veces mas lenta), `--enforce-eager`, `--max-model-len 65536`, `--max-num-batched-tokens 8192`, `--trust-remote-code`, `--enable-auto-tool-choice --tool-call-parser qwen4`, `--reasoning-parser qwen4`.
- Latencia y throughput: no disponibles (las pruebas se hicieron con una sola peticion a la vez).

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Licencia | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-GPTQ-8bit (este) | ~35B (56,8B en safetensors) | ~3B | 65.536 | Apache 2.0 | Cuantizacion INT8, vision, MTP; probado en 4x MI100 |
| Qwen/Qwen4-35B-A3B (BF16) | ~35B | ~3B | no disponible | Apache 2.0 | Modelo base sin cuantizar, 114 GB |
| Alternativas de la misma categoria | no disponible | no disponible | no disponible | no disponible | No se dispone de datos de otros modelos comparables en la informacion |

No se dispone de informacion sobre otros modelos comparables (por ejemplo, otros MoE multimodales de tamano similar) en la documentacion proporcionada.

## Limitaciones y advertencias

- La cuantizacion introduce una divergencia top-1 de hasta el 5,7% respecto a BF16 (wikitext-2), aunque la perplejidad apenas cambia.
- El 7,1% de los modulos MoE (2.178 de 30.880) se cuantizaron con failsafe RTN por baja cobertura de calibracion, lo que puede degradar la calidad en dominios poco representados en el dataset de calibracion (codigo y C4).
- El despliegue esta atado a un fork de vLLM para AMD MI100; la imagen publica para Qwen4 esta en desarrollo, lo que limita la portabilidad.
- Requiere `--enforce-eager` y `--attention-backend TRITON_ATTN` en MI100; la eleccion automatica de backend es aproximadamente 10 veces mas lenta.
- El modelo hereda los sesgos y riesgos de alucinacion del modelo base, no evaluados en la informacion disponible.
- Idiomas soportados no especificados; no se garantiza cobertura multilingue.
- El gran consumo de RAM de host (unos 100 GB para 4 GPUs) puede ser un cuello de botella en servidores con poca memoria.
- Licencia Apache 2.0 permite uso comercial, pero conviene verificar los terminos del modelo base y de los datos de calibracion.
- No hay resultados de benchmarks estandar (MMLU, HumanEval) que permitan una evaluacion independiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/btbtyler09/Qwen4-35B-A3B-GPTQ-8bit
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Licencia del modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B/blob/main/LICENSE
- GPTQModel: https://github.com/modelcloud/gptqmodel
- Perfil del autor de la cuantizacion: https://huggingface.co/btbtyler09
