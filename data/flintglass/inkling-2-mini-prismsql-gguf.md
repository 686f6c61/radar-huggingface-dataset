# flintglass/Inkling-2-Mini-PrismSQL-GGUF

## Resumen

Inkling-2-Mini-PrismSQL es un modelo especializado en text-to-SQL desarrollado por Flintglass Labs, distribuido bajo licencia Apache 2.0. Se trata de un transformer con arquitectura MoE (mixture of experts) "looped", con 26.070.385.152 parametros totales (aproximadamente 26.4B segun la model card), afinado especificamente para traducir lenguaje natural a consultas SQL, con especial enfasis en SQLite.

El modelo base es `flintglass/Inkling-2-Mini-PrismSQL`, y esta ficha corresponde a la version cuantizada en GGUF publicada por el mismo autor para su uso con llama.cpp y Ollama. La propuesta de valor del modelo es su rendimiento en la categoria de mayor complejidad SQL: alcanza un 66.00% de Macro Complexity Accuracy (+4.81 puntos respecto a la referencia), con 81.00% de execution accuracy global y sin regresion en ninguna de las 7 categorias de complejidad SQL evaluadas.

Es relevante porque combina una especializacion vertical (text-to-SQL) con una reduccion notable del coste de inferencia: segun el autor, reduce los tokens de salida un 58% (de 266 a 113), lo que abarata el despliegue en produccion. La version GGUF permite ejecutar el modelo en una GPU de 24 GB de VRAM o en Apple Silicon con la cuantizacion Q4_K_M.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mixture of experts) "looped" |
| Parametros totales | 26.070.385.152 (~26.4B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (el ejemplo de llama-server usa `--ctx-size 16384`) |
| Tipos de cuantizacion | Q4_K_M, Q6_K, Q8_0; pesos BF16 en el modelo base; proyector vision en BF16 |
| Idiomas soportados | en, multilingual |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp); BF16 y LoRA en el modelo base |

## Arquitectura y entrenamiento

La model card describe el modelo como un transformer MoE "looped" (con capas reutilizadas en bucle), aunque no se detallan el numero de capas, el numero de expertos ni el numero de parametros activos por token. El modelo es un afinado especializado (PrismSQL) sobre `Inkling-2-Mini`, del que se preserva el proyector de vision (`mmproj-Inkling-2-Mini-PrismSQL-BF16.gguf`), lo que indica que la familia base tiene capacidades multimodales aunque la especializacion se centra en SQL.

No se dispone de informacion sobre el volumen de tokens de entrenamiento, la composicion del dataset, ni si se emplearon tecnicas de RLHF o DPO. La model card menciona pesos LoRA en el repositorio del modelo base, lo que sugiere un proceso de ajuste fino mediante adaptadores de bajo rango sobre el modelo original. La evaluacion publicada se realizo sobre 1.000 consultas ejecutadas en vivo contra SQLite.

## Capacidades

- Generacion de consultas SQL a partir de lenguaje natural (text-to-SQL), con foco en SQLite.
- Cobertura de 7 categorias de complejidad SQL, incluidas window functions, joins simples y multi-join.
- Generacion de texto conversacional (pipeline `text-generation`, tag `conversational`).
- Capacidades multilingues segun los tags del repositorio (en y multilingual), sin detalle de idiomas concretos.
- Soporte de vision heredado del modelo base mediante el proyector `mmproj` en BF16.
- Compatibilidad con endpoints (tag `endpoints_compatible`).
- No se documenta soporte de tool calling, function calling ni modos de razonamiento extendido.

## Casos de uso

