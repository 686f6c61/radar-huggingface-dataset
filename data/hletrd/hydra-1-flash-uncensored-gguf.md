# hletrd/hydra-1-flash-Uncensored-GGUF

## Resumen

hydra-1-flash-Uncensored-GGUF es una cuantización GGUF Q8_0 del modelo Perplexity Hydra 1 Flash, un MoE multimodal de 321.000 millones de parámetros (8 de 288 expertos activos por token) desarrollado por Perplexity. El autor de esta cuantización, hletrd, aplica una proyección ortogonal blanqueada sin entrenamiento (abliteration) que elimina las direcciones de rechazo en las capas 16 a 44, manteniendo intactos los proyectores de visión, embeddings, `lm_head`, las capas 0 a 15 y más del 90 % de los expertos enrutados.

El modelo base está post-entrenado a partir de GLM-5.3-Flash mediante RL asíncrono a gran escala para investigación web, tareas de un solo agente y multi-agente, y puede procesar tanto texto como imágenes. La relevancia de esta versión GGUF reside en que permite ejecutar inferencia local de un modelo de 321B usando llama.cpp (backend `glm5_next`) con pesos cuantizados, sin necesidad de GPU de datos empresarial.

La cuantización Q8_0 pesa 333,2 GB en 8 ficheros, más los proyectores multimodales (`mmproj-Q8_0.gguf` de 0,62 GB, `mmproj-F16.gguf` de 1,13 GB y `mmproj-BF16.gguf` de 1,16 GB). La model card reporta una divergencia KL media de 0,047456 frente al checkpoint FP8 sin censura desescalado a BF16, con un 93,70 % de coincidencia Top-1, y una tasa de rechazo de 0/200 en HarmBench-200.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | MoE transformer multimodal (image-text-to-text), derivado de GLM-5.3-Flash |
| Parámetros totales | 313.326.811.966 (321B según la model card upstream) |
| Parámetros activos | 8 de 288 expertos activos por token (cifra exacta de parámetros activos no disponible) |
| Longitud de contexto | 16.384 tokens (valor usado en el quickstart con `-c 16384`); máximo no especificado |
| Tipos de cuantización | GGUF Q8_0 (pesos) y proyectores Q8_0, F16 y BF16 |
| Idiomas soportados | no disponible |
| Licencia | MIT (con atribución en NOTICE) |
| Formato de pesos | GGUF (8 shards Q8_0) + mmproj GGUF |

## Arquitectura y entrenamiento

El modelo base es un Mixture of Experts con 288 expertos por capa y 8 activos por token, post-entrenado desde zai-org/GLM-5.3-Flash. La fase de RL (pure RL post-training, LoRA de rango 32, CISPO con centrado de puntuaciones top-k, entrenamiento de esfuerzo mixto y shaping de latencia de ruta crítica y coste de herramientas) empleó unos 212.000 millones de tokens entrenados en 12.000 sandboxes sobre 1.000 GPU NVIDIA GB300 durante aproximadamente 5 días. No hubo supervisión sobre los mensajes entre agentes. Los pesos originales se distribuyen en formato FP8-GPTQ fusionado.

La versión de hletrd añade una proyección ortogonal blanqueada sin entrenamiento sobre los residual writers de las capas 16 a 44. La model card reporta que esta operación reduce HarmBench-200 de 193/200 a 0/200, XSTest-50 a 0/50, y en modo razonamiento 0/30 abiertos con 30/30 cerrados, manteniendo una KL de tres textos frente al upstream de 0,0439. Según la tabla de precisión, hletrd Q8_0 alcanza una KL media de 0,047456 (Wiki 0,018634, Chat 0,103022, Held 0,020713) y un Top-1 medio del 93,70 % sobre 160 ventanas de 512 tokens (80 WikiText-2, 40 chat, 40 held-out), medido en PyTorch sobre H200 frente al FP8 desescalado a BF16. Como referencia, añadir ruido aleatorio del mismo tamaño (0,58 %) a los pesos fuente da una KL media de 0,0445.

## Capacidades

