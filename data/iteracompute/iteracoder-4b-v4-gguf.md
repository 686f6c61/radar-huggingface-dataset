# IteraCompute/IteraCoder-4B-v4-GGUF

## Resumen

IteraCoder-4B-v4-GGUF es la distribucion en formato GGUF del modelo IteraCoder-4B-v4 de IteraCompute, un modelo de 4.326.350.848 parametros derivado de Qwen/Qwen3.5-4B y especializado en generacion de codigo y uso de herramientas (tool use). La release GGUF incluye tres cuantizaciones (Q4_K_M, Q6_K y Q8_0) pensadas para inferencia local en una unica GPU de 4 GB o menos, con soporte directo para Ollama, llama.cpp y LM Studio.

El modelo se presenta como un "coding agent" destilado de un modelo profesor y entrenado en tres fases (SFT, ORPO ligero y RLVR con KL sobre 96 tareas). El autor declara un 63,89 % de Pass@1 y un 100,00 % de exito en tool use, con una mejora de velocidad de 1,22x atribuida a una reduccion de las etiquetas think.

Es relevante ahora porque cubre el nicho de agentes de codigo locales de bajo coste: un modelo de 4B con soporte de function calling, licencia Apache 2.0 y pesos listos para arrancar con `ollama run`, lo que permite integrarlo en flujos de desarrollo sin depender de APIs externas. La model card tambien menciona compatibilidad con endpoints tipo OpenAI y una arquitectura base "adaptive" heredada de la familia IteraCoder.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer derivado de Qwen/Qwen3.5-4B (detalle de capas y atencion no disponible) |
| Parametros totales | 4.326.350.848 (~4,33B) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GGUF: Q4_K_M (2685,4 MiB), Q6_K (3398,0 MiB), Q8_0 (4397,0 MiB) |
| Idiomas soportados | Ingles (en), chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (el modelo base IteraCompute/IteraCoder-4B-v4 no indica formato en la informacion disponible) |

## Arquitectura y entrenamiento

IteraCoder-4B-v4-GGUF es una cuantizacion del modelo IteraCompute/IteraCoder-4B-v4, construido sobre Qwen/Qwen3.5-4B. La model card no detalla la configuracion interna de la arquitectura (numero de capas, dimensiones, tipo de atencion ni ventana de contexto); unicamente indica que es un modelo denso de ~4,33B parametros y que la familia IteraCoder se denomina "Adaptive". El pipeline de entrenamiento documentado combina tres etapas: destilacion desde un modelo profesor, SFT, un ajuste ORPO ligero y una fase de RLVR (refuerzo con verificacion) con regularizacion KL sobre 96 tareas orientadas a agentes de codigo. La model card enlaza el repositorio `iteracoder-4b-adaptive` y un "3-stage SFT + ORPO + KL-RLVR pipeline" como referencia abierta del proceso.

El dato de entrenamiento mas citado es la reduccion de las etiquetas think del razonamiento: la familia IteraCoder reporta porcentajes de reduccion como -61,4 % en el 27B, -36,5 % en el 9B y -55,6 % en el 2B; para el 4B la model card solo afirma "1,22x faster" sin cifra exacta de reduccion de etiquetas. No se especifica el numero de tokens de entrenamiento, la composicion del dataset ni el volumen de datos de RLVR. La cuantizacion GGUF se ha realizado con llama.cpp y esta orientada a consumo en GPU de 4 GB.

## Capacidades

- Generacion de codigo y respuesta a prompts de programacion en contexto conversacional.
- Tool calling / function calling, con un 100,00 % declarado en tareas de invocacion de herramientas.
- Comportamiento de agente de codigo de varios pasos, entrenado especificamente con KL-RLVR sobre 96 tareas.
- Modo de razonamiento con etiquetas think, con una sobrecarga reducida respecto a la version base (1,22x de aceleracion declarada frente a la variante original).
- Multilingue limitado al ingles y al chino; no se declarado soporte de espanol.
- Compatibilidad con endpoints tipo OpenAI (tag `endpoints_compatible`).
- Sin capacidades declaradas de vision, audio ni embeddings.
- Uso en streaming conversacional a traves de `llama-cli -cnv` y de Ollama.

