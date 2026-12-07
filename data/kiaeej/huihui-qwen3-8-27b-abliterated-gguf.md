# kiaeej/Huihui-Qwen3.8-27B-abliterated-GGUF

## Resumen

Huihui-Qwen3.8-27B-abliterated-GGUF es una versión "abliterated" (sin mecanismos de rechazo) del modelo Qwen/Qwen3.8-27B, publicada por el usuario kiaeej bajo el paraguas del proyecto huihui-ai. La abliteración es una técnica que elimina la dirección de activación asociada a las negativas del modelo mediante la modificación directa de pesos, sin recurrir a TransformerLens, tal como documenta el repositorio remove-refusals-with-transformers. El resultado es un modelo que responde a peticiones que el modelo base rechazaría.

El modelo conserva la arquitectura del Qwen3.8-27B original, con 27.320.697.856 parámetros totales y una pipeline declarada de image-text-to-text, lo que indica capacidades multimodales (visión). La model card menciona atención híbrida y un contexto que puede extenderse hasta 1.048.576 tokens mediante RoPE scaling tipo yarn, partiendo de una ventana original de 262.144 tokens. El repositorio incluye múltiples variantes de cuantización GGUF, desde BF16 hasta formatos ternarios de 2 bits.

La relevancia de esta ficha radica en que el repositorio es un caso de estudio de cuantización extrema y modificación de pesos: incluye variantes derivadas de Unsloth, ISTA-DASLab, ConwayResearch y prism-ml, con parches que solo ablan capas específicas (de la 22 a la 52, o de la 17 a la 52) para preservar el rendimiento del modelo original. El tamaño del repositorio (865,3 GB) refleja la acumulación de todas estas variantes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con atención híbrida (según tags: hybrid-attention), multimodal image-text-to-text |
| Parametros totales | 27.320.697.856 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 262.144 tokens nativos; hasta 1.048.576 con RoPE scaling yarn (según model card) |
| Tipos de cuantizacion | BF16, Q8_0, Q8_0_L, Q6_K, Q6_K_L, Q5_K, Q5_K_L, Q4_K, Q4_K_L, Q3_K, Q3_K_L, Q2_K, Q2_K_L, UD-IQ1_S, ternario 2-bit (PTQ1), GSQ-RCO, entre otras variantes derivadas |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

El modelo base Qwen3.8-27B emplea una arquitectura transformer con atención híbrida, según los tags del repositorio. La model card menciona explícitamente componentes como `ssm_out` y `attn_output` entre los pesos objeto de abliteración, lo que sugiere la presencia de capas de estado espacial (SSM) combinadas con atención, aunque no se detalla la proporción ni la disposición exacta. El modelo es multimodal (pipeline image-text-to-text) e incluye un componente visual (`mmproj`) y un módulo MTP (multi-token prediction).

El proceso de abliteración consiste en identificar la dirección de activación que provoca los rechazos y restarla de los pesos correspondientes. En esta ficha, la model card indica que en las primeras versiones se retuvieron las primeras 15 capas sin abliterar, y en actualizaciones posteriores se abliteraron solo las capas 17 a 52 o 22 a 52 (indexación 0-based). Los pesos objetivo (`token_embd`, `output`, `ffn_down`, `ssm_out`, `attn_output`) se convierten a Q8_0 o BF16 en las variantes por debajo de Q8_0 para mejorar la calidad de respuesta, lo que da lugar a los sufijos `_L`. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni el uso de RLHF/DPO en el modelo base.

## Capacidades

- Generación de texto y razonamiento conversacional multi-turno.
- Procesamiento de imagen y texto (image-text-to-text), con componente visual `mmproj`.
- Generación de código y matemáticas (heredadas del modelo base Qwen3.8-27B, aunque no se detallan benchmarks).
- Soporte de tool calling y function calling mediante plantilla Jinja (`--jinja` en llama-server).
- Capacidades de agente y razonamiento multi-paso, con soporte de MTP (multi-token prediction).
- Modo "uncensored": responde a peticiones que el modelo base rechazaría, por diseño de la abliteración.
- Contexto largo: hasta 1.048.576 tokens con configuración yarn.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Capacidades especiales: variantes ternarias de 2 bits para inferencia on-device (requieren fork de llama.cpp de PrismML).

## Casos de uso

