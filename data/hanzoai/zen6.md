# hanzoai/zen6

## Resumen

Zen 6 (27B) es un modelo de lenguaje multimodal y orientado a agentes, publicado por Hanzo AI en colaboración con Zen LM y Zoo Labs Foundation. Su rasgo diferencial es que se distribuye en pesos ternarios de 1,58 bits (valores {-d, 0, +d}) nativos del espacio de pesos, no como cuantización posterior: el ajuste se realiza directamente sobre maestros ternarios mediante QAT con Straight-Through Estimator y optimizadores híbridos Muon + AdamW. Con 27.000 millones de parámetros nominales, los artefactos GGUF ocupan entre 5,95 GB y 7,63 GB según el formato.

La arquitectura combina bloques de atención lineal Gated-DeltaNet con atención completa agrupada (GQA) en proporción 3:1, MLP SwiGLU y un proyector de visión (`mmproj`), lo que habilita el pipeline image-text-to-text. Incluye soporte explícito de tool calling multi-paso mediante etiquetas tool_call y tool_response, integración con MCP de Hanzo y capacidades de razonamiento agéntico con recuperación de errores.

Es relevante ahora porque demuestra que un modelo de 27B puede ejecutarse en hardware de consumo y en runners de CPU con huella de memoria de un solo dígito en gigabytes, manteniendo decodificación especulativa (DFlash2) y formatos propietarios optimizados para SIMD, CUDA dp4a, Metal, ROCm y Vulkan. El estado es pre-release, pendiente de certificación completa hanzo-gate.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Híbrida: Gated-DeltaNet (atención lineal) intercalada 3:1 con atención completa GQA, MLP SwiGLU y proyector de visión |
| Parametros totales | 27B nominales (metadatos del Hub indican 1.924.404.480 pesos en el pipeline GGUF) |
| Parametros activos | No es MoE; no disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Ternaria 1,58 bits: PQ2_0 (2,125 bpw), PTQ1_0 (1,750 bpw), Q2_0 (2,250 bpw); además Q8_0 para el draft DFlash2 y BF16/Q8_0 para mmproj; exportaciones MLX 4 bits y MLX 2 bits ternario |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (llama.cpp y hanzo-engine), MLX (Apple Silicon) |

## Arquitectura y entrenamiento

El backbone es híbrido: bloques de atención lineal Gated-DeltaNet (GDN) intercalados con bloques de atención completa agrupada en relación 3:1, con MLP SwiGLU. Los pesos lineales y los embeddings se almacenan en una base ortogonal por bloques de Sylvester-Walsh-Hadamard, con vectores de signo ±1 por canal embebidos en los metadatos KV del GGUF (`prism.hadamard.*`). Esta rotación elimina los valores atípicos de activación, de modo que los pesos ternarios agrupados en grupos de 128 conservan precisión densa. Tres formatos de producción: PQ2_0 (tipo GGML 142, 34 B cada 128 pesos, 2,125 bpw), PTQ1_0 (tipo GGML 143, 28 B cada 128 pesos, 1,750 bpw, empaquetado base 3 de 5 trits por byte) y Q2_0 (tipo GGML 42, 18 B cada 64 pesos, 2,250 bpw).

El post-entrenamiento se ejecuta sobre maestros BF16 de 16 bits con ejecuciones de alineación en el espacio ternario, seguidas de exportaciones Q8_0, Q4_0 y MLX 4 bits, y recuperación QAT con profesor BF16 para los formatos ternarios extremos. Los optimizadores son Muon y AdamW en configuración híbrida. No se publica el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO. Se menciona decodificación especulativa con DFlash2 (borrador de difusión por bloques, aproximadamente 2x en decodificación), MTP, `SA_SPEC` (autómata de sufijos) y `GuardedDraft`.

## Capacidades

- Generación de texto conversacional multi-turno con identidad de modelo propia sin sobrecarga de system prompt, respetando personas de desarrollador personalizadas (por ejemplo, NPC de juego en Godot o extractores JSON).
- Razonamiento y síntesis multi-paso orientados a agentes.
- Tool calling y function calling multi-paso con etiquetas tool_call y tool_response, recuperación de errores y abstención calibrada de herramientas.
- Integración con MCP de Hanzo y herramientas de sistema de archivos, ejecución, código, git, test y director de motor de juego.
- Multimodal: entrada de imagen y texto mediante el proyector de visión (mmproj en Q8_0 o BF16).
- Generación de código y uso en pipelines de CI/CD.
- Capacidades multilingües: no detalladas en la documentación.
- Decodificación especulativa con borrador DFlash2 y soporte MTP en hanzo-engine.

## Casos de uso