- Asistente de consultas sobre bases de datos SQLite: el modelo traduce preguntas de negocio en lenguaje natural a SQL ejecutable, con un 81.00% de execution accuracy global, adecuado para herramientas internas de analitica.
- Generacion de SQL con window functions: con un 50.0% de acierto en esta categoria (+13.6 puntos), es util en informes que requieren funciones analiticas como rankings o medias moviles.
- Integracion en pipelines de CI/CD de datos: la reduccion del 58% en tokens de salida (266 a 113) abarata la generacion masiva de consultas en procesos automatizados.
- Copiloto de BI para equipos no tecnicos: permite a analistas de negocio formular consultas sin conocer SQL, con el modelo actuando como capa de traduccion.
- Migracion y refactorizacion de consultas: el modelo puede reescribir consultas existentes en variantes mas eficientes o adaptarlas a SQLite.
- Despliegue en hardware de consumo: la cuantizacion Q4_K_M (~17.5 GB) permite ejecutarlo en una GPU de 24 GB o en Apple Silicon, habilitando prototipos locales sin infraestructura cloud.
- Procesamiento de esquemas con imagenes: gracias al proyector de vision heredado, podria usarse para interpretar diagramas de esquema, aunque la model card no documenta esta capacidad de forma explicita.

## Benchmarks y rendimiento

Datos publicados por el autor en la model card (evaluacion sobre 1.000 consultas en SQLite):

| Metrica | Resultado |
|---|---|
| Execution accuracy global | 81.00% |
| Macro Complexity Accuracy | 66.00% (+4.81 pts) |
| Regresion por categoria | 0 regresiones en las 7 categorias |
| Window functions | 50.0% (+13.6 pts) |
| Join simple | +6.5 pts |
| Multi-join | +5.9 pts |
| Tokens de salida | 113 (frente a 266, -58%) |

No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks generales en la informacion disponible, ni se identifican los modelos de referencia contra los que se calculan las diferencias en puntos.

## Requisitos de hardware

- VRAM estimada para inferencia: ~17.5 GB con Q4_K_M, ~23.5 GB con Q6_K, ~27.8 GB con Q8_0 (cifras del autor).
- GPU recomendadas: una GPU de 24 GB de VRAM (por ejemplo, RTX 4090 o A10G) para Q4_K_M; para Q8_0 se requiere una GPU de 32 GB o superior (A100 40 GB, H100).
- Cabe en GPU de consumo: si, con Q4_K_M en tarjetas de 24 GB; tambien en Apple Silicon con memoria unificada suficiente.
- Opciones de despliegue: llama.cpp (`llama-server`), Ollama, y cualquier runtime compatible con GGUF. El ejemplo del autor usa `llama-server` con `--jinja` y `--ctx-size 16384`.
- Latencia y throughput: no disponibles; la reduccion del 58% en tokens de salida sugiere un menor coste por consulta, pero no se publican cifras de tokens por segundo.

## Comparativa con modelos similares

No se dispone de datos de benchmarks de modelos comparables en la informacion proporcionada, por lo que no es posible establecer una comparativa cuantitativa fiable.

| Modelo | Parametros | Contexto | Enfoque | Licencia |
|---|---|---|---|---|
| Inkling-2-Mini-PrismSQL | ~26.4B (MoE) | no disponible | Text-to-SQL especializado | Apache 2.0 |
| Alternativas genericas text-to-SQL | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- El modelo esta especializado en SQL, principalmente SQLite; su rendimiento en otros dialectos (PostgreSQL, MySQL, T-SQL) no esta documentado.
- La evaluacion se limita a 1.000 consultas y a las 7 categorias definidas por el autor; no hay validacion independiente.
- No se detallan los parametros activos del MoE, lo que dificulta estimar con precision el coste computacional por token.
- Riesgo de alucinacion inherente a los modelos generativos: puede producir SQL sintacticamente valido pero semanticamente incorrecto, por lo que se recomienda validacion y ejecucion controlada en produccion.
- No se documentan sesgos conocidos ni la composicion del dataset de entrenamiento.
- La longitud de contexto no esta especificada; el ejemplo de despliegue usa 16384 tokens, lo que puede ser insuficiente para esquemas de bases de datos muy grandes.
- Licencia Apache 2.0: permite uso comercial, pero conviene verificar las condiciones del modelo base `Inkling-2-Mini` y de los pesos LoRA originales.
- El tag `multilingual` no viene acompanado de una lista de idiomas ni de evaluaciones por idioma; el soporte real fuera del ingles es incierto.

## Enlaces

- Repositorio GGUF: https://huggingface.co/flintglass/Inkling-2-Mini-PrismSQL-GGUF
- Modelo base: https://huggingface.co/flintglass/Inkling-2-Mini-PrismSQL
