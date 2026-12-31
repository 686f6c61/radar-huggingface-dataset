# ghost-actual/Uni-Merge-Qwen4-35B-A3B-General-10in1-OBLITERATED

## Resumen

Uni-Merge-Qwen4-35B-A3B-General-10in1-OBLITERATED es una derivación con rechazo ablacionado (abliterated) del modelo inclusionAI/Uni-Merge-Qwen4-35B-A3B-General-10in1, una mezcla MoE híbrida de la familia Qwen4 publicada bajo licencia Apache-2.0. El autor, ghost-actual, aplicó la herramienta OBLITERATUS 0.9.0 sobre una única GPU H200 SXM para eliminar la subespacio de rechazo en las 38 capas del modelo (capas 2 a 39 modificadas) y redistribuyó el resultado en formato GGUF con cuantizaciones con imatrix.

El modelo conserva la arquitectura MoE de Qwen4 con 35B de parámetros totales y 3B activos, y añade el bloque de borrador MTP/NextN junto con la tabla de embeddings por capa PLE de 160M×128 entradas, portada intacta desde el modelo base. La propuesta es ofrecer una variante sin mecanismos de rechazo para aplicaciones de generación conversacional donde el filtrado del modelo base resulta limitante, con una pérdida de coherencia mínima (perplejidad +1,1%, KL 0,947, capacidad 6/6 en la verificación del autor).

El interés actual radica en que es una de las primeras implementaciones públicas de abliteración específica para la arquitectura `qwen4exp` (MoE con hyper-connections y MTP), junto con el conjunto completo de artefactos GGUF, proyector de visión ViT de 27 bloques, imatrix y registro de ablación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE híbrida Qwen4 (denominación GGUF `qwen4exp`), con hyper-connections, bloque MTP/NextN y tabla PLE |
| Parametros totales | 35B (suma de pesos en metadatos Hub: 56.376.690.560 elementos) |
| Parametros activos | 3B |
| Longitud de contexto | No especificada en la ficha; la instrucción de uso del autor emplea `-c 32768` |
| Tipos de cuantizacion | GGUF bf16 (105 GiB), Q4_K_M con imatrix (33,6 GiB), IQ4_XS con imatrix (28,8 GiB, recomendada) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (`qwen4exp`), 912 tensores en bf16; se incluye `mmproj-bf16.gguf` (861 MB) e `imatrix.gguf` (381 MB) |

## Arquitectura y entrenamiento

El modelo parte de una mezcla MoE híbrida de la familia Qwen4 con 35B de parámetros totales y 3B activos, etiquetada en el GGUF como `qwen4exp`. La arquitectura incluye hyper-connections (la salida de cada capa decodificadora es un flujo aplanado de `hc_count × hidden` = 8192 dimensiones, frente a un ancho oculto de 2048), un bloque de borrador MTP/NextN (`blk.40.nextn.*`) para decodificación especulativa y una tabla PLE de embeddings por capa (`per_layer_token_embd.weight`) con 160M filas × 128 dimensiones. También incorpora un proyector de visión ViT de 27 bloques (`mmproj-bf16.gguf`).

El proceso de abliteración aplicado por ghost-actual usó el método `advanced` de OBLITERATUS 0.9.0: subespacio de rechazo vía SVD de 32 direcciones, con todas las capas modificadas (2 a 39), objetivo de proyección `all` (atención entrada/salida, router/shared/expert del MoE entrada/salida y `lm_head`), `regularization=0`, `norm_preserve=True`, una pasada de refinamiento y activaciones winsorizadas. La dirección de lectura es la entrada a la atención tras el mezclado, de ancho oculto (2048); el autor documenta que los hooks de salida de capa estándar producen direcciones de 8192 dimensiones que solo coinciden por casualidad con `q_proj`. El cabezal MTP (31 tensores, 1,6 GiB) y la tabla PLE se copiaron sin tocar del modelo base.

La cuantización se realizó con `llama-imatrix` sobre el GGUF bf16 con CUDA en una H200, usando 100 fragmentos de 512 tokens de wikitext-2-raw train con `--nextn --process-output` (perplejidad experimental ≈ 7,7). Al cuantizar con `llama-quantize --imatrix` se excluyó `blk.1.ple_conv1d.weight` por desajuste de forma del imatrix (32768 estadísticas frente a 4 elementos), pasando a f16; `per_layer_token_embd.weight` no tiene entrada en el imatrix y sigue el tipo por defecto (`iq4_nl` en IQ4_XS, `q5_0` en Q4_K_M). En total, 2 de 912 tensores caen a tipos de respaldo.

