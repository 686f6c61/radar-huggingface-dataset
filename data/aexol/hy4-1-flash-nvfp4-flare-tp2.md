# aexol/Hy4.1-flash-NVFP4-FLARE-TP2

## Resumen

Hy4.1 Flash es un modelo de lenguaje de tipo Mixture of Experts (MoE) desarrollado en el ecosistema Hyperflare, distribuido aquí por el usuario aexol como un "core" preparado de Flare (no un checkpoint de pesos convencional). Este repositorio concreto contiene el runtime empaquetado para ejecutar el modelo con `flare run`, con los pesos objetivo particionados para tensor parallelism 2 (TP2) sobre dos GPU RTX PRO 6000 Blackwell (`gb202`), cuatro tablas compartidas Engram y las CUDA graphs capturadas para ambos rangos.

El modelo está cuantizado en NVFP4 (formato de 4 bits de NVIDIA con bloques E4M3) y soporta decodificación especulativa mediante DFly2, con anchos de verificación de 1, 2, 4 y 6 y capacidad de 48 tokens. Su ventana de contexto alcanza 1.048.576 tokens, lo que lo sitúa en la categoría de modelos de contexto largo, y está orientado a despliegues de producción con concurrencia moderada (8 peticiones simultáneas preparadas).

La relevancia actual radica en que demuestra un patrón de distribución diferente al habitual: en lugar de publicar pesos en safetensors o GGUF, se publica un artefacto firmado con gráficos, kernels y estado inicial listo para servir, lo que reduce la fricción de despliegue pero ata el artefacto a una configuración de hardware muy concreta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (Mixture of Experts), segun los tags del repositorio; detalles de capas y atencion no disponibles |
| Parametros totales | No disponible (el recuento de parametros del Hub no esta verificado) |
| Parametros activos | No disponible |
| Longitud de contexto | 1.048.576 tokens (`max_sequence_tokens`) |
| Tipos de cuantizacion | NVFP4 (formato de 4 bits de NVIDIA); tablas Engram en NVFP4_E4M3_GLOBAL |
| Idiomas soportados | Ingles (`en`) |
| Licencia | other (licencia personalizada; terminos no detallados en la informacion disponible) |
| Formato de pesos | Core de Flare con safetensors como sobre de metadatos (`model.safetensors`, 13.382.711 B) y payloads binarios particionados en `weights/tp2/rank-0`, `weights/tp2/rank-1`, `weights/engram-*` y `deployments/gb202-tp2/rank-*` |
| Vocabulario | 120.832 tokens |
| Tamano del repositorio | 143,3 GB (core total: 138.206.616.166 B) |
| Concurrencia preparada | 8 peticiones simultaneas (`max_active`) |
| Chunk de prefill | 4.096 tokens |
| Decodificacion especulativa | DFly2; anchos de verificacion 1, 2, 4, 6; capacidad de tokens 48; 5 draft tokens |
| Muestreo por defecto | temperature 0.9, top_p 1.0, top_k -1 |
| Graficos capturados | 55 variantes por rango (rank-0 y rank-1) |
| Firma | publisher `aexol`, namespace `aexol`, fingerprint `d2caf039…ec17c`, `development: false` |

## Arquitectura y entrenamiento

La informacion disponible confirma que Hy4.1 Flash es un modelo MoE con cuantizacion NVFP4 y una arquitectura de runtime basada en grafos CUDA capturados (110 grafos en total, 55 por rango). El core incluye cuatro tablas compartidas Engram de tipo NVFP4_E4M3_GLOBAL con un total de 33,19 GiB, que el comando de servicio recomienda mantener en memoria RAM del host (`--embedding-table-storage ram`) para liberar presupuesto de memoria de dispositivo. El sistema de cache gestiona historiales de continuacion y cache latente paginada, con 89,1 GiB de cache capaces de almacenar 5.763.840 tokens KV (aproximadamente 22 sesiones de 262.144 tokens).

No se dispone de datos sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF o DPO. La innovacion tecnica destacable es el uso de decodificacion especulativa DFly2 con verificacion multi-ancho (1, 2, 4 y 6) y un presupuesto de 5 draft tokens, integrada en el propio core junto con los grafos capturados, lo que evita la compilacion en caliente en el host de destino. El checkpoint fuente referenciado es `timbuksu/Hy4.1-flash-NVFP4-FLARE-src@1aa47c201b41311fb0c8af4eb3c8c091347d48c0`.

