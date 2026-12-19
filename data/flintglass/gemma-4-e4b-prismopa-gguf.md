# flintglass/Gemma-4-E4B-PrismOPA-GGUF

## Resumen

Gemma-4-E4B-PrismOPA-GGUF es un ajuste fino del modelo google/gemma-4-e4b-it especializado en la generacion de politicas Rego v1 para Open Policy Agent (OPA), empaquetado como GGUF cuantizado en Q4_K_M para su uso con llama.cpp y Ollama. Lo desarrolla el usuario flintglass y se distribuye bajo licencia Apache-2.0. El modelo resuelve un problema muy concreto: los modelos generalistas, incluso frontera, fallan de forma sistematica al escribir politicas Rego que pasen la validacion estricta de OPA y se ejecuten correctamente contra payloads JSON reales.

El ajuste se ha realizado sobre el corpus sintetico flintglass/PrismOPA-Hard-Corpus y se evalua con ejecucion real mediante opa check --strict y opa eval sobre 12 payloads JSON (4 visibles y 8 casos limite ocultos). Los resultados reportados por el autor muestran un salto de 0,80 % a 84,20 % en Pass@1 de ejecucion completa, con una reduccion del 54,7 % en tokens de salida medios. El modelo tiene 7.463.013.674 parametros en el checkpoint y el autor lo describe como "4.5B Effective Dense" en el GGUF Q4_K_M de 4,94 GB.

Es relevante ahora porque lleva una tarea de policy-as-code con verificacion de ejecucion a un modelo pequeno que cabe en GPU de consumo, algo que los modelos frontera de la tabla comparativa no consiguen en zero-shot (Gemma-4-31B-IT se queda en 50,60 % y DeepSeek-V3.2 en 34,60 %).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (derivado de google/gemma-4-e4b-it); detalles internos no disponibles |
| Parametros totales | 7.463.013.674 (metadatos del Hub); el autor indica "4.5B Effective Dense" |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q4_K_M (unica publicada en este repo) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (llama.cpp / Ollama) |
| Modelo base | google/gemma-4-e4b-it |
| Dataset de entrenamiento | flintglass/PrismOPA-Hard-Corpus |
| Tamano del repositorio | 5,3 GB |
| Version de OPA objetivo | CNCF OPA v1.0.1, Rego v1 |

## Arquitectura y entrenamiento

El modelo parte de google/gemma-4-e4b-it y se ajusta sobre el corpus sintetico flintglass/PrismOPA-Hard-Corpus, compuesto integramente por profesores con licencia Apache-2.0 segun el autor. El checkpoint se selecciona unicamente sobre el split de validacion, y el conjunto de test (hard_test) emplea dominios de seguridad empresarial no vistos y payloads adversariales ocultos. No se detallan en la informacion disponible el numero de tokens de entrenamiento, la composicion exacta del dataset ni si se aplicaron tecnicas de RLHF o DPO.

La innovacion principal no es arquitectonica sino de metodologia de evaluacion y de especializacion: todas las predicciones se verifican con opa check --strict y se ejecutan en vivo con opa eval contra 12 payloads JSON (4 visibles y 8 casos limite ocultos) a temperatura 0,0 con 1-shot y sin retroalimentacion. El autor advierte que, aunque hard_test usa dominios no vistos, las tareas comparten el formato de prompt del corpus, por lo que recomienda validar sobre bundles OPA propios antes de llevar el modelo a produccion. No se mencionan innovaciones como decodificacion especulativa, atencion lineal ni modos de razonamiento extendido.

## Capacidades

- Generacion de politicas Rego v1 conformes con OPA v1.0.1, verificadas con opa check --strict.
- Generacion de politicas disenadas para ejecutarse correctamente contra payloads JSON de entrada (evalucion en vivo con opa eval).
- Manejo de casos limite adversariales ocultos en dominios de seguridad empresarial no vistos durante el entrenamiento.
- Reduccion del numero de tokens de salida frente al modelo base (253,9 frente a 561,0 de media), lo que implica respuestas mas concisas.
- Capacidad conversacional segun los tags del Hub (conversational) y compatibilidad con endpoints.
- Soporte de despliegue en llama.cpp y Ollama mediante GGUF Q4_K_M.
- No se documentan capacidades de tool calling, uso de agentes, vision, audio ni modo de razonamiento extendido.

## Casos de uso

- Generacion de politicas de control de acceso en Kubernetes: el modelo produce reglas Rego v1 que se validan con opa check --strict y se ejecutan contra objetos JSON de admision, reduciendo el ciclo de prueba y error frente a un modelo generalista.
- Revision de pull requests en repositorios de policy-as-code: integrado en CI/CD, el modelo genera o corrige politicas Rego y el pipeline ejecuta opa eval contra payloads de prueba para aceptar o rechazar el cambio.
- Traduccion de requisitos de cumplimiento a politicas ejecutables: a partir de una descripcion en lenguaje natural de una regla de seguridad, el modelo emite una politica Rego que se valida y ejecuta contra datos de ejemplo antes de desplegarse.
- Asistente interno de seguridad para equipos de plataforma: responde consultas sobre como expresar una restriccion en Rego v1, con la ventaja de que el modelo cabe en una GPU de consumo y puede desplegarse on-premise con Ollama.
- Generacion de pruebas para politicas existentes: el modelo puede producir payloads JSON y politicas de contraste para verificar el comportamiento de reglas ya desplegadas, dado su entrenamiento sobre evaluacion en vivo.
- Migracion de politicas Rego v0 a Rego v1: el modelo genera la version compatible con OPA v1.0.1, que es el objetivo declarado del ajuste, y el resultado se valida con opa check --strict.
- Filtrado previo en pipelines de revision de infraestructura: el modelo actua como primera pasada que propone politicas candidatas, que luego un revisor humano o un conjunto de pruebas mas amplio confirma.

