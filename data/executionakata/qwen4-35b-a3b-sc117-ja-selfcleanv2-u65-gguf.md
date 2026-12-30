# executionakata/Qwen4-35B-A3B-SC117-JA-SelfCleanV2-u65-GGUF

## Resumen

Qwen4-35B-A3B-SC117-JA-SelfCleanV2-u65-GGUF es una cuantizacion GGUF publicada por el usuario executionakata sobre el modelo base Qwen/Qwen4-35B-A3B, un transformer MoE de 35B parametros totales y 3B activos. La ficha corresponde a una variante derivada de la rama abliterated SC117 (SC117/Qwen4-35B-A3B-abliterated-UD-GGUF) a la que se ha integrado un LoRA en japones propio ("Self Clean v2", r=16, alpha=32, 1 epoca, 887 ejemplos de entrenamiento y 47 de validacion) con un multiplicador de 0,65.

El modelo resuelve un problema muy concreto: la fuga de caracteres chinos en salidas en japones desde checkpoints abliterated multilingues. Para ello el autor reescribe la matriz output.weight con una cabecera condicional en japones que pone a cero 53.510 filas, atenua o mantiene filas especificas segun el perfil y conserva intactos los tensores del MoE y la capa PLE del segundo shard. Se ofrecen dos perfiles ("Coding" y "Novel") por cada cuantizacion, con 5 cuantizaciones UD (desde UD-Q4_K_M hasta UD-Q8_K_XL).

Es relevante ahora porque es una de las primeras distribuciones listas para usar en llama.cpp, LM Studio y Ollama de un modelo de 35B MoE con salida en japones controlada a nivel de cabecera y sin fuga de zh, bajo licencia Apache-2.0 y con verificación de humo de las 10 configuraciones en llama-server.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con atencion y capas Gated DeltaNet (hibrida) |
| Parametros totales | 56.376.690.560 (segun metadatos del Hub); el nombre comercial indica 35B |
| Parametros activos | 3B (segun nombre "A3B"; no disponible el desglose exacto) |
| Longitud de contexto | No disponible en la ficha; la ventana efectiva depende del checkpoint base Qwen4-35B-A3B y de la configuracion de llama-server (el autor prueba con -c 4096 y -c 8192) |
| Tipos de cuantizacion | UD-Q4_K_M, UD-Q4_K_XL, UD-Q5_K_XL, UD-Q6_K_XL, UD-Q8_K_XL (output.weight en Q6_K o Q8_0 segun cuantizacion) |
| Idiomas soportados | Japones (ja) y ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (llama.cpp), shards de 2 ficheros por configuracion |

Tamaños de cada configuracion (2 ficheros por perfil):

| Cuantizacion | Tamano total | Output head |
|---|---:|---|
| UD-Q4_K_M | 35,18 GB | Q8_0 |
| UD-Q4_K_XL | 36,24 GB | Q6_K |
| UD-Q5_K_XL | 43,20 GB | Q8_0 |
| UD-Q6_K_XL | 52,21 GB | Q8_0 |
| UD-Q8_K_XL | 62,29 GB | Q8_0 |

## Arquitectura y entrenamiento

Parte de Qwen/Qwen4-35B-A3B, un MoE con mezcla de atencion estandar y capas Gated DeltaNet (arquitectura hibrida de tipo SSM-transformer). El checkpoint de partida es SC117/Qwen4-35B-A3B-abliterated-UD-GGUF, que es una version sin rechazo (abliterated) en 5 cuantizaciones UD. Sobre esa base, el autor entrena un LoRA en japones denominado Self Clean v2 con r=16, alpha=32, 1 epoca y un conjunto de 887 muestras de entrenamiento mas 47 de validacion, y lo fusiona a BF16 con multiplicador 0,65.

La innovacion principal es la reescritura condicional de la matriz output.weight (53.510 filas puestas a cero) usando un probe "Paired Loop-Invariant" (lp1) con AUROC 0,999991 y p95 para code_in_ja de 0,4194. El perfil Coding aplica 53.510 filas a cero mas 92.205 filas con atenuacion condicional en prosa inglesa y 102.605 filas de japones, codigo, Rust y tokens especiales preservadas. El perfil Novel aplica la misma puesta a cero mas 134.316 filas con un cierre de "escapes" tipo allowlist invertida y 60.494 filas de japones, abreviaturas coloquiales y tokens especiales intactas. Tras la fusion BF16, las 130 proyecciones de Attention y Gated DeltaNet se recodifican al tipo original de cada cuantizacion para restaurar la disposicion de 911 tensores del modelo base; los expertos MoE, capas auxiliares y PLE del segundo shard quedan identicos bit a bit al upstream. Los pesos se cuantizan con imatrix.

