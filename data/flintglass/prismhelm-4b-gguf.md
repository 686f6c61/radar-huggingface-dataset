# flintglass/PrismHelm-4B-GGUF

## Resumen

PrismHelm-4B-GGUF es la distribucion cuantizada en formato GGUF (Q4_K_M) de PrismHelm-4B, un modelo especializado en la generacion de charts de Helm v3 para Kubernetes, desarrollado por flintglass sobre la base de Qwen/Qwen3.5-4B. Su proposito es resolver un problema muy concreto: los modelos generalistas fallan de forma sistematica al producir charts de Helm validos que pasen `helm lint --strict` y rendericen correctamente en multiples entornos, mientras que este modelo ha sido ajustado especificamente para esa tarea.

El modelo tiene 4.205.751.296 parametros (arquitectura densa de ~4B) y se distribuye bajo licencia Apache-2.0, con un unico idioma declarado (ingles). El repositorio GGUF ocupa 2.7 GB y esta pensado para ejecutarse con llama.cpp, Ollama y otros runtimes compatibles, lo que permite desplegarlo en hardware modesto.

Su relevancia radica en la mejora medida frente a su propio modelo base: segun la model card, pasa de un 0,00% de exito en la evaluacion oficial de Helm a un 83,80% con el checkpoint entrenado, superando en esa tarea concreta a modelos frontier mucho mas grandes como Qwen3.6-35B-A3B, DeepSeek-V3.2 o GPT-OSS-120B en modo zero-shot.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (derivado de Qwen/Qwen3.5-4B) |
| Parametros totales | 4.205.751.296 (~4,2B) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q4_K_M (GGUF); otras variantes no disponibles |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (llama.cpp / Ollama) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-4B, un transformer denso de aproximadamente 4,2B de parametros, y ha sido ajustado (fine-tuning) por flintglass sobre un corpus propio denominado flintglass/PrismHelm-Hard-Corpus, tambien bajo Apache-2.0. La model card indica que el entrenamiento y la evaluacion se realizaron sobre charts de Helm v3 sinteticos y autocontenidos, verificados mediante `helm lint --strict` y `helm template` en tres entornos (default, staging visible y overrides de produccion ocultos).

El checkpoint publicado corresponde a la epoca 2 (Ep 2), seleccionado estrictamente sobre el conjunto de validacion (n=300). La model card no detalla el numero de tokens de entrenamiento, la composicion exacta del dataset ni si se emplearon tecnicas de RLHF o DPO; esos datos no estan disponibles. La innovacion principal es el propio proceso de verificacion por ejecucion ("execution-verified"): los charts generados se validan con el binario oficial `helm v3.16.4`, lo que convierte la correccion sintactica y funcional en senal de entrenamiento.

## Capacidades

- Generacion de charts de Helm v3 para Kubernetes, con valores por defecto, `values.yaml` y overrides de entorno.
- Verificacion implicita de sintaxis y buenas practicas: el modelo esta entrenado para pasar `helm lint --strict`.
- Renderizado multi-entorno: produce plantillas que funcionan en default, staging y produccion con overrides.
- Higiene de seguridad de Kubernetes (contextos de seguridad, politicas de pod, etc.) segun la evaluacion reportada.
- Generacion de texto conversacional en ingles (tag `conversational`).
- Compatibilidad con endpoints y runtimes de inferencia (`endpoints_compatible`, llama.cpp, Ollama).
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Capacidades de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: solo ingles declarado.
- Vision, audio o modo de razonamiento extendido: no disponibles.

## Casos de uso

- Generacion de charts de Helm en pipelines de CI/CD: el modelo produce `Chart.yaml`, `values.yaml` y plantillas que pasan `helm lint --strict` en un 97,0% de los casos segun la evaluacion, lo que reduce el ciclo de correccion manual antes de abrir un pull request.
- Scaffolding de microservicios en Kubernetes: a partir de una descripcion textual del servicio, el modelo genera el chart completo con deployment, service, ingress y configuracion de recursos, acelerando el onboarding de nuevos servicios.
- Revision y correccion de charts existentes: dado un chart que falla el lint o el render, el modelo puede proponer correcciones de plantillas y valores, aprovechando su entrenamiento con verificacion por ejecucion.
- Estandarizacion de configuracion multi-entorno: el modelo esta evaluado en tres entornos (default, staging y produccion), por lo que es adecuado para generar overrides coherentes entre entornos sin duplicar plantillas.
- Asistente de plataforma interna para equipos DevOps: integrado via Ollama o llama.cpp en una herramienta interna, responde consultas sobre charts y genera fragmentos de Helm en ingles, con una eficiencia de tokens notablemente superior a la del modelo base (941,6 frente a 1760,3 tokens de media).
- Automatizacion de tareas de higiene de seguridad en K8s: el modelo obtiene un 95,6% en la dimension de seguridad de Kubernetes de la evaluacion, por lo que puede usarse para generar plantillas con contextos de seguridad y politicas de pod correctas por defecto.
- Prototipado rapido en entornos de desarrollo local: al ser un GGUF Q4_K_M de 2,55 GB, puede ejecutarse en portatiles o estaciones de trabajo sin GPU dedicada mediante Ollama, lo que facilita probar charts antes de subirlos al cluster.

## Benchmarks y rendimiento

Evaluacion oficial CNCF Helm v3.16.4 sobre `hard_test` (n=500, 1.500 renders en vivo), con `helm lint --strict` y `helm template` en tres entornos:

