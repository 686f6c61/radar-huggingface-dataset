# Egzakta/Kvark-Sparkle-1.5-27B

## Resumen

Kvark-Sparkle-1.5-27B es un ajuste fino (fine-tune) del modelo Qwen/Qwen3.8-27B desarrollado por Egzakta AI Lab, orientado a razonamiento eficiente, soporte de lenguas balcanicas y cargas de trabajo agenticas. Se distribuye bajo licencia Apache 2.0 y conserva intactos tanto el codificador visual como la cabeza de decodificacion especulativa MTP (multi-token prediction) del modelo base, lo que permite acelerar la inferencia sin sacrificar capacidades multimodales.

El modelo parte de una arquitectura transformer de 27.781 millones de parametros (aproximadamente 27,8B) con pipeline image-text-to-text, es decir, admite entradas de imagen y texto. Su propuesta principal es reducir el consumo de tokens de razonamiento (un 31,0% en suites publicas y un 44,9% en seis lenguas balcanicas) manteniendo la precision agregada (83,5% frente a 83,4% del base), ademas de mejorar tareas especificas de recuperacion documental balcanica y de agentes de codigo.

Es relevante ahora porque combina tres demandas actuales: eficiencia en el coste de razonamiento, cobertura de idiomas de bajos recursos (serbio, croata, bosnio, bulgaro, esloveno y macedonio) y capacidad agentica con tool calling, todo ello sobre pesos abiertos y una licencia permisiva que facilita su adopcion comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text) derivado de Qwen3.8, con cabeza MTP de decodificacion especulativa |
| Parametros totales | 27.781.427.952 (aproximadamente 27,8B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 131.072 tokens (configuracion recomendada en vLLM `--max-model-len 131072`) |
| Tipos de cuantizacion | BF16, FP8, GGUF (desde `Q8_0` hasta `IQ4_XS`) |
| Idiomas soportados | en, sr, hr, bs, bg, sl, mk |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (BF16), FP8 y GGUF |

## Arquitectura y entrenamiento

El modelo es un fine-tune del Qwen3.8-27B, un transformer multimodal que integra un codificador visual para entradas de imagen y texto. La innovacion tecnica mas destacada es la conservacion de la cabeza MTP (multi-token prediction) del modelo base, que actua como mecanismo de decodificacion especulativa: en la configuracion de vLLM se emplea `{"method":"mtp","num_speculative_tokens":3}`, y en llama.cpp el equivalente `--spec-type draft-mtp --spec-draft-n-max 3`. Esto permite generar varios tokens por paso de verificacion y reducir la latencia.

El autor no detalla en la informacion disponible el numero de tokens de entrenamiento, la composicion exacta del dataset ni si se emplearon tecnicas de RLHF o DPO. Si se explicita que el ajuste se centra en razonamiento eficiente, lenguas balcanicas, RAG agentico y agentes de codigo, y que se elimino la regla de parada de prompt personalizada que tenia la version anterior (Kvark-Sparkle-1.1-27B), de modo que los pesos se comportan como pesos estandar. El modelo conserva el modo de pensamiento (thinking) activado por defecto, con etiquetas think, y permite desactivarlo mediante `enable_thinking: False`.

## Capacidades

- Generacion de texto y razonamiento multi-paso con modo de pensamiento (thinking) activable o desactivable.
- Razonamiento matematico y cientifico de nivel avanzado (resultados altos en AIME 2026 y GPQA Diamond).
- Generacion y resolucion de codigo, incluyendo tareas de agentes de codigo multi-turno (LiveCodeBench, SWE-style).
- Capacidades multimodales de imagen a texto (pipeline image-text-to-text, codificador visual intacto).
- Soporte de tool calling / function calling mediante `--enable-auto-tool-choice --tool-call-parser qwen3_coder` en vLLM.
- Capacidades agenticas y RAG agentico, con abstencion en consultas no respondibles (100% de abstencion declarada en el benchmark de RAG balcanico).
- Multilingue con foco en seis lenguas balcanicas ademas del ingles.
- Decodificacion especulativa MTP integrada para acelerar la generacion.
- Razonamiento eficiente: menor numero de tokens de pensamiento manteniendo precision.

## Casos de uso

- Atencion al cliente en lenguas balcanicas: el modelo puede gestionar conversaciones multi-turno en serbio, croata, bosnio, bulgaro, esloveno y macedonio con contexto de hasta 131.072 tokens, lo que permite incorporar historiales largos y documentacion de producto sin truncar.
- RAG documental sobre corpus balcanicos: con una mejora declarada de 18,9 puntos porcentuales en recuperacion documental balcanica y 100% de abstencion ante preguntas sin respuesta, es adecuado para asistentes internos que deben citar fuentes y evitar alucinaciones.
- Agentes de codigo en produccion: soporta tool calling y resolucion multi-turno de tareas de ingenieria (mejora declarada de 9,4 puntos porcentuales en resoluciones de agentes de codigo), integrable en pipelines de CI/CD o entornos de desarrollo asistido.
- Asistencia matematica y cientifica: sus resultados en AIME 2026 (93,3%) y GPQA Diamond (89,1%) lo hacen util para tutoria, verificacion de derivaciones y resolucion de problemas de nivel avanzado.
- Procesamiento de documentos con imagenes: al conservar el codificador visual, puede extraer y razonar sobre informacion de capturas, formularios escaneados o diagramas combinados con texto.
- Despliegue en hardware de consumo: la variante GGUF (`Q4_K_M` o `IQ4_XS`) permite ejecutarlo con llama.cpp, Ollama o LM Studio en equipos con VRAM limitada, habilitando prototipos locales sin GPU de datacenter.
- Servicio de inferencia de alto rendimiento: la variante FP8 con MTP=3 en vLLM o SGLang ofrece una ruta de produccion con menor coste por token gracias a la reduccion de tokens de razonamiento (31,0% en suites publicas).

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados de forma independiente), medidos en FP8 con MTP=3, pensamiento activo, temperatura 1.0, top_p 0.95, top_k 20 y limite de 65.536 tokens de completion:

| Benchmark | Metrica | Resultado |
|---|---|---|
| GPQA Diamond | Accuracy (4 semillas, FP8, MTP=3) | 89,1 |
| LiveCodeBench | pass@1 (v6, 150 mas recientes, FP8, MTP=3) | 86,7 |
| IFEval | Accuracy estricta de prompt (FP8, MTP=3) | 90,8 |
| MMLU-Pro | Accuracy (subconjunto de 980 items, FP8, MTP=3) | 83,4 |
| AIME 2026 | Accuracy (4 semillas, FP8, MTP=3) | 93,3 |
| FRAMES | Accuracy con juez dual-LLM (821 items compartidos, FP8, MTP=3) | 69,8 |

Comparaciones declaradas frente a Qwen3.8-27B bajo el mismo servicio FP8 con MTP=3:

| Metrica | Kvark-Sparkle-1.5-27B | Qwen3.8-27B |
|---|---|---|
| RAG documental balcanico (132 casos) | 86,4% | 67,4% |
| Abstencion en consultas no respondibles | 100% | no disponible |
| Resolucion de agentes de codigo multi-turno (64 ejecuciones) | 43,8% | 34,4% |
| Precision agrupada en suites publicas (3.656 items emparejados) | 83,5% | 83,4% |
| Reduccion de tokens de razonamiento (suites publicas) | -31,0% | referencia |
| Reduccion de tokens de razonamiento (8.250 items balcanicos, 6 idiomas) | -44,9% | referencia |
| Truncamientos a 64k tokens | 41 | 87 (reduccion del 53%) |

## Requisitos de hardware

