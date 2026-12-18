# flintglass/Gemma-4-E4B-PrismNginx

## Resumen

Gemma-4-E4B-PrismNginx es un adaptador LoRA (PEFT) entrenado por el usuario flintglass sobre el modelo base `google/gemma-4-e4b-it`. Su proposito es especializar al modelo en la generacion y validacion de configuraciones de NGINX para entornos de produccion, con enfasis en sintaxis `crossplane` (el parser oficial de NGINX Inc.), endurecimiento de seguridad TLS 1.2/1.3 y buenas practicas de proxy inverso. El adaptador se publica bajo licencia Apache-2.0 y se distribuye como un unico archivo `adapter_model.safetensors` de aproximadamente 0,3 GB.

El problema que aborda es la fiabilidad de los LLM genericos al producir configuraciones de infraestructura criticas: el modelo base `google/gemma-4-e4b-it` obtiene un 66,60% de All-Pass@1 en el conjunto de evaluacion `PrismNginx hard_test` (n=500 configuraciones en cuatro dominios empresariales disjuntos), mientras que el adaptador alcanza un 99,40%. La relevancia actual reside en que demuestra que un ajuste LoRA sobre un modelo pequeno (4,5B efectivos) puede superar a modelos frontera de 27B a 120B en una tarea vertical muy tecnica cuando se entrena con un corpus verificado por ejecucion.

Al ser un adaptador PEFT, no es un modelo autonomo: requiere cargar `google/gemma-4-e4b-it` como base. Para inferencia local sin dependencias de PEFT, el autor ofrece una version GGUF cuantizada Q4_K_M en el repositorio `flintglass/Gemma-4-E4B-PrismNginx-GGUF`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer decoder-only `google/gemma-4-e4b-it` |
| Parametros totales | No disponible para el adaptador; modelo base E4B (4,5B efectivos segun el autor) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible en el repositorio PEFT; el autor publica GGUF Q4_K_M en repo separado |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache-2.0 |
| Formato de pesos | `adapter_model.safetensors` (PEFT LoRA); GGUF Q4_K_M en repo separado |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA de bajo rango acoplado a `google/gemma-4-e4b-it`. El repositorio ocupa 0,3 GB, lo que confirma que solo se almacenan los pesos del adaptador y no el modelo base. La libreria declarada es `peft` y el formato de pesos es `safetensors`.

El entrenamiento se realizo sobre el dataset `flintglass/PrismNginx-Hard-Corpus`, descrito por el autor como 100% Apache-2.0. La model card etiqueta el adaptador como "execution-verified", lo que indica que las muestras del corpus fueron validadas mediante ejecucion del parser `crossplane` de NGINX Inc. y comprobaciones de seguridad. No se detallan en la informacion disponible el numero de tokens de entrenamiento, la composicion exacta del dataset, la configuracion de LoRA (rango, alpha, modulos objetivo) ni si se emplearon tecnicas de RLHF o DPO. Tampoco se especifican innovaciones de decodificacion o atencion.

## Capacidades

- Generacion de configuraciones NGINX validas sintacticamente segun el parser `crossplane` de NGINX Inc. (100,00% de AST valido en la evaluacion reportada).
- Endurecimiento de seguridad TLS 1.2/1.3 y evitacion de la perdida de cabeceras `add_header` en contextos anidados (99,40% en la metrica de seguridad).
- Higiene de proxy inverso: 100,00% en la metrica de Proxy Hygiene del conjunto de evaluacion.
- Especializacion en dominios DevOps, SRE, reverse proxy y seguridad.
- Capacidades heredadas del modelo base `google/gemma-4-e4b-it` (generacion de texto, razonamiento, codigo), aunque no se documentan en la informacion disponible.
- Soporte de tool calling, function calling, agentes, multi-step reasoning, vision o audio: no disponible en la informacion proporcionada.
- Capacidades multilingues: el modelo declara unicamente ingles (`en`).

## Casos de uso

- Generacion de configuraciones NGINX en produccion: el adaptador produce bloques `server`, `location` y `upstream` que pasan el parser `crossplane` en el 100% de los casos evaluados, lo que reduce el riesgo de despliegues fallidos por errores de sintaxis en pipelines de infraestructura como codigo.
- Auditoria y remediacion de seguridad TLS: con un 99,40% de cumplimiento en la metrica de seguridad, el modelo puede revisar configuraciones existentes y proponer cambios para forzar TLS 1.2/1.3 y corregir la perdida de cabeceras `add_header` en bloques anidados.
- Asistente de SRE para proxy inverso: integrado en herramientas de chat operativo, el modelo responde consultas sobre directivas de NGINX, balanceo de carga y reescritura de URL con conocimiento especifico del dominio.
- Generacion de configuraciones para multiples dominios empresariales: la evaluacion cubre cuatro dominios empresariales disjuntos, lo que sugiere capacidad de generalizacion entre entornos con requisitos distintos.
- Revision automatizada en pull requests: el adaptador puede ejecutarse en CI para validar que las configuraciones NGINX propuestas cumplan las politicas de seguridad y sintaxis antes de fusionar.
- Migracion de configuraciones legacy: el modelo puede reescribir configuraciones antiguas a formas compatibles con TLS moderno y buenas practicas de proxy, manteniendo la validez sintactica.
- Despliegue local en entornos aislados: al existir una version GGUF Q4_K_M, el modelo puede ejecutarse en estaciones de trabajo o entornos sin acceso a internet mediante Ollama o llama.cpp, lo que es adecuado para infraestructura sensible.

