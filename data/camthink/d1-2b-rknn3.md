# CamThink/d1-2B-RKNN3

## Resumen
d1-2B-RKNN3 es una conversion al formato RKNN3 del modelo base LiquidAI/d1-2B, orientada a la ejecucion de inferencia multimodal (texto y vision) sobre las NPU Rockchip RK1828 y RK3572. El objetivo del proyecto es despliegue embebido de baja latencia con cuantizacion W4A16, reduciendo el coste computacional mediante una arquitectura multi-bucket sin operacion gather en la NPU.

El artefacto incluye pesos de texto y vision, masks de atencion, embeddings y calibracion especificos para cada chip, junto con un toolkit de conversiones (`rknn3-toolkit 1.2.0`) y un servidor compatible (`neomind-rkllm-server v0.5.9+`). En las mediciones publicadas, la version recomendada alcanza `62.1 ms` para una consulta corta (`S=128`) en RK1828 y `234.5 ms` en RK3572, multiplicando por 4x a 11.6x el rendimiento frente a la version anterior.

El modelo resulta relevante porque demuestra que un modelo multimodal de 2B de parametros puede ejecutarse en silicio embebido con cuantizacion de 4 bits y sin depender de GPU, habilitando casos de decision visual y clasificacion de riesgo en dispositivos con recursos muy limitados.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | No disponible en detalle; heredada de LiquidAI/d1-2B (transformer multimodal) |
| Parametros totales | 2B (derivados del modelo base) |
| Parametros activos | No disponible |
| Longitud de contexto | Multi-bucket dinamico con `S ∈ {128, 256, 512}` y hasta `S=512` tokens |
| Tipos de cuantizacion | Texto: W4A16; Vision recomendada: W4A16 (`16x16`); Vision legacy: W8A16 (`24x24`) |
| Idiomas soportados | No disponibles explicitamente; la model card incluye pruebas en ingles y chino (`S3_zh_iot_fire`) |
| Licencia | `lfm-open-1.0` (etiquetada como `other`) |
| Formato de pesos | RKNN3 (grafo compilado para NPU), safetensors (`d1-2B-s512-rope.safetensors`), binarios (`embed.bin`, `calibration.json`) |

## Arquitectura y entrenamiento
d1-2B-RKNN3 es una conversion de LiquidAI/d1-2B a un grafo RKNN3 compilado para NPU Rockchip. La model card detalla la arquitectura de ejecucion: un modelo de texto con tres buckets dinamicos (`128`, `256` y `512` tokens), `HIDDEN=2048`, `full_attn_mask` y `sliding_attn_mask`, y una rama de vision con cuantizacion W4A16 `16x16` (256x256 -> 64 tokens). La innovacion principal es la eliminacion de la operacion `GatherElements` de la NPU: la seleccion de los 32 slots de lectura se realiza en CPU, lo que reduce el tiempo de Core 0 de `588.95 ms` a aproximadamente `55 ms` en `S=128`.

No se detallan en la informacion disponible los datos de entrenamiento del modelo base (tokens, composicion del dataset, RLHF/DPO). La model card indica que la conversion se realizo con `rknn3-toolkit 1.2.0` y que el modelo base es `LiquidAI/d1-2B`. Se menciona equivalencia bit-identica entre version con y sin gather en pruebas de cajas visuales, y consistencia entre RK1828 y RK3572 dentro de un margen de `0.0005` en tareas de decision (riesgo de incendio, primitivas externas).

## Capacidades
- Generacion de texto multimodal con entrada de imagen (pipeline de vision `16x16` o legacy `24x24`).
- Razonamiento y decision estructurada: la model card reporta tareas de decision como `fire_risk` (`0.9150`), `action=emergency` (`0.9869`) y extraccion de primitivas externas (`days=7.0`).
- Capacidad de grounding visual: deteccion y localizacion de cajas (`boxes`, `bus_box`) con IoU de `0.87993` frente a PyTorch en RK1828 y `0.89713` en RK3572.
- Soporte multilingue parcial: pruebas publicadas en ingles y en chino.
- Ejecucion sobre NPU Rockchip RK1828 (8 core) y RK3572 (1 core nativo `/dev/rknpu3`).
- Compatible con el servidor `neomind-rkllm-server` v0.5.8 (legacy) y v0.5.9+ (recomendado).
- No se mencionan capacidades de tool calling, function calling ni agentes multi-paso en la informacion disponible.

