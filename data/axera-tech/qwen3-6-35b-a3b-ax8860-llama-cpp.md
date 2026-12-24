# AXERA-TECH/Qwen3.6-35B-A3B-AX8860-llama.cpp

## Resumen

Qwen3.6-35B-A3B-AX8860-llama.cpp es una distribucion cuantizada y optimizada del modelo Qwen3.6-35B-A3B, publicada por AXERA-TECH para ejecutarse en los aceleradores NPU AX8860 / AX8860P mediante llama.cpp y la libreria ggml-axera. El modelo base es un transformer de mezcla de expertos (MoE) con 256 expertos y aproximadamente 3.000 millones de parametros activos, capaz de procesar texto y imagenes con ventanas de contexto de hasta 256K tokens. La distribucion incorpora decodificacion especulativa DFlash2, cache de prefijos multirronda y servicio compatible con la API de OpenAI.

Su relevancia actual radica en que demuestra la inferencia eficiente de un modelo MoE multimodal de ~35B parametros totales sobre hardware edge/accelerator de AXERA, con cifras medidas en placa real: hasta 266 t/s en decodificacion con DFlash2, prefill de ~5.280 t/s en 4K y ~1.955 t/s en 122K, y solo ~26 GiB de CMM para 8 usuarios concurrentes con 256K de contexto unificado. Todo ello con licencia Apache-2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (256 expertos, activacion ~3B) con vision encoder (mmproj) para entrada imagen-texto |
| Parametros totales | ~35B (segun nombre Qwen3.6-35B-A3B; la model card no desglosa cifras exactas) |
| Parametros activos | ~3B |
| Longitud de contexto | Hasta 256K tokens (por defecto 32K en perfiles base; soporta 128K y 256K) |
| Tipos de cuantizacion | NVFP4 para pesos; KV Cache FP8; GDN en FP32 (verificacion sin perdida) |
| Idiomas soportados | Chino (zh) e ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (libreria llama.cpp); vision encoder en mmproj; repo ~24.8 GB |

## Arquitectura y entrenamiento

Se trata de un transformer de mezcla de expertos con 256 expertos y ~3B parametros activos por token, combinado con un encoder de vision que permite entradas image-text-to-text. La model card no detalla la composicion del dataset de entrenamiento ni si el modelo base fue afinado con RLHF o DPO; esa informacion no esta disponible. Si se documenta la existencia de un modo de razonamiento (etiquetas think) que puede activarse o desactivarse, por defecto desactivado en los perfiles de alto rendimiento.

La contribucion principal de esta publicacion es la integracion con ggml-axera: pesos NVFP4 ejecutados en NPU AX8860, decodificacion especulativa DFlash2 (draft kernel que predice 7 tokens en paralelo, block_size=8, verificacion con kernel fusionado dinamico de 40 capas y LM Head ArgMax-Only), FP8 KV Cache, caches de prefijos LCP multirronda por slot y Prompt Cache RAM cross-slot. Ademas soporta concurrencia nativa de 4 y 8 vias con operadores dedicados (`4x8` y `8x4`).

## Capacidades

- Generacion de texto y conversacion multirronda con hasta 256K tokens de contexto.
- Razonamiento matematico y derivaciones paso a paso (benchmarks propios con el prompt de series de Maclaurin).
- Generacion de codigo (SVG, codigo general, edicion/copia de codigo) con velocidades de 153-266 t/s.
- Generacion de JSON estructurado y tablas.
- Entrada multimodal image-text-to-text mediante mmproj (ViT de alta precision o modo 640x480 rapido).
- Modo de razonamiento opcional mediante etiquetas think, configurable con `REASONING=auto` o `off`.
- Servicio compatible con la API de OpenAI (`/v1/chat/completions`).
- Decodificacion especulativa DFlash2 activada por defecto para acelerar inferencia.
- Concurrencia multiusuario (`-np 4`, `-np 8`) con aislamiento por slot.
- Cache de prefijos multirronda con reutilizacion reportada del 92,89% en un usuario y 94,65% en 4 concurrentes.

## Casos de uso

