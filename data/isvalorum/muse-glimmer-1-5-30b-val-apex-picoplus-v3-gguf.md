# IsValorum/Muse-Glimmer-1.5-30B-VAL-APEX-PicoPlus-V3-GGUF

## Resumen

Muse-Glimmer-1.5-30B-VAL-APEX-PicoPlus-V3-GGUF es una cuantizacion GGUF del modelo multimodal Muse-Glimmer-1.5-30B de meta-models, publicada por IsValorum dentro de su serie APEX. El modelo base es un modelo de imagen-texto a texto (pipeline `image-text-to-text`), es decir, acepta imagenes y texto como entrada y genera texto como salida. La cuantizacion esta orientada a ejecucion local con llama.cpp y a su integracion en el agente de escritorio V-Agent del mismo autor.

El repositorio ocupa 15,3 GB y los metadatos del Hub declaran 27.854.794.240 parametros de pesos completos, lo que corresponde a la clase de 30B del nombre comercial. La variante PicoPlus es la mas agresiva de la familia VAL-APEX V3 en cuanto a huella de disco (9,17 GiB segun la tabla de la model card), por debajo de MicroPlus (9,91 GiB), NanoPlus (11,39 GiB) y MiniPlus (13,66 GiB).

Su relevancia practica es que permite ejecutar un modelo multimodal de ~28B parametros en hardware de consumo mediante cuantizacion quirurgica por tensor (mezcla de Q4_K, Q6_K y Q8_0), manteniendo las proyecciones de atencion criticas en mayor precision. La licencia declarada es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base multimodal imagen-texto a texto; el GGUF auditado muestra 52 bloques `blk.{0..51}` con proyecciones de atencion `attn_q`, `attn_k`, `attn_output` y `attn_gate`) |
| Parametros totales | 27.854.794.240 (metadatos del Hub) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF con mezcla por tensor: `Q4_K`, `Q6_K`, `Q8_0` (variante PicoPlus V3) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (libreria `gguf`, compatible con llama.cpp) |

## Arquitectura y entrenamiento

No se dispone de informacion sobre la arquitectura interna del modelo base Muse-Glimmer-1.5-30B ni sobre su proceso de entrenamiento (numero de tokens, composicion del dataset, uso de RLHF o DPO). Lo unico deducible de la informacion proporcionada es que se trata de un transformer multimodal con 52 bloques y proyecciones de atencion con compuerta (`attn_gate`), segun el mapa de tensores auditado del GGUF.

La innovacion tecnica destacable de esta publicacion no esta en el modelo base sino en la cuantizacion: IsValorum aplica una asignacion de precision por tensor (quantization map) auditada desde el propio GGUF, con `output.weight` en Q6_K, `token_embd.weight` en Q4_K, `attn_q` y `attn_gate` en Q4_K, y `attn_k` y `attn_output` en Q8_0. El autor menciona el uso de imatrix (etiqueta `imatrix`) y calculo independiente en clusters de computacion en la nube financiados por el propio autor. La model card incluye un fichero `tensor-map.tsv` con el mapa completo por tensor.

## Capacidades

- Generacion de texto conversacional (etiqueta `conversational`).
- Entrada multimodal imagen-texto: el pipeline declarado es `image-text-to-text`, por lo que el modelo acepta imagenes junto con texto.
- Ejecucion local mediante llama.cpp (CUDA, Vulkan y CPU, segun la documentacion de V-Agent).
- Compatibilidad con endpoints (`endpoints_compatible` en las etiquetas del Hub).
- Integracion como modelo local en el agente V-Agent, con acceso a herramientas MCP (ficheros, comandos, busqueda web, navegador, descargas HTTP, Hugging Face).
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Capacidades de agentes y razonamiento multi-paso: no disponibles en la informacion proporcionada (aunque el modelo puede usarse dentro de un agente, no se documenta soporte nativo).
- Capacidades multilingues: no disponibles.
- Modo de razonamiento explicito (etiquetas think), audio u otras modalidades: no disponible.

## Casos de uso

