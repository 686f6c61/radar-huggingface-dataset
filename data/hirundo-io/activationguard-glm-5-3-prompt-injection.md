# hirundo-io/activationguard-glm-5.3-prompt-injection

## Resumen

ActivationGuard GLM-5.3 Prompt Injection es un modelo guardrail publicado por hirundo-io, derivado mediante fine-tuning de zai-org/GLM-5.3, diseñado específicamente para detectar y bloquear ataques de prompt injection en aplicaciones basadas en modelos de lenguaje. La propuesta se apoya en la técnica de "activation guard": en lugar de depender únicamente de clasificación textual, el modelo inspecciona representaciones internas o activaciones para identificar patrones de inyección, lo que lo hace relevante en el contexto actual de agentes autónomos y sistemas con tool calling expuestos a entradas no confiables.

El repositorio ocupa 0,2 GB, lo que sugiere un artefacto compacto (probablemente cabezales o adaptadores sobre el modelo base, no los pesos completos de GLM-5.3). La ficha se publica bajo una licencia propia, `hirundo-activationguard-guard-license`, y el acceso está restringido (gated): es necesario aceptar condiciones en Hugging Face antes de descargarlo. No se dispone de información pública sobre arquitectura interna, idiomas soportados ni benchmarks en la información proporcionada.

La relevancia práctica radica en que los guardrails especializados permiten añadir una capa de defensa dedicada frente a prompt injection sin reentrenar el modelo principal, integrándose en pipelines de inferencia con vLLM o SGLang, ambos mencionados en las etiquetas del repositorio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (derivado de zai-org/GLM-5.3 mediante fine-tuning) |
| Parametros totales | No disponible (tamano del repo: 0,2 GB) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponibles |
| Licencia | hirundo-activationguard-guard-license (licencia propia, distinta de la del modelo base) |
| Formato de pesos | No disponible (repo de 0,2 GB; presumiblemente safetensors, sin confirmar) |

## Arquitectura y entrenamiento

No se ha publicado información detallada sobre la arquitectura del modelo en la documentación disponible. Las etiquetas indican que se trata de un fine-tuning de zai-org/GLM-5.3 orientado a la tarea de detección de prompt injection, con la técnica "activationguard" como seña de identidad. El tamaño del repositorio (0,2 GB) apunta a que el artefacto distribuido no contiene los pesos completos del modelo base, sino un conjunto reducido de parámetros o módulos auxiliares, aunque este extremo no está confirmado.

Tampoco se dispone de datos sobre el volumen de tokens de entrenamiento, la composición del dataset, el uso de RLHF o DPO, ni sobre innovaciones técnicas concretas más allá de la propia metodología de activation guard sugerida por el nombre. Los tags `vllm` y `sglang` indican compatibilidad declarada con esos motores de inferencia, lo que sugiere que el artefacto está pensado para desplegarse en servidores de alto rendimiento junto al modelo base.

## Capacidades

- Detección y bloqueo de prompt injection: tarea principal declarada del modelo, orientada a filtrar entradas maliciosas antes o durante la interacción con un LLM.
- Guardrail de seguridad: etiquetado como `guardrail` y `safety`, lo que indica su uso como capa de defensa en pipelines de producción.
- Integración con motores de inferencia: compatibilidad declarada con vLLM y SGLang.
- Basado en GLM-5.3: hereda potencialmente las capacidades del modelo base, aunque no se detallan en la información disponible.
- Soporte de tool calling, agentes, razonamiento multi-paso o capacidades multilingües: no disponible en la información proporcionada.
- Modo de razonamiento extendido o capacidades de visión/audio: no disponible.

## Casos de uso