- Asistencia de programacion local (Coding Agent / MCP): con el perfil `agent-128k` (128K de contexto, 8 checkpoints y 4 GB RAM cache), el modelo mantiene contexto prolongado de un proyecto, ejecuta tool calling y reanuda sesiones con reutilizacion de prefijo cercana al 93%, lo que acelera el TTFT hasta 157x en retornos a contextos largos.
- Servicio multiusuario en placa AX8860P: con `-np 4` o `-np 8` y KV unificado de 256K ocupando ~26 GiB de CMM, se pueden atender equipos de desarrollo o agentes paralelos con throughput agregado de 344-585 t/s segun carga.
- Analisis de documentos extensos: el perfil `single-256k` permite procesar documentos largos (hasta 256K tokens) con necesidad de recall preciso (la model card reporta recall exacto en 122K tipo "aguja en el pajar") y solo ~26 GiB de CMM.
- Comprension de imagen en el borde: el encoder ViT permite describir imagenes y responder preguntas visuales (`sh run.sh -i bus.jpg "请描述这张图片。"`), con modo rapido 640x480 (116 ms frente a 277 ms).
- Generacion estructurada para pipelines internos: la alta velocidad en JSON/tablas (249 t/s con DFlash2) y el modo conversacional la hacen apta para llenado de formularios, extraccion de entidades y salidas estrictas.
- Razonamiento matematico asistido: derivaciones largas (1.536 tokens de salida en el ejemplo) a 223 t/s con aceptacion del 83,3%, util en herramientas educativas o de verificacion simbolica offline.
- Prototipado de asistentes privados sin salida a la nube: el despliegue en placa con servidor OpenAI-compatible y cache persistente en SSD permite mantener datos en local.

## Benchmarks y rendimiento

Los datos disponibles corresponden a benchmark de inferencia en hardware AX8860P (4 nucleos NPU, LPDDR5X-7500, 48 GiB CMM, SDK V0.9.0+), no a benchmarks academicos de calidad del modelo base (MMLU, HumanEval, GSM8K). No se han publicado resultados de benchmarks en la informacion disponible para dichas metricas.

Rendimiento de inferencia reportado:

| Escenario | Configuracion | Resultado |
|---|---|---|
| Prefill 4K | Sin投机 | ~5.280 t/s |
| Prefill 18K | Sin投机 | 3.750 t/s |
| Prefill 118K-122K | Sin投机 | 1.955-1.995 t/s |
| Decode baseline | Sin投机, 4K-256K | 73,8-74,0 t/s |
| Decode DFlash2, geometria SVG | 512 / 1.024 tok | 218,8 / 206,0 t/s |
| Decode DFlash2, series de Maclaurin | 1.536 tok | 223,0 t/s |
| Decode DFlash2, JSON/tabla | 512 tok | 249,3 t/s |
| Decode DFlash2, seq continua | 512 tok | 266,2 t/s |
| 4 concurrentes, codigo/mates | `-np 4`, `4x8` DFlash2 | 344,8-412,7 t/s agregado (91,2-106,2 por usuario); pico 512,1-585,7 t/s |
| 8 concurrentes, codigo/mates | `-np 8`, `8x4` DFlash2 | 372,2-422,7 t/s agregado (48,0-53+ por usuario); pico 460,4-520,7 t/s |
| Cache de prefijos, 1 usuario | 118K RAM Cache | reutilizacion 92,89%; retorno 640 ms; TTFT x157 |
| Cache de prefijos, 4 usuarios | 59,4K cross-slot | reutilizacion 94,65%; retorno 402 ms |
| CMM, paquete completo | — | ~22,8 GB |
| CMM, 128K single | — | 24,8 GiB |
| CMM, 4/8 concurrentes + 256K KV unificado | — | 26,0-26,1 GiB |

## Requisitos de hardware

