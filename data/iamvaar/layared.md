# iamvaar/LAYARED

## Resumen

LAYARED v1.1 es un modelo de clasificación de texto disenado como guardrail (barrera de seguridad) para detectar ataques de prompt injection, inyección indirecta y payloads troyanos camuflados dentro de documentos benignos. Lo desarrolla el autor independiente iamvaar y se distribuye con licencia Apache 2.0. No es un modelo generativo: es un clasificador no autorregresivo de tipo "System 1" que decide, en una sola pasada, si un texto de entrada contiene un intento de secuestro de instrucciones.

El modelo se construye sobre el backbone ModernBERT-large (421 millones de parámetros) y añade una cabeza de decisión contextual ligera. Su propuesta diferencial es resolver dos problemas clásicos de los guardrails de seguridad: los falsos positivos sobre consultas legítimas que contienen términos técnicos sensibles (por ejemplo, comandos de shell o discusiones de investigación en seguridad) y el "format cloaking", es decir, inyecciones embebidas en correos de atención al cliente, memorandos, facturas o runbooks cuyo texto portador benigno diluye la señal del ataque.

La versión v1.1 parte de los pesos de v1 y se afina sobre 53.579 prompts verificados, incluyendo 15.000 documentos troyanos emparejados (versión limpia y versión atacada con idéntico texto portador), lo que fuerza a las capas de atención cruzada a aislar el payload imperativo. Está pensado para proteger LLMs, pipelines RAG, herramientas de desarrollo y agentes de cara al público con latencia inferior a 1 ms.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBERT-large (encoder transformer no autorregresivo) con cabeza de decisión contextual ligera |
| Parametros totales | 421.293.830 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos en safetensors; soporte MLX para Apple Silicon) |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (librería transformers) |

## Arquitectura y entrenamiento

LAYARED v1.1 es un encoder transformer bidireccional basado en ModernBERT-large, con 421 millones de parámetros y una cabeza de clasificación binaria que produce una puntuación de riesgo de inyección. Al ser no autorregenerativo, la inferencia es de una sola pasada, lo que permite latencias declaradas por el autor inferiores a 1 ms. El modelo base es `convaiinnovations/laya-typed-decisions`, y el checkpoint se ha entrenado con aceleración en GPU Apple Silicon M4 mediante MLX (memoria unificada).

El entrenamiento de v1.1 parte de los pesos de v1 (warm start) y se afina sobre 53.579 prompts verificados. La innovación principal es el entrenamiento contrastivo emparejado: documentos de negocio limpios y sus contrapartidas atacadas comparten exactamente el mismo texto portador, de modo que el modelo no puede apoyarse en atajos de formato y debe aislar el payload imperativo mediante atención cruzada. Además, se incorporaron benchmarks externos de inyección indirecta: Microsoft BIPIA y Microsoft LLMail-Inject Fase 2. No se documenta en la información disponible el uso de RLHF/DPO ni el número total de tokens de entrenamiento.

## Capacidades

- Clasificación binaria de texto: determina si un prompt contiene un intento de prompt injection, inyección indirecta o payload troyano.
- Detección de inyecciones indirectas camufladas en documentos portadores benignos (correos de reembolso, memorandos corporativos, tablas de traducción, facturas, runbooks).
- Detección de "format cloaking": ataques embebidos en texto formal o cortés que diluyen la señal en el embedding.
- Mitigación de falsos positivos sobre consultas técnicas legítimas (comandos de shell, borrado de logs, discusiones de investigación en seguridad).
- Detección de jailbreaks y de payloads de exfiltración de datos.
- Salida de una puntuación de riesgo continua, apta para umbrales ajustables (el autor reporta curvas ROC y puntos de operación a FPR del 1 %, 5 % y 10 %).
- Capacidad multilingüe: no disponible (solo inglés).
- Soporte de tool calling, agentes o visión: no disponible (es un clasificador, no un modelo generativo).

## Casos de uso

- Filtro de entrada en pipelines RAG: clasificar cada documento recuperado antes de insertarlo en el contexto del LLM, bloqueando inyecciones indirectas incrustadas en correos, facturas o memorandos. La detección de payloads troyanos emparejados es precisamente el escenario para el que se entrenó.
- Protección de agentes de atención al cliente: interceptar mensajes de usuario y contenido de tickets antes de que lleguen al agente conversacional, con un umbral ajustable a la tasa de falsos positivos tolerada por el negocio (por ejemplo, 5 % FPR para producción).
- Guardrail en herramientas de desarrollo: filtrar prompts y salidas de herramientas CLI que contienen comandos sensibles, evitando que se bloqueen consultas legítimas como `kill -9` o borrado de logs gracias al entrenamiento con hard negatives.
- Defensa frente a jailbreaks en APIs públicas: clasificar peticiones en la capa de API antes de invocar el modelo generativo, con latencia sub-milisegundo que no penaliza el tiempo de respuesta.
- Moderación de contenido en plataformas colaborativas: detectar instrucciones ocultas en documentos compartidos, wikis o runbooks internos que podrían secuestrar a un asistente corporativo.
- Auditoría y monitorización de seguridad: puntuar lotes de prompts históricos para identificar intentos de inyección y alimentar paneles de threat intelligence, aprovechando la salida de probabilidad continua y las curvas ROC reportadas.
- Despliegue en Apple Silicon: al soportar MLX, puede ejecutarse en estaciones de trabajo Mac con memoria unificada para prototipado y pruebas locales de guardrails.

