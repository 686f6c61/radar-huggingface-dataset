# IsValorum/Inkling-2-Mini-Unbound-APEX-I-MiniPlus-V2.1-GGUF

## Resumen

Inkling-2-Mini-Unbound-APEX-I-MiniPlus-V2.1-GGUF es una cuantización GGUF del modelo base nokeepai/Inkling-2-Mini-Unbound, publicada por IsValorum dentro de su serie de cuantizaciones APEX. El modelo base emplea una arquitectura denominada `inkling2_loop` con mezcla de expertos (MoE) y capacidades multimodales de imagen-a-texto, según los tags del repositorio. El resultado es un artefacto de 13,0 GB con 26.070.385.152 parámetros totales, pensado para ejecutarse con llama.cpp.

La relevancia de esta ficha reside en que se trata de una variante "abliterated" y "uncensored" del modelo base, es decir, con las capas de rechazo eliminadas o atenuadas, orientada a flujos de trabajo que requieren respuestas sin filtros de seguridad. La cuantización ha sido auditada tensor a tensor, con protecciones en F32 para determinados tensores recurrentes y de atención, y conserva la licencia Apache 2.0 del modelo original.

El autor distribuye además V-Agent, un agente de escritorio para Windows que integra varios motores locales de inferencia y servidores MCP, lo que sitúa este GGUF dentro de un ecosistema de uso local orientado a agentes. La información disponible sobre el modelo base es limitada: no se detallan datos de entrenamiento, idiomas ni benchmarks.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `inkling2_loop` (MoE, multimodal imagen-texto) |
| Parametros totales | 26.070.385.152 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF con mezcla de precisiones: Q4_K, Q6_K, Q8_0 y F32 por tensor (mapa quirúrgico auditable) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp); fuente de cuantización en BF16 |
| Tamano del repo | 13,0 GB |
| Tamano del tier MiniPlus | 12,09 GiB |
| Precision de origen | BF16 |
| iMatrix | `nokeepai_Inkling-2-Mini-Unbound-imatrix.gguf` |
| Tensores con proteccion F32 | 58 tensores observados |

## Arquitectura y entrenamiento

La arquitectura declarada es `inkling2_loop`, un diseño de mezcla de expertos con capacidades multimodales de imagen-a-texto, según los tags y el pipeline del repositorio. El mapa de tensores auditado revela componentes poco habituales en transformers estándar: `attn_rel`, `attn_rel_bias`, `attn_rel_clip`, `attn_k_conv`, `attn_k_conv_proj`, `attn_post_conv`, `attn_q_clip` y `output_res_query`. Estos nombres sugieren mecanismos de atención con sesgos relativos, convoluciones aplicadas a las proyecciones de clave y algún tipo de conexión residual o recurrente, coherente con la etiqueta `loop` del nombre de arquitectura.

La cuantización parte de pesos en BF16 y aplica un esquema quirúrgico por tensor: las proyecciones de atención principales (`attn_q`, `attn_k`, `attn_output`, `attn_rel`) se cuantizan en Q4_K, con `attn_output` elevado a Q6_K en las capas 5, 11, 17 y 23 (patrón `{5..23:6}`); las puertas de atención (`attn_gate`) y `attn_k_conv_proj` van en Q8_0; y los tensores de normalización, sesgos y convoluciones de atención (`attn_k_conv`, `attn_post_conv`, `attn_q_clip`, `attn_rel_bias`, `attn_rel_clip`) se mantienen en F32. La salida (`output.weight`) se conserva en Q6_K y `output_res_query` en F32, mientras que el embedding de tokens (`token_embd.weight`) se cuantiza en Q4_K. Se han observado 58 tensores protegidos en F32, presumiblemente los asociados a los mecanismos recurrentes de la arquitectura.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si el modelo base empleó RLHF, DPO u otras técnicas de alineación. La variante es explícitamente "abliterated" y "uncensored", lo que implica una modificación de las capas de rechazo respecto al modelo base original.

## Capacidades

- Generación de texto conversacional y multimodal: el pipeline es `image-text-to-text`, por lo que acepta imágenes junto con texto como entrada.
- Razonamiento y generación de código: capacidades propias de un modelo de 26 000 millones de parámetros, aunque sin benchmarks publicados que las cuantifiquen.
- Modo "uncensored" y "abliterated": responde sin las capas de rechazo habituales, orientado a contenido sin filtros de seguridad.
- Compatibilidad con endpoints: el tag `endpoints_compatible` indica que puede servirse mediante APIs compatibles.
- Ejecución local con llama.cpp: el formato GGUF permite inferencia en CPU, CUDA y Vulkan.
- Integración con agentes: el autor proporciona V-Agent, con siete servidores MCP (ficheros, comandos, búsqueda web DuckDuckGo, navegador autónomo, herramientas de escritorio, descargas HTTP y Hugging Face).
- Soporte de tool calling y razonamiento multi-paso: no confirmado explícitamente en la información disponible.

## Casos de uso

