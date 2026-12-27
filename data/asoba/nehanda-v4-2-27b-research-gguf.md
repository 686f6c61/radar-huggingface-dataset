# asoba/nehanda-v4.2-27B-research-GGUF

## Resumen

Nehanda v4.2 27B Research GGUF es la distribucion cuantizada en formato GGUF de Nehanda v4.2 27B Research, un modelo de 27.320.697.856 parametros derivado de asoba/nehanda-v4.2-27b (curriculo de cinco etapas de QLoRA sobre Qwen3.8-27B abliterated) tras un ajuste supervisado de continuacion de 32.768 tokens centrado en investigacion web agentica con herramientas de navegador. Lo publica el usuario asoba en Hugging Face con licencia Apache 2.0 y dos cuantizaciones principales, q4_k_m y q3_k_l, mas un proyector de vision BF16 sin cuantizar.

El modelo resuelve el problema de desplegar en hardware local un sistema de investigacion profunda que combina llamadas a herramientas de navegacion (busqueda, apertura de paginas y busqueda de patrones dentro del contenido) con razonamiento de multiples pasos y capacidad multimodal. Su relevancia inmediata es practica: con ventana de contexto de 32.768 tokens, ocupa aproximadamente 17 GB en q4_k_m y 15 GB en q3_k_l, de modo que cabe en una unica GPU de 24 GB o en equipos consumer de gama alta con VRAM suficiente.

La ficha se centra en los artefactos GGUF publicados; los detalles de entrenamiento provienen de la model card y de la trazabilidad declarada por el autor (ejecucion de entrenamiento, huella de aceptacion y herramienta de exportacion).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (base Qwen3.8-27B abliterated, segun la model card); no se especifican mas detalles internos |
| Parametros totales | 27.320.697.856 (metadatos del Hub) |
| Parametros activos | No aplica (no se declara que sea MoE) |
| Longitud de contexto | 32.768 tokens |
| Tipos de cuantizacion | q4_k_m (4 bits), q3_k_l (3 bits con Q5_K en attention wv/wo y feed_forward.w2), proyector de vision en BF16 sin cuantizar |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF, en archivos unicos sin fragmentar: `nehanda-v4.2-27b-research.Q4_K_M.gguf` (17.005.351.520 bytes, ~15,8 GiB), `nehanda-v4.2-27b-research.Q3_K_L.gguf` (14.949.077.600 bytes, ~13,9 GiB) y `nehanda-v4.2-27b-research.mmproj.gguf` (931.146.336 bytes) |
| Tamano del repositorio | 32,9 GB |
| Modelo base | asoba/nehanda-v4.2-27b |
| Adaptador padre | asoba/nehanda-v4.2-27B-research (LoRA, `base_model_relation: adapter`) |
| Herramienta de exportacion | unsloth 2026.8.18, `save_pretrained_gguf` con `quantization_method="q4_k_m"` |

## Arquitectura y entrenamiento

La model card indica que el modelo base es Qwen3.8-27B abliterated, sobre el que se aplico un curriculo de cinco etapas con QLoRA. Sobre ese linaje se construyo el adaptador asoba/nehanda-v4.2-27B-research y, finalmente, los GGUF publicados son el producto exacto de una continuacion de SFT de 32.768 tokens orientada a investigacion web agentica con herramientas de navegador. No se detallan en la informacion disponible el numero total de tokens de preentrenamiento, la composicion del dataset ni si se emplearon RLHF o DPO.

El entrenamiento declarado se ejecuto en la ejecucion `research-ddp-20261220-143926` con 2x A100 de 80 GB en paralelo de datos (DDP), usando QLoRA de 4 bits mediante unsloth. La huella del entrenamiento es `5785929c643d7a41`. El criterio de aceptacion informado indica una perdida de investigacion que pasa de 1,5843428373336792 a 1,2974954843521118, con las cinco porciones de repeticion (replay slices) dentro de 1,10x respecto al paso 0. La cuantizacion q3_k_l aplica precision Q5_K a las matrices de atencion wv y wo y a feed_forward.w2, y Q3_K al resto.

El contrato de herramientas que espera el modelo es especifico: `browser_search(query, topn?, source?)`, `browser_open(cursor?, id?, loc?, num_lines?, source?, view_source?)` y `browser_find(pattern, cursor?)`. El bloque de razonamiento del asistente se preserva mediante `preserve_thinking=True` en la plantilla de chat, disponible en `chat_template.jinja` del repositorio del adaptador.

## Capacidades

- Investigacion profunda agentica: encadenamiento de llamadas a busqueda web, apertura de documentos y busqueda de patrones dentro del contenido descargado.
- Uso de herramientas (tool calling / function calling) segun el contrato `browser_search`, `browser_open` y `browser_find`.
- Razonamiento de multiples pasos, con bloque de razonamiento preservado entre turnos mediante la opcion `preserve_thinking` de la plantilla de chat.
- Multimodalidad: el repositorio incluye un proyector de vision BF16 (`mmproj.gguf`) para uso con versiones de llama.cpp con soporte mtmd.
- Generacion de texto conversacional con pipeline `text-generation`.
- Capacidad de seguir instrucciones en el dominio de investigacion para el que se ajusto.
- No se documentan en la informacion disponible capacidades de codigo, matematicas, audio ni cobertura multilingue concreta; el campo de idiomas figura como no disponible.

