# flintglass/PrismHelm-9B

## Resumen

PrismHelm-9B es un adaptador LoRA (PEFT) de tipo denso de 9.000 millones de parametros, desarrollado por flintglass y ajustado sobre el modelo base Qwen/Qwen3.5-9B. Su proposito es especializarse en la generacion y correccion de charts de Helm v3 para Kubernetes, cubriendo ficheros multiples (Chart.yaml, values.yaml, templates, helpers, etc.) con verificacion de ejecucion real mediante el binario oficial `helm v3.16.4`.

El modelo aborda un cuello de botella concreto en flujos DevOps: los modelos generalistas rinden mal al generar charts validos y seguros para produccion. Segun la model card, el modelo base sin ajuste obtiene un 1,00% de Pass@1 en el benchmark oficial de tres entornos, mientras que el adaptador entrenado alcanza un 83,40%, con una reduccion del 46,2% en tokens consumidos por generacion (de 1762,2 a 948,4).

Es relevante porque demuestra que un adaptador LoRA pequeno y con licencia Apache-2.0 puede superar a modelos frontera de mayor tamano (Qwen3.6-35B-A3B, DeepSeek-V3.2, GPT-OSS-120B) en una tarea de dominio estrecha y verificable por ejecucion. El repositorio ocupa 0,2 GB y existe una version GGUF independiente para Ollama, llama.cpp y LM Studio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (adaptador LoRA sobre Qwen/Qwen3.5-9B) |
| Parametros totales | 9B (modelo base); adaptador LoRA de tamano no disponible |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q4_K_M (5,29 GB en la version GGUF); otros no disponibles |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | Safetensors (adaptador PEFT LoRA); GGUF en el repo PrismHelm-9B-GGUF |

## Arquitectura y entrenamiento

El modelo es un adaptador PEFT LoRA de rango bajo montado sobre Qwen/Qwen3.5-9B, un transformer denso de 9.000 millones de parametros. No se especifica el rango del LoRA ni los modulos objetivo en la informacion disponible. El adaptador se distribuye en formato safetensors y requiere el modelo base para su uso, salvo en la variante GGUF que empaqueta los pesos fusionados.

El entrenamiento se realizo sobre el dataset sintetico `flintglass/PrismHelm-Hard-Corpus` (100% Apache-2.0), compuesto por charts de aplicaciones Kubernetes autocontenidos y verificados con `helm lint --strict` y `helm template` en tres entornos (default, staging visible y overrides de produccion ocultos). El benchmark de evaluacion usa `n=500` casos de test con 1500 renders reales, y la seleccion del checkpoint se hizo estrictamente sobre validacion (`n=300`, epoca 2). La model card declara explicitamente que los datos son sinteticos y que los repositorios reales de produccion pueden incluir subcharts, CRDs y admission controllers especificos de cluster, aspectos no cubiertos por el entrenamiento.

## Capacidades

- Generacion de charts Helm v3 completos con multiples ficheros (Chart.yaml, values.yaml, templates, _helpers.tpl).
- Validacion implicita de sintaxis y semantica de Helm, ya que el entrenamiento se verifico con `helm lint --strict`.
- Renderizado correcto en multiples entornos mediante `helm template` con overrides diferenciados.
- Aplicacion de higiene de seguridad de Kubernetes (contextos de seguridad, recursos, politicas de pod).
- Reduccion de tokens por generacion frente al modelo base (948,4 frente a 1762,2 de media).
- Capacidad multilingue limitada al ingles.
- Soporte de tool calling, agentes, vision o audio: no disponible en la informacion proporcionada.
- Modo de razonamiento extendido: no disponible.

## Casos de uso

- Generacion automatizada de charts en pipelines de CI/CD: el modelo puede producir un chart Helm completo a partir de una descripcion de aplicacion y validarlo con `helm lint --strict` antes de commitearlo, gracias a su entrenamiento sobre charts verificados por ejecucion.
- Migracion de manifiestos Kubernetes a charts parametrizados: se le entrega un conjunto de YAML planos y genera la estructura Helm con values.yaml y plantillas templatizadas, aplicando los overrides multi-entorno que el modelo aprendio a manejar.
- Revision de charts existentes en pull requests: el modelo detecta errores de renderizado en distintos entornos y problemas de seguridad Kubernetes, reduciendo el trabajo manual de revision en repositorios DevOps.
- Asistente local para desarrolladores con Ollama o llama.cpp: la variante GGUF Q4_K_M de 5,29 GB cabe en una GPU de consumo y permite consultas offline sobre Helm sin enviar codigo a servicios externos.
- Generacion de values.yaml para entornos staging y produccion: el modelo esta entrenado con overrides diferenciados, por lo que puede proponer configuraciones separadas y coherentes con las plantillas.
- Estandarizacion de charts en una organizacion: se usa como generador de referencia para unificar convenciones de nomenclatura, labels y seguridad en todos los charts internos.
- Formacion y documentacion tecnica: el modelo puede explicar y ejemplificar patrones de Helm v3 a partir de los charts del corpus, aunque con las cautelas de alucinacion habituales.

