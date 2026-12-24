# boobcactus/rust-qwen4-35b-a3b-sft

## Resumen

`rust-qwen4-35b-a3b-sft` es un ajuste fino completo (full fine-tune) del modelo base Qwen/Qwen4-35B-A3B, publicado por el usuario boobcactus en Hugging Face. El ajuste se ha realizado sobre datos de instrucciones de Rust, entrenando la totalidad de la torre de texto (35B parámetros) mientras se mantiene congelada la tabla de n-gramas de 20B parámetros del modelo base. El resultado se distribuye en safetensors con el formato nativo de Qwen4 (`Qwen4MoeForConditionalGeneration`), incluyendo la torre de visión y la cabeza MTP del modelo base sin modificar.

El modelo no cuenta con evaluación publicada ni descargas o likes en el momento de la consulta (0 descargas, 0 likes), lo que indica que es una publicación reciente (creada el 23 de diciembre de 2026) y de uso experimental. El repositorio ocupa 113,7 GB y los metadatos del Hub reportan 56.823.261.843 parámetros totales, lo que sugiere que la arquitectura MoE del base tiene un número de parámetros superior al que sugiere el nombre «35B-A3B», probablemente por la tabla de n-gramas congelada y otros componentes añadidos.

La relevancia de este modelo radica en su especialización en generación de código Rust mediante un ajuste fino completo, un enfoque poco común dados los costes de entrenamiento (8 GPU B200, 456 pasos de optimizador). No obstante, la ausencia de benchmarks, licencia declarada e idiomas soportados limita seriamente su evaluabilidad para producción.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (qwen4_moe) con torre de visión y cabeza MTP |
| Parametros totales | 56.823.261.843 (según metadatos del Hub) |
| Parametros activos | No disponible (el nombre indica A3B, ~3B activos, no confirmado) |
| Longitud de contexto | No disponible (filas de entrenamiento de hasta 16.384 tokens) |
| Tipos de cuantizacion | No disponible (se mencionan builds GGUF y EXL3 compartidos) |
| Idiomas soportados | No disponibles |
| Licencia | No disponible |
| Formato de pesos | safetensors (formato `Qwen4MoeForConditionalGeneration`) |

## Arquitectura y entrenamiento

El modelo es un ajuste fino completo del texto de Qwen4-35B-A3B, un transformer MoE multimodal (`image-text-to-text`) con torre de visión y cabeza de predicción multi-token (MTP). El entrenamiento se realizó con el trainer Halo 1.3.1, con paralelismo de expertos sobre 8 nodos, una época sobre 8 GPU B200, learning rate de 5e-6 con schedule coseno y 32 pasos de warm-up, 32 filas empaquetadas por paso, filas de hasta 16.384 tokens y 456 pasos de optimizador en total. La pérdida pasó de 0,512 en el primer paso a 0,2927 en el último, con `mean_token_accuracy` de 0,8658 inicial.

Los datos de entrenamiento son una muestra aleatoria sembrada del 40 % de las filas de `boobcactus/rust-sft-metaset` (repositorio privado): 193.493 de 483.733 filas, por lo que el ajuste no utiliza el conjunto completo. La plantilla de chat empleada es «Qwen Sharp for Qwen4 v1.0.1» (`chat_template.jinja`), que añade un system prompt de concisión cuando no hay turno de sistema y abre cada respuesta con etiquetas think vacías. La torre de visión no se ha entrenado y permanece idéntica a la del modelo base.

## Capacidades

- Generación de texto y código, especializada en Rust mediante ajuste fino de instrucciones.
- Razonamiento en modo *thinking*: la plantilla de chat abre cada respuesta con etiquetas think vacías, aunque el modelo no ha sido evaluado en esta modalidad.
- Capacidad multimodal heredada del base (torre de visión congelada), si bien el ajuste es solo de texto.
- Soporte de conversación multi-turno mediante la plantilla de chat incluida.
- Compatibilidad con endpoints y con las librerías `transformers` (≥ 5.26) y `vLLM` (≥ 0.32).
- Capacidades de tool calling, agentes y multi-step reasoning: no confirmadas en la información disponible.

## Casos de uso

