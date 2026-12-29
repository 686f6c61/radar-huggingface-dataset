# flintglass/PrismNumPy-35B-A3B-GGUF

## Resumen

PrismNumPy-35B-A3B-GGUF es la versión cuantizada en formato GGUF de PrismNumPy-35B-A3B, un ajuste fino de tipo LoRA del modelo Qwen3.6-35B-A3B orientado específicamente a computación científica con NumPy y SciPy. Lo desarrolla el usuario flintglass y se distribuye bajo licencia Apache-2.0, con un único archivo Q4_K_M de 20,25 GB.

El modelo se entrenó sobre el corpus sintético flintglass/PrismNumPy-Hard-Corpus, donde cada solución se ejecutó y verificó en vivo con NumPy y SciPy frente a suites de pruebas adversariales de precisión numérica, broadcasting, dtypes y casos límite. El resultado principal publicado por el autor es una mejora de 12,40 puntos en Pass@1 sobre el modelo base en la prueba hard_test (n=500), pasando del 47,20% al 59,60%, junto con una reducción del 35,8% en tokens de salida medios (de 1183,6 a 759,6).

Su relevancia práctica radica en que empaqueta un especialista de computación vectorizada en un GGUF ejecutable con llama.cpp u Ollama, lo que permite desplegarlo localmente en una única GPU de consumo o en servidores con una sola tarjeta, manteniendo la arquitectura MoE del modelo base (35B totales, aproximadamente 3B activos según el sufijo A3B).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (derivada de Qwen3.6-35B-A3B) |
| Parametros totales | 35.505.251.456 |
| Parametros activos | no disponible (sufijo A3B indica aproximadamente 3B activos) |
| Longitud de contexto | no disponible (el ejemplo de quickstart usa -c 8192) |
| Tipos de cuantizacion | Q4_K_M (único archivo publicado) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (llama.cpp, Ollama) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura del Qwen3.6-35B-A3B, un transformer de mezcla de expertos (MoE) con 35,5 mil millones de parámetros totales y una fracción activa de aproximadamente 3B (designación A3B). Sobre esa base, flintglass aplicó un ajuste fino mediante adaptador PEFT LoRA, cuyo adaptador se publica por separado en flintglass/PrismNumPy-35B-A3B; este repositorio contiene la versión cuantizada a Q4_K_M del modelo fusionado.

Los datos de entrenamiento provienen únicamente del corpus sintético flintglass/PrismNumPy-Hard-Corpus, generado con el modelo Apache-2.0 google/gemma-4-26b-a4b-it y validado mediante ejecución en vivo con arneses de NumPy y SciPy. La selección de checkpoint fue estricta y basada solo en validación (best_epoch=2). El autor declara una distribución 100% sintética y que las rutinas evaluadas son de cómputo vectorizado NumPy/SciPy sin I/O a disco, sin bindings de GPU ni bibliotecas externas de gráficos. No se detalla el número de tokens de entrenamiento, la composición del dataset, ni si se emplearon RLHF o DPO.

## Capacidades

- Generación de código Python centrado en NumPy y SciPy para cálculo numérico vectorizado.
- Resolución de problemas de broadcasting, manejo de dtypes y casos límite numéricos.
- Verificación de soluciones frente a pruebas ocultas adversarias: el entrenamiento prioriza soluciones que pasan pruebas de precisión numérica.
- Generación de código más concisa: el modelo reduce los tokens de salida medios un 35,8% frente al base.
- Compatibilidad declarada con tool calling: la etiqueta endpoints_compatible y la base conversacional así lo sugieren.
- Soporte de razonamiento en pasos múltiples: la etiqueta "conversational" y la naturaleza de los problemas (múltiples funciones y pruebas) implican composición de pipelines (no confirmado con benchmarks específicos).
- Capacidad multilingüe: no disponible.

## Casos de uso

- Migración de scripts Matlab/R a NumPy: el modelo propone funciones vectorizadas y comprueba dtypes y broadcasting, reduciendo iteraciones de depuración en código científico.
- Generación de código numérico en notebooks de análisis: produce rutinas autocontenidas de NumPy/SciPy listas para ejecutar en un pipeline de CI con pruebas unitarias.
- Optimización de rutinas lentas: reescribe bucles por operaciones vectorizadas, un escenario donde el modelo demuestra precisión en las suites visibles y ocultas.
- Generación de tests numéricos: crea aserciones y casos límite para funciones de álgebra lineal o estadística, aprovechando la orientación a pruebas adversariales del corpus.
- Asistente de documentación técnica: explica rutinas NumPy/SciPy y sus parámetros de precisión y dtype en un chat autocontenido gracias al formato conversacional.
- Procesamiento por lotes en entornos sin GPU: el GGUF Q4_K_M de 20 GB permite ejecutar el modelo en un único servidor con llama.cpp y atender consultas de cálculo numérico sin servicios en la nube.
- Automatización de análisis en servidores de datos: generar y validar código vectorizado para transformaciones de matrices y estadísticas descriptivas sin salida a disco.

## Benchmarks y rendimiento