- Hardware objetivo: placa AX8860 / AX8860P con SDK `V0.9.0+` (minimo `V0.5.1+`), LPDDR5X-7500 y 48 GiB CMM. No es un modelo para GPU convencional en esta presentacion.
- CMM requerida: ~22,8 GB para el paquete completo, 24,8 GiB para 128K a un usuario y 26,0-26,1 GiB para 8 usuarios con 256K de KV unificado. Queda ~22 GiB libres en 48 GiB para vision encoder o segundo modelo.
- No cabe en GPU consumer (RTX 4090, etc.) tal cual se distribuye, porque el formato NVFP4 y los kernels son especificos de NPU AX8860.
- Despliegue: llama.cpp con ggml-axera, servidor OpenAI-compatible via `run.sh`, y `ax-model-manager >= v0.8.5` con `model.json` para presets (default, agent-128k, single-128k-think, single-256k, multi-4, multi-8).
- Arranque en frio: ~35 segundos (pesos NVFP4, mmproj y draft model DFlash2).
- Latencia/throughput: ver seccion anterior. Retorno de contexto cacheado en 402-640 ms; TTFT en retorno a contexto largo con aceleracion x157.
- Opciones adicionales: `DFLASH=0` para desactivar decodificacion especulativa; `CACHE_DIR` para persistir Prompt Cache en SSD (32 GiB por defecto); `VIT=640x480` para encoding de imagen rapido.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Rendimiento reportado |
|---|---|---|---|---|---|
| Qwen3.6-35B-A3B-AX8860-llama.cpp (este) | ~35B totales / ~3B activos (MoE) | 256K | Apache-2.0 | GGUF para llama.cpp + ggml-axera (AX8860) | 74-266 t/s segun modo; 26 GiB CMM para 8 concurrentes |
| Qwen/Qwen3.6-35B-A3B (modelo base) | ~35B totales / ~3B activos (MoE) | no disponible | Apache-2.0 | pesos originales Qwen | no disponible en esta informacion |
| incoai/Qwen3.6-35B-A3B-DFlash2 (draft) | no disponible (modelo borrador) | no disponible | Apache-2.0 | Hugging Face | block_size=8, n_max=7; usado con este paquete |

No se dispone de datos de otros modelos de la misma categoria en la informacion proporcionada; la unica comparativa directa disponible es con el modelo base y el modelo borrador DFlash2 utilizados.

## Limitaciones y advertencias

- El modelo esta restringido a un lenguaje especifico: chino (zh) e ingles (en) segun la model card; no se garantiza soporte de calidad para otros idiomas, incluido el castellano.
- El perfil por defecto desactiva el modo de razonamiento (`--reasoning off`); el uso de etiquetas think debe gestionarse explicitamente con `REASONING=auto`.
- El rendimiento publicado corresponde a medidas del fabricante sobre AX8860P con SDK concreto (`V0.9.0+`) y pesos NVFP4 (formato propietario AXERA). NO es trasladable a GPUs NVIDIA/AMD ni a entornos CPU estandar sin adaptacion.
- La cuantizacion NVFP4 es cuantizacion de 4 bits; aunque se reporta validacion "sin perdida" en estado GDN, el modelo no reproduce bit a bit la precision FP32 del modelo base en todas las capas, por lo que puede haber degradacion en tareas delicadas de razonamiento.
- Advertencia sobre la longitud de contexto efectiva: los perfiles multiusuario reparten los 256K entre slots (64K por slot en `multi-4`, 32K en `multi-8`).
- La decodificacion especulativa DFlash2 depende de la tasa de aceptacion; en escenarios de alta entropia la model card indica un modo de "autoguardado" que cae automaticamente a velocidad base. No se garantiza aceleracion en generaciones muy creativas o alta temperatura.
- El modelo tiende a alucinar como cualquier LLM; no se reportan evaluaciones de factualidad.
- Los pesos requieren `sh` para ejecucion porque el paquete descargado no trae permisos de ejecucion. Usarse en produccion sin revisar scripts de arranque.
- El servicio debe exponer un endpoint OpenAI-compatible; limitarlo a la red interna si no se implanta autenticacion adicional.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/AXERA-TECH/Qwen3.6-35B-A3B-AX8860-llama.cpp
- Modelo base: https://huggingface.co/Qwen/Qwen3.6-35B-A3B
- Draft model DFlash2: https://huggingface.co/incoai/Qwen3.6-35B-A3B-DFlash2
- ax-model-manager: https://github.com/AXERA-TECH/ax-model-manager
- README en ingles: dentro del repo como `README_EN.md`