## Benchmarks y rendimiento

Resultados del benchmark oficial CNCF OPA v1.0.1 held-out (hard_test, n = 500 politicas / 6.000 evaluaciones JSON en vivo) reportados por el autor:

| Modelo | All-12 Pass@1 | Strict Rego v1 | Visible 4/4 | Hidden 8/8 | Avg Tokens |
|---|---:|---:|---:|---:|---:|
| Gemma-4-E4B-PrismOPA (Q4_K_M) | 84,20 % | 96,80 % | 95,00 % | 84,60 % | 253,9 |
| Base google/gemma-4-e4b-it | 0,80 % | 1,60 % | 1,00 % | 0,80 % | 561,0 |
| Gemma-4-31B-IT (zero-shot) | 50,60 % | 58,80 % | 56,80 % | 50,80 % | 388,2 |
| DeepSeek-V3.2 (zero-shot) | 34,60 % | 47,20 % | 41,60 % | 35,80 % | 240,4 |
| Qwen3.8-27B (zero-shot) | 15,20 % | 18,80 % | 16,20 % | 15,20 % | 253,1 |
| Qwen3.6-35B-A3B (zero-shot) | 14,40 % | 35,80 % | 20,60 % | 14,80 % | 380,1 |
| GPT-OSS-120B (zero-shot) | 1,40 % | 2,80 % | 1,80 % | 1,60 % | 438,0 |

No se han publicado resultados de benchmarks generales (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 5 GB para el GGUF Q4_K_M de 4,94 GB, mas la sobrecarga de contexto y del runtime de llama.cpp.
- GPU recomendadas: cualquier GPU con 6-8 GB de VRAM o mas; cabe en RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070, RTX 4090, A100 y H100. No se han publicado requisitos especificos del autor.
- Cabe en GPU de consumo: si, con el Q4_K_M de 4,94 GB es viable en tarjetas de 8 GB o superiores.
- Opciones de despliegue: llama.cpp y Ollama (comando publicado: ollama run hf.co/flintglass/Gemma-4-E4B-PrismOPA-GGUF:Q4_K_M). No se mencionan vLLM ni TGI para este repo GGUF.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | All-12 Pass@1 (OPA) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Gemma-4-E4B-PrismOPA-GGUF | 7.463.013.674 en checkpoint; "4.5B Effective Dense" | No disponible | 84,20 % | Apache-2.0 | GGUF en Hugging Face |
| google/gemma-4-e4b-it (base) | No disponible | No disponible | 0,80 % | No disponible | Hugging Face |
| Gemma-4-31B-IT | No disponible | No disponible | 50,60 % | No disponible | No disponible |
| DeepSeek-V3.2 | No disponible | No disponible | 34,60 % | No disponible | No disponible |
| GPT-OSS-120B | No disponible | No disponible | 1,40 % | No disponible | No disponible |

La comparativa se limita a los datos de la tabla del autor sobre la tarea OPA; no hay datos de contexto, licencia ni disponibilidad para el resto de modelos en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo esta entrenado y evaluado sobre un corpus sintetico; el autor advierte que las tareas de hard_test comparten el formato de prompt del corpus, por lo que hay que validar sobre bundles OPA propios antes de produccion.
- Solo soporta ingles (en) segun los metadatos del Hub.
- La longitud de contexto no esta documentada, lo que dificulta planificar su uso con politicas o payloads extensos.
- Riesgo de alucinacion en dominios de seguridad no cubiertos por el corpus; el propio autor recomienda validacion con opa check --strict y opa eval antes de desplegar.
- Los benchmarks reportados son del autor y no han sido replicados de forma independiente; las cifras de modelos frontera de la tabla son zero-shot y no equivalen a un ajuste fino comparable.
- La licencia Apache-2.0 permite uso comercial, pero el modelo base google/gemma-4-e4b-it tiene su propia licencia que no se detalla en la informacion disponible y conviene verificar antes de uso comercial.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia de uso en produccion por terceros.
- No se documentan capacidades de tool calling, agentes, vision ni modo de razonamiento; no debe asumirse que las tenga.
- El checkpoint se selecciono solo sobre validacion, sin datos de test; el rendimiento en distribuciones distintas del corpus puede degradarse.

## Enlaces

- Repositorio GGUF: https://huggingface.co/flintglass/Gemma-4-E4B-PrismOPA-GGUF
- Modelo original sin cuantizar: https://huggingface.co/flintglass/Gemma-4-E4B-PrismOPA
- Dataset de entrenamiento: https://huggingface.co/datasets/flintglass/PrismOPA-Hard-Corpus
- Modelo base: google/gemma-4-e4b-it (no se proporciona URL en la informacion disponible)
