# flintglass/Gemma-4-E4B-PrismAnsible-GGUF

## Resumen

Gemma-4-E4B-PrismAnsible-GGUF es la cuantizacion GGUF en formato Q4_K_M del modelo flintglass/Gemma-4-E4B-PrismAnsible, un ajuste fino orientado a la generacion y verificacion de playbooks de Ansible con enfasis en seguridad, idempotencia y cumplimiento de buenas practicas de SRE y Linux. El modelo parte de la familia Gemma-4 (variante E4B, con 7.463.013.674 parametros en los metadatos del Hub) y ha sido especializado mediante un corpus propio denominado PrismAnsible-Hard-Corpus.

Su relevancia radica en que el autor publica resultados de evaluacion propios ("PrismAnsible hard_test", n=500) en los que el modelo ajustado alcanza un 100% de All-Pass@1 frente al 14,80% del modelo base google/gemma-4-e4b-it, con un promedio de 567,4 tokens por respuesta. La cuantizacion Q4_K_M permite ejecutar inferencia local en Ollama, llama.cpp o LM Studio con un peso aproximado de 5,3 GB en el repositorio, lo que lo hace viable en equipos de desarrollo sin GPU de datacenter. La licencia es Apache-2.0 y el idioma declarado es unicamente ingles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base de la familia Gemma-4, variante E4B; detalles de arquitectura no publicados en la informacion disponible) |
| Parametros totales | 7.463.013.674 (metadatos del Hub) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF Q4_K_M (unica variante publicada en este repositorio) |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (llama.cpp / Ollama / LM Studio) |

## Arquitectura y entrenamiento

No se dispone de informacion detallada sobre la arquitectura interna del modelo en la documentacion proporcionada. El modelo deriva de la familia Gemma-4 en su variante E4B y ha sido ajustado por el autor flintglass sobre el corpus flintglass/PrismAnsible-Hard-Corpus, un conjunto de datos orientado a tareas de automatizacion con Ansible, seguridad y operaciones de sistemas. La model card indica que los resultados verificados se obtuvieron con el modelo fusionado en BF16 antes de aplicar la cuantizacion Q4_K_M, lo que sugiere un proceso de ajuste fino seguido de merge de pesos y posterior cuantizacion.

La especializacion se centra en la generacion de playbooks de Ansible con FQCN estrictos (ansible.builtin), configuraciones endurecidas de servicios como SSH y fail2ban, y criterios de idempotencia y seguridad. El autor etiqueta el modelo como "execution-verified", lo que indica que las respuestas se han validado mediante ejecucion real de los playbooks generados, aunque no se detalla la metodologia completa de verificacion. No se mencionan tecnicas de RLHF, DPO ni innovaciones de decodificacion especulativa en la informacion disponible.

## Capacidades

- Generacion de playbooks de Ansible con uso estricto de FQCN (ansible.builtin) y buenas practicas de idempotencia.
- Generacion de configuraciones de seguridad para Linux: endurecimiento de SSH, fail2ban y otros servicios.
- Razonamiento orientado a tareas de DevOps, SRE y administracion de sistemas.
- Capacidad conversacional (etiqueta "conversational" en los metadatos del Hub).
- Compatibilidad con endpoints (etiqueta "endpoints_compatible").
- Soporte de tool calling, agentes o razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: limitadas al ingles segun la etiqueta de idioma.
- Capacidades de vision o audio: no disponible en la informacion proporcionada.

## Casos de uso

- Generacion de playbooks de endurecimiento de servidores: el modelo puede producir playbooks completos para configurar SSH con parametros CIS, instalar y configurar fail2ban y aplicar reglas de firewall, usando FQCN estrictos y estructuras idempotentes, tal como demuestra el ejemplo de la model card.
- Automatizacion de auditorias de seguridad en infraestructura: integrado en un pipeline de CI/CD, el modelo puede generar tareas de Ansible que verifiquen el estado de configuracion de los hosts y reporten desviaciones respecto a una linea base de seguridad.
- Asistencia a equipos SRE en la creacion de roles reutilizables: el modelo puede redactar roles de Ansible con tareas, handlers y variables documentadas, reduciendo el tiempo de escritura manual y aplicando convenciones consistentes.
- Revision y correccion de playbooks existentes: dado su entrenamiento en idempotencia y seguridad, puede utilizarse para detectar tareas no idempotentes o configuraciones inseguras en playbooks heredados.
- Despliegue local en estaciones de trabajo de desarrolladores: al ser un GGUF Q4_K_M de aproximadamente 5,3 GB, puede ejecutarse en Ollama o llama.cpp en portatiles con GPU consumer, permitiendo asistencia offline sin enviar configuraciones sensibles a servicios en la nube.
- Generacion de documentacion operativa derivada de playbooks: el modelo puede producir explicaciones en ingles de cada tarea y su proposito, utiles para runbooks y transferencia de conocimiento.
- Prototipado rapido de infraestructura como codigo: en entornos de laboratorio, permite generar esqueletos de playbooks que luego se revisan y ajustan manualmente antes de pasar a produccion.

