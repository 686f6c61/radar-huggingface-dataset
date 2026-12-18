# flintglass/Gemma-4-E4B-PrismAnsible

## Resumen

Gemma-4-E4B-PrismAnsible es un adaptador LoRA de tipo PEFT entrenado sobre el modelo base `google/gemma-4-e4b-it` por el usuario flintglass. Su proposito es especializar al modelo en la generacion de playbooks de Ansible validos para produccion, con enfasis en compilacion con `ansible-core`, uso correcto de FQCN (fully qualified collection names), idempotencia y cumplimiento de buenas practicas de seguridad DevSecOps.

El adaptador se ha entrenado sobre el corpus sintetico `flintglass/PrismAnsible-Hard-Corpus`, compuesto por playbooks de Ansible generados y verificados mediante el compilador oficial de Red Hat, con dominios de entrenamiento, validacion y test estrictamente disjuntos. El autor reporta una mejora de All-Pass@1 del 14,80% al 100,00% en un conjunto de test de 500 playbooks, superando a modelos frontera mucho mas grandes en esa tarea concreta.

Es relevante porque demuestra que un adaptador LoRA de bajo coste sobre un modelo de ~8B puede superar a modelos de 27B-120B en una tarea vertical muy tecnica cuando se dispone de un corpus verificado por ejecucion. El repositorio pesa 0,3 GB y se distribuye bajo licencia Apache-2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (adaptador LoRA PEFT sobre `google/gemma-4-e4b-it`) |
| Parametros totales | ~8B (etiqueta E4B del modelo base) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible en este repo; el autor publica una version GGUF `Q4_K_M` en `flintglass/Gemma-4-E4B-PrismAnsible-GGUF` |
| Idiomas soportados | en |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT LoRA: `adapter_model.safetensors`) |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA (PEFT) aplicado sobre `google/gemma-4-e4b-it`. No se especifica en la informacion disponible el rango, los modulos objetivo ni los hiperparametros del LoRA. El adaptador se carga con `PeftModel.from_pretrained` sobre el modelo base en `transformers`.

El entrenamiento se realizo sobre el dataset `flintglass/PrismAnsible-Hard-Corpus`, de licencia Apache-2.0 y de naturaleza sintetica. Los playbooks fueron compilados con el `ansible-core` oficial de Red Hat y los conjuntos de train, validacion y test provienen de dominios empresariales disjuntos. El autor etiqueta el entrenamiento como "execution-verified", es decir, verificado por ejecucion del compilador. No se indica el numero de tokens de entrenamiento, la composicion exacta del dataset ni si se emplearon tecnicas de RLHF o DPO.

## Capacidades

- Generacion de playbooks de Ansible validos sintacticamente para `ansible-core`.
- Uso correcto de FQCN (fully qualified collection names) en modulos y colecciones.
- Generacion de tareas idempotentes, aptas para ejecuciones repetidas.
- Aplicacion de controles de seguridad DevSecOps en los playbooks generados.
- Especializacion en dominios DevOps, SRE, Linux, automatizacion y seguridad.
- Capacidad de generacion de texto heredada del modelo base Gemma-4-E4B-IT.
- No se documenta soporte de tool calling, agentes, vision, audio ni modo de razonamiento extendido en la informacion disponible.
- Capacidad multilingue limitada al ingles segun la metadata del repositorio.

## Casos de uso

- Generacion de playbooks en pipelines de automatizacion de infraestructura: el modelo produce playbooks que compilan contra `ansible-core` con el 100% de exito reportado en el test del autor, lo que permite integrarlos en revisiones automatizadas antes de llegar a produccion.
- Auditoria y remediacion de seguridad en configuracion: el adaptador incorpora controles DevSecOps verificados, por lo que puede emplearse para reescribir tareas existentes de forma que cumplan politicas de hardening.
- Migracion de playbooks legacy a FQCN: el modelo aplica nombres cualificados de coleccion de forma consistente, lo que facilita modernizar playbooks antiguos que usan nombres cortos de modulo.
- Generacion de tareas idempotentes en gestion de configuracion: el 100% de idempotencia reportado en el test lo hace adecuado para entornos donde la reejecucion de playbooks debe ser segura.
- Asistencia a equipos SRE en la redaccion de roles y tareas repetitivas: el modelo puede usarse como copiloto local en un IDE o en un flujo de revision de pull requests.
- Despliegue local en entornos air-gapped: al publicarse un GGUF `Q4_K_M`, el modelo puede ejecutarse con Ollama o llama.cpp en estaciones de trabajo sin acceso a internet, algo relevante en entornos de infraestructura critica.
- Generacion de playbooks para dominios empresariales concretos: el autor indica que el test cubre cuatro dominios empresariales disjuntos, lo que sugiere capacidad de generalizacion entre dominios dentro del ambito Ansible.

