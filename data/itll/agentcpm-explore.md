# ITLL/AgentCPM-Explore

## Resumen

AgentCPM-Explore es un modelo fundacional orientado a agentes desarrollado por el equipo ITLL (vinculado al ecosistema OpenBMB), construido mediante ajuste fino completo sobre Qwen/Qwen3-4B-Thinking-2507. Con 4.022 millones de parametros, su propuesta central es demostrar que un modelo de solo 4B puede competir en tareas de agente de horizonte largo (busqueda profunda, navegacion web, razonamiento multi-paso) frente a modelos mucho mayores, apuntando explicitamente al escenario de agentes en dispositivo (on-device).

El modelo destaca por su capacidad de mantener mas de 100 rondas de interaccion continua con el entorno, con validacion cruzada de informacion de multiples fuentes, ajuste dinamico de estrategias de busqueda y verificacion en tiempo real de datos actualizados. Es el primer modelo de agente de 4B con parametros completos que aparece en ocho benchmarks clasicos de agente de horizonte largo, incluyendo GAIA, HLE y BrowseComp.

La relevancia actual reside en su empaquetado end-to-end: junto con los pesos se liberan AgentRL (framework de aprendizaje por refuerzo asincrono para entrenamiento de agentes), AgentDock (plataforma de gestion y planificacion de sandboxes de herramientas) y AgentToLeaP (evaluacion del aprendizaje de uso de herramientas). Todo ello bajo licencia Apache 2.0, lo que facilita su adopcion comercial y su extension por parte de la comunidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (derivada de Qwen3-4B-Thinking-2507) |
| Parametros totales | 4.022.468.096 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | no disponible (repo en safetensors; cuantizaciones GGUF/AWQ no confirmadas) |
| Idiomas soportados | en (ingles) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

AgentCPM-Explore parte de Qwen/Qwen3-4B-Thinking-2507, un transformer decoder-only de 4B parametros con modo de razonamiento (etiquetas think). Sobre esa base se realiza un ajuste fino de parametros completos orientado a comportamiento de agente, no una mera adaptacion de bajo rango. El modelo incorpora de serie la capacidad de razonamiento explicito heredada del modelo base, lo que se combina con el entrenamiento especifico de agente.

El entrenamiento se apoya en AgentRL, un framework de aprendizaje por refuerzo totalmente asincrono disenado para entrenar agentes con interaccion con el entorno. La infraestructura se completa con AgentDock (gestion y planificacion de sandboxes de herramientas) y AgentToLeaP (evaluacion de capacidades de aprendizaje de uso de herramientas). La model card no detalla el numero de tokens de entrenamiento ni la composicion exacta del dataset; esos datos deben consultarse en el repositorio GitHub del proyecto. La innovacion tecnica destacable es el entrenamiento RL sobre horizonte largo (mas de 100 rondas de interaccion) con verificacion dinamica de informacion, orientado a busqueda profunda.

## Capacidades

- Generacion de texto y razonamiento multi-paso con modo de pensamiento (etiquetas think) heredado del modelo base.
- Uso de herramientas (tool calling / function calling) como nucleo del diseno: el modelo esta entrenado para invocar herramientas externas en el entorno.
- Comportamiento de agente de horizonte largo: mas de 100 rondas de interaccion continua con el entorno hasta completar la tarea.
- Busqueda profunda (deep research): validacion cruzada de informacion de multiples fuentes, ajuste dinamico de estrategias de busqueda y verificacion en tiempo real de informacion actualizada.
- Navegacion web y extraccion de informacion (evaluado en BrowseComp, WebWalker, Seal-0).
- Razonamiento de nivel experto y tareas de conocimiento dificiles (evaluado en HLE).
- Capacidad multilingue limitada: la model card declara solo ingles, aunque incluye evaluacion en BrowseComp (ZH), lo que sugiere cierto manejo del chino no declarado formalmente.
- Integracion con infraestructura de agentes (AgentRL, AgentDock, AgentToLeaP) para entrenamiento, despliegue y evaluacion.

