# Coeloyannisairesearch/Muse-Glimmer-1.5-30B-Hyper-YC-GGUF

## Resumen

Muse-Glimmer-1.5-30B-Hyper-YC-GGUF es una cuantización GGUF publicada por el usuario Coeloyannisairesearch a partir de los pesos BF16 oficiales de `meta-models/Muse-Glimmer-1.5-30B`, un modelo de razonamiento de clase 30B (27.854.794.240 parámetros según los metadatos del Hub). El objetivo declarado es conseguir un modelo de razonamiento apto para hardware de 16 GB y 24 GB de VRAM ejecutable en `llama.cpp` estándar, sin runtime personalizado ni drafter especulativo, preservando una ventana objetivo de contexto de 262K tokens.

La propuesta se articula en dos ficheros cuantizados con perfiles de memoria distintos: uno orientado al umbral de 16 GB (13,44 GB de fichero, unos 15,85 GB estimados a 262K con KV en f16) y otro dual orientado a 24 GB en GPU discreta y memoria unificada (18,75 GB de fichero, unos 23,10 GB / 23,85 GB estimados). Ambos conservan las 104/104 proyecciones K/V de atención en Q8_0.

Su relevancia práctica radica en que no se trata de un fine-tune ni de un modelo destilado: es cuantización pura de post-entrenamiento sobre pesos oficiales bajo licencia Apache 2.0, lo que permite uso comercial siempre que se respete la licencia del modelo base y su política de uso. El autor incluye además métricas de perplejidad y comprobaciones ejecutables (perplejidad, paridad de tokenizador, tool calling, HumanEval+ y NIAH a 16K) que facilitan una primera evaluación técnica.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (el repositorio no describe la arquitectura del modelo base; el tokenizador usa `tokenizer.ggml.pre = "inkling2"`) |
| Parametros totales | 27.854.794.240 (~27,85B) |
| Parametros activos | No disponible (no se indica que el modelo sea MoE) |
| Longitud de contexto | 262.144 tokens (objetivo de entrenamiento/inferencia; comprobado con NIAH a 16K y despliegue verificado a 65K en macOS) |
| Tipos de cuantizacion | GGUF: `IQ3_XXS` (274 tensores), `IQ2_S` (30), `IQ3_S` (8), `Q4_K` (66), `Q5_K` (156), `Q6_K` (1 o 91), `Q8_0` (104 o 105), `BF16` (1), `F32` (313). Perfil 16G: `general.file_type = 23`; perfil 24G: sin tensores por debajo de 4 bits |
| Idiomas soportados | No disponibles |
| Licencia | Apache 2.0 (incluye `LICENSE` y `USAGE_POLICY.md`) |
| Formato de pesos | GGUF (dos ficheros), con `SHA256SUMS.txt` |

Ficheros publicados y requisitos estimados (a 262.144 tokens con KV en `f16`):

| Fichero | Objetivo | Tamaño | `min_vram_gb` | `min_unified_gb` | K/V |
|---|---|---:|---:|---:|---|
| Hyper-YC-16G-OpenEvals.gguf | <= 16 GB VRAM | 13,4383 GB | 15,8486 GB | 18,5383 GB | 104/104 Q8_0 |
| Hyper-YC-24G-OpenEvals-Dual.gguf | <= 24 GB VRAM y unificada | 18,7537 GB | 23,0972 GB | 23,8537 GB | 104/104 Q8_0 |

## Arquitectura y entrenamiento

No se dispone de información sobre la arquitectura del modelo base (`meta-models/Muse-Glimmer-1.5-30B`) en el repositorio: ni tipo de transformer, ni atenciones alternativas, ni datos de entrenamiento (número de tokens, composición del dataset, RLHF o DPO). Lo único documentado son detalles de tokenización (`tokenizer.ggml.pre = "inkling2"`) y el hecho de que el modelo emplea etiquetas think para el razonamiento, con la advertencia del autor sobre bucles largos en `--reasoning-budget` si no se acota.

Lo relevante desde el punto de vista técnico es el proceso de cuantización. No hubo destilación externa ni reentrenamiento: es cuantización posterior al entrenamiento desde pesos BF16 oficiales bajo Apache 2.0. El autor redistribuye memoria para que quepa en brackets de 16 GB y 24 GB manteniendo las 104/104 proyecciones K/V en Q8_0 para reducir degradación de atención a contexto largo, delega los embeddings BF16 (2,6897 GB) a memoria host en el perfil 16G (10,7486 GB de pesos núcleo en GPU) y evita tensores de menos de 4 bits en el perfil 24G. Las estimaciones siguen la metodología de `OpenEvals/local-llm-leaderboard` para una única petición a 262.144 tokens.