| Modelo | All-3-Env Helm Pass@1 | `helm lint --strict` | 3-Env Render | K8s Security | Avg Tokens |
|---|---:|---:|---:|---:|---:|
| PrismHelm-4B (Trained, Ep 2) | 83,80% | 97,0% | 96,6% | 95,6% | 941,6 |
| Qwen/Qwen3.5-4B (Zero-Shot Base) | 0,00% | 7,6% | 7,6% | 4,2% | 1760,3 |
| Qwen3.6-35B-A3B (Frontier Zero-Shot) | 57,80% | 88,2% | 87,0% | 85,2% | 1752,5 |
| DeepSeek-V3.2 (Frontier Zero-Shot) | 49,20% | 65,6% | 62,4% | 62,0% | 2138,4 |
| GPT-OSS-120B (Frontier Zero-Shot) | 39,00% | 44,8% | 44,6% | 44,0% | 2544,8 |
| Gemma-4-31B-IT (Frontier Zero-Shot) | 16,60% | 28,2% | 26,8% | 26,6% | 1622,6 |
| Qwen3.8-27B (Frontier Zero-Shot) | 15,40% | 35,6% | 34,4% | 33,8% | 2397,4 |

Datos adicionales reportados por el autor: ganancia neta frente al modelo base identico de +83,80 puntos (0,00% a 83,80%) y reduccion del 46,5% en tokens medios consumidos (1760,3 a 941,6). No se han publicado resultados de benchmarks generalistas (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 2,5-3 GB con cuantizacion Q4_K_M (el archivo GGUF pesa 2,55 GB segun la model card), mas overhead de contexto y runtime.
- GPU recomendadas: cualquier GPU con 4 GB o mas de VRAM; cabe en GPUs consumer como RTX 3060, RTX 4060, RTX 4070 o superiores. Para mayor throughput, A100, H100 o L40S permiten servir varias instancias en paralelo.
- Cabe en GPU consumer: si, en practicamente cualquier GPU consumer moderna con 4 GB o mas de VRAM; tambien puede ejecutarse en CPU via llama.cpp.
- Opciones de despliegue: llama.cpp, Ollama (`ollama run hf.co/flintglass/PrismHelm-4B-GGUF:Q4_K_M`), y runtimes compatibles con GGUF. vLLM y TGI no estan confirmados en la informacion disponible.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada. Como referencia cualitativa, un modelo de 4B en Q4_K_M es apto para inferencia interactiva en GPUs consumer y para despliegue en CPU con latencias mayores.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Helm Pass@1 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| PrismHelm-4B (Ep 2) | ~4,2B denso | No disponible | 83,80% | Apache-2.0 | GGUF en HF |
| Qwen/Qwen3.5-4B (base) | ~4,2B denso | No disponible | 0,00% | Apache-2.0 (segun base) | HF |
| Qwen3.6-35B-A3B | MoE (35B totales) | No disponible | 57,80% | No disponible | HF |
| DeepSeek-V3.2 | No disponible | No disponible | 49,20% | No disponible | HF |

La comparativa debe interpretarse con cautela: PrismHelm-4B esta ajustado especificamente para Helm v3, mientras que los modelos frontier se evaluaron en modo zero-shot sin ajuste para la tarea. La ventaja de PrismHelm es de especializacion y eficiencia (menos tokens por respuesta), no de capacidades generales. Frente a su modelo base identico, la ganancia es de +83,80 puntos, lo que confirma que el ajuste, y no el tamano, es el factor determinante en esta tarea.

## Limitaciones y advertencias

- Entrenamiento y evaluacion sobre charts sinteticos y autocontenidos: repositorios de Helm reales pueden incluir subcharts, CRDs y admission controllers especificos de cluster que el modelo no ha visto durante el entrenamiento.
- Solo ingles declarado: no hay soporte multilingue verificado; las respuestas y la documentacion generada estaran en ingles.
- Riesgo de alucinacion en APIs de Helm y Kubernetes: aunque el modelo esta verificado por ejecucion en el dominio de entrenamiento, puede generar campos, versiones de API o valores inexistentes fuera de la distribucion sintetica.
- Especializacion estrecha: no es un modelo generalista; para tareas ajenas a Helm/Kubernetes su rendimiento no esta caracterizado y probablemente sea inferior al de su modelo base.
- Longitud de contexto no disponible: no se puede garantizar el manejo de charts muy grandes o conversaciones largas sin verificar el limite real de contexto.
- Restricciones de licencia: Apache-2.0 permite uso comercial, modificacion y redistribucion con atribucion; no obstante, el modelo base Qwen/Qwen3.5-4B tiene su propia licencia que debe respetarse en la redistribucion.
- Caveat de produccion: la evaluacion mide correccion sintactica y renderizado, no correccion semantica del despliegue; un chart que pasa `helm lint` y `helm template` puede seguir siendo inseguro o ineficiente en un cluster real.
- Datos de cuantizacion limitados: solo se documenta Q4_K_M; no hay informacion sobre otras cuantizaciones (Q5, Q8, etc.) ni sobre su impacto en la tasa de exito.

## Enlaces

- Hugging Face (modelo GGUF): https://huggingface.co/flintglass/PrismHelm-4B-GGUF
- Hugging Face (modelo base ajustado): https://huggingface.co/flintglass/PrismHelm-4B
- Dataset de entrenamiento: https://huggingface.co/datasets/flintglass/PrismHelm-Hard-Corpus
- Modelo base original: https://huggingface.co/Qwen/Qwen3.5-4B
- Documentacion de Helm v3 (herramienta de evaluacion): https://helm.sh/docs/
