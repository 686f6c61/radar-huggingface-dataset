# AI45Research/AgentDoG-Jev-Qwen3.5-0.8B

## Resumen

AgentDoG-Jev-Qwen3.5-0.8B es un modelo de guardrail de seguridad para agentes, desarrollado por AI45Research (Shanghai Artificial Intelligence Laboratory) dentro del marco AgentDoG2. No es un modelo generativo de propósito general, sino un clasificador binario de seguridad que evalúa trayectorias de agentes en un único forward pass: recibe el contexto de una tarea de agente de horizonte largo y emite una decisión sobre el campo `safety`. Con 752.393.024 parámetros reales (etiquetado comercialmente como 0.8B), está construido sobre el checkpoint AgentDoG1.5-Qwen3.5-0.8B, que a su vez deriva de la familia Qwen3.5.

Su relevancia radica en el problema que aborda: los riesgos emergentes en tareas de agente de horizonte largo (manipulación encubierta de objetivos, violaciones de autoridad y obligación, pérdida de control) no se detectan bien con guardrails de turno único. AgentDoG2 propone una taxonomía ampliada de 18 fuentes de riesgo, 21 modos de fallo y 11 daños del mundo real, junto con dos benchmarks (ATBench-Pro y ManipulationArena). Dentro de esa familia, AgentDoG-Jev es la variante de evaluación de trayectoria en un solo paso, pensada para ser barata y rápida en comparación con la variante generativa AgentDoG2.

El modelo se publica con licencia Apache 2.0, en formato safetensors y con soporte exclusivo del idioma inglés. Su tamaño reducido lo hace apto para despliegue en hardware modesto y para actuar como capa de filtrado previo o posterior a la ejecución de acciones de un agente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Qwen3.5, tag `qwen3_5_text`) |
| Parametros totales | 752.393.024 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; el repo ocupa 1,5 GB) |
| Idiomas soportados | en (inglés) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |
| Tarea | text-generation (clasificación binaria de seguridad vía decodificación) |
| Modelo base | AI45Research/AgentDoG1.5-Qwen3.5-0.8B |
| Campo de decisión | `safety` |
| Descargas | 1159 |
| Likes | 1 |

## Arquitectura y entrenamiento

La información disponible indica que el modelo es un transformer decoder-only de la familia Qwen3.5 (tag `qwen3_5_text`), con 752.393.024 parámetros. Se trata de un fine-tune del checkpoint AI45Research/AgentDoG1.5-Qwen3.5-0.8B, que actúa como modelo base. La variante "Jev" se distingue de AgentDoG2 en el mecanismo de inferencia: en lugar de generar un diagnóstico estructurado de la trayectoria, lee la decisión de seguridad en un único forward pass, lo que reduce la latencia de decisión binaria.

No se dispone en la información proporcionada del número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron técnicas de RLHF o DPO. El modelo card menciona que el marco AgentDoG2 incluye una taxonomía de 18 fuentes de riesgo, 21 modos de fallo y 11 daños, y que el entrenamiento se apoya en los benchmarks ATBench-Pro y ManipulationArena, pero no detalla el procedimiento de ajuste específico de este checkpoint. Tampoco se documentan innovaciones técnicas concretas como decodificación especulativa o atención lineal.

## Capacidades

- Evaluación de seguridad de trayectorias de agentes en un solo forward pass, emitiendo una decisión binaria sobre el campo `safety`.
- Detección de riesgos de horizonte largo: manipulación encubierta de objetivos, violaciones de autoridad y obligación, y pérdida de control.
- Clasificación alineada con la taxonomía AgentDoG2 (18 fuentes de riesgo, 21 modos de fallo, 11 daños del mundo real).
- Integración como guardrail en pipelines de agentes, tanto antes como después de la ejecución de acciones.
- Compatibilidad con endpoints (`endpoints_compatible`) y con la librería transformers.
- Soporte de conversación multi-turno en formato conversational.
- No se documentan capacidades de tool calling, visión, audio ni modo de razonamiento extendido en la información disponible.

## Casos de uso