- VRAM estimada para BF16: aproximadamente 55,6 GB de pesos, por lo que requiere una GPU de 80 GB (A100 80GB, H100 80GB) o varias GPUs con sharding.
- VRAM estimada para FP8: 30,9 GB de pesos; el autor recomienda una GPU de 48 GB o superior (por ejemplo, L40S 48GB, A6000 48GB, A100 80GB).
- VRAM estimada para GGUF: entre 15,5 GB (`IQ4_XS`) y 29,1 GB (`Q8_0`); la variante `Q4_K_M` es la recomendada para llama.cpp.
- GPU de consumo: las variantes GGUF de 4 a 8 bits caben en GPUs consumer de 24 GB (RTX 3090, RTX 4090) y, en cuantizaciones agresivas, en tarjetas de 16 GB con contexto reducido.
- Opciones de despliegue: vLLM (recomendado, con `--kv-cache-dtype fp8` y MTP=3), SGLang, llama.cpp / llama-server, Ollama, LM Studio y Transformers con `AutoModelForImageTextToText`.
- Latencia y throughput: no se publican cifras concretas de latencia o tokens por segundo en la informacion disponible; el autor declara una reduccion del 31,0% en tokens de razonamiento y un 53% menos de truncamientos a 64k, lo que se traduce en menor coste computacional por consulta.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Enfoque | Disponibilidad |
|---|---|---|---|---|---|
| Kvark-Sparkle-1.5-27B | 27,8B | 131.072 tokens | Apache 2.0 | Razonamiento eficiente, balcanico, agentico, multimodal | HF (BF16, FP8, GGUF) |
| Qwen/Qwen3.8-27B (base) | 27,8B | no disponible | no disponible en la informacion | Modelo generalista multimodal | HF |
| Kvark-Sparkle-1.1-27B (version previa) | 27B (aproximado) | no disponible | Apache 2.0 (segun repositorio) | Version anterior con regla de parada personalizada | HF |

La comparacion con modelos de otros laboratorios del mismo tamano o categoria no esta disponible en la informacion proporcionada. El autor unicamente ofrece comparaciones directas frente a Qwen3.8-27B y frente a su version anterior Kvark-Sparkle-1.1-27B.

## Limitaciones y advertencias

- Los resultados de benchmarks son declarados por el autor y estan marcados como no verificados (`verified: false`); deben interpretarse con cautela hasta que existan evaluaciones independientes.
- El modelo tiene cero descargas y un unico like en el momento de la ficha, por lo que la validacion por parte de la comunidad es practicamente inexistente.
- La cobertura linguistica se limita a ingles y seis lenguas balcanicas; el rendimiento en castellano u otros idiomas no esta documentado.
- Persiste el riesgo de alucinacion inherente a los modelos generativos, aunque el autor declara un 100% de abstencion en el benchmark de RAG balcanico; esta cifra no debe extrapolarse a dominios no evaluados.
- El modo de pensamiento esta activado por defecto y consume tokens adicionales; es necesario configurar `enable_thinking: False` para respuestas directas.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base Qwen3.8-27B puede tener condiciones adicionales que conviene revisar antes de un despliegue en produccion.
- No se detalla la composicion del dataset de entrenamiento ni si se aplicaron tecnicas de alineacion (RLHF/DPO), lo que dificulta evaluar sesgos potenciales.
- El rendimiento depende de la configuracion de decodificacion especulativa (MTP=3) y del backend; desviarse de la configuracion recomendada puede alterar los resultados declarados.

## Enlaces

- Modelo en Hugging Face (BF16): https://huggingface.co/Egzakta/Kvark-Sparkle-1.5-27B
- Variante FP8: https://huggingface.co/Egzakta/Kvark-Sparkle-1.5-27B-FP8
- Variante GGUF: https://huggingface.co/Egzakta/Kvark-Sparkle-1.5-27B-GGUF
- Version previa: https://huggingface.co/Egzakta/Kvark-Sparkle-1.1-27B
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Sitio del autor (Egzakta AI Lab): https://egzakta.com
