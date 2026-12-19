# cooler8/yejin-korean-8b-v4-instruct

## Resumen

Yejin-Korean-8B-v4-Instruct es un modelo de lenguaje de 7.241.740.288 parametros (~7,24 B) especializado en coreano, desarrollado por cooler8 (Yejin AI R&D) como version instruct y de razonamiento de su modelo base `cooler8/yejin-korean-8b-v4-base`. Se presenta como un modelo "soberano" de linaje 100 % from-scratch, entrenado sobre 212,17 mil millones de tokens y afinado mediante 42 fases autonomizadas de post-entrenamiento (85+ iteraciones) con SFT, RLVR y tecnicas de merging TIES.

Su relevancia radica en que declara superar a Kanana-1.5-8B-Instruct-2505 en +10,17 puntos porcentuales sobre el mismo harness de evaluacion de 8 ejes (K-AI 7-Bench Strict: 44,26 % frente a 34,09 %), con mejoras especialmente marcadas en razonamiento multi-paso en coreano (Ko-MuSR: +42,53 pp) y sentido comun coreano (Com2-Ko: +13,40 pp). Incorpora un modo de razonamiento conciso en coreano nativo (etiquetas think) y se distribuye bajo licencia Apache-2.0, con versiones GGUF para despliegue local en GPU de consumo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo Qwen3 (tag `qwen3`), no MoE |
| Parametros totales | 7.241.740.288 (~7,24 B) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible (la evaluacion usa `max_model_len=4096`) |
| Tipos de cuantizacion | BF16 (pesos originales); GGUF Q4_K_M y Q8_0 en repo separado |
| Idiomas soportados | Coreano (ko), ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (transformers); GGUF en `cooler8/yejin-korean-8b-v4-instruct-GGUF` |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura transformer densa de la familia Qwen3 (la model card incluye el tag `qwen3` y el modelo base es `cooler8/yejin-korean-8b-v4-base`). El preentrenamiento se realizo desde cero sobre 212,17 mil millones de tokens con `seed=20261030`, segun declara el autor. La fase de post-entrenamiento combino SFT con RLVR (reinforcement learning with verifiable rewards) usando DR-GRPO, y tecnicas de fusion de checkpoints mediante TIES merging. El checkpoint final liberado es `l85_svdrlvr_r2_k15_s50`, seleccionado como numero 1 de 730 checkpoints evaluados y numero 1 de 93 releases verificados en cuatro puertas.

Una innovacion destacable es el modo KoThink: bloques de razonamiento en coreano nativo (etiquetas think) con mas del 97 % de caracteres en hangul, longitud mediana concisa y 0,0 % de truncamiento descontrolado. El autor declara ademas descontaminacion estricta con n-gramas de 13 palabras (stride 1): 0 coincidencias sobre 1.170.030 n-gramas de benchmark, es decir, 0,000 % de contaminacion.

## Capacidades

- Generacion de texto conversacional en coreano e ingles, con modo instruct y modo de razonamiento.
- Razonamiento multi-paso en coreano (Ko-MuSR: 56,40 % de acierto), con bloques de pensamiento concisos en hangul.
- Sentido comun y conocimiento del mundo en coreano (Com2-Ko: 76,80 %).
- Conocimiento academico y profesional en coreano (KMMLU-Pro: 33,88 %).
- Razonamiento STEM de dificultad alta (Hard-STEM-500: 35,80 %).
- Seguimiento de instrucciones con restricciones de formato (IFEval-Ko Prompt Strict: 64,04 %, con 99,3 % de cumplimiento de formato en KoBALT-700).
- Linguistica coreana (KoBALT-700 Strict: 18,14 %).
- Capacidad de evaluacion practica como asistente coreano (auditoria Jelly12: 10/12, 83,3 %).
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y multi-step reasoning: si, explicitamente mediante el modo KoThink y el entrenamiento con RLVR.
- Capacidades de vision o audio: no disponibles.

## Casos de uso