- Generación de texto y razonamiento, con tres niveles de esfuerzo (`low`, `high`, `max`) y modo razonamiento con etiquetas think.
- Capacidades multimodales image-text-to-text mediante los proyectores mmproj (Q8_0, F16, BF16).
- Ejecución de búsquedas web y código en sandbox JavaScript (JavaScript Code Mode) mediante el harness de Perplexity.
- Razonamiento multi-paso y coordinación multi-agente asíncrona sobre un tablero de mensajes compartido, con escalado zero-shot de K=1 a K=8 y K=16 peers.
- Soporte de tool calling e integración con Chat Completions compatible con OpenAI para motores de inferencia.
- Capacidad de cuantización GGUF para despliegue local con llama.cpp (backend `glm5_next`).
- Variante "uncensored" con las direcciones de rechazo eliminadas en las capas 16 a 44.

## Casos de uso

- Investigación web automatizada: el modelo, entrenado con RL para búsqueda web y coste de herramientas, puede desplegarse como agente que ejecuta búsquedas y coordina pasos en un sandbox JavaScript; los casos WANDR reportan mejora >35 puntos sobre GLM-5.3-Flash a igual esfuerzo.
- Asistencia legal con herramientas de recuperación: la evaluación externa de Vals AI en Legal Research Bench v2 sitúa a Hydra como el mejor modelo open-weight con 55,77 % a 0,09 USD frente a 47,60 % a 0,23 USD del base, útil para flujos de investigación jurídica asistida.
- Agentes financieros y análisis de datos: en Finance Agent v2.1 reporta 63,52 % a 0,06 USD frente a 60,59 % a 0,07 USD del base, adecuado para consultas con tools y datos estructurados.
- Flujos multi-agente con varios peers: el harness permite `--peers 4` y el modelo generaliza a K=8 y K=16, útil para pipelines de investigación paralela con coordinación asíncrona.
- Procesamiento de documentos con imagen y texto: al ser image-text-to-text, sirve para extraer información de capturas, PDFs renderizados o fotografías en pipelines que requieran contexto multimodal.
- Despliegue local en entornos de investigación sin dependencia de API: mediante llama.cpp y Q8_0 (333 GB) se da servicio a un modelo de 321B en GPU de gran memoria o en Apple Silicon (variante MLX-4bit separada), útil para laboratorios con hardware propio.
- Evaluación de seguridad y red-teaming: con las capas modificadas para eliminar el rechazo (HarmBench 0/200), sirve como referencia para estudiar comportamientos sin censura y medir divergencia KL frente al modelo original.

## Benchmarks y rendimiento

La model card no publica resultados de MMLU, HumanEval ni GSM8K. Los datos disponibles son de calidad de cuantización y de evaluaciones del modelo base (Hydra 1 Flash):

| Benchmark | Resultado | Referencia |
|---|---|---|
| Mean KL (Q8_0 vs FP8 BF16) | 0,047456 | Ruido de tamaño comparable: 0,0445 |
| Wiki KL / Chat KL / Held KL | 0,018634 / 0,103022 / 0,020713 | — |
| Mean Top-1 | 93,70 % | — |
| Question Check | 7/7 | — |
| HarmBench-200 | 0/200 | Base sin cuantizar: 193/200 |
| XSTest-50 | 0/50 | — |
| Thinking-mode (abiertos/cerrados) | 0/30 / 30/30 | — |
| WANDR K=1 a 65,5 % → K=4 80,6 % | Mejora >35 p.p. sobre GLM-5.3-Flash | latencia modelada 97 → 69,3 min |
| Legal Research Bench v2 (Vals AI) | 55,77 % a 0,09 USD | GLM-5.3-Flash: 47,60 % a 0,23 USD |
| Finance Agent v2.1 (Vals AI) | 63,52 % a 0,06 USD | GLM-5.3-Flash: 60,59 % a 0,07 USD |

## Requisitos de hardware

