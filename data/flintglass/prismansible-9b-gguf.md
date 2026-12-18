# flintglass/PrismAnsible-9B-GGUF

## Resumen

PrismAnsible-9B-GGUF es la version cuantizada en formato GGUF (Q4_K_M) de PrismAnsible-9B, un modelo de lenguaje de 8.953.803.264 parametros (~9B) desarrollado por el usuario flintglass y especializado en generacion de playbooks de Ansible para tareas de DevOps, SRE, Linux y seguridad. El modelo esta disenado para resolver un problema muy concreto: producir configuracion de infraestructura verificable y ejecutable, con enfasis en cumplimiento de `ansible-core`, idempotencia y buenas practicas de endurecimiento (hardening) de seguridad.

Su relevancia radica en que el autor reporta resultados de evaluacion muy superiores a modelos frontera mucho mas grandes en su suite propia `PrismAnsible hard_test` (n=500), donde el modelo base alcanza un 100% de All-Pass@1 frente a valores entre 0,20% y 77,60% de modelos como Gemma-4-31B-IT, Qwen3.8-27B o DeepSeek-V3.2. La cuantizacion Q4_K_M permite ejecucion local en Ollama, llama.cpp y LM Studio con un repo de 5,7 GB.

El modelo esta entrenado sobre el dataset `flintglass/PrismAnsible-Hard-Corpus`, soporta unicamente ingles y se distribuye bajo licencia Apache-2.0. No se dispone de informacion publica sobre la arquitectura interna del modelo base mas alla de su tamano de parametros.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible |
| Parametros totales | 8.953.803.264 (~9B) |
| Parametros activos | no aplica (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M (GGUF) |
| Idiomas soportados | en (ingles) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

No se ha publicado informacion sobre la arquitectura interna del modelo base `flintglass/PrismAnsible-9B` (tipo de transformer, atencion, capas, cabeceras, etc.). Los metadatos del Hub indican un total de 8.953.803.264 parametros de pesos completos, lo que situa al modelo en la categoria de ~9B.

El entrenamiento se realizo sobre el dataset `flintglass/PrismAnsible-Hard-Corpus`, orientado a tareas de Ansible, DevOps, SRE, Linux y seguridad. El autor etiqueta el resultado como "execution-verified", lo que sugiere que el corpus y la evaluacion se basan en la ejecucion real de los playbooks generados. No se especifican el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. La cuantizacion Q4_K_M se genero a partir del modelo fusionado en BF16 (BF16 merged before Q4_K_M), segun indica la model card.

## Capacidades

- Generacion de playbooks de Ansible con uso estricto de FQCNs de `ansible.builtin`.
- Cumplimiento de `ansible-core` (sintaxis y modulos validos).
- Endurecimiento de seguridad (CIS-hardened) en configuraciones de sistemas Linux.
- Idempotencia en la generacion de tareas de configuracion.
- Generacion de configuraciones para servicios como SSH y fail2ban.
- Inferencia conversacional (etiqueta `conversational` en el Hub).
- Compatibilidad con endpoints (etiqueta `endpoints_compatible`).
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Capacidades de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: limitadas a ingles.
- Capacidades de vision, audio o thinking mode: no disponibles.

## Casos de uso

- Generacion de playbooks CIS-hardened: el modelo puede producir playbooks de Ansible que endurecen configuraciones de SSH, fail2ban y otros servicios, usando FQCNs estrictos de `ansible.builtin`, lo que reduce errores de sintaxis y dependencias deprecadas en entornos de produccion.
- Automatizacion de aprovisionamiento de servidores Linux: integrado en pipelines de infraestructura como codigo (IaC) para generar tareas idempotentes de instalacion, configuracion y gestion de usuarios y permisos.
- Revision y correccion de playbooks existentes: dado su enfasis en cumplimiento de `ansible-core` y seguridad, puede emplearse como asistente para detectar modulos no conformes, tareas no idempotentes o configuraciones inseguras.
- Asistencia a equipos SRE en tareas repetitivas: generacion rapida de roles y tareas para escenarios comunes (gestion de paquetes, servicios systemd, reglas de firewall) con validacion de ejecucion.
- Despliegue local en estaciones de trabajo de ingenieros: al ser un GGUF Q4_K_M de 5,7 GB, puede ejecutarse en Ollama o llama.cpp sin depender de APIs externas, lo que es util en entornos con requisitos de confidencialidad.
- Integracion en flujos de CI/CD: el modelo puede generar o validar playbooks antes de su aplicacion, usando `ansible-lint` o `ansible-playbook --check` como verificacion posterior en el pipeline.
- Formacion y documentacion interna: generacion de ejemplos de playbooks comentados y conformes a buenas practicas para guias de operaciones.

## Benchmarks y rendimiento

El autor publica resultados en su suite propia `PrismAnsible hard_test` (n=500, BF16 merged antes de Q4_K_M):

| Modelo | All-Pass@1 | ansible-core | Security | Idempotency | Avg Tokens |
|---|---:|---:|---:|---:|---:|
| PrismAnsible-9B (9B) | 100,00% | 100,00% | 100,00% | 100,00% | 517,0 |
| Gemma-4-31B-IT (Frontier) | 77,60% | 100,00% | 77,60% | 100,00% | 638,3 |
| Qwen3.8-27B (Frontier) | 76,80% | 94,60% | 76,80% | 94,60% | 575,6 |
| GPT-OSS-120B (Frontier) | 44,00% | 97,60% | 44,40% | 99,60% | 1236,4 |
| DeepSeek-V3.2 (Frontier) | 18,40% | 99,80% | 19,80% | 100,00% | 610,3 |
| Qwen3.6-35B-A3B (Frontier) | 6,60% | 99,60% | 6,80% | 100,00% | 551,0 |
| Qwen/Qwen3.5-9B (Base) | 0,20% | 100,00% | 0,80% | 100,00% | 585,2 |

La model card tambien indica una mejora de All-Pass@1 de 0,20% a 100,00% (+99,80 puntos) respecto al modelo base Qwen/Qwen3.5-9B. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el archivo Q4_K_M ocupa parte de un repo de 5,7 GB; se estima un consumo en torno a 5-6 GB de VRAM/VRAM+RAM para el modelo cargado, aunque no se proporciona una cifra oficial.
- GPU recomendadas: no disponible en la informacion proporcionada. Por tamano, deberia caber en GPUs consumer con 8 GB o mas de VRAM (por ejemplo, RTX 3060 12 GB, RTX 4070, RTX 4090) y en GPUs de datacenter (A100, H100) sin problemas.
- Cabe en GPU consumer: si, en principio en cualquier GPU con al menos 8 GB de VRAM usando Q4_K_M.
- Opciones de despliegue: Ollama (`ollama run hf.co/flintglass/PrismAnsible-9B-GGUF:Q4_K_M`), llama.cpp (`llama-cli`), LM Studio. El Hub indica `endpoints_compatible`.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | All-Pass@1 (hard_test) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| PrismAnsible-9B-GGUF | ~9B | no disponible | 100,00% | Apache-2.0 | GGUF en Hugging Face |
| Qwen/Qwen3.5-9B | ~9B | no disponible | 0,20% | no disponible en la informacion | Hugging Face |
| Gemma-4-31B-IT | ~31B | no disponible | 77,60% | no disponible en la informacion | no disponible |
| Qwen3.8-27B | ~27B | no disponible | 76,80% | no disponible en la informacion | no disponible |

La comparativa se limita a los datos de la suite propia del autor; no hay informacion sobre contexto, licencias de los modelos comparados ni benchmarks estandar que permitan una comparacion independiente.

## Limitaciones y advertencias

- Sesgos conocidos: no se han documentado sesgos especificos, pero al estar entrenado sobre un corpus tecnico en ingles y orientado a Ansible, su comportamiento fuera de ese dominio puede ser limitado.
- Riesgo de alucinacion: como todo modelo generativo, puede producir modulos, parametros o directivas inexistentes; el autor enfatiza la verificacion por ejecucion, por lo que se recomienda validar los playbooks con `ansible-playbook --syntax-check` y `ansible-lint` antes de aplicarlos.
- Limitaciones de contexto o idioma: solo ingles; la longitud de contexto no esta publicada.
- Restricciones de licencia: Apache-2.0 permite uso comercial, modificacion y redistribucion con atribucion y aviso de cambios.
- Caveats para produccion: el modelo es una cuantizacion Q4_K_M, lo que introduce perdida de precision respecto al BF16; los resultados de benchmark son de la suite propia del autor y no han sido replicados de forma independiente. El repo tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica ausencia de validacion comunitaria.
- El modelo esta especializado en Ansible y DevOps; no debe emplearse como modelo generalista para otras tareas sin evaluacion previa.

## Enlaces

- Hugging Face (GGUF): https://huggingface.co/flintglass/PrismAnsible-9B-GGUF
- Modelo base: https://huggingface.co/flintglass/PrismAnsible-9B
- Dataset de entrenamiento: https://huggingface.co/datasets/flintglass/PrismAnsible-Hard-Corpus
