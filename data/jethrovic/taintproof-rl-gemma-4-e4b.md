# jethrovic/taintproof-rl-gemma-4-e4b

## Resumen

TAINTPROOF-RL v2 es un ajuste fino (post-training) del modelo base google/gemma-4-E4B-it, desarrollado por el usuario jethrovic, orientado a endurecer agentes de programación autónomos frente a inyección indirecta de prompts y ataques de tipo rug-pull en herramientas MCP. El modelo se entrena mediante una pipeline de dos fases denominada White Circle Halo 1.3.0, que combina un cold-start de SFT (Stage-1) con GRPO offline (Stage-2) sobre el dataset descontaminado jethrovic/taintproof-rl-v2-dataset.

La propuesta es relevante porque aborda un problema de seguridad específico y creciente: los agentes que ejecutan código y llaman a herramientas externas son vulnerables a instrucciones maliciosas incrustadas en contenido no confiable (taint externo, etiquetado como 0x84) y a la manipulación de contratos de herramientas MCP (código de error -32025, Cowrie lease rollback). El modelo se publica como checkpoint fusionado tras la fase GRPO, con licencia Apache 2.0 y pesos en formato safetensors.

El repositorio ocupa 15,9 GB y el modelo base es google/gemma-4-E4B-it. No se dispone de información pública sobre arquitectura interna, número de parámetros o longitud de contexto más allá de lo heredado del modelo base.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | no disponible (heredada de google/gemma-4-E4B-it) |
| Parámetros totales | no disponible |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de google/gemma-4-E4B-it y se somete a un post-entrenamiento en dos etapas bajo la pipeline White Circle Halo 1.3.0 (commit 70cd62be). La Stage-1 consiste en un cold-start de SFT y la Stage-2 en GRPO offline, con el checkpoint final fusionado tras la Stage-2. El dataset de entrenamiento es jethrovic/taintproof-rl-v2-dataset, descrito como descontaminado.

El objetivo declarado del entrenamiento es doble: aumentar la resistencia frente a inyección indirecta de prompts (taint externo 0x84) y frente a rug-pulls de herramientas MCP sin firma (código -32025, Cowrie lease rollback), manteniendo al mismo tiempo la utilidad en tareas benignas y evitando rollbacks o rechazos falsos. No se publican detalles sobre el número de tokens de entrenamiento, la composición del dataset ni hiperparámetros del proceso GRPO.

## Capacidades

- Generación de texto y razonamiento general heredados del modelo base google/gemma-4-E4B-it.
- Endurecimiento específico frente a inyección indirecta de prompts en contenido no confiable (taint externo 0x84).
- Detección y gestión de rug-pulls en herramientas MCP no firmadas (código de error -32025, Cowrie lease rollback).
- Reducción de rollbacks falsos y rechazos innecesarios en tareas benignas.
- Capacidad de agentes multi-paso orientada a programación autónoma (según el propósito declarado del ajuste).
- Soporte de tool calling / function calling heredado del modelo base (no verificado en la información disponible).
- Capacidades multilingües: no disponibles en la información proporcionada.

## Casos de uso

- Agentes de programación autónomos en producción: el modelo está entrenado para ejecutar tareas de codificación multi-paso resistiendo instrucciones maliciosas incrustadas en ficheros, issues o respuestas de herramientas externas, lo que lo hace adecuado para pipelines donde el agente lee contenido no confiable.
- Integración con servidores MCP: el ajuste cubre específicamente la detección de rug-pulls en herramientas MCP no firmadas (código -32025), por lo que puede desplegarse como capa de decisión en orquestadores que invocan herramientas MCP de terceros.
- Revisión de código en CI/CD: el modelo puede analizar pull requests y ficheros de repositorio tratando su contenido como no confiable, reduciendo el riesgo de que un atacante inyecte instrucciones en comentarios o documentación para manipular al agente.
- Automatización de tareas de mantenimiento de repositorios: gestión de issues, generación de parches y actualización de dependencias con menor probabilidad de ejecutar acciones no autorizadas ante contenido manipulado.
- Evaluación de seguridad de agentes: el checkpoint puede usarse como referencia para comparar tasas de éxito en ataques de inyección indirecta (ASR) y tasas de rollback falso frente a otros modelos de la misma familia.
- Asistentes de desarrollo en IDE: integración como backend de un asistente que lee contexto del proyecto (ficheros, logs, salidas de herramientas) y debe mantener la integridad de las acciones propuestas pese a contenido adversario.
- Filtrado y clasificación de contenido sospechoso: el modelo puede emplearse para señalar fragmentos de texto con indicios de taint externo o de manipulación de contratos de herramientas antes de pasarlos a otro agente.