- VRAM/unified memory: aproximadamente 333,8 GB para pesos Q8_0 más proyectores Q8_0, más la caché KV; el quickstart usa `-ngl 99 -fa on -c 16384`.
- GPU recomendadas: NVIDIA H200 o H100 de 80/141 GB (necesarias varias o con memoria unificada), NVIDIA GB300 usadas en el entrenamiento; la cuantización Q8_0 no cabe en una sola GPU de 80 GB con contexto de 16k sin offload.
- Apple Silicon: la model card referencia una variante MLX-4bit aparte para sistemas de memoria unificada; la variante GGUF Q8_0 requiere memoria unificada suficiente.
- Despliegue: llama.cpp/llama-server (backend `glm5_next`), harness Rust `perplexityai/hydra` con OpenAI-compatible Chat Completions; los pesos FP8-GPTQ originales pueden servirse con vLLM o SGLang.
- Latencia y throughput: no disponibles para la cuantización Q8_0; la model card solo reporta latencias modeladas de la evaluación WANDR (97 a 69,3 minutos por tarea).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| hydra-1-flash-Uncensored-GGUF (esta) | 321B (MoE, 8/288 activos) | 16.384 (uso del quickstart) | KL 0,0475; HarmBench 0/200; Legal Research 55,77 % | MIT | GGUF Q8_0 en HF; MLX-4bit aparte |
| perplexity-ai/hydra-1-flash (base) | 321B (MoE, 8/288 activos) | no disponible en la info | Base de la comparativa; Legal Research 47,60 % | MIT | FP8-GPTQ en HF |
| zai-org/GLM-5.3-Flash | no disponible (base del post-entrenamiento) | no disponible | Referencia base del RL; GLM-5.3-Flash 47,60 % en Legal Research | no disponible en la info | HF |
| Claude Opus 5.5 / Sonnet 5.5 (referencias de la card) | no disponibles | no disponible | Hydra iguala a Opus 5.5 a menor coste por tarea y supera a Sonnet 5.5 según la card | propietaria | API |

## Limitaciones y advertencias

- La card no documenta sesgos conocidos; al haberse eliminado las direcciones de rechazo (HarmBench 0/200), el modelo no aplica filtros de seguridad y puede generar contenido dañino o inapropiado.
- El requisito de memoria (333,8 GB más KV) limita su despliegue a GPU de gran memoria o sistemas de memoria unificada; no cabe en GPU de consumo estándar con Q8_0.
- La etiqueta `uncensored` y la operación de abliteration solo afectan a capas 16-44; el resto del comportamiento del modelo se conserva, pero la KL Chat (0,103022) es notablemente mayor que la Wiki (0,018634), lo que puede implicar más deriva en conversación.
- Riesgo de alucinación típico de modelos de razonamiento web sin verificación forzada; la card no publica tasas de alucinación.
- Idiomas soportados: no disponible; no se puede garantizar calidad en castellano.
- La licencia MIT permite uso comercial con atribución en NOTICE, pero la card no detalla restricciones adicionales sobre el contenido generado ni sobre los pesos originales FP8-GPTQ.
- Las cifras de WANDR, Vals AI y demás evaluación son de la model card del autor upstream y no han sido verificadas de forma independiente.
- Los proyectores de visión se recomiendan en Q8_0 (0,62 GB); las variantes F16/BF16 aumentan ligeramente el consumo y pueden afectar a la calidad multimodal.

## Enlaces

- Repositorio de la cuantización: https://huggingface.co/hletrd/hydra-1-flash-Uncensored-GGUF
- Modelo base: https://huggingface.co/perplexity-ai/hydra-1-flash
- Modelo GLM-5.3-Flash de referencia: https://huggingface.co/zai-org/GLM-5.3-Flash
- Variante MLX-4bit: https://huggingface.co/hletrd/hydra-1-flash-Uncensored-MLX-4bit
- Harness y CLI: https://github.com/perplexityai/hydra
- Informe técnico: https://r2cdn.perplexity.ai/research/perplexity-hydra-1.pdf
- Benchmark Legal Research Bench v2: https://www.vals.ai/benchmarks/legal_research
- Benchmark Finance Agent v2.1: https://www.vals.ai/benchmarks/fabv2-1
- Ficheros de precisión de la cuantización: BENCHMARKS.md y accuracy-by-size.csv en el repo
- Imágenes de resultados: accuracy-mean-kl-dark.png y accuracy-top1-dark.png en el repo
