# kineticforge/Particle-Swift-Qwen4-35B-A3B-IQ2_XXS-Q1-GGUF

## Resumen

Particle Swift Qwen4 35B A3B IQ2_XXS-Q1 es una cuantizacion GGUF del modelo Swift-Qwen4-35B-A3B, publicada por el usuario kineticforge bajo licencia Apache 2.0. Se trata de una variante MoE (mixture of experts) derivada de la familia Qwen4, con 56.376.690.560 parametros totales segun los metadatos del Hub y un prefijo "A3B" que sugiere aproximadamente 3.000 millones de parametros activos por token, aunque el autor no detalla la cifra exacta en la model card. El objetivo declarado de esta publicacion es reducir el tamano de descarga frente al GGUF IQ2_XXS original de UkisAI: pasa de 23,40 GB a 14,76 GB, un ahorro de 8,64 GB (37 %) manteniendo, segun el autor, el mismo cuerpo del modelo con una tabla de busqueda (lookup table) mas pequena.

La relevancia de esta ficha radica en que documenta una practica cada vez mas comun en el ecosistema open source: la re-cuantizacion agresiva (IQ2_XXS combinada con Q1) orientada a ejecutar modelos MoE grandes en hardware de consumo, incluyendo un Mac mini M4 de 16 GB. El autor aporta mediciones concretas de rendimiento en una RTX 5090 y en un M4, con tasas de decodificacion de 191 tok/s y 30,2 tok/s respectivamente, ademas de resultados de un test de agente de codigo en Python (28 de 50 tareas resueltas).

No obstante, la informacion publicada es limitada: no se detalla la composicion del dataset de entrenamiento, no hay resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) y no se especifican los idiomas soportados. Esta ficha refleja exclusivamente lo que el autor documenta y marca como "no disponible" todo aquello que no aparece en la informacion proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con mezcla de expertos (MoE), familia Qwen4; inferencia via llama.cpp |
| Parametros totales | 56.376.690.560 (metadatos del Hub) |
| Parametros activos | Aproximadamente 3.000 millones por token (inferido del sufijo A3B; no confirmado en la model card) |
| Longitud de contexto | 65.536 tokens en los tests del autor; 40.960 con cache Q8 en M4; 16.384 en modo corto |
| Tipos de cuantizacion | IQ2_XXS combinada con Q1 (fichero GGUF unico); KV cache configurable en q8_0 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp), con carga diferida de tabla (lazy mode) e imatrix |
| Tamano del repo | 14,8 GB (fichero de 14,76 GB) |
| Modelo base | ukisai/Swift-Qwen4-35B-A3B |
| Build de llama.cpp probado | b12977 (CUDA y Metal) |

## Arquitectura y entrenamiento

El modelo base es Swift-Qwen4-35B-A3B, una variante de la familia Qwen4 con arquitectura de mezcla de expertos. La model card de esta cuantizacion no describe el proceso de entrenamiento del modelo original: no se indica el numero de tokens, la composicion del dataset, ni si hubo fases de RLHF o DPO. Tampoco se detalla la innovacion arquitectonica interna mas alla de la etiqueta "mixture-of-experts" y la referencia a Qwen4.

La aportacion tecnica de esta publicacion es la cuantizacion: combina IQ2_XXS (una cuantizacion de 2 bits con tabla de busqueda optimizada mediante imatrix) con Q1, y utiliza carga diferida de la tabla de busqueda ("lazy table loading") para reducir el uso de memoria. El autor menciona que el modelo requiere un build de llama.cpp con soporte para Qwen4, Q1_0 y carga diferida de tabla, y que la tabla esta incluida dentro del propio fichero. Ademas, el modelo se publica con un script `run.sh` y un fichero `SHA256SUMS` para verificacion de integridad, y soporta colocacion de expertos en CPU (`--n-cpu-moe`) para reducir el consumo de VRAM.

## Capacidades

