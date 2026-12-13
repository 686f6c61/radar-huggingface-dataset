# jakeroxs/Qwen4-35B-A3B-Heavy-Deckard-IQ4_NL-BF16-GGUF

## Resumen

Este repositorio contiene conversiones a formato GGUF del modelo Qwen4-35B-A3B-Heavy-Deckard-UNCENSORED-Turbo-Brilliance-2.0-200x, un fine-tune multimodal de la familia Qwen4 con arquitectura Mixture of Experts (MoE). El autor, jakeroxs, publica tres variantes: una en BF16 con cabeza MTP (multi-token prediction) embebida, una cuantizada IQ4_NL con MTP embebido y una cuantizada IQ4_NL solo con el tronco principal. No se ha realizado ningún fine-tune adicional sobre el modelo base; el trabajo es exclusivamente de conversión y cuantización.

El modelo resuelve el problema de desplegar un modelo MoE multimodal de gran tamano (55.518.065.792 parámetros totales según safetensors) en hardware de consumo, en concreto una RTX 5090, manteniendo contextos muy largos. La variante IQ4_NL permite cargar el modelo completo en una GPU consumer con cuantización de 4 bits y decodificación especulativa nativa mediante la cabeza MTP incluida en el mismo fichero GGUF.

La relevancia actual radica en la combinación de tres factores: soporte multimodal (image-text-to-text), ventanas de contexto de hasta 311.296 tokens por slot, y la posibilidad de decodificación especulativa sin un modelo drafter externo. El autor documenta benchmarks de inferencia en RTX 5090 con velocidades de prefill superiores a 9.000 tok/s a 295 Ki de contexto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (Mixture of Experts) con cabeza MTP embebida y proyector vision |
| Parametros totales | 55.518.065.792 |
| Parametros activos | 35B nominales (A3B, no confirmado en la informacion disponible) |
| Longitud de contexto | 311.296 tokens por slot (perfil texto); 262.144 tokens por slot (perfil multimodal); 622.592 agregados con 2 slots |
| Tipos de cuantizacion | BF16, IQ4_NL, Q8_0 (proyector vision) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (llama.cpp); safetensors en el modelo base |

## Arquitectura y entrenamiento

El modelo es un transformer con arquitectura MoE. El nombre "A3B" sugiere 3B de parámetros activos, aunque la información disponible no desglosa el número exacto de expertos ni la proporción de activación. El modelo base incorpora una cabeza nativa de next-token prediction (MTP) que permite decodificación especulativa sin drafter externo: las variantes `-MTP` incluyen 30 tensores adicionales `blk.40` para este fin. La variante trunk-only conserva 882 tensores compartidos con la variante MTP, verificados como idénticos mediante SHA-256.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO. El autor remite a la model card original de DavidAU para los detalles del fine-tune. La conversión a GGUF se realizó con llama.cpp (build 13209, commit a48159cd9) sin recuantización del tronco principal. El proyector de visión Q8_0 no está incluido en este repositorio y debe descargarse por separado.

## Capacidades

- Generación de texto conversacional multi-turno con contexto muy largo.
- Procesamiento multimodal image-text-to-text mediante proyector de visión externo (Q8_0).
- Decodificación especulativa nativa mediante cabeza MTP embebida (variantes `-MTP`), sin drafter externo.
- Razonamiento de múltiples pasos y cargas de trabajo agénticas concurrentes (2 slots paralelos).
- Recuperación de información en contextos largos: el autor reporta 897/900 comprobaciones de retrieval superadas en pruebas multi-needle sintéticas.
- Reutilización de caché KV para prompts repetidos o seguimientos (4 y 21 tokens nuevos procesados en pruebas de caché).
- Capacidades multilingües: no disponible.
- Tool calling / function calling: no disponible en la información proporcionada.

## Casos de uso

- Análisis de documentación extensa: con 311.296 tokens por slot, el modelo puede ingerir manuales técnicos, contratos o bases de código completas en una sola pasada y responder preguntas sobre ellos sin chunking.
- Agentes autónomos concurrentes: los 2 slots paralelos con 622.592 tokens agregados permiten ejecutar dos sesiones agénticas simultáneas en una sola GPU, cada una con su propio contexto largo.
- Procesamiento de imágenes con contexto textual largo: el perfil multimodal (262.144 tokens por slot con proyector CUDA) sirve para tareas de image-text-to-text que requieran razonar sobre capturas, diagramas o documentos escaneados junto a texto extenso.
- Servidor de inferencia local de bajo coste: la cuantización IQ4_NL (31,7 GB) cabe en una RTX 5090 y ofrece prefill de 9.000-10.000 tok/s, adecuado para prototipado y despliegue en estación de trabajo.
- Recuperación aumentada sobre corpus grandes: las pruebas de retrieval multi-needle (897/900) indican que el modelo localiza información distribuida en contextos de casi 300 Ki, útil para RAG con ventanas muy amplias.
- Generación de texto de alta velocidad en contexto corto: el autor reporta aproximadamente 238 tok/s en generación corta, apropiado para chatbots interactivos y generación de borradores.
- Evaluación de fine-tunes sin censura: al ser una conversión de un modelo "uncensored", sirve para investigación sobre comportamiento de modelos sin alineamiento restrictivo, siempre con las cautelas legales correspondientes.

