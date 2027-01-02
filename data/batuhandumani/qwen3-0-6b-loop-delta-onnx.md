# batuhandumani/qwen3-0.6b-loop-delta-onnx

## Resumen
`batuhandumani/qwen3-0.6b-loop-delta-onnx` es un artefacto experimental publicado en Hugging Face que parte de Qwen3-0.6B, el modelo denso de 0,6 mil millones de parámetros de la familia Qwen3 de Alibaba, y lo reempaqueta como un grafo ONNX particionado en tres sesiones (`prelude`, `loop_core` y `coda`) con cuantización de 4 bits en bloques de 32 y escalas FP32. No se ha entrenado de nuevo el modelo: el autor indica explícitamente que no hay entrenamiento recurrente y que la partición en bucle puede degradar la calidad respecto al original.

La propuesta añade un mecanismo de "idle loop" entre pasadas del núcleo (capas 14 a 17) con estados reescalados por RMS, actualización amortiguada, ruido gaussiano opcional y una mezcla del 9% / 91% entre la salida nueva y el estado previo, junto con una cabeza analítica de gradientes (`head_grad`) que permite adaptar matrices locales sin tocar los pesos. El objetivo declarado es ejecutar inferencia en navegador mediante WebGPU y ONNX Runtime con soporte MatMulNBits.

Su relevancia es acotada pero interesante: es un ejemplo temprano de reutilización de un transformer preentrenado pequeño como grafo ONNX custom con bucle latente inspirado en Universal Transformers, Looped Transformers y "latent reasoning", pensado para prototipado en cliente y no para producción. El repositorio ocupa 0,6 GB, tiene 0 descargas y 0 likes en el momento de la consulta y se publicó el 1 de enero de 2027.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (base Qwen3-0.6B) particionado en tres grafos ONNX: `prelude` (capas 0-13), `loop_core` (capas 14-17) y `coda` (capas 18-27 + RMSNorm final) |
| Parametros totales | 0,6 mil millones (heredados de Qwen3-0.6B; vocabulario de 151.936 tokens y dimensión oculta 1024) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible como cifra explícita; el grafo admite caché KV `past_kN`/`past_vN` de forma `[1,8,P,128]` con relleno causal `[1,1,T,P+T]`, gestionada por el llamador |
| Tipos de cuantizacion | Matrices del cuerpo en bloques de 4 bits con signo y tamaño 32, escalas FP32; tabla de embeddings y LM head en FP16 con extremos little-endian; estados ocultos en FP32 |
| Idiomas soportados | no disponible en la información proporcionada (el tokenizador es el original de Qwen3-0.6B, sin cambios) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (runtime custom con MatMulNBits), repositorio de 0,6 GB, shards `tied-*.f16`, `manifest.json` con SHA-256 y `verification.json` |

## Arquitectura y entrenamiento
El modelo parte de Qwen3-0.6B, un transformer denso con 28 capas numeradas desde cero, 1024 de dimensión oculta, 8 cabezas KV y vocabulario de 151.936 tokens. El autor trocea el grafo en tres sesiones ONNX: `prelude` ejecuta las capas 0 a 13 sobre `int32` `[1,T]` y devuelve estados FP32 `[1,T,1024]`; `loop_core` ejecuta las capas 14 a 17; `coda` ejecuta las 18 a 27 más la RMSNorm final. Las tres sesiones consumen `cos` y `sin` de forma `[1,T,1,64]`, una máscara causal aditiva `[1,1,T,P+T]` y cachés KV por capa `past_kN`/`past_vN` `[1,8,P,128]`, y devuelven `next_kN`/`next_vN` de anchura T. Se arranca con una ranura ficticia permanentemente enmascarada en la posición cero y cada profundidad de bucle posee su propia KV.

El mecanismo de bucle añade, en modo inactivo, ocho estados reescalados por RMS con actualización amortiguada del núcleo y ruido gaussiano opcional; en el turno se suma la media del estado congelado normalizado escalada por `0.08 × beta × RMS de entrada` con normalización de varianza, y las pasadas adicionales del núcleo mezclan un 9% de la salida nueva con un 91% del estado previo. La cabeza `lm_head` proyecta `[T,1024]` a logits FP32 `[T,151936]` y `head_grad` acepta objetivos `int32` `[T,1]`, devolviendo la NLL media y gradientes por fila sin promediar, cuyo producto exterior se promedia una sola vez con `A h`, donde `A` tiene 16 filas ortonormales y `B` es local a la sesión: no se modifican pesos del modelo. No hubo entrenamiento recurrente ni ajuste con RLHF o DPO; los artículos citados (Universal Transformers, Looped Transformers as Programmable Computers, Latent Reasoning) son referencias arquitectónicas y la partición no reproduce sus resultados. Una pasada única con acoplamiento cero y `B` cero conserva el cómputo original salvo por la cuantización, según el autor.

