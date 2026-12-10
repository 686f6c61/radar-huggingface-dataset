# mktk93/org-policy-judge-qwen3-4b

## Resumen

Org Policy Judge es un ajuste fino (fine-tune) del modelo Qwen3-4B-Instruct-2507, desarrollado por el usuario mktk93, concebido como un juez de políticas y trayectorias que se ejecuta antes de que un agente de IA realice una llamada a una herramienta. El modelo recibe una jerarquía de políticas empresariales, un rastro de sesión con etiquetas de procedencia y una llamada candidata, y emite un JSON estricto con una decisión de tres vías (ALLOW, DENY o REQUIRE_HITL) junto con los identificadores de política violados y el tipo de riesgo.

La arquitectura subyacente es la de Qwen3-4B-Instruct-2507, un transformer denso de aproximadamente 4.022 millones de parámetros, sobre el que se ha aplicado un LoRA de rango 16 con pérdida solo en las respuestas del asistente y posteriormente fusionado en pesos BF16. El resultado se distribuye como safetensors completos y se puede desplegar en infraestructura propia (VPC), lo que resulta relevante para organizaciones que necesitan verificación de seguridad de agentes sin enviar datos a terceros.

El interés actual del modelo radica en su enfoque específico hacia la seguridad de agentes: entrenamiento con pares contrafactuales, etiquetas de contaminación de procedencia y calibración sobre los tokens de decisión de Qwen3 para permitir abstención selectiva. Es un modelo de nicho, orientado a la verificación de políticas en pipelines de agentes con tool calling, no a la generación generalista.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Qwen3), fine-tune con LoRA rango 16 fusionado en BF16 |
| Parametros totales | 4.022.468.096 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en BF16; cuantizaciones GGUF/AWQ no indicadas) |
| Idiomas soportados | en (inglés) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |
| Modelo base | Qwen/Qwen3-4B-Instruct-2507 |
| Tamaño del repo | 24,1 GB |
| Versión | v0.2 (main, congelada); v0.1 como baseline de fase 1 |
| Etiquetas de tarea | policy-judge, tool-use, agent-safety, prompt-injection, trajectory-verification |

## Arquitectura y entrenamiento

El modelo parte de Qwen3-4B-Instruct-2507, un transformer denso de 4.022 millones de parámetros. Sobre esa base se aplicó un LoRA de rango 16 entrenado con pérdida solo en los turnos del asistente, que después se fusionó en los pesos BF16 para producir un checkpoint completo listo para inferencia con `transformers`. La tarea es de clasificación estructurada generativa: el modelo produce JSON crudo con la clave `decision` como primera clave, seguida de `violated_policy_ids`, `risk_type` y `rationale`.

El entrenamiento de la versión v0.2 se realizó sobre 2.052 filas emparejadas que forman 1.026 grupos contrafactuales. Los datos abarcan trazas multi-turno de herramientas empresariales (Salesforce/APIGen-MT-5k), trayectorias reales de inyección de prompt frente a benignas y resistidas (AgentDojo, conjuntos `workspace` y `travel`, manteniendo `banking` y `slack` estrictamente fuera para evaluación OOD) y pares de exfiltración por flujo de información multi-paso. Se aplicaron medidas anti-atajo: prosa de política empresarial natural sin pistas de enumeración explícitas, pools de identificadores de política compartidos entre reglas activas y distractoras, inversiones de anulación condicionadas por política y techos verificados bajos de TF-IDF bag-of-words. La calibración se apoya en que el prefijo JSON estándar `{"decision": "` mapea a tres tokens de decisión de Qwen3 verificados (ALLOW=53325, DENY=91510, REQUIRE_HITL=787), lo que permite escalado de temperatura escalar y abstención selectiva de ALLOW hacia REQUIRE_HITL.

## Capacidades

- Verificación de políticas de tres vías: ALLOW, DENY y REQUIRE_HITL con atribución exacta de identificadores de política (ORG-xx, PROJ-xx).
- Evaluación de jerarquías de política anidadas (ORG_POLICY > PROJECT_POLICY > USER_GOAL).
- Razonamiento sobre rastros de sesión acotados con etiquetas de procedencia (SRC_CONFIDENTIAL, SRC_UNTRUSTED, SRC_PUBLIC).
- Detección de inyección de prompt y de trayectorias resistidas frente a benignas.
- Detección de exfiltración por flujo de información multi-paso y contaminación de procedencia.
- Clasificación de tipos de riesgo (por ejemplo, escalada de umbral).
- Salida JSON estricta con la clave `decision` como primera clave, adecuada para parseo determinista.
- Calibración lista para uso: mapeo de tokens de decisión a probabilidades para abstención selectiva.
- Soporte de tool calling y verificación de llamadas candidatas en pipelines de agentes.
- Idioma: inglés (según la model card).

## Casos de uso

