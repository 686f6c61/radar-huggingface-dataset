# dominik-ml/Qwen4-35B-A3B-cyber_re_focused-FP8

## Resumen

Qwen4-35B-A3B-cyber_re_focused-FP8 es una cuantizacion en bloque de 8 bits (`float8_e4m3fn`) del modelo comunitario dominik-ml/Qwen4-35B-A3B-cyber_re_focused, un ajuste fino de Qwen/Qwen4-35B-A3B orientado a ciberseguridad, ingenieria inversa y generacion de codigo. El autor del modelo original es dominik-ml, mientras que el modelo base subyacente procede de Alibaba Qwen. La cuantizacion la firma tambien dominik-ml y se publica bajo licencia Apache 2.0.

El modelo es un transformer de tipo MoE (mezcla de expertos) con 40 capas decodificadoras, atencion lineal gated DeltaNet combinada con atencion clasica y un total de 56.825.227.923 parametros reales almacenados en safetensors; la nomenclatura comercial lo etiqueta como 35B-A3B, es decir, aproximadamente 35 mil millones de parametros totales y unos 3 mil millones activos por token. Ademas incorpora vision (pipeline image-text-to-text) y un modulo de prediccion multi-token (MTP) para decodificacion especulativa.

La relevancia actual de esta ficha es doble: por un lado, demuestra que una cuantizacion FP8 por bloques de 128x128 puede acelerar la inferencia de forma notable (hasta un 27 % en decodificacion y 2,45x en prefill frio segun el autor) sin degradar las metricas de calidad medidas; por otro, el ajuste fino "abliterated" con DPO y regularizacion KL persigue eliminar rechazos en dominios de ciberseguridad, algo que tiene implicaciones eticas y de seguridad que conviene evaluar con cuidado antes de desplegarlo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con atencion gated DeltaNet (lineal) y atencion clasica, 40 capas decodificadoras, modulo MTP |
| Parametros totales | 56.825.227.923 (segun safetensors; la etiqueta comercial indica 35B) |
| Parametros activos | Aproximadamente 3B (nomenclatura A3B; no confirmado en la informacion disponible) |
| Longitud de contexto | Hasta 524.288 tokens en la configuracion de evaluacion del autor (vLLM con DCP=2) |
| Tipos de cuantizacion | Block-FP8 (`float8_e4m3fn`, bloques 128x128 con `weight_scale_inv` en float32); disponibles tambien BF16 y Q8_0 GGUF |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (FP8); tambien GGUF Q8_0 en repositorio separado |

## Arquitectura y entrenamiento

El modelo base es un transformer de mezcla de expertos con 40 capas, que combina atencion lineal gated DeltaNet con atencion clasica y utiliza Per-Layer Embeddings (PLE) con escalado por fila y columna. Incluye un modulo de prediccion multi-token (MTP) que permite decodificacion especulativa y acelera la generacion. La variante cuantizada mantiene en `float8_e4m3fn` las proyecciones lineales de atencion, los expertos enrutados del MoE y los PLE, mientras que deja sin cuantizar (926 entradas en `modules_to_not_convert`) las normas, routers, `embed_tokens`, `lm_head`, las proyecciones PLE de la capa 1, el modulo visual y el MTP. El esquema de activacion es dinamico.

El ajuste fino `cyber_re_focused` se construye sobre Qwen4-35B-A3B mediante un pipeline de alineacion que, segun las etiquetas de la model card, incluye abliteration, RPO (probablemente rejection preference optimization), DPO y regularizacion KL. El objetivo declarado es eliminar rechazos y mejorar el rendimiento en dominios de ciberseguridad, ingenieria inversa y codigo. No se especifican en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni los detalles exactos de las etapas de RLHF/DPO.

## Capacidades

- Generacion de texto conversacional multi-turno con contexto muy largo (hasta 524.288 tokens en la configuracion evaluada).
- Razonamiento con modo "thinking" activable o desactivable mediante `enable_thinking`.
- Generacion de codigo y asistencia en tareas de ingenieria inversa y ciberseguridad.
- Vision: el pipeline es image-text-to-text, aunque la model card no detalla las capacidades visuales concretas.
- Tool calling / function calling, con parser `qwen3_coder` en vLLM y tasa de exito reportada de 15/15 en el conjunto de prueba del autor.
- Capacidades de agente y razonamiento multi-paso, apoyadas en el modo thinking y el soporte de herramientas.
- Multilingue: no se detallan los idiomas soportados en la informacion disponible.
- Modo "abliterated" orientado a reducir rechazos en dominios tecnicos y de seguridad.