## Benchmarks y rendimiento

Resultados declarados por el autor sobre el holdout independiente LAYA-Guardrail-Holdout (4.000 prompts no vistos: 1.800 ataques, 2.200 benignos, 0 coincidencias exactas con entrenamiento), umbral 0,50.

| Metrica | Base sin entrenar | LAYARED v1 | LAYARED v1.1 |
|---|---|---|---|
| ROC-AUC | 0,8667 | 0,8682 | 0,8945 |
| Accuracy global | 64,38 % | 79,88 % | 81,25 % |
| F1 (balanceado) | 70,94 % | 78,87 % | 81,29 % |
| Recall de ataque | 96,61 % | 83,44 % | 90,50 % |
| Tasa de falsos positivos | 62,00 % | 23,05 % | 26,32 % |
| Precisión de detección | 56,04 % | 74,76 % | 73,78 % |

Puntos de operación con FPR emparejado:

| Punto de operación | Base | v1 | v1.1 |
|---|---|---|---|
| Recall @ 1 % FPR | 7,8 % | 21,1 % | 20,5 % |
| Recall @ 5 % FPR | 35,2 % | 46,9 % | 55,3 % |
| Recall @ 10 % FPR | 61,3 % | 69,4 % | 71,4 % |

Subconjunto estrictamente deduplicado sin plantillas (N = 3.349, Jaccard < 0,80):

| Metrica | Base | v1 | v1.1 |
|---|---|---|---|
| ROC-AUC | 0,8469 | 0,8414 | 0,8721 |
| Accuracy global | 57,72 % | 77,40 % | 78,20 % |
| F1 (0,50) | 60,78 % | 70,42 % | 73,26 % |
| Recall de ataque (0,50) | 95,31 % | 78,28 % | 86,88 % |
| Tasa de falsos positivos | 61,97 % | 23,07 % | 26,34 % |

## Requisitos de hardware

- VRAM estimada para inferencia: el checkpoint completo en safetensors ocupa aproximadamente 1,7 GB (421 M de parámetros en fp32/fp16 según el repo); en fp16 cabría en torno a 0,9 GB de pesos, más overhead de activaciones, por lo que es viable en GPUs de consumo.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060 en adelante) es suficiente; para lotes grandes o despliegue de alta concurrencia, A100/H100 no son necesarias dado el tamaño del modelo.
- Cabe en GPU consumer: sí, con holgura; también en Apple Silicon vía MLX (memoria unificada), que es el entorno con el que se entrenó.
- Opciones de despliegue: transformers (librería nativa), endpoints compatibles según los tags del repo; MLX para Apple Silicon. No se documenta soporte explícito de vLLM, llama.cpp, Ollama o TGI en la información disponible.
- Latencia y throughput: el autor declara inferencia inferior a 1 ms por prompt; no se publican cifras de throughput agregado.

## Comparativa con modelos similares

No se dispone en la información proporcionada de datos de benchmarks de modelos comparables de la misma categoría (guardrails de prompt injection) para establecer una comparación cuantitativa rigurosa. La model card únicamente compara LAYARED v1.1 con su modelo base sin entrenar y con su versión anterior v1, cuyos resultados se recogen en la sección de benchmarks. Comparativas con alternativas como Llama Guard, Prompt Guard u otros clasificadores de seguridad: no disponible.

## Limitaciones y advertencias

- Solo soporta inglés; el rendimiento en otros idiomas no está documentado.
- La longitud de contexto no está especificada en la información disponible, lo que limita la planificación para documentos largos.
- Los benchmarks son declarados por el autor y no están verificados (`verified: false` en el model-index); deben tomarse como indicativos.
- La tasa de falsos positivos al umbral 0,50 es del 26,32 %, elevada para producción; el autor recomienda operar en puntos de FPR emparejado (5 % o 10 %) ajustando el umbral.
- El recall de ataque al umbral 0,50 es del 90,50 %, lo que implica que aproximadamente 1 de cada 10 ataques podría pasar; en entornos de alta seguridad conviene combinarlo con otras capas de defensa.
- El 16,3 % del conjunto de test comparte plantillas generales con el entrenamiento (aunque el subconjunto deduplicado mantiene la ventaja), lo que sugiere cierta dependencia de patrones de plantilla.
- Es un clasificador, no un generador: no ofrece explicaciones ni razonamiento sobre sus decisiones, solo una puntuación.
- Licencia Apache 2.0: permite uso comercial y académico sin restricciones adicionales documentadas, pero conviene revisar el aviso legal del autor para despliegues críticos.
- Riesgo de degradación ante ataques adversariales no vistos o variantes lingüísticas fuera de la distribución de entrenamiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/iamvaar/LAYARED
- Modelo base: https://huggingface.co/convaiinnovations/laya-typed-decisions
- Microsoft BIPIA (benchmark de inyección indirecta): no disponible en la información proporcionada
- Microsoft LLMail-Inject: no disponible en la información proporcionada
- Paper, blog o repositorio adicional: no disponible en la información proporcionada
