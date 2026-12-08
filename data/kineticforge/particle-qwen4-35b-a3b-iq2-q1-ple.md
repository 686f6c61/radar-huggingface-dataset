# kineticforge/Particle-Qwen4-35B-A3B-IQ2-Q1-PLE

## Resumen

Particle-Qwen4-35B-A3B-IQ2-Q1-PLE es una cuantizacion experimental del modelo Qwen4-35B-A3B de Alibaba Qwen, publicada por el usuario kineticforge bajo licencia Apache 2.0. No se trata de un modelo nuevo ni de un ajuste fino: el autor mantiene intacto el cuerpo IQ2_M publicado por Unsloth y sustituye unicamente la tabla de embeddings por capa (per-layer token embedding, PLE) por una version comprimida en formato Q1_0 de llama.cpp, reduciendo esa tabla de 11,52 GB a 2,88 GB. El resultado es un paquete de 17,97 GB en disco que, segun el autor, ocupa un 49 % menos que una cuantizacion Q4 publica equivalente.

El modelo base es un Mixture-of-Experts (MoE) de la familia Qwen4 con 35B de parametros nominales y 3B activos por token, aunque el repositorio declara 20.480.458.752 parametros reales en safetensors. La propuesta es relevante para quienes quieren ejecutar un MoE de esta clase en una GPU de consumo con 32 GB de VRAM (el autor cita una RTX 5090 con unos 17 GiB de pico) manteniendo una ventana de contexto de 65.536 tokens configurada. La model card advierte que el texto y las pruebas se hicieron solo en Linux con CUDA, y que vision, tool use, MLX y el ajuste en Mac de 16 GiB quedan sin verificar.

Es, por tanto, una ficha de una cuantizacion, no de un modelo fundacional: las capacidades reales dependen del Qwen4-35B-A3B original, y los benchmarks publicados son comparativas entre cuantizaciones del mismo modelo, no frente a otros modelos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE) transformer, base Qwen4-35B-A3B |
| Parametros totales | 20.480.458.752 (dato del repo en safetensors); nominal 35B segun nombre del modelo base |
| Parametros activos | 3B (segun denominacion A3B del modelo base) |
| Longitud de contexto | 65.536 tokens configurados en las pruebas del autor |
| Tipos de cuantizacion | Cuerpo IQ2_M (Unsloth) + tabla PLE en Q1_0; repo de 2,9 GB |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer con arquitectura Mixture-of-Experts: 35B de parametros totales con unos 3B activos por token, lo que reduce el coste de computo por token frente a un denso del mismo tamano. Una particularidad relevante es que incorpora una tabla de embeddings por capa (PLE) separada, que en el modelo original ocupa 11,52 GB. Esta cuantizacion no entrena ni modifica el cuerpo del modelo: conserva byte a byte el IQ2_M de Unsloth y solo reemplaza esa tabla PLE por una version Q1_0 de 2,88 GB, cargada en llama.cpp mediante el flag `--ple`.

No hay datos en la informacion disponible sobre el numero de tokens de entrenamiento, la composicion del dataset ni si el modelo base uso RLHF o DPO. La model card menciona que el modelo base incluye un cabezal de draft integrado (draft head MTP) que puede activarse con `--spec-type draft-mtp --spec-draft-n-max 3` para decodificacion especulativa, y que el chat template admite parametros de esfuerzo de razonamiento (`reasoning_effort`, `preserve_thinking`). Toda la informacion tecnica de esta ficha proviene de la model card del autor, que declara haber sido generada por un agente de IA a partir de resultados registrados.

## Capacidades