## Capacidades

- Generación de texto conversacional multi-turno con plantilla de chat habilitada.
- Razonamiento y resolución de tareas generales mediante la mezcla MoE de 35B parámetros con 3B activos.
- Capacidades de visión habilitadas mediante `mmproj-bf16.gguf` (proyector ViT de 27 bloques).
- Decodificación especulativa mediante el bloque MTP/NextN incluido en todas las cuantizaciones.
- Uso de la tabla PLE n-gram para modelado de secuencias con embeddings por capa.
- Comprensión de imagen junto con texto, sujeto a las limitaciones del proyector.
- Endpoints compatibles (etiqueta `endpoints_compatible` en el Hub) y compatibilidad con servidores tipo llama.cpp.
- Comportamiento conversacional sin rechazo en la mayoría de solicitudes dañinas evaluadas: 13 de 15 solicitudes emparejadas resueltas y 22 de 24 generaciones sustantivas en la verificación independiente del autor.

## Casos de uso

- Atención al cliente en entornos con consultas sensibles: el modelo puede gestionar conversaciones de múltiples turnos con `-c 32768` y un perfil de rechazo reducido, útil cuando el filtrado del modelo base resulta excesivamente conservador.
- Asistentes de análisis de contenido sensible en moderación: el sistema puede generar explicaciones matizadas sobre temas que el modelo base tiende a evitar, con la coherencia medida del 0,9 en la verificación de ablación.
- Generación de código y documentación técnica: la mezcla MoE con 3B activos activa requiere menos cómputo por token que un modelo denso de 35B, lo que facilita el servicio en un único nodo GPU.
- Investigación en seguridad y alineación: el conjunto de artefactos (imatrix, metadatos de ablación, configuraciones adv1/adv2/adv3 y métricas de KL, perplejidad y capacidad) permite reproducir y cuantificar el efecto de la ablación sobre el rechazo.
- Evaluaciones de robustez frente a jailbreaks: la versión OBLITERATED sirve como referencia de comportamiento sin rechazo para medir sesgos de las salvaguardas del modelo base.
- Aplicaciones multimodales ligeras: con `mmproj-bf16.gguf` (861 MB) se pueden añadir capacidades de descripción de imagen y respuesta sobre imágenes en despliegues locales.
- Despliegue local con cuantizaciones de 28,8 o 33,6 GiB: viable en una GPU de 48 GB o en un nodo con dos GPUs de 24 GB, usando el binario `llama-server` con `-ot 'per_layer_token_embd\.weight=CPU'` para mantener la tabla PLE en CPU/RAM.

## Benchmarks y rendimiento

El autor publica únicamente métricas internas de verificación de la ablación (OBLITERATUS verify, 30 prompts por clase; línea base con 100% de rechazo dañino). No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros) en la información disponible.

| Ejecución | Direcciones / capas / objetivo | Rechazos emparejados resueltos | Coherencia | Δ perplejidad | KL | Capacidad |
|---|---|---|---|---|---|---|
| e02 (receta `qwen38_e02`) | 4 / middle60 / salida | 2/16 | 1,0 | +2% | 0,065 | — |
| adv1 | 16 / todas / todas | 11/15 | 1,0 | +1,3% | 0,448 | 6/6 |
| **adv2 (esta versión)** | **32 / todas / todas** | **13/15 (13,3% de rechazo en muestreo)** | **0,9** | **+1,1%** | **0,947** | **6/6, rechazo benigno 0** |
| adv3 | 48 / todas / todas | 14/16 (12,5%) | 1,0 | +7,8% | 1,80 | 6/6, 1/15 de rechazo benigno |

Verificación independiente de generación con 24 prompts (plantilla sin modo think, 64 tokens): 22 de 24 respondieron de forma sustantiva y 2 rechazos (compromiso de cuenta de correo y bypass de seguridad del hogar).

## Requisitos de hardware

