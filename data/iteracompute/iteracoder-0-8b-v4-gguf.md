# IteraCompute/IteraCoder-0.8B-v4-GGUF

## Resumen

IteraCoder-0.8B-v4-GGUF es la distribucion cuantizada en formato GGUF del modelo IteraCoder-0.8B-v4, un modelo de lenguaje de 772.845.888 parametros (aproximadamente 0,8B) desarrollado por IteraCompute y afinado a partir de Qwen/Qwen3.5-0.8B. Esta orientado a generacion de codigo y uso de herramientas (tool use) en entornos de recursos muy limitados, con un objetivo declarado de funcionar en menos de 1 GB de memoria en GPU de borde, portatiles y dispositivos moviles.

La relevancia de esta publicacion radica en su empaquetado: distribuye tres cuantizaciones GGUF (`Q4_K_M`, `Q6_K` y `Q8_0`) compatibles con Ollama, LM Studio y llama.cpp, lo que permite ejecutar el modelo de forma local y sin GPU dedicada. El autor reporta un Pass@1 de 26,80%, un 70,00% en tareas de tool use y una mejora de velocidad de 1,65x respecto a la version base.

El modelo se publica bajo licencia Apache 2.0, con soporte de idiomas ingles y chino, y hereda sus pesos del modelo base IteraCompute/IteraCoder-0.8B-v4, que a su vez deriva de Qwen3.5-0.8B.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (fine-tuning de Qwen/Qwen3.5-0.8B; no se detalla variante interna) |
| Parametros totales | 772.845.888 |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q4_K_M, Q6_K, Q8_0 |
| Idiomas soportados | Ingles, chino |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (tambien disponible el modelo base en safetensors) |

Tamanos de los ficheros GGUF:

| Fichero | Cuantizacion | Tamano |
|---|---|---|
| `IteraCoder-0.8B-v4-Q4_K_M.gguf` | Q4_K_M | 522,0 MiB (0,51 GiB) |
| `IteraCoder-0.8B-v4-Q6_K.gguf` | Q6_K | 616,6 MiB (0,60 GiB) |
| `IteraCoder-0.8B-v4-Q8_0.gguf` | Q8_0 | 795,0 MiB (0,78 GiB) |

## Arquitectura y entrenamiento

IteraCoder-0.8B-v4 es un modelo denso de aproximadamente 772,8 millones de parametros derivado de Qwen/Qwen3.5-0.8B mediante un pipeline de tres etapas que el autor denomina «SFT + ORPO + KL-RLVR». La model card indica que el modelo ha sido optimizado para reducir la longitud de las cadenas de razonamiento, lo que se traduce en una mejora declarada de velocidad de 1,65x.

No se proporcionan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset, el detalle de las fases de preferencias (ORPO) ni las caracteristicas tecnicas del modelo base Qwen3.5-0.8B (tipo de atencion, longitud de contexto, vocabulario). La model card menciona la existencia de una pipeline oficial de evaluacion con harness de terceros (EvalPlus, BFCL y LiveCodeBench) y de toolkits de cuantizacion NVFP4, MXFP4 y FP8, pero no detalla su aplicacion a esta variante de 0,8B.

## Capacidades

- Generacion de texto y codigo, con enfasis en tareas de programacion.
- Uso de herramientas (tool use / function calling), con un 70,00% reportado en la evaluacion del autor.
- Comportamiento de agente de codigo adaptativo, orientado a tareas de varios pasos.
- Razonamiento con cadenas de pensamiento reducidas (el autor reporta optimizacion de las etiquetas think).
- Soporte multilingue limitado a ingles y chino.
- Compatibilidad con endpoints conversacionales y con el ecosistema de inferencia local (Ollama, LM Studio, llama.cpp).
- No se mencionan capacidades de vision, audio ni modo de razonamiento explicito adicional.

## Casos de uso

- Autocompletado de codigo en el IDE: el modelo, con 0,51 GiB en Q4_K_M, cabe en memoria de un portatil sin GPU dedicada y puede ofrecer sugerencias locales con baja latencia, sin enviar codigo a servicios externos.
- Asistente de programacion en dispositivos de borde: pensado para entornos con menos de 1 GB de memoria, como portatiles ligeros o dispositivos moviles, donde un modelo de 0,8B cuantizado es suficiente para tareas acotadas de generacion.
- Agente de tool use en pipelines locales: el 70,00% reportado en tool use permite integrarlo en flujos que invocan funciones (lectura de ficheros, ejecucion de comandos) en un entorno de escritorio o CI.
- Generacion de pruebas unitarias y esqueletos de funciones en proyectos pequenos, aprovechando su entrenamiento en tareas de codigo.
- Filtrado y clasificacion de fragmentos de codigo en herramientas de analisis estatico, donde el coste computacional debe ser minimo.
- Educacion y prototipado: permite a estudiantes y desarrolladores explorar modelos de codigo en local sin necesidad de GPU, usando `ollama run hf.co/IteraCompute/IteraCoder-0.8B-v4-GGUF:Q4_K_M`.
- Como componente de un pipeline mayor: al ser un modelo pequeno, puede actuar como generador rapido en un esquema de decodificacion especulativa junto a un modelo de mayor tamano.

