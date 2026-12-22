# barha/granite-switch-4.1-8b-security-v2

## Resumen

Granite Switch 4.1 8B Security v2 es un checkpoint compuesto que empaqueta 23 funciones adaptadoras (aLoRA y LoRA) sobre el modelo base `ibm-granite/granite-4.1-8b` de IBM, orientadas a construir un asistente de seguridad. Lo publica el usuario `barha` en Hugging Face y combina adaptadores procedentes de las librerías Granite de IBM (`granitelib-rag-r1.0`, `granitelib-guardian-r1.0`, `granitelib-core-r1.0`) con adaptadores propios y de terceros para tareas de SOC, MITRE ATT&CK y threat intelligence.

El mecanismo clave es el "switch": cada adaptador se activa mediante un token de control y todos comparten la caché KV del modelo base, de modo que cambiar entre funciones reutiliza el prefill y evita recargar pesos. Los adaptadores embebidos llevan el modelo de 8,4B parámetros a 12,9B parámetros totales (unos 25 GB en bf16). Está pensado para despliegues con vLLM y el plugin `register_granite_switch`, y se invoca a través de las intrinsics de Mellea usando `adapter_index.json` e `io_configs/<name>/io.yaml`.

Su relevancia es acotada: es un artefacto muy especializado, con 10 descargas y 0 likes en el momento de la consulta, sin benchmarks publicados en la información disponible y con advertencias explícitas del autor sobre las licencias de tres adaptadores. No es un modelo generalista, sino una composición para pipelines de seguridad que requiere revisar términos de uso antes de publicarlo o desplegarlo comercialmente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con adaptadores aLoRA/LoRA embebidos (switch por token de control) sobre `ibm-granite/granite-4.1-8b` |
| Parametros totales | 12,9B con adaptadores embebidos (base de 8,4B) |
| Parametros activos | No aplica (no es MoE); los adaptadores se activan por token de control |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos publicados en bf16, ~25 GB) |
| Idiomas soportados | No disponible |
| Licencia | other |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El checkpoint no entrena un modelo nuevo: compone 23 adaptadores sobre `ibm-granite/granite-4.1-8b` en la revisión `1504002f650e656a0a3789d99574df12e3e94ed0`. Cada adaptador es un aLoRA (adaptador de bajo rango con atención) salvo tres que solo existen como LoRA en las librerías Granite: `citations`, `hallucination_detection` y `context-attribution`. Los adaptadores se agrupan en seis bloques: RAG (answerability, citations, hallucination_detection, query_clarification, query_rewrite), Guardian (guardian-core, factuality-detection, factuality-correction, policy-guardrails), Core (uncertainty, requirement-check, context-attribution), Decision (decision), ATT&CK (mitre_attack_classification) y SOC (cvss_vector, cve_to_cwe, attack_techniques, attack_link, sent_gate, sent_link, tool_output_injection, social_engineering_chat, mitre_attack_short).

La innovación técnica es el mecanismo de conmutación: cada adaptador se activa con su token de control y todos comparten la caché KV del modelo base, por lo que alternar entre funciones reutiliza el prefill en lugar de recomputarlo. Los adaptadores de RAG, Guardian y Core están en las revisiones de `ibm-granite/granite-switch-4.1-8b-preview`, de modo que un cliente de ese checkpoint obtiene el mismo comportamiento; `decision` y `mitre_attack_classification` están en las revisiones de `barha/granite-switch-4.1-8b-security`. El archivo `BUILD.md` del repositorio contiene los detalles de composición. No se dispone de información sobre el número de tokens de entrenamiento, la composición de los datasets ni si se aplicaron técnicas de RLHF o DPO en el modelo base.

## Capacidades

- RAG sobre playbooks de investigación: reescritura y aclaración de consultas, evaluación de respondibilidad, citación de fuentes y detección de alucinaciones.
- Comprobaciones de guardián y factualidad: `guardian-core`, `factuality-detection`, `factuality-correction` y `policy-guardrails`.
- Toma de decisiones: adaptador `decision` para seleccionar acciones dentro de un flujo.
- Evaluación de incertidumbre y verificación de requisitos (`uncertainty`, `requirement-check`).
- Clasificación MITRE ATT&CK: `mitre_attack_classification` y `mitre_attack_short`.
- Tareas SOC: vectores CVSS (`cvss_vector`), mapeo CVE a CWE (`cve_to_cwe`), técnicas de ataque (`attack_techniques`), enlazado de ataques y sentencias (`attack_link`, `sent_link`), compuerta de sentencias (`sent_gate`), detección de inyección en salidas de herramientas (`tool_output_injection`) y manejo de ingeniería social en chat (`social_engineering_chat`).
- Atribución de contexto (`context-attribution`) y citación (`citations`).
- Soporte de tool calling y agentes: no documentado de forma explícita en la información disponible, aunque la presencia de `tool_output_injection` sugiere integración con salidas de herramientas.
- Capacidades multilingües: no disponibles.
- Modo de razonamiento explícito, visión o audio: no disponibles.

## Casos de uso

