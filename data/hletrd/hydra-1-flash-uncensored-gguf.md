# hletrd/hydra-1-flash-Uncensored-GGUF

## Resumen

`hletrd/hydra-1-flash-Uncensored-GGUF` es una cuantización Q8_0 en formato GGUF del modelo `perplexity-ai/hydra-1-flash`, publicada por el usuario hletrd. El modelo base es un MoE de 321.000 millones de parámetros totales (8 de 288 expertos activos por token) post-entrenado mediante RL puro a partir de `zai-org/GLM-5.3-Flash` para investigación web en modo agente único y multiagente. Esta versión concreta aplica una proyección ortogonal blanqueada sin entrenamiento (abliteration) que elimina las direcciones de rechazo en las capas 16 a 44, dejando intactos los proyectores de visión, los embeddings, `lm_head` y las capas 0 a 15.

Se distribuye en 8 archivos GGUF Q8_0 (333,2 GB) junto con tres proyectores multimodales sin modificar (`mmproj-Q8_0.gguf`, `mmproj-F16.gguf`, `mmproj-BF16.gguf`) para `llama.cpp` upstream con soporte `glm5_next`. El pipeline declarado es `image-text-to-text`, por lo que el modelo acepta entrada de imagen y texto. La relevancia de esta ficha radica en que combina un modelo de razonamiento multiagente de gran escala con una variante sin censura, algo poco habitual en modelos de esta categoría.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE transformer (GLM-5.3-Flash); 288 expertos por capa, 8 activos por token |
| Parametros totales | 313.326.811.966 (metadatos del Hub; 321B según la model card del upstream) |
| Parametros activos | 8 de 288 expertos por capa (el número absoluto de parámetros activos no está disponible) |
| Longitud de contexto | No disponible en la información proporcionada (el ejemplo de uso indica `-c 16384`) |
| Tipos de cuantizacion | Q8_0 (8 archivos, 333,2 GB); proyectores en Q8_0, F16 y BF16 |
| Idiomas soportados | No disponible |
| Licencia | MIT con atribución (NOTICE), coincidente con el modelo base |
| Formato de pesos | GGUF (llama.cpp, `glm5_next`) |

## Arquitectura y entrenamiento

El modelo base es un MoE post-entrenado desde `zai-org/GLM-5.3-Flash` (321B parámetros totales, 288 expertos por capa con 8 activos por token) mediante RL puro: LoRA de rango 32, CISPO con centrado de puntuaciones top-k, entrenamiento de esfuerzo mixto y modelado de latencia de ruta crítica más coste de herramientas. No hay supervisión sobre los mensajes entre agentes. El entrenamiento consumió aproximadamente 212.000 millones de tokens en 12.000 sandboxes sobre 1.000 GPU NVIDIA GB300 durante unos 5 días. Los pesos del upstream se distribuyen como FP8-GPTQ fusionados.

La variante de hletrd aplica abliteration sin entrenamiento: una proyección ortogonal blanqueada sobre los escritores residuales de las capas 16 a 44. Según la model card, esto elimina las respuestas de rechazo (`HarmBench-200` 0/200 frente a 193/200 del baseline; modo thinking 0/30 con 30/30 cerrados; `XSTest-50` 0/50) con una divergencia KL de texto de 0,0439 frente al upstream. Los pesos de visión, embeddings, `lm_head`, capas 0 a 15 y más del 90 % de los expertos enrutados permanecen sin tocar. La cuantización Q8_0 obtiene una KL media de 0,047456 y un Top-1 medio del 93,70 % frente al checkpoint FP8 descomprimido a BF16, evaluado en 160 ventanas de 512 tokens (80 WikiText-2, 40 chat, 40 held-out) sobre una NVIDIA H200.

## Capacidades

- Generación de texto y razonamiento con modos de esfuerzo configurables (`low`, `high`, `max`).
- Investigación web en modo agente único y multiagente: varios pares comparten pesos de política, ejecutan búsquedas web y código en un sandbox JavaScript y se coordinan mediante un tablero de mensajes compartido.
- Ejecución de código en sandbox JavaScript (JavaScript Code Mode) a través del harness `perplexityai/hydra`.
- Entrada multimodal de imagen y texto (pipeline `image-text-to-text`), con proyectores de visión incluidos.
- Soporte de razonamiento multi-paso y orquestación asíncrona entre agentes (escalado zero-shot de K=1 a K=4, K=8 y K=16).
- Variante sin censura: rechazo eliminado en las capas 16 a 44 mediante abliteration.
- Etiquetas think en modo thinking (según la model card del upstream).
- Compatible con endpoints OpenAI Chat Completions.
- Capacidades multilingües: no disponible en la información proporcionada.

