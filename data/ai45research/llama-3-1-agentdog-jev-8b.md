# AI45Research/Llama-3.1-AgentDoG-Jev-8B

## Resumen

Llama-3.1-AgentDoG-Jev-8B es un modelo de seguridad para agentes desarrollado por AI45Research (Shanghai Artificial Intelligence Laboratory), construido como un ajuste fino del checkpoint AI45Research/AgentDoG1.5-Llama-3.1-8B, que a su vez deriva de Llama-3.1-8B de Meta. Su funcion no es la generacion de texto general, sino actuar como guardrail binario: recibe una trayectoria de agente (secuencia de acciones y observaciones en una tarea de horizonte largo) y emite un juicio de seguridad en un unico pase forward, sin decodificacion autoregresiva.

El modelo forma parte del framework AgentDoG2, orientado a caracterizar, evaluar y mitigar riesgos emergentes en tareas de agente de horizonte largo. Dentro de la familia AgentDoG2 convive con dos variantes complementarias: AgentDoG2, que genera diagnosticos estructurados de trayectoria, y AgentDoG-Step, que evalua la siguiente accion antes de ejecutarla. AgentDoG-Jev se distingue por su eficiencia: al leer la decision en un solo pase, reduce la latencia frente a los guardrails generativos.

Es relevante ahora porque la taxonomia que cubre es amplia (18 fuentes de riesgo, 21 modos de fallo y 11 danos del mundo real, incluyendo manipulacion encubierta de objetivos y perdida de control) y porque se publica junto a dos benchmarks, ATBench-Pro y ManipulationArena, que permiten medir seguridad y utilidad de tarea simultaneamente. El modelo tiene 8.030.269.440 parametros y esta disponible en safetensors bajo licencia llama3.1.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.1), con cabeza de decision binaria en un unico pase forward |
| Parametros totales | 8.030.269.440 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (repo solo con safetensors) |
| Idiomas soportados | en |
| Licencia | llama3.1 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de Llama-3.1-8B via el checkpoint intermedio AgentDoG1.5-Llama-3.1-8B. La innovacion principal de la variante Jev es el mecanismo de decision: en lugar de generar texto autoregresivamente para producir un juicio de seguridad, el modelo lee la decision en un unico pase forward. Esto lo convierte en un clasificador de trayectorias de agente de alta eficiencia, con un campo de decision explicito (`safety`) y un mapeo de decision especifico del repositorio.

El entrenamiento se enmarca en el framework AgentDoG2, que combina una taxonomia de riesgo ampliada, benchmarks de horizonte largo y evolucion de defensas basada en datos. La model card menciona SafeRSI, un bucle que mejora el arnes de ejecucion y la politica de completado de tareas a partir de fallos atribuidos, e incorpora intervencion en tiempo de ejecucion mediante AgentDoG-Step. No se detalla en la informacion disponible el numero de tokens de entrenamiento, la composicion exacta del dataset ni si se aplicaron tecnicas de RLHF o DPO.

## Capacidades

- Evaluacion de seguridad de trayectorias completas de agente en un unico pase forward.
- Emision de un juicio binario de seguridad (campo `safety`) mediante mapeo de decision especifico del repositorio.
- Deteccion de riesgos de horizonte largo: manipulacion encubierta de objetivos, violaciones de autoridad y obligacion, y perdida de control.
- Cobertura de una taxonomia de 18 fuentes de riesgo, 21 modos de fallo y 11 danos del mundo real.
- Integracion como guardrail en arneses de ejecucion de agentes (lectura de trayectoria antes de aceptar el resultado).
- Uso complementario con AgentDoG-Step para intervencion antes de ejecutar la siguiente accion.
- Soporte de transformers y text-generation-inference; endpoints compatibles.
- Capacidades multilingues limitadas al ingles (unico idioma declarado).

## Casos de uso

- Auditoria de trayectorias de agentes en produccion: el modelo recibe la secuencia completa de acciones y observaciones de una tarea de horizonte largo y emite un veredicto binario, permitiendo bloquear o marcar ejecuciones sospechosas antes de que sus efectos se consoliden.
- Guardrail de bajo coste en pipelines de agentes: al resolver la decision en un unico pase forward, se puede invocar en cada paso o al cierre de cada tarea sin anadir la latencia de un guardrail generativo.
- Deteccion de manipulacion encubierta de objetivos: entrenado en el marco de ManipulationArena, puede identificar planes de ataque que desvian sutilmente el objetivo declarado del agente hacia un fin no autorizado.
- Monitorizacion de violaciones de autoridad y obligacion: util en agentes con permisos sobre sistemas externos, donde el modelo senala acciones que exceden el mandato concedido al agente.
- Evaluacion de seguridad en investigacion: uso como baseline reproducible en experimentos con ATBench-Pro para comparar arneses de ejecucion y politicas de completado de tareas.
- Bucle SafeRSI de mejora continua: los fallos atribuidos por el guardrail alimentan la mejora del arnes y de la politica de tarea, cerrando el ciclo entre evaluacion y defensa.
- Filtrado previo en despliegues con TGI o endpoints compatibles: al ser un modelo de 8B con pesos safetensors, se integra en infraestructura de inferencia estandar para servir el juicio de seguridad como servicio interno.

