# flintglass/Gemma-4-26B-A4B-PrismOPA-GGUF

## Resumen
Gemma-4-26B-A4B-PrismOPA-GGUF es un ajuste fino especializado del modelo base google/gemma-4-26b-a4b-it, publicado por el usuario flintglass, orientado a la generacion de politicas Rego v1 para Open Policy Agent (OPA) de la CNCF. El modelo se distribuye como un GGUF unico fusionado en cuantizacion Q4_K_M (15,64 GB), listo para su uso con llama.cpp y Ollama, e incorpora un dominio de especializacion muy concreto: policy-as-code y seguridad en la nube.

Se trata de un modelo de arquitectura MoE con 25.233.142.046 parametros totales (aproximadamente 26B) y unos 4B activos por token, segun los metadatos del Hub y la propia model card. Su relevancia radica en que demuestra una mejora sustancial frente al modelo base en una tarea tecnica muy especifica: pasa de un 16,80% a un 80,20% de Pass@1 en evaluacion de ejecucion real con `opa check --strict` y `opa eval` sobre 500 politicas y 6.000 evaluaciones JSON, reduciendo ademas la longitud media de salida un 50,2%.

El ajuste se realizo sobre el dataset sintetico flintglass/PrismOPA-Hard-Corpus, con profesores 100% Apache-2.0, y se publica bajo licencia Apache-2.0. El modelo esta orientado al idioma ingles y a un caso de uso acotado, por lo que no debe considerarse un modelo generalista.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (Mixture of Experts), derivada de google/gemma-4-26b-a4b-it |
| Parametros totales | 25.233.142.046 (~26B) |
| Parametros activos | ~4B (segun model card: "26B MoE / 4B Active") |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M (GGUF fusionado, 15,64 GB) |
| Idiomas soportados | en (ingles) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (llama.cpp / Ollama) |

## Arquitectura y entrenamiento
El modelo hereda la arquitectura MoE del checkpoint google/gemma-4-26b-a4b-it, con aproximadamente 26B de parametros totales y unos 4B activos por token, lo que reduce el coste computacional de inferencia frente a un modelo denso de tamano equivalente. El ajuste fino se realizo sobre flintglass/PrismOPA-Hard-Corpus, un corpus sintetico de politicas Rego v1 y payloads JSON, con profesores bajo licencia Apache-2.0 y sin datos de terceros no permisivos.

La evaluacion se planteo como verificacion de ejecucion real: cada prediccion se valida con la herramienta oficial de la CNCF `opa check --strict` y se ejecuta mediante `opa eval` contra 12 payloads JSON (4 visibles y 8 casos limite adversarios ocultos), a temperatura 0.0, en modo one-shot sin feedback. El checkpoint se selecciono unicamente sobre el conjunto de validacion, y el conjunto de test `hard_test` emplea dominios de seguridad empresarial no vistos. No se documentan detalles de RLHF, DPO ni de la composicion exacta del dataset mas alla de su origen sintetico.

## Capacidades
- Generacion de politicas Rego v1 conformes a la especificacion de Open Policy Agent (OPA) v1.0.1 de la CNCF.
- Cumplimiento estricto de `opa check --strict`, con una tasa del 91,20% en el conjunto de test.
- Razonamiento sobre payloads JSON de entrada y generacion de decisiones de politica ejecutables.
- Reduccion de verbosidad: la longitud media de salida baja de 503,8 a 250,7 tokens frente al modelo base.
- Soporte de ejecucion en llama.cpp y Ollama mediante el formato GGUF.
- Capacidad conversacional basica (etiqueta conversational en el Hub).
- No se documentan capacidades de vision, audio, tool calling ni modo de razonamiento explicito.

## Casos de uso
- Generacion de politicas OPA para control de acceso en Kubernetes: el modelo produce reglas Rego v1 que pueden validarse con `opa check --strict` antes de aplicarse en admission controllers, reduciendo el ciclo de iteracion manual.
- Revision y refactorizacion de politicas existentes: dado un bundle Rego, el modelo puede reescribirlo a sintaxis v1 estricta y proponer casos de prueba con payloads JSON, aprovechando su entrenamiento sobre dominios de seguridad empresarial.
- Integracion en pipelines de CI/CD de seguridad: como paso previo al despliegue, el modelo genera y valida politicas contra payloads conocidos, y el pipeline ejecuta `opa eval` para comprobar el comportamiento esperado.
- Asistente para equipos de plataforma: responde consultas sobre autorizacion basada en atributos (ABAC) y politicas de red, generando fragmentos Rego que el ingeniero revisa antes de fusionar.
- Generacion de conjuntos de pruebas adversariales: el modelo puede proponer payloads limite (los llamados hidden edge cases) para validar politicas propias, dado su entrenamiento en casos adversarios ocultos.
- Documentacion tecnica de politicas: traduce reglas Rego a explicaciones en ingles y viceversa, util para auditorias de cumplimiento donde se requiere justificar cada decision de autorizacion.
- Prototipado rapido de reglas para entornos cloud (AWS, GCP, Azure) en forma de policies OPA, con la ventaja de que la salida es directamente ejecutable y verificable.

## Benchmarks y rendimiento
Evaluacion oficial CNCF OPA v1.0.1 sobre `hard_test` (n = 500 politicas, 6.000 evaluaciones JSON en vivo, temperatura 0.0, one-shot):