- Triaje de alertas en un SOC: el adaptador `mitre_attack_classification` clasifica una alerta contra técnicas ATT&CK y `cvss_vector` calcula la severidad, permitiendo priorizar incidentes sin cambiar de modelo ni recomputar el prefill entre pasos.
- Enriquecimiento de vulnerabilidades: `cve_to_cwe` mapea un identificador CVE a su debilidad CWE y `attack_techniques` sugiere técnicas de explotación asociadas, útil en pipelines de gestión de parches.
- Asistente de investigación con RAG: los adaptadores `query_rewrite`, `query_clarification`, `answerability`, `citations` y `hallucination_detection` cubren el ciclo completo de una consulta sobre playbooks, desde la reformulación hasta la verificación de que la respuesta está respaldada por las fuentes recuperadas.
- Guardarraíles de contenido en producción: `policy-guardrails`, `factuality-detection` y `factuality-correction` permiten filtrar y corregir respuestas antes de mostrarlas al usuario, con la ventaja de compartir caché KV con el resto de adaptadores.
- Detección de inyección de prompts en agentes: `tool_output_injection` analiza las salidas de herramientas externas para detectar intentos de inyección antes de que el agente las procese, un caso típico en agentes que llaman a APIs no confiables.
- Análisis de ingeniería social en conversaciones: `social_engineering_chat` evalúa mensajes de chat en busca de patrones de manipulación, aplicable a moderación de soporte o a formación de analistas.
- Verificación de requisitos y atribución de contexto: `requirement-check` y `context-attribution` sirven para comprobar que una respuesta cumple una política o requisito y para rastrear qué fragmento del contexto justifica cada afirmación.
- Enlazado de entidades de seguridad: `attack_link` y `sent_link` conectan técnicas y sentencias entre sí, útil para construir grafos de conocimiento a partir de informes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: unos 25 GB en bf16 para los 12,9B parámetros con adaptadores embebidos; el autor indica que una GPU de 80 GB lo sirve con margen para la caché KV. No hay datos de cuantización publicados.
- GPU recomendadas: una GPU de 80 GB (A100 80GB, H100 80GB) según la model card. No se indica compatibilidad con GPUs de menor memoria.
- GPU de consumo: no disponible; con 25 GB en bf16 no cabe en GPUs de consumo habituales sin cuantizar, y no se documentan pesos cuantizados.
- Opciones de despliegue: imagen `ghcr.io/generative-computing/granite-switch-decision:0.2.0-asr` con `VLLM_PLUGINS=register_granite_switch`, puerto 8000 y ruta de salud `/health`. La invocación de adaptadores se hace con las intrinsics de Mellea mediante `OpenAIBackend` y `register_embedded_adapter_model("barha/granite-switch-4.1-8b-security-v2")`.
- Latencia y throughput: no disponibles. El autor destaca que compartir la caché KV entre adaptadores reutiliza el prefill al conmutar, lo que reduce el coste de cambio de función.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| barha/granite-switch-4.1-8b-security-v2 | 12,9B con adaptadores (base 8,4B) | No disponible | Asistente de seguridad con 23 adaptadores | other | Hugging Face, 10 descargas |
| ibm-granite/granite-switch-4.1-8b-preview | Base 8,4B más adaptadores RAG/Guardian/Core | No disponible | Checkpoint de referencia con adaptadores de IBM | No disponible | Hugging Face (referenciado en la model card) |
| barha/granite-switch-4.1-8b-security | Base 8,4B más adaptadores de seguridad | No disponible | Versión previa de este mismo checkpoint | No disponible | Hugging Face (referenciado en la model card) |
| ibm-granite/granite-4.1-8b | 8,4B | No disponible | Modelo base generalista | No disponible | Hugging Face (modelo base) |

No se dispone de datos de rendimiento comparativo entre estas variantes en la información proporcionada.

## Limitaciones y advertencias

- Licencia `other`: no se especifican los términos completos en la información disponible, por lo que el uso comercial requiere revisar el texto de licencia del repositorio.
- Advertencia explícita del autor: los adaptadores de `barha/granitelib-soc-r1.0` se entrenaron con datos con sus propios términos, y tres de ellos (`attack_link`, `sent_gate`, `sent_link`) usan datos CC BY-SA 4.0. El autor pide comprobarlos antes de hacer público el checkpoint; esa obligación de atribución y compartir igual se traslada a quien lo despliegue.
- Riesgo de alucinación: el propio checkpoint incluye adaptadores de detección y corrección de factualidad, lo que indica que el modelo base puede alucinar y que esas comprobaciones deben ejecutarse explícitamente; no son automáticas.
- Contexto e idiomas: no hay información publicada sobre longitud de contexto ni idiomas soportados, lo que impide garantizar comportamiento multilingüe o ventanas largas.
- Madurez: 10 descargas y 0 likes, creado y actualizado el mismo día (21 de diciembre de 2026), sin benchmarks publicados; no hay evidencia de validación en producción.
- Dependencia de infraestructura específica: el despliegue documentado requiere vLLM con el plugin `register_granite_switch` y las intrinsics de Mellea, lo que limita la portabilidad a otros runtimes.
- Los adaptadores `citations`, `hallucination_detection` y `context-attribution` solo existen como LoRA en las librerías Granite, no como aLoRA, por lo que su comportamiento y coste pueden diferir del resto.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/barha/granite-switch-4.1-8b-security-v2
- Modelo base: https://huggingface.co/ibm-granite/granite-4.1-8b
- Checkpoint de referencia con adaptadores de IBM: https://huggingface.co/ibm-granite/granite-switch-4.1-8b-preview
- Versión previa de seguridad: https://huggingface.co/barha/granite-switch-4.1-8b-security
- Librería SOC del autor: https://huggingface.co/barha/granitelib-soc-r1.0
- Librería de seguridad de terceros: https://huggingface.co/danielohayon/granitelib-security-r1.0
- Librerías Granite de IBM: https://huggingface.co/ibm-granite/granitelib-rag-r1.0, https://huggingface.co/ibm-granite/granitelib-guardian-r1.0, https://huggingface.co/ibm-granite/granitelib-core-r1.0
- Imagen de despliegue: ghcr.io/generative-computing/granite-switch-decision:0.2.0-asr
