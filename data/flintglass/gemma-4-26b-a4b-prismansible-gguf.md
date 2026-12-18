# flintglass/Gemma-4-26B-A4B-PrismAnsible-GGUF

## Resumen

Gemma-4-26B-A4B-PrismAnsible-GGUF es la cuantización en formato GGUF (Q4_K_M) del modelo flintglass/Gemma-4-26B-A4B-PrismAnsible, un ajuste fino de la familia Gemma 4 de Google orientado específicamente a la generación de playbooks y automatización de Ansible en entornos de DevOps, SRE, Linux y seguridad. Lo publica el usuario flintglass y su propósito es ofrecer inferencia local inmediata en Ollama, llama.cpp y LM Studio sin necesidad de infraestructura de GPU de gran tamaño.

El modelo parte de una arquitectura MoE (Mixture of Experts) de 26B parámetros totales con 4B activos, lo que reduce el coste computacional por token manteniendo la capacidad de un modelo grande. El ajuste se realizó sobre el corpus propietario flintglass/PrismAnsible-Hard-Corpus y se centra en la ejecución verificada de tareas de automatización, con métricas publicadas por el autor sobre un conjunto de pruebas de 500 casos.

Su relevancia actual radica en que demuestra que un modelo de 26B (4B activos) cuantizado a Q4_K_M puede superar en tareas específicas de automatización de infraestructura a modelos frontera mucho más grandes, con un tamaño de repositorio de 16,8 GB que cabe en hardware de consumo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (Mixture of Experts) derivada de Gemma 4 |
| Parametros totales | 25.233.142.046 (~26B) |
| Parametros activos | ~4B |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M (GGUF) |
| Idiomas soportados | en |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo es un ajuste fino del modelo base flintglass/Gemma-4-26B-A4B-PrismAnsible, que a su vez deriva de la arquitectura Gemma 4 de Google en configuración MoE con 26B parámetros totales y 4B activos por token. La cuantización Q4_K_M se aplicó tras fusionar los pesos en BF16, según indica el autor en la model card.

El entrenamiento del ajuste se realizó sobre el dataset flintglass/PrismAnsible-Hard-Corpus, orientado a tareas de automatización de Ansible con verificación de ejecución. No se dispone de información sobre el número de tokens de entrenamiento, la composición detallada del dataset ni si se emplearon técnicas de RLHF o DPO. La innovación destacable es el enfoque en "execution-verified" (resultados verificados por ejecución real) aplicado a la generación de playbooks de Ansible, con métricas de idempotencia y cumplimiento de seguridad.

## Capacidades

- Generación de playbooks y roles de Ansible con FQCN estrictos (ansible.builtin)
- Automatización de tareas de DevOps, SRE y administración de Linux
- Configuración de seguridad (hardening de SSH, fail2ban, CIS benchmarks)
- Razonamiento multi-paso para tareas de infraestructura
- Generación de código y configuración en el dominio de infraestructura
- Soporte conversacional (tag conversational en el Hub)
- Compatible con endpoints de inferencia (tag endpoints_compatible)
- Capacidad multilingüe limitada al inglés (tag en)
- No se dispone de información sobre tool calling, function calling ni modo thinking

## Casos de uso

- Generación de playbooks de Ansible para hardening de servidores: el modelo produce playbooks con FQCN estrictos y verificados por ejecución, adecuado para equipos de SRE que necesitan automatizar configuraciones CIS.
- Automatización de configuración de SSH y fail2ban: el modelo ha sido evaluado específicamente en tareas de seguridad (95,80% en la métrica Security del benchmark del autor).
- Integración en pipelines de CI/CD para validación de infraestructura como código: al ser un GGUF Q4_K_M de 16,8 GB, puede desplegarse localmente en runners con GPU de consumo.
- Asistente de administración de sistemas Linux: el modelo responde a consultas sobre comandos, configuración y buenas prácticas de seguridad en inglés.
- Generación de configuraciones idempotentes: el benchmark del autor reporta 100% en idempotencia, lo que lo hace adecuado para tareas donde la repetibilidad es crítica.
- Despliegue en entornos air-gapped: al ser un GGUF autónomo ejecutable con llama.cpp u Ollama, puede operar sin conexión a internet en infraestructura sensible.
- Prototipado rápido de automatizaciones DevOps: la cuantización Q4_K_M permite iterar localmente sin depender de APIs externas.

## Benchmarks y rendimiento

El autor publica resultados sobre el conjunto PrismAnsible hard_test (n=500), con pesos BF16 fusionados antes de la cuantización Q4_K_M:

