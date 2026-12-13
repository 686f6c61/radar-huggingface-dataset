# JunhoKang/DeepSeek-V4.1-Flash-KO24-K112-GGUF

## Resumen

DeepSeek-V4.1-Flash-KO24-K112-GGUF es un derivado podado y cuantizado del modelo DeepSeek-V4.1-Flash-1017, publicado por el usuario JunhoKang en Hugging Face. Se trata de un prune de tipo MoE que conserva 112 de los 384 expertos por capa (un 29,2 % del total) y que, a diferencia de otras podas públicas, incorpora una estadística de enrutamiento específica para coreano con el objetivo de preservar la calidad del modelo en ese idioma. El resultado es un backbone de 41,51 GiB en formato GGUF, ejecutable con llama.cpp, con un tamaño de repositorio total de 46,2 GB.

El modelo base es un DeepSeek-V4.1-Flash en su variante 1017, del que se heredan arquitectura MoE, licencia MIT y soporte para coreano, inglés y chino. La aportación del autor es metodológica: construye una imatrix de calibración en coreano sobre el modelo original de 384 expertos, puntúa cada experto según su uso por tokens coreanos y bloquea los 24 mejores por capa, complementándolos con los mejores expertos según estadísticas REAP de conjuntos públicos en inglés, chino, japonés y código. La selección final maximiza el mínimo de retención entre cinco métricas.

La relevancia de esta ficha es doble: por un lado, documenta una técnica reproducible de poda consciente del idioma, con receta completa (imatrix, listas de expertos, scripts y JSON de benchmarks); por otro, advierte de que se trata de una cuantización de clase IQ1_M/IQ2 con un 70 % de expertos eliminados, verificada únicamente con tres prompts, por lo que no debe confundirse con un modelo de producción sin evaluación adicional.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mezcla de expertos), poda de 384 a 112 expertos por capa |
| Parámetros totales | no disponible (el autor no publica el recuento; el backbone ocupa 41,51 GiB en IQ1_M/IQ2) |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible (las pruebas se hicieron con `-c 2048`) |
| Tipos de cuantización | IQ1_M, IQ2_XS e IQ2_XXS mezclados por capa, heredados del origen ISTA-DASLab GSQ-RCO IQ2_XXS |
| Idiomas soportados | coreano (ko), inglés (en), chino (zh) |
| Licencia | MIT |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo es un transformer con capas de mezcla de expertos (MoE) de 40 capas. El autor no describe la arquitectura interna del modelo base, pero sí el proceso de poda: parte de la cuantización IQ2_XXS de 384 expertos publicada por ISTA-DASLab y aplica una selección de 112 expertos por capa sin recuantizar, copiando los tensores de forma bit-exacta. El resultado son 1.042 tensores en el shard 1, con tamaños de experto mezclados IQ1_M, IQ2_XS e IQ2_XXS.

La innovación principal es el método de selección. Primero se ejecuta `llama-imatrix` (build b13024) sobre el modelo completo de 384 expertos con 30 fragmentos de 512 tokens (15.360 tokens) de texto coreano, generando una imatrix con recuentos de enrutamiento y energía de activación por experto y capa. La puntuación coreana de cada experto es el producto de los tokens enrutados por la RMS de la entrada de su proyección down. Se bloquean los 24 mejores expertos coreanos de cada capa, más los 16 mejores según REAP de dos conjuntos públicos (cliecy y jackmaxwil), y el resto de plazas hasta 112 se rellenan maximizando el mínimo de retención entre cinco métricas (enrutamiento y REAP de ambos conjuntos, más enrutamiento coreano). El autor no documenta el entrenamiento del modelo base (número de tokens, composición del dataset, RLHF/DPO), solo la receta de poda.

## Capacidades

- Generación de texto en coreano, inglés y chino, con especial énfasis en preservar respuestas fluidas en coreano sin trucos de `logit_bias`.
- Razonamiento y generación de código: la prueba C del autor genera una función `is_prime` correcta con `math.isqrt`, aunque incumple la instrucción de "solo código".
- Soporte de etiquetas think y modo razonamiento, desactivable con `--reasoning off` en llama-server.
- Compatibilidad con llama.cpp y llama-server, incluyendo plantillas Jinja (`--jinja`).
- Capacidad multilingüe limitada a los tres idiomas declarados; no se documentan otros.
- No se documenta soporte de tool calling, function calling, agentes multi-paso, visión ni audio.

## Casos de uso

- Asistente conversacional en coreano: el modelo responde en coreano fluido a preguntas generales (prueba A: 334 tokens, 336 caracteres Hangul, sin caracteres Han ni Kana), lo que lo hace adecuado para prototipos de atención al cliente en ese idioma.
- Generación de código en entornos con recursos limitados: al ejecutarse en llama.cpp con cuantización IQ2, puede desplegarse en estaciones de trabajo sin GPU dedicada, como la del autor (Ryzen AI Max+ 395 con 64 GB de memoria unificada).
- Investigación sobre poda de MoE: la receta completa (imatrix coreana, listas de expertos, scripts `prune_ds41_v2_skipengram.py`, `optimize_experts.py`, `ko24sel.py`) permite reproducir y comparar selecciones de expertos.
- Evaluación de retención multilingüe: los JSON de benchmarks (`ko24-comparison.json`, `verify-ko24.json`) sirven para medir el impacto de la poda en el enrutamiento por idioma.
- Despliegue en CPU con `--n-cpu-moe 99`: el autor lo ejecuta íntegramente en CPU con `-ngl` y `--n-cpu-moe`, útil para entornos sin GPU.
- Pruebas de humo de calidad lingüística: verificar que un prune no degrada el idioma objetivo antes de invertir en evaluaciones completas.

