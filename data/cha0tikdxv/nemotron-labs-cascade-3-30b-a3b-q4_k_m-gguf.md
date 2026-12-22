# Cha0tikdxv/Nemotron-Labs-Cascade-3-30B-A3B-Q4_K_M-GGUF

## Resumen

Nemotron-Labs-Cascade-3-30B-A3B-Q4_K_M-GGUF es una cuantización en formato GGUF (Q4_K_M) del modelo base nvidia/Nemotron-Labs-Cascade-3-30B-A3B, publicada por el usuario Cha0tikdxv. El modelo original es un transformer de tipo Mixture-of-Experts (MoE) de NVIDIA, con aproximadamente 31.580 millones de parámetros totales y unos 3.000 millones activos por token (nomenclatura A3B), orientado a generación de texto conversacional y tareas de razonamiento y agentes.

La relevancia de esta ficha radica en que permite ejecutar un modelo MoE de ~31,6B parámetros en GPUs de consumo mediante cuantización de 4 bits (Q4_K_M), con un archivo de 22,8 GiB. El autor documenta su proceso de conversión con llama.cpp, incluyendo comprobaciones de perplejidad frente a BF16 y experimentos de rendimiento en dos GTX 1080 Ti. Es una cuantización "plana", sin importance matrix ni mezcla dinámica por capa, lo que el propio autor reconoce como una limitación de calidad frente a cuantizaciones más elaboradas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE), familia Nemotron-H (según referencias del autor a "Nemotron-H shapes") |
| Parametros totales | 31.577.940.288 (~31,6B) |
| Parametros activos | ~3B (denominación A3B; no se detalla el número exacto) |
| Longitud de contexto | no disponible (el autor menciona pruebas con documentos de 100K tokens) |
| Tipos de cuantizacion | Q4_K_M (este repo); el autor recomienda una versión alternativa IQ4_NL + Q8_0 |
| Idiomas soportados | no disponible |
| Licencia | OpenMDW License 1.1 (etiqueta Hub: other) |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo base es un Mixture-of-Experts de NVIDIA dentro de la familia Nemotron-Labs-Cascade-3, con ~31,6B parámetros totales y ~3B activos por token. El autor de la cuantización hace referencia a las "Nemotron-H shapes", lo que sugiere una arquitectura híbrida de la familia Nemotron-H (combinación de capas SSM y de atención, según la nota sobre mantener "SSM/attention" en 8 bits en la versión futura). No se dispone de detalles sobre el número de tokens de entrenamiento, composición del dataset ni si se aplicó RLHF o DPO.

La cuantización se realizó con llama.cpp master (commit `79513e8fbb9d1d668b5d5f085789576aa077b061`) a partir de los 13 shards BF16 originales de NVIDIA, verificados por sha256. El proceso fue: conversión a BF16 GGUF y posterior `llama-quantize` con Q4_K_M y 8 hilos. Un detalle técnico relevante: 134 de los 401 tensores cayeron a q5_0/q8_0 porque sus longitudes de fila (2688 y 1856) no son múltiplos de 256, lo que explica que el archivo pese 22,8 GiB en lugar de ~18 GiB. El autor indica que una versión futura usará bloques de 32 (IQ4_NL) para esos tensores, importance matrix y SSM/atención en 8 bits.

## Capacidades

- Generación de texto conversacional (pipeline `text-generation`, etiqueta `conversational`).
- Razonamiento con modo de pensamiento: la plantilla de chat aplica y las respuestas se abren con etiquetas think.
- Razonamiento multi-paso y uso en agentes (el autor lo evaluó en un "offline-agent replay").
- Generación de código y matemáticas (evaluado por el autor en sus propios conjuntos, con resultados inferiores a Qwen4-35B-A3B).
- Procesamiento de documentos largos: el autor probó documentos de 100K tokens, aunque con problemas de truncamiento del razonamiento.
- Capacidades multilingües: no disponible.
- Tool calling / function calling: no disponible en la información proporcionada.
- Visión o audio: no disponible.

## Casos de uso

- Ejecución local en GPUs de consumo: el modelo cabe en 22,8 GiB de VRAM/almacenamiento, por lo que puede desplegarse en dos GTX 1080 Ti (11 GB cada una) con descarga de capas MoE a CPU, como demuestra el autor con 56 tok/s de decodificación.
- Asistentes conversacionales autoalojados: la plantilla de chat y el modo de pensamiento permiten integrarlo en interfaces tipo chat con razonamiento explícito antes de responder.
- Evaluación y experimentación con arquitecturas MoE: útil para investigadores que quieran estudiar el comportamiento de un MoE de ~31,6B con ~3B activos en hardware modesto.
- Prototipado de agentes offline: el autor lo probó en un replay de agente offline; sirve para validar pipelines agénticos antes de escalar a modelos mayores.
- Tareas de código y matemáticas en entornos con recursos limitados: aunque el autor reporta resultados inferiores a Qwen4-35B-A3B, sigue siendo funcional para generación de código y resolución de problemas matemáticos en local.
- Base para cuantizaciones de mayor calidad: este repo sirve como referencia de conversión y como punto de partida para versiones con imatrix o IQ4_NL, que el propio autor recomienda.
- Procesamiento de documentos largos con reservas: el autor observó que con 100K tokens y modo de pensamiento activado el modelo seguía razonando sin responder, por lo que no es adecuado para ese caso sin ajustes.