- Asistente conversacional en coreano para atencion al cliente: el modelo gestiona dialogos multi-turno en coreano con un modo de razonamiento conciso que reduce la latencia percibida y evita respuestas truncadas (0,0 % de truncamiento declarado). Su rendimiento en Com2-Ko (76,80 %) lo hace adecuado para preguntas frecuentes y consultas de sentido comun.
- Razonamiento multi-paso en tareas coreanas: con 56,40 % en Ko-MuSR, el modelo puede resolver problemas que requieren encadenar inferencias (por ejemplo, calculos con unidades, comparaciones o deducciones a partir de texto), un punto donde los modelos generalistas de 8B suelen fallar.
- Generacion de codigo y contenido tecnico en coreano: aunque no se publican benchmarks de codigo, el modelo maneja terminologia STEM (Hard-STEM-500: 35,80 %) y puede usarse para documentacion tecnica, explicaciones de errores y generacion de fragmentos de codigo con comentarios en coreano.
- Cumplimiento estricto de formatos de salida: con 64,04 % en IFEval-Ko y 99,3 % de cumplimiento de formato en KoBALT-700, es util en pipelines que exigen respuestas estructuradas (JSON, listas numeradas, plantillas) en coreano.
- Despliegue local en estaciones de trabajo o portatiles con GPU de consumo: la version GGUF Q4_K_M cabe en 6-8 GB de VRAM y la Q8_0 en 12-16 GB, lo que permite ejecutar el modelo en una RTX 3060/4060 o superior con llama.cpp u Ollama, sin depender de la nube.
- Procesamiento de documentos y resumenes en coreano: el modelo puede resumir, extraer informacion y responder preguntas sobre textos coreanos, aprovechando su ventana de contexto (al menos 4096 tokens en la evaluacion) y su conocimiento linguistico.
- Evaluacion y anotacion linguistica en coreano: con 18,14 % en KoBALT-700 Strict, puede asistir en tareas de analisis gramatical o correccion, siempre con supervision humana dado el margen de mejora.
- Prototipado de asistentes soberanos: al ser Apache-2.0 y de linaje from-scratch, encaja en proyectos que requieren control total sobre el modelo y ausencia de dependencias de terceros.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados de forma independiente). Evaluacion con harness `eval8` de 8.209 items, `max_tokens=1792`, `max_model_len=4096`, decodificacion greedy (`temperature=0.0`) y vLLM en BF16.

| Benchmark (N items) | Yejin-Korean-8B-v4-Instruct | Kanana-1.5-8B-Instruct-2505 (mismo harness) | Delta |
|---|---:|---:|---:|
| K-AI 7-Bench Average (Strict, eval8) | 44,26 % | 34,09 % | +10,17 pp |
| K-AI 7-Bench Mean4 | 44,90 % | 34,81 % | +10,09 pp |
| Core 4-Bench Average (mean4) | 56,17 % | 42,96 % | +13,21 pp |
| KMMLU-Pro (2.822) | 33,88 % | 32,67 % | +1,21 pp |
| CLIcK (1.995) | 57,59 % | 61,90 % | -4,31 pp |
| Ko-MuSR (750) | 56,40 % | 13,87 % | +42,53 pp |
| Com2-Ko (500) | 76,80 % | 63,40 % | +13,40 pp |
| KoBALT-700 Strict (700) | 18,14 % (formato 99,3 %) | 2,71 % (formato 13,4 %) | +15,43 pp |
| IFEval-Ko Prompt Strict (342) | 64,04 % (mean4 68,49 %) | 61,11 % (mean4 66,11 %) | +2,93 pp |
| Multi-Marker-600 (600) | 53,67 % | 45,33 % | +8,34 pp |
| Hard-STEM-500 (500) | 35,80 % | 29,40 % | +6,40 pp |
| ZeliDesk Practical Audit (Jelly12) | 10/12 (83,3 %) | 6/12 (50,0 %) | +4/12 |

