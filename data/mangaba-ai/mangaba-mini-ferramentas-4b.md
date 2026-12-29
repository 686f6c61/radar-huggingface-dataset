# mangaba-ai/Mangaba-mini-Ferramentas-4B

## Resumen
Mangaba-mini Ferramentas 4B es un adaptador LoRA publicado por Mangaba AI sobre el modelo base Qwen/Qwen3.5-4B, orientado a tool calling y function calling en portugues (con soporte tambien de ingles). El modelo resuelve un problema muy concreto: elegir la funcion correcta en una llamada a herramienta y rellenar los argumentos con precision, una tarea critica para agentes que operan sobre APIs, bases de datos o funciones internas.

El adaptador se entrena mediante SFT con LoRA (rango 16, alpha 32, learning rate 1e-4, una epoca, 388 pasos) sobre 6.224 ejemplos de entrenamiento y 300 de test procedentes de la coleccion publica Hermes function-calling (Apache-2.0). El modelo base Qwen/Qwen3.5-4B aporta una ventana de contexto y arquitectura que no se detallan en la model card, pero el adaptador anade como especialidad la llamada a herramientas en portugues e ingles.

La relevancia actual radica en que Mangaba AI es una empresa brasilena que apuesta por modelos propios ejecutados on-premises en datacenters de Brasil, y este adaptador ocupa el nicho de agentes y llamada de herramientas en lengua portuguesa con licencia Apache-2.0. El adaptador ocupa 0.1 GB en el repositorio, lo que facilita su despliegue combinado con el modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA sobre transformador (base Qwen/Qwen3.5-4B) |
| Parametros totales | No disponible (adaptador LoRA de 0.1 GB; parametros del base no disponibles) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Portugues (pt) e ingles (en); etiquetas de la model card incluyen pt-br |
| Licencia | Apache-2.0 |
| Formato de pesos | Safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento
El modelo es un adaptador LoRA (Low-Rank Adaptation) de rango 16 y alpha 32 sobre el modelo base Qwen/Qwen3.5-4B. El entrenamiento se realizo mediante Supervised Fine-Tuning (SFT) con una tasa de aprendizaje de 1e-4, una sola epoca y 388 pasos, ejecutado en dos GPUs NVIDIA L40S en Brasil.

El conjunto de datos proviene de la coleccion publica Hermes function-calling (licencia Apache-2.0), con 6.224 ejemplos de entrenamiento y 300 de test, y sin datos de clientes. La model card reporta una mejora en la tarea de llamada a herramientas: sobre 100 casos, la identificacion del nombre de la funcion correcta sube del 92% en el modelo original al 98% con el adaptador, y la llamada exacta (nombre y argumentos correctos) sube del 74% al 79%. No se documentan tecnicas adicionales como RLHF, DPO o decodificacion especulativa.

## Capacidades
- Generacion de texto conversacional en portugues e ingles.
- Tool calling y function calling: seleccion de la funcion correcta a partir de un conjunto de herramientas y generacion de argumentos estructurados.
- Razonamiento orientado a agentes y ejecucion de pasos multiples en flujos de herramienta.
- Estandarizacion de llamadas a funciones para integracion en pipelines de agentes.
- Capacidad base de generacion de texto heredada del modelo Qwen3.5-4B (razonamiento y codigo no evaluados en la informacion disponible).
- No se documentan capacidades de vision, audio ni modo de razonamiento explicito (etiquetas think) en la informacion disponible.

## Casos de uso
- Agente conversacional para atencion al cliente en portugues: el modelo transforma peticiones en llamadas a funciones internas (consultar pedidos, abrir incidencias, consultar estado), aprovechando el ajuste para reducir errores en el nombre de la funcion y en los argumentos.
- Orquestacion de flujos agente-herramienta en APIs REST: dado un catalogo de funciones en formato JSON, el modelo selecciona la herramienta y genera sus parametros, integrándose en frameworks como LangChain o similares.
- Automatizacion de back-office en empresas brasilenas: con despliegue on-premises en datacenter Brasil, encaja en escenarios de datos sensibles donde no se puede llamar a servicios externos.
- Generacion de argumentos para bases de datos o consultas estructuradas: el modelo rellena campos de una llamada a funcion que después ejecuta un backend con validacion adicional.
- Asistente interno de TI para soporte de aplicaciones: traduce solicitudes en lenguaje natural a invocaciones de las funciones del sistema de tickets o de aprovisionamiento.
- Evaluacion comparativa de tool calling en portugues: el modelo puede usarse como referencia para medir la mejora frente al base Qwen3.5-4B en tareas de function calling en pt-br, usando los 300 casos de test.
- Sistemas de agentes multi-paso donde se encadenan varias llamadas: el adaptador facilita el encadenamiento correcto de herramientas en pipelines automatizados.

