# 0xBakeer/TandemLLM-Hy4.1-flash-EXL3-3.5

## Resumen

TandemLLM-Hy4.1-flash-EXL3-3.5 es una cuantizacion en formato EXL3 (exllamav3) del modelo tencent/Hy4.1-flash, publicada por el usuario 0xBakeer el 24 de diciembre de 2026. El checkpoint original es un modelo MoE de tipo LatentMoE con 220.000 millones de parametros totales y 11.300 millones activos por token, al que la cuantizacion reduce a un pack de 112,40 GB con una media de 3,56 bits por peso en las capas cuantizadas.

La relevancia de esta ficha radica en que el pack agrupa en un unico repositorio el tronco LatentMoE cuantizado, las cuatro tablas Engram SSD (64.000 millones de parametros en precision completa en origen), una torre de vision SigLIP2 de 27 capas y un drafter DFly2.1 de 5 capas embebido para decodificacion especulativa, lo que permite servir el modelo sin descargar artefactos adicionales. El autor reporta metricas de rendimiento medidas sobre un NVIDIA DGX Spark (GB10, 128 GB de memoria unificada) con TandemEngine v0.26.0.

El modelo base se posiciona en el espacio de modelos de razonamiento y generacion de texto de gran escala con ventana de contexto muy larga (262.144 tokens en el perfil de servicio reportado), pensado para despliegues en hardware de memoria unificada de gran capacidad mas que en GPU consumer.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (LatentMoE) con tablas Engram SSD, torre de vision SigLIP2 y drafter DFly2.1 embebido |
| Parametros totales | 35.661.846.205 de pesos en metadatos del Hub; 220.000 millones en el tronco LatentMoE segun la model card (mas 64.000 millones en tablas Engram) |
| Parametros activos | 11.300 millones por token (tronco LatentMoE) |
| Longitud de contexto | 262.144 tokens en el perfil de servicio reportado (`hy41-3.56`) |
| Tipos de cuantizacion | EXL3 con media de 3,56 bits por peso: 3,5 bits en expertos MoE enrutados y proyecciones de query del indexador disperso; 5 bits en atencion, expertos compartidos, proyecciones densas y latentes, output head, torre de vision SigLIP2, `logit_correction` y `mtp_fusion.eh_proj`; 3 bits en MLPs del drafter DFly2.1; 5 bits por valor en las tablas Engram; BF16/FP32 en embeddings, normas, proyecciones Engram, attention sinks y tensores escalares/reja del drafter; FP16 en pesos de router |
| Idiomas soportados | no disponible |
| Licencia | tencent-hy-license (licencia `other`) |
| Formato de pesos | safetensors (EXL3); `model-00001..00009-of-00009.safetensors` (71,37 GB), `engram.layers.{1,11,21,31}.safetensors` (40,92 GB) y 9 ficheros de indice, configuracion, tokenizer y metadatos (0,11 GB) |

## Arquitectura y entrenamiento

El modelo base es un MoE de arquitectura LatentMoE con 220.000 millones de parametros totales y 11.300 millones activos por token. A esto se suman cuatro tablas Engram de tipo SSD (`K=5`, `mul1`, `target="stored"`), que en el checkpoint BF16 de origen ocupan 64.000 millones de parametros y que en este pack se almacenan a 5 bits por valor en ficheros safetensors independientes. El pack incorpora tambien una torre de vision SigLIP2 de 27 capas y un drafter DFly2.1 de 5 capas con `block_size=8` (7 tokens propuestos por ronda), fusion `fuse012` y correccion de logits de rango 128, utilizado para decodificacion especulativa.

La conversion se realizo desde `tencent/Hy4.1-flash` (revision `0db36964`) con exllamav3 1.6.7 y un parche propio (`convert/exllamav3-1.6.7-hy4.1-flash.patch`) que anade la conversion de Hy4.1-flash y el scoring sin cache. El pack cubre los 1.968 tensores de los 1.968 del checkpoint BF16 original de 440,53 GB, con 62.976 proyecciones de expertos MoE y 783 marcadores escalares `mul1` verificados en `quality/audit.json`. El autor indica que la calibracion se ajusto para evitar el "rank starvation" en los expertos MoE especializados en codigo y tool calling; el detalle completo del procedimiento de calibracion y de la cobertura de router no aparece en la informacion proporcionada. No se dispone de datos sobre el corpus de preentrenamiento del modelo base, numero de tokens, composicion del dataset ni si hubo fases de RLHF o DPO.

## Capacidades