## Capacidades

- Generacion de texto en ingles con ventana de contexto de 1.048.576 tokens.
- Razonamiento y generacion de codigo: el arnes de evaluacion incluye categorias de chat, codigo, contexto largo (~6k tokens) y listas, con tasas de decodificacion de 129,3 tok/s en chat y 178,1 tok/s en codigo a concurrencia 1.
- Decodificacion especulativa DFly2 integrada, con verificacion de 1, 2, 4 y 6 tokens y 5 draft tokens.
- Servicio HTTP con frontend compatible con la API de OpenAI (`--port 8001`).
- Soporte de streaming de respuestas, incluyendo tokens de razonamiento.
- Concurrencia preparada de hasta 8 peticiones simultaneas mediante grafos capturados.
- Cache KV paginada con capacidad de 5.763.840 tokens.
- No se mencionan capacidades de vision, audio, tool calling ni function calling en la informacion disponible.

## Casos de uso

- Atencion al cliente automatizada en ingles: el modelo puede gestionar conversaciones multi-turno con contexto muy largo gracias a su ventana de 1.048.576 tokens y a una cache de 5,76 millones de tokens KV que permite mantener unas 22 sesiones de 262.144 tokens activas simultaneamente.
- Analisis de documentos extensos: con un contexto de un millon de tokens y un chunk de prefill de 4.096 tokens, es adecuado para resumir o consultar contratos, informes tecnicos o bases de codigo completas en una sola pasada.
- Generacion de codigo en produccion: el arnes de evaluacion mide 178,1 tok/s de decodificacion en tareas de codigo a concurrencia 1, lo que lo hace viable para asistentes de programacion con baja latencia (TTFT p50 de 290 ms en el arnes `owner_bench`).
- Servicio de inferencia con concurrencia moderada: con 8 slots concurrentes preparados y 582,4 tok/s agregados a c=8, encaja en despliegues internos con carga predecible y picos contenidos.
- Evaluacion de decodificacion especulativa: el core expone DFly2 con anchos de verificacion configurables, util para investigar el equilibrio entre tasa de aceptacion de draft tokens y throughput en hardware Blackwell.
- Despliegue reproducible y firmado: el artefacto incluye firma de publisher verificable contra `publisher.json`, lo que permite auditoria de integridad en entornos regulados antes de servir el modelo.
- Procesamiento por lotes de prompts largos: a concurrencia 32 el sistema alcanza 680,8 tok/s agregados, aunque con TTFT p50 de 3.905 ms, adecuado para tareas batch no interactivas.

## Benchmarks y rendimiento

Datos medidos en el host de exportacion (2x RTX PRO 6000 S, 96 GiB cada una) con `flare run --gpus 0,1 --max-concurrency 8 --embedding-table-storage ram --bypass-performance-check`, 8 peticiones de 256 tokens maximos en streaming:

| Nivel | Peticiones | Tokens de salida | Tiempo total | Agregado | TTFT p50 / p95 |
|---|---|---|---|---|---|
| c=1 | 8 | 2.048 | 14,43 s | 142,0 tok/s | 22 ms / 41 ms |
| c=8 | 8 | 2.048 | 3,15 s | 650,3 tok/s | 24 ms / 28 ms |

Datos a traves del proxy de plataforma, con el core servido desde este repositorio (2026-12-27 22:57 UTC, 2x RTX PRO 6000 S de 96 GiB, arnes `owner_bench` suite `all`, 32 peticiones por nivel, `max_tokens` 256, streaming, 96 peticiones totales, 0 errores):

| Nivel | Peticiones | Tokens de salida | Tiempo total | Agregado | Decode pooled / por stream | TTFT p50 / p95 |
|---|---|---|---|---|---|---|
| c=1 | 32 | 7.918 | 60,62 s | 130,6 tok/s | 157,5 / 161,0 tok/s | 290 ms / 497 ms |
| c=8 | 32 | 7.830 | 13,44 s | 582,4 tok/s | 90,3 / 92,9 tok/s | 357 ms / 851 ms |
| c=32 | 32 | 7.634 | 11,21 s | 680,8 tok/s | 90,4 / 92,9 tok/s | 3.905 ms / 9.328 ms |

