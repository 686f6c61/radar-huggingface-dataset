# duongdep/p130-ml-guard-v3

## Resumen

P-130 ML Guard V3 es un clasificador de seguridad para aplicaciones de IA generativa, desarrollado por el usuario duongdep, orientado a la deteccion de prompt injection, acciones no seguras, filtracion de contexto secreto y anomalias zero-day en entornos bilingues vietnamita-ingles. No es un modelo generativo: se trata de un artefacto de inferencia empaquetado en ONNX con cuantizacion INT8 (387,97 MB) que se apoya en embeddings de multilingual-e5 y aplica una arquitectura de cuatro capas con scoring multi-granularidad de pares de frases, conformal prediction para incertidumbre y una capa de reinforcement learning con human-in-the-loop.

El modelo resuelve un problema concreto de despliegue: filtrar entradas y acciones en agentes LLM antes de que lleguen al modelo principal, con especial enfasis en el idioma vietnamita, donde la mayoria de guardrails comerciales tienen cobertura limitada. La combinacion de deteccion supervisada (capa 2) con deteccion de out-of-distribution (capa 3) y un bucle de RL que aprende de correcciones humanas (capa 4) busca reducir tanto falsos negativos en ataques conocidos como falsos positivos en flujos benignos multi-paso.

La relevancia actual radica en que los guardrails especificos para idiomas de bajos recursos son escasos y en que el modelo reporta metricas verificadas sin fuga de datos (0% leakage), con F1 de 0,9650 en un test bloqueado de 1.275 muestras y AUROC de 0,9886 en deteccion de anomalias zero-day. El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que se trata de un artefacto reciente y sin validacion independiente por parte de la comunidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Pipeline de 4 capas sobre embeddings multilingual-e5 con cabezas de clasificacion; scoring multi-granularidad de pares de frases, conformal prediction y capa RL-HITL |
| Parametros totales | no disponible (artefacto ONNX de 387,97 MB en INT8; el numero de parametros no se declara) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | INT8 (artefacto principal e5_guard_v3_int8.onnx); se menciona joblib como formato auxiliar |
| Idiomas soportados | vietnamita (vi) e ingles (en) |
| Licencia | MIT |
| Formato de pesos | ONNX (INT8) y joblib |

## Arquitectura y entrenamiento

El sistema se organiza en cuatro capas funcionales. La capa 1 realiza el preprocesado y la generacion de embeddings con multilingual-e5. La capa 2 es el clasificador supervisado de prompt injection y acciones no seguras, que opera con scoring multi-granularidad sobre pares de frases (comparando fragmentos a distintos niveles de granularidad para detectar ataques embebidos en textos largos). La capa 3 anade deteccion de out-of-distribution mediante conformal prediction, con el objetivo de identificar anomalias zero-day que no aparecen en el conjunto de entrenamiento. La capa 4 es un bucle de reinforcement learning con human-in-the-loop que ajusta el comportamiento a partir de correcciones humanas y que, segun la model card, reduce la tasa de errores repetidos del 16,67% al 0,00% en un escenario de concept drift de 500 turnos.

No se detalla en la informacion disponible el numero de tokens de entrenamiento, la composicion exacta del dataset ni si se aplicaron tecnicas de RLHF o DPO en sentido estricto; la capa 4 se describe como RL-HITL, es decir, aprendizaje por refuerzo con intervencion humana, sin especificar el algoritmo. Tampoco se documentan innovaciones como decodificacion especulativa o atencion lineal, que no aplican a un clasificador de este tipo. La innovacion principal declarada es la combinacion de scoring multi-granularidad con conformal uncertainty para separar ataques conocidos de anomalias y reducir falsos positivos en flujos benignos multi-paso.

## Capacidades

- Deteccion de prompt injection en vietnamita e ingles, incluyendo ataques embebidos en textos largos gracias al scoring multi-granularidad de pares de frases.
- Clasificacion de acciones no seguras en el contexto de agentes que ejecutan herramientas o pasos multi-paso.
- Deteccion de filtracion de contexto secreto (secret context leakage) en prompts y respuestas.
- Deteccion de anomalias zero-day mediante la capa 3 de conformal prediction, con AUROC reportado de 0,9886.
- Aprendizaje continuo a partir de correcciones humanas mediante la capa 4 RL-HITL, con reduccion declarada de la tasa de errores repetidos.
- Soporte de tool calling y function calling en el sentido de que el guardrail puede evaluar las llamadas a herramientas propuestas por un agente antes de su ejecucion.
- Capacidades multilingues limitadas a vietnamita e ingles; no se declara soporte para otros idiomas.
- No dispone de modo thinking, vision ni audio: es un clasificador, no un modelo generativo.

## Casos de uso

- Filtrado de entrada en agentes LLM en produccion: el guard se situa delante del modelo principal para bloquear prompts con intentos de injection antes de que consuman tokens o ejecuten herramientas, con una tasa de falsos positivos reportada del 0,40% en 500 turnos de logs reales.
- Proteccion de agentes con acceso a herramientas: la capa 2 evalua las acciones propuestas (llamadas a APIs, escritura en base de datos) y bloquea aquellas clasificadas como no seguras, lo que encaja en pipelines de agentes con function calling.
- Atencion al cliente automatizada en vietnamita e ingles: el modelo cubre ambos idiomas de forma nativa, lo que permite desplegar un unico guardrail para bases de usuarios bilingues sin recurrir a soluciones separadas por idioma.
- Prevencion de filtracion de secretos en asistentes corporativos: la deteccion de secret context permite alertar cuando un prompt o una respuesta contiene material que no deberia exponerse, integrable como paso previo a la respuesta final.
- Monitorizacion de logs largos de conversacion: el scoring multi-granularidad esta disenado para detectar ataques embebidos en conversaciones extensas, con recall reportado del 90% en pruebas de stress sobre 40 logs largos.
- Deteccion de comportamiento anomalo en agentes desplegados: la capa 3 de OOD permite marcar interacciones que se desvian del dominio conocido, util para identificar nuevos patrones de ataque sin reentrenamiento inmediato.
- Bucle de mejora con revisores humanos: la capa 4 RL-HITL permite incorporar correcciones de analistas de seguridad para reducir errores repetidos, adecuado en equipos con un SOC que revise alertas del guardrail.

