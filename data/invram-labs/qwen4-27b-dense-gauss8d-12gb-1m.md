# InVRAM-Labs/Qwen4-27B-Dense-Gauss8D-12GB-1M

## Resumen

Qwen4-27B-Dense-Gauss8D-12GB-1M es una derivacion cuantizada y empaquetada del modelo denso Qwen/Qwen3.8-27B, publicada por InVRAM Labs con el formato propietario Gauss8D (`.g8d`) y pensada para ejecutarse con su motor `invram-run` (C++17/CUDA, sin Python ni PyTorch). El paquete completo ocupa 13,912 GiB en un unico archivo y consolida un backbone denso de 27B parametros y 64 capas junto con una cabeza de Multi-Token Prediction (MTP) para decodificacion especulativa.

El objetivo del proyecto es servir contexto de 1M tokens en una sola GPU consumer de 12 GB (probado en una RTX 3060 12 GB con 11,34 GiB de VRAM del motor), mediante compactacion de KV en dos flujos: anclas sublineales y ventana deslizante, que comprimen hasta 1.048.765 tokens logicos en 13.408 slots fisicos por capa, mas un estado recurrente lineal de tamano constante en 48 capas. Segun la model card, esto reporta 78,22x de compactacion de KV y 0 B de crecimiento de VRAM entre 8K y 1M.

Es relevante ahora porque propone un enfoque alternativo a los runners estandar (llama.cpp, vLLM) para modelos grandes en hardware de gama media, a cambio de cerrar el stack en un binario nativo, un formato de pesos propietario y una licencia propia. El repositorio tiene 72 descargas y 0 likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso de 64 capas con MTP para decodificacion especulativa; KV hibrida (16 capas de atencion con anclas + ventana deslizante y 48 capas con estado recurrente lineal) |
| Parametros totales | 27B (denso, segun el nombre del modelo y la model card) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 1.048.576 tokens logicos (1M), 13.408 slots fisicos de KV por capa |
| Tipos de cuantizacion | Gauss8D (G8D), formato propietario de 8 bits aprox. (3,756 b/val en KV segun la model card) |
| Idiomas soportados | No disponible |
| Licencia | invram-binary-license (categoria `other`; enlace `LICENSE` en el repo) |
| Formato de pesos | `.g8d` propietario (archivo unico de 13,912 GiB); requiere `invram-run v2.0.0` |

## Arquitectura y entrenamiento

El modelo se presenta como una derivacion cuantizada («unofficial quantized derivative») de Qwen/Qwen3.8-27B, sin informacion sobre datos de entrenamiento, tokens vistos, composicion del corpus ni si hubo RLHF o DPO; esos datos corresponderian al modelo base y no aparecen en la model card. La innovacion respecto al base esta en la representacion del estado en inferencia: 16 capas usan atencion con KV compactada en dos flujos (202,37 MiB para las anclas) y 48 capas usan un estado recurrente lineal de tamano constante (148,00 MiB), lo que permite mantener 1M de contexto logico sin offload a CPU ni crecimiento de VRAM entre 8K y 1M.

El paquete incluye ademas una cabeza MTP embebida que actua como borrador para decodificacion especulativa, y el motor `invram-run` compila kernels CUDA AOT para arquitecturas desde Pascal `sm_61` hasta Blackwell GB10 `sm_121`, sin PTX intermedio. La model card declara metricas de inferencia propias: 181,2 tok/s de prefill a 1M, 24,63 tok/s de decode tras TTFT a 1M, 30,94 tok/s a 64K y 28,4 tok/s en contexto corto con MTP, ademas de 5/5 en recall NIAH a 1M (profundidades 5%-98%).

## Capacidades

- Generacion de texto conversacional y razonamiento en el rol de modelo base Qwen; no se documentan capacidades de vision, audio ni codigo especificas.
- Soporte de tool calling y `response_format` con gramatica (`JsonGrammarFSM`) a traves de la API compatible con OpenAI (`/v1/chat/completions`).
- API nativa compatible con Anthropic (`/v1/messages` y `/v1/messages/count_tokens`), lo que permite conectar agentes como Claude Code.
- Enrutamiento de capa intermedia en una sola pasada (`POST /v1/decision`) para controlar decisiones dentro del bucle de generacion.
- Decodificacion especulativa integrada por MTP, activable en el mismo binario.
- Telemetria transparente de KV: campos `logical_seq_len` y `physical_kv_slots` en `/health` y `/v1/invram/stats`.
- Ejecucion sin Python, sin PyTorch y sin CUDA Toolkit en Linux x86-64 (y Windows 64 experimental segun los badges).

## Casos de uso

- Atencion al cliente con historicos largos: el modelo mantiene 1M tokens logicos en una unica sesion de 12 GB, por lo que puede conversar con el historial completo de una cuenta sin trocear en resumenes previos.
- Analisis de repositorios completos: se le puede pasar un proyecto entero (hasta 1M tokens) y encadenar preguntas con la misma ventana fija de KV, util para revisiones de codigo y soporte tecnico interno.
- Agente local en estacion de trabajo con RTX 3060 o similar: al exponer rutas compatibles con Anthropic y OpenAI, se conecta a clientes como Claude Code o Aider sin adaptadores adicionales.
- Procesamiento de documentos largos en entornos aislados (air-gapped): el binario nativo y el archivo `.g8d` permiten desplegar sin dependencias Python en equipos con CUDA pero sin red.
- Analisis de logs y trazas extensas: prefill a 181 tok/s sobre 1M tokens permite resumir o buscar patrones en volcados de eventos muy grandes en una sola pasada.
- Filtrado y clasificacion batch en GPU consumer: con 24-28 tok/s de decode y 12 GB de VRAM, es adecuado para tareas de moderacion o extraccion donde la latencia no es critica.
- Prototipado de pipelines multi-paso con estado recurrente lineal: el servidor expone `/v1/invram/stats` para medir el uso real de slots fisicos, util para dimensionar automatizaciones internas.

