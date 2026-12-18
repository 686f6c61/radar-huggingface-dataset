# flintglass/PrismAnsible-4B

## Resumen

PrismAnsible-4B es un adaptador LoRA de PEFT entrenado por el usuario flintglass sobre el modelo base Qwen/Qwen3.5-4B. Su propósito es especializar un modelo de 4.000 millones de parámetros en la generación y compilación de playbooks de Ansible compatibles con `ansible-core` de Red Hat, con énfasis en FQCN (nombres de colección totalmente cualificados), idempotencia y verificación de seguridad DevSecOps. El adaptador se publica bajo licencia Apache-2.0 y el repositorio ocupa 0,2 GB, lo que corresponde únicamente a los pesos del adaptador (`adapter_model.safetensors`), no al modelo base.

El problema que aborda es la baja fiabilidad de los modelos generalistas al producir Ansible ejecutable y seguro: según la model card, el modelo base Qwen3.5-4B obtiene un 5,80 % de All-Pass@1 en el conjunto de prueba `PrismAnsible hard_test` (n=500 playbooks, cuatro dominios empresariales disjuntos), mientras que el adaptador alcanza el 100,00 %. La especialización se realizó sobre el corpus sintético `flintglass/PrismAnsible-Hard-Corpus`, también Apache-2.0, con compilación mediante `ansible-core` oficial y dominios de entrenamiento, validación y prueba estrictamente disjuntos.

Es relevante ahora porque demuestra que un adaptador LoRA compacto sobre un modelo de 4B puede superar en una tarea vertical muy concreta a modelos frontera de 27B a 120B, con un coste de despliegue muy inferior y sin necesidad de reentrenar el modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre transformer Qwen/Qwen3.5-4B |
| Parametros totales | No disponible (el adaptador ocupa 0,2 GB; el modelo base es de 4B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible en el repositorio del adaptador; existe una version GGUF Q4_K_M en `flintglass/PrismAnsible-4B-GGUF` |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT LoRA); GGUF en el repositorio derivado |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA de PEFT acoplado a Qwen/Qwen3.5-4B, un transformer causal de 4.000 millones de parámetros. El adaptador se distribuye como `adapter_model.safetensors` y se carga con `PeftModel.from_pretrained` sobre el modelo base; para inferencia local independiente existe una versión fusionada en GGUF con cuantización Q4_K_M publicada en `flintglass/PrismAnsible-4B-GGUF`.

El entrenamiento se realizó sobre `flintglass/PrismAnsible-Hard-Corpus`, un corpus sintético de playbooks de Ansible de producción bajo licencia Apache-2.0, compilados con `ansible-core` oficial de Red Hat. La model card indica que los dominios de entrenamiento, validación y prueba son estrictamente disjuntos, y que el conjunto de evaluación `PrismAnsible hard_test` contiene 500 playbooks repartidos en cuatro dominios empresariales. No se especifican en la información disponible el número de tokens de entrenamiento, la composición detallada del dataset, ni si se aplicaron técnicas de RLHF o DPO. La etiqueta `execution-verified` sugiere que la verificación de ejecución (compilación con `ansible-core`) formó parte del proceso de curación o filtrado del corpus.

## Capacidades

- Generación de playbooks de Ansible compatibles con `ansible-core` oficial de Red Hat.
- Uso correcto de FQCN (nombres de colección totalmente cualificados) en módulos y plugins.
- Producción de tareas idempotentes, verificadas al 100 % en el conjunto de prueba según la model card.
- Cumplimiento de requisitos de seguridad DevSecOps, también al 100 % en el conjunto de prueba.
- Especialización en dominios de infraestructura, SRE, Linux y automatización.
- Reducción de la longitud media de salida: 510,8 tokens frente a 610,7 del modelo base (16,4 % menos).
- Capacidades generales heredadas del modelo base Qwen3.5-4B (generación de texto, razonamiento, código), no evaluadas específicamente en la model card.
- Soporte de tool calling, agentes y modo de razonamiento: no disponible en la información proporcionada.

## Casos de uso

- Generación de playbooks en pipelines de automatización: el adaptador produce playbooks que compilan con `ansible-core` en el 100 % de los casos evaluados, por lo que puede integrarse en un flujo que genere, valide con `ansible-playbook --syntax-check` y revise antes de fusionar.
- Auditoría y remediación de seguridad en infraestructura: al estar entrenado con verificación de seguridad DevSecOps, es adecuado para reescribir tareas inseguras (permisos, manejo de secretos, usuarios) en playbooks existentes.
- Migración a FQCN: puede convertir playbooks heredados con nombres cortos de módulo a nombres totalmente cualificados, una tarea mecánica y propensa a errores en bases de código grandes.
- Refactorización para idempotencia: útil para detectar y corregir tareas no idempotentes (por ejemplo, comandos `shell` sin `creates`/`changed_when`) en repositorios de automatización.
- Asistente de SRE en entornos Linux: generación de tareas de configuración de sistema, gestión de paquetes, servicios y usuarios con salida verificable antes de aplicarla en staging.
- Generación de playbooks en un entorno aislado: al ser un adaptador de 0,2 GB sobre un modelo de 4B, puede desplegarse en una GPU de consumo o en CPU con la versión GGUF Q4_K_M, lo que permite usarlo en entornos sin acceso a APIs externas.
- Formación y evaluación de pipelines de Ansible: el corpus y el adaptador sirven como referencia para construir evaluaciones propias de compilación, idempotencia y seguridad.

