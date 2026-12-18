# flintglass/Gemma-4-26B-A4B-PrismAnsible

## Resumen
Gemma-4-26B-A4B-PrismAnsible es un adaptador LoRA PEFT sobre el modelo base google/gemma-4-26b-a4b-it, desarrollado por el usuario flintglass. Resuelve un problema muy concreto: la generacion fiable de playbooks de Ansible que compilen con ansible-core oficial, sean idempotentes y cumplan requisitos de seguridad DevSecOps. El adaptador se entrena sobre el corpus sintetico PrismAnsible-Hard-Corpus (100% Apache-2.0), con dominios de entrenamiento, validacion y test estrictamente disjuntos.

La relevancia de esta ficha reside en que demuestra que un ajuste fino ligero sobre un modelo MoE de 26B parametros totales y 4B activos puede superar a modelos frontier de mayor tamano en una tarea vertical de infraestructura. El modelo base es un transformer MoE con 26B parametros totales y 4B activos; el adaptador ocupa aproximadamente 0,1 GB en el repositorio y se distribuye bajo licencia Apache-2.0.

El adaptador esta orientado a un unico idioma (ingles) y a un dominio tecnico muy acotado (automatizacion Linux, SRE, seguridad y Ansible). No es un modelo de proposito general, sino un especialista de dominio que debe desplegarse junto al modelo base y validarse siempre en staging antes de produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (modelo base google/gemma-4-26b-a4b-it) con adaptador LoRA PEFT |
| Parametros totales | 26B (modelo base); adaptador LoRA ~0,1 GB en disco |
| Parametros activos | 4B (modelo base, MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF Q4_K_M disponible en el repositorio hermano Gemma-4-26B-A4B-PrismAnsible-GGUF; el adaptador PEFT se distribuye en safetensors |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (adapter_model.safetensors, PEFT LoRA); GGUF Q4_K_M en el repositorio GGUF |

## Arquitectura y entrenamiento
El modelo base es un transformer de mezcla de expertos (MoE) con 26B parametros totales y 4B activos por token, lo que permite inferencia con un coste computacional cercano al de un modelo de 4B pese a su capacidad total. Sobre este base se entrena un adaptador LoRA PEFT de bajo rango que ocupa aproximadamente 0,1 GB en safetensors, sin modificar los pesos originales del modelo base.

El entrenamiento se realiza sobre el dataset sintetico flintglass/PrismAnsible-Hard-Corpus, compuesto por playbooks de Ansible de produccion generados sinteticamente y compilados con el ansible-core oficial de Red Hat. Los dominios de entrenamiento, validacion y test son estrictamente disjuntos, lo que reduce el riesgo de fuga de datos entre particiones. El autor declara que el corpus es 100% Apache-2.0. No se dispone de informacion sobre el numero exacto de tokens de entrenamiento, la composicion detallada del dataset, ni sobre el uso de RLHF, DPO u otras tecnicas de alineacion. La innovacion principal es el enfoque de verificacion de ejecucion (execution-verified): las muestras del corpus se validan contra el compilador oficial de ansible-core, lo que permite entrenar al modelo para producir playbooks sintacticamente validos e idempotentes.

## Capacidades
- Generacion de playbooks de Ansible compatibles con ansible-core oficial, con verificacion de compilacion del 100% en el conjunto de test.
- Uso correcto de FQCN (fully qualified collection names) en modulos y colecciones de Ansible.
- Razonamiento sobre idempotencia: el modelo produce tareas que alcanzan el 100% de idempotencia en el test PrismAnsible hard_test.
- Cumplimiento de requisitos de seguridad DevSecOps, con un 95,80% de acierto en la metrica de seguridad del test.
- Especializacion en dominios Linux, SRE, automatizacion y seguridad.
- Reduccion de la verbosidad: el modelo genera una media de 573,3 tokens frente a los 1043,3 del modelo base (reduccion del 45,0%).
- Capacidades de tool calling, agentes o razonamiento multi-paso: no disponibles de forma especifica en la informacion proporcionada; dependen del modelo base.
- Capacidades multilingues: limitadas al ingles segun la model card.
- Capacidades de vision o audio: no disponibles.

## Casos de uso
- Generacion de playbooks en pipelines de CI/CD: el modelo produce playbooks que compilan con ansible-core en el 100% de los casos del test, por lo que puede integrarse en un pipeline que ejecute ansible-playbook --syntax-check de forma automatica antes de fusionar cambios.
- Revision de seguridad de infraestructura como codigo: con un 95,80% de acierto en la metrica de seguridad, el modelo puede usarse como primer filtro para detectar configuraciones inseguras en playbooks antes de una revision humana.
- Migracion de playbooks heredados a FQCN: el adaptador conoce las convenciones de FQCN y puede reescribir modulos y colecciones obsoletos a sus nombres completos, reduciendo el trabajo manual de actualizacion.
- Automatizacion de tareas SRE repetitivas: el modelo genera playbooks idempotentes para aprovisionamiento, gestion de servicios y configuracion de sistemas Linux, con una verbosidad un 45% menor que el modelo base, lo que abarata la inferencia.
- Asistente de documentacion operativa: el modelo puede explicar y comentar playbooks existentes, ayudando a equipos de operaciones a mantener runbooks actualizados en ingles.
- Generacion de playbooks en entornos con requisitos de cumplimiento: al estar bajo Apache-2.0 y entrenado sobre un corpus tambien Apache-2.0, el adaptador es adecuado para organizaciones que necesitan trazabilidad de licencias en su cadena de herramientas.
- Evaluacion comparativa de modelos para tareas de infraestructura: el conjunto PrismAnsible hard_test (n=500 playbooks, 4 dominios empresariales disjuntos) sirve como banco de pruebas reproducible para medir modelos en generacion de Ansible.

## Benchmarks y rendimiento
Resultados publicados por el autor en PrismAnsible hard_test (n=500 playbooks, 4 dominios empresariales disjuntos):

| Modelo | All-Pass@1 | ansible-core | Security | Idempotency | Avg Tokens |
|---|---:|---:|---:|---:|---:|
| Gemma-4-26B-A4B-PrismAnsible (26B MoE, 4B activos) | 95,80% | 100,00% | 95,80% | 100,00% | 573,3 |
| Gemma-4-31B-IT (Frontier) | 77,60% | 100,00% | 77,60% | 100,00% | 638,3 |
| Qwen3.8-27B (Frontier) | 76,80% | 94,60% | 76,80% | 94,60% | 575,6 |
| google/gemma-4-26b-a4b-it (base) | 55,80% | 78,60% | 56,00% | 78,60% | 1043,3 |
| GPT-OSS-120B (Frontier) | 44,00% | 97,60% | 44,40% | 99,60% | 1236,4 |
| DeepSeek-V3.2 (Frontier) | 18,40% | 99,80% | 19,80% | 100,00% | 610,3 |
| Qwen3.6-35B-A3B (Frontier) | 6,60% | 99,60% | 6,80% | 100,00% | 551,0 |

El adaptador mejora al modelo base en 40,00 puntos porcentuales de All-Pass@1 (de 55,80% a 95,80%) y reduce la media de tokens generados de 1043,3 a 573,3. No se han publicado resultados de benchmarks generalistas (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware
- VRAM estimada para inferencia: no disponible de forma explicita. El modelo base tiene 26B parametros totales y 4B activos; en cuantizacion Q4_K_M el peso en disco ronda el rango de 15-16 GB, aunque el dato exacto no se proporciona en la informacion disponible.
- GPU recomendadas: no disponibles en la informacion proporcionada. Por el tamano del modelo base (26B MoE, 4B activos), se requiere una GPU con memoria suficiente para el peso cuantizado y el contexto; no se especifican modelos concretos.
- Cabe en consumer GPU: no disponible; depende de la cuantizacion y del contexto. La version GGUF Q4_K_M del repositorio hermano esta pensada para Ollama, llama.cpp y LM Studio, lo que sugiere despliegue local, pero no se confirma que quepa en GPU consumer concretas.
- Opciones de despliegue: PEFT + transformers (carga del adaptador sobre el modelo base), Ollama, llama.cpp y LM Studio mediante la version GGUF Q4_K_M. No se mencionan vLLM ni TGI en la informacion disponible.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | All-Pass@1 (hard_test) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Gemma-4-26B-A4B-PrismAnsible | 26B MoE (4B activos) + LoRA | no disponible | 95,80% | Apache-2.0 | Hugging Face (adaptador PEFT y GGUF Q4_K_M) |
| google/gemma-4-26b-a4b-it (base) | 26B MoE (4B activos) | no disponible | 55,80% | no disponible | Hugging Face |
| Gemma-4-31B-IT | 31B | no disponible | 77,60% | no disponible | Hugging Face |
| Qwen3.8-27B | 27B | no disponible | 76,80% | no disponible | no disponible |
| GPT-OSS-120B | 120B | no disponible | 44,00% | no disponible | no disponible |

La comparativa se limita al benchmark especifico del autor (PrismAnsible hard_test). No se dispone de datos de contexto ni de licencias de los modelos alternativos en la informacion proporcionada.

## Limitaciones y advertencias
- Entrenado exclusivamente en ingles: no se garantiza un rendimiento adecuado en castellano u otros idiomas.
- Especializacion muy estrecha: el adaptador esta optimizado para playbooks de Ansible; su uso fuera de ese dominio no esta validado y puede degradar el comportamiento del modelo base.
- Datos sinteticos: el corpus de entrenamiento es sintetico, por lo que puede no cubrir patrones reales de produccion no representados en la generacion sintetica.
- Riesgo de alucinacion: aunque el 100% de compilacion en el test es alto, el modelo puede generar playbooks sintacticamente validos pero semanticamente incorrectos o peligrosos en produccion. El autor recomienda ejecutar ansible-playbook --syntax-check --check --diff en staging antes de produccion.
- Restricciones de licencia: el adaptador y el corpus son Apache-2.0, pero el modelo base google/gemma-4-26b-a4b-it tiene su propia licencia, no detallada en la informacion disponible; debe verificarse antes de uso comercial.
- Requiere cargar el modelo base completo ademas del adaptador PEFT, por lo que el coste de despliegue es el del modelo de 26B, no el de un adaptador de 0,1 GB.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica ausencia de validacion comunitaria independiente.
- No se dispone de informacion sobre sesgos, longitud de contexto efectiva ni latencia en produccion.

## Enlaces
- Repositorio Hugging Face del adaptador: https://huggingface.co/flintglass/Gemma-4-26B-A4B-PrismAnsible
- Repositorio GGUF Q4_K_M: https://huggingface.co/flintglass/Gemma-4-26B-A4B-PrismAnsible-GGUF
- Dataset de entrenamiento: https://huggingface.co/datasets/flintglass/PrismAnsible-Hard-Corpus
- Modelo base: https://huggingface.co/google/gemma-4-26b-a4b-it