## Benchmarks y rendimiento

La model card solo publica mediciones internas de inferencia y pruebas de recall sobre su propio runtime, no benchmarks estandar comparables con otros modelos.

| Metrica | Valor reportado | Condiciones |
|---|---|---|
| Recall NIAH a 1M (5 profundidades, 5%-98%) | 5/5 (100,0%) | RTX 3060 12 GB, `invram-run v2.0.0` |
| Prefill a 1M tokens | 181,2 tok/s | 11,34 GiB VRAM, 0 UVA |
| Decode tras TTFT a 1M | 24,63 tok/s | Mismo entorno |
| Decode a 64K | 30,94 tok/s | Mismo entorno |
| Decode en contexto corto con MTP | 28,35-28,40 tok/s | Mismo entorno |
| Compactacion de KV | 78,22x | 1.048.765 tokens logicos -> 13.408 slots fisicos |
| Crecimiento de VRAM entre 8K y 1M | 0 B | Segun la model card |

No se han publicado resultados de benchmarks en la informacion disponible (MMLU, HumanEval, GSM8K u otros no aparecen). La model card tambien menciona resultados de un modelo hermano distinto (`Qwen4-27B-12GB-1M-Gauss8D-Coder-DevEdition`: 18/20 en Coordinator-SWE-20, 145/145 de tool hygiene, 22/24 en Daily-Driver-24), que no deben atribuirse a este modelo.

## Requisitos de hardware

- VRAM estimada para inferencia: 11,34 GiB de motor (11.787 MiB en `nvidia-smi`) para contexto de 1M, sin offload de capas ni UVA; el archivo de pesos ocupa 13,912 GiB, por lo que se necesita espacio en disco/VRAM segun implementacion del runner.
- GPU probada: NVIDIA GeForce RTX 3060 12 GB. Los kernels AOT cubren Pascal `sm_61` a Blackwell `sm_121`; no se ha publicado prueba en A100, H100 ni RTX 4090.
- Cabe en GPU consumer de 12 GB; no se proporciona la huella para tarjetas de 8 GB o menos.
- Despliegue: `invram-run v2.0.0` (Linux x86-64 produccion, Windows 64 experimental) con `./invram-run serve --model <ruta> --host 127.0.0.1 --port 8088`. No hay soporte de vLLM, llama.cpp, Ollama ni TGI para el formato `.g8d`.
- Latencia y throughput: 181,2 tok/s de prefill a 1M y 24,63 tok/s de decode a 1M sobre RTX 3060 12 GB (cifras del autor).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Qwen4-27B-Dense-Gauss8D-12GB-1M | 27B denso | 1M (compactado a 13.408 slots) | invram-binary-license | Hugging Face, runner propietario `invram-run` |
| Qwen/Qwen3.8-27B | No disponible en la informacion | No disponible | No disponible | Modelo base en Hugging Face |
| Llama.cpp / GGUF de 27B con Q4 | 27B denso (equivalente) | Tipicamente 8K-32K segun hardware | Segun modelo base | Ecosistema abierto llama.cpp, Ollama |
| vLLM con BF16 del modelo base | 27B denso | Hasta la ventana nativa | Segun modelo base | Requiere GPUs de mayor VRAM |

La comparativa tecnica detallada (mismo contexto a 12 GB) solo la proporciona el autor; no hay datos independientes que permitan verificar el rendimiento frente a implementaciones abiertas.

## Limitaciones y advertencias

- El modelo es una derivacion no oficial de Qwen/Qwen3.8-27B y no cuenta con respaldo de Qwen ni Alibaba Cloud, segun aviso explicito de la model card.
- La licencia `invram-binary-license` no es estandar: las condiciones para uso comercial y redistribucion deben revisarse en el archivo LICENSE antes de desplegar.
- El formato de pesos `.g8d` es propietario y el motor `invram-run` esta marcado como «Patent Pending»; no hay soporte en herramientas abiertas (vLLM, llama.cpp, Ollama, TGI).
- La compactacion de KV a 13.408 slots fisicos implica perdida potencial de informacion en contextos muy largos fuera de las pruebas NIAH del autor; no se han documentado evaluaciones externas.
- No se publican datos de sesgos, idiomas soportados, alucinacion ni evaluacion de seguridad; los usos de produccion deben incluir validacion propia.
- La model card incluye afirmaciones comerciales sobre `Crusher Pro` y reducciones de huella de 3x-5,5x; no se aportan mediciones verificables independientes.
- El modelo esta en fase muy temprana (creado el 20 de diciembre de 2026, 72 descargas, 0 likes) y la documentacion cita rutas y comandos que deben validarse en el entorno propio.
- El cuantizado Gauss8D a 8 bits puede degradar calidad frente al BF16 del modelo base en tareas de razonamiento o codigo; no se han publicado comparativas de precision.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/InVRAM-Labs/Qwen4-27B-Dense-Gauss8D-12GB-1M
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Sitio del autor: https://invram.ai
- Repositorio y release del runner: https://github.com/invram-labs/invram-run/releases/tag/v2.0.0
- Modelo hermano de programacion: https://huggingface.co/InVRAM-Labs/Qwen4-27B-12GB-1M-Gauss8D-Coder-DevEdition
- Contacto comercial: enterprise@invram.ai, hello@invram.ai
- AGENTS.md del repositorio (mencionado en la model card): https://huggingface.co/InVRAM-Labs/Qwen4-27B-Dense-Gauss8D-12GB-1M/blob/main/AGENTS.md
