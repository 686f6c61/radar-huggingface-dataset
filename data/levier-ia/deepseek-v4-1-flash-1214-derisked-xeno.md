# Levier-IA/DeepSeek-V4.1-Flash-1214-DERISKED-XENO

## Resumen

DeepSeek-V4.1-Flash-1214-DERISKED-XENO es un reempaquetado sin perdida (bit-exact) del modelo base deepseek-ai/DeepSeek-V4.1-Flash-1214, publicado por Levier-IA. No se trata de un modelo entrenado desde cero, sino de una distribucion optimizada para hardware NVIDIA DGX Spark (GB10, sm_121) que aplica los formatos propietarios XNT1 mode 3 (v7e4) para pesos BF16 y XNF8 (XNF8EN01) para las tablas Engram en FP8 E4M3 con paleta UE8M0. El repositorio ocupa 378,1 GB y se distribuye bajo licencia MIT.

El valor principal del paquete es la verificacion de integridad bit a bit (0 discrepancias SHA-256 sobre 8.174 tensores en los shards empaquetados) junto con tasas de descompresion medidas en GB10: 38,586 GB/s en CUDA para XNT1 mode 3 (12,1x frente a CPU) y 8,07 GB/s en CUDA para XNF8 (20,7x frente a NEON de 1 hilo). La model card documenta despliegues certificados en configuracion TP=2 con contexto de 1.048.576 tokens y en topologia Dual-Spark con dos nodos, sin errores ni reinicios.

Es relevante ahora porque propone una via practica para ejecutar modelos de gran tamano en hardware de consumo profesional con memoria unificada (121,69 GiB LPDDR5X por nodo), reduciendo el peso en disco sin perdida y manteniendo velocidades de decodificacion cercanas a los 50 tok/s por peticion en TP=2. La informacion disponible no detalla la arquitectura interna del modelo base ni sus parametros totales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base deepseek_v41; el paquete documenta empaquetado XNT1/XNF8, no la arquitectura del transformer) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | 1.048.576 tokens (certificado en Mode C, TP=2); 512K en Mode A Dual-Spark |
| Tipos de cuantizacion | BF16 (empaquetado XNT1 mode 3 v7e4, lossless), FP8 E4M3 (XNF8 con paleta UE8M0, lossless), pack de 1,55 bpw y 2,9 bpw citados en la model card |
| Idiomas soportados | en, fr, zh |
| Licencia | MIT |
| Formato de pesos | safetensors (shards .safetensors.xnt), tablas Engram .xnf8; libreria safetensors |

## Arquitectura y entrenamiento

La informacion disponible no describe la arquitectura del modelo base DeepSeek-V4.1-Flash-1214 ni sus datos de entrenamiento (tokens, composicion del dataset, RLHF/DPO). Lo que documenta la model card es el proceso de reempaquetado: los shards BF16 se comprimen con XNT1 mode 3 (codificador de rango intercalado de 4 flujos v7e4, con fallback raw mode 2) y las tablas Engram en FP8 E4M3 se codifican con XNF8 (rANS16 alineado a 512 B O_DIRECT y 4096 B de pagina, con paleta UE8M0 y scatter multihilo sobre pool persistente de 16 hilos). El paquete se etiqueta como DERISKED por la configuracion sidecar SELFWRITE de 4 slots.

Las innovaciones tecnicas destacables son la compresion sin perdida verificada por SHA-256 por tensor, la fusion TP=2 a TP=1 sin descarga mediante xeno-xnf8 merge, y el uso de decodificacion especulativa en el runner (draft accept 0,564, TTFT 0,25 s). Se citan tambien modos de despliegue Mode A (Dual-Spark) y Mode C (TP=2), con un runner XVM v5 y despliegue en un comando para tres topologias.

## Capacidades

- Generacion de texto en ingles, frances y chino.
- Razonamiento de multiples pasos y contexto largo: certificado Needle-in-a-Haystack 9/9 en 8K, 32K y 128K.
- Capacidad de vision: la model card cita una prueba con imagen PNG (respuesta "Red" en 1,19 s) y un shard vision .safetensors.xnt.
- Tool calling / function calling: se documenta una prueba de Tool JSON array con resultado PASS.
- Decodificacion especulativa con draft accept de 0,564.
- Modo de razonamiento: no se menciona explicitamente en la informacion disponible.
- Capacidades de agente: no disponibles de forma explicita; el soporte de tool calling y contexto de 1M es compatible con flujos agenticos.

## Casos de uso

- Analisis de documentos extensos: con 1.048.576 tokens de contexto certificados y Needle 9/9 hasta 128K, el modelo puede procesar contratos, informes o bases de codigo completas en una sola pasada sin troceado.
- Asistente de codigo con tool calling: la prueba Tool JSON array PASS y el soporte de function calling permiten integrarlo en pipelines que invocan herramientas externas o APIs de CI/CD.
- Procesamiento multimodal de imagenes: el shard de vision permite tareas de descripcion o verificacion de imagenes (por ejemplo, comprobar contenido visual en flujos de control de calidad).
- Despliegue en DGX Spark individual o en pareja: el empaquetado XNT1/XNF8 reduce el peso en disco (66,36% en BF16, 81,84% en Engram) y permite servir el modelo en 1 o 2 nodos GB10 con 121,69 GiB de memoria unificada cada uno.
- Atencion al cliente multilingue: soporte de en, fr y zh con contexto largo para conversaciones multi-turno con historial extenso.
- Servicio de inferencia de alto rendimiento: en Mode C TP=2 alcanza 48,85 tok/s por peticion y 97,55 tok/s con concurrencia C=4, adecuado para cargas interactivas.
- Topologia Dual-Spark con dos modelos simultaneos: en Mode A, el nodo 0 sirve Qwen4-35B-A3B-XENO (199,45 tok/s a C=8) y el nodo 1 DeepSeek-1.55bpw-XENO (75,17 tok/s a C=4), con 274,62 tok/s combinados.

## Benchmarks y rendimiento

| Metrica | v1.0 (1T XNF8) | v1.1 (16T MT XNF8) | Notas |
|---|---:|---:|---|
| Decode por peticion | 47,73 tok/s | 48,85 tok/s (+2,3%) | TTFT 0,25 s, draft accept 0,564 |
| Multi C=1 / C=2 / C=4 | 48,64 / 70,17 / 104,08 tok/s | 44,44 / 70,38 / 97,55 tok/s | 0 errores |
| Prefill 2K / 8K / 32K | 875,28 / 883,73 / 983,49 tok/s | 848,21 / 811,47 / 944,61 tok/s | Techo de disco: 12.123 IOPS, 168,4 MB/s |
| Shmem Rank 0 / Rank 1 | 310 / 295 MiB | 314 / 297 MiB | Reduccion del 97,5% frente a 12.287 MiB naive |
| Needle-in-a-Haystack 8K-128K | 9/9 correcto | — | Vision .xnt "Red" en 1,19 s |

| Metrica de descompresion (GB10 sm_121) | Valor |
|---|---:|
| XNT1 mode 3 CUDA | 38,586 GB/s (12,1x vs CPU) |
| XNF8 CUDA | 8,07 GB/s (20,7x vs NEON 1T) |
| XNF8 NEON 16T | 4,60 GB/s (11,87x vs 0,39 GB/s en 1T) |

| Compresion sin perdida | Ratio | Ahorro |
|---|---:|---:|
| Shards BF16 XNT1 (00001+00041) | 66,36% | -794.097.628 B |
| Tablas Engram XNF8 (4 shards) | 81,84% | -36.813.096.464 B |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- Memoria: entorno certificado con 1 o 2 nodos NVIDIA DGX Spark (GB10, sm_121) con 121,69 GiB de memoria unificada LPDDR5X por nodo y interconexion 200 GbE RoCEv2.
- VRAM estimada: no disponible como cifra de VRAM discreta; el despliegue se documenta sobre memoria unificada. El repo pesa 378,1 GB y el paquete TP=2 de 2,9 bpw se sirve en dos nodos.
- GPU recomendadas: NVIDIA DGX Spark (GB10, sm_121). No se documenta soporte en A100, H100 ni RTX 4090.
- Consumer GPU: no disponible; el paquete esta orientado a GB10/Blackwell.
- Opciones de despliegue: runner XVM v5 con despliegue en un comando para tres topologias; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: TTFT 0,25 s; decode 48,85 tok/s por peticion en TP=2; 97,55 tok/s a C=4; prefill 848,21 / 811,47 / 944,61 tok/s en 2K / 8K / 32K. En Mode A, 274,62 tok/s combinados entre dos nodos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento documentado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DeepSeek-V4.1-Flash-1214-DERISKED-XENO | no disponible | 1.048.576 (TP=2) | 48,85 tok/s decode, Needle 9/9 | MIT | Hugging Face, 10 descargas |
| deepseek-ai/DeepSeek-V4.1-Flash-1214 | no disponible | no disponible | no disponible | MIT (segun model card) | Hugging Face (modelo base) |
| Qwen4-35B-A3B-XENO-v7e4 | 35B totales, A3B activos | no disponible | 199,45 tok/s a C=8 (Dual-Spark) | no disponible | citado en la model card |
| DeepSeek-1.55bpw-XENO | no disponible | 512K (Dual-Spark) | prefill 1.634 tok/s, 75,17 tok/s a C=4 | no disponible | citado en la model card |

La comparativa se limita a los modelos citados en la model card; no hay datos suficientes para comparar con alternativas externas de la misma categoria.

## Limitaciones y advertencias

- No es un modelo nuevo: es un reempaquetado del modelo base; cualquier sesgo, alucinacion o limitacion del base se hereda sin cambios.
- La informacion disponible no detalla parametros, arquitectura ni datos de entrenamiento, lo que dificulta evaluar capacidades reales mas alla de las pruebas de la model card.
- El empaquetado XNT1/XNF8 requiere herramientas especificas (xeno, xeno-xnf8, XVM v5) y no es directamente compatible con vLLM, llama.cpp u Ollama.
- El despliegue certificado depende de hardware DGX Spark (GB10, sm_121); no hay garantia de funcionamiento en otras GPU.
- La model card advierte de que no se distribuyen bancos de rechazo privados ni secretos; el sidecar SELFWRITE DERISKED puede afectar al comportamiento de rechazo del modelo.
- El modelo base se distribuye bajo MIT segun la model card, pero no se verifica en la informacion disponible la licencia exacta de los pesos originales.
- El contexto maximo certificado es 1.048.576 tokens en TP=2 y 512K en Dual-Spark; no se documenta el comportamiento por encima de 128K en Needle.
- Soporte linguistico limitado a en, fr y zh; no se documenta espanol.
- El repositorio tiene solo 10 descargas y 0 likes, sin validacion comunitaria amplia.

## Enlaces

- Hugging Face: https://huggingface.co/Levier-IA/DeepSeek-V4.1-Flash-1214-DERISKED-XENO
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- Repositorio de despliegue: https://github.com/Levier-IA/DeepSeek-V4.1-Flash-XENO-2x-DGX-Sparks
- Pull request upstream XENO #95: https://github.com/bahira/xeno/pull/95
- Pull request upstream XENO #97: https://github.com/bahira/xeno/pull/97
- Rama XNF8 MT scatter y merge: https://github.com/bahira/xeno/compare/main...Levier-IA:xeno:feat/xnf8-mt-scatter-and-merge?expand=1
