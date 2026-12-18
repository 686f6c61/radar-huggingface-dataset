# flintglass/PrismAnsible-4B-GGUF

## Resumen

PrismAnsible-4B-GGUF es la cuantizacion GGUF en formato Q4_K_M del modelo flintglass/PrismAnsible-4B, un modelo de lenguaje de 4.205.751.296 parametros (aproximadamente 4,2 B) especializado en la generacion de playbooks y configuraciones de Ansible orientadas a DevOps, SRE, Linux y seguridad. Lo desarrolla el usuario flintglass y se distribuye bajo licencia Apache-2.0, con soporte exclusivo para ingles.

El modelo esta disenado para resolver un problema muy concreto: la generacion de automatizacion Ansible que sea sintacticamente correcta, segura e idempotente. Segun la model card, fue entrenado sobre el corpus flintglass/PrismAnsible-Hard-Corpus y evaluado con un conjunto de pruebas propio (PrismAnsible hard_test, n=500) en el que alcanza un 100% de All-Pass@1, frente a valores muy inferiores de modelos frontera mas grandes en las mismas pruebas.

Su relevancia practica radica en que ofrece esa especializacion en un tamano de 4B apto para inferencia local en Ollama, llama.cpp o LM Studio, con un repositorio de 2,7 GB en cuantizacion Q4_K_M, lo que permite ejecutarlo en equipos de desarrollo sin GPU de datacenter. La longitud de contexto y el resto de detalles de arquitectura no estan disponibles en la informacion proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible |
| Parametros totales | 4.205.751.296 (aproximadamente 4,2 B) |
| Parametros activos | no aplica (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M (GGUF) |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del modelo base (no se especifica si es un transformer denso, MoE u otra variante), ni el numero de tokens de entrenamiento, la composicion exacta del dataset ni si se aplicaron tecnicas de RLHF o DPO. Lo unico documentado es que el modelo base es flintglass/PrismAnsible-4B y que se entreno sobre el dataset flintglass/PrismAnsible-Hard-Corpus.

La model card indica que la cuantizacion Q4_K_M se genero a partir de una fusion en BF16 del modelo base, y que el modelo esta etiquetado como "execution-verified", lo que sugiere que el proceso de evaluacion incluye la ejecucion real de los playbooks generados para verificar su correccion. No se mencionan innovaciones tecnicas adicionales como decodificacion especulativa o atencion lineal.

## Capacidades

- Generacion de playbooks de Ansible con uso de FQCN estrictos (por ejemplo, ansible.builtin).
- Generacion de configuraciones orientadas a seguridad (por ejemplo, endurecimiento CIS de SSH y fail2ban).
- Razonamiento sobre idempotencia de tareas Ansible.
- Conocimiento de practicas de DevOps, SRE y administracion de Linux.
- Capacidad conversacional (etiqueta "conversational" en los metadatos del Hub).
- Compatibilidad con endpoints (etiqueta "endpoints_compatible").
- No se documenta soporte de tool calling, function calling, agentes multi-paso, vision, audio ni modo de razonamiento explicito.
- Capacidades multilingues limitadas al ingles.

## Casos de uso

- Generacion de playbooks de endurecimiento de seguridad: el modelo puede producir playbooks que apliquen controles CIS sobre SSH, fail2ban u otros servicios, un escenario para el que fue entrenado y evaluado explicitamente en la dimension "Security" de su benchmark.
- Automatizacion de aprovisionamiento de servidores Linux: generacion de roles y tareas Ansible con FQCN estrictos que reduzcan errores de resolucion de modulos en versiones modernas de ansible-core.
- Revision y correccion de playbooks existentes: el modelo puede reescribir tareas no idempotentes o con modulos obsoletos, apoyandose en su entrenamiento orientado a idempotencia.
- Integracion en pipelines de CI/CD: al ejecutarse localmente con llama.cpp u Ollama, puede incorporarse como paso de generacion o validacion de infraestructura como codigo sin enviar datos a servicios externos.
- Asistente para equipos SRE: consultas conversacionales sobre configuracion de servicios Linux y practicas de seguridad, con respuestas acotadas al dominio de operaciones.
- Prototipado rapido de infraestructura en entornos de desarrollo: generacion de playbooks base que luego se revisan manualmente antes de aplicarse en produccion.
- Formacion y documentacion interna: generacion de ejemplos comentados de automatizacion Ansible para guias de equipos.

## Benchmarks y rendimiento

La model card publica resultados del conjunto PrismAnsible hard_test (n=500), con el modelo fusionado en BF16 antes de la cuantizacion Q4_K_M:

| Modelo | All-Pass@1 | ansible-core | Security | Idempotency | Avg Tokens |
|---|---:|---:|---:|---:|---:|
| PrismAnsible-4B (4B) | 100,00% | 100,00% | 100,00% | 100,00% | 510,8 |
| Gemma-4-31B-IT (Frontier) | 77,60% | 100,00% | 77,60% | 100,00% | 638,3 |
| Qwen3.8-27B (Frontier) | 76,80% | 94,60% | 76,80% | 94,60% | 575,6 |
| GPT-OSS-120B (Frontier) | 44,00% | 97,60% | 44,40% | 99,60% | 1236,4 |
| DeepSeek-V3.2 (Frontier) | 18,40% | 99,80% | 19,80% | 100,00% | 610,3 |
| Qwen3.6-35B-A3B (Frontier) | 6,60% | 99,60% | 6,80% | 100,00% | 551,0 |
| Qwen/Qwen3.5-4B (Base) | 5,80% | 85,40% | 5,80% | 85,40% | 610,7 |

La model card resume la mejora como "All-Pass@1: 5,80% -> 100,00% (+94,20 pts)". No se han publicado resultados de benchmarks generales (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. Los datos anteriores provienen de la evaluacion del propio autor y no de terceros independientes.

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio GGUF Q4_K_M ocupa 2,7 GB, por lo que la inferencia requiere aproximadamente 3-4 GB de memoria considerando la cache KV.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM; no se especifican modelos concretos en la informacion disponible.
- Cabe en GPU de consumo: si, previsiblemente en tarjetas como RTX 3060, RTX 4060 o superiores con 6-8 GB de VRAM; tambien puede ejecutarse en CPU.
- Opciones de despliegue: Ollama, llama.cpp y LM Studio, segun la model card.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | All-Pass@1 (hard_test) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| PrismAnsible-4B-GGUF | 4,2 B | no disponible | 100,00% | Apache-2.0 | Hugging Face (GGUF) |
| Qwen/Qwen3.5-4B | 4 B | no disponible | 5,80% | no disponible | Hugging Face |
| Gemma-4-31B-IT | 31 B | no disponible | 77,60% | no disponible | no disponible en la informacion |
| Qwen3.8-27B | 27 B | no disponible | 76,80% | no disponible | no disponible en la informacion |

La comparativa se limita a los datos del benchmark propio del autor. Frente a Qwen/Qwen3.5-4B, de tamano similar, la diferencia en All-Pass@1 es de 94,2 puntos en ese conjunto especifico, aunque se trata de una tarea muy especializada en la que PrismAnsible fue entrenado. No hay datos de comparacion en tareas generales.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles; el modelo esta entrenado exclusivamente en ingles y sobre un corpus de dominio muy acotado (Ansible, DevOps, Linux, seguridad), lo que puede limitar su comportamiento fuera de ese dominio.
- Riesgo de alucinacion: no se han publicado evaluaciones independientes; los resultados del 100% provienen del benchmark del propio autor y deben interpretarse con cautela.
- Limitaciones de contexto o idioma: solo ingles; la longitud de contexto no esta documentada.
- Restricciones de licencia: Apache-2.0 permite uso comercial con las obligaciones habituales de atribucion y aviso de licencia.
- Caveats para produccion: los playbooks generados deberian revisarse antes de aplicarse en sistemas reales, especialmente en tareas de seguridad; el modelo tiene 0 descargas y 0 likes en el momento de la consulta, por lo que carece de validacion de la comunidad.
- La cuantizacion Q4_K_M introduce perdida de precision respecto al modelo BF16; no se documenta el impacto de la cuantizacion en el rendimiento del benchmark.

## Enlaces

- Hugging Face (GGUF): https://huggingface.co/flintglass/PrismAnsible-4B-GGUF
- Modelo base: https://huggingface.co/flintglass/PrismAnsible-4B
- Dataset: https://huggingface.co/datasets/flintglass/PrismAnsible-Hard-Corpus
