# Aikimi/Muse-Glimmer-1.5-30B-CHiPS-Abliterated-JP-Agent-GGUF

## Resumen

Muse-Glimmer-1.5-30B-CHiPS-Abliterated-JP-Agent-GGUF es un modelo de lenguaje de 30.000 millones de parametros (27.854.794.240 pesos segun los metadatos del Hub) publicado por Aikimi como cuantizacion GGUF para llama.cpp. Deriva del modelo base meta-models/Muse-Glimmer-1.5-30B y de la variante Kujirachan/Muse-Glimmer-1.5-30B-CHiPS-Abliterated-GGUF, sobre la que se ha realizado un ajuste fino con QLoRA en las 52 capas (416 puntos) para reforzar el rendimiento en japones, el razonamiento multi-paso de agentes, el uso de herramientas (tool calling) y la eficiencia del modo de razonamiento.

El modelo esta pensado para despliegue local en equipos con 16 GB de VRAM, MacBook Air de 32 GB o GPU de 24 GB, y se distribuye en cuatro variantes de cuantizacion (IQ4_XS, IQ3_M, Q4_K_M y Q5_K_M) con un imatrix especifico que cubre japones, llamadas de herramienta ATEM y codigo. Es relevante ahora porque combina las capacidades de agente y tool calling de un modelo de 30B con una ventana de contexto de 65.536 tokens que cabe en 16 GB de VRAM, ademas de soportar decodificacion especulativa DFlash-2 con aceleraciones medidas de hasta 5,19x.

La licencia es Apache 2.0 y los idiomas declarados son japones e ingles. La variante "Abliterated" implica que se ha aplicado una tecnica de eliminacion de direcciones de rechazo (CHiPS), lo que condiciona su comportamiento de seguridad y debe tenerse en cuenta en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso de 52 capas (según la model card); detalles internos no disponibles |
| Parametros totales | 27.854.794.240 (aprox. 27,9B) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 65.536 tokens (configuracion verificada con KV q8_0 en 16 GB) |
| Tipos de cuantizacion | IQ3_S, IQ4_XS, Q4_K, Q5_K, Q6_K (418 matrices en total) |
| Idiomas soportados | Japones (ja), ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp) |

Detalle de las cuatro variantes distribuidas:

| Variante | Entorno recomendado | Tamano | Pico a 65K (KV q8_0) |
|---|---|---:|---:|
| 16GB IQ4_XS | VRAM 16 GB | 13,971 GiB | 14,807 GiB |
| 16GB IQ3_M | VRAM 16 GB con margen | 12,985 GiB | 13,820 GiB |
| Mac32GB Q4_K_M | MacBook Air 32 GB / 24 GB con vision | 16,177 GiB | 17,014 GiB |
| 24GB Q5_K_M | VRAM 24 GB | 19,179 GiB | 20,014 GiB |

## Arquitectura y entrenamiento

La model card indica que el modelo parte de meta-models/Muse-Glimmer-1.5-30B y de la variante CHiPS-Abliterated de Kujirachan, y que sobre ella se aplico un ajuste fino QLoRA en las 52 capas del modelo (416 puntos). Tras el entrenamiento, los deltas se proyectaron de forma ortogonal al subespacio principal de las 13 matrices modificadas por CHiPS y se fusionaron en FP32 acumulado, de modo que se preserva la eliminacion de direcciones de rechazo mientras se recupera la perplejidad.

La cuantizacion se realizo con un imatrix especifico que cubre japones, llamadas de herramienta ATEM y codigo, aplicando precision mixta por tensor. La model card reporta que la retencion del subespacio principal de las 13 matrices CHiPS es de minimo 99,609% y ponderada del 99,7-99,9%, sin inversiones de signo. Los datos de entrenamiento (numero de tokens, composicion del dataset, uso de RLHF o DPO) no estan disponibles en la informacion proporcionada.

Como innovacion tecnica destacable, la distribucion incluye soporte para decodificacion especulativa DFlash-2 con un modelo borrador de 1,75 GiB (dflash-Muse-Glimmer-1.5-30B-Q4_K_M.gguf de Unsloth) y un proyector multimodal BF16 para entrada de imagen.

## Capacidades