## Capacidades
- Generación de texto autorregresiva con el tokenizador original de Qwen3-0.6B, siempre que el entorno de ejecución implemente MatMulNBits.
- Razonamiento y código en la medida en que los soporte la base Qwen3-0.6B; el autor no documenta evaluaciones propias de estas tareas.
- Exposición de la tabla de embeddings/LM head como ocho archivos `tied-*.f16` (`[18992,1024]` cada uno, en FP32 como W0–W7) para `prelude`, `lm_head` y `head_grad`, lo que permite reutilizar búferes de dispositivo entre sesiones.
- Caché KV externa y relleno causal para prefill y decodificación incrementales con control explícito de la posición y de la longitud.
- Selección de tokens en GPU a partir de logits FP32 (`[T,151936]`) sin transferencia intermedia a CPU.
- Bucle latente experimental ("idle loop") entre pasadas del núcleo, con ocho estados reescalados por RMS, acoplamiento escalado por `0.08 × beta`, mezcla 9/91 y ruido gaussiano opcional.
- Adaptación local analítica mediante `head_grad`: NLL media y gradientes por fila para actualizar matrices `A` (16 filas ortonormales) y `B` (local a la sesión) sin tocar los pesos.
- Ejecución en navegador vía ONNX Runtime WebGPU, con búferes de dispositivo reutilizados entre sesiones.
- No se documenta soporte de tool calling, agentes, visión, audio, thinking mode ni otras capacidades adicionales; no disponible.

## Casos de uso
- Prototipado de inferencia en navegador: cargar las tres sesiones ONNX con MatMulNBits en ONNX Runtime WebGPU y ejecutar generación cliente-side sin llamadas a servidor, útil para demos interactivas donde el usuario controla su propio texto.
- Investigación sobre bucles latentes: ajustar el factor `beta`, el número de pasadas del núcleo y la mezcla 9/91 y observar el efecto en las salidas y las métricas de `loop_diagnostics.json`, que recoge 18 barridos en coma flotante.
- Estudio de adaptación de cabeza sin reentrenamiento: usar `head_grad` para calcular NLL y gradientes por fila sobre objetivos etiquetados e iterar matrices `A` y `B` de baja dimensión antes de decidir si merece la pena un ajuste completo.
- Evaluación de cuantización 4-bit en bloques de 32: comparar `verification.json` (errores FP32 frente a cuantizado) con la salida en FP32 del Qwen3-0.6B original para cuantificar la pérdida de calidad por logit y por texto generado.
- Referencia educativa de particionado de grafos: el repositorio sirve como plantilla para trocear un transformer pequeño en prelude/cuerpo/coda con KV compartida y `manifest.json` de integridad, en talleres o material docente sobre despliegue ONNX.
- Test de estrés de soporte MatMulNBits: validar implementaciones de runtime (WebGPU o escritorio) contra los SHA-256 del manifiesto y las trazas de verificación, detectando desviaciones numéricas de una implementación frente a otra.
- Uso embebido con presupuesto de memoria reducido: los pesos cuantizados a 4 bits en bloques de 32 ocupan una fracción de los ~0,6 GB del repositorio, lo que permite probar despliegues en dispositivos con pocos recursos, aceptando la pérdida de calidad señalada por el autor.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la información disponible. El autor solo aporta `verification.json` (errores entre FP32 y cuantizado) y `loop_diagnostics.json` (18 barridos con texto inestable bajo acoplamientos fuertes); no hay MMLU, HumanEval, GSM8K ni comparaciones numéricas con otros modelos. Tampoco se publican métricas de latencia o throughput.

