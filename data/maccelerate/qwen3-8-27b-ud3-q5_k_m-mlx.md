# maccelerate/Qwen3.8-27B-UD3-Q5_K_M-MLX

## Resumen

Qwen3.8-27B-UD3-Q5_K_M-MLX es una reencodificación nativa en MLX del modelo Qwen3.8-27B de Alibaba Qwen, publicada por el usuario maccelerate. No se trata de un modelo entrenado desde cero, sino de una conversión de cuantización: parte de los pesos bf16 limpios del modelo original y aplica la misma asignación de bits por tensor que el GGUF dinámico `Q5_K_M` de Unsloth, pero reescrita en el formato afín de MLX para su ejecución en Apple Silicon. El resultado es un checkpoint de 19,72 GB con 27.320.697.856 parámetros totales y 5,774 bits efectivos por peso cuantizado.

La relevancia de esta ficha es doble. Por un lado, documenta un caso concreto de cuantización mixta por tensor (124 tensores a 8 bits, 160 a 6 bits, 189 a 5 bits y 33 a 4 bits, sobre un total de 506) que preserva la cabeza MTP (multi-token prediction) del modelo base para decodificación especulativa. Por otro, advierte de una restricción de runtime poco habitual: el modelo está pensado para `mlx-serve`, y la librería estándar `mlx-lm` no está soportada para esta disposición MTP de Qwen3.8.

El modelo es solo texto (la torre de visión se omite en esta release), está licenciado bajo Apache-2.0 y su modelo base es Qwen/Qwen3.8-27B. La información pública disponible no incluye datos de entrenamiento, idiomas soportados ni benchmarks, por lo que esta ficha se limita a lo verificable en la model card y en los metadatos de Hugging Face.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen3.5/Qwen3.8) con cabeza MTP inline; pesos en formato afín MLX |
| Parámetros totales | 27.320.697.856 |
| Parámetros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | Mixta por tensor: 8 bits (124 tensores), 6 bits (160), 5 bits (189), 4 bits (33); 5,774 bits efectivos por peso |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (10 shards, formato MLX), 19,72 GB |

## Arquitectura y entrenamiento

El checkpoint deriva de Qwen/Qwen3.8-27B (revisión bf16 `1d4bf0f2ff6012fd82039f2fa52739d0dd7c60c0`) y conserva la arquitectura del modelo base, incluyendo una capa MTP inline que habilita decodificación especulativa. La conversión la realiza la herramienta open source `maccelerate`, que lee la asignación de bits por tensor del GGUF `Qwen3.8-27B-UD-Q5_K_M.gguf` de Unsloth (SHA-256 `2de73110cb254cbf09b54b717578dadff12ef1194e7271527e68202f39ba4bfd`) y recuantiza los pesos bf16 limpios en el formato afín de MLX con la misma anchura por tensor. No es una conversión sin pérdidas desde GGUF ni pretende paridad numérica con los codebooks K-quant o IQ de llama.cpp.

La model card no aporta información sobre el corpus de entrenamiento del modelo base, el número de tokens, ni si hubo RLHF, DPO u otras etapas de alineación. Tampoco se documenta la revisión del GGUF de origen ni la del conversor en el manifiesto publicado. El repositorio incluye un `manifest.json` con la asignación de anchuras, validaciones estructurales y hashes de los shards para esta build concreta, lo que facilita la reproducibilidad de la conversión aunque no la del entrenamiento original.

## Capacidades

- Generación de texto conversacional y continuaciones de formato largo, heredadas del modelo base Qwen3.8-27B.
- Razonamiento multi-paso y matemáticas: capacidad esperable del modelo base, aunque no se documentan evaluaciones en esta release.
- Generación de código: capacidad esperable del modelo base, sin benchmarks publicados en la model card.
- Decodificación especulativa mediante la cabeza MTP incluida en el checkpoint, siempre que el runtime la active.
- Procesamiento solo de texto: la torre de visión se omite explícitamente en esta release.
- Soporte de tool calling y function calling: no confirmado en la información disponible.
- Capacidades multilingües: no documentadas en esta ficha.
- Ejecución en Apple Silicon mediante `mlx-serve` con cuantización de KV cache configurable (por ejemplo, `--kv-quant 8`).

## Casos de uso

