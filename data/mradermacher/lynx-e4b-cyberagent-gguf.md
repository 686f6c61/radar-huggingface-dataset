# mradermacher/Lynx-E4B-CyberAgent-GGUF

## Resumen

Lynx-E4B-CyberAgent-GGUF es la version cuantizada en formato GGUF del modelo j4n4/Lynx-E4B-CyberAgent, un ajuste fino (LoRA) orientado a ciberseguridad, red-team, blue-team, pentesting y auditoria de seguridad. El modelo base declarado es Gemma 4 (etiqueta "gemma4" y "unsloth" en la model card), con aproximadamente 7.518 millones de parametros totales segun los pesos en safetensors del repositorio. La cuantizacion la realiza mradermacher, un autor habitual de conversiones GGUF de la comunidad.

El modelo esta disenado para tareas agenticas y de tool calling en el dominio de la seguridad informatica, e incluye las etiquetas "abliterated" y "uncensored", lo que indica que se ha aplicado una modificacion para reducir los rechazos del modelo ante peticiones sensibles. Esto lo hace relevante para equipos de seguridad que necesitan un asistente local capaz de razonar sobre tecnicas ofensivas y defensivas sin las restricciones habituales de los modelos alineados comercialmente.

La relevancia practica de esta ficha radica en que ofrece versiones GGUF ligeras (desde 4,5 GB en Q2_K hasta 8,1 GB en Q8_0) que permiten ejecutar un modelo especializado en ciberseguridad en hardware de consumo mediante llama.cpp u Ollama, algo imposible con modelos de mayor tamano. No se dispone de informacion publica sobre la longitud de contexto ni sobre los idiomas soportados mas alla del ingles declarado en la model card.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivado de Gemma 4, segun etiquetas de la model card) |
| Parametros totales | 7.518.069.290 (aprox. 7,5 B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | f16, Q8_0, Q6_K, Q5_K_M, Q5_K_S, Q4_K_M, Q4_K_S, IQ4_XS, Q3_K_L, Q3_K_M, Q3_K_S, Q2_K; ademas mmproj en Q8_0 y f16 |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

El modelo es un ajuste fino LoRA sobre una base Gemma 4, segun las etiquetas "gemma4", "unsloth" y "lora" de la model card. La arquitectura subyacente es un transformer decoder-only de aproximadamente 7,5 mil millones de parametros. El ajuste se ha realizado con los datasets Vyber07/cyber-security (contenido de ciberseguridad), cx-cmu/agent_trajectories (trayectorias de agentes) y NousResearch/hermes-function-calling-v1 (function calling), lo que explica su orientacion a tareas agenticas y de invocacion de herramientas.

La model card indica que el modelo es "abliterated" y "uncensored", una tecnica de modificacion de pesos que elimina la direccion de rechazo del modelo para reducir las negativas ante peticiones sensibles. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion exacta del dataset ni si se aplico RLHF o DPO adicional. Tampoco se detalla ninguna innovacion arquitectonica especifica mas alla de la base Gemma 4.

## Capacidades

- Generacion de texto y razonamiento en el dominio de ciberseguridad (red-team, blue-team, pentesting, auditoria).
- Soporte de tool calling y function calling, entrenado explicitamente con el dataset hermes-function-calling-v1.
- Capacidades agenticas y de razonamiento multi-paso, derivadas del dataset agent_trajectories.
- Capacidades multimodales: el repositorio incluye ficheros mmproj (Q8_0 y f16), lo que sugiere soporte de entrada de imagenes o vision, aunque no se detalla en la model card.
- Modo "uncensored"/"abliterated": menor tasa de rechazos ante peticiones de seguridad ofensiva.
- Idioma principal: ingles. No se declaran otros idiomas.

## Casos de uso

- Auditoria de seguridad automatizada: el modelo puede analizar configuraciones, codigo y politicas de seguridad e identificar debilidades, aprovechando su ajuste especifico en security-auditing y su soporte de tool calling para consultar sistemas externos.
- Asistente de pentesting en local: al ejecutarse con llama.cpp u Ollama en hardware de consumo, permite a un pentester consultar tecnicas, comandos y vectores de ataque sin enviar datos sensibles a la nube.
- Red-team asistido: genera hipotesis de ataque y planes de prueba para ejercicios de red-team, con la ventaja de ser "uncensored" y no bloquear peticiones legitimas de seguridad ofensiva.
- Automatizacion de respuesta a incidentes (blue-team): puede integrarse en pipelines agenticos que invoquen herramientas de SIEM o EDR mediante function calling para triage y clasificacion de alertas.
- Formacion y concienciacion: genera escenarios de phishing simulado y explicaciones de tecnicas de ataque para programas de formacion interna.
- Analisis de trayectorias de agentes: gracias al entrenamiento con agent_trajectories, puede evaluar y mejorar el comportamiento de agentes automatizados en entornos de seguridad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (incluye pesos y overhead de contexto): Q2_K ~4,5 GB; Q4_K_M ~5,4 GB; Q8_0 ~8,1 GB; f16 ~15,1 GB.
- Cabe en GPU de consumo: si, desde tarjetas con 6-8 GB de VRAM para cuantizaciones Q2_K a Q4_K_M (p. ej. RTX 3060, RTX 4060, RTX 2070). Q8_0 requiere ~10-12 GB (RTX 3080, RTX 4070 Ti). f16 requiere ~16-20 GB (RTX 4090, A100).
- GPU recomendadas para produccion: A100, H100 o L40S para f16 y Q8_0 con contexto largo; RTX 4090 para Q8_0.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, vLLM (solo con pesos safetensors del modelo base), TGI (modelo base). El formato GGUF esta pensado para llama.cpp y derivados.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Enfoque | Disponibilidad |
|---|---|---|---|---|---|
| Lynx-E4B-CyberAgent | ~7,5 B | no disponible | apache-2.0 | Ciberseguridad, agentico, uncensored | GGUF y safetensors |
| WhiteRabbitNeo (variantes) | ~7-13 B | no disponible | no disponible | Ciberseguridad ofensiva/defensiva | GGUF y safetensors |
| Dolphin (variantes) | ~7-70 B | no disponible | no disponible | Uncensored generalista | GGUF y safetensors |

No se dispone de datos de rendimiento comparativo en la informacion proporcionada. La comparativa se limita a categoria y disponibilidad.

## Limitaciones y advertencias

- Modelo "uncensored" y "abliterated": puede generar contenido ofensivo o peligroso sin filtros; requiere supervision humana y uso etico.
- Riesgo de alucinacion: como todo LLM, puede inventar comandos, CVE o tecnicas inexistentes; verificar siempre en produccion.
- Idioma: solo se declara ingles; el rendimiento en castellano no esta garantizado.
- Longitud de contexto no documentada: no se puede planificar su uso en tareas de contexto largo sin verificar empiricamente.
- Licencia apache-2.0 permite uso comercial, pero el modelo base Gemma 4 puede tener terminos adicionales que conviene revisar.
- Las cuantizaciones de baja calidad (Q2_K, Q3_K_S) degradan notablemente el rendimiento; para produccion se recomienda Q4_K_M o superior.
- No hay benchmarks publicados que respalden las capacidades declaradas.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mradermacher/Lynx-E4B-CyberAgent-GGUF
- Modelo base: https://huggingface.co/j4n4/Lynx-E4B-CyberAgent
- Cuantizaciones imatrix: https://huggingface.co/mradermacher/Lynx-E4B-CyberAgent-i1-GGUF
- Pagina de descargas del autor: https://hf.tst.eu/model#Lynx-E4B-CyberAgent-GGUF
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- FAQ y peticiones de cuantizacion: https://huggingface.co/mradermacher/model_requests
- Analisis de tipos de cuantizacion (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
