# 3p3r/aegis-firewall-attack-text-heavy

## Resumen

Aegis Firewall Attack Text Heavy es un adaptador LoRA de clasificacion de texto desarrollado por el usuario 3p3r, construido sobre el modelo base Qwen/Qwen2-1.5B-Instruct. Su proposito es detectar y clasificar ataques de tipo prompt injection y jailbreak en entradas de texto, actuando como una capa de firewall semantico para aplicaciones basadas en modelos de lenguaje. El modelo se distribuye en formato safetensors y esta etiquetado para despliegue en aceleradores Hailo-10H.

El adaptador se ha entrenado sobre una combinacion de datasets de seguridad reconocidos: allenai/wildjailbreak, nvidia/Aegis-AI-Content-Safety-Dataset-2.0, lmsys/toxic-chat, deepset/prompt-injections, OpenSafetyLab/Salad-Data, TrustAIRLab/in-the-wild-jailbreak-prompts, reshahbs/SPML_Chatbot_Prompt_Injection, jackhhao/jailbreak-classification, xTRam1/safe-guard-prompt-injection y leolee99/NotInject. Esta mezcla cubre tanto ataques sinteticos como prompts maliciosos recogidos en entornos reales, lo que resulta relevante para equipos que necesitan filtrar entradas hostiles antes de que lleguen al modelo principal.

El modelo tiene un tamano de repositorio de 2.4 GB, esta restringido mediante acceso gated en Hugging Face y se publica bajo licencia CC-BY-NC-SA-4.0, lo que limita su uso comercial. Su relevancia actual radica en la creciente necesidad de mecanismos de defensa especificos frente a jailbreaks y prompt injections en pipelines de agentes y asistentes conversacionales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2) con adaptador LoRA |
| Parametros totales | 1.5B (modelo base Qwen2-1.5B-Instruct); parametros del adaptador no disponibles |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Ingles (en) |
| Licencia | CC-BY-NC-SA-4.0 |
| Formato de pesos | Safetensors (adaptador LoRA) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen2-1.5B-Instruct, un transformer decoder-only de 1.5 mil millones de parametros, y anade un adaptador LoRA para la tarea de clasificacion de texto. La cabecera de clasificacion y la configuracion exacta del adaptador (rango, alpha, modulos objetivo) no estan disponibles en la informacion proporcionada.

El entrenamiento se ha realizado sobre diez datasets de seguridad y deteccion de ataques, combinando corpus de jailbreaks en entornos reales (wildjailbreak, in-the-wild-jailbreak-prompts), prompt injections (deepset, SPML, safe-guard-prompt-injection, NotInject), contenido toxico (toxic-chat) y datasets de seguridad general (Aegis-AI-Content-Safety-Dataset-2.0, Salad-Data). No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion exacta de la mezcla, el uso de RLHF/DPO ni hiperparametros del ajuste.

## Capacidades

- Clasificacion de texto binaria o multiclase orientada a detectar ataques de prompt injection y jailbreak.
- Deteccion de prompts maliciosos en ingles, incluyendo variantes sinteticas y recogidas en entornos reales.
- Integracion como capa de filtrado previa a un LLM principal en pipelines de agentes.
- Compatibilidad con despliegue en Hailo-10H segun los tags del repositorio.
- No se ha documentado soporte de tool calling, agentes multi-paso, vision, audio ni modo de razonamiento explicito.

## Casos de uso