- Prototipado local en Mac con Apple Silicon: desarrolladores que quieran probar un modelo de 27B en un portátil o Mac Studio sin GPU dedicada, usando `mlx-serve` y el checkpoint ya cuantizado en 19,72 GB.
- Asistentes de código en el escritorio: integración en editores o CLIs locales para autocompletado y refactorización, aprovechando la ventana de contexto del modelo base y la decodificación especulativa para reducir latencia.
- Generación de documentación técnica: redacción y resumen de documentos largos en local, con la ventaja de no enviar datos a servicios externos.
- Investigación en cuantización: estudio comparativo de la asignación dinámica por tensor (8/6/5/4 bits) frente a cuantizaciones uniformes, usando el `manifest.json` como referencia reproducible.
- Evaluación de decodificación especulativa: banco de pruebas para medir la ganancia de la cabeza MTP en MLX frente a decodificación autoregresiva estándar.
- Servicio de inferencia personal en red local: despliegue de un endpoint de texto con `mlx-serve` para automatizaciones domésticas o de pequeño equipo, con control total sobre los pesos y la licencia Apache-2.0.
- Fine-tuning ligero o adaptación posterior: al estar en safetensors y con licencia permisiva, sirve como punto de partida para LoRA sobre MLX, siempre que el runtime soporte el layout MTP.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM/unified memory: los archivos ocupan 19,72 GB; el consumo real depende de la KV cache, la longitud de contexto y las peticiones concurrentes. La model card no declara un mínimo de memoria.
- Disco: al menos 20 GB libres para los archivos del modelo, más espacio de trabajo durante la descarga.
- GPU recomendadas: Apple Silicon (M-series) con macOS; no se documenta soporte para GPU NVIDIA, AMD ni CPU x86.
- ¿Cabe en GPU de consumo? Sí, en Mac con memoria unificada suficiente (orientativamente 32 GB o más para contexto moderado), aunque el fabricante no garantiza una configuración mínima.
- Opciones de despliegue: `mlx-serve` es el runtime soportado. `mlx-lm` estándar no está soportado para este layout MTP de Qwen3.8 y puede cargar sin producir resultados válidos. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. La presencia de MTP permite activar decodificación especulativa si el runtime lo configura.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cuantización | Licencia | Runtime |
|---|---|---|---|---|---|
| Qwen3.8-27B-UD3-Q5_K_M-MLX (esta ficha) | 27,3 B | no disponible | Mixta 8/6/5/4 bits MLX, 5,774 bpw | Apache-2.0 | `mlx-serve` (Apple Silicon) |
| Qwen/Qwen3.8-27B (bf16) | 27,3 B | no disponible | bf16 sin cuantizar | Apache-2.0 | vLLM, TGI, transformers, etc. |
| unsloth/Qwen3.8-27B-GGUF (Q5_K_M) | 27,3 B | no disponible | GGUF K-quant mixto | Apache-2.0 | llama.cpp y derivados |

La comparación se limita al ecosistema del propio modelo base porque la información disponible no incluye alternativas de otros fabricantes con datos verificables. Frente al bf16, esta versión reduce el peso a 19,72 GB a costa de precisión numérica; frente al GGUF de origen, mantiene la misma asignación por tensor pero cambia el formato y el runtime objetivo.

## Limitaciones y advertencias

- No hay paridad numérica con el GGUF de origen: la recuantización a formato afín MLX introduce diferencias respecto a los codebooks K-quant de llama.cpp.
- Runtime restringido: `mlx-lm` estándar no está soportado; usar otra herramienta puede cargar el modelo sin dar resultados válidos.
- Solo texto: la torre de visión se omite, por lo que no sirve para tareas multimodales.
- Idiomas soportados no documentados; no se puede garantizar calidad multilingüe sin evaluación propia.
- Longitud de contexto no especificada en la información disponible; el consumo de memoria crece con la KV cache y el número de peticiones concurrentes.
- Riesgo de alucinación y sesgos: no se documentan evaluaciones de seguridad, sesgo ni alineación para esta conversión; son los heredados del modelo base, no verificados aquí.
- La revisión del GGUF de origen y la del conversor no quedaron registradas en el manifiesto, lo que limita la trazabilidad exacta de la build.
- Licencia Apache-2.0 permisiva para uso comercial, pero conviene revisar también las condiciones del modelo base y del GGUF de Unsloth para la atribución.
- Sin benchmarks publicados: no se puede afirmar rendimiento comparable al bf16 en tareas concretas sin medirlo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/maccelerate/Qwen3.8-27B-UD3-Q5_K_M-MLX
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- GGUF de origen (Unsloth): https://huggingface.co/unsloth/Qwen3.8-27B-GGUF
- Conversor maccelerate (repositorio): https://github.com/maccelerate-ai/maccelerate
- Runtime mlx-serve: https://github.com/ddalcu/mlx-serve