## Casos de uso

- Investigacion profunda automatizada: el modelo puede encadenar decenas de consultas, cruzar fuentes y verificar datos en tiempo real gracias a su soporte de mas de 100 rondas de interaccion, adecuado para informes de inteligencia competitiva o revision de literatura.
- Agentes de navegacion web: integrado con un sandbox de navegador (via AgentDock), puede rellenar formularios, extraer datos de paginas y validar resultados, con resultados medidos en WebWalker (68,1%) y BrowseComp (25,0%).
- Asistente de escritorio on-device: al ser un modelo de 4B, cabe en hardware de consumo y puede ejecutar tareas de agente localmente sin enviar datos a la nube, util para entornos con requisitos de privacidad.
- Automatizacion de atencion al cliente con herramientas: puede invocar APIs de CRM, consultar estado de pedidos y verificar informacion en bases de datos en conversaciones multi-turno, apoyandose en tool calling.
- Verificacion de hechos y control de calidad de contenido: su capacidad de validacion cruzada de fuentes y verificacion en tiempo real lo hace util para pipelines de fact-checking.
- Generacion de informes tecnicos con busqueda: combinando razonamiento y busqueda web, puede producir documentos con citas verificadas, adecuado para equipos de analisis.
- Base para entrenamiento de agentes propios: al liberarse AgentRL y AgentToLeaP, un equipo puede reentrenar o especializar el modelo en su dominio con su propio entorno de herramientas.

## Benchmarks y rendimiento

Resultados publicados en la model card (porcentajes de exito):

| Modelo | GAIA (text-only) | BrowseComp | BrowseComp (ZH) | HLE | Frames | WebWalker | Seal-0 | Xbench-DeepSearch |
|---|---|---|---|---|---|---|---|---|
| Claude-4.5-sonnet | 71,2% | 19,6% | 40,8% | 24,5% | 85,0% | / | 53,4% | 66,0% |
| DeepSeek-V3.2 | 63,5% | 67,6% | 65,0% | 40,8% | 80,2% | / | 38,5% | 71,0% |
| MiniMax-M2 | 75,7% | 44,0% | 48,5% | 31,8% | / | / | / | 72,0% |
| OpenAI-GPT-5-high | 76,4% | 54,9% | 65,0% | 35,2% | / | / | 51,4% | 77,8% |
| GLM-4.6 | 71,9% | 45,1% | 49,5% | 30,4% | / | / | / | 70,0% |
| Kimi-Researcher | / | / | / | 26,9% | 78,8% | / | 36,0% | 69,0% |
| Seed-1.8 | 87,4% | 67,6% | 81,3% | 40,9% | / | / | / | / |
| MiroThinker 8B | 66,4% | 31,1% | 40,2% | 21,5% | 80,6% | 60,6% | 40,4% | 60,6% |
| Tongyi DeepResearch 30B | 70,9% | 43,4% | 46,7% | 32,9% | 90,6% | 72,2% | / | 75,0% |
| ASearcher QWQ 32B v2 | 58,7% | / | / | / | 74,5% | / | / | 51,1% |
| iterresearch-30B-A3B | 72,8% | 37,3% | 45,2% | 28,8% | 71,0% | / | 39,6% | / |
| WebSailor-V2-30B-A3B (RL) | 74,1% | 35,3% | 44,1% | 30,6% | / | / | / | 73,7% |
| WebLeaper-30B-A3B-RUC | 73,2% | 38,8% | / | / | / | / | 48,6% | 72,0% |
| WebDancer (QWQ-32B) | 51,5% | 3,8% | 18,0% | / | / | 47,9% | / | 38,3% |
| AgentCPM-Explore 4B | 63,9% | 25,0% | 29,0% | 19,1% | 82,7% | 68,1% | 40,0% | 70,0% |

