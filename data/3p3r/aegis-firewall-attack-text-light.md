# 3p3r/aegis-firewall-attack-text-light

## Resumen

`aegis-firewall-attack-text-light` es un modelo de clasificación de texto en inglés desarrollado por el usuario 3p3r, especializado en la detección de ataques de *prompt injection*, *jailbreak* y contenido no seguro dirigido a sistemas de IA. Se trata de un *fine-tuning* del encoder `sentence-transformers/all-MiniLM-L6-v2`, lo que lo convierte en un clasificador ligero (repo de 0,3 GB) pensado para actuar como firewall de entrada o salida en aplicaciones basadas en LLM.

El modelo se ha entrenado sobre una agregación de datasets de seguridad reconocidos: `allenai/wildjailbreak`, `nvidia/Aegis-AI-Content-Safety-Dataset-2.0`, `lmsys/toxic-chat`, `deepset/prompt-injections`, `OpenSafetyLab/Salad-Data`, `TrustAIRLab/in-the-wild-jailbreak-prompts`, `reshabhs/SPML_Chatbot_Prompt_Injection`, `jackhhao/jailbreak-classification`, `xTRam1/safe-guard-prompt-injection` y `leolee99/NotInject`. Su relevancia actual radica en que ofrece una capa de filtrado barata y desplegable en hardware modesto (incluye tags de Hailo-10H, un acelerador NPU), algo crítico cuando se protegen endpoints de LLM en producción.

La licencia es `cc-by-nc-sa-4.0` (no comercial), el acceso está restringido (gated) en Hugging Face y el modelo solo soporta inglés. A fecha de la información disponible no tiene descargas ni *likes* registrados, lo que indica que es un proyecto muy reciente o poco difundido.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder Transformer (fine-tuning de `sentence-transformers/all-MiniLM-L6-v2`) |
| Parametros totales | no disponible (el modelo base MiniLM-L6 tiene ~22,7 M) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (el modelo base MiniLM-L6 admite hasta 512 tokens) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en (inglés) |
| Licencia | cc-by-nc-sa-4.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de `sentence-transformers/all-MiniLM-L6-v2`, un encoder Transformer compacto de 6 capas y ~22,7 M de parámetros, originalmente diseñado para generar *embeddings* de frases. Sobre esa base se ha realizado un *fine-tuning* para la tarea de clasificación de texto (`text-classification`), orientada a distinguir entradas maliciosas (jailbreaks, prompt injections, contenido dañino) de entradas legítimas.

El entrenamiento combina diez datasets públicos de seguridad de IA, lo que aporta diversidad en los patrones de ataque: jailbreaks en lenguaje natural, inyecciones de prompt estructuradas, conversaciones tóxicas y conjuntos específicos de contenido inseguro. No se dispone de información sobre el número de tokens de entrenamiento, la composición exacta de las particiones, ni si se aplicaron técnicas de RLHF o DPO (en un encoder de clasificación son poco habituales). Tampoco se detallan innovaciones técnicas adicionales más allá del propio *fine-tuning* supervisado. La inclusión de tags `hailo` y `hailo-10h` sugiere que el modelo está preparado para compilarse y ejecutarse en el NPU Hailo-10H, aunque no se especifica el flujo de conversión.

## Capacidades

- Clasificación binaria o multiclase de texto para detectar ataques de *prompt injection*, *jailbreak* y contenido no seguro.
- Filtrado de prompts de entrada antes de enviarlos a un LLM (firewall de entrada).
- Filtrado de respuestas del LLM antes de mostrarlas al usuario (firewall de salida).
- Detección de intentos de manipulación en conversaciones multi-turno (según los datasets de entrenamiento).
- Procesamiento en inglés exclusivamente.
- Ejecución eficiente en CPU y en aceleradores Hailo-10H gracias al tamaño reducido del encoder.
- No dispone de generación de texto, tool calling, capacidades de agente, visión ni audio: es un clasificador puro.

## Casos de uso

