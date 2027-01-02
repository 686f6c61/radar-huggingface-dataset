# nabshah/Cascade-3-30B-A3B-GGUF-10.5G

## Resumen

Cascade-3-30B-A3B-GGUF-10.5G es una cuantización GGUF compacta del modelo nvidia/Nemotron-Labs-Cascade-3-30B-A3B, desarrollada por el usuario nabshah. El modelo base es un transformer híbrido Mamba-MoE de NVIDIA Labs, con 36.281.670.592 parámetros totales y una arquitectura de mezcla de expertos cuyo número de parámetros activos no está detallado en la información disponible. Esta versión cuantizada ocupa 10,49 GiB (2,48 bpw) y está pensada para ejecutarse en llama.cpp sin modificaciones.

El interés de esta ficha reside en que reduce el peso del modelo en 4,42 GiB respecto al GGUF más pequeño disponible anteriormente en QuantMark (14,90 GiB), manteniendo una fidelidad del 75,13% en la evaluación completa de 10 dominios (237.474 tokens) y alcanzando 345,2 tok/s en una H100 con llama-server. Es una opción relevante para desarrolladores que necesitan desplegar un modelo de 36.000 millones de parámetros en infraestructura con VRAM limitada, priorizando el tamaño y la velocidad frente a la fidelidad máxima.

La cuantización incluye una matriz de importancia (imatrix) y está etiquetada como compatible con endpoints y conversacional.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer híbrido Mamba-MoE (modelo base) |
| Parámetros totales | 36.281.670.592 |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantización | GGUF 2,48 bpw (10,49 GiB) |
| Idiomas soportados | no disponible |
| Licencia | other |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo base, nvidia/Nemotron-Labs-Cascade-3-30B-A3B, utiliza una arquitectura híbrida que combina capas Mamba (state space model) con capas de mezcla de expertos (MoE), según las etiquetas de la model card. No se dispone de información detallada sobre el número de capas, la composición del dataset de entrenamiento, el número de tokens utilizados ni si se aplicaron técnicas de alineamiento como RLHF o DPO.

La cuantización realizada por nabshah utiliza una matriz de importancia (imatrix) y una precisión de 2,48 bits por peso, lo que permite reducir el tamaño a menos de la mitad del modelo original manteniendo una fidelidad del 75,13% en benchmarks de 10 dominios. La model card reporta que la inferencia se ejecuta en llama.cpp estándar sin parches.

## Capacidades

- Generación de texto en formato conversacional.
- Razonamiento: el benchmark de dominio `reasoning` alcanza un 91,72% de fidelidad (92,1% Top-1).
- Capacidades agénticas: el dominio `agentic` alcanza un 91,47% de fidelidad (89,5% Top-1).
- Generación de prosa y textos literarios: `prose` 83,79% y `canary_literary` 83,43%.
- Dominio legal: `canary_legal` 82,63%.
- Compatibilidad con endpoints (etiqueta `endpoints_compatible`).
- Soporte de tool calling y function calling: no disponible.
- Soporte de agentes multi-paso: no confirmado explícitamente, aunque el benchmark `agentic` sugiere capacidades en este ámbito.
- Capacidades multilingües: no disponible.
- Capacidades especiales (visión, audio): no disponible.

## Casos de uso

- Despliegue en servidores con VRAM limitada: el modelo ocupa 10,49 GiB en formato GGUF, lo que permite ejecutar un modelo de 36.000 millones de parámetros en una GPU de 16-24 GB o en una configuración de dos GPU consumer.
- Generación de texto conversacional en producción: la etiqueta `conversational` y la compatibilidad con llama-server facilitan la integración en servicios de chat con baja latencia (345,2 tok/s en H100).
- Razonamiento y tareas agénticas: el rendimiento del 91,72% en `reasoning` y 91,47% en `agentic` lo hace adecuado para pipelines de razonamiento multi-paso, aunque la fidelidad respecto al modelo original es del 75,13%, por lo que conviene validar resultados en producción.
- Asistencia en tareas de redacción y resumen: los dominios `prose` y `canary_literary` superan el 83% de fidelidad, adecuado para generación de contenido textual de calidad media-alta.
- Análisis de documentos legales: el dominio `canary_legal` alcanza un 82,63% de fidelidad, útil para tareas de extracción y resumen en el ámbito legal con revisión humana.
- Prototipado en entornos de investigación: al ejecutarse en llama.cpp sin modificaciones, es una opción para experimentar con modelos MoE híbridos Mamba en hardware asequible.
- Servidores de inferencia con alto throughput: los 345,2 tok/s en H100 permiten atender múltiples peticiones concurrentes en entornos de alta demanda.

