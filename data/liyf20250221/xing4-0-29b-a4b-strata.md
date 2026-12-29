# liyf20250221/Xing4.0-29B-A4B-Strata

## Resumen

Xing4.0-29B-A4B-Strata es una cuantización de tipo GGUF del modelo Xing4.0-29B-A4B, desarrollado por XingChen-AGI y republicado por el usuario liyf20250221 en Hugging Face. Para ser preciso, el repositorio contiene los pesos cuantizados en formato IQ4_XS generados a partir de los safetensors BF16 originales, e incluye el tokenizer, la plantilla de chat y el verificador SHA-256.

El modelo base es un transformer de arquitectura MoE (mixture of experts) con 29.000 millones de parámetros totales y 4.000 millones activos por token, atención MLA, 64 expertos enrutables (activando 4 más 1 compartido por token) y una ventana de contexto nativa de 262.144 tokens. El empaquetado IQ4_XS lo reduce de unos 57 GiB en BF16 a 15,56 GiB, lo que permite ejecutarlo en GPUs de consumo como RTX 3090 o RTX 4090 con 24 GiB de VRAM.

Su relevancia actual radica en que combina un contexto de 256K con un modelo MoE de activación ligera, una combinación poco habitual en pesos de 4 bits. Además, incluye mediciones reproducibles de speed y latencia en el motor Strata, aunque la arquitectura `xing4_0` todavía no es compatible con llama.cpp, lo que limita su ecosistema de despliegue.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE con atención MLA, 64 expertos enrutables (4 activos + 1 compartido por token); arquitectura `xing4_0` |
| Parametros totales | 29B |
| Parametros activos | 4B |
| Longitud de contexto | 262.144 tokens (nativo, 256K) |
| Tipos de cuantizacion | IQ4_XS (file type 30), 4-bit no lineal con codebook y escala de 6 bits, 136 bytes / 256 valores |
| Idiomas soportados | inglés y chino (`en`, `zh`) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (`xing4_0-29b-iq4_xs.gguf`, 15,56 GiB, 977 tensores, 450 IQ4_XS); tokenizer SentencePiece (vocab.json, scores.json, token_type.json, tokenizer.json) |

## Arquitectura y entrenamiento

El modelo base es un transformer MoE con atención Multi-head Latent Attention (MLA), lo que reduce el coste de KV cache en contextos largos. Cada capa enruta cada token a 4 de 64 expertos más 1 experto compartido, de modo que solo se activan 4B parámetros de los 29B totales. El contexto nativo es de 256K tokens.

La cuantización ha sido generada directamente desde los safetensors BF16 originales, no por requantización de Q6_K o FP16. El cuantizador se ha verificado byte a byte frente a una implementación C de referencia de ggml, y se han comprobado nombres y formas de tensores, tokenizer y SHA-256 del GGUF (`d1f76f1a6f05f4e124b924bb328201c7131717726408b6421a8cc00a05927956`). No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO.

## Capacidades

- Generación de texto en inglés y chino.
- Modo de razonamiento interno con "etiquetas think" (el autor ha probado con `enable_thinking=true` y `enable_thinking=false`).
- Razonamiento multi-paso y contexto largo (hasta 262.144 tokens).
- Compatibilidad con plantilla de chat (`chat_template.jinja`), lo que facilita la integración en frameworks de inferencia.
- Ejecución en GPUs de consumo con cuantización de 4 bits.
- Inferencia con especulación MTP soportada por el motor, aunque sin ganancia de rendimiento medible.

No hay información disponible sobre soporte de tool calling, function calling, visión o audio.

## Casos de uso

- Análisis de documentos extensos: con 262.144 tokens de ventana, se pueden procesar informes largos, expedientes o bases de código completas en una sola pasada sin chunking, lo que es útil en tareas de resumen extenso y Q&A sobre documentos.
- Atención al cliente multilingüe en inglés y chino: el modelo cubre conversaciones multi-turno con contexto de trabajo de 32K tokens en 24 GiB de VRAM, suficiente para mantener el histórico de una sesión larga.
- Asistencia de desarrollo local: los pesos de 15,56 GiB caben en una RTX 4090 con 24 GiB y permiten generación de texto y razonamiento sobre código localmente, sin depender de la nube.
- Despliegue en servidores con una Tesla T4 de 15 GiB para prototipado: el autor ha medido 46-47 tok/s en decodificación y prefill de 4.2K a 21,4 tok/s con KV en q8_0, lo que permite validar aplicaciones antes de escalar a hardware mayor.
- Investigación sobre modelos MoE de activación 4B: el desglose de 64 expertos (4 + 1 compartido) y la arquitectura MLA ofrecen un banco de pruebas para estudiar enrutamiento de expertos, cuantización de 4 bits y comportamiento en contextos de 256K.
- Evaluación de cuantización IQ4_XS: el repositorio incluye firmware SHA-256, verificación byte a byte y benchmark comparativo con Q4_K, lo que permite reproducir estudios de degradación por cuantización en tareas realistas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

