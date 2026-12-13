# gizai/Qwen4-35B-A3B-gizw

## Resumen

Qwen4-35B-A3B-gizw es una distribucion cuantizada del modelo multimodal Qwen4-35B-A3B de Alibaba Qwen, empaquetada por gizai en el formato propietario gizw (Gizlang Weights Format). El modelo base es un transformer de tipo mezcla de expertos (MoE) con 35.000 millones de parametros totales y 3.000 millones activos por token, orientado a tareas de imagen-texto-a-texto, razonamiento, codigo y tool calling. Esta version concreta pesa 34,15 GB en su rama `fp4` (la principal) y 49,79 GB en la rama `fp8`.

La particularidad de este paquete no es el modelo en si, sino el ecosistema de inferencia que lo acompana: el binario `giz` de Gizlang, que promete servir el modelo en GPUs desde 8 GB de VRAM hasta configuraciones multi-GPU, con decodificacion especulativa integrada (borradores DFlash 2 y MTP nativo de Qwen4) y un guardia de script para evitar fugas de caracteres chinos en respuestas en otros idiomas. El paquete incluye endpoints compatibles con OpenAI, Anthropic (Claude Code) y MCP.

Es relevante ahora porque demuestra una tendencia creciente: checkpoints empaquetados con su propio runtime, que no cargan en vLLM, Transformers ni llama.cpp, y que por tanto obligan a evaluar no solo el modelo sino tambien la cadena de herramientas. La licencia de los pesos es Apache-2.0, pero el motor `@giz/llm` es de codigo cerrado (aunque gratuito en las versiones actuales).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mezcla de expertos) multimodal, segun tags del repo (`qwen4_moe`) |
| Parametros totales | 35.000 millones (nominal); 20.212.075.520 segun safetensors reales del repo |
| Parametros activos | 3.000 millones por token |
| Longitud de contexto | Hasta 262K tokens (segun model card, en H100); 77K verificados en prueba NIAH |
| Tipos de cuantizacion | FP4 (E2M1 + escalas de bloque E4M3) en rama `main`; FP8 E4M3 en rama `fp8`; KV cache seleccionable en 16, 8, 4, 2 y nv4 bits |
| Idiomas soportados | Ingles, chino, coreano, japones y multilingue (segun tags) |
| Licencia | Apache-2.0 para los pesos; `@giz/llm` con GizInfer Free License (codigo cerrado, uso gratuito) |
| Formato de pesos | gizw safetensors (formato propietario de Gizlang); no compatible con vLLM, Transformers ni llama.cpp |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer de mezcla de expertos con 35.000 millones de parametros totales y 3.000 millones activos por token, lo que sitúa su coste computacional por token en el orden de un modelo denso de 3B. La model card del paquete gizw no detalla la composicion del dataset de entrenamiento, el numero de tokens vistos ni si hubo fases de RLHF o DPO; esa informacion corresponderia a la model card original de Qwen, no incluida en la informacion disponible.

La innovacion tecnica destacable de este paquete es la infraestructura de inferencia: incluye dos borradores de decodificacion especulativa sin perdida, DFlash 2 (396 MB) y el MTP nativo de Qwen4 (503 MB, activable con `--draft mtp`), ademas de un modo autoregresivo puro (`--drafts 0`) y un modo de drafting por recuperacion de contexto. Tambien incorpora un pool de KV cache paginado compartido con reutilizacion de prefijos en RAM y disco, y una gestion automatica de VRAM/RAM que permite ejecutar el modelo en GPUs de 8 GB mediante offload. El formato gizw usa valores E2M1 con escalas de bloque E4M3 en un orden de carriles propio, con una escala por fila, lo que lo hace incompatible con los cargadores estandar.

## Capacidades

