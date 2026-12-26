# Chargezen/Chargezen-CiteWorth-4B-MLX-4bit

## Resumen
Chargezen-CiteWorth-4B-MLX-4bit es una adaptacion 4-bit (`group_size = 64`) de `Qwen/Qwen3.5-4B`, publicada por el autor Chargezen el 26 de diciembre de 2026, orientada al diagnostico de citabilidad en buscadores generativos (AEO: Answer Engine Optimization). El modelo fusiona un adaptador LoRA post-entrenado llamado CiteWorth sobre el modelo base, empaquetado para Apple Silicon con la libreria MLX. Su tarea principal es clasificar por que una afirmacion sera ignorada por un motor de respuestas y reescribir el texto para hacerlo citable sin inventar estadisticas: inserta marcadores `[ADD_VERIFIED_METRIC]` cuando un dato no esta respaldado.

El problema que aborda es un modo de fallo concreto: al pedir a un LLM general que haga una copia de marketing "mas factual y citable", el modelo tiende a inventar porcentajes, tamanos de muestra o anos plausibles. CiteWorth-4B separa dos clases de error que los modelos de instrucciones generales tienden a confundir (afirmaciones vagas sin unidad o fecha frente a generalizaciones universales exageradas) y prohibe por diseno emitir digitos ausentes en la entrada. El diseno incluye una inyeccion determinista de 8 caracteristicas computadas (`[COMPUTED_CITABILITY_FACTS]`) que proporciona al modelo la lista exacta de digitos permitidos. Segun la model card, alcanza un 95,00 % de precision estricta en el split de test reservado logicamente (n = 60), frente al 73,33 % del modelo base sin adaptar. El repo ocupa 2,4 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (heredada de Qwen/Qwen3.5-4B), no se detalla en la model card |
| Parametros totales | 4B (segun la denominacion del modelo; el recuento de parametros del repo no esta verificado) |
| Parametros activos | no disponible (no se indica que el modelo base sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4-bit MLX (`group_size = 64`); se menciona una conversion previa a GGUF en el flujo de publicacion, sin artefactos GGUF publicados |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors en formato MLX |

## Arquitectura y entrenamiento
El modelo parte de `Qwen/Qwen3.5-4B` y le incorpora un adaptador LoRA de rango 24 entrenado con perdida enmascarada sobre el prompt. El entrenamiento se realizo en Apple M5 Pro con Metal durante 110 iteraciones, con un pico de memoria de 17,13 GB y una evolucion de perdida de validacion de 1,103862 a 0,128895. El conjunto de entrenamiento son 480 ejemplos disjuntos de documentos y CIK procedentes de `Chargezen/CiteWorthBench-2027`, con validacion sobre un split de test reservado de 60 elementos.

La innovacion tecnica clave es el gancho determinista de hechos computados (`[COMPUTED_CITABILITY_FACTS]`): antes de la inferencia, un modulo externo extrae 8 caracteristicas calculadas de forma determinista a partir del texto del usuario, incluida la lista exacta de digitos permitidos. Esto permite al modelo razonar sobre citabilidad sin acceso a busqueda web y, sobre todo, le prohibe emitir cifras que no esten presentes en la entrada, lo que elimina por construccion el modo de fallo de fabricacion de estadisticas. La generacion se realiza con decodificacion voraz (`temp = 0.0`) y `enable_thinking=False` para obtener salida JSON estable en menos de 240 tokens. Antes de la conversion a GGUF, la model card indica que se des-santizan 81 tensores de RMSNorm y 24 tensores de ejes `conv1d` de MLX, verificados con `llama-simple`.

## Capacidades
- Generacion de texto en formato JSON estricto para Vue economic tasks.
- Clasificacion de citabilidad: distingue afirmaciones vagas sin unidad o fecha (`vague_claim_missing_unit_or_date`) de generalizaciones universales exageradas (`overclaimed_or_unsupported_generalization`).
- Veredicto de citabilidad para motores de respuestas (`ai_citation_verdict`), con etiqueta `HIGH_CITATION_ODDS` como evaluacion estructural.
- Reescritura de prosa: convierte puffery en plantillas con marcadores `[ADD_VERIFIED_METRIC]` sin fabricar cifras.
- Control estricto de cifras: no emite digitos ausentes en la entrada del usuario.
- Salida validada por esquema JSON (100 % de esquema valido segun la model card).
- Funcionamiento 100 % offline sin busqueda web ni acceso a tiempo de ejecucion a bases de datos.
- Prompt de sistema condicionado: el modelo espera un system prompt que exige una unica respuesta JSON valida.
- Generacion sin modo pensamiento (`enable_thinking=False` recomendado).
- Tool calling y function calling: no disponible / no documentado.
- Multi-idioma: solo ingles.
- Vision y audio: no, es un modelo de texto.

## Casos de uso
- Auditoria previa de paginas de contenido: antes de publicar, un equipo de SEO introduce el texto en CiteWorth-4B para obtener una clasificacion de citabilidad y una lista de afirmaciones que un motor de respuestas descartaria, en un solo paso JSON.
- Reescribir copy de marketing sin cifras inventadas: sustituye frases como "muchas organizaciones ahorran mucho" por plantillas con `[ADD_VERIFIED_METRIC]` que obligan al equipo a rellenar datos verificados internamente.
- Revision de propuestas y whitepapers B2B: clasifica cada afirmacion como vaga o exagerada y senala que datos faltan (unidades, fechas, tamanos de muestra) antes de pasar a revision legal o de producto.
- Formacion de redactores: demuestra de forma tangible por que una afirmacion sera ignorada por ChatGPT o Perplexity y ensena a estructurarla con metricas verificables.
- Pre-filtro en pipelines de CI/CD de contenido: integrado con `Chargezen-FactDensity-12M-ONNX` (9,07 ms por pagina), el modelo acompana a la auditoria de densidad factual para bloquear publicaciones que no pasen el umbral de citabilidad.
- Asistentes editoriales locales en portatiles Apple Silicon: con 4 bits y MLX, el modelo cabe en memoria de un M5 Pro o similar, lo que permite reescribir borradores sin enviar texto confidencial a la nube.
- Experimentos de investigacion en AEO: base reproducida para comparar estrategias de post-entrenamiento (LoRA, datos de sondeo, ganchos deterministas) sobre tareas de citabilidad con benchmark publico.

## Benchmarks y rendimiento
La model card reporta un ablation 3-way sobre el split de test reservado de `CiteWorthBench-2027` (n = 60, decodificacion voraz `temp = 0.0`, esquema JSON valido, clasificacion exacta y cero digitos fabricados).

| Brazo de evaluacion | Esquema JSON valido | Precision compuesta estricta | Elevacion vs brazo A (IC 95 % bootstrap apareado) | McNemar exacto `p` vs brazo C |
| --- | ---: | ---: | ---: | ---: |
| Arm A: base `Qwen3.5-4B` (iter 0, prompt crudo) | 100,00 % | 73,33 % | — | p = 4,425e-03 |
| Arm B: base `Qwen3.5-4B` (iter 0 + `[COMPUTED_CITABILITY_FACTS]`) | 96,67 % | 71,67 % | -1,67 % | p = 2,577e-03 |
| Arm C: `CiteWorth-4B` post-entrenado + `[COMPUTED_CITABILITY_FACTS]` | 100,00 % | 95,00 % | +21,67 % ([+8,33 %, +35,00 %]) | — |

La reescritura sin fabricacion de cifras se describe como capacidad lograda, pero no se presentan numeros de benchmarks adicionales (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware
- VRAM estimada: el repo ocupa 2,4 GB en safetensors 4-bit; la model card no proporciona una cifra de VRAM en tiempo de ejecucion. El entrenamiento se realizo con un pico de 17,13 GB en M5 Pro.
- GPU recomendadas: Apple Silicon con Metal (M5 Pro es el entorno de referencia). En GPU NVIDIA/AMD no hay soporte documentado: el formato es MLX, no estandar safetensors convertible directamente.
- Cabe en GPU de consumo: si, en portatiles Apple Silicon equipados con memoria unificada; no se indica compatibilidad con RTX 4090 ni otras GPU de consumo fuera del ecosistema Apple.
- Opciones de despliegue: `mlx_lm` (libreria indicada), exportacion a GGUF documentada en el proceso de publicacion aunque no se ofrecen artefactos GGUF en el repo, y un space interactivo en navegador (`Chargezen/Will-AI-Cite-This-Page-Fact-Scorer`, WASM).
- Latencia y throughput: 9,07 ms por pagina para el pre-filtro separado `Chargezen-FactDensity-12M-ONNX`, y un limite de 240 tokens por generacion en el ejemplo de Olimpo.

## Comparativa con modelos similares

| Modelo | Parametros | Cuantizacion / entorno | Contexto | Rendimiento en CiteWorthBench (test, n = 60) | Licencia | Disponibilidad |
|---|---|---:|---:|---:|---|---|
| Chargezen-CiteWorth-4B-MLX-4bit | 4B (base Qwen3.5-4B) | 4-bit MLX (`group_size = 64`), Apple Silicon | no disponible | 95,00 % precision compuesta estricta | Apache 2.0 | Hugging Face, Space WASM, blog |
| Qwen/Qwen3.5-4B (base) | 4B | full precision / sin cuantizar | no disponible en esta ficha | 73,33 % (Arm A), 71,67 % (Arm B) | Apache 2.0 (heredada, segun model card) | Hugging Face |
| `Chargezen-FactDensity-12M-ONNX` (componente complementario) | 12M | ONNX | no aplica (clasificador) | no mide citabilidad (9,07 ms/pagina de pre-filtro) | no disponible en esta ficha | Hugging Face |
| Otros modelos especializados en AEO/citabilidad | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias
- Sesgos conocidos: no se documentan en la model card; al estar entrenado sobre un dataset propio (`CiteWorthBench-2027`) de dominio AEO y documentos de tipo CIK, puede reflejar la distribucion y el sesgo de ese corpus.
- Riesgo de alucinacion: el diseno prohibe emitir digitos ausentes en la entrada, pero el modelo puede alucinar cualitativamente al escribir prosa o al clasificar afirmaciones; la propia model card advierte que `HIGH_CITATION_ODDS` indica preparacion estructural, no verdad externa.
- No puede verificar si una cifra ya presente en el texto es correcta en la base de datos del usuario, ni si competidores estan posicionados en ChatGPT o Perplexity en tiempo real.
- Funcionamiento 100 % offline: no hay busqueda web ni auditores multi-motor, por lo que una auditoria real de citaciones necesita revisar despues motores externos.
- Limitaciones de contexto y idioma: solo ingles; la longitud de contexto no esta documentada, lo que impide planificar tareas de documentos muy largos sin pruebas adicionales.
- Restricciones de licencia: Apache 2.0 permite uso comercial con atribucion, pero no se detalla el tratamiento del adaptador ni de la cadena de dependencias Qwen3.5 en el repo.
- Incompatibilidad de ecosistema: requiere `mlx_lm` y Apple Silicon; no hay artefactos GGUF publicados pese a la mencion de conversion previa, lo que limita el uso en Linux o Windows.
- Dependencia del gancho: la precision de 95 % se obtiene con `[COMPUTED_CITABILITY_FACTS]` inyectado; sin el gancho la model card no reporta resultados del modelo post-entrenado, por lo que omitirlo probablemente degrade el rendimiento.
- El recuento de parametros del repo no esta verificado; el "4B" procede de la denominacion del modelo y del modelo base.
- En produccion: la salida es JSON, pero el ejemplo usa `max_tokens = 240`, por lo que entradas largas pueden truncar la respuesta; conviene imponer validacion de esquema aguas abajo.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/Chargezen/Chargezen-CiteWorth-4B-MLX-4bit
- Dataset de entrenamiento y evaluacion: https://huggingface.co/datasets/Chargezen/CiteWorthBench-2027
- Modelo complementario de pre-filtro: https://huggingface.co/Chargezen/Chargezen-FactDensity-12M-ONNX
- Space interactivo WASM: https://huggingface.co/spaces/Chargezen/Will-AI-Cite-This-Page-Fact-Scorer
- Blog tecnico: https://chargezen.com/blog/will-ai-cite-this-page-fact-density-scorer-mlx
- Auditoria de citaciones "bellwether": https://chargezen.com/bellwether