## Requisitos de hardware
- VRAM estimada para inferencia: no disponible como medición; los pesos del repositorio suman 0,6 GB y las matrices del cuerpo están en 4 bits con escalas FP32, a lo que hay que añadir estados FP32 `[1,T,1024]`, logits `[T,151936]` en FP32 y cachés KV `[1,8,P,128]` por capa, que crecen con el contexto y dominan el consumo en secuencias largas.
- GPU recomendadas: no especificadas por el autor. El destino declarado es WebGPU para ejecución en navegador, lo que en la práctica implica GPU integradas o dedicadas con soporte WebGPU; no hay datos sobre A100, H100 o RTX 4090.
- Cabe en GPU de consumo: plausible por tamaño de pesos, pero no hay mediciones publicadas que lo confirmen; el autor no enumera tarjetas concretas.
- Opciones de despliegue: ONNX Runtime con soporte MatMulNBits (imprescindible para el formato custom de bloques de 4 bits); no se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI. El relleno intermedio de los `tied-*.f16` a FP32 como W0–W7 debe hacerlo el cargador.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| `batuhandumani/qwen3-0.6b-loop-delta-onnx` | 0,6 mil millones | no disponible (KV gestionada por el llamador) | ONNX con MatMulNBits 4-bit | Apache 2.0 | Partición en bucle experimental, cabeza de gradientes analítica, 0 descargas, 0 likes |
| `Qwen/Qwen3-0.6B` | 0,6 mil millones | no disponible en la información proporcionada | safetensors nativo | Apache 2.0 | Modelo base original; el autor lo cita como referencia de pesos y tokenizador |
| Otros transformers pequeños cuantizados a 4 bits (p. ej. variantes GGUF de la familia Qwen3) | 0,6 mil millones | no disponible | GGUF | Apache 2.0 | No disponibles en los datos de esta ficha; no se han encontrado comparaciones publicadas |

No hay datos de rendimiento comparativo publicados para este artefacto frente al modelo base ni frente a terceros.

## Limitaciones y advertencias
- Calidad degradada por diseño: el autor advierte que no hay entrenamiento recurrente y que los ajustes experimentales pueden reducir la calidad; además, la cuantización de 4 bits no garantiza logits ni texto idénticos a los del modelo original.
- El "idle lens" muestra proyecciones del vocabulario y, según el autor, no constituye razonamiento privado ni evidencia de comprensión; no debe interpretarse como traza de razonamiento.
- Riesgo de alucinación inherente a un modelo de 0,6 mil millones de parámetros, no mitigado por el bucle experimental; no se han publicado evaluaciones de fidelidad.
- Idioma: no hay lista de idiomas soportados en la información disponible; la cobertura depende por completo del tokenizador y de los datos originales de Qwen3-0.6B, sin validación reportada.
- Formato propietario: solo funciona en runtimes ONNX con MatMulNBits; la tabla de embeddings debe reconstruirse a partir de ocho shards `tied-*.f16` en orden de fila y convertirse a FP32, lo que exige un cargador específico y añade riesgo de errores de integración.
- Gestión manual de caché KV y de la ranura ficticia enmascarada en la posición cero: un manejo incorrecto de `past_kN`/`past_vN` o de la máscara produce resultados incorrectos.
- Inestabilidad documentada: `loop_diagnostics.json` recoge texto inestable con acoplamientos fuertes, por lo que valores altos de `beta` no son seguros en producción.
- La pérdida que reporta `head_grad` se mide sobre los mismos objetivos observados antes y después de un paso y no es una medida de precisión en un conjunto de validación; no debe usarse como criterio de selección de modelo.
- Licencia Apache 2.0 sobre el artefacto y sobre los pesos originales de Qwen, pero los términos se aplican al código y a las modificaciones; no hay garantías del autor sobre idoneidad para uso comercial.
- Madurez: repositorio creado el 1 de enero de 2027, actualizado dos minutos después, con 0 descargas y 0 likes; sin pipeline declarado ni mantenimiento demostrado.

## Enlaces
- Repositorio en Hugging Face: https://huggingface.co/batuhandumani/qwen3-0.6b-loop-delta-onnx
- Modelo base: https://huggingface.co/Qwen/Qwen3-0.6B/tree/c1899de289a04d12100db370d81485cdf75e47ca
- Universal Transformers: https://arxiv.org/abs/1807.03819
- Looped Transformers as Programmable Computers: https://arxiv.org/abs/2301.13196
- Scaling up Test-Time Compute with Latent Reasoning: https://arxiv.org/abs/2502.05171
- Archivos citados por el autor en el repositorio: `manifest.json`, `verification.json`, `loop_diagnostics.json` y `LICENSE` (no se han encontrado URL directas en la búsqueda web).