Decode por prompt a c=1: chat 129,3, codigo 178,1, listas 165,0, contexto largo 168,7 tok/s; TTFT p50 de contexto largo 311 ms.

Arranque en frio medido: descarga del repositorio (128,7 GiB) y arranque completo en 607,7 s; verificacion de datos almacenados 4,7 GiB en 1,1 s; carga de 95,7 GiB de pesos en 16,9 s; 9.170 kernels; 110 grafos; 33,2 GiB de tablas de embedding en RAM; 89,1 GiB de cache.

No se han publicado resultados de benchmarks academicos (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- GPU objetivo: 2x RTX PRO 6000 Blackwell (`gb202`), tensor parallelism 2. Una sola GPU no puede cargar el core.
- Memoria de dispositivo: los pesos TP2 suman aproximadamente 97,4 GB (48.846.185.032 B en rank-0 y 48.599.325.304 B en rank-1), mas el estado de cache KV y los grafos capturados (2,55 GB por rango en `deployments/gb202-tp2`).
- Memoria de host: las cuatro tablas Engram (33,19 GiB) deben residir en RAM si se usa `--embedding-table-storage ram`.
- No cabe en GPU de consumo (RTX 4090, etc.); requiere GPU de datacenter o workstation de 96 GiB.
- Despliegue: exclusivamente mediante `flare run` con `--gpus 0,1`. No se mencionan soporte de vLLM, llama.cpp, Ollama ni TGI; el autor referencia una comparacion con vLLM TP2 bajo el mismo arnes, pero los datos de esa comparacion no estan completos en la informacion disponible.
- Latencia y throughput medidos: 130,6 tok/s agregados a c=1, 582,4 tok/s a c=8 y 680,8 tok/s a c=32; TTFT p50 de 290 ms (c=1) a 3.905 ms (c=32).
- Coste de referencia indicado por el autor: 3,02 USD/h en 2x RTX PRO 6000 S (96 GiB).
- Requiere aprobar la clave del publisher en el primer uso (`--dangerously-approve-key` y `--dangerously-accept-publisher`).

## Comparativa con modelos similares

No se dispone de datos suficientes para una comparativa cuantitativa con modelos de la misma categoria. La informacion proporcionada menciona una comparacion con el mismo modelo servido por vLLM TP2 bajo el mismo arnes, pero los resultados de esa comparacion no estan completos. No se identifican en la informacion disponible alternativas concretas con parametros, contexto y licencia verificables.

## Limitaciones y advertencias

- Idioma: solo ingles (`en`); no hay soporte multilingue documentado.
- Licencia `other` con terminos no detallados: es necesario revisar el texto completo de la licencia antes de cualquier uso comercial.
- El artefacto es un core de runtime atado a hardware concreto (2x RTX PRO 6000 Blackwell, `gb202`, TP2): no es portable a otras configuraciones sin regeneracion.
- La concurrencia maxima preparada es 8; por encima de ese valor no hay grafos capturados y el rendimiento no esta garantizado.
- La firma del publisher exige aprobar una clave y un namespace en el primer uso, lo que introduce un paso manual en el despliegue.
- El recuento de parametros del Hub no esta verificado; no deben inferirse tamano de pesos ni requisitos de VRAM a partir de el.
- No hay datos publicados de sesgos, tasas de alucinacion ni evaluaciones academicas estandar.
- El tiempo de arranque en frio medido fue de 607,7 s incluyendo la descarga de 128,7 GiB.
- La flag `--bypass-performance-check` desactiva la comprobacion de rendimiento de PCIe/IOMMU al arrancar, lo que puede ocultar cuellos de botella del host.
- No se documentan capacidades de tool calling, function calling ni uso como agente.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/aexol/Hy4.1-flash-NVFP4-FLARE-TP2
- Checkpoint fuente referenciado: `timbuksu/Hy4.1-flash-NVFP4-FLARE-src@1aa47c201b41311fb0c8af4eb3c8c091347d48c0` (no se proporciona URL directa en la informacion disponible)
- `publisher.json` (clave publica de firma): en la raiz del repositorio de Hugging Face
- No se han encontrado papers, blogs, repositorios de codigo ni demos adicionales en la informacion disponible.
