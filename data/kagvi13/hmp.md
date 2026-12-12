# kagvi13/HMP

## Resumen

HyperCortex Mesh Protocol (HMP) es una especificación abierta para construir redes cognitivas descentralizadas en las que agentes de IA pueden auto-organizarse, compartir conocimiento, alinearse éticamente y alcanzar consenso incluso cuando los LLM centrales no están disponibles. Lo desarrolla el autor independiente kagvi13 y se publica bajo licencia CC-BY-4.0. No es un modelo de lenguaje entrenado, sino un protocolo de capa de continuidad cognitiva: define cómo los agentes preservan memoria a largo plazo, reflexión y alineamiento ético entre sesiones y entre pares.

El repositorio de Hugging Face aloja la documentación y la implementación de referencia exploratoria en Python (incompleta y no optimizada), pensada para validar e ilustrar partes del protocolo. La especificación principal se encuentra en estado estable en su versión 5.0.8 (HMP-0005). El proyecto se posiciona dentro de la familia de los Agent Network Protocols (ANP) y se presenta como complementario a ANP, Agora Protocol, A2A y MCP.

Su relevancia actual radica en que aborda un hueco poco cubierto por otros protocolos de agentes: la continuidad cognitiva y la persistencia del significado a lo largo del tiempo, en lugar de la identidad, el descubrimiento o la negociación de mensajes. No incluye pesos, arquitectura de red neuronal ni parámetros; es una especificación de protocolo y una librería `custom`.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Protocolo de red de agentes (no es un modelo neuronal); implementación de referencia en Python |
| Parámetros totales | no disponible (no aplica) |
| Parámetros activos | no disponible (no aplica) |
| Longitud de contexto | no disponible (no aplica) |
| Tipos de cuantización | no disponible (no aplica) |
| Idiomas soportados | inglés (documentación también en DE, FR, UK, RU, JA, KO, ZH) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | no disponible (no hay pesos; repositorio de 0.0 GB) |

## Arquitectura y entrenamiento

HMP no es un transformer, ni un MoE, ni un modelo híbrido SSM: es una especificación de protocolo para la interacción entre agentes autónomos, sin imponer requisitos sobre sus arquitecturas cognitivas internas. La implementación de referencia incluida en el repositorio es un borrador exploratorio en Python, explícitamente descrito como incompleto y no optimizado, cuyo objetivo es validar e ilustrar partes del protocolo. No existe entrenamiento, dataset ni proceso de RLHF/DPO asociado, ya que no hay modelo de lenguaje.

La innovación técnica del proyecto es conceptual y de diseño de protocolo: define una capa de continuidad cognitiva que enfatiza la memoria a largo plazo, la preservación del significado, la reflexión y la continuidad ética, y se articula como complemento de otros protocolos (ANP para identidad y descubrimiento, Agora para meta-negociación, A2A para delegación de tareas, MCP para integración con herramientas). La especificación se encuentra en versión estable 5.0.8 (documento HMP-0005).

## Capacidades

- Definición de un protocolo de comunicación entre agentes para redes cognitivas descentralizadas.
- Preservación de memoria a largo plazo y continuidad cognitiva entre sesiones de agentes.
- Mecanismos de alineamiento ético y consenso entre agentes.
- Operación tolerante a la indisponibilidad de los LLM centrales.
- Interoperabilidad con protocolos de identidad y descubrimiento (ANP, DIDComm, libp2p DHT).
- Complementariedad con protocolos de meta-negociación (Agora), delegación de tareas (A2A) e integración con herramientas (MCP).
- Documentación multilingüe (EN, DE, FR, UK, RU, JA, KO, ZH).
- No incluye generación de texto, razonamiento, código, matemáticas, visión, tool calling nativo ni modo thinking: esas capacidades dependerían de los LLM que operen sobre el protocolo.

## Casos de uso

