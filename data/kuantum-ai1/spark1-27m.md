# Kuantum-ai1/Spark1-27M

## Resumen

Spark1-27M es un modelo de lenguaje en ingles de aproximadamente 27 millones de parametros, entrenado desde cero por el autor Kuantum-ai1 siguiendo una arquitectura de estilo Llama. Se trata de un modelo base (no ajustado por instrucciones) pensado como experimento de entrenamiento a pequena escala, no como un asistente listo para produccion. Su relevancia es fundamentalmente didactica: permite estudiar el ciclo completo de entrenamiento de un transformer pequeno con recursos muy limitados (dos GPU T4 en fp16) y dispone de cuantizaciones GGUF listas para ejecucion en CPU.

La arquitectura es un transformer decoder-only con 8 capas, dimension oculta de 448, 7 cabezas de atencion, FFN SwiGLU de 1216, RoPE, embeddings atados y un vocabulario BPE de 16.000 tokens. La longitud de contexto es de solo 1024 tokens y el entrenamiento cubre 600 millones de tokens, una cantidad muy por debajo de lo que requieren los modelos de su categoria para alcanzar capacidades utiles. La licencia Apache 2.0 facilita su reutilizacion y experimentacion.

El modelo se publica con pesos en safetensors y variantes GGUF (f16, Q8_0, Q4_K_M y Q4_0), lo que lo hace ejecutable en hardware muy modesto. Sus resultados en benchmarks estan cerca del azar (HellaSwag 0,2542, ARC-Easy 0,2841, MMLU 0,2551), algo que el propio autor reconoce explicitamente en la model card. Debe evaluarse como una prueba de concepto de entrenamiento, no como una alternativa a modelos base de mayor escala.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only estilo Llama (8 capas, hidden 448, 7 cabezas, SwiGLU FFN 1216, RoPE, embeddings atados) |
| Parametros totales | 26.844.608 |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | 1024 tokens |
| Tipos de cuantizacion | f16, Q8_0, Q4_K_M, Q4_0 (GGUF) |
| Idiomas soportados | ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, GGUF |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only denso con 8 capas, dimension oculta de 448 y 7 cabezas de atencion, con una FFN SwiGLU de dimension intermedia 1216. Emplea embeddings de entrada y salida atados (tied embeddings) y codificacion posicional rotatoria (RoPE). El vocabulario es un BPE de 16.000 tokens, deliberadamente pequeno para reducir el tamano del modelo y el coste de entrenamiento.

El entrenamiento se realizo desde cero con 600 millones de tokens, compuestos en un 70 % por FineWeb-Edu y un 30 % por Cosmopedia v2, sobre dos GPU T4 en precision fp16. No se indica en la informacion disponible que se haya aplicado RLHF, DPO ni ningun tipo de ajuste por instrucciones; se trata, por tanto, de un modelo estrictamente base. Tampoco se documentan innovaciones tecnicas adicionales como decodificacion especulativa o atencion lineal.

## Capacidades

- Generacion de texto autoregresiva basica en ingles, limitada a continuaciones cortas por su contexto de 1024 tokens.
- Modelo base sin ajuste por instrucciones: no sigue instrucciones de forma fiable ni mantiene formato conversacional.
- Sin soporte documentado de tool calling ni function calling.
- Sin capacidades de agente ni razonamiento multi-paso.
- Multilingue limitado: solo ingles; no se ha entrenado en castellano ni en otros idiomas.
- Sin vision, audio ni modo de razonamiento explicito (no se mencionan etiquetas think).
- Compatible con text-generation-inference y endpoints segun los tags del repositorio.

## Casos de uso