| Modelo | All-Pass@1 | ansible-core | Security | Idempotency | Avg Tokens |
|---|---:|---:|---:|---:|---:|
| Gemma-4-26B-A4B-PrismAnsible (26B MoE, 4B activos) | 95,80% | 100,00% | 95,80% | 100,00% | 573,3 |
| Gemma-4-31B-IT (Frontier) | 77,60% | 100,00% | 77,60% | 100,00% | 638,3 |
| Qwen3.8-27B (Frontier) | 76,80% | 94,60% | 76,80% | 94,60% | 575,6 |
| google/gemma-4-26b-a4b-it (Base) | 55,80% | 78,60% | 56,00% | 78,60% | 1043,3 |
| GPT-OSS-120B (Frontier) | 44,00% | 97,60% | 44,40% | 99,60% | 1236,4 |
| DeepSeek-V3.2 (Frontier) | 18,40% | 99,80% | 19,80% | 100,00% | 610,3 |
| Qwen3.6-35B-A3B (Frontier) | 6,60% | 99,60% | 6,80% | 100,00% | 551,0 |

La mejora declarada respecto al modelo base es de +40,00 puntos porcentuales en All-Pass@1 (de 55,80% a 95,80%). No se han publicado resultados de benchmarks generales (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 16-18 GB para el archivo Q4_K_M de 16,8 GB, más overhead de contexto.
- GPU recomendadas: RTX 4090 (24 GB), RTX 3090 (24 GB), A100, H100. Con 24 GB de VRAM cabe con margen para contexto moderado.
- Cabe en GPU de consumo: sí, en tarjetas con 24 GB o más (RTX 3090, RTX 4090). En tarjetas de 16 GB requeriría offloading parcial a CPU.
- Opciones de despliegue: Ollama (`ollama run hf.co/flintglass/Gemma-4-26B-A4B-PrismAnsible-GGUF:Q4_K_M`), llama.cpp (`llama-cli`), LM Studio.
- Latencia y throughput estimados: no disponible. Al ser MoE con 4B activos, el coste por token es inferior al de un modelo denso de 26B, pero no se han publicado cifras concretas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | All-Pass@1 (benchmark autor) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Gemma-4-26B-A4B-PrismAnsible-GGUF | 26B (4B activos) | no disponible | 95,80% | Apache-2.0 | Hugging Face (GGUF) |
| Gemma-4-31B-IT | 31B (denso, segun nombre) | no disponible | 77,60% | no disponible | no disponible |
| Qwen3.8-27B | 27B | no disponible | 76,80% | no disponible | no disponible |
| google/gemma-4-26b-a4b-it | 26B (4B activos) | no disponible | 55,80% | no disponible | Hugging Face |
| GPT-OSS-120B | 120B | no disponible | 44,00% | no disponible | no disponible |

La comparativa se basa exclusivamente en el benchmark propietario del autor (PrismAnsible hard_test), por lo que los resultados no son directamente extrapolables a tareas generales. No se dispone de datos de contexto ni de licencias de los modelos comparados en la información proporcionada.

## Limitaciones y advertencias

- El modelo está ajustado específicamente para Ansible y automatización de infraestructura; su rendimiento en tareas generales de conversación o razonamiento no está documentado.
- Idioma limitado al inglés (tag en); no se garantiza calidad en castellano u otros idiomas.
- Los benchmarks publicados son propietarios del autor y no han sido validados de forma independiente.
- Riesgo de alucinación en configuraciones de infraestructura: aunque el modelo está orientado a ejecución verificada, no se dispone de garantías formales de corrección en producción.
- La cuantización Q4_K_M introduce pérdida de precisión respecto a BF16; el autor indica que los resultados se obtuvieron con pesos BF16 fusionados antes de cuantizar, por lo que el rendimiento real en Q4_K_M puede diferir ligeramente.
- Licencia Apache-2.0: permite uso comercial, pero conviene revisar las obligaciones de atribución y las condiciones del modelo base Gemma 4 de Google, que no se detallan en la información disponible.
- No se dispone de información sobre longitud de contexto, sesgos conocidos ni restricciones específicas de despliegue.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica que no ha sido validado por la comunidad.

## Enlaces

- Hugging Face (GGUF): https://huggingface.co/flintglass/Gemma-4-26B-A4B-PrismAnsible-GGUF
- Modelo base: https://huggingface.co/flintglass/Gemma-4-26B-A4B-PrismAnsible
- Dataset: flintglass/PrismAnsible-Hard-Corpus (referenciado en la model card, sin URL directa en la información disponible)
- Modelo base original de Google: google/gemma-4-26b-a4b-it (referenciado en el benchmark, sin URL directa en la información disponible)