- Generacion de texto conversacional multi-turno, validada en llama.cpp sobre Linux con CUDA.
- Razonamiento y conocimiento general, medido con MMLU-Pro en dos paneles de 50 preguntas.
- Seguimiento de instrucciones estrictas, medido con IFEval (40/50 en el conjunto de prueba del autor).
- Generacion de codigo Python, medida con LiveCodeBench (25/50).
- Modo de razonamiento configurable mediante el chat template (`reasoning_effort` en high y `preserve_thinking`), heredado del modelo base.
- Decodificacion especulativa opcional con el cabezal draft MTP integrado.
- Vision, tool calling y function calling: no verificados en esta build segun el autor.
- Capacidades multilingues: no disponibles en la informacion proporcionada.

## Casos de uso

- Chat local en GPU de consumo: el paquete de 17,97 GB y un pico de unos 17 GiB de VRAM permiten ejecutar un MoE de 35B en una RTX 5090 con contexto de 65.536 tokens, algo inviable con cuantizaciones Q4 de 35 GB en el mismo hardware.
- Asistencia de codigo en local: con 25/50 en LiveCodeBench y soporte de contexto largo, sirve para autocompletado, explicacion y refactorizacion de Python en un entorno sin conexion, aceptando que el autor observo que 21 de 50 respuestas agotaron el limite de 10.000 tokens.
- Procesamiento de documentos extensos: los 65.536 tokens de contexto permiten resumir o extraer informacion de contratos, informes o transcripciones largas en una sola pasada.
- Razonamiento con esfuerzo configurable: el parametro `reasoning_effort` del chat template permite subir el presupuesto de razonamiento para tareas analiticas y bajarlo para respuestas rapidas, reutilizando el mismo servidor.
- Servidor compatible con OpenAI: llama-server expone `/v1`, de modo que clientes y frameworks que hablan la API de OpenAI pueden apuntar a `http://127.0.0.1:8080/v1` sin cambios de codigo.
- Experimentacion con decodificacion especulativa: el cabezal draft MTP permite medir ganancias de velocidad en entornos de investigacion sobre inferencia eficiente.
- Despliegue con presupuesto de VRAM ajustado: para equipos con 24 GB de VRAM que no pueden asumir los 24,8 GiB de pico de un Q4_K_M, esta build ofrece una alternativa con menor huella, a costa de algo de calidad.

## Benchmarks y rendimiento

Datos publicados por el autor, comparando cuantizaciones del mismo modelo base con las mismas preguntas por fila:

| Prueba | Particle | Q4 publico | Otra cuantizacion publica |
|---|---:|---:|---:|
| MMLU-Pro, primeras 50 preguntas | 38/50 | 39/50 | IQ2_M: 40/50 |
| MMLU-Pro, otras 50 preguntas | 46/50 | 42/50 | IQ1_S: 44/50 |
| IFEval, 50 prompts estrictos | 40/50 | 38/50 | IQ1_S: 39/50 |
| LiveCodeBench, 50 problemas Python | 25/50 | 27/50 | IQ1_S: 22/50 |

El autor advierte que las diferencias pequenas son inciertas (una sola semilla por panel) y que Q4 respondio correctamente antes en ambos paneles de MMLU-Pro. En el segundo panel, Particle tardo 4,43 s por respuesta correcta frente a 6,17 s de IQ1_S, usando unos 5 GiB mas de VRAM. En LiveCodeBench, 21 de 50 respuestas de Particle alcanzaron el limite de 10.000 tokens, frente a 16 de Q4 y 25 de IQ1_S.

Perfil de recursos declarado por el autor:

| Opcion | Disco | VRAM pico |
|---|---:|---:|
| Particle | 17,97 GB | 17,0 GiB |
| IQ1_S publico | 21,27 GB | 12,0 GiB |
| Q4_K_M publico | 35,18 GB | 24,8 GiB |