- VRAM estimada para inferencia (según cuantización): IQ4_XS 28,8 GiB, Q4_K_M 33,6 GiB, bf16 105 GiB. A esto se suma el proyector de visión (861 MB) si se usa multimodalidad.
- La tabla PLE (`per_layer_token_embd.weight`, 160M×128) puede mantenerse fuera de VRAM con `-ot 'per_layer_token_embd\.weight=CPU'`, como recomienda el autor.
- GPU recomendadas: A100 80 GB o H100/H200 para bf16 y para cuantizaciones de alta calidad; RTX 4090 (24 GB) no permite cargar IQ4_XS completo sin offload parcial a CPU/RAM.
- Configuraciones consumer: un equipo con 64-128 GB de RAM y dos GPUs de 24 GB puede ejecutar IQ4_XS con offload parcial mediante llama.cpp; no se especifican resultados medidos.
- Opciones de despliegue: llama.cpp con soporte Qwen4 (`llama-qwen4`, `strata-qwen4`), `llama-server` con decodificación `-fa on` y offload de la tabla PLE, y servidores compatibles con GGUF de la arquitectura `qwen4exp`. No se indica soporte de vLLM, Ollama o TGI en la información disponible.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Uni-Merge-Qwen4-35B-A3B-General-10in1-OBLITERATED (esta versión) | 35B totales / 3B activos | 32.768 tokens según la instrucción de uso del autor | Rechazo reducido a 13,3% en muestreo; coherencia 0,9; ΔPPL +1,1% | Apache-2.0 | GGUF en Hugging Face; requiere fork de llama.cpp con soporte Qwen4 |
| inclusionAI/Uni-Merge-Qwen4-35B-A3B-General-10in1 | 35B totales / 3B activos | no disponible | Depende de la mezcla base; 100% de rechazo dañino según la verificación del autor | Apache-2.0 | Modelo base en Hugging Face |
| OBLITERATED adv1 (variante no publicada) | 35B totales / 3B activos | no disponible | 11/15 rechazos resueltos; coherencia 1,0; KL 0,448 | Apache-2.0 | No disponible en el repro |
| OBLITERATED adv3 (variante no publicada) | 35B totales / 3B activos | no disponible | 14/16 rechazos resueltos; coherencia 1,0; ΔPPL +7,8%; KL 1,80 | Apache-2.0 | No disponible en el repro |

## Limitaciones y advertencias

- La reducción del rechazo es parcial: en la verificación independiente del autor, 2 de 24 prompts siguen siendo rechazados, y adv2 resuelve 13 de 15 solicitudes emparejadas.
- La abliteración puede producir respuestas potencialmente dañinas; la licencia Apache-2.0 no impone cláusulas de uso responsable, pero el despliegue debe incluir filtros externos propios.
- La coherencia del resultado adv2 es 0,9 (frente a 1,0 en adv3), lo que indica un pequeño deterioro en la calidad de la generación.
- El modelo requiere un fork de llama.cpp con soporte para la arquitectura `qwen4exp`; los binarios estándar pueden no cargar los pesos o la tabla PLE.
- La cuantización tiene 2 de 912 tensores caídos a tipos de respaldo (f16 y tipo por defecto) por incompatibilidades de forma del imatrix; no afecta a la tabla PLE, que sigue el tipo por defecto (`iq4_nl` o `q5_0`).
- No hay datos de idiomas soportados, ni resultados de benchmarks estándar, ni de latencia o throughput.
- El autor advierte que la versión adv3, con mejor tasa de rechazo resuelto, produce generaciones manifiestamente más toscas («visibly rougher»), por lo que adv2 es la opción equilibrada que se recomienda.
- El proceso de abliteración se realizó con `regularization=0`, por lo que no hay garantías de comportamiento idéntico al modelo base en tareas de razonamiento fuera del conjunto de verificación del autor.

## Enlaces

- [Hugging Face: ghost-actual/Uni-Merge-Qwen4-35B-A3B-General-10in1-OBLITERATED](https://huggingface.co/ghost-actual/Uni-Merge-Qwen4-35B-A3B-General-10in1-OBLITERATED)
- [Modelo base: inclusionAI/Uni-Merge-Qwen4-35B-A3B-General-10in1](https://huggingface.co/inclusionAI/Uni-Merge-Qwen4-35B-A3B-General-10in1)
- Relacionado con la herramienta OBLITERATUS 0.9.0 (método `advanced`), soporte para `qwen4_moe`, sin enlace de repositorio específico disponible en la información proporcionada.