- Filtrado de entradas en asistentes conversacionales: el modelo clasifica cada mensaje del usuario antes de pasarlo al LLM principal, bloqueando intentos de jailbreak o prompt injection que intenten alterar las instrucciones del sistema.
- Proteccion de agentes autonomos: en pipelines donde un agente ejecuta herramientas, el clasificador revisa las entradas externas (correos, documentos, respuestas de API) para detectar instrucciones inyectadas antes de que el agente las procese.
- Moderacion de contenido en plataformas de chat: el modelo puede etiquetar mensajes potencialmente toxicos o maliciosos combinando los datasets de toxic-chat y Salad-Data usados en su entrenamiento.
- Evaluacion de robustez de LLMs: los equipos de seguridad pueden usar el clasificador como referencia para medir la tasa de exito de sus propios ataques de jailbreak en pruebas internas.
- Firewall semantico en despliegues edge: gracias a la compatibilidad declarada con Hailo-10H y al tamano del modelo base (1.5B), puede desplegarse en dispositivos con aceleradores de bajo consumo para filtrar trafico entrante.
- Generacion de datasets de defensa: el modelo puede servir para etiquetar grandes volumenes de prompts sospechosos y construir corpus de entrenamiento para clasificadores propios.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada. Como referencia, el modelo base Qwen2-1.5B-Instruct en precision fp16 requiere aproximadamente 3 GB de VRAM, y en cuantizacion de 4 bits alrededor de 1 GB, pero no se confirma la configuracion exacta del adaptador.
- GPU recomendadas: no disponible. El tag hailo-10h sugiere despliegue en el acelerador Hailo-10H, pero no se detallan requisitos de GPU convencionales.
- Compatibilidad con GPU de consumo: no confirmada. Por el tamano del modelo base (1.5B), es plausible que quepa en GPUs consumer con 4-8 GB de VRAM, pero no hay datos oficiales.
- Opciones de despliegue: no disponible. No se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Aegis Firewall Attack Text Heavy | 1.5B (base) + LoRA | No disponible | Clasificacion de ataques | CC-BY-NC-SA-4.0 | Gated en Hugging Face |
| Llama Guard (Meta) | 7B / 8B | No disponible | Moderacion de contenido | Llama Community License | Abierto |
| ShieldGemma (Google) | 2B / 9B / 27B | No disponible | Moderacion de contenido | Gemma Terms of Use | Abierto |
| Qwen2-1.5B-Instruct (base) | 1.5B | No disponible | Generacion de texto | Apache 2.0 | Abierto |

La comparativa se basa en caracteristicas generales de los modelos citados; no se dispone de datos de rendimiento del modelo evaluado para comparar metricas concretas.

## Limitaciones y advertencias

- Licencia CC-BY-NC-SA-4.0: prohibido el uso comercial sin autorizacion expresa del autor.
- Acceso restringido (gated): requiere aceptar condiciones en Hugging Face antes de descargar los pesos.
- Solo soporta ingles; el rendimiento en otros idiomas no esta documentado.
- No se han publicado benchmarks, por lo que no hay evidencia cuantitativa de su tasa de deteccion ni de falsos positivos.
- Al ser un adaptador LoRA sobre un modelo de 1.5B, su capacidad de generalizacion a ataques novedosos no esta verificada.
- Riesgo de alucinacion en la clasificacion: como todo clasificador basado en LLM, puede producir etiquetas incorrectas ante entradas ambiguas o adversariales.
- La informacion sobre hiperparametros de entrenamiento, contexto maximo y configuracion de despliegue no esta disponible, lo que dificulta su evaluacion en produccion.
- Los sesgos de los datasets de entrenamiento (predominantemente en ingles y de fuentes especificas) pueden trasladarse al clasificador.

## Enlaces

- Hugging Face: https://huggingface.co/3p3r/aegis-firewall-attack-text-heavy
- Modelo base: https://huggingface.co/Qwen/Qwen2-1.5B-Instruct
- Dataset allenai/wildjailbreak: https://huggingface.co/datasets/allenai/wildjailbreak
- Dataset nvidia/Aegis-AI-Content-Safety-Dataset-2.0: https://huggingface.co/datasets/nvidia/Aegis-AI-Content-Safety-Dataset-2.0
- Dataset lmsys/toxic-chat: https://huggingface.co/datasets/lmsys/toxic-chat
- Dataset deepset/prompt-injections: https://huggingface.co/datasets/deepset/prompt-injections
- Dataset OpenSafetyLab/Salad-Data: https://huggingface.co/datasets/OpenSafetyLab/Salad-Data
- Dataset TrustAIRLab/in-the-wild-jailbreak-prompts: https://huggingface.co/datasets/TrustAIRLab/in-the-wild-jailbreak-prompts
- Dataset reshahbs/SPML_Chatbot_Prompt_Injection: https://huggingface.co/datasets/reshahbs/SPML_Chatbot_Prompt_Injection
- Dataset jackhhao/jailbreak-classification: https://huggingface.co/datasets/jackhhao/jailbreak-classification
- Dataset xTRam1/safe-guard-prompt-injection: https://huggingface.co/datasets/xTRam1/safe-guard-prompt-injection
- Dataset leolee99/NotInject: https://huggingface.co/datasets/leolee99/NotInject
