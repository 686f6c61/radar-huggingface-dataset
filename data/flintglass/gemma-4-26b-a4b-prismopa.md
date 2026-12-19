# flintglass/Gemma-4-26B-A4B-PrismOPA

## Resumen

Gemma-4-26B-A4B-PrismOPA es un adaptador LoRA (PEFT) publicado por el usuario flintglass sobre el modelo base `google/gemma-4-26b-a4b-it`, especializado en la generacion y verificacion de politicas Rego v1 para Open Policy Agent (OPA) de CNCF. El modelo resuelve un problema muy concreto: que un LLM produzca politicas Rego sintacticamente validas y semanticamente correctas frente a cargas JSON reales, algo que los modelos generalistas fallan de forma sistematica. El adaptador se entrena sobre el corpus `flintglass/PrismOPA-Hard-Corpus` y se distribuye bajo licencia Apache-2.0.

La relevancia practica del modelo radica en su evaluacion por ejecucion: cada prediccion se valida con `opa check --strict` y se ejecuta con `opa eval` contra 12 payloads JSON (4 visibles y 8 casos adversariales ocultos), a temperatura 0.0 y con un unico ejemplo (1-shot). Segun la model card, el adaptador eleva el Pass@1 de ejecucion en las 12 pruebas del 16,80 % del modelo base al 80,20 %, y la tasa de Rego v1 estricto del 30,00 % al 91,20 %, reduciendo ademas la longitud media de salida un 50,2 % (de 503,8 a 250,7 tokens).

El modelo base es un MoE de 26B parametros totales con 4B activos, lo que permite inferencia en hardware de consumo cuando se cuantiza (la propia model card cita un GGUF Q4_K_M de 15,64 GB). El repositorio PEFT ocupa 0,1 GB y esta etiquetado solo para ingles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (Mezcla de Expertos) sobre transformer, heredada de `google/gemma-4-26b-a4b-it`; el adaptador es un LoRA PEFT |
| Parametros totales | 26B (modelo base) |
| Parametros activos | 4B (modelo base) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible en la informacion del repositorio PEFT; existe una variante GGUF Q4_K_M (15,64 GB) publicada en `flintglass/Gemma-4-26B-A4B-PrismOPA-GGUF` |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA); GGUF en el repositorio hermano |

## Arquitectura y entrenamiento

El artefacto publicado es un adaptador LoRA de tipo PEFT sobre el modelo base `google/gemma-4-26b-a4b-it`, un transformer con arquitectura de mezcla de expertos de 26B parametros totales y 4B activos por token. El adaptador anade conocimiento de dominio especifico (Rego v1 y OPA v1.0.1) sin modificar los pesos base, lo que reduce el tamano del repositorio a 0,1 GB y permite cargar el adaptador sobre el modelo original en frameworks compatibles con PEFT.

El entrenamiento se realizo exclusivamente sobre el dataset `flintglass/PrismOPA-Hard-Corpus`, del que la model card indica que procede de profesores 100 % Apache-2.0 y que cubre dominios de seguridad empresarial no vistos en el conjunto de test `hard_test`. La seleccion del checkpoint se hizo unicamente sobre el split de validacion. No se detallan en la informacion disponible el numero de tokens de entrenamiento, la composicion exacta del dataset, ni si se aplicaron tecnicas de RLHF o DPO. La model card destaca que la evaluacion es 100 % por ejecucion en vivo con `opa check --strict` y `opa eval`, sin retroalimentacion durante la generacion.

## Capacidades

- Generacion de politicas Rego v1 conformes a la especificacion de OPA v1.0.1, verificadas con `opa check --strict`.
- Razonamiento sobre politicas de control de acceso y seguridad (policy-as-code) aplicadas a cargas JSON concretas.
- Ejecucion verificada: el modelo produce politicas que se evaluan con `opa eval` contra payloads JSON, no solo texto plausible.
- Reduccion de verbosidad: la longitud media de salida baja de 503,8 a 250,7 tokens frente al modelo base, lo que sugiere respuestas mas concisas y directas.
- Capacidades heredadas del modelo base Gemma-4-26B-A4B-IT (generacion de texto, codigo, matematicas, posible soporte multilingue), aunque el adaptador esta orientado y etiquetado solo en ingles.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada para este adaptador.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades especiales (modo thinking, vision, audio): no disponible en la informacion proporcionada.