## Benchmarks y rendimiento

Resultados reportados por el autor en `PrismAnsible hard_test` (n=500 playbooks, 4 dominios empresariales disjuntos):

| Modelo | All-Pass@1 | `ansible-core` | Seguridad | Idempotencia | Tokens medios |
|---|---:|---:|---:|---:|---:|
| Gemma-4-E4B-PrismAnsible (8B, E4B) | 100,00% | 100,00% | 100,00% | 100,00% | 567,4 |
| Gemma-4-31B-IT (frontera) | 77,60% | 100,00% | 77,60% | 100,00% | 638,3 |
| Qwen3.8-27B (frontera) | 76,80% | 94,60% | 76,80% | 94,60% | 575,6 |
| GPT-OSS-120B (frontera) | 44,00% | 97,60% | 44,40% | 99,60% | 1236,4 |
| DeepSeek-V3.2 (frontera) | 18,40% | 99,80% | 19,80% | 100,00% | 610,3 |
| google/gemma-4-e4b-it (base) | 14,80% | 25,60% | 20,20% | 27,60% | 612,6 |
| Qwen3.6-35B-A3B (frontera) | 6,60% | 99,60% | 6,80% | 100,00% | 551,0 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. Los datos anteriores proceden exclusivamente del test propio del autor y no han sido verificados de forma independiente.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita. Como referencia, un modelo de ~8B en cuantizacion Q4_K_M suele requerir del orden de 5-6 GB de VRAM, aunque esta cifra no esta confirmada en la informacion proporcionada.
- GPU recomendadas: no disponible. El adaptador LoRA puede cargarse sobre el modelo base en cualquier GPU con memoria suficiente para el modelo base en la precision elegida.
- Cabe en GPU de consumo: previsiblemente si en GPUs de consumo con 8 GB o mas de VRAM usando la version GGUF `Q4_K_M`, aunque el autor no publica requisitos minimos explicitos.
- Opciones de despliegue: `transformers` + `peft` para el adaptador; Ollama, llama.cpp y LM Studio para la version GGUF publicada en `flintglass/Gemma-4-E4B-PrismAnsible-GGUF`.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | All-Pass@1 (test autor) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Gemma-4-E4B-PrismAnsible | ~8B (E4B) | no disponible | 100,00% | Apache-2.0 | Hugging Face (adaptador PEFT y GGUF) |
| Gemma-4-31B-IT | 31B | no disponible | 77,60% | no disponible | no disponible |
| Qwen3.8-27B | 27B | no disponible | 76,80% | no disponible | no disponible |
| google/gemma-4-e4b-it (base) | ~8B (E4B) | no disponible | 14,80% | no disponible | Hugging Face |

La comparativa se limita a los datos del test propio del autor. No hay datos independientes que permitan comparar en tareas generales.

## Limitaciones y advertencias

- El corpus de entrenamiento es sintetico, por lo que el rendimiento en playbooks reales de produccion con patrones no representados puede diferir del reportado.
- Los benchmarks son autoinformados por el autor y no han sido verificados de forma independiente.
- El modelo esta especializado exclusivamente en Ansible; su utilidad fuera de esa tarea depende del modelo base y no ha sido evaluada.
- Idioma limitado al ingles segun la metadata del repositorio.
- El autor recomienda ejecutar siempre `ansible-playbook --syntax-check --check --diff` en staging antes de aplicar los playbooks en produccion.
- Riesgo de alucinacion en nombres de modulos, parametros o colecciones no presentes en el corpus de entrenamiento.
- La licencia Apache-2.0 permite uso comercial, pero el modelo base `google/gemma-4-e4b-it` tiene su propia licencia que debe verificarse por separado antes de uso comercial.
- No se documentan sesgos conocidos ni evaluaciones de seguridad fuera del ambito Ansible.

## Enlaces

- Repositorio del adaptador: https://huggingface.co/flintglass/Gemma-4-E4B-PrismAnsible
- Version GGUF: https://huggingface.co/flintglass/Gemma-4-E4B-PrismAnsible-GGUF
- Dataset de entrenamiento: https://huggingface.co/datasets/flintglass/PrismAnsible-Hard-Corpus
- Modelo base: https://huggingface.co/google/gemma-4-e4b-it
