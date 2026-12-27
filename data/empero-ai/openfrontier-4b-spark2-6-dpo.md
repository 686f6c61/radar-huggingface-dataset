# empero-ai/OpenFrontier-4B-Spark2.6-DPO

## Resumen

OpenFrontier-4B-Spark2.6-DPO es un ajuste fino por SFT y DPO (optimización directa de preferencias) del modelo FrostWolfAI/Spark-X2.6-4B-abliterated, publicado por Empero el 26 de diciembre de 2026. El modelo base original es XHToken/Spark-X2.6-4B, un language model causal de 4.112 millones de parámetros con una ventana de contexto nativa de 1.048.576 tokens. El ajuste se realizó sobre el dataset aimar00/OpenFrontier-10K, un conjunto de datos de razonamiento que se viralizó en Hugging Face tras su publicación el 23 de diciembre de 2026.

El propósito declarado del autor es medir empíricamente si el recetario recomendado por un lanzamiento con mucha tracción mejora o degrada un modelo cuando se evalúa con rigor. La conclusión documentada es que el ajuste empeora el rendimiento matemático respecto al modelo fuente: 84 aciertos de 128 problemas de MATH-500 frente a los 101 del modelo fuente, con p = 0,002. El modelo se distribuye como una liberación de investigación, con los rechazos eliminados del modelo base (abliterated) y sin entrenamiento de seguridad añadido.

Es relevante ahora porque ofrece un caso medido y con datos públicos sobre un finetune derivado de un dataset viral, y porque expone explícitamente la brecha entre la calidad declarada del dataset (97,4 % de filas con traza de razonamiento completa según su tarjeta) y la verificada por el autor (17,5 % según su criterio).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Language model causal (transformers, `modeling_spark.py`, requiere `trust_remote_code=True`) |
| Parametros totales | 4.112.079.360 (4B) |
| Parametros activos | no disponible |
| Longitud de contexto | 1.048.576 tokens nativos; texto probado de hasta 8.192 tokens |
| Tipos de cuantizacion | bf16 safetensors en este repositorio; GGUF en el repositorio hermano OpenFrontier-4B-Spark2.6-DPO-GGUF |
| Idiomas soportados | en |
| Licencia | empero-research-license-1.0 (campo `license: other`) |
| Formato de pesos | safetensors (bf16) |

## Arquitectura y entrenamiento

El modelo es un language model causal de 4B parámetros, derivado de FrostWolfAI/Spark-X2.6-4B-abliterated (revisión `505257b7969e`), que a su vez parte de XHToken/Spark-X2.6-4B. El repositorio incluye un `modeling_spark.py` con una corrección de cinco líneas: con transformers 5.27, el código original descarta la caché de generación y produce texto incoherente. No hay datos publicados de tokens de entrenamiento del modelo original, composición del dataset base ni de técnicas como decodificación especulativa o atención lineal.

El ajuste fue un fine-tune completo, sin adaptadores, en dos etapas: SFT y DPO. Para el SFT se usaron 1.733 ejemplos (más 30 en retención), todos procedentes de `gemini-4-neon`, el único profesor del dataset que escribe su desarrollo completo, filtrados a razonamiento de al menos 1.000 tokens o la mitad de la longitud. El entrenamiento sobre el dataset completo colapsó el rendimiento matemático en una época: de 101 a 54 aciertos de 128 (p < 0,001); el filtrado lo recuperó hasta 85. El DPO se aplicó sobre ese checkpoint de SFT; tras DPO, el modelo prefiere la respuesta mejor en 35 de 45 pares en retención, con pérdida DPO de 0,698 (0,693 equivale a no efecto). No se realizó una prueba de control con ejemplos aleatorios sobre este modelo, de modo que no se puede aislar si lo que ayudó fue la selección o el entrenamiento más corto.

## Capacidades

- Generación de texto conversacional en inglés.
- Razonamiento matemático de nivel escolar y competición (evaluado en MATH-500, 84/128 aciertos con la configuración por defecto del autor).
- Presencia de etiquetas think en las trazas de razonamiento heredadas del modelo base, según el estilo del dataset.
- Ventana de contexto nativa de 1.048.576 tokens, lo que permite procesar documentos extensos; el autor solo probó respuestas de hasta 8.192 tokens.
- Ajuste por preferencias (DPO), con mejora medible en selección de respuesta preferida (35/45 pares).
- Uso en el ecosistema transformers con `trust_remote_code=True`; existe variante GGUF para llama.cpp y compatibles.
- No se documentan capacidades de tool calling, function calling, agentes, visión, audio ni multilingüismo (solo inglés).