- Filtrado de entradas en asistentes conversacionales: el modelo se sitúa como primera capa antes del LLM principal para detectar intentos de manipulación del sistema, como instrucciones ocultas en el texto del usuario o en documentos adjuntos, evitando que lleguen al modelo generador.
- Protección de agentes con tool calling: en agentes que invocan APIs o ejecutan acciones, un guardrail de prompt injection reduce el riesgo de que contenido externo (correos, páginas web, resultados de búsqueda) redirija el comportamiento del agente hacia acciones no autorizadas.
- Seguridad en pipelines RAG: al recuperar documentos de fuentes no confiables, el guardrail analiza los fragmentos recuperados antes de incorporarlos al contexto del modelo, mitigando ataques de inyección indirecta incrustados en el corpus.
- Moderación en plataformas de contenido generado por usuarios: el modelo puede clasificar mensajes entrantes en foros, chats o comentarios para marcar intentos de jailbreak o inyección antes de que interactúen con sistemas automatizados.
- Defensa en profundidad en despliegues con vLLM o SGLang: al declarar compatibilidad con estos motores, el guardrail puede integrarse como endpoint auxiliar en la misma infraestructura de inferencia, añadiendo una comprobación adicional sin cambiar el stack existente.
- Evaluación y auditoría de red teaming: el modelo sirve como clasificador para etiquetar automáticamente conjuntos de prompts maliciosos durante ejercicios de red teaming o en la construcción de datasets de seguridad.
- Filtrado previo en gateways de API de LLM: un gateway que enruta peticiones a distintos modelos puede invocar este guardrail para rechazar solicitudes sospechosas antes de consumir cuota de los modelos principales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El repositorio ocupa 0,2 GB, lo que sugiere que el artefacto en sí es ligero, pero el requisito real de VRAM depende del modelo base GLM-5.3 con el que se combine, cuyo tamaño no se detalla en la información proporcionada.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible; depende del modelo base y del modo de despliegue.
- Opciones de despliegue: vLLM y SGLang (declarados en las etiquetas del repositorio). Otras opciones como llama.cpp, Ollama o TGI no están confirmadas.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se dispone de información suficiente para establecer una comparativa con alternativas concretas (parámetros, contexto, rendimiento, licencia y disponibilidad de otros guardrails de prompt injection). Los datos de este modelo son escasos y no se han proporcionado métricas comparables.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ActivationGuard GLM-5.3 Prompt Injection | No disponible | No disponible | No disponible | hirundo-activationguard-guard-license | Gated en Hugging Face |
| Alternativas comparables | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Acceso restringido: el repositorio es gated y requiere aceptar condiciones en Hugging Face antes de la descarga, lo que condiciona su uso en entornos automatizados o de CI.
- Licencia propia: `hirundo-activationguard-guard-license` es una licencia distinta de la del modelo base; deben revisarse sus términos antes de cualquier uso comercial, ya que no se detallan en la información disponible.
- Dependencia del modelo base: al ser un fine-tuning de zai-org/GLM-5.3, las obligaciones y restricciones de la licencia del modelo base pueden aplicar en cascada; conviene verificarlo.
- Sin datos de rendimiento: no hay benchmarks publicados que permitan estimar tasas de detección, falsos positivos o falsos negativos en prompt injection.
- Sin información sobre sesgos: no se dispone de análisis de sesgos del modelo.
- Riesgo de alucinación en clasificación: como cualquier modelo basado en LLM, puede producir falsos positivos o negativos; no debe ser la única capa de defensa en producción.
- Cobertura lingüística desconocida: no se especifican los idiomas soportados, por lo que su eficacia en castellano u otros idiomas distintos del inglés no está garantizada.
- Metodología "activationguard" no documentada: no se detalla cómo se implementa la inspección de activaciones ni si requiere acceso a las capas internas del modelo base, lo que afecta a su portabilidad entre motores de inferencia.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: no hay evidencia pública de adopción ni de validación por parte de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/hirundo-io/activationguard-glm-5.3-prompt-injection
- Modelo base: https://huggingface.co/zai-org/GLM-5.3
- No se han encontrado otros enlaces (papers, blogs, repositorios o demos) en la información proporcionada.