## Benchmarks y rendimiento

Los resultados publicados por el autor corresponden a la evaluacion propia "PrismAnsible hard_test" con n=500, realizada sobre el modelo fusionado en BF16 antes de la cuantizacion Q4_K_M. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

| Modelo | All-Pass@1 | ansible-core | Security | Idempotency | Avg Tokens |
|---|---:|---:|---:|---:|---:|
| Gemma-4-E4B-PrismAnsible (8B (E4B)) | 100,00% | 100,00% | 100,00% | 100,00% | 567,4 |
| Gemma-4-31B-IT (Frontier) | 77,60% | 100,00% | 77,60% | 100,00% | 638,3 |
| Qwen3.8-27B (Frontier) | 76,80% | 94,60% | 76,80% | 94,60% | 575,6 |
| GPT-OSS-120B (Frontier) | 44,00% | 97,60% | 44,40% | 99,60% | 1236,4 |
| DeepSeek-V3.2 (Frontier) | 18,40% | 99,80% | 19,80% | 100,00% | 610,3 |
| google/gemma-4-e4b-it (Base) | 14,80% | 25,60% | 20,20% | 27,60% | 612,6 |
| Qwen3.6-35B-A3B (Frontier) | 6,60% | 99,60% | 6,80% | 100,00% | 551,0 |

La mejora declarada frente al modelo base es de +85,20 puntos porcentuales en All-Pass@1 (de 14,80% a 100,00%). Estos datos proceden exclusivamente de la model card del autor y no han sido verificados de forma independiente.

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio GGUF Q4_K_M ocupa 5,3 GB, por lo que se estima un uso de VRAM de aproximadamente 5 a 6 GB en GPU, o alrededor de 6 a 8 GB de RAM en CPU.
- GPU recomendadas: cualquier GPU con 8 GB o mas de VRAM puede ejecutar la cuantizacion Q4_K_M con comodidad; en GPUs de datacenter como A100 o H100 se ejecutaria sin problemas, aunque el modelo es de tamano reducido y no las aprovecha plenamente.
- Cabe en GPU consumer: si, en tarjetas como RTX 3060 (12 GB), RTX 4060 Ti (16 GB), RTX 4070, RTX 4080 y RTX 4090.
- Opciones de despliegue: Ollama (`ollama run hf.co/flintglass/Gemma-4-E4B-PrismAnsible-GGUF:Q4_K_M`), llama.cpp (`llama-cli -hf ...`), LM Studio y cualquier runtime compatible con GGUF.
- Latencia y throughput estimados: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | All-Pass@1 (hard_test) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Gemma-4-E4B-PrismAnsible-GGUF | 7.463.013.674 | no disponible | 100,00% | apache-2.0 | Hugging Face (GGUF) |
| google/gemma-4-e4b-it | no disponible | no disponible | 14,80% | no disponible | Hugging Face |
| Gemma-4-31B-IT | no disponible | no disponible | 77,60% | no disponible | no disponible |
| Qwen3.8-27B | no disponible | no disponible | 76,80% | no disponible | no disponible |

La comparativa se limita a los datos de la evaluacion propia del autor. No hay informacion disponible sobre contexto, licencia o disponibilidad de los modelos de referencia incluidos en la tabla.

## Limitaciones y advertencias

- El modelo esta especializado en Ansible y tareas DevOps; su rendimiento en dominios generales no ha sido evaluado en la informacion disponible.
- El idioma soportado es unicamente ingles, lo que limita su uso en entornos hispanohablantes sin traduccion previa.
- Los benchmarks publicados proceden del propio autor y de una evaluacion interna ("PrismAnsible hard_test"), sin verificacion independiente.
- Existe riesgo de alucinacion en la generacion de modulos, parametros o directivas de Ansible no presentes en el corpus de entrenamiento; se recomienda validar los playbooks generados antes de aplicarlos en produccion.
- El modelo no ha sido evaluado para usos fuera de DevOps y seguridad de sistemas; no se recomienda su uso como asistente general.
- La cuantizacion Q4_K_M introduce perdida de precision respecto al modelo BF16 original; el autor no publica la degradacion medida tras la cuantizacion.
- La licencia Apache-2.0 permite uso comercial, pero deben respetarse las condiciones de atribucion y las posibles restricciones heredadas del modelo base Gemma-4, que no se detallan en la informacion disponible.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, por lo que no existe evidencia comunitaria de uso en produccion.

## Enlaces

- Repositorio GGUF: https://huggingface.co/flintglass/Gemma-4-E4B-PrismAnsible-GGUF
- Modelo base: https://huggingface.co/flintglass/Gemma-4-E4B-PrismAnsible
- Dataset de entrenamiento: flintglass/PrismAnsible-Hard-Corpus (referenciado en la model card; URL no proporcionada)
- Modelo base original de la familia: google/gemma-4-e4b-it (referenciado en los benchmarks; URL no proporcionada)
