# flintglass/PrismOPA-4B-GGUF

## Resumen

PrismOPA-4B-GGUF es la distribucion cuantizada en formato GGUF (Q4_K_M) del modelo PrismOPA-4B, un modelo de lenguaje especializado en la generacion de politicas Rego v1 para Open Policy Agent (OPA) v1.0.1. Lo desarrolla el usuario flintglass y parte del modelo base Qwen/Qwen3.5-4B, sobre el que se ha realizado un ajuste especifico para tareas de policy-as-code en el dominio de seguridad. El modelo tiene 4.205.751.296 parametros y se distribuye bajo licencia Apache-2.0.

El problema que resuelve es concreto: los modelos generalistas, incluso los de frontera, tienen un rendimiento muy bajo a la hora de generar politicas Rego v1 que superen la validacion estricta de OPA y se ejecuten correctamente contra cargas JSON reales. PrismOPA-4B eleva la tasa de exito en ejecucion en vivo del 0,20% del modelo base al 83,20% en el benchmark held-out del autor, con un 97,40% de politicas que pasan `opa check --strict`. La version GGUF permite ejecutar el modelo localmente con llama.cpp u Ollama sin necesidad de GPU de gran capacidad.

Su relevancia actual radica en que demuestra que un modelo de 4B especializado y verificado por ejecucion puede superar ampliamente a modelos de frontera de decenas de veces mas parametros en un dominio tecnico acotado, y ademas con menos tokens de salida (217,4 de media frente a 347,5 del base).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen/Qwen3.5-4B); detalles internos no disponibles |
| Parametros totales | 4.205.751.296 |
| Parametros activos | no disponible (no es MoE segun los metadatos) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M (GGUF) |
| Idiomas soportados | ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (compatible con llama.cpp y Ollama) |

## Arquitectura y entrenamiento

El modelo es un ajuste del modelo base Qwen/Qwen3.5-4B, de arquitectura transformer, cuyos detalles internos (numero de capas, dimensiones, mecanismos de atencion) no se especifican en la informacion disponible. La distribucion publicada es un GGUF fusionado y cuantizado en Q4_K_M, con un tamano de repositorio de 2,7 GB.

El entrenamiento se realizo estrictamente sobre el dataset flintglass/PrismOPA-Hard-Corpus, con profesores 100% Apache-2.0, segun declara el autor. El checkpoint se selecciono unicamente sobre el conjunto de validacion. La evaluacion es de integridad verificada por ejecucion: cada prediccion se comprueba con `opa check --strict` y se ejecuta en vivo con `opa eval` contra 12 cargas JSON (4 visibles y 8 casos limite ocultos) a temperatura 0,0 en regimen 1-shot sin retroalimentacion. El autor advierte que, aunque el conjunto de test usa dominios no vistos y cargas adversariales ocultas, las tareas comparten el formato de prompt del corpus de entrenamiento, por lo que recomienda validar sobre bundles OPA propios antes de llevar el modelo a produccion.

## Capacidades

- Generacion de politicas Rego v1 para Open Policy Agent v1.0.1, con verificacion de sintaxis estricta (`opa check --strict`).
- Razonamiento sobre cargas JSON y evaluacion de politicas en vivo contra multiples casos de prueba.
- Generacion de codigo especializado en el dominio de policy-as-code y seguridad.
- Procesamiento de casos limite adversariales ocultos (8 de 8 en el benchmark del autor).
- Reduccion del numero de tokens de salida frente al modelo base (217,4 frente a 347,5 de media), lo que implica respuestas mas concisas.
- Conversacional (etiqueta conversational en los metadatos del Hub).
- Soporte de tool calling, agentes y capacidades multilingues: no disponible en la informacion proporcionada.

## Casos de uso

- Generacion de politicas Rego para control de acceso en Kubernetes: el modelo puede producir politicas que pasan `opa check --strict` y se ejecutan contra cargas JSON de admission, reduciendo el tiempo de redaccion manual de reglas de seguridad.
- Revision y correccion de politicas existentes en pipelines de CI/CD: dado su 97,40% de validacion estricta, puede integrarse como paso de generacion o reparacion de politicas en un flujo que ejecute `opa eval` como test automatico.
- Policy-as-code en entornos de cumplimiento: generacion de reglas de autorizacion para APIs y microservicios donde se requiere trazabilidad y verificacion por ejecucion antes de desplegar.
- Asistente local para equipos de seguridad: al ejecutarse con Ollama o llama.cpp en hardware modesto, permite a un equipo de plataforma generar y probar politicas sin enviar datos a servicios externos.
- Evaluacion automatizada de bundles OPA: el modelo puede generar casos de prueba y politicas de ejemplo para validar bundles existentes contra cargas JSON conocidas y casos limite.
- Formacion y documentacion tecnica: generacion de ejemplos de politicas Rego v1 comentadas y verificables para guias internas o material de onboarding.
- Prototipado rapido de reglas de autorizacion: para equipos que necesitan una primera version funcional de una politica antes de refinarla manualmente, con la ventaja de que la salida ya es ejecutable en la mayoria de los casos.