- Agentes de código autónomos sobre repositorios: el modelo consume llamadas a herramientas `fs`, `exec`, `git` y `test`, ejecuta bucles de corrección sobre fallos de compilación o tests y devuelve un parche; es adecuado por su manejo de tool_response y error recovery.
- CI/CD sin coste por token: sirve `zen6-nano-2b-PTQ1_0.gguf` (unos 429 MB) en runners de CPU con llama-server para tests de integración de extremo a extremo de LLM y tool calling, sin claves de API.
- Atención al cliente con imagen adjunta: recibe texto e imagen vía mmproj, mantiene conversaciones multi-turno y consulta herramientas internas (pedidos, inventario) mediante function calling.
- NPC y sistemas dialogantes en motores de juego: el modelo respeta personas de desarrollador definidas (por ejemplo, NPC de Godot) mediante las herramientas de director de motor de juego, con consumo reducido en hardware local.
- Extracción estructurada a JSON: se utiliza como extractor de información de documentos y capturas de pantalla, con formato de salida controlado por el desarrollador.
- Ejecución local en portátiles con Apple Silicon: los paquetes MLX de 2 bits ternario se cargan con mlx-lm, habilitando asistencia de código y razonamiento sin GPU dedicada.
- Despliegue en borde o embebido con presupuesto de VRAM inferior a 8 GB: los formatos PTQ1_0 (5,95 GB) y PQ2_0 (7,21 GB) del 27B caben en GPUs de gama media y en CPU con suficiente RAM.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica que los ficheros `eval_receipts/*.json` y `SHA256SUMS` se publicarán al completarse la certificación hanzo-gate, actualmente pendiente (estado pre-release).

## Requisitos de hardware

- VRAM estimada para el 27B: 7,21 GB en PQ2_0, 5,95 GB en PTQ1_0 y 7,63 GB en Q2_0, más 0,63 GB (mmproj Q8_0) o 0,93 GB (mmproj BF16) si se usa visión, y 2,06 GB adicionales para el borrador DFlash2 en Q8_0.
- Cabe en GPUs de consumo con 8-12 GB de VRAM (por ejemplo, RTX 3060 12 GB o RTX 4060 Ti 16 GB con margen para contexto y KV cache); en GPUs de 8 GB el margen es muy ajustado con el proyector de visión cargado.
- GPU de datacenter (A100, H100, L40S): compatibles mediante hanzo-engine con CUDA y dp4a; llama.cpp requiere la versión upstream b11556 o superior para Q2_0.
- Aceleradores soportados por hanzo-engine: CUDA, Metal, ROCm, Vulkan y CPU.
- Opciones de despliegue: hanzo-engine (`hanzo pull` / `hanzo engine serve`, endpoint compatible con OpenAI en `/v1/chat/completions`), llama.cpp (`llama-server`), mlx-lm en Apple Silicon.
- Latencia y throughput: no disponible. La model card afirma aproximadamente 2x en decodificación con el borrador DFlash2, sin cifras absolutas.

## Comparativa con modelos similares

No se han proporcionado datos de benchmarks ni de modelos comparables en la documentación disponible. A continuación se compara únicamente con lo que consta:

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Zen 6 (27B) | 27B nominales, ternario 1,58 bits | No disponible | Apache-2.0 | GGUF y MLX en Hugging Face | Modelo multimodal y agéntico con QAT ternario nativo |
| Alternativas comparables | No disponible | No disponible | No disponible | No disponible | Sin datos en la información suministrada |

## Limitaciones y advertencias

- Estado pre-release: la certificación hanzo-gate (12/12) está pendiente; no hay eval_receipts ni checksums publicados, por lo que el rendimiento no está verificado de forma independiente.
- No se documentan sesgos conocidos, composición del dataset ni número de tokens de entrenamiento.
- Riesgo de alucinación: no cuantificado; el soporte de abstención de herramientas está calibrado según el autor, pero sin evaluación pública.
- Longitud de contexto e idiomas soportados no disponibles: no se pueden planificar cargas de trabajo con requisitos de ventana larga o multilingüismo específico sin verificación previa.
- Los pesos ternarios de 1,58 bits pueden degradar tareas sensibles a precisión numérica; el autor indica recuperación QAT con profesor BF16, pero no publica métricas de la pérdida asociada.
- Dependencia de formatos propietarios (GGML tipos 142 y 143) para PQ2_0 y PTQ1_0: fuera de hanzo-engine, llama.cpp solo soporta Q2_0 en versiones recientes.
- Licencia Apache-2.0 permite uso comercial, pero las atribuciones upstream deben conservarse según el fichero NOTICE.
- Los metadatos del Hub registran 1.924.404.480 pesos frente a los 27B nominales de la model card; la discrepancia no se explica en la documentación y conviene verificarla antes de dimensionar infraestructura.

## Enlaces

- Hugging Face: https://huggingface.co/hanzoai/zen6
- Hanzo AI: https://hanzo.ai
- Zen LM: https://zenlm.org
- Zoo Labs Foundation: https://zoo.ngo
- Repositorio hanzo-engine: https://github.com/hanzoai/engine