- **Generación de código Rust en pipelines de CI/CD**: el ajuste sobre instrucciones de Rust permite integrar el modelo como asistente de revisión o generación de parches, siempre que se valide mediante tests automáticos antes de fusionar cambios.
- **Autocompletado y refactorización en IDE**: el modelo puede servirse con vLLM para completar fragmentos de Rust y proponer refactorizaciones, aprovechando la ventana de hasta 16.384 tokens usada en entrenamiento.
- **Atención al desarrollador en documentación técnica de Rust**: con la plantilla de chat incluida, sirve para responder preguntas sobre APIs, crates y errores del compilador en conversaciones multi-turno.
- **Generación de tests unitarios y de integración**: el ajuste sobre datos de instrucciones permite generar casos de prueba para funciones Rust concretas, reduciendo el trabajo manual en proyectos con alta cobertura exigida.
- **Migración de código entre versiones de Rust**: el modelo puede reescribir fragmentos que usan APIs obsoletas hacia las versiones actuales del lenguaje, siempre con verificación posterior por `cargo check`.
- **Asistente de revisión de código en pull requests**: desplegado con vLLM, puede generar comentarios sobre estilo, seguridad y uso de traits en diffs de Rust, integrándose en flujos de revisión automatizada.
- **Explicación de errores del compilador**: el modelo puede traducir mensajes de error de `rustc` y del borrow checker a explicaciones y correcciones sugeridas, útil en herramientas de soporte a desarrolladores.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card indica explícitamente: «No evaluation of this model has been run».

## Requisitos de hardware

- **VRAM estimada**: para un modelo de ~57B parámetros en safetensors, la inferencia en precisión completa requiere aproximadamente 114 GB de VRAM (2 bytes por parámetro) más overhead de activaciones y KV cache. En cuantización de 8 bits, alrededor de 57 GB; en 4 bits, alrededor de 29 GB. Estas cifras son estimaciones basadas en el tamaño del repositorio (113,7 GB) y no están confirmadas por el autor.
- **GPU recomendadas**: el entrenamiento se realizó en 8 GPU B200. Para inferencia, se recomiendan A100 80GB, H100 80GB o B200 en configuraciones multi-GPU; una sola GPU de 80 GB podría alojar el modelo en cuantización de 8 bits, pero no en precisión completa.
- **GPU de consumo**: no cabe en GPU de consumo como la RTX 4090 (24 GB) en precisión completa ni en 8 bits; en cuantización de 4 bits (≈29 GB) seguiría sin caber en una RTX 4090, aunque podría ejecutarse con descarga de capas a RAM o en configuraciones multi-GPU.
- **Opciones de despliegue**: `transformers` 5.26 o superior, `vLLM` 0.32 o superior, y builds GGUF y EXL3 mencionados en la model card. No se confirma soporte de llama.cpp u Ollama en la información disponible.
- **Latencia y throughput**: no disponibles; no se han publicado mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| rust-qwen4-35b-a3b-sft | 56,8B (metadatos) | No disponible | Sin evaluar | No disponible | Hugging Face, 0 descargas |
| Qwen/Qwen4-35B-A3B (base) | No disponible (A3B ~3B activos) | No disponible | No disponible | No disponible | Hugging Face |
| Alternativas especializadas en Rust | No disponibles en la información | No disponible | No disponible | No disponible | No disponible |

La única referencia directa es el modelo base Qwen/Qwen4-35B-A3B, del que este ajuste hereda arquitectura, torre de visión y tabla de n-gramas. No se dispone de datos de benchmarks ni de modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- **Sin evaluación**: la model card declara explícitamente que no se ha ejecutado ninguna evaluación del modelo, por lo que su calidad en generación de código Rust es desconocida.
- **Licencia no declarada**: al no figurar licencia en el Hub, no se puede asumir uso comercial ni redistribución; es necesario contactar con el autor o consultar la licencia del modelo base.
- **Dataset parcial**: el entrenamiento usó solo el 40 % de las filas del conjunto de instrucciones (193.493 de 483.733), por lo que el modelo no ha visto el corpus completo.
- **Idiomas no especificados**: no se declaran idiomas soportados; la especialización en Rust sugiere buen rendimiento en inglés técnico, pero no hay garantía para otros idiomas.
- **Riesgo de alucinación**: como cualquier modelo de lenguaje sin evaluación, puede generar APIs o crates de Rust inexistentes; se recomienda validación con `cargo check` y tests.
- **Sesgos**: no hay información sobre sesgos del ajuste; hereda los del modelo base, que tampoco están documentados en la información disponible.
- **Etiquetas think**: la plantilla de chat abre cada respuesta con etiquetas think vacías, lo que puede afectar a integraciones que no esperen esos tokens; es necesario servir el modelo con el `chat_template.jinja` incluido.
- **Torre de visión congelada**: aunque el modelo es multimodal por herencia, no se ha entrenado en tareas de visión, por lo que su rendimiento visual no está verificado.
- **Publicación muy reciente**: 0 descargas y 0 likes indican que no ha sido validado por la comunidad; conviene tratarlo como experimental.

## Enlaces

- [Hugging Face: boobcactus/rust-qwen4-35b-a3b-sft](https://huggingface.co/boobcactus/rust-qwen4-35b-a3b-sft)
- [Modelo base: Qwen/Qwen4-35B-A3B](https://huggingface.co/Qwen/Qwen4-35B-A3B)
- [Dataset de entrenamiento (privado): boobcactus/rust-sft-metaset](https://huggingface.co/datasets/boobcactus/rust-sft-metaset)