## Benchmarks y rendimiento

Resultados reportados por el autor en `PrismNginx hard_test` (n=500 configuraciones, 4 dominios empresariales disjuntos):

| Modelo | All-Pass@1 | AST valido | Seguridad | Proxy Hygiene | Tokens medios |
|---|---:|---:|---:|---:|---:|
| Gemma-4-E4B-PrismNginx (E4B, 4,5B ef.) | 99,40% | 100,00% | 99,40% | 100,00% | 1168,2 |
| Qwen3.8-27B (Frontier) | 89,20% | 98,60% | 98,00% | 98,60% | 654,4 |
| Qwen3.6-35B-A3B (Frontier) | 73,60% | 100,00% | 78,80% | 100,00% | 723,1 |
| DeepSeek-V3.2 (Frontier) | 71,60% | 100,00% | 81,80% | 100,00% | 548,1 |
| Gemma-4-31B-IT (Frontier) | 67,40% | 98,20% | 98,00% | 79,40% | 1030,7 |
| google/gemma-4-e4b-it (Base) | 66,60% | 97,60% | 82,40% | 95,80% | 932,6 |
| GPT-OSS-120B (Frontier) | 39,20% | 53,60% | 51,60% | 51,20% | 1406,3 |

El autor reporta una mejora de +32,80 puntos en All-Pass@1 respecto al modelo base (66,60% a 99,40%) y una reduccion del 25,3% en tokens de salida medios (932,6 a 1168,2 en la tabla, aunque la model card indica "-25.3% reduction"; la direccion de la variacion no es consistente con los valores mostrados).

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita. El adaptador PEFT ocupa 0,3 GB; el modelo base `google/gemma-4-e4b-it` (4,5B efectivos) requiere aproximadamente 9-10 GB en FP16/BF16 y alrededor de 3-4 GB en cuantizacion Q4_K_M, aunque estos valores no estan confirmados en la informacion proporcionada.
- GPU recomendadas: no disponible. Por tamano del modelo base, cabria esperar compatibilidad con GPUs consumer de 8-12 GB en cuantizacion, pero no hay datos confirmados.
- Cabe en consumer GPU: no disponible de forma confirmada; la existencia de un GGUF Q4_K_M sugiere que si es viable en GPUs consumer.
- Opciones de despliegue: PEFT + Transformers (carga del adaptador sobre el modelo base); Ollama, llama.cpp y LM Studio mediante el repositorio GGUF `flintglass/Gemma-4-E4B-PrismNginx-GGUF`. vLLM y TGI no se mencionan.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | All-Pass@1 (hard_test) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Gemma-4-E4B-PrismNginx | E4B (4,5B ef.) + LoRA | No disponible | 99,40% | Apache-2.0 | Hugging Face (PEFT y GGUF) |
| google/gemma-4-e4b-it (base) | E4B (4,5B ef.) | No disponible | 66,60% | No disponible | Hugging Face |
| Gemma-4-31B-IT | 31B | No disponible | 67,40% | No disponible | Hugging Face |
| Qwen3.8-27B | 27B | No disponible | 89,20% | No disponible | No disponible |
| GPT-OSS-120B | 120B | No disponible | 39,20% | No disponible | No disponible |

La comparativa se limita a la metrica All-Pass@1 del conjunto `PrismNginx hard_test` reportada por el autor; no hay datos de contexto, licencia ni disponibilidad para los modelos frontera en la informacion proporcionada.

## Limitaciones y advertencias

- Especializacion estrecha: el adaptador esta entrenado exclusivamente para NGINX y dominios relacionados (DevOps, SRE, seguridad, reverse proxy); su rendimiento fuera de ese dominio no esta documentado.
- Idioma: solo ingles (`en`); no se garantiza calidad en castellano ni en otros idiomas.
- Dependencia del modelo base: el repositorio PEFT no es autonomo; requiere descargar `google/gemma-4-e4b-it` y cargar el adaptador con `peft`.
- Riesgo de alucinacion: no se documentan tasas de alucinacion; aunque el 100% de AST valido reduce errores de sintaxis, la correccion semantica de la configuracion generada no esta garantizada por el parser.
- Sesgos conocidos: no disponible.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero la licencia del modelo base `google/gemma-4-e4b-it` debe verificarse por separado, ya que no se detalla en la informacion disponible.
- Caveat de evaluacion: los benchmarks son autoreportados por el autor en su propio conjunto `PrismNginx hard_test`; no hay evaluacion independiente.
- Inconsistencia en la metrica de tokens: la model card indica una reduccion del 25,3% en tokens medios, pero la tabla muestra un aumento de 932,6 a 1168,2; conviene tratar ese dato con cautela.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta; madurez y soporte de la comunidad no verificables.

## Enlaces

- Repositorio Hugging Face (adaptador PEFT): https://huggingface.co/flintglass/Gemma-4-E4B-PrismNginx
- Repositorio GGUF Q4_K_M: https://huggingface.co/flintglass/Gemma-4-E4B-PrismNginx-GGUF
- Dataset de entrenamiento: https://huggingface.co/datasets/flintglass/PrismNginx-Hard-Corpus
- Modelo base: https://huggingface.co/google/gemma-4-e4b-it
