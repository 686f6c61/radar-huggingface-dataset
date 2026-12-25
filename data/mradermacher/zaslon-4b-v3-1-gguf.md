# mradermacher/Zaslon-4B-v3.1-GGUF

## Resumen

Zaslon-4B-v3.1-GGUF es la version cuantizada en formato GGUF del modelo Zaslon-4B-v3.1, desarrollado por EvaRnimtb y distribuida por el usuario mradermacher. Se trata de un modelo de 4.326.350.848 parametros especializado en seguridad de prompts, concretamente en la deteccion de inyeccion de prompt directa e indirecta, seguridad de agentes y funcionamiento como guardrail para entornos con Model Context Protocol (MCP). La model card lo etiqueta como "qwen3.5", lo que apunta a una base arquitectonica derivada de la familia Qwen.

El modelo se ofrece en 5 idiomas (ingles, frances, ruso, aleman y espanol) y esta pensado para integrarse en pipelines de agentes y sistemas conversacionales donde el filtrado de entradas maliciosas es critico. Su relevancia actual radica en la proliferacion de agentes conectados a herramientas externas, donde la inyeccion indirecta de prompts a traves de contenido recuperado supone un vector de ataque real.

La distribucion GGUF facilita el despliegue en entornos locales y servidores con llama.cpp, Ollama y otros motores compatibles, con cuantizaciones estaticas desde Q2_K (2,1 GB) hasta f16 (8,8 GB), ademas de un suplemento multimodal mmproj.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (etiquetado como qwen3.5 en la model card) |
| Parametros totales | 4.326.350.848 (aproximadamente 4,33 mil millones) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16; suplementos mmproj-Q8_0 y mmproj-f16 |
| Idiomas soportados | ingles, frances, ruso, aleman, espanol |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (cuantizado); modelo base en transformers/safetensors |

## Arquitectura y entrenamiento

La model card identifica el modelo base como EvaRnimtb/Zaslon-4B-v3.1 y lo etiqueta con "qwen3.5", lo que sugiere una arquitectura transformer derivada de Qwen. El modelo tiene 4.326.350.848 parametros. No se dispone en la informacion proporcionada de detalles sobre la longitud de contexto, la composicion del dataset de entrenamiento, el numero de tokens o la existencia de tecnicas de alineacion como RLHF o DPO.

Las etiquetas del modelo indican el uso de GRPO (Group Relative Policy Optimization) y RLVR (Reinforcement Learning with Verifiable Rewards), tecnicas habituales para el ajuste de modelos orientados a tareas verificables como la clasificacion segura de entradas. Tambien aparecen las etiquetas "vllm" y "unsloth", que apuntan a un entrenamiento optimizado con Unsloth y compatibilidad con vLLM. La model card de esta distribucion es una tarjeta de cuantizacion generada por mradermacher, por lo que no aporta informacion adicional sobre el proceso de entrenamiento.

## Capacidades

- Deteccion de inyeccion de prompt directa e indirecta, segun las etiquetas del modelo.
- Funcionamiento como guardrail de seguridad para entornos de agentes y MCP.
- Clasificacion y filtrado de entradas maliciosas en 5 idiomas (en, fr, ru, de, es).
- Soporte de conversacion multi-turno (etiqueta "conversational").
- Compatibilidad con endpoints y despliegue mediante vLLM y llama.cpp.
- Suplemento multimodal mmproj en el repositorio, lo que sugiere soporte opcional de entradas visuales (no se detalla en la informacion disponible).
- No se describe explicitamente soporte de tool calling generico, razonamiento matematico ni generacion de codigo fuera del contexto de seguridad.

## Casos de uso

