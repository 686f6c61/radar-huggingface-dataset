# johnlockejrr/orcarouter-Qwen3.8-Flash-Next-Uncensored-loom

## Resumen

`orcarouter-Qwen3.8-Flash-Next-Uncensored-loom` es un paquete de despliegue para el runtime AMD Loom (hrx-loom) que empaqueta los pesos del modelo `orcarouter/Qwen3.8-Flash-Next-Uncensored`, un derivado "abliterado" (sin censura) del modelo base `Qwen/Qwen3.8-Flash-Next` de Qwen. El autor, johnlockejrr, no entrena pesos nuevos: su aportacion es un paquete Loom IR (representacion intermedia) con programas de inferencia optimizados, junto con los pesos GGUF cuantizados en UD-Q4_K_XL y un proyector multimodal en F16.

El paquete esta pensado especificamente para hardware AMD Strix Halo (APU con GPU Radeon 8060S), y combina decodificacion especulativa mediante un drafter MTP compartido (multi-token prediction) en Q8_0, junto con kernels optimizados para prefill y decode. Segun la model card, ofrece mejoras de hasta un 32 % en decodificacion y hasta un 252 % en prefill frente a llama.cpp con los mismos pesos, lo que lo convierte en una opcion interesante para quienes despliegan modelos grandes en hardware AMD integrado.

La relevancia actual del paquete radica en que demuestra un stack de inferencia alternativo a llama.cpp para GPUs/APUs AMD, con soporte de vision (image-text-to-text) y una licencia MIT permisiva. El modelo no incluye datos publicados sobre arquitectura interna, numero de parametros ni composicion del dataset de entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (base Qwen3.8-Flash-Next); no se detalla si es MoE o denso |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (se han medido escenarios de hasta 32k tokens en benchmarks) |
| Tipos de cuantizacion | UD-Q4_K_XL (pesos de texto, 5 shards); F16 (proyector mmproj); Q8_0 (drafter MTP) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (texto y vision), Loom IR (programas) |
| Runtime objetivo | hrx-loom >= 0.3.0 sobre AMD Strix Halo |
| Decodificacion especulativa | Si, MTP compartido con profundidad 3 |
| Multimodalidad | Si (vision, image-text-to-text) |

## Arquitectura y entrenamiento

El paquete no aporta informacion sobre el entrenamiento del modelo base. Se sabe que `Qwen3.8-Flash-Next` es la arquitectura de partida de Qwen, y que `orcarouter` publico una version "abliterated/uncensored" de esos pesos, es decir, con las direcciones de rechazo eliminadas mediante tecnicas de abliteracion. No se dispone de datos sobre numero de tokens de entrenamiento, composicion del dataset ni si hubo RLHF o DPO.

La innovacion tecnica del paquete reside en la capa de inferencia. Los programas Loom IR (graft del catalogo `loom-fun/unsloth-Qwen3.8-Flash-Next-loom`, commit `93d2bc98`) incluyen carriles de prefill por expertos, decode fusionado con GDN (probablemente "gated delta network" o similar) y cache PLE. La decodificacion especulativa usa un drafter MTP compartido en Q8_0 con profundidad 3, lo que permite generar varios tokens por pasada y aceptar aproximadamente el 65,5 % de los tokens redactados. El paquete incluye tambien un proyector multimodal F16 para entrada de imagenes al estilo OpenAI (`image_url`).

## Capacidades

- Generacion de texto y conversacion multi-turno.
- Razonamiento con modo "thinking" activable o desactivable mediante `chat_template_kwargs.enable_thinking`.
- Procesamiento de imagenes (image-text-to-text) mediante el proyector mmproj F16 y entradas `image_url` estilo OpenAI.
- Decodificacion especulativa con MTP para acelerar la generacion.
- Pesos sin censura (abliterated): el modelo no aplica los rechazos tipicos del modelo base.
- Soporte de servidor compatible con la API de chat completions de OpenAI (`/v1/chat/completions`).
- No se documenta soporte explicito de tool calling, function calling ni capacidades de agente multi-paso.
- Capacidades multilingues: no disponibles.

## Casos de uso

- Despliegue local en APUs AMD Strix Halo: el paquete esta optimizado para Radeon 8060S y hrx-loom 0.3.0, por lo que permite servir un modelo multimodal de gran tamano en hardware integrado sin GPU dedicada.
- Procesamiento de documentos largos con vision: la entrada de imagenes y los escenarios de prefill medidos hasta 32k tokens permiten analizar capturas, PDFs escaneados o diagramas junto con texto.
- Asistentes conversacionales sin filtros de rechazo: util para investigacion sobre comportamiento de modelos, red teaming o generacion creativa donde los rechazos del modelo base resultan limitantes.
- Evaluacion comparativa de runtimes de inferencia: el paquete incluye benchmarks reproducibles frente a llama.cpp, lo que lo hace util para medir el rendimiento de Loom frente a alternativas en el mismo hardware.
- Servicio de inferencia con throughput agregado: los benchmarks de 4 streams (72,2 tok/s agregados) lo hacen apto para servir varias peticiones concurrentes en un unico nodo.
- Prototipado de pipelines multimodales: la API compatible con OpenAI simplifica la integracion en aplicaciones existentes que ya usan ese formato.
- Investigacion sobre decodificacion especulativa: el drafter MTP compartido y la tasa de aceptacion publicada permiten estudiar el impacto de esta tecnica en hardware AMD.

## Benchmarks y rendimiento