## Capacidades

- Generacion de texto en japones e ingles, con control explicito de fuga de caracteres chinos ("no-zh-leak").
- Escritura de codigo y razonamiento tecnico en japones (perfil Coding).
- Escritura creativa, novela, dialogo y roleplay en japones (perfil Novel).
- Modo thinking (etiquetas think) heredado de Qwen4-35B-A3B; el autor recomienda sampling: temperature 1.0, top_p 0.95, top_k 20, min_p 0.0, presence_penalty 0.0, repeat_penalty 1.0.
- Soporte de tool calling / function calling via plantilla jinja en llama-server (no se detalla en la ficha; disponible en el modelo base Qwen4-35B-A3B y activado con --jinja en los comandos del autor).
- Capacidad de vision opcional mediante proyector mmproj no modificado tomado de unsloth/Qwen4-35B-A3B-GGUF.
- Compatible con endpoints compatibles OpenAI (tag "endpoints_compatible") y con llama.cpp, LM Studio y Ollama.
- Capacidades de agente y razonamiento multi-paso propias del modelo base Qwen4-35B-A3B (no verificadas en la ficha).

## Casos de uso

- Asistencia a la programacion en japones con mezcla de ingles tecnico: el perfil Coding preserva codigo, Rust y tokens especiales mientras elimina caracteres zh; util para asistentes integrados en macOS o Windows con LM Studio.
- Escritura de novela y ficcion en japones: el perfil Novel mantiene las frases naturales y abreviaturas coloquiales en ja sin que se cuelen terminos chinos; adecuado para pipelines de fiction writing.
- Chat y roleplay en japones sin refusals: la base abliterated permite conversaciones donde otros modelos filtran contenido; util en entornos donde se controla la salida en postproceso.
- Despliegue en workstation con GPU de 24 GB: con UD-Q4_K_M (35,18 GB en dos ficheros) y el comando del autor con --n-cpu-moe 40 y offload de per_layer_token_embd, cabe parcialmente en VRAM y usa CPU para expertos MoE.
- Servidor local de inferencia compatible OpenAI: llama-server con --jinja y --host permite exponer el modelo a aplicaciones tipo OpenCode sin desarrollos adicionales.
- Vocabulario y traduccion ingles-japones: con ja y en como idiomas declarados, el modelo sirve para tareas de reescritura y adaptacion terminologica cuando se require salida limpia en japones.
- Evaluacion de tecnicas de ablation y cuantizacion: la ficha incluye el script de recall de heads, los probes .npz y las tablas BAN, utiles para investigadores que estudian la degradacion de modelos abliterated.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

El autor si publica pruebas de humo cualitativas: con llama.cpp CUDA 13 backend 2.86.1 en llama-server, las 10 configuraciones (Coding y Novel en 5 cuantizaciones) fueron ejecutadas con prompt tecnico y prompt de prosa. Las 16 respuestas de UD-Q4_K_XL, UD-Q5_K_XL, UD-Q6_K_XL y UD-Q8_K_XL terminaron en stop, con todos los terminos solicitados y 0 flags de caracteres "extranjeros". Las dos configuraciones UD-Q4_K_M agotaron el limite de max_tokens=2048 con 0 caracteres en prosa; en la reejecucion con contexto 8192, Coding necesita 2200 tokens (seed 42) y Novel 2474 tokens (seed 42). En seed 202, Novel produjo una expresion coloquial considerada poco natural ("友人はいつも如此、") que el test automatico no detecto.

## Requisitos de hardware