## Capacidades

- Generación de texto conversacional (tag `conversational`).
- Razonamiento explícito con etiquetas think, configurable mediante `--reasoning-budget` en `llama-server`.
- Programación: comprobado con 22/24 tareas estratificadas de HumanEval+ en el perfil 16G y 7/8 tareas ejecutables de CLI.
- Tool calling / function calling en estilo Pi: 8/8 en el perfil 16G y 7/8 en el perfil 24G, sin fallos de parseo ni de esquema.
- Flujos agénticos de múltiples pasos, compatible con OpenEvals omitiendo `--reasoning-budget`.
- Recuperación a contexto largo: NIAH a 16K con recuperación exacta (17.377 tokens al 50% de profundidad en el perfil 24G).
- Compatibilidad con HTTP `endpoints_compatible` de `llama.cpp` (`llama-server` con `--jinja`).
- Capacidades multimodales (visión, audio): no disponibles.
- Idiomas: no disponibles (no se documenta cobertura multilingüe).

## Casos de uso

- Asistente de programación local en estaciones con 16 GB de VRAM: desplegando el fichero `Hyper-YC-16G-OpenEvals.gguf` en `llama-server` con `--reasoning-budget 512` y `max_tokens >= 6144`, útil para completar código y refactorizar sin depender de la nube.
- Flujos de terminal automatizados: las tareas ejecutables de CLI (7/8 comprobadas) indican aptitud para agentes que invocan comandos y procesan su salida en múltiples pasos.
- Integración en pipelines de CI/CD con tool calling: los 8/8 en tool calling Pi permiten exponer funciones del pipeline (build, test, despliegue) mediante function calling con validación de esquema.
- Evaluación local de agentes con OpenEvals: el perfil está calibrado con los ajustes `T=1.0`, `top_p=0.95`, `top_k=64`, KV `f16` y `--np 1`, lo que permite reproducción de benchmarks sin reconfigurar.
- Análisis de repositorios y documentación extensa: los 262K de contexto objetivo y el NIAH a 16K habilitan resumen de árboles de proyecto, búsqueda sobre documentación densa y trazabilidad de dependencias.
- Despliegue en Apple Silicon con 24 GB de memoria unificada: el perfil 16G permite `-ngl 99` sin configuración extra; el perfil Dual exige ajustar `iogpu.wired_limit_mb` o usar `-ngl 45 -c 65536 -ctk q8_0 -ctv q4_0`, opción documentada y verificada sin OOM.
- Generación de aplicaciones HTML/Canvas y WebGL: el autor menciona explícitamente este escenario y recomienda `max_tokens` de 6144 a 8192 para evitar bucles de razonamiento prolongados.

## Benchmarks y rendimiento

Perplejidad en `llama.cpp` CUDA con ventana 4×512 (perfil `f16` KV):

| Modelo | Code 4×512 PPL | Tools Compat 4×512 PPL | Held-out Tools 4×512 PPL | Prose 4×512 PPL |
|---|---:|---:|---:|---:|
| Hyper-YC-16G-OpenEvals.gguf | 3,1899 (±0,2204) | 2,0897 (±0,0992) | 2,2402 (±0,1126) | 1,5515 (±0,0660) |
| Hyper-YC-24G-OpenEvals-Dual.gguf | 2,8583 (±0,1884) | 2,0228 (±0,0938) | 2,0758 (±0,0987) | 1,0479 (±0,0128) |

Comprobaciones ejecutables (`T=1.0`, `top_p=0.95`, `top_k=64`, KV `f16`, `--jinja`, modo SOLO):

| Prueba | 16G | 24G Dual |
|---|---|---|
| Paridad de tokenizador vs `AutoTokenizer` de HF | 0/20 discrepancias | no disponible |
| Total ejecutable (40 tareas, 480 s) | 37/40 (92,5%), 3 timeouts | no disponible |
| Tool calling estilo Pi | 8/8 | 7/8 (0 crasheos de parseo/esquema) |
| Tareas CLI ejecutables | 7/8 | no disponible |
| HumanEval+ estratificado | 22/24 | no disponible |
| NIAH 16K | recuperación exacta PASS | PASS (17.377 tokens al 50% de profundidad) |

No se han publicado resultados de benchmarks paradigmáticos (MMLU, GSM8K, HumanEval estándar con puntuación independiente, etc.) en la información disponible; las cifras anteriores proceden del propio autor y se refieren a perplejidad y a suites de comprobación ejecutables.

## Requisitos de hardware