- Generacion de texto conversacional y de codigo, con soporte de modo de razonamiento configurable (`reasoning_effort=medium`) y etiquetas think en la salida del modo pensamiento.
- Llamadas a herramientas nativas en paralelo: la model card reporta 2-3 llamadas paralelas por ronda con argumentos JSON validos y `tool_calls` limpios (clave `argkey`).
- Razonamiento multi-turno con reutilizacion de cache de prefijo: en el escenario reportado de un turno de seguimiento con 5.600 tokens de system prompt se obtiene un TTFT de 0,45 s con un 97,2 % de cache reutilizada.
- Capacidad de vision mediante la torre SigLIP2 de 27 capas integrada (OCR y reconocimiento de color y forma reportados como exactos en el test de concurrencia del autor).
- Ventana de contexto larga con recuperacion tipo "needle in a haystack" reportada al 100 % de acierto hasta 127.100 tokens.
- Decodificacion especulativa integrada mediante el drafter DFly2.1, sin necesidad de descargar un modelo aparte.
- Capacidades multilingues: no disponibles en la informacion proporcionada.

## Casos de uso

- Atencion al cliente automatizada: el modelo gestiona conversaciones multi-turno con prompts de sistema extensos y reutilizacion de cache de prefijo; el autor mide 0,45 s de TTFT en el tercer turno con 5.600 tokens de contexto de sistema ya cacheados.
- Generacion de codigo en produccion: el pack soporta tool calling nativo en paralelo y decodificacion especulativa que, segun la model card, multiplica por 2,08 la velocidad de decodificacion en tareas de codigo (51,5 tok/s frente a 24,8 tok/s sin drafter), lo que lo hace adecuado para pipelines de generacion de codigo con llamadas a herramientas.
- Analisis de documentos largos y resumenes tecnicos: con 262.144 tokens de ventana y un prefill frio estable de ~1.300 tok/s hasta 127.100 tokens, permite resumir manuales, informes o expedientes completos en una sola pasada.
- Procesamiento de documentos con imagenes (OCR y extraccion estructurada): la torre SigLIP2 integrada resuelve capturas o escaneos en 0,65-0,85 s de TTFT a resoluciones de 768x256 y 800x450, y 2,62 s a 1600x900.
- Agentes con razonamiento multi-paso: combina modo de razonamiento, tool calling paralelo y contexto largo, lo que permite mantener el historial completo de un flujo agente sin truncar.
- Servicio multi-usuario en hardware de memoria unificada: el perfil reportado soporta 8 carriles concurrentes con 93,7 tok/s E2E agregados a 256 tokens por peticion, con 71,3 GiB de asignacion total tras la carga.
- Busqueda y recuperacion sobre corpus extensos (RAG de contexto largo): la reutilizacion de cache de prefijo reduce el TTFT a 0,21-0,25 s en prefijos de 35.700 a 127.100 tokens.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. Los unicos datos publicados son metricas de rendimiento de inferencia medidas por el autor con TandemEngine v0.26.0 sobre un DGX Spark (GB10, 128 GB):

| Carga | Configuracion | Rendimiento medido | Notas |
|---|---|---|---|
| Decodificacion simple de una peticion | `B=1`, greedy, sin think | 24,8 tok/s | 40,4 ms/tok |
| Codigo (512 tokens) | `B=1`, DFly2.1 + lookup, greedy | 51,5 tok/s | 2,08x sobre decodificacion simple |
| Resumen tecnico (3.744 -> 600 tokens) | `B=1`, DFly2.1 + lookup, greedy | 36,0 tok/s (39,7 en caliente) | TTFT 2,97 s (1.262 tok/s) |
| Resumen con razonamiento (3.741 -> 600 tokens) | `B=1`, `reasoning_effort=medium` | 38,2 tok/s | TTFT 2,93 s (1.278 tok/s) |
| Decodificacion concurrente (2 x 256 tokens) | `B=2`, greedy | 51,4 tok/s E2E | 54,0 tok/s en ventana de decodificacion |
| Decodificacion concurrente (4 x 256 tokens) | `B=4`, greedy | 65,0 tok/s E2E | 65,9 tok/s en ventana |
| Decodificacion concurrente (8 x 256 tokens) | `B=8`, greedy | 93,7 tok/s E2E | 97,8 tok/s agregados |
| Ronda de borrador DFly2.1 (`Q=7`) | `B=1/2/4/8` | 5,4 / 6,0 / 7,2 / 10,8 ms | 1,35 ms por carril a `B=8` |
| Prefill frio a 127.100 tokens | escalado 2,8k a 127,1k | ~1.307 tok/s | 100 % de acierto NIAH |

## Requisitos de hardware