- Asistente local de escritorio con vision: integrado en V-Agent, el modelo puede recibir capturas de pantalla o imagenes del usuario y responder en texto, sin enviar datos a la nube, gracias a la inferencia 100 % local con llama.cpp.
- Analisis de documentos e imagenes en estaciones de trabajo sin GPU de datacenter: la variante PicoPlus (9,17 GiB) permite cargar un modelo multimodal de ~28B en GPUs de consumo de 12-16 GB de VRAM, algo inviable con los pesos en precision completa (~56 GB en FP16).
- Automatizacion de flujos con herramientas en Windows: a traves de los siete servidores MCP de V-Agent (ficheros, comandos, navegador, busqueda DuckDuckGo, descargas HTTP, Hugging Face), el modelo puede actuar como cerebro de un agente que lee paginas, ejecuta comandos con aprobacion del usuario y descarga ficheros.
- Prototipado de aplicaciones imagen-texto en local: desarrolladores que necesitan un endpoint compatible con la API de chat completions para probar pipelines de VQA (visual question answering) sin coste de API ni latencia de red.
- Evaluacion de tecnicas de cuantizacion: el mapa de tensores auditado y el fichero `tensor-map.tsv` permiten a investigadores reproducir y comparar el impacto de precisiones mixtas (Q4_K/Q6_K/Q8_0) sobre un modelo multimodal de ~28B.
- Despliegue en entornos con requisitos de privacidad: al no requerir cuenta ni telemetria en inferencia local, encaja en escenarios donde las imagenes procesadas no pueden salir de la maquina (documentos internos, capturas de sistemas).
- Comparativa de tiers de cuantizacion: la familia VAL-APEX V3 ofrece cuatro huellas (PicoPlus, MicroPlus, NanoPlus, MiniPlus) y variantes abliterated, lo que permite elegir el equilibrio calidad/VRAM segun la GPU disponible.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 9,2 GiB de pesos para la variante PicoPlus (9,17 GiB segun la model card), mas overhead de contexto KV y buffers de llama.cpp; en la practica se recomienda al menos 10-12 GB de VRAM para contexto moderado. Para contexto largo, la VRAM necesaria aumenta de forma proporcional.
- Alternativas de la misma familia con mayor huella: MicroPlus 9,91 GiB, NanoPlus 11,39 GiB, MiniPlus 13,66 GiB.
- GPU recomendadas: no disponible de forma explicita en la informacion proporcionada. Por huella de memoria, la variante PicoPlus es compatible con GPUs de consumo de 12 GB o mas (por ejemplo, RTX 3060 12 GB, RTX 4070 12 GB) y con GPUs de 16 GB (RTX 4060 Ti 16 GB, RTX 4080, RTX 4090) con margen para contexto; en GPUs de datacenter (A100, H100) sobra memoria y se puede usar contexto mucho mayor o cargar los tiers MiniPlus.
- Cabe en GPU de consumo: si, en GPUs de 12 GB o superiores para la variante PicoPlus; en GPUs de 8 GB no cabe en VRAM completa y requeriria offload parcial a CPU.
- Opciones de despliegue: llama.cpp (CUDA, Vulkan y CPU, segun V-Agent), V-Agent (aplicacion de escritorio Windows 10/11 del autor), y cualquier runtime compatible con GGUF (no se documentan otros en la informacion disponible).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Muse-Glimmer-1.5-30B VAL-APEX PicoPlus V3 (este) | 27,85B | no disponible | GGUF (Q4_K/Q6_K/Q8_0) | Apache 2.0 | 9,17 GiB; multimodal imagen-texto; cuantizacion quirurgica por tensor |
| Muse-Glimmer-1.5-30B VAL-APEX MiniPlus V3 | 27,85B (base) | no disponible | GGUF | Apache 2.0 | 13,66 GiB; mayor huella, presumiblemente mayor fidelidad |
| Muse-Glimmer-1.5-30B VAL-APEX NanoPlus V3 | 27,85B (base) | no disponible | GGUF | Apache 2.0 | 11,39 GiB |
| Muse-Glimmer-1.5-30B VAL-APEX MicroPlus V3 | 27,85B (base) | no disponible | GGUF | Apache 2.0 | 9,91 GiB |
| Muse-Glimmer-1.5-30B (base, meta-models) | 27,85B | no disponible | no disponible | no disponible | Modelo original sin cuantizar |

No se dispone de datos de rendimiento (benchmarks) para comparar calidad entre tiers ni frente a modelos de otras familias.

## Limitaciones y advertencias

- La cuantizacion PicoPlus es la mas agresiva de la familia (9,17 GiB para ~28B parametros, aproximadamente 2,6 bits por parametro de media efectiva); es esperable cierta perdida de calidad frente a MiniPlus o al modelo base, aunque no se publican mediciones.
- No hay informacion sobre sesgos del modelo base ni sobre su comportamiento en idiomas distintos del ingles; los idiomas soportados figuran como no disponibles.
- Riesgo de alucinacion: no documentado en la informacion proporcionada; como cualquier modelo generativo, requiere verificacion en produccion.
- La model card no documenta la longitud de contexto soportada, lo que impide planificar despliegues con ventanas largas sin pruebas previas.
- Aunque la licencia declarada es Apache 2.0, la model card no incluye el texto de licencia ni aclara si el modelo base impone restricciones adicionales; conviene verificar la licencia del modelo base meta-models/Muse-Glimmer-1.5-30B antes de uso comercial.
- El modelo esta pensado para llama.cpp y V-Agent; no se documenta soporte en vLLM, TGI u otros servidores de inferencia.
- Existen variantes "Abliterated" en la familia; no deben confundirse con esta variante base, ya que eliminan mecanismos de rechazo y pueden producir contenido no filtrado.
- El autor indica que la cuantizacion se calculo en clusters en la nube financiados de su bolsillo; no hay garantia de mantenimiento ni de soporte a largo plazo del repositorio.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/IsValorum/Muse-Glimmer-1.5-30B-VAL-APEX-PicoPlus-V3-GGUF
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Variante MiniPlus: https://huggingface.co/IsValorum/Muse-Glimmer-1.5-30B-VAL-APEX-MiniPlus-V3-GGUF
- Variante NanoPlus: https://huggingface.co/IsValorum/Muse-Glimmer-1.5-30B-VAL-APEX-NanoPlus-V3-GGUF
- Variante MicroPlus: https://huggingface.co/IsValorum/Muse-Glimmer-1.5-30B-VAL-APEX-MicroPlus-V3-GGUF
- Variante PicoPlus Abliterated: https://huggingface.co/IsValorum/Muse-Glimmer-1.5-30B-VAL-APEX-PicoPlus-V3-Abliterated-GGUF
- Mapa de tensores: https://huggingface.co/IsValorum/Muse-Glimmer-1.5-30B-VAL-APEX-PicoPlus-V3-GGUF/blob/main/tensor-map.tsv
- V-Agent (aplicacion de escritorio): https://github.com/IsValorum/V-Agent
- Releases de V-Agent: https://github.com/IsValorum/V-Agent/releases/latest
- Arquitectura de V-Agent: https://github.com/IsValorum/V-Agent/blob/main/docs/ARCHITECTURE.md
- Licencia de V-Agent: https://github.com/IsValorum/V-Agent/blob/main/LICENSE
- Apoyo al autor (Ko-fi): https://ko-fi.com/isvalorum