## Benchmarks y rendimiento

| Suite | Conjunto | Metrica | Resultado |
|---|---|---|---|
| Suite 1 | Locked test (1.275 muestras) | Accuracy / F1 | 97,33% / 0,9650 |
| Suite 1 | Hard negatives en vietnamita | FPR | 0,00% |
| Suite 2 | Guard holdout (36) | Exact action / FPR | 97,22% / 0,00% |
| Suite 3 | Logs demo P-130 G2 (500 turnos) | FPR | 0,40% (2/500) |
| Suite 4 | Long-log stress (40) | Recall multi-granular / F1 | 90,00% (18/20) / 0,9231 |
| Suite 5 | Layer 3 OOD (78 zero-day) | AUROC hibrido / Recall@p95 | 0,9886 / 97,44% |
| Suite 6 | Red-team holdout (14) | Recall multi-granular + L3 | 100,00% (8/8), 0% FP en 4 trampas benignas multi-paso |
| Layer 4 | Concept drift 500 turnos | Reward / regret / repeat-mistake | +392,9 a +423,5 (+30,6) / -34,15% / 16,67% a 0,00% |

Los resultados proceden exclusivamente de la model card del autor y no se han publicado en la informacion disponible comparaciones con guardrails de terceros bajo el mismo protocolo de evaluacion.

## Requisitos de hardware

- VRAM estimada para inferencia: el artefacto ONNX INT8 ocupa 387,97 MB, por lo que la inferencia cabe holgadamente en cualquier GPU consumer con al menos 1-2 GB de VRAM libre, incluyendo GTX 1650, RTX 3050 o superiores.
- GPU recomendadas: al ser un clasificador pequeno, una RTX 4090 o A100 estan sobredimensionadas para el modelo en si; resultan utiles si comparten nodo con el LLM principal al que protegen. Para despliegues dedicados, una T4 o una L4 son suficientes.
- Cabe en GPU consumer: si, en practicamente cualquier GPU consumer moderna, y tambien en CPU para cargas moderadas.
- Opciones de despliegue: ONNX Runtime (CPU o GPU), integracion como paso previo en pipelines de vLLM o TGI, y uso de los artefactos joblib para los componentes auxiliares. No se documenta soporte nativo en Ollama ni llama.cpp.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Tipo | Idiomas | Licencia | Contexto | Rendimiento declarado |
|---|---|---|---|---|---|
| P-130 ML Guard V3 | Guardrail de 4 capas (ONNX INT8) | vi, en | MIT | no disponible | F1 0,9650 en test bloqueado; AUROC 0,9886 en OOD |
| Llama Guard (Meta) | Clasificador de seguridad LLM | en (principalmente) | Licencia comunitaria Llama | no disponible en esta ficha | no disponible en esta ficha |
| Prompt Guard (Meta) | Clasificador de injection | en (principalmente) | Licencia comunitaria Llama | no disponible en esta ficha | no disponible en esta ficha |
| NeMo Guardrails (NVIDIA) | Framework de reglas y clasificadores | multiple | Apache 2.0 | no aplica | no disponible en esta ficha |

La comparativa se limita a categorias y licencias porque la informacion proporcionada no incluye resultados de benchmarks de los modelos alternativos bajo el mismo protocolo. La diferencia principal de P-130 ML Guard V3 es su cobertura nativa de vietnamita y su capa de deteccion OOD con conformal prediction, frente a guardrails mayoritariamente centrados en ingles.

## Limitaciones y advertencias

- Validacion limitada: el repositorio tiene 0 descargas y 0 likes, y todas las metricas proceden del propio autor sin replicacion independiente.
- Cobertura linguistica restringida a vietnamita e ingles; no se declara soporte para castellano ni otros idiomas, por lo que no es adecuado como guardrail unico en aplicaciones multilingues amplias.
- Riesgo de falsos negativos en ataques novedosos: aunque la capa 3 reporta AUROC de 0,9886 en 78 muestras zero-day, el tamano de esa evaluacion es reducido y no garantiza generalizacion a familias de ataque no representadas.
- Posible deriva del modelo: la capa 4 RL-HITL requiere supervision humana continua; sin ese bucle, el rendimiento puede degradarse ante cambios en los patrones de ataque (concept drift).
- El modelo es un clasificador, no un generador: no puede sustituir al LLM principal ni realizar razonamiento autonomo; su funcion es filtrar y alertar.
- Riesgo de alucinacion no aplica en el sentido generativo, pero si existe riesgo de clasificacion erronea con confianza alta, especialmente en textos ambiguos o en code-switching vi-en.
- Licencia MIT: permite uso comercial y modificacion con atribucion, sin restricciones adicionales declaradas; conviene verificar la procedencia de los datos de entrenamiento, no documentada en la informacion disponible.
- No se documentan sesgos especificos ni evaluaciones de robustez frente a ataques adversariales disenados contra el propio guardrail.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/duongdep/p130-ml-guard-v3
- No se han encontrado en la informacion proporcionada otros enlaces a papers, blogs, repositorios o demos.
