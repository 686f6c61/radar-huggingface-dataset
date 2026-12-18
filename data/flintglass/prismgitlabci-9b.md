# flintglass/PrismGitLabCI-9B

## Resumen

PrismGitLabCI-9B es un adaptador LoRA de tipo PEFT entrenado por el usuario flintglass sobre el modelo base Qwen/Qwen3.5-9B. Su especialidad es generar y corregir ficheros `.gitlab-ci.yml` conformes al esquema oficial Draft-07 de GitLab CI, con grafos `needs:` acíclicos y verificacion de seguridad en la cadena de suministro. El adaptador se distribuye en formato `adapter_model.safetensors` con licencia Apache-2.0 y un tamano de repositorio de 0,2 GB.

El modelo aborda un problema muy concreto: los LLM generalistas fallan al producir pipelines de GitLab CI validos, especialmente en lo relativo a dependencias circulares entre jobs, claves de esquema no reconocidas y buenas practicas de DevSecOps. Segun la model card, el modelo base Qwen/Qwen3.5-9B obtiene un 0,00 % de All-Pass@1 en el conjunto de evaluacion `PrismGitLabCI hard_test`, mientras que el adaptador alcanza el 100,00 %, una mejora de 100 puntos porcentuales.

La relevancia actual reside en que se trata de un ajuste fino de dominio muy estrecho, con evaluacion declarada sobre 500 pipelines sinteticos de cuatro dominios empresariales disjuntos, y con un corpus de entrenamiento publicado bajo Apache-2.0. El modelo esta orientado exclusivamente al idioma ingles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (adaptador LoRA PEFT sobre Qwen/Qwen3.5-9B) |
| Parametros totales | No disponible (el adaptador ocupa 0,2 GB; los parametros del modelo base no se detallan) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible en el repositorio del adaptador; existe una variante GGUF `Q4_K_M` publicada aparte |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT LoRA); GGUF en el repositorio derivado |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA (PEFT) montado sobre el modelo base Qwen/Qwen3.5-9B. No se han publicado detalles sobre el rango del adaptador, los modulos objetivo ni la configuracion exacta de entrenamiento. El adaptador se carga mediante `PeftModel.from_pretrained` sobre el modelo base, y para inferencia local independiente existe una version fusionada en GGUF con cuantizacion `Q4_K_M`.

El entrenamiento se realizo sobre el dataset `flintglass/PrismGitLabCI-Hard-Corpus`, un corpus sintetico de pipelines `.gitlab-ci.yml` bajo licencia Apache-2.0, validado contra el esquema JSON oficial Draft-07 de GitLab CI. La model card indica que los dominios de entrenamiento, validacion y test son estrictamente disjuntos. No se especifica el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO. La etiqueta `execution-verified` sugiere que los ejemplos fueron verificados mediante ejecucion o validacion automatica, aunque no se detalla el procedimiento.

## Capacidades

- Generacion de ficheros `.gitlab-ci.yml` conformes al esquema oficial Draft-07 de GitLab CI.
- Construccion de grafos de dependencias `needs:` aciclicos (DAG sin ciclos).
- Aplicacion de controles de seguridad en la cadena de suministro (supply-chain security) en pipelines de CI/CD.
- Cumplimiento de reglas de higiene (hygiene) del pipeline, segun la evaluacion del autor.
- Redaccion de pipelines orientados a DevSecOps, DevOps y SRE.
- Reduccion de la longitud de salida: la model card reporta 468,2 tokens de media frente a 517,7 del modelo base.
- Capacidad de tool calling, agentes o razonamiento multi-paso: no disponible.
- Capacidades multilingues: limitadas al ingles segun el campo `language`.
- Capacidades de vision o audio: no disponibles.

## Casos de uso

- Generacion de pipelines de CI/CD desde cero: el modelo produce un `.gitlab-ci.yml` valido contra el esquema Draft-07, lo que reduce el tiempo de configuracion y evita errores de sintaxis o de claves no reconocidas en pipelines nuevos.
- Migracion de pipelines existentes: se le puede pedir que reescriba un pipeline antiguo o mal formado para que cumpla el esquema oficial y elimine ciclos en `needs:`, algo habitual en repositorios con muchos jobs interdependientes.
- Revision de seguridad en merge requests: el modelo puede analizar un `.gitlab-ci.yml` propuesto y senalar carencias de controles de cadena de suministro (imagenes sin fijar, permisos excesivos, secretos expuestos) antes de fusionar.
- Asistente de desarrollo integrado en IDE o bot de revision: al ser un adaptador pequeno sobre un modelo de 9B, puede desplegarse en infraestructura modesta y responder consultas sobre sintaxis y buenas practicas de GitLab CI en el flujo de trabajo diario.
- Estandarizacion de pipelines en una organizacion: se puede usar para reescribir los pipelines de multiples repositorios segun una plantilla comun, garantizando conformidad con el esquema y reglas de higiene homogeneas.
- Generacion de pipelines para entornos regulados: la verificacion de seguridad en la cadena de suministro encaja en equipos DevSecOps que necesitan controles auditables en cada job.
- Formacion y documentacion interna: el modelo puede generar ejemplos comentados de `.gitlab-ci.yml` para guias tecnicas del equipo, con la ventaja de que la salida es mas probablemente valida que la de un modelo generalista.

