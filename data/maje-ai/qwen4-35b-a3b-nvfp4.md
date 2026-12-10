# Maje-AI/Qwen4-35B-A3B-NVFP4

## Resumen

Qwen4-35B-A3B-NVFP4 es una cuantizacion comunitaria del modelo Qwen/Qwen4-35B-A3B realizada por Maje-AI mediante NVIDIA Model Optimizer (ModelOpt) 0.48.0. Se trata de un modelo MoE multimodal (image-text-to-text) con 56.823 millones de parametros totales en el checkpoint, del cual solo se cuantizan los expertos enrutados (NVFP4 W4A4) y la tabla de embeddings n-gram PLE (FP8 E4M3), manteniendo el resto de tensores en BF16. El resultado es un checkpoint de 43,7 GiB frente a los aproximadamente 106 GB del original en BF16, una reduccion de aproximadamente 2,4x.

La relevancia de esta ficha radica en que el esquema de cuantizacion sigue el publicado por NVIDIA para el modelo hermano Qwen3.8-Flash-Next-NVFP4, lo que permite desplegar un modelo de 56.000 millones de parametros con contexto de hasta 1.048.576 tokens en hardware Blackwell de gama unica, como una DGX Spark con 121 GiB de memoria unificada. No es una release oficial de NVIDIA ni de Qwen, sino una cuantizacion de la comunidad.

El modelo conserva el pipeline image-text-to-text del original, incluye cabecera MTP para decodificacion especulativa y un parser de razonamiento qwen4, lo que lo hace apto para despliegues en vLLM con tool calling y modo thinking.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE transformer multimodal (image-text-to-text) con atencion/linear attention, shared experts, hyper-connections y PLE n-gram embedding |
| Parametros totales | 56.823.261.843 |
| Parametros activos | no disponible (el modelo base se denomina 35B-A3B; el checkpoint cuantizado no desglosa el numero activo) |
| Longitud de contexto | 1.048.576 tokens (configurado en el ejemplo de despliegue con `--max-model-len 1048576`) |
| Tipos de cuantizacion | NVFP4 W4A4 (expertos enrutados, group size 16), FP8 E4M3 (tabla PLE n-gram), BF16 (resto de tensores) |
| Idiomas soportados | no disponible (multilingue segun el modelo base; la model card menciona coreano, japones, chino y ruso en el filtro opcional) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors con checkpoint ModelOpt `MIXED_PRECISION`; libreria vLLM |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer MoE multimodal con atencion y linear attention, expertos compartidos, routers, hyper-connections y una tabla de embeddings n-gram PLE. La cuantizacion no altera la arquitectura: solo modifica la precision de los tensores de los expertos enrutados (57% de los parametros) y de la tabla PLE (36%, una tabla de lookup sin matmul). El resto de componentes (atencion, expertos compartidos, routers, hyper-connections, embeddings, `lm_head`, cabecera MTP y encoder de vision) permanecen en BF16.

El proceso de cuantizacion es PTQ con ModelOpt 0.48.0. Los pesos de los expertos usan escalas estaticas por bloque derivadas de una busqueda MSE con barrido de escalas FP8, sin dependencia de datos de calibracion. Las activaciones usan escalas de bloque FP8 por cada 16 elementos calculadas en tiempo de ejecucion, con una escala global FP32 estatica por tensor obtenida de una pasada de calibracion con 2.048 muestras en formato chat de 512 tokens cada una. La tabla PLE se cuantiza a FP8 E4M3 con una escala por tensor `amax / 448`, lo que produce un error RMS relativo del 2,64% (frente al 9,5% que daria NVFP4 en esa tabla). La cabecera MTP se copia sin cambios desde el BF16 original (actualizacion MTP de Qwen del 7 de diciembre de 2026). El tokenizer, la codificacion de chat (`encoding_qwen4.py`), `generation_config.json` y los ficheros del procesador son los originales de Qwen.

## Capacidades

- Generacion de texto y razonamiento multimodal image-text-to-text.
- Modo de razonamiento con parser dedicado (`--reasoning-parser qwen4`).
- Tool calling y function calling (`--enable-auto-tool-choice --tool-call-parser qwen4`).
- Decodificacion especulativa mediante cabecera MTP (`num_speculative_tokens` configurable, 3 en el ejemplo).
- Soporte de contexto largo de hasta 1.048.576 tokens con prefix caching.
- Capacidades multilingues heredadas del modelo base, con deriva ocasional en coreano hacia caracteres Han o cirilico.
- Filtro opcional `Maje_AI_Lexis.py` para restringir la salida a coreano (o desenmascarar japones, chino y ruso bajo peticion explicita).
- Procesamiento de imagen y texto combinados (vision encoder en BF16).

## Casos de uso