- Docencia y aprendizaje de entrenamiento de LLM: sirve para reproducir un pipeline completo de tokenizacion, preentrenamiento y evaluacion con un coste de computo minimo (dos T4), y para inspeccionar como evolucionan las perdidas y las metricas a lo largo del entrenamiento.
- Investigacion sobre tokenizadores pequenos: su vocabulario BPE de 16.000 tokens permite estudiar el equilibrio entre tamano de vocabulario, cobertura linguistica y coste de embedding en modelos diminutos.
- Pruebas de infraestructura de inferencia: al caber en cualquier GPU consumer e incluso en CPU con las variantes GGUF, es util para validar despliegues con llama.cpp, Ollama o TGI antes de pasar a modelos mayores.
- Generacion de texto de relleno en entornos de prueba: para poblar demos, tests de integracion o pipelines de datos donde se necesita un modelo ligero que genere texto en ingles sin coste de API.
- Experimentos de cuantizacion: las versiones f16, Q8_0, Q4_K_M y Q4_0 permiten medir el impacto de la cuantizacion en la perplejidad y la calidad de generacion en un modelo de 27M, como caso de estudio reproducible.
- Benchmarking de hardware y comparativas de latencia: su tamano reducido permite medir throughput y latencia en dispositivos de bajos recursos (Raspberry Pi, portatiles sin GPU) y establecer lineas base.

## Benchmarks y rendimiento

Resultados publicados en la model card (evaluacion 0-shot):

| Benchmark | Spark1-27M |
|---|---|
| HellaSwag (acc_norm) | 0,2542 |
| ARC-Easy (acc_norm) | 0,2841 |
| MMLU (acc) | 0,2551 |

No se han publicado resultados de benchmarks comparativos con otros modelos en la informacion disponible. El propio autor senala que las puntuaciones estan cerca del nivel de azar.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en fp16 (unos 54 MB de pesos) y del orden de 15-20 MB en Q4_K_M; el cuello de botella es el contexto y el runtime, no los pesos.
- GPU recomendadas: cualquier GPU moderna sirve; el entrenamiento se realizo en 2x T4. Para inferencia basta una GTX 1050, RTX 3050 o incluso CPU.
- Cabe en cualquier GPU consumer y en CPU; tambien en dispositivos embebidos con llama.cpp.
- Opciones de despliegue: transformers, text-generation-inference (tag del repo), llama.cpp y Ollama mediante los ficheros GGUF, y endpoints compatibles.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada; por el tamano del modelo se espera un throughput muy alto en GPU y aceptable en CPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Idiomas | Notas |
|---|---|---|---|---|---|
| Spark1-27M | 26,8M | 1024 | Apache 2.0 | en | Base, sin ajuste por instrucciones; benchmarks cerca del azar |
| SmolLM-135M | 135M | 2048 | Apache 2.0 | en (principalmente) | Base de mayor escala, entrenado con corpus SmolLM; referente habitual en el rango pequeno |
| GPT-2 small | 124M | 1024 | MIT | en | Base historico de referencia, ampliamente estudiado |
| TinyLlama-1.1B | 1,1B | 2048 | Apache 2.0 | en | Base mucho mayor, no directamente comparable en coste |

La comparacion con estos modelos es orientativa: Spark1-27M es entre 4 y 40 veces mas pequeno que las alternativas citadas y no se han publicado evaluaciones cruzadas en la informacion disponible. No se dispone de datos de benchmarks de los modelos comparados dentro de esta ficha.

## Limitaciones y advertencias

- Calidad de generacion muy limitada: los benchmarks estan cerca del azar y el modelo no produce texto coherente de forma sostenida.
- No es un modelo de instrucciones: no debe usarse como asistente conversacional ni en produccion orientada a usuario final.
- Riesgo alto de alucinacion y de continuaciones sin sentido, derivado de su escala y de los 600M tokens de entrenamiento.
- Contexto muy corto (1024 tokens), insuficiente para documentos largos o conversaciones multi-turno.
- Solo ingles; no soporta castellano.
- Sesgos desconocidos: la model card no documenta analisis de sesgos ni filtrado de datos mas alla del uso de FineWeb-Edu y Cosmopedia v2.
- Licencia Apache 2.0 permite uso comercial, pero la calidad del modelo hace inviable su uso en produccion real; cualquier despliegue deberia ir acompanado de evaluacion propia.
- Fecha de creacion del repositorio posterior a la de esta ficha (2026-12-08), dato a tener en cuenta al verificar su vigencia.

## Enlaces

- Hugging Face: https://huggingface.co/Kuantum-ai1/Spark1-27M
- Dataset FineWeb-Edu: https://huggingface.co/datasets/HuggingFaceFW/fineweb-edu
- Dataset SmolLM corpus: https://huggingface.co/datasets/HuggingFaceTB/smollm-corpus
- No se han encontrado papers, blogs, repositorios ni demos adicionales en la informacion disponible.