- Perfil 16G: fichero de 13,4383 GB, 10,7486 GB de pesos núcleo en GPU y 2,6897 GB de embeddings BF16 residentes en host; estimación de 15,8486 GB de VRAM a 262K con KV `f16` (18,5383 GB si es memoria unificada).
- Perfil 24G Dual: fichero de 18,7537 GB; estimación de 23,0972 GB en GPU discreta y 23,8537 GB en memoria unificada a 262K con KV `f16`.
- GPU discretas recomendadas: el perfil 16G apunta a tarjetas con 16 GB (por ejemplo, RTX 4080/4090/5080 con margen limitado); el perfil 24G a tarjetas con 24 GB (RTX 3090/4090, RTX 6000 Ada, L4/L40S, A10). No se proporcionan cifras concretas de VRAM para A100/H100, aunque ambos ficheros caben sobradamente.
- Consumo en modelo unificado: en Apple Silicon de 24 GB, el perfil 24G requiere `sudo sysctl iogpu.wired_limit_mb=22528` con `-ctk q8_0 -ctv q4_0`, o bien `-ngl 45 -c 65536 -ctk q8_0 -ctv q4_0 -ub 512` sin `sudo` (0 OOM a 65K verificado). El perfil 16G funciona con `-ngl 99` sin configuración adicional.
- Despliegue: `llama.cpp` es el único runtime documentado (`llama-server` con `--jinja`, `-fa on`, `--np 1`); no hay confirmación de soporte en vLLM, Ollama ni TGI.
- Latencia y throughput: no disponibles. El único dato temporal es que 3 de 40 pruebas agotaron el límite de 480 s en el perfil 16G.
- Repo completo: 32,2 GB en disco si se descargan ambos ficheros, según el tamaño publicado en el Hub.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---:|---:|---|---|
| Muse-Glimmer-1.5-30B-Hyper-YC-GGUF | 27,85B | 262K | Apache 2.0 | GGUF en Hub (0 descargas, 0 likes en el momento de la ficha) |
| meta-models/Muse-Glimmer-1.5-30B (base) | 27,85B | no disponible | Apache 2.0 | Pesos BF16 oficiales en Hub |
| Alternativas GGUF de clase 30B con soporte tool calling | no disponible | no disponible | no disponible | no disponible |

No se han encontrado en la información proporcionada otros modelos comparables con datos verificables; no se dispone de comparativas frente a alternativas de la misma categoría ni de puntuaciones que permitan un ranking.

## Limitaciones y advertencias

- El repositorio tiene 0 descargas y 0 likes; es una publicación reciente (creada el 2026-12-27) sin validación de terceros.
- Las estimaciones de memoria provienen del autor y de una metodología de espacio de terceros; el consumo real depende de backend, configuración y memoria del sistema. El propio autor advierte de ello.
- Riesgo de alucinación y de sesgos: no se documentan evaluaciones de sesgo ni tasas de alucinación; los únicos datos de calidad son perplejidad y pruebas funcionales.
- Idiomas no documentados: no se puede asumir soporte de castellano u otras lenguas sin probarlo.
- En contexto muy largo, el KV por defecto en `f16` a 262K exige un presupuesto de memoria elevado; usar `f16` en Apple Silicon de 24 GB provoca OOM salvo que se reduzca a cuantizaciones type `q8_0`/`q4_0` o se limite el contexto a 65536.
- Riesgo de bucles de razonamiento prolongados con etiquetas think en interacción conversacional si no se fija `--reasoning-budget`; el autor recomienda 512 o 1024 y `max_tokens >= 6144`.
- Omite `--reasoning-budget` solo en suites agénticas y benchmarks; en producción conviene acotarlo para controlar coste y latencia.
- Licencia Apache 2.0 heredada del modelo base, pero el repositorio incluye `USAGE_POLICY.md`; conviene revisarlo antes de un despliegue comercial.
- No hay garantías de compatibilidad con runtimes distintos de `llama.cpp`.
- Los ajustes de despliegue documentados usan una sola ranura (`-np 1`); no se ofrecen datos de throughput concurrente.

## Enlaces

- Hugging Face: https://huggingface.co/Coeloyannisairesearch/Muse-Glimmer-1.5-30B-Hyper-YC-GGUF
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Metodología de estimación de memoria: https://huggingface.co/spaces/OpenEvals/local-llm-leaderboard
- Checksums (relativo al repo): `./SHA256SUMS.txt`
- Licencia y política de uso (relativo al repo): `./LICENSE`, `./USAGE_POLICY.md`
- Papers, blogs o demos adicionales: no disponibles
