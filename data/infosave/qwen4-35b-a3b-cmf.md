# infosave/Qwen4-35B-A3B-cmf

## Resumen

Qwen4-35B-A3B-cmf es una cuantizacion del modelo Qwen4-35B-A3B de Alibaba Qwen, publicada por el usuario infosave en formato CMF para el motor de inferencia cortiq, escrito en Rust y sin dependencias de Python ni de frameworks de machine learning. El modelo original es un mixture-of-experts (MoE) de 35 000 millones de parametros totales con aproximadamente 3000 millones activos por token, una tabla de embeddings n-gram de 20 500 millones de parametros y una cabeza draft para prediccion multi-token. Esta ficha describe la version cuantizada, que es la que se distribuye en este repositorio.

La relevancia de esta publicacion es doble: por un lado, ofrece el modelo en tres archivos CMF independientes (q2tp, q4tp y q8_2f) que cubren desde un despliegue en tarjetas de 6-8 GB hasta un uso con mayor fidelidad numerica; por otro, demuestra un motor de inferencia alternativo a llama.cpp o vLLM, con soporte para CUDA, Vulkan, DX12 y Metal, y con un servidor compatible con la API de OpenAI. El repositorio ocupa 115,8 GB e incluye cabezas draft en archivos `.mtp.cmf` separados.

El modelo esta pensado para generacion de texto con razonamiento configurable en cuatro niveles (xhigh, high, low y off), tool calling y decodificacion especulativa mediante la cabeza draft. La licencia es Apache 2.0 y los idiomas declarados son ingles, ruso y chino.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (arquitectura Qwen4) con Gated DeltaNet, hyper-connections y tabla de embeddings n-gram |
| Parametros totales | 35 000 millones (modelo base) |
| Parametros activos | Aproximadamente 3000 millones por token |
| Longitud de contexto | 1 048 576 tokens configurados; 32 768 por defecto en el servidor (`CMF_MAX_SEQ`) |
| Tipos de cuantizacion | q2tp, q4tp y q8_2f (mezcla por capas: expertos, atencion, embeddings, `lm_head`, routers y normas en precisiones distintas) |
| Idiomas soportados | Ingles, ruso, chino |
| Licencia | Apache 2.0 |
| Formato de pesos | CMF (archivos `.cmf` y `.mtp.cmf` para la cabeza draft) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un mixture-of-experts sobre la arquitectura Qwen4, con 35 000 millones de parametros totales y unos 3000 millones activos por token. Incorpora una tabla de embeddings n-gram de 20 500 millones de parametros, una cabeza draft para prediccion multi-token y componentes Gated DeltaNet junto a hyper-connections. Los detalles sobre el dataset de entrenamiento, el numero de tokens y las tecnicas de alineacion (RLHF, DPO) del modelo original no estan disponibles en la informacion proporcionada.

La publicacion de infosave no reentrena el modelo, sino que lo cuantiza y lo empaqueta para cortiq. La cuantizacion es mixta y por capas: en q2tp, los `gate_proj`/`up_proj` de expertos estan en q2tp, sus `down_proj` y la tabla n-gram en q4tp, atencion, Gated DeltaNet, embeddings y `lm_head` en q8_2f, y hyper-connections, normas y routers en f16. La innovacion destacable es la decodificacion especulativa: la cabeza draft (`.mtp.cmf`) genera tres tokens por paso en decodificacion greedy. La fidelidad frente a un forward independiente en PyTorch f32 sobre los pesos bf16 originales se mide en KL medio: 0,04-0,06 para q8_2f, 0,09-0,13 para q4tp y 0,43-0,74 para q2tp, identica en CUDA, Vulkan y Metal.

## Capacidades

- Generacion de texto y razonamiento con cuatro niveles de esfuerzo configurables: `xhigh`, `high` (por defecto), `low` y `off`.
- Generacion de codigo: la model card incluye ejemplos de funciones Python (fusion de intervalos, palindromos) y el modelo se ha medido en tareas de escritura tras contexto de codigo.
- Tool calling y function calling a traves del parametro `tools` del endpoint `/v1/chat/completions`.
- Servidor compatible con la API de OpenAI (chat completions, completions, listado de modelos, health check y dashboard web).
- Decodificacion especulativa con cabeza draft para acelerar la generacion greedy.
- Capacidades multilingues en ingles, ruso y chino.
- Modo de respuesta directa (`--no-think` / `enable_thinking: false`) o con razonamiento segun nivel.
- Inferencia en GPU mediante CUDA, Vulkan, DX12 y Metal (a traves de wgpu).

## Casos de uso

- Asistente de codigo en local: el modelo puede generar funciones y explicar codigo con un contexto de hasta 1 048 576 tokens configurados, lo que permite adjuntar repositorios o documentacion extensa en una sola peticion.
- Servicio de chat con API compatible con OpenAI: `cortiq serve` expone el modelo en `/v1/chat/completions`, de modo que cualquier cliente OpenAI existente puede apuntar a `base_url` local sin cambios en el codigo.
- Despliegue en estaciones de trabajo con GPU de consumo: la cuantizacion q2tp cabe en tarjetas de 24 GB y funciona con 12, 8 y 6 GB dejando los expertos que no caben en memoria del sistema, lo que permite ejecutar un MoE de 35 000 millones en hardware asequible.
- Automatizacion con tool calling: el soporte de `tools` permite integrar el modelo en pipelines que consultan APIs, bases de datos o servicios internos, con el modelo decidiendo que funcion invocar.
- Razonamiento con coste controlado: los cuatro niveles de esfuerzo permiten usar `low` u `off` para tareas simples y `high` o `xhigh` para problemas que requieren cadena de razonamiento, ajustando latencia y consumo.
- Procesamiento de documentos largos en ruso o chino: el soporte declarado de estos idiomas y la ventana de contexto permiten resumir o extraer informacion de documentos extensos en esos idiomas.
- Prototipado en portatiles Apple Silicon: en un MacBook Air M4 de 24 GB el modelo q2tp corre en GPU via Metal a 8-10 tok/s, suficiente para pruebas y desarrollo sin servidor dedicado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. La model card unicamente proporciona mediciones de velocidad y fidelidad de la cuantizacion:

| Medicion | q2tp | q4tp | q8_2f |
|---|---|---|---|
| Decodificacion en NVIDIA L4 (CUDA) | 73-105 tok/s | 81-101 tok/s | no disponible |
| Lectura de prompt de 5288 tokens (CUDA) | 2,6 s | no disponible | no disponible |
| VRAM en L4 (CUDA) | 15,6 GB | no disponible | no disponible |
| Decodificacion en L4 (Vulkan) | 60-71 tok/s | no disponible | no disponible |
| Lectura de prompt de 5288 tokens (Vulkan) | 7,5 s | no disponible | no disponible |
| Decodificacion en CUDA con 12 GB | 71-86 tok/s | no disponible | no disponible |
| Decodificacion en CUDA con 8 GB | 57-60 tok/s | no disponible | no disponible |
| Decodificacion en CUDA con 6 GB | 28-30 tok/s | no disponible | no disponible |
| Decodificacion en Vulkan con 12 GB | 40-43 tok/s | no disponible | no disponible |
| Decodificacion en Vulkan con 8 GB | 22-24 tok/s | no disponible | no disponible |
| MacBook Air M4 (Metal) | 8-10 tok/s | no disponible | no disponible |
| KL medio frente a f32 | 0,43-0,74 | 0,09-0,13 | 0,04-0,06 |

Como referencia comparativa, la model card indica que Qwen3.6-35B-A3B en q4tp, ejecutado de la misma forma en la misma L4, decodifica a 72-88 tok/s, lee un prompt de esa longitud en 3,7 s y ocupa 19,0 GB.

## Requisitos de hardware

- VRAM estimada: q2tp ocupa 15,6 GB en una L4 de 24 GB; con 12 GB, 8 GB y 6 GB funciona dejando expertos en memoria del sistema. q4tp y q8_2f requieren mas memoria (31,4 GB y 56,5 GB de pesos respectivamente).
- GPU recomendadas: NVIDIA L4 (medida oficialmente), y por capacidad de memoria cualquier GPU con 24 GB o mas para q2tp completo (RTX 3090, RTX 4090, A100, H100). En tarjetas de 6-12 GB funciona con offload de expertos.
- Cabe en GPU de consumo: si, q2tp en tarjetas de 8-12 GB con rendimiento reducido, y en 24 GB de forma completa.
- Opciones de despliegue: cortiq (CLI `cortiq run` y servidor `cortiq serve`), con backend CUDA, Vulkan, DX12 o Metal. No se mencionan vLLM, llama.cpp, Ollama ni TGI para este formato.
- Latencia y throughput: ver tabla de benchmarks; en L4 con CUDA, 73-105 tok/s para q2tp y 81-101 tok/s para q4tp.
- Requiere cortiq 0.9.29 o superior.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-cmf (este) | 35 000 M totales, ~3000 M activos | 1 048 576 configurados, 32 768 por defecto | Apache 2.0 | CMF | Cuantizado para cortiq; 73-105 tok/s en L4 |
| Qwen3.6-35B-A3B (q4tp) | 35 000 M totales, ~3000 M activos | no disponible | no disponible | CMF | Referencia de la model card: 72-88 tok/s y 19,0 GB en L4 |
| Qwen4-35B-A3B (original) | 35 000 M totales, ~3000 M activos | 1 048 576 | Apache 2.0 | bf16 (safetensors presumiblemente) | Pesos sin cuantizar; requiere mucho mas hardware |

No se dispone de datos de benchmarks estandar para comparar calidad frente a otras alternativas de la misma categoria.

## Limitaciones y advertencias

- La cuantizacion q2tp introduce una divergencia medible frente a los pesos originales (KL medio 0,43-0,74), superior a la de q4tp (0,09-0,13) y q8_2f (0,04-0,06); para tareas sensibles a la fidelidad conviene usar q4tp o q8_2f.
- Solo se declaran los idiomas ingles, ruso y chino; el rendimiento en castellano no esta documentado.
- El servidor no comprueba ninguna API key por defecto y escucha en todas las interfaces si no se pasa `--host 127.0.0.1`; en produccion es imprescindible restringir el host o anteponer un proxy con autenticacion.
- El contexto por defecto del servidor es de 32 768 tokens, muy inferior a los 1 048 576 configurados; hay que ajustar `CMF_MAX_SEQ` para conversaciones largas.
- En tarjetas con poca VRAM los expertos que no caben se quedan en memoria del sistema, lo que reduce el throughput (28-30 tok/s con 6 GB en CUDA).
- El formato CMF solo es compatible con cortiq; no se puede cargar directamente en vLLM, llama.cpp, Ollama o TGI.
- La cabeza draft solo acelera la decodificacion greedy; sin el archivo `.mtp.cmf` el modelo funciona pero sin decodificacion especulativa.
- No se han publicado evaluaciones de sesgos ni de tasas de alucinacion en la informacion disponible.
- El repositorio tiene 0 descargas y 1 like en el momento de la consulta, por lo que no hay validacion comunitaria amplia.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/infosave/Qwen4-35B-A3B-cmf
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Motor cortiq (repositorio): https://github.com/infosave2007/cmf
