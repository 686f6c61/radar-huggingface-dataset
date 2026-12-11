# drillable/Kimi-K2.7-Code-REAP-160E-INT4

## Resumen

Kimi-K2.7-Code-REAP-160E-INT4 es una versión podada y cuantizada del modelo de código Kimi-K2.7-Code de Moonshot AI, publicada por el usuario drillable bajo el apodo Drillable-3D. El modelo original es un transformer de tipo Mixture-of-Experts (MoE) con arquitectura DeepSeek-V3 (etiqueta kimi_k25 en vLLM) y 384 expertos enrutados por capa a lo largo de 61 capas. Esta variante reduce el número de expertos enrutados de 384 a 160 por capa mediante la técnica REAP-Sum, conservando el top-k=8, la atención MLA, los expertos compartidos y la cuantización INT4 nativa del modelo base con formato compressed-tensors.

El resultado es un checkpoint de 244,02 GiB (frente a los 554,3 GiB del padre, una reducción del 56,0 %) que cabe en 2× H200 con vLLM 0.35.0 estándar, sin kernels personalizados. La model card reporta que el modelo podado es estadísticamente indistinguible del original en una muestra de 40 incidencias de SWE-bench_Verified (25/40 frente a 28/40, McNemar exacto p = 0,375), aunque con un ligero descenso de precisión absoluta.

La relevancia de esta ficha radica en que demuestra una vía práctica para desplegar un modelo de código de gran escala en hardware mucho más modesto que el requerido por el original, manteniendo un rendimiento competitivo frente a alternativas como DeepSeek-V3.2 o Qwen3.8-Flash-Next-FP8 en tareas de resolución de incidencias reales de repositorio.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer MoE con atención MLA (familia DeepSeek-V3, etiqueta kimi_k25 en vLLM) |
| Parámetros totales | no disponible (el modelo base tiene 384 expertos × 61 capas; esta variante conserva 160 expertos enrutados por capa) |
| Parámetros activos | no disponible (top-k = 8 expertos enrutados por token, igual que el padre) |
| Longitud de contexto | 32.768 tokens configurados en el ejemplo de despliegue; la model card menciona 56.384 tokens de caché KV MLA en 2× H200 con vLLM 0.35.0 |
| Tipos de cuantización | INT4 simétrica con grupo g=32 (compressed-tensors nativo, preservado bit a bit del padre) |
| Idiomas soportados | no disponible |
| Licencia | modified-mit (heredada de moonshotai/Kimi-K2.7-Code) |
| Formato de pesos | safetensors (compressed-tensors), compatible con vLLM |
| Tamaño del repo | 98,9 GB (según Hugging Face); 244,02 GiB de checkpoint desplegado según la model card |
| Expertos enrutados por capa | 160 (podados desde 384, −58,3 %) |
| Capas MoE | 60 (de 61 capas totales) |
| Top-k de enrutamiento | 8 |
| Hardware mínimo recomendado | 2× H200 o 4× H100 80 GB |

## Arquitectura y entrenamiento

El modelo es un transformer MoE con atención MLA (Multi-head Latent Attention) y enrutamiento disperso top-8, siguiendo el linaje arquitectónico DeepSeek-V3 que vLLM identifica con la etiqueta kimi_k25. El checkpoint base Kimi-K2.7-Code cuenta con 384 expertos enrutados por capa en 61 capas; esta variante conserva 160 expertos por capa en 60 capas MoE, manteniendo intactos los expertos compartidos, la atención MLA y la cuantización INT4 g=32 original. No se ha reentrenado ni recuantizado el modelo: la poda se aplica sobre los pesos ya empaquetados.

La selección de expertos se realizó mediante REAP-Sum (Σ w_tok · ‖out_e‖₂), una métrica de saliencia calculada con calibración en streaming capa a capa sobre 1× H200, procesando un shard de ~8,8 GiB cada vez. El conjunto de calibración estuvo compuesto al 87,5 % por código Python real de repositorios y al 12,5 % por fragmentos de casos límite, reteniendo el 91,93 % de la masa de activación enrutada media frente al 86,47 % de la alternativa Router-Mass. Se conservaron los 160 expertos con mayor REAP-Sum por capa, con una similitud coseno media de salida por capa de 0,8727. No se reporta información sobre el volumen de tokens de entrenamiento original ni sobre fases de RLHF o DPO en la información disponible.

## Capacidades