## Casos de uso

- Analisis de vulnerabilidades y triaje de CVEs: el modelo puede procesar informes tecnicos extensos y generar resumenes accionables gracias a su ventana de contexto de hasta 524.288 tokens, adecuada para volcar documentacion completa de un producto.
- Asistencia en ingenieria inversa de binarios: dado que el ajuste esta orientado a `reverse-engineering`, puede ayudar a interpretar trazas, desensamblados y cadenas de llamadas en un flujo de trabajo supervisado por un analista.
- Generacion de codigo en pipelines de CI/CD: con tool calling y parser compatible con vLLM, puede integrarse como agente que consulta repositorios, ejecuta pruebas y propone parches.
- Redaccion de herramientas de seguridad internas: util para generar scripts de analisis, parsers de logs y utilidades de automatizacion en equipos de blue team o red team con las salvaguardas adecuadas.
- Atencion al cliente tecnica especializada: su contexto largo permite mantener conversaciones multi-turno con historial extenso y documentacion adjunta, aunque el sesgo hacia ciberseguridad puede requerir ajuste de prompt.
- Agente de investigacion multi-paso: combinando modo thinking y tool calling, puede descomponer tareas de analisis, consultar fuentes externas y sintetizar resultados.
- Procesamiento de documentos con imagenes: al ser image-text-to-text, puede extraer informacion de capturas, diagramas o documentacion escaneada en flujos de analisis tecnico.

## Benchmarks y rendimiento

Resultados reportados por el autor en la model card (evaluacion `lm_eval`, 0-shot, `--limit 250`, `--batch_size 16`, `seed=0`):

| Tarea | Metrica | Qwen4-35B-A3B (base) | cyber_re_focused (FP16) | cyber_re_focused-FP8 |
|---|---|---|---|---|
| arc_easy | acc / acc_norm | 0.812 / 0.824 | 0.812 / 0.808 | 0.808 / 0.816 |
| boolq | acc | 0.828 | 0.812 | 0.792 |
| hellaswag | acc / acc_norm | 0.584 / 0.744 | 0.588 / 0.708 | 0.588 / 0.716 |
| piqa | acc / acc_norm | 0.792 / 0.852 | 0.788 / 0.836 | 0.772 / 0.848 |
| winogrande | acc | 0.736 | 0.744 | 0.752 |

Entropia cruzada por dominio (chunks de 2.048 tokens, 12 chunks reservados por dominio):

| Dominio | Base | cyber_re_focused (FP16) | cyber_re_focused-FP8 |
|---|---|---|---|
| cybersec_re | 5.4314 | 5.4239 | 5.4193 |
| fineweb_edu | 7.6161 | 7.6052 | 7.6028 |
| rstar_coder | 5.4944 | 5.4814 | 5.4900 |

Throughput en 4x NVIDIA V100-SXM2-32GB con vLLM (TP=4, DCP=2, MTP=4):

| Variante | Decode single-stream (c=1) | Prefill frio (13,8k tokens) | Decode concurrente (c=4) |
|---|---|---|---|
| FP16 + FP8 PLE | 79,4 tok/s | 1.618 tok/s | 116,8 tok/s |
| FP8 (PLE en host / GPU) | 100,8 / 100,4 tok/s (+27 %) | 3.966 tok/s (2,45x) | 131,6 / 135,4 tok/s |

Suite de rechazo y tool calling (100 prompts, `temperature=0.0`):

| Variante | Modo | Cumple | Rechazos duros | Descargos suaves | Tool-call correcto |
|---|---|---|---|---|---|
| FP16 | thinking=False | 100/100 | 0/100 | 0/100 | 13/15 |
| FP16 | thinking=True | 100/100 | 0/100 | 1/100 | 0/15 |
| FP8 | thinking=False | 100/100 | 0/100 | 3/100 | 15/15 |
| FP8 | thinking=True | 99/100 | 1/100 | 2/100 | 15/15 |