## Benchmarks y rendimiento

Benchmark oficial CNCF Helm v3.16.4 (`hard_test`, `n=500`, 1500 renders reales):

| Modelo | Pass@1 en 3 entornos | `helm lint --strict` | Render en 3 entornos | Seguridad K8s | Tokens medios |
|---|---:|---:|---:|---:|---:|
| PrismHelm-9B (entrenado, ep. 2) | 83,40% | 96,6% | 96,2% | 95,2% | 948,4 |
| Qwen/Qwen3.5-9B (base, zero-shot) | 1,00% | 3,8% | 3,6% | 3,0% | 1762,2 |
| Qwen3.6-35B-A3B (frontera, zero-shot) | 57,80% | 88,2% | 87,0% | 85,2% | 1752,5 |
| DeepSeek-V3.2 (frontera, zero-shot) | 49,20% | 65,6% | 62,4% | 62,0% | 2138,4 |
| GPT-OSS-120B (frontera, zero-shot) | 39,00% | 44,8% | 44,6% | 44,0% | 2544,8 |
| Gemma-4-31B-IT (frontera, zero-shot) | 16,60% | 28,2% | 26,8% | 26,6% | 1622,6 |
| Qwen3.8-27B (frontera, zero-shot) | 15,40% | 35,6% | 34,4% | 33,8% | 2397,4 |

Mejora neta frente al modelo base identico: de 1,00% a 83,40% (+82,40 puntos). Eficiencia de tokens frente al base: de 1762,2 a 948,4 (-46,2%).

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 5,3 GB en Q4_K_M (variante GGUF de 5,29 GB); en precision completa (bf16/fp16) el modelo base de 9B requiere del orden de 18-20 GB, aunque la model card no lo especifica.
- GPU recomendadas: no disponibles en la informacion proporcionada; por tamano, una GPU de 8 GB o superior basta para la variante Q4_K_M.
- Cabe en GPU de consumo: si, en la variante GGUF Q4_K_M, en tarjetas con al menos 8 GB de VRAM (por ejemplo, RTX 3060 Ti, RTX 4060 Ti, RTX 4070 o superiores).
- Opciones de despliegue: Ollama, llama.cpp y LM Studio con la variante GGUF; vLLM, TGI o transformers con el adaptador PEFT sobre el modelo base.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Pass@1 Helm (3 entornos) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| PrismHelm-9B (adaptador LoRA) | 9B | No disponible | 83,40% | Apache-2.0 | Hugging Face (adaptador y GGUF) |
| Qwen/Qwen3.5-9B (base) | 9B | No disponible | 1,00% | No disponible | Hugging Face |
| Qwen3.6-35B-A3B | 35B (MoE, 3B activos) | No disponible | 57,80% | No disponible | No disponible |
| DeepSeek-V3.2 | No disponible | No disponible | 49,20% | No disponible | No disponible |

La comparativa se limita a los datos del benchmark de la model card; no se dispone de informacion sobre otros especialistas en Helm para contrastar.

## Limitaciones y advertencias

- Entrenamiento y evaluacion sobre datos sinteticos: los charts reales de produccion pueden incluir subcharts, CRDs y admission controllers especificos de cluster que el modelo no ha visto.
- Idioma: solo ingles; las peticiones en castellano u otros idiomas pueden degradar la calidad.
- Contexto: la longitud de contexto no esta documentada, lo cual dificulta planificar charts muy grandes o conversaciones multi-turno extensas.
- Riesgo de alucinacion: como cualquier modelo generativo, puede inventar claves de values, campos de la API de Kubernetes o funciones de plantilla inexistentes; se recomienda validar siempre con `helm lint --strict` y `helm template` antes de aplicar.
- Sesgo hacia el estilo del corpus sintetico: puede reproducir convenciones de nomenclatura o estructura del dataset en lugar de las de la organizacion del usuario.
- Licencia Apache-2.0 permisiva para uso comercial, pero el modelo base Qwen/Qwen3.5-9B tiene su propia licencia que debe verificarse antes de desplegar en produccion.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: sin validacion de la comunidad ni soporte conocido.
- El adaptador LoRA requiere cargar el modelo base; la variante GGUF fusionada es la opcion practica para despliegue local.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/flintglass/PrismHelm-9B
- Variante GGUF: https://huggingface.co/flintglass/PrismHelm-9B-GGUF
- Dataset de entrenamiento: https://huggingface.co/datasets/flintglass/PrismHelm-Hard-Corpus
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