## Benchmarks y rendimiento

Resultados de inferencia no especulativa del autor en RTX 5090, CUDA, flash attention, B2048/UB1024, KV Q8_0, 2 slots × 304 Ki, sin proyector ni especulación, temperatura 0:

| Objetivo de prompt | PP (tok/s) | TG (tok/s) | Retrieval |
|---|---:|---:|---:|
| 192 Ki | 10.173 | 184,0 | 75/75 |
| 240 Ki | 9.620 | 173,0 | 75/75 |
| 280 Ki | 9.248 | 166,1 | 72/75 |
| 295 Ki | 9.113 | 163,7 | 75/75 |

Generación en contexto corto: aproximadamente 238 tok/s.

Validación de contexto expandido (multi-needle sintético, workload v2):

| Métrica | Resultado |
|---|---:|
| Peticiones completadas | 37/37 |
| Comprobaciones de retrieval | 897/900 |
| Retrieval secuencial 295 Ki | 75/75 |
| Retrieval emparejado 295 Ki | 150/150 |
| OOM de CUDA | 0 |
| Reinicios de servidor | 0 |

El único fallo parcial se produjo en una repetición secuencial a 280 Ki (22/25). El control de 256 Ki por slot obtuvo 600/600. En pruebas de estrés paralelas, tres pares de peticiones cerca de capacidad se completaron en 81-83 segundos cada uno.

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada: IQ4_NL ocupa 31,7 GB (29,6 GiB) en disco; BF16 ocupa 112,8 GB (105,1 GiB). El proyector de visión Q8_0 se descarga aparte.
- GPU recomendadas: RTX 5090 (32 GB) es la plataforma validada por el autor para IQ4_NL. BF16 requiere múltiples GPU o una GPU de 80 GB o más (A100/H100), no validado en la información disponible.
- Cabe en GPU consumer: sí, la variante IQ4_NL en RTX 5090 con 2 slots × 311.296 tokens de contexto en perfil texto.
- Opciones de despliegue: llama.cpp (build 13209, commit a48159cd9). No se mencionan vLLM, TGI ni Ollama en la información disponible.
- Latencia y throughput: prefill de 9.113-10.173 tok/s y generación de 163,7-184,0 tok/s a contextos de 192-295 Ki; aproximadamente 238 tok/s en contexto corto. Los expertos MoE permanecen residentes en GPU en ambos perfiles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Qwen4-35B-A3B-Heavy-Deckard IQ4_NL (este) | 55.518.065.792 totales | 311.296 por slot | apache-2.0 | GGUF en HF |
| Qwen4-35B-A3B-Heavy-Deckard BF16 | 55.518.065.792 totales | no disponible | apache-2.0 | GGUF en HF |
| Modelo base DavidAU (safetensors) | 55.518.065.792 totales | no disponible | apache-2.0 | safetensors en HF |
| Otras cuantizaciones de mradermacher | no disponible | no disponible | apache-2.0 | GGUF en HF |

No se dispone de datos de benchmarks comparativos con modelos de otras familias en la información proporcionada.

## Limitaciones y advertencias

- El modelo base es un fine-tune "uncensored": puede generar contenido sin los filtros habituales de alineamiento, con implicaciones legales y de seguridad en producción.
- No se han publicado evaluaciones de sesgo en la información disponible; se desconoce el comportamiento en dominios sensibles.
- Riesgo de alucinación no cuantificado: no hay benchmarks de veracidad ni de calibración.
- Idiomas soportados no documentados; no se garantiza calidad fuera del inglés.
- El proyector de visión Q8_0 no está incluido: sin él, las capacidades multimodales no funcionan.
- La licencia apache-2.0 del repositorio puede no reflejar las restricciones del modelo base o de sus datos de entrenamiento; conviene verificar la licencia upstream antes de uso comercial.
- Los benchmarks del autor son de inferencia (velocidad y retrieval), no de calidad de tarea; no hay datos de MMLU, HumanEval ni GSM8K.
- El rendimiento documentado se limita a una RTX 5090 con llama.cpp build 13209; otros backends o GPUs pueden comportarse de forma distinta.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta: no hay validación independiente por parte de la comunidad.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/jakeroxs/Qwen4-35B-A3B-Heavy-Deckard-IQ4_NL-BF16-GGUF
- Modelo base: https://huggingface.co/DavidAU/Qwen4-35B-A3B-Heavy-Deckard-UNCENSORED-Turbo-Brilliance-2.0-200x
- Cuantizaciones adicionales y proyector: https://huggingface.co/mradermacher/Qwen4-35B-A3B-Heavy-Deckard-UNCENSORED-Turbo-Brilliance-2.0-200x-GGUF