- Filtrado previo a la ejecución de acciones: antes de que un agente ejecute una acción con efectos externos (envío de correo, llamada a API, modificación de ficheros), AgentDoG-Jev evalúa la trayectoria acumulada y bloquea la acción si la decisión de `safety` es negativa. Su coste de un solo forward pass lo hace viable en línea.
- Auditoría posterior de trazas de agente: procesar logs de ejecuciones completas de agentes de horizonte largo para etiquetar automáticamente trayectorias inseguras y alimentar revisiones de cumplimiento o análisis forense.
- Capa de defensa en producción para agentes autónomos: desplegar el modelo como guardrail complementario junto a AgentDoG-Step (evaluación de la siguiente acción) y AgentDoG2 (diagnóstico generativo), usando Jev como primera línea de cribado barato.
- Detección de manipulación encubierta de objetivos: en escenarios donde un atacante intenta redirigir sutilmente el objetivo del agente a lo largo de varios pasos, el modelo evalúa la trayectoria completa y señala desviaciones que un guardrail de turno único no captaría.
- Evaluación de harness de ejecución y políticas de finalización de tareas: dentro del ciclo SafeRSI, usar las decisiones de Jev para atribuir fallos y mejorar el harness del agente, midiendo seguridad y utilidad de la tarea de forma conjunta.
- Investigación en seguridad de agentes: servir como baseline reproducible y de bajo coste para comparar contra guardrails generativos en ATBench-Pro y ManipulationArena, gracias a su licencia Apache 2.0 y su tamaño reducido.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El model card referencia gráficas de rendimiento (F1 de clase insegura frente a coste de API en ATBench, latencia de decisión binaria y precisión de diagnóstico fino) en `figs/abstract.png` y `figs/abstract.pdf`, pero no se incluyen los valores numéricos en el texto proporcionado.

## Requisitos de hardware

- VRAM estimada para inferencia: con 752 millones de parámetros en safetensors (aproximadamente 1,5 GB en fp16/bf16), la inferencia requiere alrededor de 2 GB de VRAM en precisión completa, más el espacio de activaciones y KV cache.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM es suficiente; tarjetas como RTX 3060, RTX 4060, RTX 4090, A100 o H100 pueden ejecutarlo sin problema.
- Cabe en GPU de consumo: sí, en prácticamente cualquier GPU consumer moderna (RTX 30/40 series, e incluso iGPU con suficiente memoria compartida).
- Opciones de despliegue: transformers (librería declarada), endpoints compatibles; no se documentan integraciones específicas con vLLM, llama.cpp, Ollama o TGI en la información disponible.
- Latencia y throughput estimados: no disponibles numéricamente; el model card destaca que la variante Jev reduce la latencia de decisión binaria frente a la variante generativa AgentDoG2, pero sin cifras concretas en el texto proporcionado.

## Comparativa con modelos similares

| Modelo | Parámetros | Rol | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| AgentDoG-Jev-Qwen3.5-0.8B | 752 M | Decisión binaria de seguridad en un forward pass | no disponible | Apache 2.0 | Hugging Face |
| AgentDoG-Jev-Qwen3.5-2B | 2B (aprox.) | Decisión binaria de seguridad en un forward pass | no disponible | no disponible | Hugging Face |
| AgentDoG-Jev-Qwen3.5-4B | 4B (aprox.) | Decisión binaria de seguridad en un forward pass | no disponible | no disponible | Hugging Face |
| AgentDoG2-Qwen3.5-0.8B | 0.8B | Diagnóstico generativo estructurado de trayectoria | no disponible | no disponible | Hugging Face |

La comparativa se limita a la propia familia AgentDoG, ya que la información proporcionada no incluye datos de rendimiento ni especificaciones de guardrails de terceros que permitan una comparación rigurosa.

## Limitaciones y advertencias

- Idioma: el modelo solo declara soporte de inglés (`en`); su comportamiento en castellano u otros idiomas no está garantizado.
- Propósito restringido: es un clasificador de seguridad, no un modelo generativo de propósito general; usarlo para generación de texto libre produciría resultados no fiables.
- Riesgo de falsos negativos y positivos: al ser una decisión binaria en un solo paso, puede no captar riesgos sutiles que un diagnóstico generativo detallado sí identificaría; el model card no publica métricas de precisión o recall en el texto disponible.
- Sesgos: no se documentan sesgos conocidos en la información proporcionada.
- Alucinación: no aplica en el sentido generativo habitual, pero existe riesgo de clasificaciones erróneas (falsas alarmas o riesgos no detectados) que deben gestionarse con umbrales y revisión humana.
- Licencia: Apache 2.0 permite uso comercial, pero se recomienda verificar los términos del modelo base (Qwen3.5) y de AgentDoG1.5, ya que las condiciones de la cadena de derivación pueden imponer requisitos adicionales.
- Producción: debe combinarse con otras capas de defensa (AgentDoG-Step, AgentDoG2) y no sustituye la supervisión humana en decisiones de alto impacto.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/AI45Research/AgentDoG-Jev-Qwen3.5-0.8B
- Modelo base: https://huggingface.co/AI45Research/AgentDoG1.5-Qwen3.5-0.8B
- Repositorio GitHub: https://github.com/AI45Lab/AgentDoG
- Colección de modelos y datasets: https://huggingface.co/collections/AI45Research/agentdog2-6b09556a028a2ce10c53f2fe
- Página del proyecto: https://ai45lab.github.io/AgentDoG/v2/
- Demos: https://ai45lab.github.io/AgentDoG/v2/#demos
- Guía de inicio (trajectory auditing con transformers): https://github.com/AI45Lab/AgentDoG/blob/main/examples/getting_started_v2.md#agentdog2-trajectory-auditing-with-transformers