- Atencion al cliente automatizada: el modelo puede mantener conversaciones multi-turno con contexto de hasta 1.048.576 tokens, lo que permite incluir historiales completos, documentacion de producto y transcripciones sin truncar. El tool calling facilita la integracion con sistemas de ticketing y CRM.
- Generacion de codigo en produccion: con soporte de tool calling y parser qwen4, puede integrarse en pipelines de CI/CD para revision de parches, generacion de tests o explicacion de errores, manteniendo contexto de repositorio gracias a la ventana extendida.
- Analisis de documentos e imagenes: al ser image-text-to-text, permite extraer informacion de capturas, diagramas o documentos escaneados combinados con texto largo, util en backoffice y compliance.
- Asistentes de investigacion con contexto masivo: la ventana de 1M tokens y el prefix caching permiten cargar articulos, patentes o bases de conocimiento extensas y hacer preguntas de seguimiento sin reenviar el contexto.
- Despliegue en hardware unico Blackwell: la cuantizacion NVFP4 permite servir el modelo en una DGX Spark (121 GiB de memoria unificada) con KV cache FP8 de aproximadamente 3,0M tokens, habilitando servicios multiusuario con concurrencia de 2,9x a contexto de 1M.
- Servicios en coreano con control de script: el filtro opcional `Maje_AI_Lexis.py` permite forzar salidas solo en hangul para productos dirigidos a Corea, desenmascarando otros scripts solo cuando el usuario lo solicita explicitamente.
- Razonamiento agentico multi-paso: la combinacion de modo thinking, tool calling y decodificacion especulativa MTP lo hace adecuado para agentes que encadenan llamadas a herramientas con verificacion intermedia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: 43,7 GiB de pesos en el checkpoint NVFP4; el ejemplo probado usa `gpu-memory-utilization 0.80` sobre 121 GiB de memoria unificada.
- GPU recomendadas: NVIDIA Blackwell (la model card cita una DGX Spark GB10 con 121 GiB). El tag `blackwell` sugiere dependencia de esa generacion para NVFP4.
- Cabe en consumer GPU: no disponible para GPUs de consumo convencionales; el ejemplo validado es hardware Blackwell de memoria unificada.
- Opciones de despliegue: vLLM con imagen `vllm/vllm-openai:qwen4`, `--quantization modelopt`, `--trust-remote-code`, `--kv-cache-dtype fp8`, `--enable-prefix-caching`. El filtro opcional se activa con `--logits-processors Maje_AI_Lexis:MajeAILexisProcessor` o cargando `generation_config_ko.json` en transformers.
- Latencia y throughput: no disponibles. La KV cache en el setup probado alberga aproximadamente 3,0M tokens, lo que permite 2,9x de concurrencia a contexto de 1M.

## Comparativa con modelos similares

| Modelo | Parametros totales | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Maje-AI/Qwen4-35B-A3B-NVFP4 | 56.823.261.843 | 1.048.576 | NVFP4 + FP8 + BF16 | apache-2.0 | Hugging Face (48 descargas) |
| Qwen/Qwen4-35B-A3B (base) | no disponible | no disponible | BF16 (~106 GB) | apache-2.0 | Hugging Face |
| nvidia/Qwen3.8-Flash-Next-NVFP4 | no disponible | no disponible | NVFP4 (esquema de referencia) | no disponible | Hugging Face |

## Limitaciones y advertencias

- Es una cuantizacion comunitaria de Maje-AI, no una release oficial de NVIDIA ni de Qwen; no hay garantia de soporte ni validacion upstream.
- La cuantizacion NVFP4 introduce error numerico en los expertos enrutados y en la tabla PLE (2,64% RMS relativo en esta ultima); no se han publicado evaluaciones de degradacion de calidad.
- El modelo puede derivar en coreano hacia caracteres Han o cirilico a mitad de frase; el filtro `Maje_AI_Lexis.py` es opcional y esta desactivado por defecto.
- El filtro de script elimina 77.810 de 248.320 tokens del muestreo cuando esta activo, lo que puede afectar a respuestas que requieran esos caracteres si no se desenmascaran explicitamente.
- Dependencia de hardware Blackwell para NVFP4 y de la imagen `vllm/vllm-openai:qwen4`; no se documenta compatibilidad con otras GPUs.
- La KV cache no esta incluida en el checkpoint y debe configurarse en tiempo de ejecucion (`--kv-cache-dtype fp8` recomendado).
- No se han publicado benchmarks en la informacion disponible, por lo que no es posible comparar la calidad frente al modelo base BF16.
- Licencia apache-2.0 permite uso comercial, pero al ser una cuantizacion derivada conviene verificar los terminos del modelo base Qwen/Qwen4-35B-A3B.
- Riesgo de alucinacion no cuantificado en la informacion disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Maje-AI/Qwen4-35B-A3B-NVFP4
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Referencia de esquema de cuantizacion: https://huggingface.co/nvidia/Qwen3.8-Flash-Next-NVFP4
- NVIDIA Model Optimizer: https://github.com/NVIDIA/Model-Optimizer
