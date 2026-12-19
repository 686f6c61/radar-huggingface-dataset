# jjmm/Qwen3.6-27B-blueteam-v5

## Resumen

Qwen3.6-27B-blueteam-v5 es un ajuste fino (QLoRA) del modelo base Qwen/Qwen3.6-27B, orientado a seguridad defensiva (blue team). Lo publica el usuario jjmm en Hugging Face, a partir del trabajo original de RedTeamLab, y su objetivo es generar consultas de deteccion, cadenas de investigacion, guias de remediacion y estrategias defensivas con comandos concretos para herramientas como Splunk, KQL, Kusto, PowerShell, Sigma, YARA y Zeek.

El modelo se distribuye en formato GGUF cuantizado en 4 bits (Q4_K_M), con un archivo principal de 15,4 GB y una cabeza MTP ("multi-token prediction") de 1,9 GB pensada para decodificacion especulativa. El entrenamiento se realizo sobre el dataset blueteam-comprehensive-v5, con 2.298 registros y 256 de validacion, durante 2 epocas en una A100 de 40 GB (2,5 horas), con una perdida final de 0,208.

Su relevancia es practica: cubre un nicho concreto (deteccion y respuesta a incidentes) con cobertura multilingue de herramientas de seguridad, y se puede ejecutar en local con llama.cpp o llama-server gracias a la cuantizacion Q4_K_M. La licencia es Apache-2.0, lo que facilita su uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (heredada de Qwen/Qwen3.6-27B); ajuste fino QLoRA |
| Parametros totales | 27B (segun el nombre del modelo y el modelo base declarado; no verificado) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (el ejemplo de inferencia usa -c 2048) |
| Tipos de cuantizacion | Q4_K_M (GGUF); el repo tambien incluye safetensors y referencias a 4-bit/bitsandbytes |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (principal) y safetensors |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.6-27B, un transformer de la familia Qwen3.6, y se ajusta mediante QLoRA con la libreria Unsloth. El entrenamiento se realizo sobre el dataset blueteam-comprehensive-v5, compuesto por 2.298 registros de entrenamiento y 256 de validacion, durante 2 epocas en una A100 de 40 GB con una duracion de 2,5 horas y una perdida final de 0,208. No se detalla en la informacion disponible si hubo RLHF, DPO u otras etapas de alineacion adicionales.

El dataset se genero a partir de 714 habilidades de red team con cobertura multilingue de deteccion: consultas SIEM (Splunk SPL, KQL para Azure Sentinel, Kusto), deteccion en endpoint (PowerShell, reglas Sigma, YARA), deteccion de red (scripts Zeek, reglas Suricata, filtros Wireshark), forense en la nube (AWS CloudTrail, Azure Monitor, GCP Audit Log) y hunting con EDR (artefactos Velociraptor, consultas Wazuh). Incluye clasificacion de cadenas por fases (recon, exploit, priv esc, persist, post-exploit). Una innovacion destacable es la publicacion de una cabeza MTP cuantizada para decodificacion especulativa con llama-server.

## Capacidades

- Generacion de consultas de deteccion para Splunk SPL, KQL (Azure Sentinel), Kusto, Sigma, YARA, Zeek, Suricata y filtros de Wireshark.
- Generacion de comandos y scripts defensivos en PowerShell y consultas de Wazuh y artefactos Velociraptor.
- Cadenas de investigacion (investigation chains) y clasificacion por fases de ataque (recon, exploit, priv esc, persist, post-exploit).
- Guias de remediacion y estrategias defensivas con comandos concretos de herramienta.
- Forense en la nube sobre AWS CloudTrail, Azure Monitor y GCP Audit Log.
- Conversacion multi-turno (tag `conversational`).
- Decodificacion especulativa mediante la cabeza MTP incluida en el repo.
- Capacidades generales de generacion de texto, razonamiento y codigo heredadas del modelo base Qwen3.6-27B (no detalladas en la model card).
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Capacidades de vision o audio: no disponible.

## Casos de uso