## Benchmarks y rendimiento

Resultados publicados en la model card sobre `PrismAnsible hard_test` (n=500 playbooks, 4 dominios empresariales disjuntos):

| Modelo | All-Pass@1 | `ansible-core` | Seguridad | Idempotencia | Tokens medios |
|---|---:|---:|---:|---:|---:|
| PrismAnsible-4B (4B) | 100,00 % | 100,00 % | 100,00 % | 100,00 % | 510,8 |
| Gemma-4-31B-IT (frontera) | 77,60 % | 100,00 % | 77,60 % | 100,00 % | 638,3 |
| Qwen3.8-27B (frontera) | 76,80 % | 94,60 % | 76,80 % | 94,60 % | 575,6 |
| GPT-OSS-120B (frontera) | 44,00 % | 97,60 % | 44,40 % | 99,60 % | 1236,4 |
| DeepSeek-V3.2 (frontera) | 18,40 % | 99,80 % | 19,80 % | 100,00 % | 610,3 |
| Qwen3.6-35B-A3B (frontera) | 6,60 % | 99,60 % | 6,80 % | 100,00 % | 551,0 |
| Qwen/Qwen3.5-4B (base) | 5,80 % | 85,40 % | 5,80 % | 85,40 % | 610,7 |

La model card destaca una mejora de All-Pass@1 de 5,80 % a 100,00 % (+94,20 puntos) respecto al modelo base. No se han publicado resultados de benchmarks generalistas (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para el adaptador: además del modelo base Qwen3.5-4B, el adaptador añade 0,2 GB de pesos. En FP16 el modelo base requiere aproximadamente 8 GB de VRAM; en cuantización de 4 bits, alrededor de 2,5 a 3 GB.
- GPU recomendadas: A100, H100 o L40S para despliegues de producción; RTX 4090 o RTX 3090 para inferencia en FP16; GPUs de consumo con 8 GB o más para cuantización de 4 bits.
- Cabe en GPU de consumo: sí, en tarjetas con 8 GB o más en cuantización de 4 bits, y en GPUs de 12 a 16 GB en FP16.
- Opciones de despliegue: `transformers` + `peft` para cargar el adaptador; llama.cpp, Ollama y LM Studio mediante la versión GGUF Q4_K_M de `flintglass/PrismAnsible-4B-GGUF`; vLLM y TGI no están documentados en la información disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | All-Pass@1 (hard_test) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| PrismAnsible-4B | 4B (base) + adaptador LoRA | No disponible | 100,00 % | Apache-2.0 | Hugging Face (adaptador y GGUF) |
| Gemma-4-31B-IT | 31B | No disponible | 77,60 % | No disponible | No disponible |
| Qwen3.8-27B | 27B | No disponible | 76,80 % | No disponible | No disponible |
| Qwen/Qwen3.5-4B (base) | 4B | No disponible | 5,80 % | Apache-2.0 | Hugging Face |

La comparativa se limita a los datos de la model card; no se dispone de información sobre contexto, licencia ni disponibilidad de los modelos frontera citados.

## Limitaciones y advertencias

- El entrenamiento se realizó sobre datos sintéticos; la model card recomienda ejecutar siempre `ansible-playbook --syntax-check --check --diff` en staging antes de aplicar cambios en producción.
- El adaptador está especializado en Ansible y dominios de infraestructura; su rendimiento en tareas generales de texto o código no está evaluado en la información disponible.
- Solo se declara soporte de inglés (`en`); no hay datos sobre otros idiomas.
- Los resultados del 100 % proceden de un conjunto de prueba de 500 playbooks en cuatro dominios; no hay evidencia publicada de generalización a dominios fuera de esa distribución.
- El repositorio contiene únicamente el adaptador LoRA: es obligatorio cargar el modelo base Qwen/Qwen3.5-4B, con su propia licencia y requisitos.
- No se dispone de información sobre sesgos, tasa de alucinación, longitud de contexto ni latencia.
- La licencia Apache-2.0 permite uso comercial, pero el modelo base debe cumplir su propia licencia.

## Enlaces

- Repositorio del adaptador: https://huggingface.co/flintglass/PrismAnsible-4B
- Repositorio GGUF: https://huggingface.co/flintglass/PrismAnsible-4B-GGUF
- Dataset de entrenamiento: https://huggingface.co/datasets/flintglass/PrismAnsible-Hard-Corpus
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