## Benchmarks y rendimiento

La model card reporta los siguientes valores agregados, sin desglose por tarea:

| Metrica | Valor reportado |
|---|---|
| Pass@1 | 26,80% |
| Tool use | 70,00% |
| Mejora de velocidad | 1,65x |
| Objetivo de memoria | < 1 GB en GPU de borde / portatil / movil |

No se han publicado resultados detallados de benchmarks por tarea (MMLU, HumanEval, GSM8K, BFCL, LiveCodeBench) en la informacion disponible. La model card menciona que existe un grafico de evaluacion de 36 tareas deterministas, pero no se incluyen sus cifras numericas.

## Requisitos de hardware

- VRAM estimada para inferencia segun cuantizacion: aproximadamente 0,51 GiB para Q4_K_M, 0,60 GiB para Q6_K y 0,78 GiB para Q8_0, mas la memoria de la ventana de contexto y el overhead de la runtime.
- GPU recomendadas: no se indican modelos concretos; el autor apunta a GPU de borde con menos de 1 GB de memoria disponible y a portatiles y moviles.
- Cabe en GPU de consumo: si, practicamente en cualquier GPU moderna (integrada o dedicada) con al menos 1-2 GB de memoria libre; no requiere GPU dedicada.
- Opciones de despliegue: Ollama (`ollama run hf.co/IteraCompute/IteraCoder-0.8B-v4-GGUF:Q4_K_M`), llama.cpp (`llama-cli -hf IteraCompute/IteraCoder-0.8B-v4-GGUF:Q4_K_M -cnv`), LM Studio y, presumiblemente, la API compatible de IteraCompute.
- Latencia y throughput: no se proporcionan cifras absolutas; solo la mejora relativa de 1,65x frente al modelo base.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Rendimiento reportado |
|---|---|---|---|---|---|
| IteraCoder-0.8B-v4-GGUF | 772,8M | No disponible | Apache 2.0 | GGUF | Pass@1 26,80%, tool use 70,00% |
| IteraCoder-2B-v3 | 2B (no especificado) | No disponible | No indicada en la informacion | GGUF (1,23 GiB) | 86,1% de cierre, 1,33x de velocidad |
| IteraCoder-4B-v4 | 4B (no especificado) | No disponible | No indicada en la informacion | GGUF (2,62 GiB) | 100% tool use en presupuesto ajustado, 1,22x de velocidad |
| Qwen/Qwen3.5-0.8B | 0,8B (base) | No disponible | No indicada en la informacion | No disponible | No disponible |

La comparacion con el modelo base Qwen3.5-0.8B no se puede completar con datos numericos porque la model card no incluye sus resultados. Tampoco se dispone de cifras de modelos comparables de terceros (Llama 3.2 1B, Gemma 2 2B, etc.) en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo solo soporta ingles y chino; no se ha evaluado su rendimiento en castellano.
- No se publica la longitud de contexto, por lo que el uso en tareas de contexto largo debe validarse empiricamente.
- El Pass@1 reportado (26,80%) es bajo en terminos absolutos: es adecuado para tareas acotadas y asistencia local, no para generacion de codigo de produccion sin revision.
- El 70,00% de tool use implica un 30% de fallo en ese tipo de tareas; no debe usarse en flujos criticos sin validacion y reintentos.
- No hay informacion sobre sesgos del modelo ni sobre la composicion de los datos de entrenamiento.
- Riesgo de alucinacion presente, como en cualquier modelo de este tamano; la revision humana es necesaria.
- La licencia Apache 2.0 permite uso comercial con atribucion, pero el modelo base Qwen3.5-0.8B deberia verificarse por si impone condiciones adicionales.
- No hay cifras publicadas de benchmarks detallados ni de latencia absoluta; las afirmaciones de rendimiento provienen del propio autor y no han sido verificadas de forma independiente.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no existe validacion de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/IteraCompute/IteraCoder-0.8B-v4-GGUF
- Modelo base: https://huggingface.co/IteraCompute/IteraCoder-0.8B-v4
- Modelo base original: https://huggingface.co/Qwen/Qwen3.5-0.8B
- Coleccion IteraCoder Adaptive Family: https://huggingface.co/collections/IteraCompute/iteracoder-adaptive-family-08b-2b-4b-9b-27b-6b18fca94c0b2c3f98c28deb
- Coleccion de cuantizaciones FP4/FP8: https://huggingface.co/collections/IteraCompute/nvfp4-and-mxfp4-open-weight-quantizations-6b17b7402d966c3919ccd775
- Organizacion IteraCompute: https://huggingface.co/IteraCompute
- Plataforma API: https://iteracompute.com/
- Catalogo de modelos: https://iteracompute.com/models/
- Documentacion de API: https://iteracompute.com/docs.html
- IteraBot (asistente de escritorio): https://iteracompute.com/harness/
- Repositorio GitHub de IteraBot: https://github.com/IteraCompute/IteraBot-Releases
- Toolkit de cuantizacion: https://github.com/IteraCompute/qwen4-35b-a3b-quant
- Pipeline adaptativo: https://github.com/IteraCompute/iteracoder-4b-adaptive
- Skills de agentes: https://github.com/IteraCompute/agent-skills-mcp
