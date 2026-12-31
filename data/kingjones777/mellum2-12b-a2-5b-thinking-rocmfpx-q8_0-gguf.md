# kingjones777/Mellum2-12B-A2.5B-Thinking-ROCmFPX-Q8_0-GGUF

## Resumen

Mellum2-12B-A2.5B-Thinking-ROCmFPX-Q8_0-GGUF es una cuantizacion en 8 bits (formato ROCmFPX) del modelo MoE JetBrains/Mellum2-12B-A2.5B-Thinking, creada por el usuario kingjones777 para GPU AMD gfx1151 (Ryzen AI MAX+ 395 / Strix Halo). El modelo base es un transformer de mezcla de expertos orientado a generacion y completado de codigo, con 12.149.923.072 parametros totales y unos 2.500 millones activos por token segun la nomenclatura A2.5B.

La ficha resulta relevante para desarrolladores que despliegan modelos de codigo en hardware AMD integrado: el autor reporta 75,72 tok/s de decodificacion con 11,70 GiB de peso en una unica Ryzen AI MAX+ 395, una cifra que hace viable la inferencia local de un modelo de 12B en un dispositivo tipo portatil o mini-PC. El artefacto no es cargable con llama.cpp estandar: requiere tanto el soporte de la arquitectura Mellum (PR #23966, sin fusionar en upstream) como los tipos de tensor ROCmFP4/ROCmFPX, disponibles solo en el fork kingjones30/ROCmFPX.

La cuantizacion se realizo desde un GGUF BF16 de 24.311.969.856 bytes verificado byte a byte contra el blob original, con 8,27 bits por peso de media. El autor advierte explicitamente de que no se han medido perplejidad, calidad frente al original, contexto largo ni tool calling.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (arquitectura Mellum; detalles de capas y numero de expertos no disponibles) |
| Parametros totales | 12.149.923.072 |
| Parametros activos | ~2.500 millones (inferido de la denominacion A2.5B; no confirmado en la model card) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q8_0_ROCMFPX (ftype 111), 8,27 bpw de media; expertos y atencion en ROCmFPX 8 bits (8,25 bpw), embeddings y cabeza de salida en Q8_0 (8,5 bpw), routers, normas y escalas en FP32 |
| Idiomas soportados | en |
| Licencia | Apache 2.0 (heredada del modelo base) |
| Formato de pesos | GGUF (11,70 GiB / 12.560.021.568 bytes) |

## Arquitectura y entrenamiento

El modelo base es una arquitectura transformer de mezcla de expertos denominada Mellum, que en la nomenclatura del autor corresponde a 12B de parametros totales con unos 2,5B activos. La model card de esta cuantizacion no detalla numero de capas, dimension oculta, numero de expertos ni funcion de enrutamiento; tampoco documenta el corpus de entrenamiento, el numero de tokens vistos ni si se aplico RLHF, DPO u otro ajuste posterior. El sufijo Thinking indica que el modelo genera trazas de razonamiento delimitadas por etiquetas think antes de la respuesta final.

La innovacion relevante de este repositorio no esta en el entrenamiento sino en la cuantizacion: los tensores de expertos y atencion se almacenan en un tipo de 8 bits propio de ROCmFPX (Q8_0_ROCMFPX, identificador 111 en GGUF), manteniendo routers, normas y escalas en FP32 para no degradar el enrutamiento entre expertos. El autor indica que Mellum2 carece de cabeza MTP (multi-token prediction), por lo que la variante AGENT de 8 bits, que conserva mas tensores en Q8_0 puro, no aporta ventaja medible aqui (74,41 tok/s frente a 75,72 tok/s).

## Capacidades

- Generacion de texto y razonamiento en un unico turno, con trazas de pensamiento previas a la respuesta (etiquetas think).
- Completado y generacion de codigo, segun los tags del repositorio (code, code-completion).
- Conversacion multi-turno declarada mediante el tag conversational, aunque el autor no ha evaluado calidad conversacional.
- Aritmetica basica verificada: 17x23 devuelve 391 y el numero de dias de 2024 devuelve 366.
- Conocimiento factual memorizado de verificacion rapida (capital de Japon: Tokyo).
- Soporte de tool calling / function calling: no evaluado y no confirmado en la model card.
- Capacidades de agente y razonamiento multi-paso: no evaluadas.
- Multilingue: solo ingles declarado; sin capacidades documentadas en castellano.
- Vision, audio o multimodalidad: no disponibles.

## Casos de uso

- Autocompletado de codigo en IDE sobre portatil con GPU AMD integrada: el modelo ocupa 11,70 GiB y decodifica a 75,72 tok/s en una Ryzen AI MAX+ 395, lo que permite servir peticiones de completado cortas de forma local sin GPU dedicada.
- Asistente de refactorizacion local en entornos con requisitos de privacidad: al ejecutarse integramente en el dispositivo, el codigo no sale de la maquina, condicion relevante en entornos con datos propietarios.
- Generacion rapida de script o esqueleto en CLI: el tag code-completion y la latencia de decodificacion hacen adecuado un flujo de preguntas cortas con respuesta de una o dos funciones.
- Verificacion de entorno de cuantizacion ROCmFPX en CI o laboratorio: el repositorio sirve como caso de prueba de que la combinacion fork + gfx1151 compila sin errores y carga tensores mellum en ROCmFP4, tal como documento el autor el 27 de agosto de 2026.
- Comparacion de variantes de cuantizacion en el mismo hardware: el autor publica 4-bit (6,49 GiB, 104,99 tok/s), 8-bit plano (11,70 GiB, 75,72 tok/s) y 8-bit AGENT (11,88 GiB, 74,41 tok/s), una matriz util para decidir el compromiso entre memoria y velocidad.
- Razonamiento previo a respuesta en tareas de codigo que requieren planificacion: el modo thinking permite obtener el plan intermedio (etiquetas think) y consumir solo la respuesta final en la aplicacion, siempre que se configure un presupuesto de tokens suficiente.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. El autor solo publica dos mediciones en Ryzen AI MAX+ 395 (gfx1151, ROCm 7.2.4), mediana de 3 ejecuciones con warm-up descartado:

| Variante | ftype | Tamano | bpw | Decodificacion (mediana) | Rango |
|---|---|---|---|---|---|
| 4-bit COHERENT | 102 | 6,49 GiB | 4,59 | 104,99 tok/s | 104,96 - 105,73 |
| 8-bit AGENT | 115 | 11,88 GiB | 8,39 | 74,41 tok/s | 74,36 - 74,42 |
| 8-bit plano (este repo) | 111 | 11,70 GiB | 8,27 | 75,72 tok/s | 75,72 - 75,73 |

Comprobaciones de correccion del autor: 17x23 = 391, capital de Japon = Tokyo, dias de 2024 = 366, con presupuesto de 1024 tokens. El autor advierte de que un presupuesto pequeno provoca respuestas vacias porque el modelo consume todos los tokens dentro de las etiquetas think.

## Requisitos de hardware

- VRAM estimada: unos 11,70 GiB solo para pesos; con cache KV y buffers de llama-server el consumo real supera esa cifra y depende del contexto configurado (no cuantificado por el autor).
- GPU objetivo: AMD gfx1151 (Ryzen AI MAX+ 395 / Strix Halo), unica plataforma verificada por el autor.
- GPU dedicadas tipo A100, H100 o RTX 4090: no verificadas; el fork ROCmFPX esta orientado a HIP/ROCm y se compila con -DGGML_HIP=ON -DGPU_TARGETS=gfx1151.
- Cabida en GPU de consumo: depende de la memoria unificada disponible; 11,70 GiB no cabe en tarjetas de 8 o 12 GB con margen para cache KV.
- Despliegue: unicamente llama-server compilado desde el fork kingjones30/ROCmFPX (rama main), que anade la arquitectura mellum sobre la base de charlie12345/ROCmFPX. vLLM, TGI y Ollama no soportan estos tipos de tensor.
- Comando de compilacion documentado: clonar el fork, cmake -B build -DGGML_HIP=ON -DGPU_TARGETS=gfx1151 -DGGML_NATIVE=ON -DCMAKE_BUILD_TYPE=Release y compilar el target llama-server.
- Latencia y throughput: 75,72 tok/s de decodificacion en Ryzen AI MAX+ 395; el tiempo a primer token no se ha publicado.
- Alternativa mas rapida y ligera: la variante 4-bit del mismo autor, con 6,49 GiB y 104,99 tok/s.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento medido | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Mellum2-12B-A2.5B-Thinking ROCmFPX Q8_0 (este) | 12,15B totales / ~2,5B activos | no disponible | 75,72 tok/s en gfx1151 | Apache 2.0 | GGUF ROCmFPX; requiere fork |
| Mellum2-12B-A2.5B-Thinking ROCmFP4 (kingjones777) | 12,15B / ~2,5B activos | no disponible | 104,99 tok/s, 6,49 GiB | Apache 2.0 | GGUF ROCmFP4; requiere fork |
| Mellum2-12B-A2.5B-Thinking ROCmFPX Q8_0 AGENT (kingjones777) | 12,15B / ~2,5B activos | no disponible | 74,41 tok/s, 11,88 GiB | Apache 2.0 | GGUF ROCmFPX; requiere fork |
| JetBrains/Mellum2-12B-A2.5B-Thinking (base) | 12,15B / ~2,5B activos | no disponible | no disponible | Apache 2.0 | pesos originales; arquitectura no fusionada en llama.cpp |

No se dispone de datos para comparar frente a modelos de codigo de tamano equivalente (por ejemplo familias Qwen-Coder o Code Llama) porque la informacion proporcionada no incluye benchmarks ni mediciones de esos modelos.

## Limitaciones y advertencias

- Incompatibilidad critica: llama.cpp estandar no carga el archivo (error invalid ggml type 103) porque la arquitectura Mellum no esta fusionada en upstream (PR #23966 abierto) y los tipos ROCmFPX/ROCmFP4 solo existen en forks. Ignorar los comandos de uso autogenerados por Hugging Face.
- Plataforma verificada unica: gfx1151 con ROCm 7.2.4. No hay evidencia de funcionamiento en GPU NVIDIA, en otros objetivos HIP ni en CPU.
- Sin mediciones de calidad: el autor no ha ejecutado perplejidad ni comparacion A/B contra el modelo BF16 de origen; las comprobaciones publicadas son prompt de hechos memorizados, insuficientes para certificar calidad.
- Sin evaluacion de contexto largo ni de tool calling, por lo que no se recomienda usar esta cuantizacion en produccion agentica sin validacion propia.
- Riesgo de alucinacion no cuantificado, comun a modelos de 12B y agravado por la ausencia de perplejidad comparable.
- Modo thinking: con presupuesto de tokens escaso el modelo puede consumirlo todo dentro de las etiquetas think y devolver contenido vacio; el autor recomienda 1024 tokens como minimo en sus pruebas.
- Idioma: solo ingles declarado; rendimiento en castellano no documentado.
- Licencia Apache 2.0, permisiva para uso comercial, pero heredada del modelo base: revisar los terminos de JetBrains/Mellum2-12B-A2.5B-Thinking y atribuir correctamente a sus autores.
- Repositorio de terceros: la cuantizacion la mantiene un usuario individual (239 descargas, 0 likes en el momento de la consulta); el soporte depende de un fork comunitario, no de una version oficial.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/kingjones777/Mellum2-12B-A2.5B-Thinking-ROCmFPX-Q8_0-GGUF
- Modelo base: https://huggingface.co/JetBrains/Mellum2-12B-A2.5B-Thinking
- Variante 4-bit: https://huggingface.co/kingjones777/Mellum2-12B-A2.5B-Thinking-ROCmFP4-GGUF
- Variante 8-bit AGENT: https://huggingface.co/kingjones777/Mellum2-12B-A2.5B-Thinking-ROCmFPX-Q8_0-AGENT-GGUF
- Fork de runtime con soporte mellum + ROCmFPX: https://github.com/kingjones30/ROCmFPX
- Fork original ROCmFPX: https://github.com/charlie12345/ROCmFPX
- PR de llama.cpp para la arquitectura Mellum: https://github.com/ggml-org/llama.cpp/pull/23966