- Generacion de texto conversacional multi-turno, con soporte de plantilla de chat Jinja y parametros `reasoning_effort` y `preserve_thinking`.
- Razonamiento con modo "thinking" configurable (el autor recomienda `reasoning_effort: high`; con thinking desactivado el modelo fallo las tres pruebas de arranque).
- Generacion de codigo en Python: en el test de agente del autor resolvio 28 de 50 tareas.
- Ejecucion como agente de codigo multi-paso (el test se realizo "with an agent").
- Soporte de tool calling / function calling: la model card menciona `--jinja` y endpoints compatibles, aunque no detalla el formato de herramientas.
- Capacidad de contexto largo: hasta 65.536 tokens en los tests, con reutilizacion de cache de prompt (solo 41 tokens nuevos procesados en seguimientos cacheados).
- Capacidades multilingues: no disponibles (no se especifican idiomas).
- Vision y audio: no disponibles (no se mencionan).

## Casos de uso

- Agente de codigo en Python en local: el modelo resuelve tareas de programacion de forma autonoma (28/50 en el test del autor) y puede integrarse en flujos de agente con llama-server y plantilla Jinja, adecuado para entornos sin conexion o con requisitos de privacidad.
- Asistente de codigo en una estacion de trabajo con GPU de consumo: con 191 tok/s de decodificacion en una RTX 5090 y un contexto de 65.536 tokens, sirve para autocompletado y refactorizacion en sesiones largas.
- Despliegue en un Mac mini M4 de 16 GB: con cache KV en q8_0 y ventana de 40.960 tokens, el autor midio 30,2 tok/s de decodificacion y 12,39 GiB de RSS pico, lo que permite usar el modelo en un equipo de sobremesa de gama baja.
- Procesamiento de documentos largos con recuperacion de datos: el autor probo un documento sintetico de 30.009 tokens y el modelo recupero ambos numeros solicitados, con tiempos de primera respuesta de 115,83 s y seguimientos cacheados de 3,44 s.
- Servidor de chat multi-turno con cache de prompt: al preservar el historial y el campo de razonamiento, los seguimientos reutilizan la cache (solo 41 tokens nuevos procesados), lo que reduce coste en conversaciones largas.
- Inferencia con presupuesto de VRAM reducido: mediante `--n-cpu-moe 16`, el autor redujo el uso de GPU de 13,92 GiB a 10,76 GiB a costa de bajar de 191 a 86 tok/s, util para tarjetas de 12-16 GB.
- Distribucion de un unico fichero entre maquinas: el formato GGUF de 14,76 GB con tabla incluida y script de arranque facilita mover el modelo entre equipos con poco espacio en disco.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. El autor unicamente aporta mediciones propias de su test de agente de codigo y de velocidad de inferencia:

| Medicion | Valor |
|---|---|
| Tareas Python resueltas (test del autor) | 28 de 50 |
| Tiempo medio por tarea (RTX 5090) | 46,0 s |
| Comparativa con Swift IQ2_XXS original | 28/50 en 42,1 s (Particle genero 9,6 % mas tokens) |
| Comparativa con Particle IQ2 | 31/50 en 33,7 s (fichero 3,22 GB mayor) |
| Decodificacion en RTX 5090 (contexto 65.536) | 191 tok/s (primera respuesta), 0,60 s en seguimiento cacheado |
| Decodificacion con expertos en CPU (16 capas) | 86 tok/s, 10,76 GiB de GPU pico |
| Decodificacion en M4 Mac mini 16 GB (cache Q8) | 30,2 tok/s, 12,39 GiB RSS pico |
| Primera respuesta en M4 (30.009 tokens de entrada) | 115,83 s; seguimiento cacheado 3,44 s |
| Prueba de arranque con thinking off | 0 de 3 aciertos |
| Prueba de problema verbal con thinking high | fallo (devolvio 56 en lugar de 105) |

## Requisitos de hardware

