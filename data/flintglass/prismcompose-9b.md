# flintglass/PrismCompose-9B

## Resumen

PrismCompose-9B es un adaptador LoRA PEFT desarrollado por flintglass, construido sobre el modelo base Qwen/Qwen3.5-9B, especializado en la generacion de ficheros Docker Compose v2 conformes a la especificacion oficial (Compose Specification, Draft 2020-12 JSON Schema) y en la aplicacion de buenas practicas de seguridad en contenedores. El modelo resuelve un problema muy concreto: la generacion automatica de stacks multi-servicio validos y seguros, un caso de uso frecuente en equipos de DevOps y SRE donde los modelos generalistas fallan en la validacion estricta del esquema o en los requisitos de seguridad.

El adaptador se ha entrenado sobre el dataset sintetico flintglass/PrismCompose-Hard-Corpus (100% Apache-2.0), con dominios de entrenamiento, validacion y test estrictamente disjuntos. La relevancia principal es que un modelo de 9B parametros iguala o supera a modelos frontier de mayor tamano en la tarea especifica: alcanza un 100% de All-Pass@1 en el conjunto hard_test (n=500 stacks, 4 dominios empresariales disjuntos), frente al 85,40% del modelo base, con una reduccion del 7,7% en tokens de salida promedio.

El repositorio contiene unicamente el adaptador LoRA (0,2 GB), no los pesos completos. Para inferencia local independiente en Ollama, llama.cpp o LM Studio, el autor publica una version GGUF Q4_K_M en flintglass/PrismCompose-9B-GGUF.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA PEFT sobre transformer Qwen/Qwen3.5-9B (arquitectura del base: no disponible) |
| Parametros totales | 9B (modelo base); tamano del adaptador LoRA: no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF Q4_K_M disponible en repositorio separado (flintglass/PrismCompose-9B-GGUF); cuantizaciones adicionales: no disponible |
| Idiomas soportados | en |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (adapter_model.safetensors, libreria peft); GGUF en repo separado |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA (Low-Rank Adaptation) entrenado mediante PEFT sobre el modelo base Qwen/Qwen3.5-9B. No se dispone de informacion publicada sobre la arquitectura interna del base (tipo de atencion, numero de capas, dimensiones) ni sobre la configuracion del adaptador (rango, alpha, modulos objetivo). El adaptador se carga con la libreria peft y se fusiona sobre el modelo base para inferencia.

El entrenamiento se realizo sobre flintglass/PrismCompose-Hard-Corpus, un dataset sintetico de stacks Docker Compose v2 multi-servicio validados contra el esquema JSON oficial de la Compose Specification (Draft 2020-12) y con requisitos de seguridad de contenedores y resiliencia operativa. El autor declara que los dominios de train, validacion y test son estrictamente disjuntos, con 500 stacks de test repartidos en 4 dominios empresariales. No se especifica el numero de tokens de entrenamiento, la composicion exacta del dataset ni si se emplearon tecnicas de RLHF o DPO. La etiqueta "execution-verified" sugiere validacion de las salidas mediante ejecucion, aunque no se detalla el procedimiento.

## Capacidades

- Generacion de ficheros Docker Compose v2 conformes a la Compose Specification (Draft 2020-12 JSON Schema).
- Generacion de stacks multi-servicio con requisitos de seguridad de contenedores (endurecimiento, configuracion segura).
- Generacion de configuraciones con requisitos de resiliencia operativa (SRE).
- Especializacion en tareas de DevOps, contenedores y orquestacion ligera.
- Soporte de carga como adaptador PEFT sobre Qwen/Qwen3.5-9B y fusion con el base para inferencia local.
- Capacidades heredadas del modelo base (razonamiento general, codigo, tool calling, multilingue): no documentadas en la model card del adaptador; no disponibles para este adaptador en concreto.

## Casos de uso

- Generacion automatica de docker-compose.yml en pipelines de CI/CD: el modelo produce stacks multi-servicio validos contra el esquema oficial, lo que permite automatizar la creacion de entornos efimeros de test y staging sin revision manual del esquema.
- Auditoria y correccion de ficheros Compose existentes: dado un stack, el modelo puede reescribirlo para cumplir el esquema oficial y las buenas practicas de seguridad de contenedores, util en revisiones de codigo de infraestructura.
- Plantillas de despliegue para equipos de plataforma: generacion de configuraciones base para servicios internos (bases de datos, colas, proxies) con requisitos de resiliencia operativa, acelerando el onboarding de nuevos servicios.
- Asistencia a desarrolladores en entornos locales: integrado en un IDE o CLI, ayuda a escribir stacks Compose correctos sin necesidad de consultar la especificacion, reduciendo errores de validacion.
- Generacion de configuraciones para entornos de pruebas de seguridad: el modelo aplica requisitos de seguridad de contenedores (por ejemplo, restricciones de privilegios y configuracion de red) en stacks sinteticos para validar politicas antes de produccion.
- Prototipado rapido de arquitecturas de microservicios: con 9B parametros y cuantizacion Q4_K_M cabe en hardware consumer, lo que permite generar y validar stacks en estaciones de trabajo sin GPU de datacenter.
- Formacion y evaluacion interna: como referencia para comparar la calidad de generacion de Compose entre modelos o para construir datasets de evaluacion propios con dominios disjuntos.