- Generación de texto y razonamiento con modo de pensamiento (etiquetas think), heredado del modelo base Kimi-K2.7-Code.
- Generación y depuración de código en Python, con evaluación específica en incidencias reales de Django y SymPy.
- Resolución de tareas de ingeniería de software a nivel de repositorio (aplicación de parches, ejecución de tests, depuración multiarchivo).
- Soporte de tool calling y function calling mediante los parsers kimi_k2 de vLLM (--tool-call-parser kimi_k2).
- Soporte de razonamiento multi-paso y agentes, con parser de razonamiento dedicado (--reasoning-parser kimi_k2).
- Capacidades multimodales desactivadas en el despliegue recomendado (--limit-mm-per-prompt '{"image": 0, "video": 0}'), aunque la clase KimiK25ForConditionalGeneration del padre las contempla.
- Capacidades multilingües: no disponibles en la información proporcionada.

## Casos de uso

- Resolución automática de incidencias en repositorios Python: el modelo puede recibir un issue de GitHub junto con el árbol del repositorio y generar un parche aplicable, como demuestra su evaluación en 40 incidencias reales de Django y SymPy con un 62,5 % de resolución. Es adecuado por su contexto de 32K tokens y su capacidad de razonamiento multi-paso.
- Asistente de depuración multiarchivo en IDE: con max_tokens ≥ 8.192 (recomendado 12.000+) el modelo completa cadenas de razonamiento largas antes de emitir el parche, lo que permite integrarlo en flujos de edición asistida donde se requiere explorar varios ficheros.
- Generación de tests unitarios y parches de corrección en pipelines de CI/CD: el soporte de tool calling y los parsers kimi_k2 permiten conectarlo a herramientas de ejecución de tests y aplicar correcciones automáticas sobre fallos detectados.
- Migración y refactorización de código legacy: su ventana de contexto y su entrenamiento orientado a código de repositorio lo hacen apto para tareas de transformación de bases de código extensas, ejecutadas por lotes en 2× H200.
- Agente de soporte técnico para desarrolladores: puede gestionar conversaciones multi-turno con contexto largo (hasta 32K tokens configurados) y razonamiento explícito, útil en mesas de ayuda internas de ingeniería.
- Automatización de revisión de pull requests: el modelo puede analizar diffs y generar comentarios o parches sugeridos, integrándose en flujos de revisión con tool calling para consultar el historial del repositorio.
- Despliegue en infraestructura contenida: al caber en 2× H200 o 4× H100 80 GB con vLLM estándar, es adecuado para equipos que no disponen de clústeres de 8 GPU pero necesitan un modelo de código de gran escala.

## Benchmarks y rendimiento

Resultados reportados en la model card sobre 40 incidencias verificadas de SWE-bench_Verified (24 de django/django y 16 de sympy/sympy), con el mismo grader de pytest en git-worktree aislado:

| Modelo | Tamaño | Hardware | t/s a 4K | t/s a 24K | Parches aplicados | SWE-bench_Verified (40) | Django / SymPy |
|---|---|---:|---:|---:|---:|---:|---|
| moonshotai/Kimi-K2.7-Code (384E × 61L) | 554,30 GiB | 8× H200 / 4× H200 mín. | — | — | 37/40 (92,5 %) | 28/40 (70,0 %) | 18/24 / 10/16 |
| drillable/Kimi-K2.7-Code-REAP-160E-INT4 | 244,02 GiB | 2× H200 | 97,8 | 50,9 | 30/40 (75,0 %) | 25/40 (62,5 %) | 17/24 / 8/16 |
| DeepSeek-V3.2 (671B) | ~671 GiB | 8× H200 | — | — | 35/40 (87,5 %) | 24/40 (60,0 %) | — |
| Qwen/Qwen3.8-Flash-Next-FP8 (512E × 48L) | 172,80 GiB | 2× H200 | 167,9 | 120,9 | 36/40 (90,0 %) | 22/40 (55,0 %) | — |
| Qwen/Qwen3.8-27B-FP8 (denso) | 28,75 GiB | 1× H100 | 84,4 | 35,2 | 40/40 (100 %) | 21/40 (52,5 %) | — |
| GLM-5.3 | — | API | — | — | — | 12/40 (30,0 %) | — |

El análisis pareado McNemar entre el modelo podado y su padre sobre las 40 incidencias da 24 resueltas por ambos, 1 solo por el podado y 4 solo por el padre, con p exacto bilateral de 0,375. Cuando el modelo podado emite un parche (30/40), resuelve el 83,3 % de los parches aplicados. Con decodificación greedy (temperature=0,0) se producen bucles de repetición de etiquetas think que truncan 13/40 casos a 12K tokens; con la configuración oficial (temperature=1,0, top_p=0,95) los truncamientos bajan a 5/40.