## Casos de uso

- Generacion de politicas OPA para control de acceso: el modelo produce reglas Rego v1 que se validan con `opa check --strict` y se ejecutan con `opa eval` contra payloads JSON, lo que permite generar politicas de autorizacion para APIs y microservicios con una tasa de exito del 80,20 % en el benchmark de 12 pruebas.
- Revision y correccion de politicas existentes: dado un bundle Rego y una carga JSON de ejemplo, el modelo puede reescribir la politica para que pase la validacion estricta y devuelva el resultado esperado, aprovechando su entrenamiento en dominios de seguridad empresarial.
- Integracion en pipelines de CI/CD de seguridad: el adaptador puede ejecutarse en un paso de validacion que genere o repare politicas Rego antes de desplegarlas, con la ventaja de que el modelo base MoE de 4B activos cabe en una GPU de consumo en cuantizacion Q4_K_M (15,64 GB).
- Asistente para equipos de plataforma: un chatbot interno que traduce requisitos de cumplimiento en lenguaje natural a politicas Rego verificables, con la salida pasada por `opa check` antes de mostrarla al usuario.
- Generacion de casos de prueba adversariales: el modelo puede producir payloads JSON y politicas que cubran casos limite, utiles para construir suites de pruebas de regresion en bundles OPA.
- Despliegue local en entornos air-gapped: gracias a la variante GGUF para Ollama, llama.cpp y LM Studio, el modelo puede usarse en estaciones de trabajo sin conexion para tareas de policy-as-code, algo relevante en entornos de seguridad regulados.
- Prototipado rapido de reglas de autorizacion: para equipos que evaluan OPA, el modelo acelera la escritura de politicas iniciales que luego se revisan manualmente, reduciendo el tiempo de iteracion frente a escribir Rego desde cero.

## Benchmarks y rendimiento

La model card publica resultados del benchmark oficial CNCF OPA v1.0.1 (`hard_test`, n = 500 politicas y 6.000 evaluaciones JSON en vivo), a temperatura 0.0 y con 1-shot sin retroalimentacion:

| Modelo | All-12 Pass@1 | Strict Rego v1 | Visible 4/4 | Hidden 8/8 | Avg Tokens |
|---|---:|---:|---:|---:|---:|
| Gemma-4-26B-A4B-PrismOPA (adaptador, 26B MoE / 4B activos, GGUF Q4_K_M 15,64 GB) | 80,20 % | 91,20 % | 89,00 % | 80,40 % | 250,7 |
| Base `google/gemma-4-26b-a4b-it` | 16,80 % | 30,00 % | 19,00 % | 17,20 % | 503,8 |
| Gemma-4-31B-IT (zero-shot frontier) | 50,60 % | 58,80 % | 56,80 % | 50,80 % | 388,2 |
| DeepSeek-V3.2 (zero-shot frontier) | 34,60 % | 47,20 % | 41,60 % | 35,80 % | 240,4 |
| Qwen3.8-27B (zero-shot frontier) | 15,20 % | 18,80 % | 16,20 % | 15,20 % | 253,1 |
| Qwen3.6-35B-A3B (zero-shot frontier) | 14,40 % | 35,80 % | 20,60 % | 14,80 % | 380,1 |
| GPT-OSS-120B (zero-shot frontier) | 1,40 % | 2,80 % | 1,80 % | 1,60 % | 438,0 |