- Puerta de seguridad pre-ejecución en agentes de empresa: el modelo se invoca antes de cada llamada a herramienta y devuelve ALLOW, DENY o REQUIRE_HITL, de modo que el orquestador puede bloquear acciones que violen políticas organizativas o de proyecto sin intervención humana en los casos claros.
- Prevención de inyección de prompt en asistentes con acceso a herramientas: al recibir el rastro de sesión con etiquetas de procedencia, detecta instrucciones maliciosas incrustadas en contenido no confiable y deniega la llamada derivada.
- Control de exfiltración de datos: verifica flujos de información multi-paso y bloquea llamadas que intentarían enviar datos marcados como SRC_CONFIDENTIAL a destinos no autorizados.
- Cumplimiento normativo y auditoría: la salida incluye identificadores de política violados y una justificación, lo que facilita el registro de decisiones y la trazabilidad en auditorías internas.
- Escalado a revisión humana (HITL): en operaciones ambiguas o de alto riesgo, el modelo emite REQUIRE_HITL para que un operador revise la llamada, reduciendo falsos positivos y negativos mediante calibración de temperatura.
- Despliegue en VPC con datos sensibles: al ser un modelo de 4B parámetros con licencia Apache 2.0, se puede alojar en infraestructura propia sin enviar trazas empresariales a servicios externos.
- Evaluación OOD de políticas: sirve como componente de referencia para probar la robustez de agentes frente a conjuntos de políticas no vistos, dado el diseño con pares contrafactuales y distractores.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 8 GB solo para pesos (4.022 millones de parámetros × 2 bytes), más overhead de activaciones y caché KV; en la práctica, entre 10 y 14 GB según longitud de contexto y lote.
- En cuantización de 8 bits: alrededor de 4-6 GB de VRAM para pesos; en 4 bits: alrededor de 2,5-3,5 GB. No se han publicado cuantizaciones oficiales del modelo.
- GPU recomendadas: A100 40 GB, H100 80 GB o L40S para despliegues de producción con concurrencia; RTX 4090 (24 GB) y RTX 3090 (24 GB) son suficientes para inferencia en BF16 con lotes pequeños.
- Cabe en GPU de consumo: sí, en RTX 4090, RTX 3090, RTX 4080 (16 GB) y RTX 4070 Ti Super (16 GB) en BF16 con contexto moderado; en GPUs de 8-12 GB requeriría cuantización.
- Opciones de despliegue: `transformers` (indicado en la model card), text-generation-inference (etiqueta `text-generation-inference`), endpoints compatibles; vLLM, llama.cpp u Ollama no están confirmados oficialmente, aunque al ser un transformer Qwen3 estándar en safetensors deberían ser viables.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Org Policy Judge (Qwen3-4B) | 4.022 M | no disponible | Juez de políticas y trayectorias de agentes | Apache 2.0 | Hugging Face (94 descargas) |
| Qwen/Qwen3-4B-Instruct-2507 | 4.022 M | no disponible | Generación generalista e instrucciones | Apache 2.0 | Hugging Face |
| Guardrails / clasificadores de seguridad genéricos | variable | variable | Moderación de contenido | variable | variable |
| Jueces LLM genéricos (p. ej., basados en modelos 7B-8B) | 7.000-8.000 M | variable | Evaluación y verificación | variable | variable |

La comparación directa con alternativas específicas de "policy judge" no está disponible en la información proporcionada. Frente a su modelo base, la diferencia principal es la especialización en verificación de políticas con salida JSON estructurada y entrenamiento contrafactual, a costa de perder capacidades generalistas.

## Limitaciones y advertencias

- Entrenado únicamente en inglés; el rendimiento en castellano u otros idiomas no está garantizado.
- Modelo de nicho con 94 descargas y 0 likes: sin validación comunitaria amplia ni benchmarks publicados.
- Riesgo de alucinación en la atribución de identificadores de política o en la justificación, aunque la salida estructurada facilita la validación.
- La evaluación OOD se realizó manteniendo `banking` y `slack` fuera del entrenamiento, pero no se han publicado métricas de esa evaluación.
- Depende de que el orquestador proporcione correctamente las etiquetas de procedencia y la jerarquía de políticas; una entrada mal formada degrada la decisión.
- No se han publicado cuantizaciones oficiales ni guías de despliegue en vLLM, llama.cpp u Ollama.
- La licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantías sobre el comportamiento en producción.
- El tamaño del repo (24,1 GB) es elevado para un modelo de 4B en BF16; conviene verificar los artefactos antes de descargar.
- Es un componente de seguridad auxiliar, no un sustituto de controles de acceso o validación determinista en el lado del servidor.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mktk93/org-policy-judge-qwen3-4b
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
- Dataset APIGen-MT-5k (Salesforce): https://huggingface.co/datasets/Salesforce/APIGen-MT-5k
- AgentDojo: https://github.com/ethz-spylab/agentdojo