- Investigación sobre alineación y seguridad: el modelo permite estudiar qué tipos de peticiones acepta un modelo abliterated frente al base, útil para evaluar mecanismos de rechazo y robustez de salvaguardas en pipelines de moderación.
- Evaluación de cuantización extrema: las variantes ternarias y de 2 bits permiten medir la degradación de calidad en contextos de recursos muy limitados, comparando Q2_K_L, IQ1_S y PTQ1 sobre las mismas tareas.
- Despliegue on-device con contexto largo: la variante ternaria con kernels híbridos en el fork PrismML-Eng/llama.cpp permite ejecutar un modelo de 27B en hardware de consumo con ventanas de contexto amplias.
- Generación de código en entornos controlados: el soporte de tool calling y plantilla Jinja permite integrarlo en pipelines de CI/CD internos donde se requiera un modelo sin restricciones de contenido para tareas de refactorización o generación de tests.
- Procesamiento de documentos con imágenes: la pipeline image-text-to-text y el componente `mmproj` permiten extraer información de capturas, diagramas o documentos escaneados en flujos de automatización.
- Análisis de conversaciones multi-turno de gran longitud: con 262.144 tokens nativos y hasta 1.048.576 con yarn, es adecuado para resumir hilos extensos, auditorías de logs o análisis de transcripciones largas.
- Prototipado de agentes autónomos: el MTP y el soporte de razonamiento multi-paso permiten construir agentes que planifican y ejecutan subtareas con llamadas a herramientas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: BF16 requiere aproximadamente 54,6 GB solo para pesos (27,32B × 2 bytes), más overhead de contexto KV; con 1M de contexto y caché BF16 el requisito crece de forma significativa.
- GPU recomendadas: la model card cita 2× RTX 6000 Pro para BF16 con 1M de contexto; para cuantizaciones Q4_K o Q5_K se puede reducir a una sola GPU de 24-48 GB; las variantes ternarias de 2 bits apuntan a hardware de consumo.
- Cabe en consumer GPU: las variantes Q2_K, IQ1_S y ternarias están diseñadas para caber en GPUs de consumo (RTX 4090, 3090) e incluso en dispositivos on-device; las variantes BF16 y Q8_0 no caben en una sola GPU de consumo.
- Opciones de despliegue: llama.cpp (llama-server), con flags `-ngl`, `-fa on`, `--rope-scaling yarn`, `--cache-type-k/v`; las variantes ternarias requieren el fork PrismML-Eng/llama.cpp (stock llama.cpp no las ejecuta); también compatible con transformers y endpoints compatibles.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Huihui-Qwen3.8-27B-abliterated-GGUF | 27,32B | 262.144 (1.048.576 con yarn) | apache-2.0 | GGUF en HF | Abliterated, multimodal, múltiples cuantizaciones |
| Qwen/Qwen3.8-27B (base) | 27,32B | 262.144 | apache-2.0 | HF (safetensors) | Modelo original con rechazos; sin variantes GGUF propias |
| unsloth/Qwen3.8-27B-GGUF | 27,32B | 262.144 | apache-2.0 | GGUF en HF | Cuantizaciones UD estándar, sin abliterar |
| prism-ml/Ternary-Bonsai-2-27B-gguf | 27B aprox. | no disponible | no disponible | GGUF en HF | Ternario 2-bit, requiere fork de llama.cpp |

## Limitaciones y advertencias

- La abliteración es una implementación "cruda" y de prueba de concepto según la propia model card; puede degradar capacidades de razonamiento, coherencia y seguridad.
- Riesgo elevado de alucinación y de respuestas dañinas: al eliminar los rechazos, el modelo puede generar contenido inapropiado, ilegal o peligroso sin filtro.
- Sesgos: no se documentan evaluaciones de sesgo; el modelo base Qwen puede arrastrar sesgos de sus datos de entrenamiento.
- Idiomas soportados no documentados; el rendimiento multilingüe no está verificado.
- Restricciones de licencia: apache-2.0 permite uso comercial, pero el uso de un modelo abliterated en producción conlleva responsabilidad legal y reputacional; se recomienda moderación externa.
- Las variantes ternarias requieren un fork específico de llama.cpp (PrismML-Eng/llama.cpp); stock llama.cpp no las ejecuta.
- Las variantes con sufijo `_L` no son cuantizaciones estándar; Q2_K_L puede ser mayor que Q3_K o Q4_K, lo que complica la planificación de almacenamiento.
- El repositorio acumula múltiples variantes derivadas de terceros (Unsloth, ISTA-DASLab, ConwayResearch, ukisai) con parches parciales; la calidad y coherencia entre variantes no está garantizada.
- El modelo base Qwen3.8-27B no está verificado en esta ficha; los datos de arquitectura y entrenamiento provienen de tags y de la model card del derivado.

## Enlaces

- Hugging Face: https://huggingface.co/kiaeej/Huihui-Qwen3.8-27B-abliterated-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Repositorio de abliteración: https://github.com/Sumandora/remove-refusals-with-transformers
- Cuantizaciones Unsloth: https://huggingface.co/unsloth/Qwen3.8-27B-GGUF
- Variante ternaria: https://huggingface.co/prism-ml/Ternary-Bonsai-2-27B-gguf
- Fork llama.cpp para ternario: https://github.com/PrismML-Eng/llama.cpp
- GSQ-RCO: https://huggingface.co/ISTA-DASLab/Qwen3.8-27B-GSQ-RCO-GGUF
- Underdog-Saluki: https://huggingface.co/ConwayResearch/Underdog-Saluki-27B-1.0
- Swift-1.5: https://huggingface.co/ukisai/Swift-1.5-Qwen3.8-27B-GSQ-RCO-GGUF
- README del parche Unsloth: https://huggingface.co/huihui-ai/Huihui-Qwen3.8-27B-abliterated-GGUF/tree/main/patch-unsloth