## Benchmarks y rendimiento

El autor publica resultados del benchmark held-out oficial de CNCF OPA v1.0.1 (`hard_test`, n = 500 politicas y 6.000 evaluaciones JSON en vivo):

| Modelo | All-12 Pass@1 | Strict Rego v1 | Visible 4/4 | Hidden 8/8 | Tokens medios |
|---|---:|---:|---:|---:|---:|
| PrismOPA-4B (4B) | 83,20% | 97,40% | 93,80% | 84,00% | 217,4 |
| Base Qwen/Qwen3.5-4B | 0,20% | 1,40% | 0,40% | 0,20% | 347,5 |
| Gemma-4-31B-IT (zero-shot) | 50,60% | 58,80% | 56,80% | 50,80% | 388,2 |
| DeepSeek-V3.2 (zero-shot) | 34,60% | 47,20% | 41,60% | 35,80% | 240,4 |
| Qwen3.8-27B (zero-shot) | 15,20% | 18,80% | 16,20% | 15,20% | 253,1 |
| Qwen3.6-35B-A3B (zero-shot) | 14,40% | 35,80% | 20,60% | 14,80% | 380,1 |
| GPT-OSS-120B (zero-shot) | 1,40% | 2,80% | 1,80% | 1,60% | 438,0 |

Mejora declarada frente al modelo base: +83,00 puntos en All-12 Pass@1 (de 0,20% a 83,20%) y reduccion del 37,4% en tokens de salida medios. No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio GGUF Q4_K_M ocupa 2,7 GB, por lo que la inferencia cabe en aproximadamente 3-4 GB de VRAM o memoria unificada, dependiendo del backend y de la longitud de contexto.
- GPU recomendadas: cualquier GPU consumer con 4 GB o mas de VRAM (por ejemplo, RTX 3050, RTX 4060, RTX 4090) es suficiente; tambien puede ejecutarse en CPU.
- Cabe en GPU consumer: si, en practicamente cualquier GPU consumer moderna con al menos 4 GB de VRAM.
- Opciones de despliegue: Ollama (`ollama run hf.co/flintglass/PrismOPA-4B-GGUF:Q4_K_M`), llama.cpp; vLLM y TGI no estan confirmados para este formato en la informacion disponible.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | All-12 Pass@1 | Strict Rego v1 | Licencia | Disponibilidad |
|---|---|---:|---:|---:|---|---|
| PrismOPA-4B-GGUF | 4,2B | no disponible | 83,20% | 97,40% | Apache-2.0 | GGUF en Hugging Face |
| Base Qwen/Qwen3.5-4B | 4B | no disponible | 0,20% | 1,40% | no disponible | Hugging Face |
| Gemma-4-31B-IT | no disponible | no disponible | 50,60% | 58,80% | no disponible | no disponible |
| DeepSeek-V3.2 | no disponible | no disponible | 34,60% | 47,20% | no disponible | no disponible |

La comparativa se limita al benchmark del autor; no se dispone de datos de contexto, licencia ni disponibilidad de los modelos de frontera citados en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible en la informacion proporcionada.
- Riesgo de alucinacion: el modelo esta especializado en Rego v1 y puede producir politicas sintacticamente validas pero semanticamente incorrectas; el autor recomienda validacion por ejecucion antes de produccion.
- Limitaciones de contexto o idioma: solo ingles; la longitud de contexto no esta documentada.
- Restricciones de licencia: Apache-2.0, permite uso comercial con atribucion y sin garantia; el modelo base Qwen/Qwen3.5-4B debe verificarse por separado si se redistribuye.
- Caveat de distribucion sintetica: aunque el test usa dominios no vistos y cargas adversariales ocultas, las tareas comparten el formato de prompt del corpus de entrenamiento; el rendimiento en bundles OPA propios puede diferir del 83,20% publicado.
- El benchmark es autocontenido y publicado por el autor; no hay evaluacion independiente disponible.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, lo que indica ausencia de validacion por parte de la comunidad.

## Enlaces

- Modelo GGUF: https://huggingface.co/flintglass/PrismOPA-4B-GGUF
- Modelo base (no cuantizado): https://huggingface.co/flintglass/PrismOPA-4B
- Dataset de entrenamiento: https://huggingface.co/datasets/flintglass/PrismOPA-Hard-Corpus
- Modelo base Qwen: https://huggingface.co/Qwen/Qwen3.5-4B
- Open Policy Agent: https://www.openpolicyagent.org/