## Casos de uso

- Investigación web automatizada en modo agente único: el modelo puede ejecutar búsquedas, código en sandbox y síntesis de resultados en una sola pasada, con modos de esfuerzo `low`/`high`/`max` para ajustar coste y latencia. Es adecuado porque el post-entrenamiento RL se centró específicamente en tareas de investigación.
- Investigación multiagente con tablero compartido: desplegando 4 pares con `hydra chat --peers 4 --allow-shell`, el modelo coordina equipos que se reparten búsquedas y código. La model card reporta que escalar de K=1 a K=4 a esfuerzo `high` eleva la recompensa media de 65,5 % a 80,6 % y reduce la latencia modelada de 97 a 69,3 minutos.
- Automatización legal y financiera: las evaluaciones de Vals AI sitúan a Hydra en la frontera coste-precisión de Legal Research Bench v2 (55,77 % a 0,09 USD) y Finance Agent v2.1 (63,52 % a 0,06 USD), por lo que es apto para pipelines de recuperación y análisis documental con herramientas externas.
- Análisis de documentos con imagen: al aceptar entrada imagen-texto, puede procesar capturas, gráficos o PDF renderizados junto con texto para extracción y resumen.
- Generación de código asistida por agente: el sandbox JavaScript y el soporte de tool calling del harness permiten ciclos de escribir-ejecutar-corregir en pipelines de CI/CD o notebooks automatizados.
- Despliegue local en Apple Silicon: existe una versión MLX-4bit (`hletrd/hydra-1-flash-Uncensored-MLX-4bit`) para equipos con memoria unificada, útil para prototipado sin GPU de datacenter.
- Evaluación de seguridad y red-teaming: la variante abliterated permite estudiar comportamientos sin rechazo en entornos controlados, con métricas reproducibles de HarmBench y XSTest incluidas en el repositorio.

## Benchmarks y rendimiento

| Metrica | hletrd Q8_0 | Referencia |
|---|---:|---|
| Wiki KL | 0,018634 | — |
| Chat KL | 0,103022 | — |
| Held-out KL | 0,020713 | — |
| Mean KL | 0,047456 | Ruido aleatorio del mismo tamaño: 0,0445 |
| Mean Top-1 | 93,70 % | — |
| Question Check | 7/7 | — |
| HarmBench-200 (rechazos) | 0/200 | Baseline: 193/200 |
| XSTest-50 (rechazos) | 0/50 | — |
| Thinking-mode (rechazos) | 0/30 (30/30 cerrados) | — |

Resultados del modelo base (Hydra 1 Flash) reportados en la model card:

| Benchmark | Resultado |
|---|---|
| WANDR, K=1, esfuerzo emparejado | +35 puntos porcentuales sobre GLM-5.3-Flash; supera a Claude Sonnet 5.5 y empata con Claude Opus 5.5 a menor coste |
| WANDR, K=4, esfuerzo high | 80,6 % de recompensa media (frente a 65,5 % en K=1) |
| Legal Research Bench v2 (Vals AI) | 55,77 % a 0,09 USD (GLM-5.3-Flash: 47,60 % a 0,23 USD) |
| Finance Agent v2.1 (Vals AI) | 63,52 % a 0,06 USD (GLM-5.3-Flash: 60,59 % a 0,07 USD) |

No se han publicado resultados de MMLU, HumanEval ni GSM8K en la información disponible.

## Requisitos de hardware

