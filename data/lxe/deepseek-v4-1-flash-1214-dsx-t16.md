# lxe/DeepSeek-V4.1-Flash-1214-dsx-t16

## Resumen

DeepSeek-V4.1-Flash-1214-dsx-t16 es una cuantización comunitaria del modelo DeepSeek-V4.1-Flash-1214, un transformer de arquitectura MoE (Mixture of Experts) con 552B parámetros totales y una tabla Engram de 196B, publicada por el usuario lxe bajo licencia MIT. El modelo original pertenece a DeepSeek y esta versión cuantizada reduce el peso total a 252 GB en un único archivo GGUF, pensado para ejecutarse en dos GPU de 24 GB (RTX 3090, 4090 o 5090) junto con 128 GB de RAM del sistema.

El formato de cuantización es T16, un esquema trellis propio de dsx (motor en Rust + CUDA) basado en el bitshift trellis de exllamav3 con un codebook optimizado para CPU de escritorio. Los expertos enrutados se almacenan a ~1,9 bits por peso (1,5/1,5/2 bits en capas 0-19 y 2/2/2,5 en capas 20-39), mientras que la tabla Engram se ofrece en dos variantes: IQ4_NL (111 GB, rama `main`) o Q6_K (161 GB, rama `q6k-engram`).

La relevancia de esta ficha radica en que demuestra que un modelo MoE de más de 500B parámetros puede ejecutarse en hardware de consumo con una pérdida de calidad medida y acotada (KL 0,1714 frente al profesor FP8 en el conjunto Lucebox), lo que abre la puerta a inferencia local de modelos de frontera en estaciones de trabajo con dos GPU.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer MoE con tabla Engram (552B MoE + 196B Engram) |
| Parámetros totales | 552B (MoE) + 196B (Engram) |
| Parámetros activos | no disponible |
| Longitud de contexto | 131.072 tokens (configuración de referencia `--ctx 131072`) |
| Tipos de cuantización | T16 trellis para expertos (~1,9 bpw); Engram en IQ4_NL (rama `main`) o Q6_K (rama `q6k-engram`) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (contenedor T16 compatible con dsx) |

## Arquitectura y entrenamiento

El modelo base es un transformer MoE de DeepSeek con 552B parámetros y una tabla Engram de 196B, del que no se dispone en la información proporcionada de detalles sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO. La cuantización T16 emplea tiles columna-mayor de 16×16, rotaciones Hadamard de 128 elementos y un codebook de 16 bits (multiplicación `0x3A2F` más suma de 2 bytes, tipos 1010-1012 del contenedor GGUF).

El proceso de cuantización introduce varias innovaciones técnicas destacables: contracción Hessiana adaptativa por conteo con Empirical-Bayes (los expertos raros se contraen hacia una Hessiana media compartida `H1_shared` con `α_gu = 256` y `α_dn = 32`), barrido en U de `sigma_reg` fuera de dominio (de 2,0 a `sigma_gu = 0,25` y `sigma_dn = 0,30`, reduciendo el error OOD L5 un 21% en bruto), barrido de ganancias sobre el split de desarrollo `eval2` (gate/up = 1,00, down:2 = 1,02, down:2,5 = 1,01) y tablas Engram nativas cuantizadas directamente desde los shards FP8 oficiales de DeepSeek-V4.1-Flash-1214. La calibración se realizó con `calib4` sobre 715K tokens, y los 15.360 expertos cuantizados pasaron una verificación obligatoria de rel-RMSE finito tras descompresión.

## Capacidades

- Generación de texto autoregresiva con ventana de contexto de 131.072 tokens.
- Razonamiento y código: el split `eval2` está compuesto por SWE-agent, GitHub y OpenHermes, lo que indica capacidad para tareas de agente de software y chat.
- Soporte de tool calling y function calling: no disponible de forma explícita en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: inferido por la presencia de SWE-agent en el conjunto de evaluación, aunque no se documenta de forma explícita.
- Capacidades multilingües: no disponible.
- Modo de pensamiento (thinking mode): no disponible.
- Capacidades de visión o audio: no disponible.

