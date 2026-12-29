# AtomGradient/Qwen3.8-Chronos-27B-VLM-8bit

## Resumen

Qwen3.8-Chronos-27B-VLM-8bit es un paquete de modelo multimodal (LLM y VLM, segun los tags `llm_vlm`) publicado por AtomGradient sobre una base que la propia model card identifica con la familia Qwen 3.x y que el autor integra en su framework Chronos v0.8.0. Se distribuye ya cuantizado a 8 bits (29,6 GB de repositorio) e incluye "puentes" de manifold firmados (`.v9rk` / `.v9pp`, de 256 dimensiones) que el autor describe como mecanismo de enrutamiento continuo entre roles.

El modelo resuelve el caso de uso de despliegue en dispositivo (`on-device`) y aprendizaje continuo (`continual-learning`), con enrutamiento automatico entre backends Apple Metal, CUDA, OpenVINO, Vulkan y CPU SIMD. La propuesta tecnica se centra mas en la capa de orquestacion Chronos que en cambios en los pesos: la model card menciona arbitraje sin texto (Tier-2 VSP1) y retransmision Path B.

Es relevante ahora porque aparece como un ejemplo temprano de paquetes de modelo empaquetados junto a su capa de inferencia y con licencias "source-available" no estandar, algo cada vez mas frecuente en el ecosistema. La informacion publicada es escasa y poco verificable: no hay pipeline declarado, ni idiomas, ni resultados de benchmarks, ni detalles del entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible. La model card no describe la arquitectura; los tags indican `qwen3_5` y `qwen3_8` (familia Qwen 3.x) y el paquete se etiqueta como `llm_vlm` (multimodal) |
| Parametros totales | No disponible. El nombre del repositorio indica "27B", pero el recuento de parametros no esta verificado y no debe inferirse de el |
| Parametros activos | No disponible (no se indica que sea un modelo MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | 8 bits (unica variante publicada en este repositorio); no se detalla el esquema concreto (int8, q8_0, etc.) |
| Idiomas soportados | No disponible |
| Licencia | `mitnc-1.1-no-claude` (MITNC-1.1 + No-Anthropic Addendum, SPDX `LicenseRef-MITNC-1.1-NoClaude`); source-available, no OSI |
| Formato de pesos | Safetensors (tag `safetensors`); la capa Chronos anade artefactos `.v9rk` y `.v9pp` firmados |

Datos adicionales del repositorio: tamano de 29,6 GB, 58 descargas, 0 likes, creado el 17 de diciembre de 2026 y actualizado el 28 de diciembre de 2026. Pipeline declarado: no disponible.

## Arquitectura y entrenamiento

La informacion disponible no describe la arquitectura interna del modelo base (tipo de atencion, numero de capas, dimension de embeddings, cabeceras, ni si usa atencion lineal o decodificacion especulativa). Los tags `qwen3_5` y `qwen3_8` apuntan a una base de la familia Qwen 3.x, y la etiqueta `llm_vlm` indica que el paquete es multimodal (texto y vision), pero no se detalla el codificador visual ni su integracion.

Lo unico tecnicamente descrito es la capa Chronos v0.8.0 que acompana al paquete: un "puente" de manifold de roles continuo de 256 dimensiones, firmado, con enrutamiento automatico `AUTO` declarado por debajo de 2 ms entre los backends Apple Metal, CUDA, OpenVINO, Vulkan y CPU SIMD, ademas de un arbitraje Tier-2 `VSP1` sin texto y una retransmision denominada Path B. La model card no aporta datos de entrenamiento: no hay numero de tokens, composicion del dataset, ni mena de etapas de ajuste (SFT, RLHF o DPO). Tampoco se especifica que implica "continual-learning" en la practica.

## Capacidades

- Generacion de texto segun el formato multimodal declarado (`llm_vlm`); no consta documentacion de capacidades concretas.
- Capacidades de vision declaradas implicitamente por el tag `llm_vlm`, sin especificacion de tareas (VQA, OCR, captioning).
- Posible soporte de razonamiento y codigo, inferior por ser heredado de la familia Qwen y no por documentacion del autor: no disponible.
- Soporte de tool calling y function calling: no documentado.
- Soporte de agentes y razonamiento multietapa: no documentado; la unica referencia es el enrutamiento de roles del framework Chronos.
- Capacidades multilingues: no disponibles (el campo de idiomas no esta poblado).
- Aprendizaje continuo (`continual-learning`, segun tags) y enrutamiento continuo de roles segun la model card.
- Inferencia en dispositivo con selector de backend (`APPLE_METAL`, `CUDA`, `OPENVINO`, `VULKAN`, `CPU_SIMD`) declarado en la model card.

## Casos de uso

- Despliegue multimodal en portatiles Apple: el paquete se distribuye cuantizado a 8 bits y declara backend Apple Metal con enrutamiento automatico, lo que permite ejecutar un modelo de la familia Qwen 3.x en hardware Apple sin re-cuantizar.
- Prototipado rapido de aplicaciones texto-vision: al incluir la capa `llm_vlm` y los puentes `.v9rk`/`.v9pp`, sirve para probar pipelines de imagen y texto empaquetados con la capa de inferencia Chronos.
- Inferencia heterogenea en clúster mixto: el selector de backend permite usar el mismo artefacto en nodos CUDA, Vulkan, OpenVINO o CPU SIMD sin reconstruir el paquete, util en entornos con GPU de distintos fabricantes.
- Correctores de canon y evaluacion de modelos: dado su tamano y formato safetensors de 8 bits, es un candidato para validar tecnicas de cuantizacion de 8 bits aplicadas a modelos Qwen 3.x frente a los pesos originales.
- Flujos de aprendizaje continuo en producto: la etiqueta `continual-learning` sugiere su uso en escenarios donde se quiere actualizar un agente con datos nuevos; conviene validar este extremo con pruebas propias porque no hay detalle del mecanismo.
- Documentación interna y búsqueda en corpus de empresa: el tag de contexto no aparecen en la ficha; se puede emplear como modelo de resumen o extraccion sobre documentos si el contexto real del modelo base lo permite, extremo que requiere verificacion.
- Laboratorio de licencias: el paquete es un caso de estudio de licencias source-available con clausulas de exclusion (prohibicion de uso por Anthropic y por laboratorios con investigacion restringida), util para equipos legales que revisen politicas de adopcion de modelos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye MMLU, HumanEval, GSM8K ni comparaciones con modelos similares; tampoco hay medidas de latencia o throughput mas alla de la afirmacion del autor de un enrutamiento `AUTO` por debajo de 2 ms.

## Requisitos de hardware

- No hay datos de la model card ni de la ficha que permitan calcular con fiabilidad la VRAM necesaria: el recuento de parametros no esta verificado y no debe deducirse del nombre "27B".
- Indicacion orientativa no verificada: la ficha advierte de forma explicita que no se infiera tamano de peso ni VRAM a partir del recuento de parametros; cualquier estimacion debe partir del repositorio de 29,6 GB (peso aproximado de los safetensors cuantizados a 8 bits) mas la capa de inferencia.
- Cabe en GPU de consumo: no disponible, pero un paquete de 29,6 GB no cabe en GPU consumer de 24 GB (RTX 4090) ni en 32 GB (RTX 5090) en una sola pieza; conviene en GPUs de 40 GB o superiores (A100 40/80 GB, H100, L40S), salvo despiece o variantes no publicadas.
- Backends de despliegue declarados: Apple Metal, CUDA, OpenVINO, Vulkan y CPU SIMD a traves de `chronos-infer==0.8.0`. No se mencionan vLLM, llama.cpp, Ollama ni TGI, y el formato safetensors de 8 bits no es directamente compatible con llama.cpp.
- Latencia y throughput: no disponibles salvo la cifra de enrutamiento `AUTO` inferior a 2 ms declarada por el autor.

## Comparativa con modelos similares

No disponible. No se dispone de datos de benchmarks ni de especificaciones verificadas de este paquete (contexto, parametros activos, licencia del modelo base) que permitan compararlo de forma honesta con otras alternativas de la familia Qwen 3.x o con modelos multimodales de tamano comparable. La model card remite al base-model attribution y a `LICENSE-weights.txt` para los terminos originales, pero esos documentos no estan reproducidos en la informacion disponible.

## Limitaciones y advertencias

- Documentacion muy escasa: no hay arquitectura, contexto, idiomas, capacidades ni benchmarks verificables; cualquier evaluacion de calidad exige pruebas propias.
- Recuento de parametros sin verificar: no se debe inferir tamano de pesos ni VRAM a partir del "27B" del nombre.
- Licencia no OSI: `MITNC-1.1-NoClaude` es source-available, con clausulas de exclusion que prohiben el uso a Anthropic, Claude, Claude Code, ClaudeBot y a "cualquier laboratorio de IA que practique investigacion asymetrica restrictiva o gating VIP". El texto completo esta en `LICENSE`, no reproducido aqui; es imprescindible revision legal antes de uso comercial.
- Los terminos del modelo base subyacente se conservan en `NOTICE.md` y `LICENSE-weights.txt`; el uso del paquete no exonera de esos terminos.
- Riesgo de alucinacion: no cuantificado; es una limitacion general de modelos de este tamano y aqui no hay evidencia de mitigacion.
- Posible dependencia fuerte de la capa Chronos (`chronos-learn==0.8.0`, `chronos-infer==0.8.0`) y de artefactos propietarios `.v9rk`/`.v9pp` firmados: si esos paquetes no son mantenidos o cambian de licencia, el modelo puede quedar inutilizable.
- Bajo soporte de la comunidad: 58 descargas y 0 likes; sin senales de mantenimiento ni de ecosistema.
- Idiomas y contexto no declarados: no apto para despliegues multilingues sin verificacion previa.
- La afirmacion de enrutamiento inferior a 2 ms no viene acompanada de metodologia ni de hardware de referencia.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/AtomGradient/Qwen3.8-Chronos-27B-VLM-8bit
- Archivo de licencia (en el propio repositorio): LICENSE
- Atribucion del modelo base: NOTICE.md
- Terminos de los pesos originales: LICENSE-weights.txt
- Paquetes Python referenciados en la model card: `chronos-learn==0.8.0`, `chronos-infer==0.8.0`
- No se han encontrado en la informacion disponible otros enlaces a paper, blog, repositorio de codigo ni demo.