## Benchmarks y rendimiento

Los resultados publicados en la model card corresponden al conjunto `PrismGitLabCI hard_test` (n=500 pipelines, cuatro dominios empresariales disjuntos):

| Modelo | All-Pass@1 | Official Schema | Security | Hygiene | Avg Tokens |
|---|---:|---:|---:|---:|---:|
| PrismGitLabCI-9B (9B) | 100,00 % | 100,00 % | 100,00 % | 100,00 % | 468,2 |
| DeepSeek-V3.2 (Frontier) | 88,20 % | 89,40 % | 99,20 % | 99,00 % | 627,9 |
| Qwen3.6-35B-A3B (Frontier) | 79,60 % | 82,20 % | 95,40 % | 100,00 % | 511,5 |
| GPT-OSS-120B (Frontier) | 76,20 % | 83,60 % | 95,20 % | 93,80 % | 1287,9 |
| Qwen3.8-27B (Frontier) | 76,00 % | 83,80 % | 89,60 % | 96,80 % | 471,9 |
| Gemma-4-31B-IT (Frontier) | 53,20 % | 53,20 % | 99,20 % | 99,20 % | 491,3 |
| Qwen/Qwen3.5-9B (Base) | 0,00 % | 0,00 % | 79,20 % | 91,60 % | 517,7 |

No se han publicado resultados de benchmarks generalistas (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. Los datos anteriores proceden exclusivamente de la evaluacion del autor sobre su propio conjunto de test.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita. Al tratarse de un adaptador sobre un modelo base de 9B, la inferencia requiere cargar el modelo base completo; en cuantizacion de 4 bits el modelo base suele ocupar del orden de 5-6 GB de VRAM, aunque este dato no lo proporciona la model card.
- GPU recomendadas: no disponible. Por el tamano del modelo base, cabria esperar ejecucion en GPUs de consumo con 8-16 GB de VRAM en cuantizacion, y en GPUs de datacenter (A100, H100) para mayor throughput, pero no se aportan cifras oficiales.
- Cabe en GPU de consumo: si, previsiblemente en cuantizacion `Q4_K_M` mediante la variante GGUF publicada, aunque no se confirma en la documentacion.
- Opciones de despliegue: PEFT + Transformers para el adaptador; llama.cpp, Ollama y LM Studio para la variante GGUF `Q4_K_M`; vLLM y TGI no se mencionan.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | All-Pass@1 (hard_test) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| PrismGitLabCI-9B | 9B (base) + LoRA | No disponible | 100,00 % | Apache-2.0 | Adaptador PEFT y GGUF |
| DeepSeek-V3.2 | No disponible | No disponible | 88,20 % | No disponible | No disponible |
| Qwen3.6-35B-A3B | 35B (MoE) | No disponible | 79,60 % | No disponible | No disponible |
| Qwen/Qwen3.5-9B (base) | 9B | No disponible | 0,00 % | No disponible | Hugging Face |

La comparativa se limita a los datos de la model card. No hay informacion sobre modelos especializados equivalentes en GitLab CI con los que contrastar.

## Limitaciones y advertencias

- El modelo esta especializado exclusivamente en `.gitlab-ci.yml` de GitLab CI; su utilidad fuera de ese dominio no esta evaluada y previsiblemente sera limitada.
- Solo soporta ingles, segun el campo `language`.
- El entrenamiento se realizo sobre datos sinteticos; la model card recomienda validar con GitLab CI Lint antes de fusionar, lo que indica que la salida no debe considerarse garantizada sin verificacion.
- No se han publicado detalles sobre sesgos, riesgo de alucinacion ni comportamiento fuera de distribucion.
- La evaluacion procede del propio autor sobre su conjunto de test; no hay validacion independiente.
- La licencia Apache-2.0 permite uso comercial, pero el modelo base Qwen/Qwen3.5-9B tiene su propia licencia que debe verificarse por separado.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia de uso en produccion.
- No se especifica la longitud de contexto soportada, dato critico para pipelines muy grandes.
- La variante GGUF esta en un repositorio separado; el adaptador PEFT por si solo no es suficiente para inferencia sin el modelo base.

## Enlaces

- Repositorio del adaptador: https://huggingface.co/flintglass/PrismGitLabCI-9B
- Variante GGUF: https://huggingface.co/flintglass/PrismGitLabCI-9B-GGUF
- Dataset de entrenamiento: https://huggingface.co/datasets/flintglass/PrismGitLabCI-Hard-Corpus
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
