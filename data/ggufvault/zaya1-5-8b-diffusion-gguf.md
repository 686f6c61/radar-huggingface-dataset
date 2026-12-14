# ggufvault/ZAYA1.5-8B-Diffusion-GGUF

## Resumen

ZAYA1.5-8B-Diffusion es un modelo de lenguaje de 8.840.069.624 parámetros (etiquetado como 9,51B en la model card) desarrollado por Zyphra. La ficha que nos ocupa es la cuantización GGUF Q8_0 publicada por ggufvault, que permite ejecutar el modelo en local mediante llama.cpp, Ollama, LM Studio o Jan sin necesidad de infraestructura de GPU profesional. La arquitectura declarada es ZayaForCausalLM, con una ventana de contexto máxima de 131.072 tokens y licencia Apache 2.0.

El modelo se presenta como un transformer con soporte de tool calling, modo conversacional y capacidades de razonamiento multi-paso. Los tags de la model card mencionan "diffusion" y "speculative-decoding", lo que sugiere la incorporación de técnicas de decodificación especulativa o variantes de generación no autorregresiva, aunque la documentación proporcionada no detalla el mecanismo concreto. También aparece el tag "mixture-of-experts", pero no se confirma en los metadatos de parámetros ni en la arquitectura declarada.

La relevancia de esta ficha radica en que ofrece una vía práctica para desplegar un modelo de ~9B con contexto de 128K en hardware de consumo, algo poco habitual en esa franja de tamaño. El repositorio tiene 23,7 GB y el archivo Q8_0 ocupa 9,53 GB, con un requisito estimado de ~11,6 GB de VRAM/RAM.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ZayaForCausalLM (transformer causal; tags adicionales mencionan diffusion y mixture-of-experts, no confirmados en detalle) |
| Parametros totales | 8.840.069.624 (metadatos Hub); 9,51B segun model card |
| Parametros activos | no disponible |
| Longitud de contexto | 131.072 tokens (128K) |
| Tipos de cuantizacion | Q8_0 (este repo); Q6_K, Q5_K_M, Q4_K_M mencionados en la model card; IQ4_NL, IQ4_XS, IQ3_M en repo i1-GGUF separado |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (safetensors en el modelo base Zyphra/ZAYA1.5-8B-Diffusion) |

## Arquitectura y entrenamiento

La arquitectura declarada es ZayaForCausalLM, un transformer causal con ventana de contexto de 131.072 tokens. Los tags de la model card incluyen "diffusion", "speculative-decoding" y "mixture-of-experts", lo que apunta a posibles innovaciones en el proceso de generación (decodificación especulativa o generación tipo diffusion) y a una posible estructura MoE, aunque los metadatos de parámetros del Hub no permiten confirmar un recuento de parámetros activos ni la proporción de expertos. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron fases de RLHF, DPO o similar.

La model card del repositorio GGUF no incluye detalles sobre el proceso de entrenamiento del modelo base; se limita a describir la conversión a GGUF mediante llama.cpp con cuantización estática K-Quant. Tampoco se documentan innovaciones técnicas concretas más allá de las etiquetas mencionadas. Cualquier afirmación sobre datos de entrenamiento o metodología de alineación sería especulativa y no se incluye aquí.

## Capacidades

- Generación de texto conversacional en inglés con formato ChatML (`<|im_start|>` / `<|im_end|>`).
- Soporte de tool calling / function calling mediante bloque `<tools>` en el system prompt y respuestas en `<tool_call>` con JSON.
- Modo conversacional multi-turno con contexto largo de hasta 128K tokens.
- Razonamiento multi-paso y uso como agente (los tags mencionan tool-calling y conversational; no se detalla el soporte de agentes más allá del function calling).
- Capacidades multilingües: limitadas al inglés según el campo `language: en`.
- Posible decodificación especulativa o generación tipo diffusion (según tags, sin documentación técnica en la información disponible).
- No se confirman capacidades de visión, audio ni modo thinking explícito.

## Casos de uso