| Modelo | All-12 Pass@1 | Strict Rego v1 | Visible 4/4 | Hidden 8/8 | Tokens medios |
|---|---:|---:|---:|---:|---:|
| Gemma-4-26B-A4B-PrismOPA (Q4_K_M) | 80,20% | 91,20% | 89,00% | 80,40% | 250,7 |
| Base google/gemma-4-26b-a4b-it | 16,80% | 30,00% | 19,00% | 17,20% | 503,8 |
| Gemma-4-31B-IT (zero-shot) | 50,60% | 58,80% | 56,80% | 50,80% | 388,2 |
| DeepSeek-V3.2 (zero-shot) | 34,60% | 47,20% | 41,60% | 35,80% | 240,4 |
| Qwen3.8-27B (zero-shot) | 15,20% | 18,80% | 16,20% | 15,20% | 253,1 |
| Qwen3.6-35B-A3B (zero-shot) | 14,40% | 35,80% | 20,60% | 14,80% | 380,1 |
| GPT-OSS-120B (zero-shot) | 1,40% | 2,80% | 1,80% | 1,60% | 438,0 |

Mejora frente al modelo base: +63,40 puntos en All-12 Pass@1, +61,20 puntos en Strict Rego v1 y una reduccion del 50,2% en tokens generados.

## Requisitos de hardware
- VRAM estimada para inferencia: el archivo Q4_K_M ocupa 15,64 GB, por lo que se necesitan aproximadamente 17-20 GB de VRAM para cargar pesos y cache KV con contexto moderado.
- GPU recomendadas: NVIDIA A100 40GB, H100 80GB, RTX 4090 24GB (justa pero viable con contexto limitado), RTX A6000 48GB.
- Cabe en GPU de consumo: si, en RTX 4090 24GB o RTX 3090 24GB con cuantizacion Q4_K_M y contexto reducido; en GPUs de 16GB no cabe sin cuantizaciones menores.
- Opciones de despliegue: llama.cpp, Ollama (`ollama run hf.co/flintglass/Gemma-4-26B-A4B-PrismOPA-GGUF:Q4_K_M`), y servidores compatibles con GGUF como llama-server. No se documenta soporte para vLLM o TGI en la informacion disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | All-12 Pass@1 | Strict Rego v1 | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Gemma-4-26B-A4B-PrismOPA-GGUF | 26B MoE / 4B activos | no disponible | 80,20% | 91,20% | Apache-2.0 | GGUF en el Hub |
| google/gemma-4-26b-a4b-it (base) | 26B MoE / 4B activos | no disponible | 16,80% | 30,00% | Apache-2.0 | Hub de Google |
| Gemma-4-31B-IT | 31B denso | no disponible | 50,60% | 58,80% | Apache-2.0 | Hub de Google |
| DeepSeek-V3.2 | no disponible | no disponible | 34,60% | 47,20% | no disponible | Hub de DeepSeek |
| Qwen3.6-35B-A3B | 35B MoE / 3B activos | no disponible | 14,40% | 35,80% | no disponible | Hub de Qwen |

La comparativa se limita a la tarea de generacion de Rego v1 en el benchmark propio; no se dispone de datos de MMLU, HumanEval u otros benchmarks generales para estos modelos en la informacion proporcionada.

## Limitaciones y advertencias
- Especializacion estrecha: el modelo esta ajustado exclusivamente para Rego/OPA; su rendimiento fuera de ese dominio no esta evaluado y probablemente sea inferior al del modelo base.
- Solo ingles: la model card declara unicamente el idioma en, sin soporte multilingue documentado.
- Riesgo de sobreajuste al formato de prompt del corpus: la propia model card advierte que las tareas comparten el formato de PrismOPA-Hard-Corpus y recomienda validar sobre bundles OPA propios antes de usar en produccion.
- Sesgos: no se documentan analisis de sesgo; al ser un ajuste sintetico, puede reproducir sesgos del modelo base y de los profesores utilizados.
- Alucinacion: como todo modelo generativo, puede producir sintaxis Rego invalida o politicas semanticamente incorrectas; es imprescindible validar con `opa check --strict` y `opa eval` en el pipeline.
- Licencia Apache-2.0: permite uso comercial, pero conviene revisar las condiciones del modelo base google/gemma-4-26b-a4b-it y del dataset, ya que la model card solo menciona su procedencia Apache-2.0.
- Contexto no documentado: se desconoce la longitud maxima de contexto soportada, lo que limita su uso en bundles muy grandes.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: no hay evidencia de uso en produccion ni de mantenimiento activo.
- Requiere herramientas externas (OPA v1.0.1) para verificar la salida; no es un modelo autonomo para despliegue de politicas.

## Enlaces
- Modelo GGUF en Hugging Face: https://huggingface.co/flintglass/Gemma-4-26B-A4B-PrismOPA-GGUF
- Modelo original ajustado: https://huggingface.co/flintglass/Gemma-4-26B-A4B-PrismOPA
- Dataset de entrenamiento: https://huggingface.co/datasets/flintglass/PrismOPA-Hard-Corpus
- Modelo base: https://huggingface.co/google/gemma-4-26b-a4b-it
- Open Policy Agent (CNCF): https://www.openpolicyagent.org/
