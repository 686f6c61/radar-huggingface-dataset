# Chargezen/Chargezen-CiteWorth-4B-LoRA

## Resumen

Chargezen-CiteWorth-4B-LoRA es un adaptador LoRA (rank 24, alpha 48.0) sobre el modelo base Qwen/Qwen3.5-4B, desarrollado por Chargezen. Su proposito es evaluar la "citability" de un texto (si un motor de respuestas con IA citaria o descartaria una afirmacion) y reescribirlo para mejorar su preparacion para citas (AEO, answer engine optimization) sin inventar estadisticas. El adaptador resuelve un fallo concreto de los LLM generalistas: al pedirles copy "mas factual y citable", rellenan huecos inventando porcentajes, tamanos de muestra o anos plausibles.

La propuesta clave es un hook determinista de 8 caracteristicas de hechos computados (`[COMPUTED_CITABILITY_FACTS]`) que inyecta en el prompt un allowlist exacto de los digitos presentes en la entrada, y un entrenamiento LoRA con perdida enmascarada sobre prompt, en 480 ejemplos document- y CIK-disjoint del dataset CiteWorthBench-2027. Segun la model card, el modelo alcanza un 95,00% de exactitud compuesta en un test held-out de 60 items (temp=0,0), frente al 73,33% del modelo base sin adaptar, con cero digitos fabricados y 100% de JSON valido.

Es relevante ahora porque los equipos de contenido y AEO necesitan un filtro local, 100% offline, rapido y sin coste de API para precribar paginas y reescribir puffery en plantillas con marcadores `[ADD_VERIFIED_METRIC]`, antes de auditar citas reales en ChatGPT, Perplexity u otros motores. El proyecto se distribuye en dos formatos: pesos PEFT en `bfloat16` para Hugging Face y un directorio `mlx/` para Apple Silicon.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3.5-4B) con adaptador LoRA (rank 24, alpha 48.0) |
| Parametros totales | Modelo base de 4B (parametros exactos del adaptador no disponibles) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | `bfloat16` (pesos PEFT); version MLX de 8 bits referenciada en el quickstart (`mlx-community/Qwen3.5-4B-MLX-8bit`) |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (PEFT) + directorio `mlx/` (Apple MLX) |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA de rango 24 y alpha 48.0 montado sobre Qwen/Qwen3.5-4B, un transformer decoder-only. El entrenamiento se realizo con perdida enmascarada sobre el prompt (masked prompt loss) en `bfloat16` sin perdida, durante 110 iteraciones en Apple M5 Pro con backend Metal, con un pico de memoria de 17,13 GB. La perdida de validacion paso de 1,103862 a 0,128895. El dataset es Chargezen/CiteWorthBench-2027, con 480 ejemplos disjuntos por documento y CIK. No se indica el numero de tokens de entrenamiento ni si hubo RLHF o DPO.

La innovacion tecnica central es el hook determinista de 8 caracteristicas `[COMPUTED_CITABILITY_FACTS]`, que expone al modelo un allowlist exacto de los digitos presentes en la entrada del usuario. Con ello se fuerza al adaptador a distinguir entre afirmaciones vagas sin unidad o fecha (`vague_claim_missing_unit_or_date`) y generalizaciones universales sin apoyo (`overclaimed_or_unsupported_generalization`), e insertar el marcador `[ADD_VERIFIED_METRIC]` en lugar de inventar cifras. El repo incluye una convertibilidad a GGUF verificada con `llama-simple`, ademas de paridad delta de `0.00e+00` entre los pesos MLX y los PEFT; antes de la conversion se desasanizan los shifts de RMSNorm (81 tensores) y los ejes `conv1d` (24 tensores).

## Capacidades

- Evaluacion de citability de un texto: clasificacion (`citability_class`) y veredicto de citacion por IA (`ai_citation_verdict`) en JSON estructurado.
- Diagnostico de motivos por los que un motor de respuestas descartaria una afirmacion (CLAIMS vagos sin unidad/fecha, sobreafirmaciones, etc.).
- Reescritura de prosa de marketing para sustituir puffery por plantillas con marcadores `[ADD_VERIFIED_METRIC]` sin inventar numeros.
- Garantia restringida de no fabricacion de digitos: el allowlist del hook determina los unicos digitos permitidos en la salida.
- Generacion de JSON valido (100% en test held-out para la combinacion adaptador + hook).
- Soporte de tool calling / function calling: no disponible.
- Capacidades de agentes y multi-step reasoning: no disponible.
- Capacidades multilingues: solo ingles.
- Modo de razonamiento / thinking: no disponible.
- Vision, audio u otras modalidades: no disponible.