## Requisitos de hardware

- VRAM estimada: 244,02 GiB de checkpoint total, distribuidos en 123,12 GiB por GPU en 2× H200 con 56.384 tokens de caché KV MLA en vLLM 0.35.0.
- GPU recomendadas: 2× H200 (configuración de referencia) o 4× H100 80 GB con --tensor-parallel-size 4. El número de expertos (160) es divisible entre TP = 1, 2, 4 y 8.
- GPU de consumo: no cabe en GPU de consumo; el tamaño del checkpoint y la necesidad de tensor-parallel lo excluyen de RTX 4090 o similares.
- Opciones de despliegue: vLLM estándar (0.35.0 en la referencia) con --trust-remote-code, --tool-call-parser kimi_k2 y --reasoning-parser kimi_k2. No se mencionan llama.cpp, Ollama ni TGI en la información disponible.
- Latencia y throughput reportados: 97,8 t/s con lote 1 y contexto 4K; 50,9 t/s con lote 1 y contexto 24K en 2× H200. Frente a Qwen3.8-27B-FP8, es 1,45× más rápido a 24K (50,9 frente a 35,2 t/s).

## Comparativa con modelos similares

| Modelo | Parámetros / expertos | Contexto | SWE-bench_Verified (40) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Kimi-K2.7-Code-REAP-160E-INT4 | 160 expertos enrutados × 60 capas MoE, INT4 | 32K configurado | 25/40 (62,5 %) | modified-mit | Hugging Face, vLLM |
| moonshotai/Kimi-K2.7-Code | 384 expertos × 61 capas, INT4 | no disponible | 28/40 (70,0 %) | modified-mit | Hugging Face, vLLM |
| DeepSeek-V3.2 | 671B | no disponible | 24/40 (60,0 %) | no disponible | Hugging Face |
| Qwen3.8-Flash-Next-FP8 | 512 expertos × 48 capas, FP8 | no disponible | 22/40 (55,0 %) | no disponible | Hugging Face |
| Qwen3.8-27B-FP8 | 27B denso, FP8 | no disponible | 21/40 (52,5 %) | no disponible | Hugging Face |

El modelo podado se sitúa entre el padre (70,0 %) y DeepSeek-V3.2 (60,0 %) en precisión absoluta, pero con un coste de hardware muy inferior al padre (2× H200 frente a 8× H200). Frente a Qwen3.8-27B-FP8, gana 10 puntos porcentuales de precisión y es 1,45× más rápido a 24K, aunque requiere 2× H200 frente a 1× H100. La licencia modified-mit del linaje Kimi es más permisiva que la de los competidores, cuya licencia no se detalla en la información disponible.

## Limitaciones y advertencias

- La poda se calibró específicamente con código Python (87,5 % código real de repositorio, 12,5 % casos límite); el rendimiento en chat general, escritura creativa o conocimiento multilingüe puede degradarse más que en tareas de código.
- La decodificación greedy (temperature=0,0) provoca bucles de repetición de etiquetas think; es obligatorio usar temperature=1,0 y top_p=0,95 según la configuración oficial del padre, con max_tokens ≥ 8.192 (recomendado 12.000+) para depuración multiarchivo.
- Riesgo de alucinación inherente a los modelos de lenguaje; no se reportan evaluaciones específicas de sesgo en la información disponible.
- La licencia modified-mit hereda las restricciones del modelo base moonshotai/Kimi-K2.7-Code; deben revisarse los términos del fichero LICENSE antes de uso comercial.
- El modelo está especializado en código; no se han publicado resultados de benchmarks generales (MMLU, GSM8K, HumanEval) en la información disponible.
- El despliegue requiere --trust-remote-code y la clase KimiK25ForConditionalGeneration de vLLM; no se garantiza compatibilidad con otras herramientas de inferencia.
- El checkpoint ocupa 244,02 GiB, lo que exige hardware de centro de datos; no es desplegable en GPU de consumo.
- El modelo tiene 0 descargas y 0 likes en Hugging Face en el momento de la consulta, por lo que carece de validación comunitaria independiente.

## Enlaces

- Hugging Face: https://huggingface.co/drillable/Kimi-K2.7-Code-REAP-160E-INT4
- Modelo base: https://huggingface.co/moonshotai/Kimi-K2.7-Code
- Licencia del modelo base: https://huggingface.co/moonshotai/Kimi-K2.7-Code/blob/main/LICENSE
