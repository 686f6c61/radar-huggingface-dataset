# LeonidasTGBU/Temple-Tiny-SmolSwarm-9B-Neutrino

## Resumen

Temple-Tiny-SmolSwarm-9B-Neutrino es una variante cuantizada y comprimida del modelo base SmolSwarm-9B, publicada por el usuario LeonidasTGBU bajo la etiqueta de la familia Temple Models. La ficha del repositorio lo identifica como una build "Neutrino SuperTern-v3.5" con codificación ternaria vectorial (vq4d_256) que reduce el peso a 5,92 GB, aproximadamente 3,03 veces menos que la versión BF16 y 1,74 veces menos que la variante NVFP4. El pipeline declarado es text-generation con arquitectura de la familia qwen3_5_text (etiqueta `qwen3_5_text`), y el checkpoint se distribuye en safetensors para la librería transformers.

El modelo está pensado para conversación y tareas de razonamiento, código y uso de herramientas en entornos con recursos limitados, ya que la compresión ternaria permite desplegarlo en GPUs de consumo. Incluye mecanismos declarados de calibración KV-QAT INT4, un drafter DFlash-2 para decodificación especulativa, un motor WS-Loop con k=3 y un gate Engram-v2. La licencia es Apache 2.0, lo que facilita el uso comercial.

La relevancia actual radica en la combinación de compresión agresiva con evaluación publicada: el autor incluye resultados de benchmarks y recibos de verificación (ship gate) en el propio repositorio. No obstante, los resultados de la variante Neutrino caen de forma notable frente a las versiones BF16 y NVFP4 en los benchmarks que sí reporta, lo que conviene tener en cuenta antes de adoptarla en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de la familia qwen3_5_text (etiqueta del repo); detalles internos no disponibles |
| Parametros totales | 3.823.849.984 segun metadatos del Hub (el nombre comercial indica 9B; discrepancia no aclarada en la model card) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible de forma explicita; se menciona una evaluacion "16K Long-Horizon" |
| Tipos de cuantizacion | SuperTern-v3.5 ternario vectorial (vq4d_256), NVFP4A16, KV-QAT INT4 en capas de atencion completa |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

La model card no describe la arquitectura interna del modelo base SmolSwarm-9B mas alla de la etiqueta `qwen3_5_text`, por lo que no se dispone de detalles sobre numero de capas, atencion, MLP ni cabeceras. Si se indica que el checkpoint final incorpora varias palancas tecnicas aplicadas de forma secuencial: un ajuste KL-LoRA "Riemann-8K" con mezcla de pesos en FP32 (alpha=0.55, delta_test_nll=-0.08887, true_test_kl=0.03704), una calibracion KV-QAT INT4 en las 8 capas de atencion completa (kv_int4_kl_vs_bf16=0.00755), un gate Engram-v2 en capa L2 (on < off < shuf), un drafter DFlash-2 para decodificacion especulativa y un motor WS-Loop con k=3. La card tambien menciona una matriz de palancas "S6 Live Lever Matrix" y una compresion final a NVFP4A16 (10,29 GB, n_drift=0) y a SuperTern-v3.5 Neutrino (5,92 GB, mean_cos=0.94736).

No se informa del numero de tokens de entrenamiento, de la composicion del dataset ni de si hubo RLHF o DPO. Tampoco se detalla el procedimiento completo de cuantizacion ternaria, mas alla de la referencia a vq4d_256 y al coseno medio de 0.94736. El autor declara que el modelo supera un "Ship Gate" ejecutado con `verify_ship_gate.py --on --require-nvfp4 --require-ternary --require-5bench` con 0 fallos y la bandera `eval.strict_e2e_ship_gate_v1`, pero no se aportan los criterios exactos de dicho gate.

## Capacidades

- Generacion de texto conversacional, segun el pipeline y el tag `conversational`.
- Razonamiento y conocimiento general evaluados con ARC-Challenge y GPQA-Diamond.
- Matematicas de nivel escolar evaluadas con GSM8K.
- Generacion de codigo evaluada con HumanEval+ y MBPP+.
- Seguimiento de instrucciones evaluado con IFEval (prompt-strict e inst-strict).
- Uso de herramientas (tool calling) evaluado con BFCL, con 100,00% en el split de 40 casos en las variantes BF16 y NVFP4.
- Decodificacion especulativa mediante el drafter DFlash-2 declarado en la card.
- Modo de razonamiento por bloques de "etiquetas think": no se menciona explicitamente en la informacion disponible.
- Capacidades de vision o audio: no disponibles.
- Soporte multilingue: no disponible.

## Casos de uso

- Asistente conversacional en local: el modelo esta etiquetado como `conversational` y cabe en 5,92 GB, por lo que puede desplegarse en un equipo de sobremesa con GPU de gama media para un chatbot personal o interno sin envio de datos a terceros.
- Generacion de codigo en entornos con VRAM limitada: con 77,44% en HumanEval+ (BF16) y 73,17% (NVFP4), la variante BF16 o NVFP4 es la adecuada para autocompletado o generacion de funciones en un IDE; la Neutrino, con su compresion ternaria, seria mas indicada si la prioridad es el espacio en disco, aceptando la perdida de calidad reportada.
- Automatizacion de llamadas a herramientas (function calling): el modelo obtiene 100,00% en BFCL (40 casos) en BF16 y NVFP4, lo que lo hace apto para agentes que consultan APIs o bases de datos en flujos de un solo paso.
- Clasificacion y respuesta a preguntas sobre conocimiento general: los resultados de ARC-Challenge (58,87%-59,47%) y GPQA-Diamond (44,95%-45,45%) indican un nivel de razonamiento medio, util para preguntas frecuentes o busqueda aumentada con documentos.
- Evaluacion e investigacion de tecnicas de cuantizacion: el repositorio incluye recibos SHA-256 de benchmarks comparando BF16, NVFP4 y SuperTern-v3.5, lo que resulta valioso para estudiar el impacto de la cuantizacion ternaria en tareas especificas.
- Filtrado y resumen de textos largos: la evaluacion "16K Long-Horizon" sugiere soporte de contextos extensos, aunque el resultado reportado es moderado (37,50% en pruebas pequenas), por lo que conviene validarlo en el caso concreto antes de depender de ello.