- Generacion de texto conversacional en japones e ingles.
- Razonamiento con modo de pensamiento configurable mediante etiquetas think y el parametro reasoning_effort (valores low, medium y xhigh; el valor por defecto de la plantilla oficial es xhigh).
- Uso de herramientas y function calling (tool calling), con evaluacion reportada de 95-97 aciertos sobre 100 preguntas.
- Razonamiento de agente multi-paso, con evaluacion reportada de 55-57 aciertos sobre 72 preguntas.
- Reduccion de tokens de pensamiento: la model card reporta una disminucion del 40,40-50,94% en el total de tokens de razonamiento frente a la version original en un conjunto de 560 preguntas.
- Capacidad de vision mediante el proyector multimodal BF16 de Unsloth (el codificador de imagen no fue modificado).
- Generacion de codigo (se menciona evaluacion de perplejidad en codigo, aunque sin benchmarks publicados de HumanEval o similares).
- Compatibilidad con endpoints y servidor de llama.cpp (llama-server) con plantilla Jinja y formato de razonamiento deepseek.

## Casos de uso

- Agentes locales de automatizacion en japones: el modelo esta ajustado especificamente para razonamiento multi-paso y tool calling en japones, con una tasa reportada de 95-97/100 en llamadas de herramienta y reduccion de ejecuciones erroneas al rechazar una accion (de 2-4 a 0-2 casos), lo que lo hace adecuado para flujos de agente que deben decidir cuando no actuar.
- Asistentes de escritorio con GPU de 16 GB: la variante IQ4_XS cabe en 16 GB de VRAM con 65.536 tokens de contexto y KV q8_0 (pico de 14,807 GiB, sin capas en CPU), lo que permite mantener conversaciones largas en una RTX 4060 Ti 16 GB o similar.
- Procesamiento de documentos largos en japones: la ventana de 65K tokens permite analizar contratos, informes o articulos extensos en una sola pasada sin troceado, con el modelo completamente en GPU.
- Servidores de inferencia de baja latencia con decodificacion especulativa: con el borrador DFlash-2 se miden 73,59 tok/s en Mac32GB Q4_K_M (5,19x frente a 14,17 tok/s sin especulacion) y 61,63 tok/s en 24GB Q5_K_M (5,07x), adecuado para aplicaciones interactivas con requisitos de tiempo real.
- Asistente multimodal local en MacBook Air de 32 GB: con el proyector BF16 y el lanzador incluido (opcion --vision) se pueden procesar imagenes junto a texto en 32.768 tokens de contexto, util para extraccion de informacion de capturas o documentos escaneados.
- Integracion en pipelines de CI/CD o herramientas de desarrollo: el soporte de tool calling y la compatibilidad con llama-server con API HTTP permiten conectarlo a editores, scripts de automatizacion o sistemas de gestion de incidencias mediante function calling.
- Entornos con restricciones de memoria en GPU de 24 GB: la variante Q5_K_M ofrece mayor precision (167 matrices Q5_K y 251 Q6_K) con 32.768 tokens de contexto en f16 KV, apropiada para tareas de generacion de codigo o analisis tecnico donde la calidad de cuantizacion importa.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. La model card solo reporta metricas internas de evaluacion comparativas frente a la distribucion de Kujirachan:

| Metrica | Resultado reportado |
|---|---|
| Reduccion de perplejidad en japones | 8,12-12,32% frente a la version de Kujirachan |
| Reduccion de perplejidad en ingles | 7,81-9,98% |
| Reduccion de perplejidad en codigo | 4,31-9,40% |
| Agente multi-paso (72 preguntas) | 55-57/72, 8 victorias y 1 empate en 9 comparaciones |
| Tool calling (100 preguntas) | 95-97/100, 8 victorias y 1 empate en 9 comparaciones |
| Reduccion de tokens de pensamiento (560 preguntas) | 40,40-50,94% |
| Retencion del subespacio CHiPS | Minimo 99,609%, ponderada 99,7-99,9%, 0 inversiones de signo |
| Velocidad con DFlash-2 (Mac32GB Q4_K_M) | 14,17 -> 73,59 tok/s (5,19x) |
| Velocidad con DFlash-2 (24GB Q5_K_M) | 12,16 -> 61,63 tok/s (5,07x) |

## Requisitos de hardware

