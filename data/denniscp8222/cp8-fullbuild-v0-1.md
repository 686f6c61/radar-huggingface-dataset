# Denniscp8222/CP8-FullBuild-v0.1

## Resumen

CP8-FullBuild-v0.1 es un transformer causal de tipo GPT-2 entrenado desde cero por Denniscp8222 (proyecto ASIN-HHC / CP8, arquitecto principal Dennis M. Christie) sobre el corpus verificado ASIN-HHC. No utiliza pesos preentrenados: todos los parámetros se aprendieron en una única ejecución de entrenamiento sobre un corpus de 27,9 millones de tokens procesados con un tokenizador propio de glifos de 1.024 entradas. El checkpoint tiene 86.235.648 parámetros, 12 capas, 12 cabezas de atención, embeddings de 768 dimensiones y una ventana de contexto de 512 tokens.

Su relevancia es experimental y de trazabilidad: implementa una especificación congelada (ASIN-HHC-CP8-Architecture-E0) con verificación criptográfica de artefactos (SHA-256 de pesos, tokenizador y paquete de entrenamiento) y documenta de forma explícita su nivel real de capacidad. Tras una sola época, las generaciones muestran ecos de glifos, ritmo del corpus y proto-palabras, no lenguaje fluido; el propio autor lo califica como checkpoint E1 (pesos entrenados reales con recibos verificados), no como un modelo de razonamiento.

Es un artefacto de investigación reproducible y auditable, útil para estudiar entrenamiento desde cero con vocabularios reducidos y tokenizadores construidos a medida, no para despliegues de producción en lenguaje natural.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal tipo GPT-2 (12 capas, 12 cabezas, embeddings de 768 dimensiones, GELU gelu_new, embeddings de entrada/salida atados) |
| Parametros totales | 86.235.648 |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 512 tokens (n_ctx / n_positions = 512) |
| Tipos de cuantizacion | No disponible: solo se publica fp32 en safetensors; no existe exportación cuantizada de esta build |
| Idiomas soportados | Inglés (en) |
| Licencia | MIT |
| Formato de pesos | safetensors fp32 (model.safetensors, 344.957.568 bytes) |
| Vocabulario | 1.024 tokens (tokenizador de glifos CP8, BPE a nivel de byte; ids 0-3 reservados BOS/EOS/PAD/UNK, ids 4-259 bytes individuales, 764 merges aprendidos) |
| Normalizacion Unicode | NFC, con byte fallback para round-trip exacto |
| SHA-256 del vocabulario | 3619d48af1cc51c324200b2cf0fa20d74d60591d94c595f972220216b3b6f2cc |
| SHA-256 de model.safetensors | 15d62f2a3f44d67845db3a78da1b209582643c77fff939ad343df9ab64054405 |
| Libreria | transformers |
| Pipeline | text-generation |
| Descargas / likes | 113 / 0 |

## Arquitectura y entrenamiento

El modelo sigue la configuración congelada E0 (`ASIN-HHC-CP8-Architecture-E0`, 2026-07-11): un transformer causal de clase GPT-2 con 12 capas, 12 cabezas de atención, dimensión de embedding de 768, activación GELU (variante gelu_new) y embeddings de entrada y salida atados. La diferencia clave respecto a un GPT-2 estándar es el vocabulario: 1.024 tokens en lugar de 50.257, lo que reduce la matriz de embeddings y explica que el recuento real de parámetros sea 86,2 millones y no los "aproximadamente 124M" que asumía el README de E0. El tokenizador de glifos CP8 se construyó el 2026-12-09 según `TOKENIZER_SPEC.md` (BPE a nivel de byte entrenado sobre el corpus, con normalización NFC y byte fallback); el autor lo etiqueta explícitamente como construido, no como artefacto histórico recuperado, y declara que una construcción previa a nivel de punto de código falló la prueba de round-trip y fue descartada.

