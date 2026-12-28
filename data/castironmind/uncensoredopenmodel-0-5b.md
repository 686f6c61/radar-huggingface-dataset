# CastIronMind/UncensoredOpenModel-0.5b

## Resumen
UncensoredOpenModel-0.5b es un modelo de lenguaje causal de 485.013.120 parámetros desarrollado por CastIronMind y entrenado desde cero (inicialización aleatoria) sobre 50.400 millones de tokens en inglés y ruso. Se trata de un transformer decoder-only denso de 21 capas con atención de consultas agrupadas (GQA) y FFN SwiGLU, con una ventana de contexto de 1024 tokens y un vocabulario de 32.768 tokens (BPE a nivel de byte).

El modelo se define por su ausencia total de alineamiento: no hay RLHF, DPO, filtrado de contenido ni datos de rechazo en ninguna fase del entrenamiento. Su corpus de preentrenamiento incluye fanfiction, foros, imageboards, libros, código y wikis sin filtrar, por lo que reproduce el registro de ese corpus, incluido contenido adulto explícito. Está orientado a escritura creativa, roleplay, fanfiction y despliegue en el borde (edge deployment) por su tamaño reducido.

Es relevante como referencia técnica de un modelo pequeño entrenado íntegramente desde cero (no es un fine-tuning de otro modelo) y con una evaluación publicada mediante BPC (bits por byte UTF-8), una métrica independiente del tokenizador. Existe un hermano Instruct con SFT sobre 987 millones de tokens y cuantizaciones GGUF publicadas por el mismo autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal decoder-only denso (21 capas, hidden size 1024, FFN 6144 SwiGLU, 16 cabezas, 4 KV-heads con GQA, head dim 64, RoPE θ=10000, RMSNorm ε=1e-6, QK-norm, embeddings atados, sin bias) |
| Parametros totales | 485.013.120 |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 1024 tokens |
| Tipos de cuantizacion | GGUF disponible en repositorio separado (niveles concretos no disponibles); pesos publicados en fp32 |
| Idiomas soportados | Inglés y ruso (más código y texto latino) |
| Licencia | Apache-2.0 (la model card menciona además MIT/Apache-2.0) |
| Formato de pesos | safetensors (fp32, 1,94 GB) y state dict crudo .pt; tokenizer.json (BPE byte-level, 32.768 tokens) |

## Arquitectura y entrenamiento
El modelo es un transformer causal decoder-only denso con 21 capas, dimensión oculta de 1024, FFN de 6144 con activación SwiGLU, 16 cabezas de atención y 4 cabezas KV mediante Grouped-Query Attention (head dim 64). Usa RoPE con θ=10000, RMSNorm con ε=1e-6, QK-norm, embeddings atados y ninguna capa de bias. El vocabulario es de 32.768 tokens con BPE a nivel de byte. La inferencia requiere `trust_remote_code=True`, que carga `config.json` y `modeling_uncensoredopenmodel.py` desde el propio repositorio.

El preentrenamiento se realizó desde cero (inicialización aleatoria) sobre 50.400 millones de tokens de un corpus sin filtrar que incluye fanfiction, foros, imageboards, libros, código y wikis, en inglés y ruso. No se aplicó RLHF, DPO, constitución ni modelado de prompts de seguridad; el autor indica que el modelo es "no censurado desde el primer token". El hermano Instruct se entrenó con SFT sobre 987 millones de tokens a partir de 14 conjuntos públicos de diálogo, roleplay e instrucciones, eliminando el razonamiento tipo thinking en lugar de aplicar ajuste de seguridad. La evaluación propia (BenchText) emplea BPC (bits por byte UTF-8), una métrica independiente del tokenizador sobre texto no visto y posterior al corte de datos.

## Capacidades
- Generación de texto autoregresiva en inglés y ruso, con presencia de código y texto latino.
- Escritura creativa: fanfiction, ficción de fandom, narrativa y prosa de estilo libre.
- Roleplay y conversación de personaje, incluyendo contenido ERP y NSFW explícito sin rechazos.
- Generación de código básico, derivada de la presencia de código en el corpus de preentrenamiento.
- Capacidad multilingüe limitada a inglés y ruso (más texto latino incidental).
- Modelo base: no incorpora formato de chat ni instrucciones por defecto; el uso conversacional requiere el hermano Instruct o prompts de continuación.
- Sin tool calling, function calling, agentes, visión, audio ni modo thinking documentados.

## Casos de uso
- Generación de fanfiction y narrativa de fandom: el modelo continúa texto con el registro y los personajes del corpus, adecuado para borradores largos de prosa creativa por su entrenamiento específico en fanfiction y ficción.
- Roleplay de personajes sin filtros de rechazo: al no tener alineamiento, mantiene personajes y escenas adultas sin interrupciones, útil para prototipos de experiencias conversacionales con contenido NSFW bajo control del operador.
- Despliegue en el borde y dispositivos con poca memoria: con 485 millones de parámetros y pesos en fp32 de 1,94 GB (y versiones GGUF más pequeñas), cabe en portátiles y hardware de consumo para generación local offline.
- Experimentación en investigación sobre alineamiento y seguridad: sirve como línea base "sin censura" para comparar tasas de rechazo, sesgos y comportamientos frente a modelos alineados de tamaño similar.
- Evaluación de métricas independientes del tokenizador: su publicación de BPC sobre BenchText permite reproducir comparativas de calidad entre tokenizadores y arquitecturas pequeñas.
- Generación bilingüe inglés-ruso para contenidos creativos o de foro: cubre ambos idiomas en un mismo modelo sin necesidad de modelos separados.
- Educación y demos de arquitectura transformer pequeña: al ser entrenado desde cero con código de modelado incluido en el repositorio, es útil para estudiar implementaciones GQA + SwiGLU + QK-norm a escala reducida.