- Agente de escritorio local en Windows: el modelo puede cargarse en V-Agent y utilizarse con los siete servidores MCP integrados para automatizar tareas de ficheros, búsqueda web y control de escritorio, sin telemetría ni cuenta de usuario.
- Procesamiento de documentos e imágenes: al ser un modelo `image-text-to-text`, puede extraer y resumir información de capturas, escaneos o diagramas en flujos de trabajo locales con llama.cpp.
- Asistente conversacional sin filtros: adecuado para investigación sobre comportamiento de modelos abliterated y para escenarios donde las respuestas rechazadas por modelos alineados resultan un obstáculo (por ejemplo, análisis de contenido sensible en entornos controlados).
- Generación de código en pipelines locales: con 26 000 millones de parámetros y cuantización Q4_K/Q6_K, puede integrarse en entornos de desarrollo sin conexión, aunque no hay benchmarks que respalden su calidad en HumanEval o similares.
- Prototipado de agentes con herramientas: la combinación de V-Agent y llama.cpp permite construir flujos multi-paso con aprobaciones por acción y espacios de trabajo aislados, útil para validar arquitecturas de agentes antes de pasar a producción.
- Inferencia en hardware de consumo: el tier MiniPlus ocupa 12,09 GiB, lo que permite ejecutarlo en GPUs consumer con 16 GB o más de VRAM, o en modo CPU con llama.cpp para pruebas de concepto.
- Despliegue en servidores compatibles con endpoints: el tag `endpoints_compatible` facilita servirlo detrás de APIs compatibles con OpenAI para pruebas internas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el tier MiniPlus ocupa 12,09 GiB en disco; con overhead de contexto y caché KV, se recomienda un mínimo de 13-14 GB de VRAM para carga completa en GPU.
- GPUs recomendadas: RTX 4090 (24 GB), RTX 4080 (16 GB), A100 (40/80 GB) o H100 para mayor throughput; en GPUs de 16 GB el modelo cabe ajustadamente.
- GPUs consumer: sí, cabe en RTX 4090 y RTX 4080; en tarjetas de 12 GB no cabría en su totalidad y requeriría offloading parcial a CPU.
- Opciones de despliegue: llama.cpp (CUDA, Vulkan, CPU), V-Agent (con motores llama.cpp, Strata/PolyStrata, Strata Rust/RustingStrata y Project Maya opcional), y servidores compatibles con endpoints.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Inkling-2-Mini-Unbound APEX MiniPlus (este) | 26,07 B (MoE) | no disponible | Apache 2.0 | GGUF | Abliterated, multimodal, 12,09 GiB |
| Inkling-2-Mini-Unbound APEX NanoPlus | 26,07 B (MoE) | no disponible | Apache 2.0 | GGUF | Mismo base, tier menor, 10,23 GiB |
| nokeepai/Inkling-2-Mini-Unbound (base) | 26,07 B (MoE) | no disponible | Apache 2.0 | safetensors (BF16) | Modelo original sin cuantizar, con alineación original |

No se dispone de información sobre otros modelos comparables de la misma categoría (MoE multimodal abliterated de ~26 B) en la información proporcionada.

## Limitaciones y advertencias

- Modelo "abliterated" y "uncensored": las capas de rechazo han sido eliminadas o atenuadas, por lo que puede generar contenido dañino, ofensivo o inexacto sin advertencia; no es apto para aplicaciones de cara al público sin filtros adicionales.
- Riesgo de alucinación: no hay benchmarks publicados que cuantifiquen su fiabilidad; como todo modelo generativo, puede inventar datos.
- Idiomas soportados no documentados: no se puede garantizar un rendimiento adecuado en castellano u otros idiomas distintos del inglés.
- Longitud de contexto no disponible: no se puede planificar su uso en tareas de contexto largo sin verificación empírica.
- Licencia Apache 2.0: permite uso comercial, pero el autor del modelo base y el cuantizador no ofrecen garantías; conviene revisar las condiciones del modelo original.
- Procedencia de la iMatrix externa: el autor indica que no infiere la procedencia del fichero de iMatrix utilizado.
- Dependencia del ecosistema del autor: la integración principal (V-Agent) es específica de Windows y del software de IsValorum.
- Sin datos de entrenamiento ni de alineación: imposible evaluar sesgos conocidos o composición del dataset.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/IsValorum/Inkling-2-Mini-Unbound-APEX-I-MiniPlus-V2.1-GGUF
- Modelo base: https://huggingface.co/nokeepai/Inkling-2-Mini-Unbound
- Tier NanoPlus: https://huggingface.co/IsValorum/Inkling-2-Mini-Unbound-APEX-I-NanoPlus-V2.1-GGUF
- V-Agent (repositorio): https://github.com/IsValorum/V-Agent
- V-Agent (última release): https://github.com/IsValorum/V-Agent/releases/latest
- Notas de release de V-Agent: https://github.com/IsValorum/V-Agent/releases
- Arquitectura de V-Agent: https://github.com/IsValorum/V-Agent/blob/main/docs/ARCHITECTURE.md
- Licencia de V-Agent: https://github.com/IsValorum/V-Agent/blob/main/LICENSE
- Apoyo al autor (Ko-fi): https://ko-fi.com/isvalorum