## Casos de uso

- Investigación sobre ajuste por preferencias: reproducir el recetario SFT+DPO sobre OpenFrontier-10K y comparar con los checkpoints SFT y GRPO publicados, o con los no liberados entrenados con el dataset completo.
- Estudios de calidad de datasets: usar la discrepancia documentada entre el 97,4 % declarado y el 17,5 % verificado de filas con traza completa como caso de estudio metodológico sobre la evaluación de conjuntos de razonamiento.
- Análisis de degradación por ajuste fino: medir el impacto de entrenar sobre datos con razonamiento incompleto usando MATH-500 con 128 problemas y la configuración del autor (temperature 0,6, top_p 0,95, top_k 50).
- Evaluación de modelos abliterated: el modelo sirve como referencia para estudiar cómo se comporta un checkpoint sin rechazos tras SFT y DPO, con fines de seguridad o de calibración de filtros propios.
- Experimentación en entornos académicos con recursos limitados: un modelo de 4B en bf16 (repositorio de 8,2 GB) cabe en un único acelerador consumer de gama alta y permite iterar rápido en tareas de investigación.
- Procesamiento de documentos largos en inglés en prototipos de investigación: la ventana nativa de 1.048.576 tokens permite pruebas de recuperación y resumen sobre entradas extensas, siempre que se validen más allá de los 8.192 tokens probados.

## Benchmarks y rendimiento

Evaluación propia del autor, 26 de diciembre de 2026: 128 problemas de MATH-500, una muestra por problema, límite de 8.192 tokens, `temperature=0.6, top_p=0.95, top_k=50`.

| Checkpoint | Aciertos | Terminadas | Aciertos al terminar | Tokens mediana |
|---|---:|---:|---:|---:|
| Modelo fuente | 101 | 108 | 94 % | 798 |
| OpenFrontier-4B-Spark2.6-SFT | 85 | 115 | 74 % | 650 |
| OpenFrontier-4B-Spark2.6-DPO | 84 | 110 | 76 % | 655 |
| OpenFrontier-4B-Spark2.6-GRPO | 78 | 108 | 72 % | 620 |
| Dataset completo, tras SFT (no publicado) | 54 | 120 | 45 % | 244 |
| Dataset completo, tras DPO (no publicado) | 62 | 121 | 51 % | 234 |
| Dataset completo, tras GRPO (no publicado) | 61 | 122 | 50 % | 233 |
| Modelo fuente con ajustes recomendados por sus autores | 106 | 111 | 95 % | 882 |

Diferencia respecto al modelo fuente: 84 frente a 101, p = 0,002. Con los ajustes recomendados del modelo fuente (`temperature=1.0, top_p=0.95`, sin límite de top-k), el fuente obtiene 106 de 128.

## Requisitos de hardware

- VRAM estimada: el repositorio pesa 8,2 GB en bf16 safetensors; la inferencia en bf16 requiere aproximadamente 9-10 GB de VRAM contando caché de contexto. En cuantización GGUF de 4-5 bits, un 4B se sitúa en el entorno de 2,5-3,5 GB, y en 8 bits en torno a 4,5-5 GB (estimación orientativa; el autor no publica cifras de VRAM).
- GPU recomendadas: H100, A100 o L40S para contexto largo y lotes grandes; en consumer, RTX 4090, RTX 4080 o RTX 3090 permiten ejecutar el modelo en bf16 con margen.
- ¿Cabe en GPU consumer? Sí: en bf16 en tarjetas de 12 GB o más, y en GGUF cuantizado en tarjetas de 8 GB o menos. La ventana de 1.048.576 tokens no es viable en memoria consumer completa; hay que limitar el contexto.
- Opciones de despliegue: transformers con `trust_remote_code=True` y el `modeling_spark.py` incluido; llama.cpp u Ollama y servidores compatibles mediante los GGUF de OpenFrontier-4B-Spark2.6-DPO-GGUF. No se documenta compatibilidad con vLLM ni TGI.
- Latencia y throughput: no disponibles. El autor solo reporta mediana de tokens generados (655 por problema en MATH-500) y el límite de 8.192 tokens.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | MATH-500 (128) | Licencia | Disponibilidad |
|---|---:|---:|---:|---|---|
| OpenFrontier-4B-Spark2.6-DPO | 4B | 1.048.576 | 84 | empero-research-license-1.0 | Hugging Face (safetensors, GGUF) |
| OpenFrontier-4B-Spark2.6-SFT | 4B | 1.048.576 | 85 | empero-research-license-1.0 | Hugging Face (safetensors, GGUF) |
| FrostWolfAI/Spark-X2.6-4B-abliterated (fuente) | 4B | 1.048.576 | 101 (106 con ajustes recomendados) | no disponible | Hugging Face |
| XHToken/Spark-X2.6-4B (original) | 4B | 1.048.576 | no disponible | no disponible | Hugging Face |
| OpenFrontier-4B-Spark2.6-GRPO | 4B | 1.048.576 | 78 | empero-research-license-1.0 | Hugging Face (safetensors, GGUF) |