## Casos de uso

- Investigacion documental automatizada: el modelo puede buscar en la web, abrir paginas y localizar fragmentos concretos dentro de ellas mediante `browser_find`, lo que permite construir informes con trazabilidad de fuentes en lugar de respuestas cerradas.
- Agentes de navegador en local: al ejecutarse con llama-mtmd-cli y un presupuesto de contexto de 32.768 tokens, se puede desplegar un agente que acumule varias paginas abiertas y sintetice la informacion sin salir del equipo.
- Revision de paginas con capturas o imagenes: el proyector de vision permite pasar imagenes junto al texto para tareas de extraccion y verificacion cuando el flujo de investigacion incluye material visual.
- Asistente de analisis competitivo: flujos de busqueda y apertura de fuentes para recopilar fichas de producto, precios o documentacion tecnica y resumir diferencias entre entidades.
- Verificacion de afirmaciones (fact-checking): el contrato de herramientas permite abrir la fuente citada, buscar el termino exacto y comprobar si la afirmacion aparece en el documento, reduciendo la dependencia de la memoria parametrica del modelo.
- Automatizacion de tareas de oficina con contexto largo: combinacion de busqueda web y sintesis en conversaciones multi-turno con hasta 32.768 tokens, util para equipos que necesitan un asistente local sin enviar datos a servicios externos.
- Entorno de investigacion academica: despliegue en un servidor con una GPU de 24 GB para experimentar con politicas de llamada a herramientas y evaluar la tasa de uso correcto del contrato `browser_*`.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo aporta metricas de entrenamiento (perdida de investigacion de 1,584 a 1,297 y cinco porciones de repeticion dentro de 1,10x del paso 0), que no constituyen una evaluacion comparativa en MMLU, HumanEval, GSM8K ni tareas similares.

## Requisitos de hardware

- VRAM estimada: ~17 GB para q4_k_m y ~15 GB para q3_k_l segun la model card; hay que anadir el proyector de vision BF16 (~0,93 GB) y la memoria del contexto de hasta 32.768 tokens (cache KV), por lo que el total puede acercarse al limite de 24 GB en el caso q4_k_m con contexto completo.
- GPU recomendadas: el autor declara que ambas cuantizaciones caben en una unica GPU de 24 GB; el entrenamiento se realizo en 2x A100 de 80 GB. No se especifican recomendaciones adicionales (H100, RTX 4090, etc.) en la informacion disponible.
- Uso en GPU consumer: viable en tarjetas de 24 GB (clase RTX 4090 / RTX 3090) con la cuantizacion q3_k_l o q4_k_m y contexto ajustado; en tarjetas de 16 GB no se garantiza con contexto largo.
- Opciones de despliegue: llama.cpp con soporte mtmd (`llama-mtmd-cli -m ... --mmproj ... -c 32768`). Para Ollama no se incluye mapeo de plantilla en el modelo base, por lo que hay que escribir un `Modelfile` que referencie el GGUF y aportar la plantilla de chat del repositorio del adaptador. No se documenta soporte para vLLM ni TGI con GGUF en la informacion disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone en la informacion proporcionada de datos de rendimiento de este modelo ni de especificaciones de alternativas comparables, por lo que no es posible construir una comparativa cuantitativa fiable.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Nehanda v4.2 27B Research (GGUF) | 27.320.697.856 | 32.768 tokens | Apache 2.0 | GGUF q4_k_m y q3_k_l en Hugging Face (asoba) |
| Alternativas de la misma categoria | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Procedencia y trazabilidad: el modelo base se describe como Qwen3.8-27B abliterated; la abliteracion puede degradar la calidad del modelo en tareas generales y no se documentan evaluaciones que lo cuantifiquen.
- Alucinacion: el cliente debe mostrar la progresion de fases, ya que el modelo puede generar razonamiento plausible sin justificar herramientas; la model card no aporta tasas de alucinacion ni evaluaciones de fiabilidad.
- Dependencia del contrato de herramientas: el modelo espera nombres y parametros concretos (`browser_search`, `browser_open`, `browser_find`); si el entorno expone otras firmas, el comportamiento no esta garantizado.
- Contexto limitado a 32.768 tokens: no sirve para flujos de investigacion que acumulen documentos muy extensos sin estrategia de resumen o recuperacion externa.
- Idiomas no declarados: la model card no especifica cobertura multilingue, por lo que el uso en castellano u otros idiomas no esta validado.
- Licencia: Apache 2.0; la model card no menciona restricciones adicionales, pero se recomienda revisar los terminos del modelo base y del adaptador padre, que no se detallan en la informacion disponible.
- Despliegue: la cuantizacion q3_k_l degrada la precision respecto a q4_k_m; no hay comparativa publicada de calidad entre ambas.
- Estado del repositorio: creado el 2026-12-23 y actualizado el 2026-12-24, con 1.589 descargas y 1 like; el ecosistema de terceros (plantillas, integraciones) es escaso, como indica la ausencia de mapeo para Ollama.

## Enlaces

- Repositorio GGUF: https://huggingface.co/asoba/nehanda-v4.2-27B-research-GGUF
- Modelo base: https://huggingface.co/asoba/nehanda-v4.2-27b
- Adaptador padre (LoRA): https://huggingface.co/asoba/nehanda-v4.2-27B-research
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