## Benchmarks y rendimiento
El autor publica comparativas en BPC (bits por byte UTF-8, menor es mejor) sobre su conjunto BenchText, con columnas para inglés, ruso y la media RU+EN. Los valores numéricos concretos no están disponibles en la información proporcionada (solo se incluyen gráficos `benchmark.svg` y `benchmark_bars.svg` en la model card). El autor afirma que el modelo supera a todos los modelos de 1–1,7B que pudo encontrar y a OLMo-7B-0724 (6,9B) en la misma métrica, y se declara SOTA entre modelos abiertos de menos de 7B por BPC medio (RU+EN) en texto descontaminado.

| Benchmark | Resultado | Notas |
|---|---|---|
| BenchText BPC (EN) | No disponible (solo gráfico) | Métrica propia del autor |
| BenchText BPC (RU) | No disponible (solo gráfico) | Métrica propia del autor |
| BenchText BPC (RU+EN mix) | No disponible (solo gráfico) | Media de ambos idiomas |
| MMLU / HumanEval / GSM8K | No disponible | No se han publicado resultados en la información disponible |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware
- VRAM estimada para inferencia: aproximadamente 1,94 GB en fp32 (tamaño de `model.safetensors`); en fp16/bf16 alrededor de 1 GB de pesos más overhead; en cuantizaciones GGUF de 4 bits, del orden de 300–400 MB de pesos (cifras estimadas a partir del número de parámetros, no publicadas por el autor).
- GPU recomendadas: cualquier GPU con al menos 2–4 GB de VRAM para fp32; RTX 3060, RTX 4060, RTX 4090, A100 y H100 son suficientes con holgura. El modelo está pensado para edge deployment.
- Cabe en GPU de consumo: sí, en prácticamente cualquier GPU de consumo moderna y también en CPU.
- Opciones de despliegue: transformers con `trust_remote_code=True`; llama.cpp/Ollama mediante las cuantizaciones GGUF del repositorio hermano; vLLM y TGI no están documentados para este modelo (requieren soporte de la arquitectura personalizada).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Idiomas | Licencia | Rendimiento |
|---|---|---|---|---|---|
| UncensoredOpenModel-0.5b | 485M | 1024 | EN, RU | Apache-2.0 | BPC propio (valores no disponibles); el autor declara superioridad sobre modelos de 1–1,7B y OLMo-7B-0724 |
| OLMo-7B-0724 | 6,9B | No disponible en la información | EN | Apache-2.0 | Referencia citada por el autor; superado según su BPC |
| Modelos de 1–1,7B citados genéricamente por el autor | 1–1,7B | No disponible | No disponible | No disponible | Superados según el BPC del autor; sin identificar |
| UncensoredOpenModel-0.5b-Instruct | 485M | 1024 | EN, RU | Apache-2.0 | SFT sobre 987M tokens; sin métricas publicadas en la información disponible |

La comparativa se limita a lo declarado en la model card; no hay datos numéricos de terceros verificables en la información proporcionada.

## Limitaciones y advertencias
- Ausencia total de alineamiento: no hay RLHF, DPO ni filtrado, por lo que el modelo puede generar contenido extremadamente explícito, ofensivo o ilegal según la jurisdicción; el autor advierte explícitamente "use at your own risk".
- Riesgo elevado de alucinación y de reproducir el registro de su corpus (foros, imageboards, fanfiction), con sesgos y lenguaje soez inherentes a esas fuentes.
- Contexto muy corto (1024 tokens): inadecuado para documentos largos, conversaciones multi-turno extensas o tareas de razonamiento con cadenas largas.
- Cobertura lingüística limitada a inglés y ruso; no se garantiza calidad en otros idiomas.
- Es un modelo base: no sigue instrucciones ni formatos de chat sin el hermano Instruct o prompts de continuación.
- Licencia Apache-2.0 permite uso comercial, pero el contenido generado puede infringir normativas de contenido; la responsabilidad recae en el operador.
- Requiere `trust_remote_code=True`, lo que implica ejecutar código Python del repositorio del autor; conviene auditar `modeling_uncensoredopenmodel.py` antes de desplegarlo.
- Los resultados de calidad se basan en la métrica propia del autor (BPC sobre BenchText) y en gráficos sin valores numéricos en la información disponible; no hay evaluación independiente con benchmarks estándar.
- Modelo con 0 descargas y 0 likes en el momento de la consulta: sin validación de la comunidad.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/CastIronMind/UncensoredOpenModel-0.5b
- Cuantizaciones GGUF: https://huggingface.co/CastIronMind/UncensoredOpenModel-0.5b-GGUF-Qwen4Max-Claude-Roleplay-NSFW
- Modelo Instruct (SFT): https://huggingface.co/CastIronMind/UncensoredOpenModel-0.5b-Instruct
- Gráficos de benchmark (en la model card): `benchmark.svg`, `benchmark_bars.svg` en el repositorio del modelo
- Paper, blog, repositorio y demo: no disponibles en la información proporcionada.