- Filtrado de entradas en sistemas de atencion al cliente: antes de pasar un mensaje del usuario al LLM principal, Zaslon evalua si contiene intentos de inyeccion de prompt, protegiendo el pipeline multi-turno.
- Seguridad de agentes MCP: el modelo actua como guardrail sobre las respuestas de herramientas externas antes de que el agente las procese, mitigando inyeccion indirecta a traves de contenido recuperado.
- Proteccion de asistentes con acceso a documentacion: cuando un agente lee paginas web o PDFs, Zaslon clasifica el texto recuperado para detectar instrucciones encubiertas dirigidas al modelo.
- Moderacion de contenido en plataformas multilingues: con soporte para en, fr, ru, de y es, se puede usar como primera capa de moderacion en foros o chats con usuarios europeos.
- Auditoria de logs de conversaciones: procesar historicos para identificar intentos de manipulacion y generar alertas de seguridad en tiempo casi real.
- Despliegue local en estaciones de trabajo: gracias a que las cuantizaciones Q4_K_S (2,7 GB) y Q4_K_M (2,9 GB) caben en GPU de consumo, se puede ejecutar un guardrail en la propia maquina del desarrollador sin depender de la nube.
- Evaluacion automatica en pipelines de CI: integrar el modelo en pruebas que verifiquen que un conjunto de prompts maliciosos conocidos son bloqueados antes de desplegar un agente.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Cuantizacion Q2_K: 2,1 GB en disco; inferencia viable en GPU de 4 GB de VRAM con margen.
- Cuantizacion Q4_K_S (recomendada por el autor como "fast, recommended"): 2,7 GB, apta para GPU de consumo como RTX 3060 (12 GB), RTX 4060 Ti (16 GB) o RTX 4090 (24 GB).
- Cuantizacion Q4_K_M: 2,9 GB, recomendada igualmente por el autor.
- Cuantizacion Q8_0: 4,7 GB, requiere al menos 6-8 GB de VRAM para ejecucion comoda.
- Cuantizacion f16: 8,8 GB, considerada "overkill" por el autor; necesita GPU de gama alta (A100, H100, RTX 4090).
- Suplemento multimodal mmproj-Q8_0 (0,5 GB) o mmproj-f16 (0,8 GB) si se requiere la capacidad multimodal.
- Opciones de despliegue: llama.cpp (por el formato GGUF), Ollama, LM Studio y vLLM con soporte GGUF; el modelo base es compatible con transformers y vLLM.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Enfoque | Disponibilidad |
|---|---|---|---|---|---|
| Zaslon-4B-v3.1-GGUF | 4,33 B | no disponible | Apache-2.0 | Seguridad de prompts y guardrail MCP | GGUF cuantizado en HF |
| Zaslon-4B-v3.1 (base) | 4,33 B | no disponible | Apache-2.0 | Seguridad de prompts y guardrail MCP | infinity/infinity |
| Alternativas de guardrail de tamano similar | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone en la informacion proporcionada de datos de rendimiento ni de otros modelos comparables especificos para esta tarea.

## Limitaciones y advertencias

- Al tratarse de un modelo especializado en seguridad, su comportamiento fuera del dominio de guardrail puede ser limitado y no esta documentado.
- No se conoce la longitud maxima de contexto soportada, lo que puede afectar a la evaluacion de entradas muy largas.
- La model card de esta distribucion es una tarjeta de cuantizacion generada automaticamente; no incluye informacion sobre sesgos, datos de entrenamiento ni evaluaciones de robustez.
- Las cuantizaciones de baja precision (Q2_K, Q3_K_S) degradan la calidad y no se recomiendan para produccion en tareas criticas de seguridad.
- Riesgo de falsos positivos y falsos negativos en la deteccion de inyeccion de prompt; conviene combinarlo con reglas deterministas y evaluar sobre un conjunto propio antes de desplegarlo.
- Riesgo de alucinacion en las respuestas generadas fuera de la tarea de clasificacion; no esta pensado como generador general.
- Aunque la licencia es Apache-2.0, conviene revisar la licencia del modelo base (EvaRnimtb/Zaslon-4B-v3.1) y la procedencia de los datos de entrenamiento antes de uso comercial.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/Zaslon-4B-v3.1-GGUF
- Modelo base: https://huggingface.co/EvaRnimtb/Zaslon-4B-v3.1
- Pagina de descargas y vision general de cuantizaciones: https://hf.tst.eu/model#Zaslon-4B-v3.1-GGUF
- Guia de cuantizaciones de TheBloke: https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafica comparativa de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizaciones (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Solicitudes de cuantizacion: https://huggingface.co/mradermacher/model_requests