- VRAM para inferencia: la cuantizacion mas pequeña (UD-Q4_K_M) ocupa 35,18 GB en disco en dos ficheros GGUF; con KV cache y overhead, ~40-44 GB de VRAM si todo va en GPU. Con --n-cpu-moe 40 y offload de per_layer_token_embd a CPU, la parte en GPU se reduce considerablemente (no se detalla el reparto exacto).
- GPUs recomendadas: H100 80 GB o A100 80 GB para todas las cuantizaciones en GPU. RTX 6000 Ada (48 GB) cubre UD-Q4_K_M y UD-Q4_K_XL. RTX 4090 (24 GB) solo con offload parcial de MoE a CPU.
- Cabe en consumer GPU: si, con offload de experten MoE a CPU mediante --n-cpu-moe (probado por el autor con GPU de 24-32 GB y flags -ngl 99 --n-cpu-moe 40 -ot per_layer_token_embd=CPU).
- Despliegue soportado: llama.cpp (llama-server, CUDA 13, backend 2.86.1 y superiores), LM Studio, Ollama, y variantes .strata mediante ficheros nativos del autor.
- Latencia y throughput estimados: no disponibles.
- El repo completo ocupa 343 GB; conviene descargar solo los dos ficheros de la cuantizacion y perfil deseados.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| executionakata/Qwen4-35B-A3B-SC117-JA-SelfCleanV2-u65-GGUF | 56,4 B (3 B activos) | No disponible | Apache-2.0 | GGUF (5 cuantizaciones × 2 perfiles) | Base abliterated, salida en japones con control de zh, perfil Coding y Novel |
| SC117/Qwen4-35B-A3B-abliterated-UD-GGUF | No disponible | No disponible | No disponible | GGUF UD | Base sin LoRA ja; presentaria fuga de caracteres zh segun el autor |
| executionakata/Qwen4-35B-A3B-JA-SelfCleanV2-u65-GGUF | No disponible | No disponible | Apache-2.0 | GGUF UD (9 cuantizaciones) | Version estandar no abliterated del mismo autor |
| unsloth/Qwen4-35B-A3B-GGUF | No disponible | No disponible | No disponible | GGUF | Version sin modificaciones, utilizada para el mmproj de vision |

## Limitaciones y advertencias

- Es un modelo abliterated: la supresion de rechazo aumenta el riesgo de contenido inapropiado y hace necesario revisar las salidas antes de exponerlo a usuarios finales.
- La reescritura de output.weight pone 53.510 filas a logit 0.0 (no a -inf), lo que obliga a configurar top_k=20 o min_p >= 0.01. Con top_k desactivado, esas filas pueden ser seleccionadas
- En UD-Q4_K_M la generacion "prosa" agoto el limite de tokens con 2.048 en la primera ejecucion; con 8.192 tokens la respuesta completa pero consumo 2.200-2.474 tokens de contexto/thinking, por lo que hay que dimensionar la ventana.
- El test de Novel en seed 202 dejo pasar una frase poco natural en japones; el test automatico no la detecto, asi que la calidad linguistica no es rigurosa.
- Sesgos linguisticos: modelo declarado para ja y en; comportamiento en otros idiomas puede degradarse notablemente tras la reescritura de la output weight.
- Riesgo de alucinacion tipico de un 35B MoE cuantizado; no hay benchmarks publicados que respalden calidad numerica.
- Contexto efectivo y soporte de tool calling no se documentan en la ficha; dependen del modelo base y de la plantilla jinja activada con --jinja.
- Requisito de almacenamiento elevado (343 GB en repo) y ausencia de cifras de throughput.
- El modelo tiene 0 likes y 9175 descargas a la fecha de la ficha, sin revision independiente publicada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/executionakata/Qwen4-35B-A3B-SC117-JA-SelfCleanV2-u65-GGUF
- Modelo base Qwen4-35B-A3B: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Base abliterated SC117: https://huggingface.co/SC117/Qwen4-35B-A3B-abliterated-UD-GGUF
- Toolkit de tokening y probes: https://github.com/executionakata/Qwen4-35B-A3B-ja-kit
- Version estandar: https://huggingface.co/executionakata/Qwen4-35B-A3B-JA-SelfCleanV2-u65-GGUF
- Version ligera GSQ-RCO SC117: https://huggingface.co/executionakata/Qwen4-35B-A3B-SC117-JA-SelfCleanV2-u65-GSQ-RCO-GGUF
- Version ligera GSQ-RCO estandar: https://huggingface.co/executionakata/Qwen4-35B-A3B-JA-SelfCleanV2-u65-GSQ-RCO-GGUF
- Version .strata estandar: https://huggingface.co/executionakata/Qwen4-35B-A3B-JA-SelfCleanV2-u65-Strata
- Version .strata SC117: https://huggingface.co/executionakata/Qwen4-35B-A3B-SC117-JA-SelfCleanV2-u65-Strata
- Version abliterated CHiPS: https://huggingface.co/executionakata/Qwen4-35B-A3B-CHiPS-JA-SelfCleanV2-u65-GGUF
- Kit de ficheros SUPPORT: https://huggingface.co/executionakata/Qwen4-35B-A3B-ja-kit
- Version Heretic-v2: https://huggingface.co/executionakata/Qwen4-35B-A3B-Heretic-v2-ja-chat-GGUF
- mmproj (vision) de referencia: https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF
