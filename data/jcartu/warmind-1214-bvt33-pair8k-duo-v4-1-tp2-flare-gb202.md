# jcartu/WARMIND-1214-BVT33-PAIR8K-DUO-v4.1-TP2-FLARE-gb202

## Resumen

WARMIND-1214 BVT33 PAIR8K DUO v4.1 es un paquete de inferencia en formato FLARE, firmado con Ed25519, que empaqueta una cuantización QAD v2.2 de 2,600 bits por peso (bpw) del modelo multimodal DeepSeek-V4.1-Flash-1214. Lo publica el usuario jcartu bajo la colección WARMIND, orientada a núcleos de inferencia para GPU Blackwell SM120, y está pensado para ejecutarse íntegramente en VRAM sobre dos GPU RTX PRO 6000 de 96 GB mediante tensor parallel de 2 vías (`gb202-tp2`).

El paquete conserva los pesos completos de 543,6B parámetros del checkpoint cuantizado de referencia de Festr (local-inference-lab), añade un banco de borradores especulativos MTP-7 BVT v3.2 precomputado, visión multimodal nativa de 4 vías y un mecanismo de control por petición (`steering_scale`) denominado DUO. Su relevancia radica en las cifras de rendimiento reportadas: 36.802 tok/s de prefill en frío a 128K tokens de contexto y 290,5 tok/s en decodificación a C=1 con 64K de contexto, sobre un modelo MoE de aproximadamente 543,6B parámetros.

El repositorio ocupa 403,8 GB y no registra descargas ni valoraciones en el momento de la consulta. La licencia declarada es MIT y el pipeline es `image-text-to-text`. Requiere la librería FLARE en versión igual o superior a v0.7.10 y hardware muy específico.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (segun etiqueta `moe` del autor); detalles de capas no disponibles |
| Parametros totales | 543,6B (pesos completos citados en la model card) |
| Parametros activos | no disponible |
| Longitud de contexto | 1.048.576 tokens maximos; 1.805.824 tokens de KV en VRAM pura (427 slots de snapshot compartidos) |
| Tipos de cuantizacion | QAD v2.2 PAIR8K a 2,600 bpw, 8-bit |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors, empaquetado en runtime FLARE |

Datos adicionales del paquete: revisiones `main`, `gb202` y `v4.1`; requisito `flare >= v0.7.10`; firma de produccion Ed25519 con publisher `jcartu`; `core_id` `183442af155d8914071a81fe370691cac0816e788a99c55dbc820458c1eb4c8c`; SHA-256 de `model.safetensors` `9421415223de560d7fb676409867d2230a0fe20a8d5fc446813c3d285560b57a`; perfil de servicio `C=16`, `MTP-7`, `prefill_chunk=8,192`.

## Arquitectura y entrenamiento

La model card describe el paquete como una cuantizacion del modelo base `deepseek-ai/DeepSeek-V4.1-Flash-1214`, a su vez derivado de un checkpoint QAD v2.2 de Festr (`local-inference-lab/DeepSeek-V4.1-Flash-1214-BVT33-PAIR8K-2.600bpw-FLARE`). Es un modelo de mezcla de expertos con 543,6B parametros totales y capacidad multimodal (vision), segun las etiquetas `moe`, `vision`, `multimodal` y `deepseek_v41`. No se detallan en la informacion disponible el numero de capas, la dimension oculta, el numero de expertos ni el reparto de parametros activos.

El paquete incorpora tres componentes tecnicos propios: (1) pesos cuantizados a 2,600 bpw con QAD v2.2 PAIR8K; (2) un banco de borradores especulativos MTP-7 BVT v3.2 precomputado para decodificacion especulativa; (3) control inline por peticion mediante el parametro `steering_scale` (DUO). Ademas, el perfil `gb202-tp2` aplica tensor parallel de 2 vias sobre dos GPU de 96 GB y una capa Engram de 188,8 GiB alojada en RAM de host o en cache de disco. Los datos de entrenamiento del modelo base (tokens, composicion del dataset, RLHF/DPO) no estan disponibles en la informacion proporcionada.

## Capacidades

- Generacion de texto y razonamiento en un modelo de tipo MoE de gran tamano (543,6B parametros totales).
- Capacidad multimodal de vision: el pipeline declarado es `image-text-to-text` y la model card menciona vision multimodal nativa de 4 vias.
- Decodificacion especulativa mediante banco MTP-7 BVT v3.2, orientada a aumentar el throughput en decodificacion.
- Control de comportamiento por peticion con `steering_scale` (mecanismo DUO), con una bateria de verificacion reportada como 8/8 (89->0/100).
- Concurrencia de hasta 16 streams (`C=16`) segun el perfil de servicio declarado.
- Contexto largo de hasta 1.048.576 tokens, con 1.805.824 tokens de KV en VRAM pura.
- Idiomas soportados: no disponibles.
- No se documentan capacidades de tool calling, uso de agentes, audio ni modo de razonamiento explicito.

## Casos de uso

- Procesamiento de documentos muy largos: con 1.048.576 tokens de contexto y 1,81M de tokens KV en VRAM, el modelo puede ingerir expedientes extensos, libros tecnicos o repositorios completos en una sola ventana sin trocear el contenido.
- Analisis de imagenes con texto asociado: al ser un modelo `image-text-to-text` con vision nativa, se puede usar para describir capturas, transcribir diagramas o responder preguntas sobre imagenes en un flujo de texto e imagen combinado.
- Atencion al cliente de alta concurrencia: con C=16 y 1.509,9 tok/s agregados en el perfil reportado, puede atender 16 sesiones simultaneas con historial largo, adecuado para agentes conversacionales multisesion.
- Preguntas y respuestas sobre corpus privados: la capa Engram de 188,8 GiB en RAM de host o disco permite ampliar el estado persistente fuera de la VRAM, util para retener conocimiento especifico de dominio.
- Evaluacion de investigacion en inferencia cuantizada: el paquete incluye firmas Ed25519 verificadas, `core_id` y SHA-256, lo que lo convierte en un artefacto reproducible para estudios de cuantizacion a 2,600 bpw y decodificacion especulativa.
- Servicio de generacion en produccion sobre infraestructura Blackwell: se despliega con FLARE en dos RTX PRO 6000 de 96 GB con tensor parallel, sirviendo una API de imagen mas texto a traves del pipeline `image-text-to-text`.
- Prototipado de control por peticion: el parametro `steering_scale` permite ajustar el comportamiento del modelo por peticion, util para experimentar con tono o estilo sin reentrenar.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks academicos (MMLU, HumanEval, GSM8K) en la informacion disponible. Si se reportan mediciones de inferencia realizadas en dos Blackwell RTX PRO 6000 de 96 GB (SM120) en VRAM pura:

| Metrica (2x 96 GB SM120, VRAM pura) | WARMIND v4.1 | v4.1 Pre-Tuned | WARMIND v4.0 | Stock PAIR8K (Festr) |
|---|---:|---:|---:|---:|
| Perfil | `gb202-tp2` | `gb202-tp2` | `gb202-tp2-dcp2` | `gb202-tp2-dcp2` |
| KV en VRAM pura | 1,81M | 1,75M | 4,49M | 4,31M |
| Prefill en frio 32K (TTFT) | 36.254 tok/s (0,904 s) | 33.366 tok/s (0,982 s) | 33.773 tok/s (0,970 s) | no reportado |
| Prefill en frio 128K (TTFT) | 36.802 tok/s (3,562 s) | 33.908 tok/s (3,865 s) | 34.371 tok/s (3,813 s) | 31.805 tok/s (4,14 s) |
| C=1 (0K / 64K / 128K) | 284,4 / 290,5 / 287,4 tok/s | 292,5 / 281,5 / 286,7 tok/s | 270,4 / 275,9 / 274,2 tok/s | 269,8 tok/s (0K) |
| C=8 (0K / 64K / 128K) | 991,2 / 990,3 / 993,3 tok/s | 999,9 / 1.000,4 / 996,3 tok/s | 930,1 / 925,3 / 934,5 tok/s | 975,5 tok/s (0K) |
| C=16 (0K / 64K) | 1.509,9 / 1.501,4 tok/s | 1.513,9 / 1.518,9 tok/s | 1.376,5 / 1.385,6 tok/s | 1.428,5 tok/s (0K) |
| DUO inline | 8/8 (89->0/100) | 8/8 (89->0/100) | 8/8 (89->0/100) | no |

Mejoras publicadas por el autor: +8,5% frente a `gb202-tp2` pre-tuneado, +7,1% frente a v4.0 `gb202-tp2-dcp2` y +15,7% frente a PAIR8K stock en prefill a 128K. Los numeros KL de la cuantizacion upstream corresponden a la ejecucion QAD v2.2 de Festr.

## Requisitos de hardware

- VRAM: dos GPU de 96 GB en VRAM pura (perfil `gb202-tp2`, tensor parallel 2). El repositorio pesa 403,8 GB, por lo que no cabe en una sola GPU ni en configuraciones de menor capacidad.
- GPU recomendadas: dos Blackwell RTX PRO 6000 de 96 GB (SM120). No hay datos de ejecucion en A100, H100 ni GPU consumer.
- RAM de host o disco: 188,8 GiB para la capa Engram, alojada en RAM del host o en cache de disco.
- No cabe en GPU consumer de 24 GB ni en equipos de escritorio convencionales.
- Despliegue: runtime FLARE (`>= v0.7.10`) con firma Ed25519 verificada. No se mencionan soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput reportados: TTFT de 0,904 s en prefill a 32K y 3,562 s a 128K; 290,5 tok/s a C=1 con 64K; 1.509,9 tok/s a C=16.
- Perfil de servicio: C=16, MTP-7, prefill por bloques de 8.192 tokens.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento reportado | Licencia | Disponibilidad |
|---|---|---):|---:|---:|---:|
| WARMIND v4.1 (este) | 543,6B (cuantizado a 2,600 bpw) | 1.048.576 tokens | 36.802 tok/s prefill 128K; 290,5 tok/s C=1 64K; 1.509,9 tok/s C=16 | MIT | Hugging Face, 0 descargas |
| WARMIND v4.0 (`gb202-tp2-dcp2`) | 543,6B | no especificado | 34.371 tok/s prefill 128K; 274,2 tok/s C=1 128K; 1.376,5 tok/s C=16 | MIT | Hugging Face |
| Stock PAIR8K (Festr) | 543,6B | no especificado | 31.805 tok/s prefill 128K; 269,8 tok/s C=1 0K; 1.428,5 tok/s C=16 | no disponible | no disponible |
| DeepSeek-V4.1-Flash-1214 (base) | no disponible | no disponible | no disponible | no disponible | no disponible |

El modelo base DeepSeek-V4.1-Flash-1214 y el checkpoint de Festr son los dos modelos de referencia directos; no se dispone de datos comparativos frente a otros modelos de la misma categoria.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Riesgo de alucinacion: probable en un modelo de generacion de texto de gran tamano; no se documenta evaluacion especifica.
- Cuantizacion agresiva a 2,600 bpw: puede degradar la calidad respecto al modelo en precision completa, aunque se reportan mediciones KL en la ejecucion QAD v2.2 de Festr.
- Hardware extremadamente restrictivo: solo funciona en dos RTX PRO 6000 de 96 GB (SM120) con FLARE; no es portable a GPU comunes.
- Una sola GPU de 96 GB no basta; la capa Engram requiere 188,8 GiB adicionales de RAM o disco.
- Licencia MIT declarada, pero el modelo base y el checkpoint de Festr pueden tener condiciones propias que no se detallan.
- El repositorio no tiene descargas ni valoraciones y fue creado el 2026-12-27, por lo que no hay evidencia de uso en produccion.
- Idiomas soportados no disponibles; no se puede asumir soporte de castellano.
- No se documentan capacidades de tool calling, funciones de agente ni modo de razonamiento explicito.
- La fecha de creacion es muy reciente (2026-12-27) y el paquete depende de la version exacta de FLARE, lo que puede implicar fragilidad en actualizaciones.

## Enlaces

- Hugging Face: https://huggingface.co/jcartu/WARMIND-1214-BVT33-PAIR8K-DUO-v4.1-TP2-FLARE-gb202
- Repositorio GitHub WARMIND: https://github.com/jcartu/WARMIND
- Coleccion WARMIND: https://huggingface.co/collections/jcartu/warmind-local-checkpoints-and-flare-sm120-cores-6b0c6439f7764becbfd62ff3
- Benchmark registrado `lil-bench` (standard/1): https://docker.local-inference-lab.ai/bench/runs/XAp1OgRA3dPg
- Version previa v4.0: https://huggingface.co/jcartu/WARMIND-1214-BVT33-PAIR8K-DUO-v4.0-TP2-FLARE-gb202
- Version previa v3.5.1: https://huggingface.co/jcartu/WARMIND-1214-BVT31-DUO-v3.5-TP2-FLARE-gb202
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