## Benchmarks y rendimiento

| Benchmark (split completo) | v2 Complete (BF16) | v2 Super (NVFP4) | v2 Neutrino (SuperTern-v3.5) |
|---|---:|---:|---:|
| ARC-Challenge (1172, acc_norm) | 58,87% | 59,47% | 26,37% |
| GPQA-Diamond (198, acc) | 44,95% | 45,45% | 24,75% |
| GSM8K (1319, strict-match) | 88,78% | 87,04% | no disponible |
| IFEval (541, prompt-strict / inst-strict) | 81,70% / 87,41% | 82,62% / 88,49% | no disponible |
| HumanEval+ (164, pass@1) | 77,44% | 73,17% | no disponible |
| MBPP+ (378, pass@1) | 69,84% | 66,67% | no disponible |
| BFCL Tool-Calling (40) | 100,00% | 100,00% | no disponible |
| Coherency v2 (64 pruebas, fugas) | 93,75% (0 fugas, PASS) | 90,62% (0 fugas, PASS) | smoke=False |
| 16K Long-Horizon (pequeno, 4 familias) | 37,50% | 37,50% | no disponible |

Los datos provienen de la model card del autor; los recibos JSON y las sumas SHA-256 estan incluidos en el repositorio bajo `receipts/` y `SHA256SUMS.txt`, pero no se han verificado de forma independiente.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 12-14 GB en BF16 segun el tamano del repo (5,9 GB) y los metadatos de pesos; entre 6 y 8 GB para NVFP4 (checkpoint de 10,29 GB en disco, con pesos de 4 bits); el checkpoint SuperTern-v3.5 ocupa 5,92 GB en disco, aunque no se especifica si la decodificacion ternaria aun requiere descomprimir a BF16 en memoria.
- GPUs recomendadas: no se indican en la informacion disponible. Por tamano, una RTX 4090 (24 GB) o una L40S (48 GB) son opciones razonables para BF16, y una RTX 4080/4070 Ti Super (16 GB) para NVFP4.
- Cabida en GPU de consumo: la variante Neutrino (5,92 GB) deberia caber en GPUs de 8 GB o superiores si la decompresion se hace por bloques; la variante NVFP4 lo hace comodamente en 16 GB; la BF16 requiere 12 GB o mas.
- Opciones de despliegue: transformers, biblioteca declarada en el repo. No se confirma compatibilidad con vLLM, llama.cpp, Ollama ni TGI, aunque el tag `endpoints_compatible` sugiere uso en endpoints gestionados.
- Latencia y throughput: no disponibles. La model card menciona un drafter DFlash-2 y el motor WS-Loop k=3, pero no publica cifras de tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parametros (Hub) | Contexto | Licencia | Resultado clave | Disponibilidad |
|---|---|---|---|---|---|
| Temple-Tiny-SmolSwarm-9B-Neutrino (SuperTern-v3.5) | 3.823.849.984 | no disponible | apache-2.0 | ARC 26,37%, GPQA 24,75% | Safetensors, 5,92 GB |
| SmolSwarm-9B (base, variante BF16 descrita en la card) | no disponible | no disponible | apache-2.0 (heredada segun el repo) | ARC 58,87%, GPQA 44,95% | Scripts/repo del autor |
| SmolSwarm-9B (variante NVFP4) | no disponible | no disponible | apache-2.0 | ARC 59,47%, GPQA 45,45% | Safetensors, 10,29 GB |

Dado que las tres variantes provienen del mismo autor y no hay datos publicados de la familia SmolSwarm en el repositorio accedido, la comparativa con modelos externos (por ejemplo, Llama o Qwen de tamano equivalente) queda como no disponible.

## Limitaciones y advertencias

- La compresion SuperTern-v3.5 implica una perdida significativa de calidad: ARC-Challenge cae de 58,87% (BF16) a 26,37% y GPQA-Diamond de 44,95% a 24,75%, y la prueba de coherencia marca smoke=False.
- No se publican resultados de GSM8K, HumanEval+, MBPP+, IFEval ni BFCL para la variante Neutrino, por lo que su comportamiento en codigo, matematicas y tool calling no es evaluable.
- Discrepancia entre el nombre comercial "9B" y los metadatos del Hub (3.823.849.984 parametros), sin explicacion en la card.
- Riesgo de alucinacion y sesgos: no se aporta informacion sobre sesgos evaluados, filtro de datos de entrenamiento ni over-refusal.
- Idiomas soportados: no disponibles, por lo que no se recomienda uso multilingue sin pruebas previas.
- Licencia Apache 2.0, permisiva para uso comercial, pero conviene verificar la cadena de licencias heredadas del modelo base `HuggingFaceSwarms/SmolSwarm-9B`.
- El modelo tiene muy pocas descargas y likes (81 y 1 a fecha de la actualizacion), sin revisores externos conocidos; los benchmarks son autoinformados.
- La presencia de un "Ship Gate" y recibos internos no equivale a validacion independiente.

## Enlaces

- https://huggingface.co/LeonidasTGBU/Temple-Tiny-SmolSwarm-9B-Neutrino
- Modelo base: https://huggingface.co/HuggingFaceSwarms/SmolSwarm-9B
- No se han encontrado papers, blogs, demos ni repositorios adicionales en la informacion disponible.