Los datos publicados comparan Loom frente a llama.cpp con los mismos pesos UD-Q4_K_XL en Strix Halo (Radeon 8060S, Pop!_OS 24.04), con medias de 3 sesiones y thinking desactivado.

| Metrica | llama.cpp | Loom | Margen vs mejor llama.cpp |
|---|---|---|---|
| Decode tok/s, prompt corto | 34,6 | 45,5 | +32 % |
| Decode tok/s, contexto 2k | 32,7 | 41,0 | +25 % |
| Decode tok/s, contexto 32k | 25,9 | 41,6 | +61 % |
| Prefill tok/s, documento 1k | 465,4 | 1336,4 | +187 % |
| Prefill tok/s, documento 2k | 496,9 | 1547,3 | +211 % |
| Prefill tok/s, documento 8k | 508,3 | 1592,4 | +213 % |
| Prefill tok/s, documento 16k | 480,4 | 1538,8 | +220 % |
| Prefill tok/s, documento 32k | 432,6 | 1522,3 | +252 % |
| 4 streams, decode agregado tok/s | 60,1 | 72,2 | +20 % |
| Tokens redactados aceptados (spec decoding) | no aplica | 65,5 % | no aplica |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- Hardware objetivo: AMD Strix Halo (APU con Radeon 8060S), memoria unificada; el paquete esta calibrado para el preset de 85 W (228 GB/s de ancho de banda, 43,8 TFLOP/s).
- VRAM estimada: no disponible de forma explicita; los pesos de texto son 5 shards UD-Q4_K_XL, mas un mmproj F16 y un drafter Q8_0, lo que sugiere un consumo de memoria en el rango de decenas de GB en memoria unificada.
- GPU dedicadas: no se documenta soporte para A100, H100 ni RTX 4090; el runtime hrx-loom apunta a AMD (amdgpu).
- Consumer GPU: no se indica compatibilidad con GPUs de consumo NVIDIA; el foco es AMD integrado.
- Opciones de despliegue: hrx-loom >= 0.3.0 (via `pipx install "hrx-loom[hf]>=0.3.0"`), con `loom-fetch` y `loom-serve`. Tambien se ha comparado con llama.cpp (ROCm b12588) usando los mismos pesos.
- Latencia y throughput: decode de 45,5 tok/s en prompt corto, prefill de hasta 1592 tok/s en documentos de 8k, y 72,2 tok/s agregados con 4 streams.
- Nota del autor: no usar `--parameter_mode=preload` en hrx-loom 0.3.x y ejecutar solo un servidor con uso de GPU a la vez en Strix Halo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| orcarouter-Qwen3.8-Flash-Next-Uncensored-loom | no disponible | no disponible | 45,5 tok/s decode en Strix Halo | MIT | Hugging Face (paquete Loom) |
| Qwen/Qwen3.8-Flash-Next (base) | no disponible | no disponible | no disponible | no disponible | Hugging Face |
| orcarouter/Qwen3.8-Flash-Next-Uncensored (pesos originales) | no disponible | no disponible | no disponible | no disponible | Hugging Face |
| unsloth/Qwen3.8-Flash-Next-GGUF | no disponible | no disponible | no disponible | no disponible | Hugging Face |

No se dispone de datos suficientes para comparar parametros, contexto ni rendimiento de calidad con alternativas de la misma categoria.

## Limitaciones y advertencias

- El modelo es una version "abliterated/uncensored": no aplica los rechazos del modelo base, lo que puede producir contenido inapropiado, ofensivo o danino sin filtro. Requiere moderacion externa en produccion.
- No se dispone de informacion sobre sesgos, datos de entrenamiento ni evaluaciones de seguridad.
- Riesgo de alucinacion no cuantificado; no hay benchmarks de calidad publicados.
- Idiomas soportados no documentados; no se garantiza un rendimiento multilingue uniforme.
- El paquete esta atado al runtime hrx-loom y al hardware Strix Halo; no es portable a otras GPUs sin adaptacion.
- El autor advierte de no servir los pesos Q8_0 de texto en Strix Halo para esta familia, y de no usar `--parameter_mode=preload` en hrx-loom 0.3.x.
- La licencia MIT se aplica al paquete, pero la procedencia y licencia de los pesos base (Qwen3.8-Flash-Next y la version uncensored) no se detallan en la informacion disponible; conviene verificar antes de uso comercial.
- El repositorio tiene 0,0 GB de tamano reportado y solo 1 like, lo que sugiere poca validacion comunitaria.

## Enlaces

- Paquete Loom: https://huggingface.co/johnlockejrr/orcarouter-Qwen3.8-Flash-Next-Uncensored-loom
- Pesos GGUF companion: https://huggingface.co/johnlockejrr/orcarouter-Qwen3.8-Flash-Next-Uncensored-GGUF
- Modelo uncensored original: https://huggingface.co/orcarouter/Qwen3.8-Flash-Next-Uncensored
- Modelo base Qwen: https://huggingface.co/Qwen/Qwen3.8-Flash-Next
- Catalogo Loom IR: https://huggingface.co/loom-fun/unsloth-Qwen3.8-Flash-Next-loom
- Drafter MTP compartido: https://huggingface.co/unsloth/Qwen3.8-Flash-Next-GGUF
- Runtime hrx-loom: https://github.com/ROCm/hrx-system
- loom-skills: https://github.com/loom-fun/loom-skills
- Apoyo al autor: https://ko-fi.com/johnlockejrr