Para matemáticas, la propia documentación del autor recomienda usar el modelo fuente en lugar de este checkpoint. Otras alternativas de 4B en la misma categoría (Qwen3.5-4B se menciona en el texto como referencia de control, aunque sin resultados publicados para este modelo) no tienen datos comparativos en la información disponible.

## Limitaciones y advertencias

- Liberación de investigación: el modelo fuente fue abliterated (sin rechazos) y no se añadió entrenamiento de seguridad. No debe desplegarse sin evaluación propia y salvaguardas.
- Rendimiento matemático peor que el modelo fuente: 84 frente a 101 aciertos de 128 (p = 0,002). Los propios autores recomiendan el modelo fuente para matemáticas.
- El DPO y el GRPO no aportaron una mejora medible sobre el SFT en matemáticas (85 tras SFT, 84 tras DPO, 78 tras GRPO); el autor indica que el checkpoint de SFT es el punto de partida recomendado.
- Entrenar con el dataset completo causa un colapso: 54 de 128 tras una época, con respuestas prematuras (mediana de 244 tokens) y solo un 45 % de aciertos cuando el modelo termina.
- Sesgo de estilo heredado: los modelos entrenados con OpenFrontier-10K copian el estilo de razonamiento incompleto del 73 % de filas generadas por modelos Claude, con solo el 40-47 % del trabajo visible.
- La comparativa de dataset es imprecisa: la tarjeta declara 97,4 % de trazas completas y la verificación del autor da 17,5 % (1.763 de 10.051 filas).
- Riesgo de contaminación: SWE-bench_Verified figura entre las fuentes de prompts del dataset (296 filas), por lo que no debe usarse para evaluar modelos entrenados con él. Tres problemas de MATH-500 comparten una secuencia de 13 palabras con prompts del dataset completo, ninguno con los ejemplos usados en este entrenamiento.
- Cobertura lingüística limitada al inglés; no se documenta soporte multilingüe.
- Contexto nativo de 1.048.576 tokens, pero solo se probaron respuestas de hasta 8.192 tokens; el comportamiento más allá de ese límite no está validado.
- Requiere `trust_remote_code=True` y el `modeling_spark.py` incluido; con transformers 5.27 el código original del modelo base descarta la caché de generación y produce texto incoherente.
- Sin datos sobre sesgos demográficos, tasa de alucinación fuera de matemáticas, compatibilidad con vLLM/TGI, ni popularidad (0 descargas y 0 likes en el momento de la consulta), lo que limita la validación comunitaria.
- Licencia `empero-research-license-1.0` en el campo `license` del Hub; las restricciones concretas de uso comercial no se detallan en la información disponible.

## Enlaces

- Repositorio principal en Hugging Face: https://huggingface.co/empero-ai/OpenFrontier-4B-Spark2.6-DPO
- Versión GGUF: https://huggingface.co/empero-ai/OpenFrontier-4B-Spark2.6-DPO-GGUF
- Checkpoint SFT: https://huggingface.co/empero-ai/OpenFrontier-4B-Spark2.6-SFT
- Checkpoint SFT en GGUF: https://huggingface.co/empero-ai/OpenFrontier-4B-Spark2.6-SFT-GGUF
- Checkpoint GRPO: https://huggingface.co/empero-ai/OpenFrontier-4B-Spark2.6-GRPO
- Checkpoint GRPO en GGUF: https://huggingface.co/empero-ai/OpenFrontier-4B-Spark2.6-GRPO-GGUF
- Modelo base (abliterated): https://huggingface.co/FrostWolfAI/Spark-X2.6-4B-abliterated
- Modelo original: https://huggingface.co/XHToken/Spark-X2.6-4B
- Dataset OpenFrontier-10K: https://huggingface.co/datasets/aimar00/OpenFrontier-10K
- Organización Empero: https://empero.org