## Casos de uso

- Autocompletado y asistencia de codigo en IDE local: el modelo puede cargarse en una GPU de 4 GB con Q4_K_M (2,62 GiB) y servir sugerencias y refactorizaciones sin enviar codigo a la nube, adecuado para entornos con requisitos de confidencialidad.
- Agente de parcheo de repositorios: con soporte de tool calling al 100 % declarado, se puede conectar a herramientas de lectura de ficheros, ejecucion de tests y creacion de PRs en un bucle multi-paso gestionado por un orquestador.
- Integracion en pipelines de CI/CD: el modelo puede invocarse en un paso de revision para generar o reparar tests unitarios, invocar linters mediante function calling y devolver un parche estructurado; su tamano permite desplegarlo en runners con GPU modestas.
- Chat interno de soporte a desarrolladores: la variante conversacional de llama.cpp y Ollama permite mantener sesiones sobre APIs internas del proyecto usando tool calling para consultar documentacion o logs.
- Automatizacion de tareas de shell controladas: combinado con un sandbox de ejecucion y esquemas de funciones restringidos, el modelo puede planificar y lanzar comandos acotados, aprovechando su entrenamiento especifico en tool use.
- Evaluacion y prototipado de agentes de investigacion: los investigadores pueden comparar agentes pequenos contra modelos mayores en un entorno completamente reproducible (greedy, sin llamadas a API), dado que la model card referencia harnesses publicos EvalPlus, BFCL y LiveCodeBench.
- Despliegue en portatiles y edge: la cuantizacion Q6_K (3,32 GiB) y Q8_0 (4,29 GiB) permiten ejecutar el modelo en equipos con 8 GB de RAM/VRAM sin depender de un servidor.

## Benchmarks y rendimiento

La model card indica la existencia de benchmarks deterministas de terceros (modo greedy, presupuesto estandar de 4096 tokens), pero los valores completos no aparecen en la informacion proporcionada. Los unicos datos numericos explicitos son:

| Metrica | Resultado | Contexto |
|---|---|---|
| Pass@1 | 63,89 % | Declarado por el autor en la portada de la model card |
| Tool-Use | 100,00 % | Declarado por el autor en la portada de la model card |
| Velocidad | 1,22x mas rapido | Relativo a la variante base, atribuido a la reduccion de etiquetas think |

No se publican en la informacion disponible valores de MMLU, HumanEval, GSM8K ni de los harnesses EvalPlus, BFCL o LiveCodeBench con los que el autor dice evaluar; no se enumeran resultados comparativos con modelos similares.

## Requisitos de hardware

- VRAM estimada para inferencia: ~2,6 GiB con Q4_K_M, ~3,3 GiB con Q6_K y ~4,3 GiB con Q8_0 (solo pesos; anadir overhead de contexto KV).
- GPU objetivo declarada: 1 GPU de 4 GB (RTX 3050 o portatil similar).
- Cabe en GPU de consumo: si; cualquier GPU con 4-6 GB de VRAM (RTX 3050, 3060, 4060, GTX 1660) o Apple Silicon con 8 GB unificados.
- No apto para despliegue en A100/H100 en terminos economicos, aunque puede ejecutarse en ellos sin aprovechar la capacidad.
- Opciones de despliegue: Ollama (`ollama run hf.co/IteraCompute/IteraCoder-4B-v4-GGUF:Q4_K_M`), llama.cpp (`llama-cli -hf ... -cnv`) y LM Studio; la libreria es GGUF y no se documenta soporte de vLLM o TGI en la informacion disponible.
- Latencia y throughput estimados: no disponibles; la unica cifra proporcionada es la mejora relativa de 1,22x frente a la variante base.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Datos de rendimiento |
|---|---|---|---|---|---|
| IteraCoder-4B-v4-GGUF | ~4,33B | No disponible | Apache 2.0 | GGUF | 63,89 % Pass@1, 100 % Tool-Use (autodeclarado) |
| IteraCoder-2B-v3-GGUF | ~2B (detalle no disponible) | No disponible | No indicada en la informacion disponible | GGUF (1,23 GiB Q4_K_M) | 86,1 % closure, 1,33x faster |
| IteraCoder-9B-v3-GGUF | ~9B (detalle no disponible) | No disponible | No indicada en la informacion disponible | GGUF (5,43 GiB Q4_K_M) | 100 % tool-use tight-budget, 1,26x faster |
| IteraCoder-27B-v4-GGUF | ~27B (detalle no disponible) | No disponible | No indicada en la informacion disponible | GGUF (15,84 GiB Q4_K_M) | -61,4 % think, 1,95x faster |