- Generacion de texto y razonamiento multi-paso, incluyendo modo de pensamiento (etiquetas think).
- Entrada multimodal de imagen y video multi-fotograma bajo demanda (pipeline image-text-to-text).
- Tool calling y function calling, con endpoints compatibles con OpenAI y Anthropic (Claude Code).
- Soporte de agentes mediante MCP (Model Context Protocol).
- Capacidades multilingues en ingles, chino, coreano, japones y otros idiomas.
- Guardia de script (`--script-guard`, activado por defecto) que previene fugas de caracteres chinos en respuestas en otros idiomas, preservando kanji, hanja entre parentesis y bloques de codigo.
- Informe de capacidades via `/v1/models` y monitorizacion local en `/monitor`.
- Conversion de finetunes propios en formato HF o GGUF de Qwen4 mediante `giz llm convert`.
- Descarga y ejecucion sin telemetria ni cuenta de usuario.

## Casos de uso

- Asistente de codigo en local con privacidad total: el paquete se sirve sin telemetria y con endpoints compatibles con OpenAI, por lo que puede conectarse a extensiones de editor o a Claude Code apuntando a `localhost:8000`, manteniendo el codigo del usuario fuera de servicios en la nube.
- Atencion al cliente multilingue: el modelo cubre ingles, chino, coreano y japones, y el guardia de script evita que se cuelen caracteres chinos en respuestas en otros idiomas, un fallo tipico en modelos entrenados mayoritariamente en chino.
- Procesamiento de documentos con imagenes: al aceptar entrada image-text-to-text, puede extraer y razonar sobre capturas, formularios escaneados o diagramas, combinando vision con tool calling para consultar APIs externas.
- Agentes autonomos con MCP: la exposicion de endpoints MCP permite integrar el modelo como cerebro de agentes que invocan herramientas locales (sistemas de ficheros, bases de datos, navegadores) sin salir de la maquina.
- Despliegue en hardware modesto: con 8 GB de VRAM (RTX 4060 Laptop) y la configuracion `--slots 2 --context 8192 --kv 4 --rows 512 --reserve 0`, sirve para prototipado y demos en portatiles, algo impensable para un modelo de 35B en cuantizacion convencional.
- Servicio de alta concurrencia en una sola GPU: en una RTX 5090 con `--slots 64 --kv 8` alcanza 9.170 tok/s agregados a 32 peticiones concurrentes, adecuado para entornos de desarrollo de equipo o pequeños servicios internos.
- Analisis de video multi-fotograma: para resumenes de reuniones grabadas o inspeccion de secuencias, el modelo acepta multiples fotogramas como entrada junto con instrucciones textuales.

## Benchmarks y rendimiento

Los unicos datos de rendimiento publicados en la informacion disponible son de velocidad de inferencia (GizBench), no de calidad en tareas estandar (MMLU, HumanEval, GSM8K, etc.):

| Metrica | Valor | Hardware |
|---|---|---|
| Throughput individual | 439,1 tok/s | RTX 5090 |
| Throughput a 32 peticiones concurrentes | 9.170 tok/s | RTX 5090 |
| Throughput en portatil | 114,5 tok/s | RTX 4060 Laptop 8 GB |
| NIAH 77K en caliente | 251 ms | No especificado |
| Contexto maximo verificado | 262K | H100 |