## Benchmarks y rendimiento

Resultados de la evaluación QuantMark `full_standard` (237.474 tokens, 10 dominios) reportados en la model card:

| Modelo | Formato | Tamaño | Macro KL ↓ | Fidelidad ↑ | Top-1 ↑ |
|---|---|---:|---:|---:|---:|
| Ours (`8.5G`) | Stock GGUF | 8,49 GiB | 0,4214 (full) / 0,3970 (fast) | 65,61% (full) / 67,23% (fast) | 76,46% |
| Ours (`10.5G`) | Stock GGUF | 10,49 GiB | 0,2859 (full) / 0,2689 (fast) | 75,13% (full) / 76,42% (fast) | 80,74% |
| `netprojects` smallest GGUF | Stock GGUF | 14,90 GiB | 0,1241 | 88,33% | — |

Rendimiento por dominio del modelo 10.5G (`full_standard`): `reasoning` 91,72% (92,1% Top-1), `agentic` 91,47% (89,5% Top-1), `prose` 83,79%, `canary_literary` 83,43%, `canary_legal` 82,63%.

Throughput: 345,2 tok/s en H100 con llama-server.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 11-12 GB para el archivo GGUF de 10,49 GiB, más overhead de contexto.
- GPU recomendadas: H100 para el throughput reportado (345,2 tok/s); A100 o RTX 4090 (24 GB) para despliegue en una sola GPU.
- Compatibilidad con GPU consumer: sí, en tarjetas con 16 GB o más de VRAM (RTX 4060 Ti 16 GB, RTX 4080, RTX 4090). En tarjetas de 12 GB puede ser ajustado con contextos reducidos.
- Opciones de despliegue: llama.cpp (llama-server, confirmado), Ollama y otras herramientas basadas en llama.cpp son compatibles por el formato GGUF; vLLM y TGI no están confirmados para este GGUF.
- Latencia y throughput: 345,2 tok/s en H100 con llama-server.

## Comparativa con modelos similares

| Modelo | Formato | Tamaño | Fidelidad (full) | Licencia |
|---|---|---:|---:|---|
| Cascade-3-30B-A3B-GGUF-10.5G | GGUF | 10,49 GiB | 75,13% | other |
| Cascade-3-30B-A3B-GGUF-8.5G | GGUF | 8,49 GiB | 65,61% | other |
| `netprojects` smallest GGUF | GGUF | 14,90 GiB | 88,33% | no disponible |
| Modelo base nvidia/Nemotron-Labs-Cascade-3-30B-A3B | pesos completos | no disponible | referencia (100%) | other |

El modelo base es la referencia; los cuantizados se comparan por fidelidad respecto a él. La versión 8.5G prioriza el tamaño (8,49 GiB) a costa de una fidelidad menor (65,61%); la versión 10.5G equilibra tamaño y calidad; la versión de `netprojects` (14,90 GiB) ofrece mayor fidelidad (88,33%) pero ocupa 4,42 GiB más.

## Limitaciones y advertencias

- Fidelidad reducida: al 2,48 bpw, la fidelidad media es del 75,13%, por lo que pueden aparecer degradaciones en tareas sensibles a la precisión numérica o de código.
- Licencia "other": no se especifican los términos exactos; es necesario revisar la licencia del modelo base nvidia/Nemotron-Labs-Cascade-3-30B-A3B antes de uso comercial.
- Riesgo de alucinación: no se han publicado métricas específicas de alucinación para esta cuantización; debe validarse en producción.
- Idiomas soportados no disponibles: no se confirma el rendimiento multilingüe.
- Parámetros activos y longitud de contexto no disponibles: dificulta estimar el coste por token y la capacidad de manejar documentos largos.
- Cuantización de terceros: el autor es un usuario individual (nabshah), no NVIDIA Labs; la calidad de la conversión depende de su metodología (imatrix).
- Sin datos de latencia en GPU consumer: el throughput de 345,2 tok/s es en H100; en hardware inferior será significativamente menor.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/nabshah/Cascade-3-30B-A3B-GGUF-10.5G
- Modelo base: https://huggingface.co/nvidia/Nemotron-Labs-Cascade-3-30B-A3B
- Versión 8.5G del mismo autor: https://huggingface.co/nabshah/Cascade-3-30B-A3B-GGUF-8.5G