## Casos de uso

- Inferencia local de un modelo de frontera en estación de trabajo: con dos RTX 3090 de 24 GB y 128 GB de RAM se obtienen 30,1-31,9 tok/s sostenidos con contexto de 131.072 tokens, lo que permite ejecutar un MoE de 552B en hardware de consumo sin depender de la nube.
- Agentes de software autónomos (SWE-agent): el modelo se evaluó en el split `eval2` con datos de SWE-agent y GitHub, y su contexto de 131K tokens permite mantener el estado de un repositorio y múltiples pasos de edición en una sola ventana.
- Asistentes de programación con contexto largo: la ventana de 131.072 tokens admite incluir archivos completos, historial de conversación y documentación técnica en el prompt, con una calidad medida de top-1 92,23% frente al profesor FP8 en `eval2`.
- Chat multi-turno y atención al cliente: la rama `main` con Engram IQ4_NL ofrece KL 0,1714 y perplejidad 9,73 en Lucebox, suficiente para conversaciones multi-turno con contexto extenso en un despliegue on-premise.
- Investigación en cuantización de MoE: el paquete incluye las recetas de calibración (Hessian shrinkage, barrido de `sigma_reg`, ganancias) y las métricas frente al profesor FP8, lo que lo convierte en una referencia reproducible para estudiar el impacto de la cuantización trellis en expertos enrutados.
- Despliegue aislado en entornos con requisitos de privacidad: al ejecutarse íntegramente en hardware local con licencia MIT, es adecuado para organizaciones que no pueden enviar datos a APIs externas.
- Evaluación comparativa de motores de inferencia: el contenedor GGUF T16 es idéntico al de versiones anteriores (1017 T16), por lo que sirve para medir el rendimiento de kernels dsx y comparar con alternativas como llama.cpp (por ejemplo, Project Maya Maya-S).

## Benchmarks y rendimiento

Evaluación frente al profesor FP8 de DeepSeek-V4.1-Flash-1214 (log-probs top-256, ruta de prefill sin deferral).

Conjunto Lucebox (8 × 1.024 tokens, held-out; perplejidad FP8 de referencia 8,760):

| Modelo | Tamaño sin Engram | KL ↓ | Top-1 ↑ | Perplejidad ↓ |
|---|---:|---:|---:|---:|
| 1214 T16 (IQ4_NL Engram, `main`) | 141 GB | 0,1714 | 81,83% | 9,7308 |
| 1214 T16 (Q6_K Engram, `q6k-engram`) | 141 GB | 0,1704 | 81,74% | 9,6840 |
| 1017 T16 v1 (IQ4_NL Engram, vs 1017 FP8) | 141 GB | 0,196 | 80,9% | 9,54 |
| 1017 T16 v1 (Q6_K Engram, vs 1017 FP8) | 141 GB | 0,194 | 81,4% | 9,60 |
| 1017 Project Maya Maya-S, llama.cpp | 178 GB | 0,195 | 82,0% | 9,49 |

Split de desarrollo disjunto `eval2` (SWE-agent / GitHub / OpenHermes, 8.184 tokens; perplejidad FP8 de referencia 2,641):

| Modelo | KL ↓ | Top-1 ↑ | Perplejidad ↓ |
|---|---:|---:|---:|
| 1214 T16 (IQ4_NL Engram, `main`) | 0,1142 | 92,23% | 2,7455 |
| 1214 T16 (Q6_K Engram, `q6k-engram`) | 0,1105 | 92,42% | 2,7347 |

Rendimiento medido en 2× RTX 3090 (24 GB cada una) + 128 GB RAM, con `--ctx 131072 --arena-gb 102` y sin `--defer-rank`: 30,1-31,9 tok/s sostenidos en decodificación exacta T16, con una tasa de acierto de expertos en GPU del 82,9%.

## Requisitos de hardware