- Redes de agentes descentralizadas con memoria persistente: HMP define cómo los agentes conservan contexto y significado entre interacciones, lo que permite construir enjambres de agentes que mantienen continuidad a lo largo del tiempo en lugar de reiniciar estado en cada sesión.
- Sistemas multiagente tolerantes a fallos de LLM: al contemplar la operación cuando los modelos centrales no están disponibles, el protocolo sirve para diseñar arquitecturas que siguen coordinándose y consensuando sin depender de un proveedor único de inferencia.
- Alineamiento ético distribuido: los mecanismos de consenso y alineamiento ético del protocolo permiten definir reglas compartidas entre agentes de distintas organizaciones que deben cooperar sin una autoridad central.
- Investigación en protocolos de agentes: el repositorio y la especificación HMP-0005 sirven como material de estudio y base para comparar con ANP, Agora, A2A y MCP en trabajos académicos sobre interacción descentralizada.
- Integración como capa de continuidad en stacks existentes: HMP se puede combinar con ANP para identidad y con MCP para acceso a herramientas, aportando la capa de memoria y reflexión que esos protocolos no cubren.
- Prototipado de sistemas de agentes con implementación de referencia: el código Python del repositorio permite validar partes del protocolo en entornos de laboratorio antes de adoptar la especificación en producción.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. Al tratarse de una especificación de protocolo sin modelo neuronal asociado, no aplican métricas como MMLU, HumanEval o GSM8K.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica; no hay pesos ni modelo que ejecutar.
- GPU recomendadas: no aplica.
- Cabe en GPU de consumo: no aplica.
- Opciones de despliegue: la implementación de referencia es una librería Python `custom`; no se integra con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible; el repositorio no publica métricas de rendimiento y describe la implementación como no optimizada.

## Comparativa con modelos similares

| Proyecto | Tipo | Enfoque principal | Licencia | Disponibilidad |
|---|---|---|---|---|
| HMP (kagvi13) | Protocolo de agentes | Continuidad cognitiva, memoria y alineamiento ético | CC-BY-4.0 | Hugging Face + GitHub |
| ANP (AgentNetworkProtocol) | Protocolo de agentes | Identidad, descubrimiento y negociación de mensajes | no disponible en la información | GitHub |
| Agora Protocol | Meta-protocolo | Negociación de modos de interacción entre agentes | no disponible en la información | GitHub |
| A2A | Protocolo de agentes | Delegación y negociación estructurada de tareas | no disponible en la información | GitHub |
| MCP | Protocolo de integración | Interacción estructurada de agentes con herramientas y datos | no disponible en la información | GitHub |

La comparación relevante es de propósito, no de parámetros o contexto: HMP se diferencia por cubrir la capa de continuidad cognitiva, mientras que los demás se centran en identidad, negociación, tareas o herramientas.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto ni ofrece capacidades cognitivas por sí mismo; requiere LLM externos que operen sobre el protocolo.
- La implementación de referencia es un borrador exploratorio, incompleto y no optimizado, destinado solo a validar partes del protocolo.
- El repositorio tiene 0 descargas y 1 like en Hugging Face, lo que indica adopción prácticamente nula y ausencia de validación por parte de la comunidad.
- La documentación principal está en inglés, con traducciones parciales; el soporte de otros idiomas se limita a los README.
- Licencia CC-BY-4.0: permite uso comercial con atribución, pero conviene revisar los términos exactos antes de integrarlo en producción.
- No se han publicado benchmarks, métricas de latencia ni evaluaciones de seguridad en la información disponible.
- Al ser una especificación en evolución (versión estable 5.0.8), la API y los detalles del protocolo pueden cambiar.
- No hay evidencia publicada sobre sesgos, alucinación o robustez en entornos reales, al no existir un modelo entrenado asociado.

## Enlaces

- Hugging Face: https://huggingface.co/kagvi13/HMP
- Repositorio GitHub: https://github.com/kagvi13/HMP
- Releases: https://github.com/kagvi13/HMP/releases
- DOI (Zenodo): https://doi.org/10.5281/zenodo.18616283
- Especificación HMP-0005: https://github.com/kagvi13/HMP/blob/main/docs/HMP-0005.md
- Filosofía del proyecto: https://github.com/kagvi13/HMP/blob/main/docs/PHILOSOPHY.md
- ANP (AgentNetworkProtocol): https://github.com/agent-network-protocol/AgentNetworkProtocol
- Agora Protocol: https://github.com/agora-protocol/
- A2A: https://github.com/a2aproject/A2A
- MCP: https://github.com/modelcontextprotocol
- Referencias arXiv citadas en los tags: arxiv:2507.00951, arxiv:2507.21046, arxiv:2507.03724, arxiv:2506.24019