No se han publicado en la informacion disponible resultados de benchmarks generalistas (MMLU, HumanEval, GSM8K u otros) para este adaptador.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita para el adaptador PEFT; la model card cita un GGUF Q4_K_M de 15,64 GB para el modelo completo, lo que sugiere un requisito de VRAM en torno a 16-18 GB en esa cuantizacion.
- GPU recomendadas: no disponibles en la informacion proporcionada. Por el tamano del modelo base (26B totales, 4B activos), cabria esperar viabilidad en GPUs de consumo de gama alta con cuantizacion, pero no se especifican modelos concretos.
- Cabe en GPU de consumo: la existencia de la variante GGUF Q4_K_M de 15,64 GB apunta a que si es posible en GPUs con 16 GB o mas de VRAM, aunque no se detallan modelos concretos.
- Opciones de despliegue: PEFT (carga del adaptador sobre el modelo base), y la variante GGUF para Ollama, llama.cpp y LM Studio, segun la model card. No se mencionan vLLM ni TGI.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | All-12 Pass@1 | Strict Rego v1 | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Gemma-4-26B-A4B-PrismOPA (este adaptador) | 26B MoE / 4B activos | no disponible | 80,20 % | 91,20 % | Apache-2.0 | Hugging Face (PEFT y GGUF) |
| `google/gemma-4-26b-a4b-it` (base) | 26B MoE / 4B activos | no disponible | 16,80 % | 30,00 % | no disponible en la informacion | Hugging Face |
| Gemma-4-31B-IT | 31B | no disponible | 50,60 % | 58,80 % | no disponible en la informacion | Hugging Face |
| DeepSeek-V3.2 | no disponible | no disponible | 34,60 % | 47,20 % | no disponible en la informacion | no disponible |
| Qwen3.8-27B | 27B | no disponible | 15,20 % | 18,80 % | no disponible en la informacion | no disponible |
| Qwen3.6-35B-A3B | 35B MoE / 3B activos | no disponible | 14,40 % | 35,80 % | no disponible en la informacion | no disponible |
| GPT-OSS-120B | 120B | no disponible | 1,40 % | 2,80 % | no disponible en la informacion | no disponible |

La comparativa se limita al benchmark especifico de OPA/Rego publicado por el autor; no hay datos de benchmarks generalistas que permitan comparar en otras tareas.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos especificos en la informacion proporcionada; al ser un adaptador entrenado solo en ingles, el rendimiento en otros idiomas no esta garantizado.
- Riesgo de alucinacion: el modelo puede generar politicas Rego plausibles pero incorrectas; la propia model card recomienda validar en bundles OPA propios antes de desplegar en produccion.
- Limitaciones de contexto o idioma: la longitud de contexto no se especifica; el modelo esta etiquetado unicamente para ingles.
- Restricciones de licencia: el adaptador se publica bajo Apache-2.0, pero el uso comercial depende tambien de la licencia del modelo base `google/gemma-4-26b-a4b-it`, que no se detalla en la informacion proporcionada.
- Caveat de distribucion sintetica: la model card advierte de que, aunque `hard_test` usa dominios no vistos y payloads adversariales ocultos, las tareas comparten el formato de prompt de `PrismOPA-Hard-Corpus`; el rendimiento en prompts con formato distinto puede degradarse.
- Evaluacion con 1-shot y temperatura 0.0: los resultados publicados corresponden a esa configuracion concreta; no hay datos sobre rendimiento zero-shot o con temperatura mayor.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: no hay evidencia externa de uso en produccion ni validacion independiente del benchmark.
- El adaptador no incluye pesos completos: requiere descargar el modelo base y cargar el LoRA con PEFT, lo que anade complejidad de despliegue frente a un modelo standalone.

## Enlaces

- Repositorio Hugging Face del adaptador: https://huggingface.co/flintglass/Gemma-4-26B-A4B-PrismOPA
- Variante GGUF: https://huggingface.co/flintglass/Gemma-4-26B-A4B-PrismOPA-GGUF
- Dataset de entrenamiento: https://huggingface.co/datasets/flintglass/PrismOPA-Hard-Corpus
- Modelo base: `google/gemma-4-26b-a4b-it` (referenciado en la model card; no se proporciona URL directa en la informacion disponible)