El autor sí publica mediciones de inferencia (motivo de speed y TTFT) con el motor Strata, reproducidas aquí como referencia:

| Hardware | Contexto | Decode (tok/s) | Prefill | VRAM usada |
|---|---|---|---|---|
| RTX 3090 24 GiB, KV f16, 64 slots | 32.768 | 52–64 | 4K: 406 tok/s (TTFT 10,1 s) | ~19,7 GB |
| RTX 3090 24 GiB, KV f16, 34 slots | 262.144 | 34–36 | 16K: 285 tok/s; 32K: 229 tok/s | ~22,7 GB |
| RTX 4090 24 GiB, KV f16, 64 slots, CUDA Graph, chunk 4096 | 32.768 | 128–129 | 2,1K: 583 tok/s; 4,5K: 807 tok/s | ~17,1–17,7 GB |
| Tesla T4 15 GiB, KV q8_0, 51 slots | 32.768 | 46,1–47,7 | 4,2K: 21,4 tok/s; 17,2K: 9,2 tok/s | no disponible |

Notas del autor: en RTX 4090, el CUDA Graph es la mayor mejora individual (sin él, ~60–62 tok/s); el chunk 4096 acelera el prefill (807 frente a 187 tok/s), pero no afecta al decode; la decodificación especulativa MTP no recomienda su uso (26–30 tok/s en RTX 3090, +2 tok/s en RTX 4090).

## Requisitos de hardware

- VRAM: ~17–20 GB con contexto 32K y KV f16; ~22,7 GB para contexto 256K en 24 GiB; la T4 de 15 GiB requiere KV q8_0 y limitar los slots de expertos a 51.
- GPU recomendadas: RTX 4090 (24 GiB, mejor rendimiento medido: 128–129 tok/s), RTX 3090 (24 GiB, 52–64 tok/s), Tesla T4 (15 GiB, 46–47 tok/s).
- Cabe en GPU de consumo (RTX 3090/4090 con 24 GiB), pero no en tarjetas de 8–12 GiB sin reducir más la cuantización o usar offload.
- Opciones de despliegue: actualmente solo el motor Strata (build 0.1.82 en RTX 3090, 0.1.92 en RTX 4090) soporta la arquitectura `xing4_0`; llama.cpp y sus derivados requieren añadir soporte para esta arquitectura.
- Latencia/throughput: ver tabla de benchmarks (TTFT de 3,7 s para 2,1K en 4090; 10,1 s para 4K en 3090; 47,1 s para 16K en 3090).

## Comparativa con modelos similares

| Modelo | Parámetros (total/activos) | Contexto | Licencia | Motor compatible | Rendimiento relevante |
|---|---|---|---|---|---|
| Xing4.0-29B-A4B IQ4_XS (este) | 29B / 4B | 262.144 | Apache 2.0 | Strata (`xing4_0`) | 128–129 tok/s decode en RTX 4090; 52–64 en RTX 3090 |
| Xing4.0-29B-A4B (BF16) | 29B / 4B | 262.144 | Apache 2.0 | Strata u otros con soporte `xing4_0` | ~57 GiB de pesos, requiere >64 GiB VRAM |
| Alternativas MoE comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

En la información proporcionada no se listan modelos concretos de la misma categoría; no se aportan datos de benchmarks ni de terceros.

## Limitaciones y advertencias

- Solo dos idiomas declarados (inglés y chino); el rendimiento en castellano u otros idiomas no está documentado.
- No hay resultados de benchmarks públicos (MMLU, HumanEval, GSM8K u otros) en la información disponible, por lo que no es posible validar la calidad frente a modelos de referencia.
- El ecosistema de ejecución es reducido: la arquitectura `xing4_0` solo se ejecuta hoy en Strata; llama.cpp, Ollama, vLLM y TGI no la soportan.
- La decodificación especulativa MTP está presente, pero el autor recomienda no activarla por la pérdida de rendimiento medida.
- El modelo es una cuantización de 4 bits: puede sufrir degradación de calidad frente al BF16 original, especialmente en tareas sensibles (matemáticas, código complejo).
- Riesgo de alucinación no cuantificado, como en cualquier modelo generativo sin benchmarks publicados.
- La model card es muy técnica y se centra en el empaquetado GGUF; no documenta sesgos conocidos, datos de entrenamiento ni evaluaciones de seguridad.
- Licencia Apache 2.0 permite uso comercial, pero conviene revisar las notas del proyecto base en ModelScope y GitHub para restricciones adicionales.

## Enlaces

- Hugging Face: https://huggingface.co/liyf20250221/Xing4.0-29B-A4B-Strata
- Modelo base en ModelScope: https://modelscope.cn/models/XingChen-AGI/Xing4.0-29B-A4B
- Repositorio del modelo base en GitHub: https://github.com/XingChen-AGI/Xing4.0-29B-A4B
- Motor Strata (rama xing4): https://github.com/lyfpeter/Strata/tree/xing4-family
- Motor Strata (repositorio principal): https://github.com/Niko1221/Strata