## Casos de uso
- Monitorizacion visual en dispositivo: el modelo procesa imagenes (`bus.jpg`) y genera respuestas y cajas en `136.5 ms` en caliente, apto para camaras locales con NPU RK1828.
- Clasificacion de riesgo en IoT: la prueba `S3_zh_iot_fire` demuestra puntuaciones de riesgo de incendio y accion de emergencia, util en sensores urbanos o industriales.
- Extraccion de datos estructurados: `S4_ext_primitives` produce numeros exactos (`days=7.0`), util para leer documentos y formularios en dispositivos de borde.
- Asistente multimodal embebido: con contexto de hasta 512 tokens, puede atender consultas de imagenes y texto en lenguaje natural interactuando con el servidor rkllm.
- Despliegue en hardware de bajo coste: RK3572 sin coprocesador ejecuta el modelo completo con pico de `1,208 MB` de RAM de host, factible en gateways industriales.
- Coexistencia con otros modelos: en RK1828 convive con `Spark-X2.6-1.7B 64K` dejando `260.35 MB` de DDR libre, util en dispositivos que deben mantener varios modelos activos.
- Evaluacion comparativa de cuantizacion: las diferencias W4A16 frente a W8A16 documentadas permiten a investigadores medir impacto de precision en tareas de decision.

## Benchmarks y rendimiento
Se presentan datos de latencia publicados en la model card (no son benchmarks tipo MMLU/HumanEval/GSM8K, que no se reportan).

| Escenario | RK1828 v0.5.9 (mb512 + 16x16) | RK3572 v0.5.9 | Speedup frente a v0.5.8 (RK1828 / RK3572) |
|---|---:|---:|---:|
| `S1_en_1q_noul` (`S=128`, 41 tok) | `62.1 ms` | `234.5 ms` | 10.9x / 4.9x |
| `S2_en_3q_packed` (`S=256`, 132 tok) | `117.0 ms` | `502.4 ms` | 6.2x / ~6.6x |
| `S5_long_512` (`S=512`, 397 tok) | `243.9 ms` | `1,022.0 ms` | 3.4x / 3.0x |
| `bus.jpg` 4Q frio (`S=256`, 64 vis tok) | `221.2 ms` | `614.3 ms` | 4.2x / 6.0x |
| `bus.jpg` 4Q caliente | `136.5 ms` | `520.5 ms` | 5.3x-6.2x / 6.1x |
| `bus.jpg` `boxes(max=3)` caliente | `152.8 ms` | `543.8 ms` | 5.7x / 5.5x |

| Metrica adicional | RK1828 | RK3572 |
|---|---:|---:|
| DDR libre junto a Spark-X2.6-1.7B 64K | `260.35 MB` | No disponible |
| Pico RAM de host (`VmHWM`) | No disponible | `1,208 MB` |
| IoU `bus_box` frente a PyTorch | `0.87993` | `0.89713` |
| `fire_risk` (`S3_zh_iot_fire`) | `0.9150` | `0.9145` |
| `action=emergency` | `0.9869` | `0.9869` |