- Asistente conversacional local en inglés: el modelo puede gestionar diálogos multi-turno con contexto de hasta 128K tokens, adecuado para sesiones largas de soporte o tutoría en un equipo de sobremesa con ~12 GB de VRAM.
- Automatización de tool calling en flujos internos: gracias al formato nativo de function calling, se puede integrar en pipelines que consulten APIs, bases de datos o servicios internos mediante llama-server con `--jinja`.
- Procesamiento de documentos largos: la ventana de 131.072 tokens permite resumir o extraer información de contratos, informes o transcripciones extensas en una sola pasada, sin fragmentación.
- Prototipado de agentes en local: combinado con Ollama o LM Studio, sirve para validar lógicas de agente y razonamiento multi-paso antes de migrar a modelos mayores en producción.
- Generación de código asistida en entornos sin conexión: el modelo puede integrarse en editores o CLIs que consuman una API compatible con OpenAI servida por llama-server, manteniendo el código dentro de la infraestructura local.
- Investigación y evaluación de técnicas de decodificación: al incluir tags de diffusion y speculative-decoding, es un candidato para estudiar el impacto de estas técnicas en calidad y latencia frente a decodificación autorregresiva estándar.
- Despliegue en estaciones de trabajo con GPU de consumo: el archivo Q8_0 de 9,53 GB cabe en GPUs de 12-16 GB (RTX 3060 12 GB, RTX 4070 Ti, RTX 4080) con offload completo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para Q8_0: ~11,6 GB (9,53 GB de pesos + 1-2 GB de KV-cache según la guía del autor).
- GPU recomendadas: RTX 3060 12 GB, RTX 4070 Ti, RTX 4080, RTX 4090, A100, H100 para despliegues de mayor concurrencia.
- Cabe en GPU de consumo: sí, en modelos con 12 GB o más de VRAM para Q8_0; cuantizaciones menores (Q4_K_M, Q5_K_M) reducen el requisito y permiten GPUs de 8 GB.
- Opciones de despliegue: llama.cpp (CLI y llama-server), Ollama, LM Studio, Jan, KoboldCpp, Open WebUI mediante API compatible con OpenAI.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| ZAYA1.5-8B-Diffusion (este) | ~8,8-9,5B | 131.072 | Apache 2.0 | GGUF Q8_0 y otras quants | Tool calling, tags de diffusion/speculative decoding |
| Modelos comparables de ~8-9B | no disponible | no disponible | no disponible | no disponible | No se dispone de datos de benchmarks ni de alternativas concretas en la informacion proporcionada |

No se dispone de información suficiente para establecer una comparativa cuantitativa con alternativas de la misma categoría. Se recomienda evaluar el modelo frente a otros de ~8-9B con contexto largo y licencia permisiva (por ejemplo, familias Llama 3.1 8B o Qwen2.5 7B) mediante pruebas propias, dado que no hay benchmarks publicados en la documentación disponible.

## Limitaciones y advertencias

- Idioma: el modelo solo declara soporte de inglés (`language: en`); el rendimiento en castellano no está garantizado.
- Riesgo de alucinación: no se documentan evaluaciones de fidelidad ni de tasas de alucinación; en producción conviene añadir verificación externa.
- Sesgos: no se proporciona información sobre sesgos conocidos ni sobre el proceso de alineación del modelo base.
- Licencia Apache 2.0: permite uso comercial, pero se recomienda revisar la model card del modelo base Zyphra/ZAYA1.5-8B-Diffusion por si hubiera condiciones adicionales no reflejadas en esta cuantización.
- Arquitectura no confirmada: los tags mencionan mixture-of-experts y diffusion, pero no se detalla el mecanismo; no asumir comportamientos específicos sin validación empírica.
- Contexto largo: aunque se declaran 128K tokens, el rendimiento efectivo en contextos muy largos no está documentado y puede degradarse.
- Cuantización Q8_0: prácticamente equivalente a BF16 según el autor, pero las cuantizaciones menores (Q4_K_M, etc.) pueden introducir pérdida de calidad no cuantificada en la información disponible.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: no hay evidencia comunitaria de validación.

## Enlaces

- Repositorio GGUF: https://huggingface.co/ggufvault/ZAYA1.5-8B-Diffusion-GGUF
- Modelo base: https://huggingface.co/Zyphra/ZAYA1.5-8B-Diffusion
- Repositorio i1-GGUF (iQuants): https://huggingface.co/ggufvault/ZAYA1.5-8B-Diffusion-i1-GGUF
- Perfil del cuantizador: https://huggingface.co/ggufvault
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Descarga directa Q8_0: https://huggingface.co/ggufvault/ZAYA1.5-8B-Diffusion-GGUF/resolve/main/ZAYA1.5-8B-Diffusion-Q8_0.gguf