- VRAM/memoria: el pack pesa 112,40 GB en disco y el perfil reportado ocupa 68,4 GiB en pesos y 71,3 GiB de asignacion total tras la carga (72,4 GiB tras 72 peticiones concurrentes de hasta 127.000 tokens de contexto). No cabe en GPU consumer convencional; requiere un minimo practico de ~80 GB de memoria para el perfil reportado.
- GPU recomendadas: la configuracion de referencia del autor es un unico NVIDIA DGX Spark (GB10, 128 GB de memoria unificada). Alternativas equivalentes por memoria son H100 NVL (94 GB), H200 (141 GB) o un nodo con dos A100 80 GB, aunque el autor solo publica mediciones en GB10.
- GPU consumer: no cabe en RTX 4090 (24 GB) ni en GPUs de 48 GB; el pack completo de 112,40 GB excede la memoria de cualquier GPU consumer actual.
- Opciones de despliegue: exllamav3 1.6.7 con el parche `convert/exllamav3-1.6.7-hy4.1-flash.patch` (el exllamav3 sin parche no carga el pack), TandemEngine v0.26.0 con el perfil `hy41-3.56` y TandemApp v0.21.0. No se menciona soporte para vLLM, llama.cpp, Ollama ni TGI en la model card.
- Latencia y throughput: los valores medidos se recogen en la tabla de la seccion de benchmarks (24,8 a 93,7 tok/s segun concurrencia y modo, TTFT de 0,21-0,45 s con cache de prefijo caliente y ~2,9 s en frio para prefijos de ~3.700 tokens).

## Comparativa con modelos similares

| Modelo | Parametros totales / activos | Contexto | Cuantizacion | Licencia | Estado |
|---|---|---|---|---|---|
| TandemLLM-Hy4.1-flash-EXL3-3.5 | 220B tronco + 64B Engram / 11,3B activos | 262.144 tokens (perfil reportado) | EXL3 3,56 bits/medio, 112,40 GB | tencent-hy-license | Publicado (101 descargas, 4 likes) |
| tencent/Hy4.1-flash | 220B tronco + 64B Engram / 11,3B activos | no disponible | BF16 (440,53 GB) | tencent-hy-license | Modelo base, publicado |
| Otras cuantizaciones de Hy4.1-flash | mismas del base | no disponible | no disponible | tencent-hy-license | no disponible |

No se dispone de informacion sobre modelos comparables de otros desarrolladores con la misma arquitectura o el mismo tamano (220B MoE con tablas Engram) en el material proporcionado.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la informacion proporcionada; el checkpoint no incluye evaluaciones de sesgo.
- Riesgo de alucinacion: no se han publicado evaluaciones de fidelidad; aunque se reporta un 100 % de acierto en NIAH, esto mide recuperacion de informacion presente en el contexto, no correctitud de conocimiento interno.
- Idioma y cobertura multilingue: los idiomas soportados figuran como no disponibles, por lo que no se puede garantizar el rendimiento en castellano u otros idiomas distintos del ingles sin evaluacion propia.
- Licencia: `tencent-hy-license` (categoria `other`); no se especifican los terminos de uso comercial en la informacion disponible y deben revisarse antes de un despliegue en produccion.
- Compatibilidad de software: exllamav3 1.6.7 sin parche no carga el pack; el despliegue exige aplicar el parche de `convert/` o usar TandemEngine/TandemApp. No hay soporte documentado para ecosistemas de inferencia alternativos.
- Memoria: el perfil de 262.144 tokens y 8 carriles consume 71,3 GiB tras la carga y 72,4 GiB bajo estres, con 0,0 GiB de picos por encima; hardware con menos de ~80 GB de memoria requerira reducir el contexto o los carriles.
- El drafter DFly2.1 ocupa 3 bits, por debajo del resto de componentes, lo que puede introducir degradacion adicional en la decodificacion especulativa; el autor no publica evaluaciones de calidad especificas para el modo con drafter.
- Metadatos inconsistentes: los parametros totales del Hub (35.661.846.205) no coinciden con los 220B + 64B descritos en la model card, probablemente porque el conteo del Hub no refleja el checkpoint completo; conviene tratarlo como referencia aproximada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/0xBakeer/TandemLLM-Hy4.1-flash-EXL3-3.5
- Modelo base: https://huggingface.co/tencent/Hy4.1-flash
- TandemEngine v0.26.0: https://github.com/TandemLLM/TandemEngine/releases/tag/v0.26.0
- TandemApp v0.21.0: https://github.com/TandemLLM/TandemApp/releases/tag/v0.21.0
- Parche de conversion: `convert/exllamav3-1.6.7-hy4.1-flash.patch` dentro del repositorio del modelo
- Auditoria de calidad de la conversion: `quality/audit.json` dentro del repositorio del modelo