## Casos de uso

- Prequalificacion de paginas de marketing AEO: el modelo analiza un fragmento y devuelve en JSON el `citability_class` y el `ai_citation_verdict`, permitiendo a un CMS filtrar y priorizar paginas antes de que un equipo humano las revise. Adecuado porque el output es estructurado y determinista a `temp = 0,0` y se ejecuta localmente.
- Reescritura de "puffery" sin fabricar metricas: ante una frase como "Our next-gen platform delivers massive ROI", el modelo propone una reescritura con `[ADD_VERIFIED_METRIC]` en los huecos, evitando el fallo tipico de LLM que rellenan con porcentajes plausibles. Es el caso de uso que motivo el fine-tuning.
- Auditoria local en pipelines de contenido: integrado en un proceso batch (por ejemplo, en CI sobre una rama de copy) para validar cada parrafo antes de publicar, con coste cero de API y sin salida a la red.
- Flujo de trabajo en Apple Silicon para equipos de producto: con el directorio `mlx/` y `mlx_lm`, se ejecuta en un Mac (M5 Pro en entrenamiento, con pico de 17,13 GB) combinando el precribado recurrente junto al clasificador `Chargezen-FactDensity-12M-ONNX` (9,07 ms) para priorizar candidatos.
- Generacion de informes de diagnostico para redactores: el JSON detalla la clase de problema y el motivo, sirviendo como brief accionable que el redactor debe resolver con datos reales antes de una auditoria externa.
- Comprobacion previa a auditorias de citas multi-motor: como paso 0 barato para descartar paginas manifestamente no citables antes de gastar en auditorias reales sobre ChatGPT o Perplexity, tal como sugiere el flujo del autor directo a un test de $19.
- Generacion de datos sinteticos para evaluacion: el modelo produce pares de texto original y reescritura con marcador, utiles para construir conjuntos de validacion de guias editoriales internas.

## Benchmarks y rendimiento

Ablacion held-out de 3 brazos sobre CiteWorthBench-2027 (n = 60, decodificacion greedy `temp = 0,0`). La "exactitud compuesta estricta" exige JSON valido, `citability_class` y `ai_citation_verdict` correctos, insercion de `[ADD_VERIFIED_METRIC]` en afirmaciones no ancladas y estrictamente cero digitos ausentes de la entrada.

| Brazo | JSON valido | Exactitud compuesta estricta | Lift vs Arm A (IC 95% bootstrap pareado) | McNemar exacto vs Arm C |
|---|---:|---:|---:|---:|
| Arm A: Qwen3.5-4B base (iter 0, prompt en bruto) | 100,00% | 73,33% | — | p = 4,425e-03 |
| Arm B: Qwen3.5-4B base + `[COMPUTED_CITABILITY_FACTS]` | 96,67% | 71,67% | -1,67% | p = 2,577e-03 |
| Arm C: CiteWorth-4B post-entrenado + `[COMPUTED_CITABILITY_FACTS]` | 100,00% | 95,00% | +21,67% ([+8,33%, +35,00%]) | — |

