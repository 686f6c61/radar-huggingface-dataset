# barozp/Qwen4-29B-A3B-Pruned-Uncensored-GGUF

## Resumen

Qwen4-29B-A3B-Pruned-Uncensored-GGUF es una cuantización GGUF derivada del modelo Qwen4-35B-A3B de Alibaba, publicada por el usuario barozp en Hugging Face. El autor ha aplicado un proceso de poda de expertos (expert pruning) sobre la arquitectura MoE original, conservando 205 de los 256 expertos enrutados de cada capa y eliminando el 19,9 % de ellos, lo que reduce el total de parámetros de 35B a 29,31B. Además, se ha integrado un adaptador LoRA de eliminación de rechazos (refusal removal) desarrollado por AtomicChat, que convierte el modelo en una variante "uncensored" que responde a solicitudes que el modelo original rechazaría.

El modelo mantiene la arquitectura MoE del Qwen4 original, con 3B de parámetros activos por token, lo que lo hace computacionalmente eficiente en inferencia pese a sus casi 30B de parámetros totales. Está empaquetado en formato GGUF para su uso con llama.cpp y emplea un mecanismo de "engram" (tabla de embeddings n-gram) que debe cargarse por separado mediante el flag `--ple`. La licencia es Apache 2.0.

La relevancia de esta ficha radica en que combina tres transformaciones agresivas —poda de expertos, eliminación de alineación de seguridad y cuantización de baja precisión (IQ1_M)— en un único artefacto. Esto lo convierte en un caso de estudio sobre los compromisos entre tamaño, capacidades y seguridad, y sobre los riesgos de desplegar modelos sin filtros de seguridad en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (Mixture of Experts) con capa MTP y mecanismo engram (PLE) |
| Parametros totales | 29.314.232.192 (29,31B) |
| Parametros activos | 3B (A3B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | IQ1_M (backbone); engram en IQ4_NL (por defecto) y Q2_0 (opcional) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo parte de Qwen4-35B-A3B, un transformer con arquitectura de mezcla de expertos (MoE) que activa aproximadamente 3B de parámetros por token sobre un total de 35B. La variante aquí descrita aplica una poda de expertos guiada por matrices de importancia: se conservan 205 de los 256 expertos enrutados por capa (un 80,1 %), y el router se recorta en consecuencia para que coincida con los expertos supervivientes. La lista de índices conservados se distribuye en el archivo `keep_l205.json`, con claves por capa (de "0" a "40", incluyendo la capa MTP).

Sobre esa base podada se integra un adaptador LoRA de rango 1 (122 sitios, 107.287.392 bytes) creado por AtomicChat, descrito como una edición de "abliteration" sobre el modelo BF16. El adaptador afecta a las proyecciones descendentes que escriben en el flujo residual (`ffn_down_exps`, `ffn_down_shexp`, `ssm_out`, `attn_output`, `ple_value` del bloque 1 y `token_embd`). El merge se realiza a escala 1,8 en F32 y se redondea a BF16, tras lo cual los tensores afectados se recuantizan con `llama-quantize` usando la matriz de importancia de Unsloth recortada. El resto de tensores es byte-idéntico al archivo estándar del mismo nivel. El modelo conserva una capa MTP (Multi-Token Prediction) para decodificación especulativa, aunque el autor indica que no ha sido probada en estos archivos.

## Capacidades

- Generación de texto conversacional multi-turno, orientada a diálogo.
- Razonamiento y respuesta a instrucciones (modelo de tipo instruct/chat).
- Arquitectura MoE con 3B de parámetros activos, lo que reduce el coste computacional por token frente a un modelo denso de 29B.
- Soporte de decodificación especulativa mediante la capa MTP integrada (flag `--spec-type draft-mtp`), aunque sin validar en estos archivos.
- Mecanismo engram (tabla `per_layer_token_embd`) que debe cargarse con `--ple`; sin él el backbone no arranca.
- Capacidad "uncensored": responde a solicitudes que el modelo base rechazaría, sin filtro de seguridad propio.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Capacidades de visión o audio: no disponible (el autor indica que es un modelo solo de lenguaje).
- Capacidades multilingües: no disponible.

## Casos de uso

- Investigación sobre alineación y seguridad: el modelo permite estudiar cómo la eliminación de rechazos (abliteration) afecta al comportamiento del modelo base, comparando respuestas con y sin el adaptador LoRA sobre el mismo backbone podado.
- Estudio de poda de expertos en arquitecturas MoE: sirve para evaluar el impacto de eliminar el 19,9 % de los expertos enrutados sobre la calidad (el autor reporta caídas de MMLU-Pro de −2,13 y −1,73 puntos en los niveles IQ1_M de 29B y 33B), útil para investigar técnicas de compresión.
- Despliegue en hardware de gama baja: con el backbone IQ1_M (9,03 GB) más el engram Q2_0 (5,77 GB), el conjunto cabe en GPUs de consumo con 16 GB de VRAM, permitiendo ejecutar un MoE de ~29B en equipos domésticos mediante llama.cpp.
- Generación de texto creativo sin restricciones de contenido: para proyectos de escritura, guiones o narrativa que requieran respuestas sin filtros de seguridad, siempre en entornos controlados y con salvaguardas propias.
- Pruebas de robustez y red-teaming: al carecer de filtro de seguridad, puede emplearse como sujeto de prueba para evaluar sistemas de moderación o clasificadores de contenido dañino.
- Benchmarking de cuantizaciones extremas: el nivel IQ1_M permite medir la degradación de calidad de un MoE a ~1 bit por peso, comparando con los niveles superiores (31B, 33B) publicados por el mismo autor.
- Evaluación de decodificación especulativa MTP en llama.cpp: la capa MTP incluida permite experimentar con `--spec-type draft-mtp`, aunque el autor advierte que no está probada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks detallados en la información disponible. El autor únicamente reporta que los niveles IQ1_M de 29B y 33B no cumplieron su regla pre-registrada de calidad (caídas de MMLU-Pro de −2,13 y −1,73 puntos respecto a la versión estándar), y que se publican por decisión del propietario para ofrecer una opción uncensored de 9,03–9,91 GB.

## Requisitos de hardware

- VRAM estimada: el backbone IQ1_M ocupa 9,03 GB; con el engram IQ4_NL (11,52 GB) el conjunto ronda los 20,55 GB; con el engram Q2_0 (5,77 GB) baja a unos 14,8 GB.
- GPU recomendadas: para el conjunto completo con engram IQ4_NL se necesita una GPU con 24 GB o más (RTX 3090/4090, A100 40GB, H100). Con el engram Q2_0 cabe en GPUs de 16 GB (RTX 4060 Ti 16GB, RTX 4080, A4000).
- Cabe en GPU de consumo: sí, en configuraciones de 16 GB o más usando el engram Q2_0; en 24 GB con el engram IQ4_NL.
- Opciones de despliegue: llama.cpp (librería declarada), con soporte de `--ple` para el engram y `--spec-type draft-mtp` para decodificación especulativa. Compatible con endpoints (tag `endpoints_compatible`). No se indica soporte explícito de vLLM, Ollama o TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros totales | Activos | Contexto | Licencia | Notas |
|---|---|---|---|---|---|
| Qwen4-29B-A3B-Pruned-Uncensored (este) | 29,31B | 3B | no disponible | Apache 2.0 | MoE podado, uncensored, GGUF IQ1_M |
| Qwen4-29B-A3B-Pruned (estándar) | ~29B | 3B | no disponible | Apache 2.0 | Misma poda, sin eliminación de rechazos |
| Qwen4-31B-A3B-Pruned | ~31B | 3B | no disponible | Apache 2.0 | Poda menos agresiva, mayor calidad |
| Qwen4-33B-A3B-Pruned | ~33B | 3B | no disponible | Apache 2.0 | Poda aún menos agresiva |
| Qwen4-35B-A3B (base) | 35B | 3B | no disponible | Apache 2.0 | Modelo original sin poda |

## Limitaciones y advertencias

- Modelo sin filtro de seguridad: responde a solicitudes de contenido dañino, ilegal o peligroso. El autor advierte explícitamente que no debe desplegarse donde terceros puedan acceder sin salvaguardas propias.
- Riesgo elevado de alucinación y de contenido inseguro: la eliminación de rechazos no garantiza corrección ni seguridad de las respuestas; los recuentos de rechazo miden solo la negativa a responder, no la calidad.
- Degradación por poda y cuantización extrema: el nivel IQ1_M no cumplió el umbral de calidad del autor (caída de MMLU-Pro de −2,13 puntos en 29B), lo que indica pérdida medible de capacidades.
- Ruido de recuantización: el propio autor documenta que los bytes recuantizados difieren de los de Unsloth (hasta un 2,9 % en `ffn_down_exps`), lo que introduce variabilidad adicional.
- Dependencia del engram: sin el archivo engram cargado con `--ple`, el backbone no arranca; requiere gestionar dos archivos separados.
- Capa MTP no validada: la decodificación especulativa MTP no ha sido probada en estos archivos.
- Metadatos inconsistentes: los campos `general.name` y `size_label` del header GGUF describen el modelo sin podar, lo que puede confundir en herramientas de inventario.
- Idiomas y contexto no documentados: no se especifican la ventana de contexto ni los idiomas soportados.
- Licencia Apache 2.0 permite uso comercial, pero la ausencia de filtros de seguridad traslada toda la responsabilidad legal y ética al desplegador.
- Sin descargas ni likes en el momento de la ficha: modelo recién publicado (creado el 2026-12-06), sin validación comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/barozp/Qwen4-29B-A3B-Pruned-Uncensored-GGUF
- Repo estándar 29B: https://huggingface.co/barozp/Qwen4-29B-A3B-Pruned-GGUF
- Repo estándar 31B: https://huggingface.co/barozp/Qwen4-31B-A3B-Pruned-GGUF
- Repo estándar 33B: https://huggingface.co/barozp/Qwen4-33B-A3B-Pruned-GGUF
- Variante uncensored 31B: https://huggingface.co/barozp/Qwen4-31B-A3B-Pruned-Uncensored-GGUF
- Variante uncensored 33B: https://huggingface.co/barozp/Qwen4-33B-A3B-Pruned-Uncensored-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- GGUF de Unsloth: https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF
- Adaptador LoRA de AtomicChat: https://huggingface.co/AtomicChat/Qwen4-35B-A3B-Uncensored-GGUF