No se han publicado resultados de benchmarks academicos (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware
- VRAM/hardware objetivo: NPU Rockchip RK1828 (8 core, coprocesador PCIe `0001:11:00.0`) o RK3572 (1 core nativo `/dev/rknpu3`, sin coprocesador).
- Alma de host en RK3572: pico de `1,208 MB` de RAM (`VmHWM`), con reduccion de `107 MB` frente a v0.5.8.
- Alma DDR en RK1828: `260.35 MB` libres coexistiendo con Spark-X2.6-1.7B 64K.
- No ejecutable en GPU consumer convencional (RTX 4090, A100, H100); los pesos son grafos RKNN3 para NPU, no weights transformers convencionales.
- Herramientas de despliegue: `rknn3-toolkit 1.2.0` para conversion; `neomind-rkllm-server v0.5.9+` (recomendado) o `v0.5.8` (legacy).
- Descarga selectiva con `hf download` incluyendo artefactos por chip: `d1-2B-text-mb512-<chip>-w4a16.*`, `d1-2B-vision-16x16-<chip>-w4a16.*`, `d1-2B.embed.bin`, `d1-2B-s512-rope.safetensors`, `tokenizer.json`, `tokenizer_config.json`, `processor_config.json`, `config.json`, `calibration.json`, `LICENSE` y `README.md`.
- Latencia estimada: `62.1 ms` (1Q `S=128`) en RK1828, `234.5 ms` en RK3572; ~`34 ms/q` a 4Q en RK1828 caliente.
- Almacenamiento: repositorio de `3.8 GB` en Hugging Face.

## Comparativa con modelos similares
| Modelo | Parametros | Contexto | Hardware objetivo | Cuantizacion | Licencia |
|---|---|---|---|---|---|
| CamThink/d1-2B-RKNN3 | 2B (base) | Multi-bucket `S <= 512` | NPU RK1828 / RK3572 | W4A16 / W8A16 (legacy) | `lfm-open-1.0` |
| LiquidAI/d1-2B | 2B | No disponible | GPU/CPU generico | No disponible | No disponible |
| Spark-X2.6-1.7B 64K | 1.7B | 64K | NPU RK1828 | No disponible | No disponible |
| Modelos de vision 2B convencionales (p. ej. PaliGemma, Qwen2-VL-2B) | 2B aprox. | 4K-32K tipico | GPU | FP16/BF16/INT8/INT4 | Variadas |

La comparativa con modelos de vision 2B convencionales es orientativa: no se dispone de datos de rendimiento cruzado en la informacion proporcionada. La ventaja diferencial de d1-2B-RKNN3 es su ejecucion optimizada en NPU Rockchip con W4A16, no disponible en el modelo base LiquidAI/d1-2B ni en los modelos comparados.

## Limitaciones y advertencias
- Licencia `lfm-open-1.0` (etiquetada `other`): es necesario revisar `LICENSE` antes de uso comercial; no es una licencia permisiva generica.
- Los pesos son grafos RKNN3 para NPU Rockchip; no son directamente portables a GPU, CPU x86 o Apple Silicon.
- Debe usarse la version de servidor correspondiente (`v0.5.9+` para mb512; `v0.5.8` solo legacy): mezclar artefactos de versiones distintas puede romper el contrato de E/S.
- Contexto maximo efectivo de 512 tokens: insuficiente para conversaciones o documentos largos.
- Idiomas no declarados formalmente; cobertura verificada solo en ingles y chino.
- Riesgo de alucinacion no cuantificado en la informacion disponible.
- Sesgos del modelo base no documentados en la model card de conversion.
- La cuantizacion W4A16 puede degradar tareas de precision numerica; la model card reporta equivalencias solo en un conjunto limitado de pruebas (`bus_box`, `fire_risk`, `days=7.0`).
- Sin benchmarks academicos publicados (MMLU, HumanEval, GSM8K): no se puede evaluar rendimiento general frente a modelos de 2B convencionales.
- Modelo con 23 descargas y 0 likes en Hugging Face: ecosistema y soporte comunitario limitados.
- La cache de vision caliente (`136.5 ms`) depende de reutilizacion de imagen; en frio la latencia sube a `221.2 ms` en RK1828.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/CamThink/d1-2B-RKNN3
- Modelo base: https://huggingface.co/LiquidAI/d1-2B
- Otros enlaces (papers, blog, repos, demos): no disponibles en la informacion proporcionada.
