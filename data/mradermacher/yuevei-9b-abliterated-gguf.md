# mradermacher/yuevei-9b-abliterated-GGUF

## Resumen

yuevei-9b-abliterated-GGUF es la version cuantizada en formato GGUF del modelo psephos/yuevei-9b-abliterated, un fine-tune de la familia Qwen 3.5 (etiquetado como qwen3_5 y qwythos-9b en la model card) con 8.953.803.264 parametros. Lo publica mradermacher, un conocido empaquetador de cuantizaciones GGUF para llama.cpp, y su proposito es ofrecer una variante "abliterated" (sin las capas de rechazo alineadas) del modelo base, orientada a generacion de texto conversacional y razonamiento.

El modelo resuelve el problema de desplegar un LLM de ~9B en hardware de consumo mediante cuantizaciones que van desde Q2_K (4,0 GB) hasta f16 (18,0 GB), pasando por Q4_K_M (5,8 GB) y Q8_0 (9,6 GB). La etiqueta "abliterated" indica que se ha aplicado una tecnica de eliminacion de direcciones de rechazo en el espacio de activaciones, lo que reduce la censura del modelo a costa de posibles efectos secundarios en la calidad y la seguridad.

Es relevante ahora porque combina tres tendencias: modelos de ~9B con capacidades de razonamiento, fine-tunes desalineados para investigacion y cuantizaciones GGUF listas para usar en llama.cpp y Ollama. La licencia Apache 2.0 facilita su uso comercial, aunque el caracter "uncensored" exige cautela en produccion. El repo ocupa 83,4 GB e incluye un suplemento multimodal (mmproj) en Q8_0 y f16.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen 3.5, segun tags qwen3_5 / qwythos-9b) |
| Parametros totales | 8.953.803.264 (~8,95B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16, mmproj-Q8_0, mmproj-f16 |
| Idiomas soportados | en (segun model card; no se detallan mas) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (cuantizaciones) y safetensors (modelo base) |

## Arquitectura y entrenamiento

La model card identifica el modelo base como psephos/yuevei-9b-abliterated, un fine-tune derivado de Qwen 3.5 (tags qwen3_5 y qwythos-9b). Se trata de un transformer denso de ~8,95B parametros, aunque no se detalla el numero de capas, dimensiones ocultas ni cabezas de atencion. La model card no especifica la longitud de contexto nativa ni el esquema de atencion.

El entrenamiento combina tres datasets de referencia: mlabonne/harmful_behaviors, mlabonne/harmless_alpaca y mlabonne/FineTome-100k, tipicos en pipelines de abliteration y fine-tuning de alineacion. El proceso incluye una fase LoRA (tag lora) y una tecnica de abliteration que elimina direcciones de rechazo en el espacio de activaciones. No se documentan el numero de tokens de entrenamiento, la composicion exacta del dataset ni si hubo RLHF o DPO. La model card menciona razonamiento (tag reasoning), pero no se detalla el mecanismo (thinking mode u otro).

## Capacidades

- Generacion de texto conversacional multi-turno en ingles.
- Razonamiento (tag reasoning en la model card; no se detalla el modo).
- Fine-tuning con LoRA sobre datasets de alineacion y desalineacion.
- Capacidad multimodal: el repo incluye suplementos mmproj-Q8_0 y mmproj-f16, lo que sugiere soporte de vision en el modelo base.
- Modo "abliterated"/"uncensored": reduce los rechazos del modelo alineado.
- Compatible con endpoints (tag endpoints_compatible).
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y multi-step reasoning: no disponible en la informacion proporcionada.
- Capacidades multilingues: solo se declara ingles.

## Casos de uso

- Investigacion sobre alineacion y seguridad: el modelo permite estudiar el comportamiento de un LLM abliterated frente a su version alineada, comparando tasas de rechazo y calidad en tareas sensibles.
- Despliegue local en portatiles y estaciones de trabajo: con Q4_K_M (5,8 GB) cabe en GPUs de 8 GB y permite ejecutar un modelo de ~9B en llama.cpp u Ollama sin conexion.
- Generacion de texto creativo sin filtros: la variante abliterated es adecuada para escritura de ficcion, guiones o narrativa que requiera contenido sin restricciones de rechazo.
- Prototipado rapido de asistentes conversacionales: el formato GGUF y la compatibilidad con endpoints permiten montar un servicio de chat en minutos con llama.cpp server.
- Evaluacion de cuantizaciones: el repo ofrece 12 variantes de cuantizacion, util para medir el impacto de la compresion en perplejidad y calidad de generacion.
- Experimentos multimodales: los suplementos mmproj permiten probar entrada de imagenes en llama.cpp con el modelo base multimodal.
- Fine-tuning posterior: al derivar de un modelo Apache 2.0 con pesos safetensors disponibles, sirve como punto de partida para nuevos LoRA.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (pesos + overhead de contexto): Q2_K ~4,5 GB, Q4_K_M ~6,5 GB, Q8_0 ~10,5 GB, f16 ~19 GB.
- GPU recomendadas: RTX 3060 12 GB o RTX 4060 Ti 16 GB para Q4_K_M y Q5_K_M; RTX 4090 24 GB para Q8_0 y f16; A100 40/80 GB o H100 para f16 con contexto largo.
- Cabe en GPU de consumo: si, desde Q2_K en GPUs de 6 GB hasta f16 en GPUs de 24 GB.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, llama-cpp-python y servidores compatibles con GGUF; el modelo base en safetensors puede servirse con vLLM o TGI.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| yuevei-9b-abliterated-GGUF | ~8,95B | no disponible | Apache 2.0 | GGUF | Abliterated, multimodal (mmproj), 12 cuantizaciones |
| Qwen 3.5 9B (base) | ~9B | no disponible | Apache 2.0 | safetensors | Modelo original alineado, sin abliteration |
| Llama 3.1 8B Instruct | ~8B | 128K | Llama 3.1 Community | safetensors, GGUF | Alternativa alineada de tamano similar |
| Gemma 2 9B | ~9B | 8K | Gemma Terms | safetensors, GGUF | Alternativa alineada de Google |

La comparativa con Qwen 3.5 9B es la mas directa al ser su modelo base; no se dispone de datos de rendimiento comparativos en la informacion proporcionada.

## Limitaciones y advertencias

- La abliteration reduce los rechazos pero puede degradar la coherencia y aumentar la probabilidad de contenido danino; no se recomienda en produccion orientada al publico general sin filtros externos.
- Riesgo de alucinacion no cuantificado; la model card no aporta evaluaciones de fidelidad.
- Solo se declara soporte de ingles; el rendimiento en castellano no esta verificado.
- Longitud de contexto no documentada; puede limitar casos de uso con documentos largos.
- La licencia Apache 2.0 permite uso comercial, pero el caracter "uncensored" traslada al desplegador la responsabilidad legal y etica del contenido generado.
- El modelo base es un fine-tune de terceros (psephos) sobre Qwen 3.5; la calidad final depende de ese pipeline, no documentado en detalle.
- La fecha de creacion del repo (2026-11-26) y la ausencia de likes y benchmarks sugieren un modelo poco validado por la comunidad.

## Enlaces

- Repo GGUF: https://huggingface.co/mradermacher/yuevei-9b-abliterated-GGUF
- Modelo base: https://huggingface.co/psephos/yuevei-9b-abliterated
- Pagina de descargas del autor: https://hf.tst.eu/model#yuevei-9b-abliterated-GGUF
- FAQ y peticiones de cuantizacion: https://huggingface.co/mradermacher/model_requests
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Analisis de tipos de cuantizacion (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Dataset harmful_behaviors: https://huggingface.co/datasets/mlabonne/harmful_behaviors
- Dataset harmless_alpaca: https://huggingface.co/datasets/mlabonne/harmless_alpaca
- Dataset FineTome-100k: https://huggingface.co/datasets/mlabonne/FineTome-100k