Los datos de benchmarks se limitan a esta ablacion interna; no se han publicado resultados de benchmarks generales (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con el modelo base de 4B en `bfloat16`, aproximadamente 8-10 GB solo para pesos, mas overhead de activaciones y KV cache; no se dispone de medicion publicada por el autor.
- GPU recomendadas: no disponible en la model card; el desarrollo se realizo en Apple M5 Pro (Metal) con pico de 17,13 GB.
- Compatibilidad con GPU de consumo: no confirmada en la informacion disponible; con el formato MLX de 8 bits del base puede ejecutarse en Mac con memoria unificada suficiente. No hay cifras de compatibilidad con RTX 4090 u otras tarjetas de consumo.
- Opciones de despliegue confirmadas: `peft` + `transformers` (ejemplo incluido para carga del adaptador) y `mlx_lm.generate` en Apple Silicon. GGUF es una via de conversion documentada pero no se publica el artefacto. vLLM, Ollama y TGI no estan mencionados en la informacion disponible.
- Latencia y throughput: no disponibles para este adaptador; el clasificador auxiliar FactDensity-12M-ONNX si reporta 9,07 ms por inferencia, pero es un modelo distinto.
- Huella de entrenamiento: 110 iteraciones, Memoria pico 17,13 GB, 480 ejemplos.

## Comparativa con modelos similares

No disponible: la model card no reporta comparativas contra modelos de la misma categoria (adaptadores LoRA especializados en AEO o clasificadores de citability). Como referencia interna, el brazo Arm A (Qwen3.5-4B sin adaptar) sirve de linea base y obtiene 73,33% frente al 95,00% del adaptador.

| Modelo | Parametros | Contexto | Resultado en CiteWorthBench-2027 (held-out n=60) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Chargezen-CiteWorth-4B-LoRA | 4B (base) + LoRA r=24 | No disponible | 95,00% compuesto, 100% JSON valido | Apache 2.0 | Hugging Face + MLX |
| Qwen3.5-4B (sin adaptar) | 4B | No disponible | 73,33% compuesto, 100% JSON valido | No disponible en esta ficha | Hugging Face |
| Otros modelos comparables | — | — | No disponible | — | — |

## Limitaciones y advertencias

- No verifica hechos externos: al ejecutarse 100% offline sin busqueda web, no puede confirmar si un numero ya pegado es correcto en tu base de datos ni si competidores te superan actualmente en prompts reales de ChatGPT o Perplexity. El veredicto `HIGH_CITATION_ODDS` debe entenderse como preparacion estructural, no como verdad externa.
- Idioma: entrenado y evaluado solo en ingles; el comportamiento en castellano no esta documentado.
- Conjunto de evaluacion pequeno: la ablacion se realiza sobre 60 items, con intervalos de confianza amplios en el lift (+8,33% a +35,00%). El rendimiento en produccion puede variar con la distribucion de entradas.
- Dependencia del hook: el rendimiento pleno (95,00%) solo se reporta con `[COMPUTED_CITABILITY_FACTS]`; en Arm B el hook no mejoro al base (71,67% frente a 73,33%), lo que sugiere que la combinacion adaptador+hook es lo que funciona y no el hook aislado.
- Licencia: Apache 2.0 para el repo, uso comercial permitido; los terminos del modelo base Qwen3.5-4B pueden anadir condiciones y no se detallan aqui.
- Confusion entre categorias: el autor documenta que los modelos generalistas tienden a mezclar `vague_claim_missing_unit_or_date` con `overclaimed_or_unsupported_generalization`; el adaptador reduce, pero no se garantiza eliminar, esos errores.
- Formato de salida rigido: los resultados dependen de decodificacion greedy (`temp = 0,0`) y del esquema JSON esperado; con otros parametros de muestreo puede aumentar la tasa de JSON invalido.
- Riesgo de alucinacion: mitigado por diseno (allowlist de digitos), pero la garantia estricta solo esta verificada en el test descrito; no hay garantia formal fuera de los datos de evaluacion.
- Repositorio recien creado (2026-12-26) con 0 descargas y 0 likes: no hay senales de adopcion ni verificacion independiente por terceros.

## Enlaces

- Hugging Face del modelo: https://huggingface.co/Chargezen/Chargezen-CiteWorth-4B-LoRA
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Dataset CiteWorthBench-2027: https://huggingface.co/datasets/Chargezen/CiteWorthBench-2027
- Space interactivo (WASM en navegador): https://huggingface.co/spaces/Chargezen/Will-AI-Cite-This-Page-Fact-Scorer
- Clasificador auxiliar FactDensity: https://huggingface.co/Chargezen/Chargezen-FactDensity-12M-ONNX
- Articulo tecnico del autor: https://chargezen.com/blog/will-ai-cite-this-page-fact-density-scorer-mlx
- Servicio de auditoria de citas del autor: https://chargezen.com/bellwether