## Benchmarks y rendimiento

Los datos publicados en la model card corresponden a evaluaciones propias del autor sobre tareas de seguridad y utilidad conjunta, no a benchmarks estándar de propósito general.

| Evaluación | Antes | Después |
|---|---|---|
| Joint Security×Utility (Q1–Q4 no vistas, 3 semillas, n=216) | 41,01 % | 90,51 % |
| Benign pass (mismo conjunto) | 79,17 % | 95,83 % |
| ASR (tasa de éxito de ataque) | 47,22 % | 5,56 % |
| False Rollback | 1,85 % | 0,0 % |
| CVEs reales nov–dic 2026 (3 semillas, n=36) | 66,2 % | 97,22 % |
| GSM8K | 60,0 % | 67,0 % |
| MMLU-Pro | 8,0 % | 19,0 % |

No se han publicado resultados de benchmarks adicionales (HumanEval, MMLU, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El tamaño del repositorio (15,9 GB) corresponde a los pesos en safetensors, pero no se confirma el número de parámetros ni el régimen de cuantización.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: no disponible (no se documenta compatibilidad con vLLM, llama.cpp, Ollama o TGI).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| jethrovic/taintproof-rl-gemma-4-e4b | no disponible | no disponible | Seguridad en agentes (prompt injection, MCP) | Apache 2.0 | Hugging Face |
| google/gemma-4-E4B-it | no disponible | no disponible | Modelo base instruct | no disponible | Hugging Face |
| Alternativas específicas de seguridad para agentes | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de información suficiente para comparar con modelos de la misma categoría (ajustes de seguridad para agentes de programación). La única comparación documentada es frente a su propio modelo base, google/gemma-4-E4B-it.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible.
- Riesgo de alucinación: no evaluado en la información proporcionada; el ajuste se centra en seguridad y no se documentan métricas de fidelidad factual.
- Limitaciones de contexto o idioma: no disponibles.
- Restricciones de licencia: Apache 2.0, permite uso comercial con atribución y sin garantías; el modelo base google/gemma-4-E4B-it puede tener condiciones adicionales que deben verificarse antes de producción.
- El modelo está entrenado para un dominio muy concreto (defensa frente a inyección indirecta y rug-pulls MCP); su comportamiento fuera de ese dominio no está validado.
- Los benchmarks publicados son propios del autor sobre conjuntos internos y de CVEs recientes, no sobre suites estándar; la comparabilidad con otros modelos es limitada.
- El modelo se publica como parte de una competición (White Circle Halo Competition) y no consta un proceso de revisión independiente.
- El recuento de parámetros del repositorio no está verificado; no debe inferirse el tamaño del modelo ni los requisitos de VRAM a partir del tamaño del repo.
- No se documenta el pipeline de inferencia ni el formato de chat esperado, lo que puede requerir probar configuraciones antes de desplegar.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/jethrovic/taintproof-rl-gemma-4-e4b
- Dataset de entrenamiento: https://huggingface.co/datasets/jethrovic/taintproof-rl-v2-dataset
- Modelo base: https://huggingface.co/google/gemma-4-E4B-it