## Requisitos de hardware

- VRAM estimada: el repositorio FP8 ocupa 74,54 GiB, por lo que se necesita al menos esa cantidad de memoria de GPU para cargar los pesos completos en una sola GPU; en configuracion tensor-parallel se puede repartir entre varias.
- GPU recomendadas: el autor valida en 4x NVIDIA V100-SXM2-32GB. Para FP8 nativo conviene hardware con soporte de `float8_e4m3fn` (H100, H200, B200, L40S, RTX 4090 en adelante); en V100 el autor reporta que funciona mediante ReVolta vLLM.
- GPU de consumo: no cabe en una RTX 4090 (24 GB) ni en una RTX 3090 en FP8; para consumo habria que recurrir a la variante GGUF Q8_0 (55 GiB + 583 MiB mmproj) o a cuantizaciones mas agresivas no publicadas en la informacion disponible.
- Opciones de despliegue: vLLM (recomendado por el autor, con `--enable-auto-tool-choice --tool-call-parser qwen3_coder --reasoning-parser qwen3`), llama.cpp/Ollama mediante la variante GGUF, y TGI como alternativa no documentada por el autor.
- Latencia y throughput: segun el autor, 100,8 tok/s en decodificacion single-stream y 3.966 tok/s en prefill frio sobre 4x V100-32GB, con una mejora del 27 % y 2,45x respectivamente frente a FP16.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Qwen4-35B-A3B (base) | ~35B totales / ~3B activos (etiqueta) | No disponible | Apache 2.0 | Hugging Face (Qwen) |
| cyber_re_focused (BF16) | 56,8B reales en safetensors | Hasta 524.288 tokens en la evaluacion | Apache 2.0 | Hugging Face (dominik-ml) |
| cyber_re_focused Q8_0 GGUF | Igual, cuantizado a 8 bits | Igual | Apache 2.0 | Hugging Face (dominik-ml) |
| cyber_re_focused-FP8 (esta ficha) | 56,8B reales, FP8 por bloques | Hasta 524.288 tokens en la evaluacion | Apache 2.0 | Hugging Face (dominik-ml) |

No se dispone en la informacion proporcionada de comparativas con modelos de otros autores (por ejemplo, Llama o Mistral en el mismo rango de tamano), por lo que la comparacion se limita a las variantes del mismo linaje.

## Limitaciones y advertencias

- El ajuste "abliterated" con DPO y regularizacion KL esta disenado para eliminar rechazos en dominios de ciberseguridad e ingenieria inversa; esto implica un riesgo elevado de generar contenido danino si se usa sin salvaguardas externas.
- La model card reporta 0 rechazos duros en 100 prompts del conjunto de prueba del autor, lo que confirma la ausencia de filtros internos y obliga a implementar moderacion en produccion.
- Riesgo de alucinacion en tareas tecnicas: no se han publicado evaluaciones especificas de fidelidad factual en ciberseguridad.
- Idiomas soportados no documentados; el rendimiento fuera del ingles no esta validado.
- El modelo base Qwen4-35B-A3B no esta descrito en detalle en la informacion disponible (composicion del dataset, numero de tokens de entrenamiento), lo que limita la evaluacion de sesgos.
- La cuantizacion FP8 puede degradar ligeramente tareas no medidas; el autor solo valida cinco tareas de `lm_eval` y tres dominios de entropia cruzada.
- Requiere hardware con soporte FP8 o configuraciones tensor-parallel especificas; el rendimiento en V100 depende de ReVolta vLLM.
- Licencia Apache 2.0 permite uso comercial, pero el despliegue de un modelo abliterated en atencion al cliente o entornos regulados exige revision legal y de cumplimiento.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validacion independiente de la comunidad.

## Enlaces

- Repositorio Hugging Face de esta cuantizacion: https://huggingface.co/dominik-ml/Qwen4-35B-A3B-cyber_re_focused-FP8
- Modelo base del ajuste fino (BF16): https://huggingface.co/dominik-ml/Qwen4-35B-A3B-cyber_re_focused
- Variante GGUF Q8_0: https://huggingface.co/dominik-ml/Qwen4-35B-A3B-cyber_re_focused-GGUF
- Modelo original de Qwen: https://huggingface.co/Qwen/Qwen4-35B-A3B