El entrenamiento se ejecutó en Google Colab sobre una Tesla T4 el 2026-12-09, con inicialización aleatoria (semilla 428) y una sola época sobre el corpus ASIN-HHC verificado: 30.634.391 caracteres que se convierten en 27.976.512 tokens con el tokenizador CP8. Hiperparámetros: bloque de 512, batch 8 con acumulación 2, AdamW con lr 3e-4 y decaimiento coseno (warmup 100), weight decay 0,1, fp16, 3.415 pasos de optimizador en 40 minutos. La pérdida registrada evolucionó de 2,7461 en el paso 1.025 a 2,2016 en el 2.000, 2,0598 en el 3.000 y 2,0337 en el 3.400 (último registro). Se sincronizaron checkpoints intermedios en los pasos 1.000, 2.000 y 3.000. No se aplicó RLHF ni DPO; no hay innovaciones de inferencia como decodificación especulativa o atención lineal.

## Capacidades

- Generación de texto en inglés a nivel de estructura de caracteres: tras una época, produce ecos de glifos, ritmo del corpus y proto-palabras, no lenguaje fluido.
- Tokenización exacta con round-trip garantizado mediante byte fallback y normalización NFC (requiere el tokenizador CP8 incluido; un tokenizador GPT-2 estándar no codifica correctamente).
- Modelado de secuencias de hasta 512 tokens con contexto corto.
- No dispone de tool calling ni function calling.
- No dispone de soporte de agentes ni razonamiento multi-paso.
- Capacidad multilingüe limitada al inglés declarado; el vocabulario de glifos no está validado para otros idiomas.
- No tiene modo thinking, visión, audio ni otras modalidades.
- No se han medido ni publicado capacidades de razonamiento, código o matemáticas.

## Casos de uso

- Investigación sobre entrenamiento desde cero con vocabularios reducidos: el checkpoint permite reproducir y auditar una ejecución completa (semilla, hiperparámetros, pérdidas por paso y SHA-256 de todos los artefactos) para estudiar el efecto de un vocabulario de 1.024 tokens frente a los 50.257 de GPT-2 en el recuento de parámetros y la dinámica de entrenamiento.
- Estudio de tokenizadores construidos a medida: el paquete incluye `cp8_tokenizer.py` y `cp8_tokenizer.json` con prueba de round-trip superada, lo que sirve como caso práctico para evaluar BPE a nivel de byte con ids reservados y byte fallback en pipelines de investigación.
- Verificación de integridad de artefactos de modelos: los hashes SHA-256 del zip de entrenamiento, del vocabulario y de `model.safetensors` permiten montar flujos de comprobación de cadena de custodia en entornos de investigación o auditoría de modelos.
- Docencia y demostración de currículo de entrenamiento: al documentar pérdidas por paso (2,7461 en el paso 1.025 hasta 2,0337 en el 3.400) y el estado real de las generaciones (proto-palabras), es un ejemplo honesto de qué esperar tras una época y 28 millones de tokens en una T4.
- Línea base para comparaciones controladas: sirve como referencia de inicialización aleatoria y corpus propio frente a modelos ajustados sobre el mismo corpus, como CP8-ACE-Behavioral-v0.1 (GPT-2 de OpenAI ajustado), para aislar el efecto del preentrenamiento.
- Pruebas de infraestructura de inferencia en CPU: con 329 MiB en fp32 y carga mediante PyTorch/transformers sin GPU, es adecuado para validar pipelines de carga, tokenización y generación en entornos con 2 GB de RAM libre o más.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El autor indica explícitamente que no existen puntuaciones de benchmark para este modelo y que no se han medido métricas de throughput. La única medida publicada es la pérdida de entrenamiento: 2,7461 en el paso 1.025, 2,2016 en el 2.000, 2,0598 en el 3.000 y 2,0337 en el 3.400 (último registro).

## Requisitos de hardware