## Benchmarks y rendimiento

| Metrica | BF16 | Q4_K_M (este repo) |
|---|---|---|
| Perplejidad (wikitext-2 test, 20 chunks × 512, CPU) | 9,870 ± 0,397 | 9,965 ± 0,391 (+1%, dentro del margen de error) |
| KLD medio frente a BF16 | — | 0,150 (según el autor; la versión IQ4_NL + Q8_0 obtiene 0,058) |
| Decodificación (2× GTX 1080 Ti, llama.cpp, `-ngl 99 -ncmoe 12 -ts 64/36`) | — | 56 tok/s |
| Evaluación cualitativa del autor (offline-agent replay, sobre 11) | — | 6,42 frente a 10,14 de Qwen4-35B-A3B |

El autor advierte que la perplejidad es "un sanity check, no un benchmark" y que sus tareas no son los benchmarks agénticos de NVIDIA. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada: ~22,8 GiB para el archivo Q4_K_M completo; con descarga de capas MoE a CPU puede ejecutarse en menos VRAM.
- GPU recomendadas: el autor lo ejecutó en 2× GTX 1080 Ti (11 GB cada una) con `-ngl 99 -ncmoe 12 -ts 64/36`, obteniendo 56 tok/s. No hay datos para A100, H100 o RTX 4090.
- Cabe en GPU de consumo: sí, en configuraciones multi-GPU como 2× GTX 1080 Ti; en una sola GPU de 24 GB (p. ej. RTX 3090/4090) el archivo completo de 22,8 GiB podría no caber con overhead, por lo que requeriría descarga parcial de capas.
- Opciones de despliegue: llama.cpp (formato GGUF nativo); compatible con endpoints según la etiqueta `endpoints_compatible`. No se mencionan vLLM, Ollama ni TGI.
- Latencia y throughput: 56 tok/s de decodificación en 2× GTX 1080 Ti según el autor.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Nemotron-Labs-Cascade-3-30B-A3B (Q4_K_M, este repo) | ~31,6B totales, ~3B activos | no disponible | PPL 9,965; 56 tok/s en 2× 1080 Ti | OpenMDW 1.1 | GGUF en HF |
| Nemotron-Labs-Cascade-3-30B-A3B-GGUF (IQ4_NL + Q8_0, del mismo autor) | ~31,6B totales, ~3B activos | no disponible | KLD 0,058 frente a BF16; 17,6 GiB | OpenMDW 1.1 | GGUF en HF |
| Qwen4-35B-A3B (Unsloth UD-IQ4_NL en Strata) | ~35B totales, ~3B activos | no disponible | 10,14/11 en el replay del autor; superior en código y matemáticas | no disponible | no disponible |

La comparativa se basa únicamente en las mediciones del autor de la cuantización; no hay datos independientes.

## Limitaciones y advertencias

- Cuantización plana: sin importance matrix ni mezcla dinámica por capa; el autor recomienda usar su versión IQ4_NL + Q8_0 (17,6 GiB, KLD 0,058) por ser más pequeña y fiel al BF16.
- 134 de 401 tensores cayeron a q5_0/q8_0 por longitudes de fila no múltiplos de 256, lo que aumenta el tamaño del archivo a 22,8 GiB.
- Rendimiento inferior a Qwen4-35B-A3B en las pruebas del autor: 6,42 vs 10,14 sobre 11 en agente offline, y peor en código y matemáticas.
- Problema con contexto largo: con documentos de 100K tokens y modo de pensamiento activado, el modelo seguía razonando sin responder dentro de los límites del autor.
- Sesgos conocidos: no disponible; se remite a la model card original de NVIDIA.
- Riesgo de alucinación: no cuantificado; el autor no reporta métricas específicas.
- Idiomas soportados: no disponible.
- Licencia: OpenMDW 1.1; se debe consultar la model card original de NVIDIA para condiciones de uso comercial, sesgos, privacidad y explicabilidad.
- Es la primera cuantización GGUF del autor; el propio autor pide feedback y reconoce posibles errores en elecciones de cuantización y en la model card.
- Los benchmarks del autor no son los benchmarks agénticos oficiales de NVIDIA; los resultados pueden no generalizar.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Cha0tikdxv/Nemotron-Labs-Cascade-3-30B-A3B-Q4_K_M-GGUF
- Modelo base: https://huggingface.co/nvidia/Nemotron-Labs-Cascade-3-30B-A3B
- Versión recomendada por el autor (IQ4_NL + Q8_0): https://huggingface.co/Cha0tikdxv/Nemotron-Labs-Cascade-3-30B-A3B-GGUF
- Licencia OpenMDW 1.1: https://openmdw.ai/license/1-1/
- Recibo de conversión: https://github.com/randomchaos7800-hub/inference-research/tree/master/gtx1080ti-nvdriver/cascade3-gguf-20261218
- Ejecución de calidad: https://github.com/randomchaos7800-hub/inference-research/tree/master/gtx1080ti-nvdriver/cascade3-quality-20261218