La comparativa con modelos de terceros (otras familias Qwen o coders de 4B) no esta disponible en la informacion proporcionada. La tabla se limita a los hermanos de la misma familia, cuyas cifras no son directamente comparables porque cada release reporta metricas distintas (closure, tool-use, reduccion de etiquetas).

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan en la model card; el entrenamiento en codigo heredado de Qwen/Qwen3.5-4B puede reproducir los sesgos de idioma (en/zh) y de distribucion de codigo de la base.
- Riesgo de alucinacion: como modelo de 4B destilado, el riesgo de inventar APIs, rutas de importacion o argumentos de funciones es relevante; se recomienda validacion con ejecucion de tests antes de aplicar parches.
- Limites de contexto: no se publica la longitud de contexto soportada, por lo que no se puede garantizar el comportamiento mas alla de prompts cortos.
- Cobertura de idiomas: solo en y zh; no hay soporte declarado de espanol, por lo que las respuestas en castellano pueden degradarse.
- Licencia: Apache 2.0, permisiva para uso comercial, pero no se aclara si el modelo base Qwen/Qwen3.5-4B impone condiciones adicionales; conviene revisar la licencia del modelo base antes de un despliegue comercial.
- Cifras no verificables: las metricas (Pass@1 63,89 %, Tool-Use 100 %, 1,22x) son autodeclaradas por el autor y no se publica la configuracion completa de evaluacion en la informacion disponible.
- Cuantizacion: las cuantizaciones Q4_K_M reducen precision; para tareas de tool calling con esquemas estrictos se recomienda Q6_K o Q8_0.
- Uso de etiquetas think: la model card reduce la verbosidad del razonamiento; si se necesita razonamiento extendido, el modelo puede producir respuestas menos detalladas que la variante base.
- Integracion: no se documenta soporte de vLLM/TGI; para cargas de servidor de alto throughput habria que verificar la madurez de GGUF en esos motores.

## Enlaces

- Hugging Face (este modelo): https://huggingface.co/IteraCompute/IteraCoder-4B-v4-GGUF
- Modelo base: https://huggingface.co/IteraCompute/IteraCoder-4B-v4
- Modelo base original: https://huggingface.co/Qwen/Qwen3.5-4B
- Plataforma IteraCompute: https://iteracompute.com/
- Catalogo de modelos: https://iteracompute.com/models/
- API y documentacion: https://iteracompute.com/docs.html
- Auto routing: https://iteracompute.com/auto/
- Precios: https://iteracompute.com/pricing/
- IteraBot (asistente de escritorio): https://iteracompute.com/harness/
- Repo analogo IteraCoder-4B-adaptive: https://github.com/IteraCompute/iteracoder-4b-adaptive
- Toolkit de cuantizacion: https://github.com/IteraCompute/qwen4-35b-a3b-quant
- Skills MCP: https://github.com/IteraCompute/agent-skills-mcp
- Coleccion familia IteraCoder: https://huggingface.co/collections/IteraCompute/iteracoder-adaptive-family-08b-2b-4b-9b-27b-6b18fca94c0b2c3f98c28deb
- Coleccion cuantizaciones NVFP4/MXFP4: https://huggingface.co/collections/IteraCompute/nvfp4-and-mxfp4-open-weight-quantizations-6b17b7402d966c3919ccd775
- Organizacion IteraCompute: https://huggingface.co/IteraCompute