## Benchmarks y rendimiento

| Caso | Modelo original (Qwen3.5-4B) | Mangaba-mini Ferramentas 4B |
|---|---|---|
| Nombre de funcion correcto | 92% (92/100) | 98% (98/100) |
| Llamada exacta (nombre + argumentos) | 74% (74/100) | 79% (79/100) |

Los resultados proceden de 100 casos de evaluacion reportados en la model card. No se publican resultados de benchmarks estandar como MMLU, HumanEval o GSM8K en la informacion disponible.

## Requisitos de hardware
- No se detallan requisitos de VRAM ni cuantizaciones en la informacion disponible.
- El adaptador LoRA pesa 0.1 GB; debe combinarse con el modelo base Qwen/Qwen3.5-4B, cuyos requisitos de memoria dependen del formato y de la cuantizacion elegida (no detallados).
- El entrenamiento se realizo en 2 GPUs NVIDIA L40S; para inferencia se espera que un modelo base de 4B en precision reducida encaje en GPUs de consumo (por ejemplo, RTX 4090 o inferiores con cuantizacion), aunque no hay datos oficiales que lo confirmen.
- Opciones de despliegue: al ser adaptador PEFT sobre un base de Hugging Face, puede cargarse con peft/transformers; no se documentan soporte para vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tool calling | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Mangaba-mini Ferramentas 4B | Adaptador LoRA sobre base 4B | No disponible | 98% nombre / 79% exacta (100 casos) | Apache-2.0 | Hugging Face (73 descargas) |
| Qwen/Qwen3.5-4B (base) | 4B | No disponible | 92% nombre / 74% exacta (mismos 100 casos) | Apache-2.0 | Hugging Face |
| Otros modelos de function calling en pt | No disponible | No disponible | No disponible | No disponible | No disponible |

La alternativa directa es el modelo base sin ajustar, que obtiene valores inferiores en los casos evaluados. No se dispone de informacion de otros adaptadores o modelos comparables de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias
- Solo se han medido casos de evaluacion (100) sobre un dataset concreto; el rendimiento en dominio real de cliente puede diferir.
- La model card no documenta sesgos; al estar entrenado sobre Hermes function-calling y en pt/pt-br, pueden existir sesgos linguisticos y de cobertura de herramientas.
- Riesgo de alucinacion en argumentos cuando el esquema de funcion no esta bien especificado; recomienda validacion posterior de la llamada.
- No se documenta la longitud de contexto del base, limita el uso con historiales muy largos.
- La licencia Apache-2.0 del adaptador es permisiva, pero el uso comercial debe cumplir tambien la licencia del modelo base Qwen/Qwen3.5-4B.
- El modelo es un adaptador LoRA: requiere cargar el base y fusionar el adaptador; no es un modelo independiente para llama.cpp/Ollama sin conversion previa.
- La propiedad intelectual del ajuste y del card pertenece a Mangaba AI (operada por Mangaba AI Tecnologia Ltda), lo que puede afectar a reclamaciones de atribucion.
- No se garantiza soporte de modo thinking ni de etiquetas think; no se menciona en la informacion disponible.

## Enlaces
- Hugging Face: https://huggingface.co/mangaba-ai/Mangaba-mini-Ferramentas-4B
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Coleccion de agentes y llamada de herramientas: https://huggingface.co/collections/mangaba-ai/mangaba-ai-agentes-e-chamada-de-ferramentas-6b0c19ce2cbcb3cea9a42efc
- Articulo tecnico: https://mangaba.ia.br/artigos/ajuste-chamada-de-ferramentas.html
- Web de Mangaba AI: https://mangaba.ia.br
- Repositorio de modelos: https://huggingface.co/mangaba-ai
- Dataset de referencia: coleccion publica Hermes function-calling (Apache-2.0), sin URL especifica en la informacion disponible.