- VRAM: 2× 24 GB (RTX 3090, 4090 o 5090); el paquete `main` ocupa 252 GB en disco (141 GB de modelo + 111 GB de tabla Engram IQ4_NL), y la rama `q6k-engram` ocupa 302 GB en cuatro shards.
- RAM del sistema: 128 GB.
- CPU: AVX2 obligatorio; AVX-VNNI o AVX-512 VNNI para el kernel rápido de CPU.
- Almacenamiento: ~255 GB en NVMe.
- GPU de consumo: sí, en configuración de dos GPU de 24 GB; no cabe en una sola GPU de consumo.
- Opciones de despliegue: motor dsx (Rust + CUDA), compatible con el contenedor GGUF T16; no se documenta soporte en vLLM, llama.cpp, Ollama ni TGI para este paquete concreto.
- Latencia y throughput: 30,1-31,9 tok/s sostenidos en 2× RTX 3090 con contexto de 131.072 tokens y 82,9% de acierto de expertos en GPU.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Calidad (KL vs profesor) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DeepSeek-V4.1-Flash-1214-dsx-t16 (este) | 552B MoE + 196B Engram | 131.072 | 0,1714 (Lucebox) / 0,1142 (`eval2`) | MIT | Hugging Face, ramas `main` y `q6k-engram` |
| DeepSeek-V4.1-Flash-1214 (FP8 original) | 552B MoE + 196B Engram | no disponible | referencia (perplejidad 8,760 en Lucebox) | no disponible | Hugging Face (`deepseek-ai/DeepSeek-V4.1-Flash-1214`) |
| 1017 T16 v1 (IQ4_NL Engram) | no disponible | no disponible | 0,196 (vs 1017 FP8) | no disponible | paquete anterior de dsx |
| 1017 Project Maya Maya-S (llama.cpp) | no disponible | no disponible | 0,195 (vs 1017 FP8) | no disponible | llama.cpp |

## Limitaciones y advertencias

- Sesgos conocidos: no disponible en la información proporcionada.
- Riesgo de alucinación: no se han publicado evaluaciones específicas de alucinación; la cuantización introduce una degradación medible (KL 0,1714 y perplejidad 9,73 frente a 8,76 del profesor FP8 en Lucebox), por lo que la fidelidad al modelo original no es exacta.
- Limitaciones de contexto o idioma: la ventana de 131.072 tokens está verificada en la configuración de referencia, pero no se documentan idiomas soportados.
- Restricciones de licencia: licencia MIT en este paquete cuantizado; no se especifica la licencia del modelo base DeepSeek-V4.1-Flash-1214 en la información disponible, por lo que conviene verificarla antes de uso comercial.
- Caveats para producción: requiere el motor dsx (Rust + CUDA) y no se documenta compatibilidad con vLLM, llama.cpp, Ollama o TGI para este contenedor T16; el rendimiento medido (30,1-31,9 tok/s) corresponde a 2× RTX 3090 con 128 GB de RAM y AVX2, y puede variar en otras configuraciones; el repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica que es una publicación reciente sin validación comunitaria extensa.
- El paquete `main` usa IQ4_NL para Engram (111 GB) y la rama `q6k-engram` usa Q6_K (161 GB); la segunda ofrece mejor calidad (KL 0,1704 frente a 0,1714) a cambio de 50 GB adicionales de disco.

## Enlaces

- Hugging Face: https://huggingface.co/lxe/DeepSeek-V4.1-Flash-1214-dsx-t16
- Rama `q6k-engram`: https://huggingface.co/lxe/DeepSeek-V4.1-Flash-1214-dsx-t16/tree/q6k-engram
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- Motor dsx: https://github.com/lxe/dsx
- Estado de mediciones NVIDIA: https://github.com/lxe/dsx/blob/main/docs/current-state.md
- Historial de releases: https://github.com/lxe/dsx/blob/main/docs/model-history.md
- Paper de referencia (arxiv:2406.11235): https://arxiv.org/abs/2406.11235