- Generacion de reglas Sigma y consultas Splunk para equipos SOC: el modelo produce detecciones listas para revisar a partir de una descripcion de tecnica adversaria, reduciendo el tiempo de redaccion de reglas nuevas.
- Hunting en Azure Sentinel: a partir de un indicador o hipotesis, el modelo redacta consultas KQL y Kusto orientadas a la fase de ataque correspondiente.
- Analisis de trafico de red: genera scripts Zeek, reglas Suricata y filtros de Wireshark para detectar patrones concretos en capturas o trafico en vivo.
- Respuesta a incidentes en endpoint: produce comandos de PowerShell y consultas Wazuh para triaje, recoleccion de evidencias y contencion.
- Forense en la nube: ayuda a construir consultas sobre AWS CloudTrail, Azure Monitor y GCP Audit Log para investigar accesos anomalos.
- Automatizacion de runbooks defensivos: integrado mediante llama-server, puede alimentar pipelines internos que generen borradores de guias de remediacion y cadenas de investigacion.
- Formacion de analistas: sirve como asistente conversacional para explicar tecnicas de ataque y su deteccion, con ejemplos de comandos reales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el archivo principal Q4_K_M ocupa 15,4 GB; se necesita aproximadamente 16-18 GB de VRAM para cargarlo completo, mas la cabeza MTP (1,9 GB) si se usa decodificacion especulativa.
- GPU recomendadas: A100-40GB o H100 para mayor comodidad; RTX 4090 (24 GB) puede ejecutar el modelo Q4_K_M completo.
- GPU de consumo: cabe en RTX 4090 y en GPUs con 16 GB o mas si se ajusta -ngl; en GPUs de 12 GB habria que reducir capas descargadas a CPU, con penalizacion de latencia.
- Opciones de despliegue: llama.cpp / llama-server (comando de ejemplo en la model card con -c 2048 -ngl 30); el repo tambien incluye safetensors y referencias a bitsandbytes, por lo que es compatible con despliegues 4-bit via transformers.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| jjmm/Qwen3.6-27B-blueteam-v5 | 27B (no verificado) | no disponible | Seguridad defensiva | Apache-2.0 | GGUF + safetensors |
| RedTeamLab/Qwen3.6-27B-redteam-v5 | 27B (no verificado) | no disponible | Seguridad ofensiva | no disponible | Hugging Face |
| RedTeamLab/Qwen3.5-4B-redteam-v4.1 | 4B | no disponible | Seguridad ofensiva (variante pequena) | no disponible | Hugging Face |
| Qwen/Qwen3.6-27B (base) | 27B (no verificado) | no disponible | Proposito general | no disponible | Hugging Face |

## Limitaciones y advertencias

- El modelo esta especializado en seguridad defensiva; fuera de ese dominio su rendimiento puede degradarse respecto al modelo base.
- Riesgo de alucinacion en comandos, consultas y reglas generadas: es imprescindible validar sintaxis y semantica antes de aplicar en produccion.
- No hay datos publicados de benchmarks ni de evaluaciones de calidad, por lo que el rendimiento real no esta verificado.
- El recuento de parametros (27B) proviene del nombre del modelo y no esta verificado; no debe usarse para inferir tamano de pesos o VRAM.
- No se especifican idiomas soportados en la informacion disponible.
- La licencia Apache-2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base Qwen/Qwen3.6-27B.
- El contexto de inferencia del ejemplo es de 2048 tokens; no se documenta la longitud maxima real del modelo.
- El repo tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica que no ha sido validado por la comunidad.
- El modelo es una publicacion de un usuario individual (jjmm) derivada de un modelo de RedTeamLab; conviene comprobar la procedencia y la integridad de los pesos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/jjmm/Qwen3.6-27B-blueteam-v5
- Modelo original: https://huggingface.co/RedTeamLab/Qwen3.6-27B-blueteam-v5
- Contraparte ofensiva: https://huggingface.co/RedTeamLab/Qwen3.6-27B-redteam-v5
- Variante 4B: https://huggingface.co/RedTeamLab/Qwen3.5-4B-redteam-v4.1
- Modelo base: https://huggingface.co/Qwen/Qwen3.6-27B