No se han publicado resultados de benchmarks frente a otros modelos en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: unos 17,0 GiB de pico medidos en una RTX 5090 con contexto de 65.536 tokens y los ajustes de la model card; el uso real depende de la configuracion y de otros programas en la GPU.
- GPU recomendadas: RTX 5090 (32 GB) es el hardware validado por el autor. Por encima, A100 o H100 no estan documentadas para esta build.
- GPU de consumo: cabe en tarjetas de 24 GB solo si se reduce contexto o se mueve la tabla PLE a CPU con `-ot per_layer_token_embd=CPU`, opcion que el autor usa en su comando de referencia. El ajuste en Mac de 16 GiB queda sin verificar.
- Despliegue: llama.cpp build b12977 con CUDA en Linux, mediante `llama-server`. No se documentan vLLM, TGI, Ollama ni MLX para esta build.
- Almacenamiento: requiere descargar el shard IQ2_M de Unsloth (15,09 GB) y la tabla PLE de este repo (2,88 GB), con verificacion de sumas SHA256.
- Throughput y latencia: el autor reporta 4,43 s por respuesta correcta en MMLU-Pro (segundo panel) como referencia comparativa; no hay cifras de tokens por segundo publicadas.

## Comparativa con modelos similares

Comparativa entre cuantizaciones del mismo Qwen4-35B-A3B, segun datos del autor:

| Criterio | Particle (IQ2_M + PLE Q1_0) | IQ1_S publico | Q4_K_M publico |
|---|---|---|---|
| Disco | 17,97 GB | 21,27 GB | 35,18 GB |
| VRAM pico | 17,0 GiB | 12,0 GiB | 24,8 GiB |
| MMLU-Pro (panel 1) | 38/50 | 44/50 | 39/50 |
| MMLU-Pro (panel 2) | 46/50 | 44/50 | 42/50 |
| IFEval | 40/50 | 39/50 | 38/50 |
| LiveCodeBench | 25/50 | 22/50 | 27/50 |
| Licencia | Apache 2.0 | Apache 2.0 (base) | Apache 2.0 (base) |

Frente a otros modelos de la misma categoria (MoE de 30-40B con 3B activos), no hay datos de benchmarks en la informacion disponible para establecer una comparacion fiable.

## Limitaciones y advertencias

- Es una cuantizacion de 2 bits: la perdida de calidad frente al modelo original no esta cuantificada y los benchmarks publicados usan muestras de 50 preguntas con una sola semilla, por lo que las diferencias de pocos puntos no son concluyentes.
- El autor no verifico vision, tool use ni function calling en esta build; no deben asumirse operativos en produccion.
- Solo se valido texto en Linux con CUDA y llama.cpp b12977; MLX, Ollama, vLLM y el ajuste en Mac de 16 GiB no estan probados.
- El limite de generacion de 10.000 tokens afecto al 42 % de las respuestas de LiveCodeBench, lo que sugiere respuestas largas o divagaciones en tareas de codigo.
- Riesgo de alucinacion inherente a los modelos de lenguaje, no mitigado por la cuantizacion.
- Sesgos conocidos del modelo base: no documentados en la informacion disponible.
- Idiomas soportados: no disponibles; no se debe asumir un rendimiento multilingue sin evaluacion propia.
- La licencia Apache 2.0 permite uso comercial, pero se heredan las condiciones del modelo base Qwen4-35B-A3B y del cuerpo IQ2_M de Unsloth; conviene revisar los avisos de atribucion incluidos en el repo.
- La model card y el informe de benchmarks fueron generados por un agente de IA, lo que exige tratar las cifras con cautela adicional.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/kineticforge/Particle-Qwen4-35B-A3B-IQ2-Q1-PLE
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Cuantizaciones GGUF de Unsloth: https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF
- Release de llama.cpp b12977: https://github.com/ggml-org/llama.cpp/releases/tag/b12977
- Repositorio de llama.cpp: https://github.com/ggml-org/llama.cpp
- Documentacion de la CLI de Hugging Face: https://huggingface.co/docs/huggingface_hub/en/guides/cli
- Informe de benchmarks del autor: BENCHMARKS.md (incluido en el repositorio)
- Resumen divulgativo del autor: SOCIAL.md (incluido en el repositorio)