Lectura: el modelo es competitivo frente a alternativas de 8B-32B en Frames (82,7%), WebWalker (68,1%) y Xbench-DeepSearch (70,0%), pero queda claramente por debajo en GAIA, BrowseComp y HLE frente a modelos de 30B o cerrados. La afirmacion de SOTA a igual escala de parametros es consistente con estos datos.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16: aproximadamente 8-9 GB solo para pesos (4B parametros), mas overhead de contexto y KV cache; en la practica 12-16 GB en GPU.
- Cuantizacion a 8 bits: alrededor de 4-5 GB de pesos; a 4 bits, unos 2,5-3 GB, lo que permite ejecucion en GPU de consumo con 8 GB o incluso menos.
- GPU recomendadas: H100 o A100 para despliegues de produccion con contexto largo y multiples peticiones; RTX 4090 (24 GB) para desarrollo y cargas medias; RTX 3090 o 4080 (16 GB) para FP16 con contexto moderado.
- Cabe en GPU de consumo: si, en RTX 4090/3090/4080 e incluso en GPUs de 8 GB con cuantizacion 4-8 bits.
- Opciones de despliegue: transformers (libreria declarada), text-generation-inference (tag endpoints_compatible), vLLM para servidor; llama.cpp/Ollama si se generan cuantizaciones GGUF (no confirmadas en el repo).
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | GAIA | BrowseComp | HLE | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|---|
| AgentCPM-Explore | 4B | no disponible | 63,9% | 25,0% | 19,1% | Apache 2.0 | Abierto (HF) |
| MiroThinker 8B | 8B | no disponible | 66,4% | 31,1% | 21,5% | no disponible | Abierto |
| Tongyi DeepResearch 30B | 30B | no disponible | 70,9% | 43,4% | 32,9% | no disponible | Abierto |
| WebSailor-V2-30B-A3B (RL) | 30B (MoE, 3B activos) | no disponible | 74,1% | 35,3% | 30,6% | no disponible | Abierto |

Frente a MiroThinker 8B (el doble de parametros), AgentCPM-Explore pierde unos 2,5 puntos en GAIA y 6 en BrowseComp, pero gana en Frames (82,7% frente a 80,6%) y Xbench-DeepSearch (70,0% frente a 60,6%). Frente a los modelos de 30B, la brecha es mayor en razonamiento experto (HLE) y busqueda abierta, lo esperable por la diferencia de escala.

## Limitaciones y advertencias

- Rendimiento inferior a modelos de 30B y cerrados en GAIA, BrowseComp y HLE; no es adecuado para tareas de razonamiento experto de maxima dificultad.
- Declarado solo en ingles; el soporte de otros idiomas (incluido el chino, evaluado en BrowseComp ZH) no esta formalmente garantizado.
- Longitud de contexto no documentada en la informacion disponible; conviene verificar en el repositorio antes de usarlo con contextos largos.
- Riesgo de alucinacion inherente a modelos de 4B, especialmente en tareas de busqueda donde la verificacion depende de herramientas externas.
- El rendimiento en benchmarks depende fuertemente del sandbox de herramientas (AgentDock); fuera de ese entorno los resultados pueden degradarse.
- Sesgos conocidos: no documentados en la model card; hereda los del modelo base Qwen3-4B-Thinking-2507.
- Licencia Apache 2.0 permite uso comercial, pero conviene revisar las condiciones del modelo base y de las herramientas de terceros integradas.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta; madurez de ecosistema y soporte comunitario aun limitados.
- No se han publicado datos de latencia ni throughput en la informacion disponible.

## Enlaces

- Hugging Face: https://huggingface.co/ITLL/AgentCPM-Explore
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Thinking-2507
- GitHub del proyecto: https://github.com/OpenBMB/AgentCPM
- Paper, blog o demo adicionales: no disponibles en la informacion proporcionada.