## Benchmarks y rendimiento

El autor no publica benchmarks de tareas (MMLU, KMMLU, HumanEval, perplejidad). Solo proporciona métricas de retención de enrutamiento y una prueba de humo con tres prompts.

| Métrica | ULTRA-K112 anterior | KO24-K112 (este repo) |
|---|---:|---:|
| Retención de enrutamiento coreano, media | 34,69 % | 72,55 % |
| Retención de enrutamiento coreano, peor capa | 13,06 % (capa 35) | 61,46 % (capa 13) |
| Puntuación ponderada coreana, media | 37,11 % | 74,23 % |
| Puntuación ponderada coreana, peor capa | 14,09 % | 64,69 % |
| Enrutamiento multilingüe/general (cliecy) | 44,57 % | 43,48 % |
| Enrutamiento código/agéntico (jackmaxwil) | 44,57 % | 43,48 % |
| REAP multilingüe (cliecy) | 44,57 % | 43,48 % |
| REAP código/agéntico (jackmaxwil) | 61,29 % | 60,52 % |

Prueba de humo en llama-server (temperatura 0, semilla 1, máx. 500 tokens, `--reasoning off --jinja`, `-c 2048 --n-cpu-moe 99`, build b13024, Ryzen AI Max+ 395 con 64 GB de memoria unificada):

| Prompt | Resultado | Caracteres Han/Kana | Velocidad |
|---|---|---|---|
| A. Explicar atención a un principiante, en coreano | 334 tokens, coreano fluido (336 caracteres Hangul) | 0 / 0 | 4,15 tok/s |
| B. Saludar en coreano y decir que no sabe el tiempo | 20 tokens: "안녕하세요. 오늘 서울 날씨는 제가 알 수 없습니다." | 0 / 0 | 4,86 tok/s |
| C. "Escribe solo una función Python limpia y eficiente is_prime(n)" | 294 tokens | – | 2,84 tok/s |

El autor advierte que estas cifras son de retención de calibración, no de precisión en tareas, y que la prueba de humo no incluye perplejidad ni evaluaciones de contexto largo.

## Requisitos de hardware

- VRAM/memoria estimada: el backbone shard 1 ocupa 41,51 GiB; el shard 2 (tabla Engram) de 103 GiB no se incluye en el repo y debe obtenerse del modelo base.
- GPU recomendadas: no documentadas por el autor; por tamaño, requiere al menos 48 GB de memoria para el shard 1 en GPU (A100 80 GB, H100, o configuraciones multi-GPU).
- GPU de consumo: no cabe en una RTX 4090 (24 GB) para el shard 1 completo; posible con descarga parcial a CPU usando `--n-cpu-moe`.
- Despliegue: llama.cpp y llama-server (build b13024 probado); no se documenta vLLM, TGI ni Ollama.
- Latencia y throughput: 2,84–4,86 tok/s de generación en CPU (Ryzen AI Max+ 395, 64 GB de memoria unificada, con dos servidores de modelo residentes); no hay datos de GPU.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| DeepSeek-V4.1-Flash-KO24-K112 (este) | 112 de 384 expertos por capa | no disponible | MIT | GGUF | Poda consciente de coreano, IQ1_M/IQ2 |
| DeepSeek-V4.1-Flash-1017 (base) | 384 expertos por capa | no disponible | MIT (según repo base) | safetensors/GGUF | Modelo completo, mayor tamaño |
| ISTA-DASLab GSQ-RCO IQ2_XXS | 384 expertos por capa | no disponible | no disponible | GGUF | Cuantización de origen usada por el autor |
| DS41-EVO-ULTRA-K112 (anterior del autor) | 112 de 384 expertos por capa | no disponible | MIT | GGUF | Sin estadística coreana; retención coreana del 34,69 % |

No se dispone de datos de benchmarks de tareas para comparar rendimiento entre estas variantes.

## Limitaciones y advertencias

- El modelo ha eliminado el 70 % de los expertos y usa cuantización IQ1_M/IQ2, lo que degrada la calidad frente al modelo completo.
- Solo se han ejecutado tres prompts de verificación; no hay perplejidad, MMLU, KMMLU, HumanEval ni evaluación de contexto largo.
- En la prueba C el modelo no obedeció la instrucción de "solo código": escribió una versión defectuosa, la corrigió y añadió explicación.
- El shard 2 (tabla Engram, 103 GiB) no está incluido en el repo; sin él el modelo no es completamente funcional.
- El texto de calibración coreana no se redistribuye y su procedencia no está registrada, lo que limita la reproducibilidad exacta de la imatrix.
- Idiomas limitados a coreano, inglés y chino; no se documenta comportamiento en castellano.
- Riesgo de alucinación y sesgos del modelo base no evaluado en esta variante.
- Licencia MIT declarada, pero el autor no detalla restricciones adicionales del modelo base ni de los conjuntos de estadísticas REAP utilizados.
- El modelo tiene 0 descargas y 0 likes en el momento de la ficha; no hay validación comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/JunhoKang/DeepSeek-V4.1-Flash-KO24-K112-GGUF
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1017
- Dataset de estadísticas de poda cliecy: https://huggingface.co/datasets/cliecy/DeepSeek-V4.1-Flash-1017-pruning-eval
- Dataset de estadísticas REAP jackmaxwil: https://huggingface.co/datasets/jackmaxwil/DeepSeek-V4.1-Flash-REAP-stats
- llama.cpp: https://github.com/ggml-org/llama.cpp
