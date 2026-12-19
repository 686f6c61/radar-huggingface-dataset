# IsValorum/Muse-Glimmer-1.5-30B-VAL-APEX-PicoPlus-V3-GGUF

## Resumen

Muse-Glimmer-1.5-30B-VAL-APEX-PicoPlus-V3-GGUF es una cuantización GGUF de precisión mixta del modelo multimodal Muse-Glimmer-1.5-30B, publicada por el usuario IsValorum dentro de su serie APEX. El modelo base, desarrollado por meta-models, es un modelo de 30B de parámetros (27.854.794.240 pesos según los metadatos del Hub) con pipeline image-text-to-text, es decir, acepta texto e imágenes como entrada y genera texto. Esta variante concreta, PicoPlus, ocupa 9.17 GiB de pesos cuantizados y está pensada para ejecutarse en llama.cpp con hardware de consumo.

La relevancia de esta ficha radica en que permite ejecutar un modelo multimodal de 30B con un footprint inferior a 10 GiB gracias a una cuantización quirúrgica por tensor: las proyecciones de atención se mantienen en Q8_0 o Q4_K mientras que las FFN densas se comprimen hasta IQ1_M, IQ2_XS e IQ2_XXS. El repositorio tiene 15.3 GB totales (incluyendo ficheros auxiliares y mapas de tensores), licencia Apache 2.0 y fue creado el 19 de diciembre de 2026. No se dispone de datos de descargas ni de idiomas declarados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text); detalles de arquitectura no disponibles |
| Parametros totales | 27.854.794.240 (≈27,85B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF con cuantización mixta por tensor: Q8_0, Q6_K, Q4_K, IQ2_XS, IQ2_XXS, IQ1_M (y otras variantes de la familia IQ) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo base es Muse-Glimmer-1.5-30B de meta-models, con pipeline image-text-to-text, lo que implica un codificador visual acoplado a un backbone de lenguaje. Los metadatos del GGUF auditan 52 bloques (`blk.0` a `blk.51`), con proyecciones de atención `attn_q`, `attn_k`, `attn_v`, `attn_output` y `attn_gate` por bloque, además de FFN densas con `ffn_gate`, `ffn_up` y `ffn_down`. La presencia de `attn_gate` sugiere mecanismos de atención con compuertas, aunque no se dispone de la model card del modelo base para confirmar detalles de arquitectura, número de tokens de entrenamiento, composición del dataset ni si hubo RLHF o DPO.

La innovación destacable de esta publicación es la cuantización quirúrgica por tensor: las proyecciones de atención se preservan en Q8_0 (k, v, output) y Q4_K (q, gate), el `output.weight` en Q6_K y el `token_embd.weight` en Q4_K, mientras que las FFN densas de los bloques centrales (4 a 47) se comprimen a IQ1_M y las capas extremas (0, 1-3, 48-51) a IQ2_XS o IQ2_XXS. El autor indica que la cuantización se calculó con clusters de cómputo en la nube financiados de su bolsillo y emplea imatrix. No se especifica si se aplicó decodificación especulativa ni técnicas de atención lineal.

## Capacidades

- Generación de texto conversacional (tag `conversational`).
- Procesamiento de imagen y texto combinados (pipeline `image-text-to-text`): descripción de imágenes, respuesta a preguntas visuales y diálogo con contexto visual.
- Razonamiento y generación de código: capacidades esperables en un modelo de 30B, aunque no hay benchmarks que las confirmen.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: el autor promociona su aplicación V-Agent con siete servidores MCP, lo que sugiere compatibilidad con flujos agénticos, pero no se documenta en la model card del modelo.
- Capacidades multilingües: no disponible (no se declaran idiomas).
- Modo de razonamiento extendido (etiquetas think): no disponible.
- Compatibilidad con endpoints: tag `endpoints_compatible`.

## Casos de uso

- Asistente local multimodal en escritorio: con 9.17 GiB de pesos, el modelo cabe en GPUs de consumo de 12-16 GB y permite consultas sobre capturas de pantalla, documentos escaneados o fotos sin enviar datos a la nube, algo relevante para flujos con información sensible.
- Automatización de extracción de información de documentos: el pipeline image-text-to-text permite pasar páginas de facturas o formularios como imagen y obtener campos estructurados en texto, con la ventaja de que la cuantización IQ reduce el coste de memoria frente al modelo en BF16.
- Agente de escritorio con herramientas: el autor distribuye V-Agent con servidores MCP para ficheros, comandos, búsqueda web y navegador; el modelo puede actuar como cerebro local en esos flujos si el formato de chat y tool calling del modelo base lo soporta.
- Prototipado de aplicaciones de visión por computador con LLM: investigadores sin acceso a GPUs de datacenter pueden evaluar un modelo de 30B multimodal en una RTX 4090 o similar usando llama.cpp, comparando calidad frente a cuantizaciones más agresivas (NanoPlus, MicroPlus) o más conservadoras (MiniPlus).
- Chat conversacional con contexto visual en entornos sin conectividad: despliegue en portátiles con GPU de 16 GB mediante llama.cpp con backend CUDA o Vulkan, útil en entornos industriales o de campo.
- Evaluación comparativa de cuantizaciones: el repositorio incluye un mapa por tensor auditable (`tensor-map.tsv`) y enlaces a las variantes MiniPlus, NanoPlus y MicroPlus, lo que facilita estudios de degradación de calidad según el esquema de cuantización elegido.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 9.17 GiB solo para los pesos en esta variante PicoPlus; hay que añadir la caché KV y el coste del codificador visual, por lo que en la práctica se recomienda un mínimo de 12 GB de VRAM para contexto moderado.
- GPU recomendadas: RTX 4090 (24 GB) o RTX 4080 (16 GB) para ejecución cómoda con contexto amplio; GPUs de 12 GB como RTX 3060 12 GB o RTX 4070 pueden funcionar con contexto reducido. En datacenter, A100 o H100 son sobredimensionadas para esta cuantización, pero permiten mayor contexto y throughput.
- Cabe en GPU de consumo: sí, en GPUs de 12 GB o más; en GPUs de 8 GB requeriría descarga parcial a CPU (offload) o una variante más pequeña de la familia (MicroPlus 9.91 GiB, NanoPlus 11.39 GiB, MiniPlus 13.66 GiB).
- Opciones de despliegue: llama.cpp (CUDA, Vulkan, CPU), V-Agent (aplicación de escritorio del autor con motores llama.cpp, Strata/PolyStrata, Strata Rust y Project Maya), y cualquier runtime compatible con GGUF. No se menciona soporte explícito de vLLM, Ollama o TGI en la información disponible.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion / footprint | Licencia | Notas |
|---|---|---|---|---|---|
| Muse-Glimmer-1.5-30B VAL-APEX PicoPlus (este) | 27,85B | no disponible | GGUF mixto, 9.17 GiB | Apache 2.0 | Variante más agresiva de la familia APEX |
| Muse-Glimmer-1.5-30B VAL-APEX MicroPlus | 27,85B | no disponible | GGUF mixto, 9.91 GiB | Apache 2.0 | Menos comprimida que PicoPlus |
| Muse-Glimmer-1.5-30B VAL-APEX NanoPlus | 27,85B | no disponible | GGUF mixto, 11.39 GiB | Apache 2.0 | Compromiso intermedio |
| Muse-Glimmer-1.5-30B VAL-APEX MiniPlus | 27,85B | no disponible | GGUF mixto, 13.66 GiB | Apache 2.0 | La variante más conservadora de la familia |

No se dispone de información sobre modelos comparables de otros autores con la misma tarea y tamaño en la documentación proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible; no hay model card del modelo base que documente sesgos.
- Riesgo de alucinación: no cuantificado; las cuantizaciones IQ1_M e IQ2_XXS en las FFN densas de los bloques centrales pueden degradar la fidelidad de forma apreciable frente al modelo en BF16, especialmente en tareas de razonamiento y matemáticas.
- Limitaciones de contexto o idioma: la longitud de contexto no está documentada y los idiomas soportados no se declaran; conviene verificar ambos en la model card del modelo base antes de usarlo en producción.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene revisar la licencia del modelo base (meta-models/Muse-Glimmer-1.5-30B) por si impone condiciones adicionales.
- Caveats para producción: esta es una cuantización de terceros no oficial; el autor no garantiza equivalencia funcional con el modelo base. El repositorio no tiene descargas ni likes en el momento de la consulta, por lo que no hay validación comunitaria. La fecha de creación (diciembre de 2026) y la ausencia de benchmarks publicados aconsejan evaluar el modelo en el caso de uso concreto antes de desplegarlo. El soporte de tool calling y de agentes no está confirmado en la documentación del modelo.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/IsValorum/Muse-Glimmer-1.5-30B-VAL-APEX-PicoPlus-V3-GGUF
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Variante MiniPlus: https://huggingface.co/IsValorum/Muse-Glimmer-1.5-30B-VAL-APEX-MiniPlus-V3-GGUF
- Variante NanoPlus: https://huggingface.co/IsValorum/Muse-Glimmer-1.5-30B-VAL-APEX-NanoPlus-V3-GGUF
- Variante MicroPlus: https://huggingface.co/IsValorum/Muse-Glimmer-1.5-30B-VAL-APEX-MicroPlus-V3-GGUF
- Aplicación V-Agent: https://github.com/IsValorum/V-Agent
- Releases de V-Agent: https://github.com/IsValorum/V-Agent/releases/latest
- Arquitectura de V-Agent: https://github.com/IsValorum/V-Agent/blob/main/docs/ARCHITECTURE.md
- Apoyo al autor (Ko-fi): https://ko-fi.com/isvalorum