## Benchmarks y rendimiento

Resultados publicados por el autor en PrismCompose hard_test (n=500 stacks, 4 dominios empresariales disjuntos):

| Modelo | All-Pass@1 | Official Schema | Security | Ops Resilience | Avg Tokens |
|---|---:|---:|---:|---:|---:|
| PrismCompose-9B (9B) | 100.00% | 100.00% | 100.00% | 100.00% | 948.0 |
| DeepSeek-V3.2 (Frontier) | 100.00% | 100.00% | 100.00% | 100.00% | 874.9 |
| Gemma-4-31B-IT (Frontier) | 99.60% | 99.60% | 99.60% | 99.60% | 914.9 |
| Qwen3.8-27B (Frontier) | 98.20% | 98.20% | 100.00% | 99.80% | 971.4 |
| Qwen3.6-35B-A3B (Frontier) | 97.80% | 99.00% | 99.00% | 99.80% | 952.6 |
| Qwen/Qwen3.5-9B (Base) | 85.40% | 99.60% | 99.80% | 100.00% | 1027.3 |
| GPT-OSS-120B (Frontier) | 77.40% | 85.60% | 92.40% | 82.00% | 1676.6 |

No se han publicado resultados de benchmarks generales (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. Los datos anteriores provienen exclusivamente del conjunto de evaluacion del autor y deben interpretarse como rendimiento en la tarea especifica de generacion de Docker Compose.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la model card. Como referencia orientativa para un modelo base de 9B: aproximadamente 18-20 GB en FP16/BF16, 10-12 GB en cuantizacion de 8 bits y 6-8 GB en Q4_K_M (estimacion general, no publicada por el autor).
- GPU recomendadas: no especificadas. Para el adaptador en precision completa se requiere una GPU con al menos 20 GB de VRAM (A100 40GB, H100, RTX 4090 24GB). Con la version GGUF Q4_K_M es plausible su ejecucion en GPUs consumer de 8 GB o superiores (estimacion, no confirmada).
- Cabe en GPU consumer: si, previsiblemente con la version GGUF Q4_K_M; el adaptador PEFT sin cuantizar requiere el modelo base completo en memoria.
- Opciones de despliegue: carga del adaptador con peft y transformers; inferencia local con Ollama, llama.cpp y LM Studio mediante la version GGUF Q4_K_M de flintglass/PrismCompose-9B-GGUF. No se mencionan vLLM ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | All-Pass@1 (hard_test) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| PrismCompose-9B | 9B (base) + LoRA | no disponible | 100.00% | apache-2.0 | Hugging Face (adaptador y GGUF) |
| Qwen/Qwen3.5-9B (base) | 9B | no disponible | 85.40% | no disponible | Hugging Face |
| Gemma-4-31B-IT | 31B | no disponible | 99.60% | no disponible | no disponible |
| Qwen3.8-27B | 27B | no disponible | 98.20% | no disponible | no disponible |
| DeepSeek-V3.2 | no disponible | no disponible | 100.00% | no disponible | no disponible |

La comparativa se limita a los datos de la tabla de benchmarks del autor; no se dispone de informacion sobre contexto, licencia ni disponibilidad de los modelos frontier citados.

## Limitaciones y advertencias

- Entrenado exclusivamente con datos sinteticos: el autor declara que el corpus es sintetico y validado contra el esquema oficial, pero no con stacks reales de produccion; el rendimiento en configuraciones reales complejas puede diferir.
- Validacion obligatoria en staging: la propia model card recomienda validar con `docker compose config` antes de desplegar en produccion.
- Sesgos conocidos: no disponibles.
- Riesgo de alucinacion: no evaluado en la informacion disponible; como todo modelo generativo, puede producir configuraciones sintacticamente validas pero operativamente incorrectas.
- Limitacion de idioma: solo ingles (en); el soporte de otros idiomas no esta garantizado.
- Longitud de contexto: no disponible; no se puede asumir la del modelo base sin confirmacion.
- Restricciones de licencia: Apache-2.0, permisiva para uso comercial; el modelo base Qwen/Qwen3.5-9B tiene su propia licencia que debe verificarse por separado.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: ecosistema de uso y soporte limitado.
- El repositorio contiene solo el adaptador LoRA (0,2 GB); requiere descargar el modelo base Qwen/Qwen3.5-9B para funcionar, o bien usar el GGUF separado.
- No se documentan capacidades de tool calling, agentes o modo thinking del adaptador; no deben asumirse heredadas sin verificacion.

## Enlaces

- Adaptador LoRA en Hugging Face: https://huggingface.co/flintglass/PrismCompose-9B
- Version GGUF Q4_K_M: https://huggingface.co/flintglass/PrismCompose-9B-GGUF
- Dataset de entrenamiento: https://huggingface.co/datasets/flintglass/PrismCompose-Hard-Corpus
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