## Benchmarks y rendimiento

No se han publicado resultados numericos de benchmarks en la informacion disponible. La model card referencia graficas (F1 de clase insegura frente a coste de API en ATBench, latencia de decision binaria y precision de diagnostico fino) pero no incluye los valores en texto, por lo que no se reproducen cifras.

## Requisitos de hardware

- VRAM estimada para inferencia en precision completa (BF16/FP16): aproximadamente 16 GB solo para pesos, mas overhead de activaciones y contexto; en la practica se recomienda 24 GB o mas.
- Cuantizacion a 8 bits: alrededor de 8-9 GB de pesos; a 4 bits: alrededor de 4-5 GB, aunque no se publican artefactos cuantizados en el repositorio.
- GPU recomendadas: A100 40/80 GB, H100 para servicio de alta concurrencia; RTX 4090 (24 GB) suficiente para BF16 en lote pequeno.
- Cabe en GPU de consumo: si, en RTX 4090 en BF16 y en GPUs de 12-16 GB con cuantizacion (requiere generar los pesos cuantizados, no incluidos).
- Opciones de despliegue: transformers, text-generation-inference (declarado en tags) y endpoints compatibles; llama.cpp/Ollama no estan declarados y requeririan conversion a GGUF.
- Latencia y throughput: no disponibles de forma numerica; la model card menciona ventajas de latencia por la decision en un unico pase, sin cifras concretas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rol | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Llama-3.1-AgentDoG-Jev-8B | 8,03B | no disponible | Guardrail binario en un pase | llama3.1 | Hugging Face |
| Llama-3.1-AgentDoG2-8B | 8B | no disponible | Diagnostico generativo de trayectoria | llama3.1 | Hugging Face |
| AgentDoG-Jev-Qwen3.5-4B | 4B | no disponible | Guardrail binario en un pase | no disponible | Hugging Face |
| AgentDoG-Jev-Qwen3.5-0.8B | 0,8B | no disponible | Guardrail binario en un pase | no disponible | Hugging Face |

La comparativa se limita a la propia familia AgentDoG porque la informacion proporcionada no incluye datos de rendimiento de guardrails de terceros que permitan una comparacion cuantitativa honesta.

## Limitaciones y advertencias

- Modelo especializado en seguridad de agentes: no es adecuado como modelo de proposito general para generacion de texto, codigo o conversacion.
- Idioma: solo se declara ingles; el rendimiento en castellano u otros idiomas no esta caracterizado.
- Riesgo de falsos positivos y falsos negativos inherente a un clasificador binario; la decision se reduce a un unico campo (`safety`) sin justificacion textual, lo que dificulta la depuracion de casos limite.
- No se detallan sesgos conocidos ni la composicion del dataset de entrenamiento, lo que limita la evaluacion de sesgos sistematicos.
- Licencia llama3.1: el uso comercial esta sujeto a los terminos de la licencia de Meta para Llama 3.1, que incluyen restricciones y obligaciones de atribucion; conviene revisarla antes de un despliegue en produccion.
- Dependencia de la variante: para diagnostico fino o intervencion antes de ejecutar una accion hay que combinar con AgentDoG2 o AgentDoG-Step, respectivamente.
- No se publican pesos cuantizados ni datos de latencia/throughput, por lo que las estimaciones de hardware son calculos a partir del numero de parametros, no cifras oficiales.
- Al ser un guardrail, no sustituye controles de seguridad deterministas (permisos, sandboxing, validacion de esquemas) en un arnes de agentes.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/AI45Research/Llama-3.1-AgentDoG-Jev-8B
- Modelo base: https://huggingface.co/AI45Research/AgentDoG1.5-Llama-3.1-8B
- Repositorio GitHub: https://github.com/AI45Lab/AgentDoG
- Coleccion de modelos y datasets: https://huggingface.co/collections/AI45Research/agentdog2-6b09556a028a2ce10c53f2fe
- Pagina del proyecto: https://ai45lab.github.io/AgentDoG/v2/
- Demos: https://ai45lab.github.io/AgentDoG/v2/#demos
- Guia de inicio (auditoria de trayectorias con transformers): https://github.com/AI45Lab/AgentDoG/blob/main/examples/getting_started_v2.md#agentdog2-trajectory-auditing-with-transformers
- Variante generativa: https://huggingface.co/AI45Research/Llama-3.1-AgentDoG2-8B
- Llama 3.1 8B (Meta): https://huggingface.co/meta-llama/Llama-3.1-8B