Nota: el autor indica que el checkpoint fue seleccionado como numero 1 de 730 checkpoints evaluados y numero 1 de 93 releases verificados en cuatro puertas dentro de su pipeline autonomo de post-entrenamiento.

## Requisitos de hardware

- VRAM estimada para inferencia: 6-8 GB en cuantizacion GGUF Q4_K_M; 12-16 GB en GGUF Q8_0; aproximadamente 14,5-16 GB en BF16 (tamano del repo: 14,5 GB).
- GPU recomendadas: A100, H100 o L40S para inferencia en BF16 con vLLM; RTX 4090 para BF16 con margen; RTX 3090/4080 para Q8_0.
- GPU de consumo: si cabe en RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070 y superiores en Q4_K_M; en Q8_0 requiere al menos 12-16 GB, por lo que encaja en RTX 4070 Ti/4080/4090.
- Opciones de despliegue: vLLM (usado por el autor en la evaluacion, BF16), llama.cpp y Ollama mediante el repo GGUF `cooler8/yejin-korean-8b-v4-instruct-GGUF`, ZeliDesk zLM, y transformers con text-generation-inference (el tag `text-generation-inference` y `endpoints_compatible` estan presentes).
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | K-AI 7-Bench Strict | Disponibilidad |
|---|---:|---|---|---:|---|
| Yejin-Korean-8B-v4-Instruct | 7,24 B | No disponible (eval a 4096) | Apache-2.0 | 44,26 % | Hugging Face, GGUF |
| Kanana-1.5-8B-Instruct-2505 | ~8 B | No disponible | No disponible en la informacion | 34,09 % (mismo harness) | Hugging Face |
| Qwen3-8B (familia base) | ~8 B | No disponible | No disponible en la informacion | No disponible | Hugging Face |

La comparativa directa solo es posible frente a Kanana-1.5-8B-Instruct-2505, unico modelo con resultados medidos en el mismo harness. Frente a el, Yejin gana en 9 de los 11 benchmarks publicados y pierde en CLIcK (-4,31 pp). No hay datos comparativos frente a Qwen3-8B ni frente a otros modelos coreanos como EXAONE, ya que el autor no los incluye en la model card.

## Limitaciones y advertencias

- Los benchmarks son declarados por el autor y no han sido verificados de forma independiente (`verified: false` en el model-index); deben tomarse como orientativos.
- Rendimiento bajo en linguistica coreana (KoBALT-700 Strict: 18,14 %) y en conocimiento academico coreano (KMMLU-Pro: 33,88 %), lo que limita su uso en tareas de alta precision linguistica o experta sin supervision humana.
- Peor rendimiento que Kanana en CLIcK (-4,31 pp), por lo que no es la mejor opcion para tareas de comprension lectora coreana evaluadas con ese benchmark.
- Cobertura linguistica limitada a coreano e ingles; no se declara soporte para otros idiomas.
- No se documenta la longitud de contexto maxima real; la evaluacion se realizo con `max_model_len=4096`, por lo que no hay evidencia de rendimiento con contextos mas largos.
- Riesgo de alucinacion no cuantificado en la informacion disponible; como todo modelo de 7B, es esperable en tareas de conocimiento factual.
- No se documentan sesgos conocidos ni datos de composicion del dataset de entrenamiento mas alla del numero de tokens.
- La licencia Apache-2.0 permite uso comercial, pero el modelo deriva de un base propio del mismo autor; conviene revisar la model card del base por si hubiera condiciones adicionales (no disponibles en la informacion proporcionada).
- No hay informacion sobre soporte de tool calling, agentes con llamadas a herramientas ni capacidades multimodales; no asumir su disponibilidad.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no existe validacion de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/cooler8/yejin-korean-8b-v4-instruct
- Modelo base: https://huggingface.co/cooler8/yejin-korean-8b-v4-base
- Version GGUF (Q4_K_M / Q8_0): https://huggingface.co/cooler8/yejin-korean-8b-v4-instruct-GGUF
- Paper, blog o demo adicionales: no disponibles en la informacion proporcionada.