- **Firewall de entrada para chatbots**: el modelo clasifica cada prompt del usuario y bloquea aquellos que coincidan con patrones de jailbreak o inyección antes de que lleguen al LLM principal, reduciendo el coste de inferencia y el riesgo de fuga de instrucciones del sistema.
- **Moderación de contenido en plataformas UGC**: se integra como paso previo al almacenamiento o publicación de mensajes, filtrando toxicidad y contenido dañino en inglés con latencia muy baja gracias al tamaño del encoder.
- **Protección de agentes autónomos**: en pipelines donde un agente recibe texto de fuentes externas (correos, páginas web, documentos), el clasificador actúa como capa de saneamiento para detectar inyecciones indirectas antes de que el agente ejecute acciones.
- **Filtrado de salidas de LLM**: se coloca a la salida del modelo generativo para bloquear respuestas que contengan contenido inseguro o intentos de exfiltración de prompts del sistema.
- **Despliegue en el borde (edge) con Hailo-10H**: gracias a los tags de Hailo, el modelo puede compilarse para ejecutarse en NPUs de bajo consumo en dispositivos locales, permitiendo filtrado de seguridad sin conexión a la nube.
- **Evaluación de datasets de seguridad**: investigadores pueden usar el clasificador para etiquetar automáticamente corpus de prompts y medir la prevalencia de ataques en conjuntos propios.
- **Capa de defensa en profundidad**: combinado con otros filtros (reglas, clasificadores más grandes), aporta una señal adicional de bajo coste en sistemas de detección en cascada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- **VRAM estimada**: al tratarse de un encoder de ~22,7 M de parámetros, la inferencia requiere menos de 1 GB de memoria en FP32 y del orden de 100-200 MB en cuantizaciones de 8 o 4 bits (estimación basada en el tamaño del modelo base; no se proporcionan cifras oficiales).
- **GPU recomendadas**: cualquier GPU consumer es sobrada; el modelo puede ejecutarse en CPU sin problema. No requiere A100, H100 ni RTX 4090.
- **Consumer GPU**: cabe en cualquier GPU consumer, integrada o incluso en Raspberry Pi y dispositivos con NPU Hailo-10H.
- **Opciones de despliegue**: al ser un modelo de clasificación con safetensors, puede servirse con `transformers` + `pipeline`, con `text-embeddings-inference` adaptado, con servidores ligeros tipo FastAPI, o compilarse para Hailo. No se han documentado integraciones específicas con vLLM, llama.cpp, Ollama o TGI (estas herramientas están orientadas a modelos generativos).
- **Latencia y throughput**: no disponible. Por el tamaño del encoder, se espera latencia de milisegundos en CPU moderna, pero no hay cifras oficiales.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| 3p3r/aegis-firewall-attack-text-light | ~22,7 M (base MiniLM-L6) | no disponible (base: 512) | Clasificación de ataques / jailbreak | cc-by-nc-sa-4.0 | Gated en HF |
| Llama Guard (Meta) | 7B / 8B | 4K-8K | Moderación de contenido y prompts | Llama Community License | Abierto en HF |
| ProtectAI deberta-v3-base-prompt-injection | ~184 M | 512 | Detección de prompt injection | Apache 2.0 (según repo) | Abierto en HF |
| NVIDIA Aegis (clasificador) | no disponible | no disponible | Moderación de contenido | NVIDIA license | Abierto en HF |

El modelo de 3p3r destaca por su tamaño mínimo y su orientación a NPU Hailo, pero su licencia no comercial y su acceso restringido lo hacen menos adecuado para producción comercial que alternativas como DeBERTa-based prompt-injection classifiers o Llama Guard.

## Limitaciones y advertencias

- **Licencia no comercial**: `cc-by-nc-sa-4.0` impide el uso comercial directo y obliga a compartir bajo la misma licencia las obras derivadas; esto es un caveat crítico para producción.
- **Acceso restringido (gated)**: requiere aceptar condiciones en Hugging Face, lo que complica la automatización de descargas en CI/CD.
- **Solo inglés**: no soporta otros idiomas; los ataques en castellano u otras lenguas no serán detectados de forma fiable.
- **Riesgo de falsos positivos y negativos**: al ser un clasificador entrenado sobre datasets de seguridad, puede bloquear prompts legítimos con vocabulario sensible o dejar pasar ataques novedosos no representados en el entrenamiento.
- **Contexto limitado**: el modelo base MiniLM-L6 tiene una ventana de 512 tokens; prompts largos pueden truncarse y perder señales de ataque.
- **Sin benchmarks publicados**: no hay evidencia cuantitativa de precisión, recall ni F1, lo que dificulta evaluar su idoneidad frente a alternativas.
- **Proyecto con poca tracción**: 0 descargas y 0 likes en el momento de la consulta; no hay comunidad ni soporte documentado.
- **Sesgos heredados**: al entrenarse sobre datasets mayoritariamente en inglés y de origen occidental, puede presentar sesgos en la detección de contenido según el contexto cultural.
- **No sustituye a una defensa completa**: debe combinarse con otras capas (reglas, sanitización, modelos más grandes) para una protección robusta.

## Enlaces

- Hugging Face: https://huggingface.co/3p3r/aegis-firewall-attack-text-light
- Modelo base: https://huggingface.co/sentence-transformers/all-MiniLM-L6-v2
- Dataset `allenai/wildjailbreak`: https://huggingface.co/datasets/allenai/wildjailbreak
- Dataset `nvidia/Aegis-AI-Content-Safety-Dataset-2.0`: https://huggingface.co/datasets/nvidia/Aegis-AI-Content-Safety-Dataset-2.0
- Dataset `lmsys/toxic-chat`: https://huggingface.co/datasets/lmsys/toxic-chat
- Dataset `deepset/prompt-injections`: https://huggingface.co/datasets/deepset/prompt-injections
- Dataset `OpenSafetyLab/Salad-Data`: https://huggingface.co/datasets/OpenSafetyLab/Salad-Data
- Dataset `TrustAIRLab/in-the-wild-jailbreak-prompts`: https://huggingface.co/datasets/TrustAIRLab/in-the-wild-jailbreak-prompts
- Dataset `reshabhs/SPML_Chatbot_Prompt_Injection`: https://huggingface.co/datasets/reshabhs/SPML_Chatbot_Prompt_Injection
- Dataset `jackhhao/jailbreak-classification`: https://huggingface.co/datasets/jackhhao/jailbreak-classification
- Dataset `xTRam1/safe-guard-prompt-injection`: https://huggingface.co/datasets/xTRam1/safe-guard-prompt-injection
- Dataset `leolee99/NotInject`: https://huggingface.co/datasets/leolee99/NotInject