- VRAM estimada: aproximadamente 15 GiB en GPU para el modelo completo con `-ngl 99` en una RTX 5090 (incluyendo uso de escritorio); 13,92 GiB pico en sesion de 8K-50K tokens.
- VRAM reducida: 10,76 GiB con `--n-cpu-moe 16` (expertos de las primeras 16 capas en RAM del sistema), a costa de bajar a 86 tok/s.
- GPU recomendadas: RTX 5090 (32 GB) para el modo completo; tarjetas de 12-16 GB con colocacion de expertos en CPU; el autor probo tambien Metal en Apple Silicon.
- Cabe en GPU de consumo: si, en una RTX 5090 sin problemas; en tarjetas de 16 GB requiere `--n-cpu-moe` o reducir contexto.
- Cabe en Mac de 16 GB: si, con ventana de 40.960 tokens y KV cache en q8_0 (12,39 GiB de RSS pico); modo corto de 16.384 tokens con cache por defecto (11,74 GiB de RSS).
- Opciones de despliegue: llama.cpp (build b12977 o superior con soporte Qwen4, Q1_0 y lazy table loading), llama-server; el autor no menciona vLLM, TGI ni Ollama.
- Latencia y throughput: 191 tok/s de decodificacion en RTX 5090; 30,2 tok/s en M4; primera respuesta de 6,87 s (RTX 5090, contexto 65.536) y 115,83 s (M4, 30.009 tokens de entrada); seguimientos cacheados de 0,60 s y 3,44 s respectivamente.
- Nota de colocacion: con `-ngl 99`, el build b12977 puede omitir el ajuste automatico incluso con `--fit on`; en tarjetas mas pequenas hay que elegir la colocacion explicitamente.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en test del autor | Licencia | Tamano |
|---|---|---|---|---|---|
| Particle Swift Qwen4 35B A3B IQ2_XXS-Q1 | 56,4 B totales (MoE) | 65.536 tokens | 28/50 en 46,0 s | Apache 2.0 | 14,76 GB |
| Swift IQ2_XXS original (UkisAI) | 56,4 B totales (MoE) | no disponible | 28/50 en 42,1 s | Apache 2.0 | 23,40 GB |
| Particle IQ2 (kineticforge) | 56,4 B totales (MoE) | no disponible | 31/50 en 33,7 s | Apache 2.0 | 17,98 GB (inferido: 14,76 + 3,22) |

No se dispone de datos de otros modelos comparables de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- La cuantizacion IQ2_XXS + Q1 es extremadamente agresiva (2 bits); el autor reconoce que con thinking desactivado el modelo fallo las tres pruebas de arranque y que con thinking alto aun fallo un problema verbal, devolviendo 56 en lugar de 105.
- Riesgo de alucinacion y de errores de razonamiento elevado en tareas numericas o de formato estricto; el autor observo que a 50K tokens el modelo anadio formato en negrita pese a una instruccion de solo digitos.
- El test de codigo (28/50) procede de una unica ejecucion del autor y no constituye un benchmark estandar; no hay resultados de MMLU, HumanEval ni GSM8K.
- Idiomas soportados no disponibles; no se puede garantizar un comportamiento multilingue adecuado.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base y su procedencia deben verificarse por separado; el autor no detalla restricciones adicionales.
- Requiere un build especifico de llama.cpp (b12977 o superior) con soporte para Qwen4, Q1_0 y carga diferida de tabla; builds antiguos no cargaran el fichero.
- El uso de expertos en CPU introduce una penalizacion de latencia notable (de 191 a 86 tok/s) y el autor reporto un aviso de apagado sobre el buffer de computo GPU que excedia la estimacion inicial en 32 MiB.
- Las mediciones de memoria incluyen uso de escritorio y no capturan todas las asignaciones del sistema; el RSS no es una medida exhaustiva.
- El modelo se publico el 13 de diciembre de 2026 y no tiene descargas ni likes, por lo que no hay validacion independiente de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/kineticforge/Particle-Swift-Qwen4-35B-A3B-IQ2_XXS-Q1-GGUF
- Modelo base: https://huggingface.co/ukisai/Swift-Qwen4-35B-A3B
- GGUF IQ2_XXS original de UkisAI: https://huggingface.co/ukisai/Swift-Qwen4-35B-A3B-GGUF/tree/660ec6cb76afef682697c24d03c331ee2d9c0d05/IQ2_XXS
- Particle IQ2 (variante mayor de kineticforge): https://huggingface.co/kineticforge/Particle-Qwen4-35B-A3B-IQ2-Q1-PLE
- Ficheros de medicion citados en la model card: `mac.json`, `context.json` (dentro del repositorio del modelo)