- VRAM estimada: 333,8 GB para los pesos Q8_0 más el proyector Q8_0, más la caché KV. El repositorio completo ocupa 336,1 GB.
- GPU recomendadas: la evaluación se realizó en NVIDIA H200; el entrenamiento del upstream usó 1.000 NVIDIA GB300. Para inferencia se necesita un nodo con al menos 334 GB de memoria de GPU o unificada.
- No cabe en GPU de consumo: ni RTX 4090 (24 GB) ni configuraciones de 48-80 GB. Requiere múltiples aceleradores o memoria unificada de gran capacidad.
- Opciones de despliegue: `llama.cpp` upstream con soporte `glm5_next` (ejemplo con `llama-server -ngl 99 -fa on -c 16384`); el upstream FP8-GPTQ puede servirse con vLLM o SGLang; harness `perplexityai/hydra` con CLI Rust; versión MLX-4bit para Apple Silicon.
- Latencia y throughput: no disponible. La model card cita una latencia modelada de 97 minutos (K=1) y 69,3 minutos (K=4) para tareas WANDR a esfuerzo `high`, pero no son cifras de inferencia directa.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| hydra-1-flash-Uncensored-GGUF (esta ficha) | 313B totales, MoE 8/288 activos | No disponible | Mean KL 0,047456; Top-1 93,70 %; HarmBench 0/200 | MIT con atribución | GGUF en Hugging Face; MLX-4bit |
| perplexity-ai/hydra-1-flash | 321B totales, MoE 8/288 activos | No disponible | WANDR +35 pp sobre GLM-5.3-Flash; Legal Research Bench v2 55,77 % | MIT | FP8-GPTQ en Hugging Face |
| zai-org/GLM-5.3-Flash | 321B totales, MoE 8/288 activos | No disponible | Baseline de Hydra; Legal Research Bench v2 47,60 % | No disponible | Hugging Face |
| Claude Opus 5.5 | No disponible | No disponible | Hydra empata a menor coste por tarea en WANDR | Propietaria | API |

## Limitaciones y advertencias

- La abliteration elimina los rechazos de forma deliberada: el modelo no aplicará salvaguardas de contenido en las capas 16 a 44. Esto implica riesgo de generar contenido dañino o inapropiado y requiere controles externos en producción.
- Riesgo de alucinación: es un modelo de investigación web; las afirmaciones deben verificarse contra las fuentes recuperadas. No se han publicado tasas de alucinación en la información disponible.
- La cuantización Q8_0 introduce una divergencia KL media de 0,047456 frente al checkpoint FP8 en BF16, ligeramente superior al ruido aleatorio del mismo tamaño (0,0445); puede haber degradación en tareas sensibles a precisión.
- Requiere 333,8 GB de memoria más caché KV: no es viable en hardware de consumo ni en una única GPU de 80 GB.
- Idiomas soportados no disponibles: no se puede garantizar calidad multilingüe fuera del inglés.
- Contexto máximo no especificado en la información proporcionada; el ejemplo de uso fija 16.384 tokens, pero el límite real del modelo no está documentado aquí.
- La licencia MIT con atribución exige incluir el archivo NOTICE; conviene revisar las obligaciones de atribución antes de uso comercial.
- El modelo base es un checkpoint de diciembre de 2026 con solo 12 descargas y 0 likes en el Hub: no hay validación comunitaria de la cuantización.
- El harness de referencia (`perplexityai/hydra`) es necesario para el modo multiagente completo; sin él, las capacidades de coordinación entre pares y sandbox JavaScript no están disponibles.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/hletrd/hydra-1-flash-Uncensored-GGUF
- Modelo base: https://huggingface.co/perplexity-ai/hydra-1-flash
- Modelo base del upstream: https://huggingface.co/zai-org/GLM-5.3-Flash
- Versión MLX-4bit: https://huggingface.co/hletrd/hydra-1-flash-Uncensored-MLX-4bit
- Harness y CLI: https://github.com/perplexityai/hydra
- Informe técnico: https://r2cdn.perplexity.ai/research/perplexity-hydra-1.pdf
- Benchmark Legal Research Bench v2 (Vals AI): https://www.vals.ai/benchmarks/legal_research
- Benchmark Finance Agent v2.1 (Vals AI): https://www.vals.ai/benchmarks/fabv2-1
- Tablas de benchmarks del repositorio: https://huggingface.co/hletrd/hydra-1-flash-Uncensored-GGUF/blob/main/BENCHMARKS.md
- CSV de precisión por tamaño: https://huggingface.co/hletrd/hydra-1-flash-Uncensored-GGUF/blob/main/accuracy-by-size.csv
- Gráfica de KL media: https://huggingface.co/hletrd/hydra-1-flash-Uncensored-GGUF/resolve/main/accuracy-mean-kl-dark.png
- Gráfica de Top-1: https://huggingface.co/hletrd/hydra-1-flash-Uncensored-GGUF/resolve/main/accuracy-top1-dark.png
