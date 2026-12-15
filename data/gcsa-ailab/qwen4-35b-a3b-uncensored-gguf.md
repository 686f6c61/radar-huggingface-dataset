# GCSA-AiLab/Qwen4-35B-A3B-Uncensored-GGUF

## Resumen

Qwen4-35B-A3B-Uncensored-GGUF es la version cuantizada en formato GGUF del modelo Qwen4-35B-A3B-Uncensored, un modelo de lenguaje de arquitectura Mixture-of-Experts (MoE) publicado por GCSA-AiLab. Segun los metadatos del repositorio, el modelo cuenta con 55.518.065.792 parametros totales y una activacion de aproximadamente 3.000 millones por token (segun la nomenclatura "A3B"), lo que lo situa en la categoria de modelos MoE de gran tamano total pero bajo coste de inferencia por token.

El modelo esta pensado para generacion de texto conversacional en ingles y chino, y se distribuye bajo licencia Apache 2.0. La variante "Uncensored" indica que el autor ha eliminado o reducido las capas de rechazo del modelo base, algo relevante para desarrolladores que necesitan evaluar el comportamiento sin filtros de seguridad por defecto. El repositorio GGUF incluye tres niveles de cuantizacion (Q4_K_M, Q6_K y Q8_0), un modulo de vision opcional (mmproj) y un modulo MTP opcional.

La relevancia actual del modelo radica en su formato GGUF, que permite ejecutarlo en llama.cpp y en hardware de consumo, junto con el soporte de entrada de imagen a traves del modulo mmproj. No obstante, la informacion publicada es escasa: no hay benchmarks, no se detalla la composicion del dataset de entrenamiento ni el proceso de alineacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE), transformer (segun etiquetas del repo) |
| Parametros totales | 55.518.065.792 |
| Parametros activos | Aproximadamente 3.000 millones (segun nomenclatura "A3B"; no confirmado en la model card) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q4_K_M (32,1 GiB), Q6_K (38,5 GiB), Q8_0 (45,8 GiB); PLE IQ4_NL mencionado en la model card |
| Idiomas soportados | Ingles (en) y chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (21 shards por variante) |

## Arquitectura y entrenamiento

La model card etiqueta el modelo como Mixture-of-Experts con soporte nativo de tokenizer "qwen4exp", PLE IQ4_NL y HC en llama.cpp. El modelo base es GCSA-AiLab/Qwen4-35B-A3B-Uncensored, del que esta variante GGUF es una cuantizacion. Se menciona un modulo MTP (multi-token prediction) opcional que requiere el modelo principal, lo que sugiere soporte de decodificacion especulativa o prediccion multi-token, aunque la model card no detalla como se activa ni su impacto en rendimiento.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplico RLHF, DPO u otra tecnica de alineacion. Tampoco se documenta el proceso de "uncensoring" (que metodos se usaron para eliminar los rechazos). La model card solo indica que el modelo esta pensado para ejecutarse con una revision concreta de llama.cpp (commit d3178706c44cca43ac5f4c37b60715f9aa254938) y que se requiere soporte para el tokenizer nativo `qwen4exp`.

## Capacidades

- Generacion de texto conversacional en ingles y chino.
- Razonamiento y generacion de codigo (segun las etiquetas genericas de la familia Qwen, no confirmado con benchmarks).
- Entrada de imagen mediante el modulo `mmproj` opcional (vision multimodal).
- Prediccion multi-token mediante el modulo `mtp` opcional.
- Compatibilidad con endpoints (etiqueta `endpoints_compatible`).
- Comportamiento "uncensored": el autor ha reducido o eliminado los rechazos, lo que permite respuestas sin filtros de seguridad por defecto.
- No se documenta soporte explicito de tool calling ni de agentes multi-paso en la informacion disponible.

## Casos de uso

- Evaluacion de seguridad y red teaming: al ser una variante "uncensored", es adecuado para estudiar como responde el modelo a prompts sensibles y comparar su comportamiento con la version base alineada, util en investigacion de alineacion y robustez.
- Generacion de texto en ingles y chino: el modelo cubre dos idiomas con un mismo checkpoint, lo que simplifica despliegues bilingues en atencion al cliente o documentacion tecnica.
- Ejecucion local en hardware de consumo: las cuantizaciones Q4_K_M (32,1 GiB) y Q6_K (38,5 GiB) permiten ejecutar un MoE de 55.500 millones de parametros en GPUs de gama alta de consumo o en estaciones de trabajo, gracias a que solo se activan unos 3.000 millones de parametros por token.
- Analisis de imagenes con el modulo mmproj: para tareas de descripcion de imagenes, extraccion de texto o preguntas visuales, siempre que se descargue el modulo de vision y se use una build de llama.cpp compatible.
- Prototipado de aplicaciones conversacionales en llama.cpp: la model card proporciona comandos de ejemplo (`llama-completion`) con parametros concretos (`-c 4096 -b 256 -ub 128 -ctk f16 -ctv f16`), lo que facilita la integracion en pipelines de inferencia locales.
- Investigacion sobre decodificacion especulativa: el modulo MTP opcional permite experimentar con prediccion multi-token para reducir latencia en generacion autoregresiva.
- Despliegue en entornos con requisitos de privacidad: al ejecutarse localmente en GGUF, no requiere enviar datos a servicios externos, adecuado para entornos sanitarios, legales o industriales con datos sensibles.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye tablas de MMLU, HumanEval, GSM8K ni comparativas con otros modelos. Solo se enlaza una evaluacion en FP8 del modelo base (`README_EN.md` del repositorio GCSA-AiLab/Qwen4-35B-A3B-Uncensored), pero no se proporcionan cifras en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 32,1 GiB para Q4_K_M, 38,5 GiB para Q6_K y 45,8 GiB para Q8_0 (tamano de los pesos; hay que sumar overhead de contexto KV y buffers).
- GPU recomendadas: A100 80 GB, H100 80 GB o GPUs con 48 GB o mas para Q6_K y Q8_0. Para Q4_K_M, una RTX 4090 (24 GB) no es suficiente por si sola; se requeriria una configuracion multi-GPU o offload a CPU.
- Cabe en consumer GPU: no de forma completa en una RTX 4090 de 24 GB; si es viable con offload parcial a RAM usando `--load-mode mmap --lazy-mode on` y `-ngl` reducido, como muestran los ejemplos de la model card con `-ngl 0` (inferencia en CPU).
- Opciones de despliegue: llama.cpp (revision d3178706c44cca43ac5f4c37b60715f9aa254938 o posterior con soporte `qwen4exp`), `llama-completion` y `llama-server`. No se mencionan vLLM, Ollama ni TGI en la informacion disponible.
- Latencia y throughput estimados: no disponibles. La model card solo muestra un ejemplo de ejecucion en CPU con `-c 4096 -b 256 -ub 128 -n 128`, sin cifras de velocidad.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones detalladas de modelos comparables en la informacion proporcionada. La comparativa se limita a caracteristicas estructurales:

| Modelo | Parametros totales | Contexto | Licencia | Formato |
|---|---|---|---|---|
| Qwen4-35B-A3B-Uncensored-GGUF | 55.518.065.792 | No disponible | Apache 2.0 | GGUF |
| Qwen4-35B-A3B-Uncensored (base) | No disponible en la informacion | No disponible | Apache 2.0 | No disponible (FP8 mencionado) |
| Qwen4-35B-A3B-Uncensored-MLX | No disponible en la informacion | No disponible | Apache 2.0 | MLX |

No se conocen alternativas de la misma categoria con datos suficientes para una comparativa rigurosa; se indica "no disponible".

## Limitaciones y advertencias

- La variante "uncensored" elimina o reduce los rechazos de seguridad, lo que incrementa el riesgo de generar contenido danino, sesgado o ilegal. No es adecuada para despliegues en produccion orientados al publico sin capas de moderacion adicionales.
- Riesgo de alucinacion no cuantificado: no hay benchmarks ni evaluaciones publicadas.
- Soporte linguistico limitado a ingles y chino; no se garantiza un buen rendimiento en castellano ni en otros idiomas.
- Longitud de contexto no documentada; los ejemplos de la model card usan `-c 4096`, pero no se confirma cual es el maximo soportado.
- Requiere una revision concreta de llama.cpp con soporte `qwen4exp`, PLE IQ4_NL y HC; builds antiguas o sin esas caracteristicas no cargaran el modelo correctamente.
- El repositorio ocupa 101,9 GB y cada variante se reparte en 21 shards; es necesario descargar todos los shards de una variante en el mismo directorio y cargar el primero.
- La licencia Apache 2.0 permite uso comercial, pero el comportamiento "uncensored" puede entrar en conflicto con politicas de uso aceptable de plataformas de despliegue.
- No se documenta el proceso de cuantizacion ni se ofrecen metricas de degradacion por cuantizacion (Q4_K_M frente a Q8_0).
- El modulo MTP y el modulo mmproj son opcionales y requieren descargas adicionales; su compatibilidad con todas las builds de llama.cpp no esta garantizada.

## Enlaces

- Repositorio Hugging Face (GGUF): https://huggingface.co/GCSA-AiLab/Qwen4-35B-A3B-Uncensored-GGUF
- Modelo base: https://huggingface.co/GCSA-AiLab/Qwen4-35B-A3B-Uncensored
- Evaluacion FP8 del modelo base: https://huggingface.co/GCSA-AiLab/Qwen4-35B-A3B-Uncensored/blob/main/README_EN.md
- Variante MLX: https://huggingface.co/GCSA-AiLab/Qwen4-35B-A3B-Uncensored-MLX
- README en chino simplificado: https://huggingface.co/GCSA-AiLab/Qwen4-35B-A3B-Uncensored-GGUF/blob/main/README_zh.md
- README en chino tradicional: https://huggingface.co/GCSA-AiLab/Qwen4-35B-A3B-Uncensored-GGUF/blob/main/README_zh_Hant.md
- Detalles de conversion: https://huggingface.co/GCSA-AiLab/Qwen4-35B-A3B-Uncensored-GGUF/blob/main/PROVENANCE.json
- Checksums: https://huggingface.co/GCSA-AiLab/Qwen4-35B-A3B-Uncensored-GGUF/blob/main/SHA256SUMS.json
- Licencia: https://huggingface.co/GCSA-AiLab/Qwen4-35B-A3B-Uncensored-GGUF/blob/main/LICENSE
- Directorio de la variante Q4_K_M: https://huggingface.co/GCSA-AiLab/Qwen4-35B-A3B-Uncensored-GGUF/tree/main/Q4_K_M
- Directorio de la variante Q6_K: https://huggingface.co/GCSA-AiLab/Qwen4-35B-A3B-Uncensored-GGUF/tree/main/Q6_K
- Directorio de la variante Q8_0: https://huggingface.co/GCSA-AiLab/Qwen4-35B-A3B-Uncensored-GGUF/tree/main/Q8_0
- Modulo de vision (mmproj): https://huggingface.co/GCSA-AiLab/Qwen4-35B-A3B-Uncensored-GGUF/tree/main/mmproj
- Modulo MTP: https://huggingface.co/GCSA-AiLab/Qwen4-35B-A3B-Uncensored-GGUF/tree/main/mtp
- llama.cpp (revision de referencia): https://github.com/ggml-org/llama.cpp/tree/d3178706c44cca43ac5f4c37b60715f9aa254938