- VRAM para inferencia: 12,985 GiB (IQ3_M) a 19,179 GiB (Q5_K_M) solo para los pesos; con KV cache q8_0 y 65.536 tokens el pico medido va de 13,820 GiB (IQ3_M) a 20,014 GiB (Q5_K_M).
- GPU recomendadas: RTX 4060 Ti 16 GB o similar para la variante IQ4_XS; GPU de 24 GB (RTX 3090, RTX 4090, L4) para Q5_K_M. La model card menciona mediciones en L4 para la variante de 24 GB.
- Cabe en GPU de consumo: si, en tarjetas de 16 GB con las variantes IQ4_XS o IQ3_M, y en 24 GB con Q5_K_M. En MacBook Air de 32 GB se usa la variante Q4_K_M.
- Opciones de despliegue: llama.cpp (version b13528 verificada), llama-server con API HTTP y plantilla Jinja, formato de razonamiento deepseek. No se mencionan vLLM, Ollama ni TGI en la informacion disponible.
- Latencia y throughput: con decodificacion especulativa DFlash-2 se reportan 73,59 tok/s en Mac32GB Q4_K_M y 61,63 tok/s en 24GB Q5_K_M. Sin especulacion, 14,17 tok/s y 12,16 tok/s respectivamente. La velocidad en MacBook Air real no fue medida (solo se verifico el lanzador).
- Memoria adicional para vision: el proyector BF16 debe cargarse con --mmproj; en 16 GB y 24 GB se recomienda --no-mmproj-offload para dejar el procesamiento de imagen en CPU.
- Memoria adicional para DFlash-2: se recomienda disponer de al menos 2,1 GiB libres en 24 GB de VRAM o MacBook Air de 32 GB.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---:|---:|---|---|---|
| Aikimi/Muse-Glimmer-1.5-30B-CHiPS-Abliterated-JP-Agent-GGUF | 27,9B | 65.536 | Apache 2.0 | GGUF | Ajuste QLoRA en japones, agentes y tool calling; 4 cuantizaciones |
| Kujirachan/Muse-Glimmer-1.5-30B-CHiPS-Abliterated-GGUF | 27,9B (base) | No disponible | Apache 2.0 | GGUF | Version previa sin el ajuste de agente en japones; peor perplejidad segun la model card |
| meta-models/Muse-Glimmer-1.5-30B | 27,9B (base) | No disponible | No disponible | No disponible | Modelo original sin abliteration ni ajuste de agente |
| unsloth/Muse-Glimmer-1.5-30B-GGUF | 27,9B | No disponible | No disponible | GGUF | Distribucion de cuantizaciones y borrador DFlash-2 usados como dependencia |

No se dispone de datos de benchmarks publicos que permitan comparar el rendimiento absoluto con modelos de otros autores de tamano similar.

## Limitaciones y advertencias

- Modelo "abliterated": se ha eliminado la direccion de rechazo mediante CHiPS, por lo que es previsible que reduzca o suprima las negativas a peticiones sensibles. No es adecuado para aplicaciones donde se requiera moderacion de contenido sin capas adicionales de filtrado.
- Riesgo de alucinacion propio de los modelos de 30B; no se han publicado evaluaciones de fidelidad factual.
- Idiomas limitados a japones e ingles; el rendimiento en castellano u otros idiomas no esta documentado y es previsiblemente inferior.
- La model card advierte de que en llama.cpp b13528 el parametro --reasoning-budget no funciona como limite de pensamiento en Muse Glimmer 1.5; debe controlarse con reasoning_effort.
- El valor por defecto de la plantilla oficial es xhigh (intensidad de pensamiento 512), lo que incrementa latencia y consumo de tokens; se recomienda usar low o medium en produccion.
- Las mediciones de velocidad en MacBook Air real no se realizaron: solo se verifico el lanzador (sintaxis, SHA-256 y codigos de salida).
- En 16 GB y 24 GB de VRAM, cargar el proyector de vision en GPU supera el limite de memoria; debe usarse --no-mmproj-offload.
- La licencia Apache 2.0 permite uso comercial, pero el comportamiento derivado de la abliteration y la ausencia de benchmarks publicos exigen validacion propia antes de desplegar en produccion.
- El repositorio ocupa 66,9 GB por incluir las cuatro cuantizaciones; conviene descargar solo la variante necesaria.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Aikimi/Muse-Glimmer-1.5-30B-CHiPS-Abliterated-JP-Agent-GGUF
- Modelo base intermedio (Kujirachan): https://huggingface.co/Kujirachan/Muse-Glimmer-1.5-30B-CHiPS-Abliterated-GGUF
- Modelo original: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Distribucion de Unsloth (borrador DFlash-2 y proyector de vision): https://huggingface.co/unsloth/Muse-Glimmer-1.5-30B-GGUF
- Release de llama.cpp b13528: https://github.com/ggml-org/llama.cpp/releases/tag/b13528
- Repositorio de llama.cpp: https://github.com/ggml-org/llama.cpp