Resultados publicados por el autor en hard_test (n=500, base idéntico vs. entrenado), todos los modelos evaluados sobre el mismo protocolo:

| Modelo | All-NumPy+SciPy Pass@1 | Higiene | Visible Pass | Hidden Pass | Tokens medios |
|---|---:|---:|---:|---:|---:|
| Gemma-4-31B-IT | 77,00% | 99,2% | 89,8% | 77,0% | 1005,1 |
| DeepSeek-V3.2 | 66,40% | 99,6% | 88,0% | 66,4% | 948,1 |
| PrismNumPy-35B-A3B | 59,60% | 92,4% | 74,0% | 59,6% | 759,6 |
| Qwen3.8-27B | 51,60% | 82,4% | 64,8% | 51,6% | 1292,6 |
| Base identico (Qwen3.6-35B-A3B) | 47,20% | 79,0% | 62,6% | 47,2% | 1183,6 |
| GPT-OSS-120B | 43,00% | 58,8% | 53,2% | 43,0% | 1785,7 |
| Qwen3.6-35B-A3B | 41,00% | 75,4% | 54,4% | 41,0% | 1433,1 |

Mejora frente al base idéntico: +12,40 puntos en Pass@1, +11,4 puntos en visible y +12,4 en oculta, con un 35,8% menos de tokens medios. No se han publicado resultados en benchmarks estándar como MMLU, HumanEval o GSM8K.

## Requisitos de hardware

- VRAM estimada: aproximadamente 20,25 GB solo para los pesos en Q4_K_M; con la caché KV para 8192 tokens se recomienda contar con 24 GB o más.
- GPU recomendadas: RTX 3090/4090 (24 GB) para el archivo Q4_K_M completo; A100 40/80 GB, H100 o L40S para despliegues concurrentes.
- Cabe en GPU de consumo: sí, en tarjetas de 24 GB (RTX 3090, 4090) siempre que la caché KV y el overhead de llama.cpp no superen el margen restante; en 16 GB sería necesario un cuantizado menor, que el repositorio no publica.
- Opciones de despliegue: llama.cpp (llama-server -hf), Ollama (ollama run hf.co/...:Q4_K_M) y endpoints compatibles según la etiqueta endpoints_compatible del repositorio.
- Latencia y throughput: no disponible; el modelo base MoE con ~3B activos suele ser más rápido que un denso de 35B, pero no hay mediciones publicadas para este GGUF.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Pass@1 (hard_test) | Licencia | Disponibilidad |
|---|---:|---|---:|---|---|
| PrismNumPy-35B-A3B | 35,5B (MoE, ~3B activos) | no disponible | 59,60% | Apache-2.0 | GGUF Q4_K_M + LoRA |
| Qwen3.6-35B-A3B (base identico) | 35,5B (MoE) | no disponible | 47,20% | Apache-2.0 | si |
| DeepSeek-V3.2 | no disponible | no disponible | 66,40% | no disponible | si |
| Gemma-4-31B-IT | 31B (denso) | no disponible | 77,00% | no disponible | si |

PrismNumPy destaca por combinar un tamaño de activación pequeño (MoE ~3B) con un código de salida más corto que los competidores (759,6 tokens frente a 948-1292 de las alternativas), aunque queda por detrás de Gemma-4-31B-IT y DeepSeek-V3.2 en Pass@1.

## Limitaciones y advertencias

- Corpus 100% sintético: el rendimiento en código real de producción puede diferir del evaluado, porque el entrenamiento excluye I/O a disco, bindings GPU y bibliotecas de gráficos.
- Modelo especializado: puede degradar su calidad en tareas generales de conversación o código no numérico respecto al Qwen3.6-35B-A3B original.
- Riesgo de alucinación en APIs: aunque el corpus verifica ejecución, en producción pueden aparecer llamadas a funciones inexistentes o firmas incorrectas de NumPy/SciPy; conviene validar siempre con ejecución.
- Contexto no especificado: la documentación no confirma la ventana máxima nativa; el quickstart usa 8192 tokens.
- Idiomas no declarados: la model card no especifica los idiomas soportados.
- Licencia: Apache-2.0 permite uso comercial; el adaptador LoRA y la versión GGUF heredan la misma licencia. No obstante, no hay garantía de licencia de los datos sintéticos más allá de la declaración del autor.
- Repositorio sin tracción: 0 descargas y 0 likes en el momento de la creación; no hay comunidad que haya validado el cuantizado.
- Solo un cuantizado (Q4_K_M): no se publican variantes Q5/Q6/Q8 ni BF16 para GPUs con más VRAM.
- El archivo de 20,25 GB no cabe en GPUs de 16 GB sin cuantización adicional.

## Enlaces

- Repositorio GGUF: https://huggingface.co/flintglass/PrismNumPy-35B-A3B-GGUF
- Adaptador LoRA: https://huggingface.co/flintglass/PrismNumPy-35B-A3B
- Dataset: https://huggingface.co/datasets/flintglass/PrismNumPy-Hard-Corpus
- Modelo base: https://huggingface.co/Qwen/Qwen3.6-35B-A3B