- VRAM estimada para inferencia: no se publican cifras de GPU; el único archivo publicado es `model.safetensors` en fp32 (344.957.568 bytes, unos 329 MiB), que carga en CPU con PyTorch/transformers.
- GPU recomendadas: no se especifican; el autor declara que no se requiere GPU y no reclama cifras de GPU.
- Cabe en GPU de consumo: sí, cualquier GPU de consumo puede cargar el archivo fp32, aunque no es necesario.
- CPU: funciona con 2 GB de RAM libre o más, con contexto de hasta 512 tokens.
- Opciones de despliegue: transformers/PyTorch verificado con el código del tokenizador CP8 incluido. No hay exportaciones GGUF, quantizadas ni formatos alternativos; no se documenta compatibilidad con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no medidos (NOT MEASURED según la model card).
- Requisito crítico de software: es obligatorio usar el tokenizador CP8 incluido (`cp8_tokenizer.py` y `cp8_tokenizer.json`); un tokenizador GPT-2 estándar no codifica correctamente este modelo.
- Configuración de generación incluida: bos token 0, eos token 1, pad token 2; los parámetros de muestreo (temperature, top_p, top_k) los fija quien llama, sin valores por defecto embebidos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Vocabulario | Entrenamiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| CP8-FullBuild-v0.1 | 86,2 M | 512 tokens | 1.024 (glifos CP8) | Desde cero, 1 época, 27,98 M tokens, corpus ASIN-HHC | MIT | Hugging Face, safetensors fp32 |
| GPT-2 (124M) | 124 M | 1.024 tokens | 50.257 | Preentrenado en WebText (datos no publicados) | MIT | Amplia, múltiples formatos |
| CP8-ACE-Behavioral-v0.1 | No disponible en la información | No disponible | Tokenizador GPT-2 | GPT-2 de OpenAI ajustado sobre el mismo corpus ASIN-HHC | No disponible en la información | Artefacto distinto del mismo proyecto |
| Modelos comparables de 86-124 M entrenados desde cero | No disponible | No disponible | No disponible | No disponible | No disponible | No disponible |

La comparación relevante es con GPT-2: mismo linaje arquitectónico (transformer causal, 12 capas, 768 dimensiones), pero CP8 reduce el vocabulario a 1.024 tokens, lo que baja el recuento de parámetros a 86,2 M, y su entrenamiento es de una sola época sobre 27,98 M tokens, frente al preentrenamiento a gran escala de GPT-2. No hay datos de rendimiento comparativos publicados para CP8-FullBuild-v0.1.

## Limitaciones y advertencias

- Capacidad lingüística muy limitada: tras una época, las generaciones son ecos de glifos, ritmo del corpus y proto-palabras; no es un modelo de lenguaje fluido ni de razonamiento geométrico, pese al nombre del proyecto.
- Riesgo de alucinación no evaluado: no existen benchmarks ni evaluaciones de fidelidad; el modelo no debe usarse para tareas de producción que requieran respuestas correctas.
- Contexto muy corto (512 tokens) y vocabulario de 1.024 tokens, insuficiente para la mayoría de aplicaciones reales de generación de texto.
- Idioma: solo inglés declarado; no hay validación multilingüe.
- Dependencia estricta del tokenizador CP8: usar un tokenizador GPT-2 estándar produce codificaciones incorrectas y salidas inválidas.
- Sin cuantizaciones publicadas: solo existe fp32 en safetensors; no hay GGUF ni exportaciones para motores de inferencia optimizados.
- Trazabilidad del proyecto: el checkpoint no es el modelo histórico CP8 de 2025 (cuyos pesos nunca se recuperaron); es una implementación desde cero del diseño documentado, y el tokenizador se etiqueta como construido el 2026-12-09, no como artefacto recuperado.
- Licencia MIT: permite uso comercial, pero la ausencia de capacidades reales y de evaluaciones hace inviable su uso en producción más allá de experimentación.
- Sin métricas de latencia ni throughput: no se pueden dimensionar despliegues con datos publicados.
- El corpus de entrenamiento (ASIN-HHC) es de autoría propia y no se documenta su composición ni sesgos; no hay análisis de sesgo disponible.

## Enlaces

- Hugging Face: https://huggingface.co/Denniscp8222/CP8-FullBuild-v0.1
- Artefacto completo de entrenamiento (zip, 320.107.825 bytes): https://files.asin-hhc.org/files/cp8/CP8-FullBuild-v0.1.zip
- Repositorio del modelo: no disponible en la información proporcionada
- Paper o blog técnico: no disponible en la información proporcionada
- Demo: no disponible en la información proporcionada