La model card indica que estas cifras se comparan con Basalt, llama.cpp, vLLM, SGLang, Strata y MLX, pero no se incluyen los valores de esos competidores en la informacion proporcionada. No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM: el paquete `fp4` ocupa 34,15 GB en disco y esta pensado para GPUs de 8 a 32 GB o mas mediante gestion automatica de VRAM/RAM; la rama `fp8` ocupa 49,79 GB y requiere GPUs de 48 a 96 GB.
- RAM del sistema: minimo 32 GB.
- GPUs recomendadas segun la model card: RTX 5090 (32 GB), RTX 4090 (24 GB), RTX 4070 Ti SUPER y RTX 5080 (16 GB), RTX 4060 Laptop (8 GB), AMD Strix Halo (ROCm UMA), Apple Silicon M4 Pro 48 GB (Metal), y configuraciones multi-GPU como 2 tarjetas de 16 GB.
- Cabe en GPU de consumo: si, desde una RTX 4060 Laptop de 8 GB con contexto reducido a 8192 tokens y KV en 4 bits.
- Opciones de despliegue: exclusivamente `giz serve` del toolchain Gizlang (instalable via script nativo, PowerShell o npm). No es compatible con vLLM, Transformers, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 114,5 tok/s en 8 GB, 439,1 tok/s en RTX 5090 individual y 9.170 tok/s a 32 concurrentes en la misma GPU; NIAH de 77K resuelto en 251 ms en caliente.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Licencia | Runtime |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-gizw (este) | 35B (20,2B en safetensors) | 3B | hasta 262K | Apache-2.0 (pesos) | gizw / Gizlang (cerrado) |
| Qwen4-35B-A3B original | 35B | 3B | no disponible en esta ficha | Apache-2.0 | vLLM, Transformers, llama.cpp |
| Alternativas MoE de tamano similar | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparacion mas directa es con el checkpoint original Qwen/Qwen4-35B-A3B: mismos pesos subyacentes, pero el original se carga en el ecosistema estandar (vLLM, Transformers, llama.cpp, Ollama) mientras que este paquete exige el runtime de Gizlang. No se dispone de datos de benchmarks de calidad para comparar el rendimiento efectivo entre ambos, ni de informacion sobre otros modelos MoE comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Incompatibilidad de formato: el checkpoint gizw no carga en vLLM, Transformers ni llama.cpp; `config.json` declara `quant_method: gizw`. Migrar a otro runtime requiere reconvertir desde el modelo base o desde un finetune en HF/GGUF.
- Dependencia de software cerrado: aunque los pesos y el CLI `giz` son Apache-2.0, el motor `@giz/llm` es de codigo cerrado. La licencia GizInfer Free es gratuita en las versiones actuales, pero no garantiza ese regimen a futuro.
- Discrepancia de parametros: la model card anuncia 35B, pero los safetensors reales suman 20.212.075.520 parametros. Conviene verificar el conteo efectivo antes de dimensionar infraestructura.
- Riesgo de fuga de script: el problema existe y el autor lo mitiga con `--script-guard`; si se desactiva, pueden aparecer caracteres chinos en respuestas en otros idiomas.
- Cobertura idiomatica limitada: los idiomas declarados son ingles, chino, coreano y japones; el castellano no figura entre los soportados explicitamente, por lo que la calidad en espanol no esta garantizada.
- Riesgo de alucinacion: no se han publicado evaluaciones de factualidad ni de tasas de alucinacion en la informacion disponible.
- Sesgos: no se documentan en la model card; al heredar los pesos del modelo base Qwen, arrastra los sesgos de su dataset de entrenamiento, no detallado aqui.
- Contexto efectivo condicionado al hardware: los 262K tokens solo se verifican en H100; en GPUs de consumo el contexto practico se reduce (por ejemplo, 8192 tokens en la configuracion para 8 GB).
- Madurez del ecosistema: el repo tiene 0 descargas y 0 likes en el momento de la consulta, y fue creado en diciembre de 2026; es un paquete reciente sin validacion comunitaria amplia.

## Enlaces

- Hugging Face: https://huggingface.co/gizai/Qwen4-35B-A3B-gizw
- Rama FP8: https://huggingface.co/gizai/Qwen4-35B-A3B-gizw/tree/fp8
- Repositorio Gizlang: https://github.com/gizai/gizlang
- Documentacion del formato gizw: https://gizstack.com/docs/platform/llm-formats#gizw-the-gizlang-weights-format
- Pagina de inferencia GizInfer: https://gizstack.com/inference
- Licencia GizInfer Free: https://gizstack.com/license#gizinfer
- Benchmarks GizBench: https://bench.gizstack.com/models/qwen4-35b-a3b
- Demo en video: https://youtu.be/SxB13uQ-HUg
- Instalador: https://gizstack.com/install
- Paquetes y verificacion offline: https://gizstack.com/packages
- Releases de Gizlang: https://github.com/gizai/gizlang/releases/latest
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
