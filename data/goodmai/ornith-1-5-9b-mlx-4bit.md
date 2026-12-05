# goodmai/Ornith-1.5-9B-MLX-4bit

## Resumen

Ornith-1.5-9B es un modelo de lenguaje denso de aproximadamente 8.950 millones de parámetros (8,95 B) desarrollado por ornith-ai, distribuido originalmente en el repositorio `ornith-ai/Ornith-1.5-9B-MLX-4bit` y reempaquetado aquí por el usuario goodmai como una conversión a 4 bits para MLX. Se trata del miembro más ligero de la familia Ornith-1.5, pensado para despliegue eficiente en una sola GPU y, mediante su variante Mobile cuantizada, en dispositivos móviles. La arquitectura declarada es `qwen3_5`, lo que indica que parte de la base de Qwen3.5 con entrenamiento continuado y post-entrenamiento adicionales.

El modelo se enmarca en una propuesta de auto-mejora de extremo a extremo: Ornith-1.5 amplía el bucle de auto-mejora de Ornith-1.0 (que ya partía de Qwen3.5 y Gemma4) para optimizar conjuntamente la generación de tareas, la construcción de andamiajes (scaffolds) y los rollouts de soluciones mediante aprendizaje por refuerzo, en lugar de depender de un conjunto fijo de tareas curadas manualmente. Es relevante ahora porque combina un tamaño contenido (apto para hardware de consumo) con resultados competitivos en tareas de codificación agéntica, un nicho tradicionalmente dominado por modelos mucho más grandes.

Esta ficha documenta específicamente la conversión MLX de 4 bits (repo de 5,1 GB), orientada a Apple Silicon. La model card original está en inglés y no incluye todos los detalles técnicos de entrenamiento ni de licencia.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer denso (familia `qwen3_5`) |
| Parámetros totales | 8.953.803.264 (≈8,95 B) |
| Parámetros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | 4 bits (esta conversión MLX); variante Mobile cuantizada mencionada, sin detalle |
| Idiomas soportados | en (inglés) |
| Licencia | no disponible |
| Formato de pesos | safetensors (librería `mlx`) |

## Arquitectura y entrenamiento

La arquitectura es un transformer denso de la familia `qwen3_5`, según la etiqueta del repositorio. La model card indica que Ornith-1.5 se construye sobre Ornith-1.0, que a su vez partió de Qwen3.5 y Gemma4 con preentrenamiento continuado, mid-training y post-entrenamiento adicionales. La innovación declarada de Ornith-1.5 es metodológica: en lugar de un conjunto fijo de tareas humanas y andamiajes diseñados a mano, el modelo genera continuamente nuevas tareas de entrenamiento, descubre estrategias efectivas para resolverlas y mejora la política mediante aprendizaje por refuerzo (RL). No se especifican en la información disponible el número de tokens de entrenamiento, la composición del dataset, ni si se emplearon RLHF o DPO convencionales.

No se dispone de detalles sobre innovaciones de inferencia (decodificación especulativa, atención lineal, etc.). La conversión aquí documentada aplica cuantización a 4 bits para el framework MLX de Apple, reduciendo el peso del repositorio a 5,1 GB.

## Capacidades

- Generación de texto y conversación multi-turno (pipeline `text-generation`, `conversational`).
- Codificación y trabajo en terminal: los benchmarks reportados se centran en Terminal-Bench 2.1 y SWE-bench Verified, lo que sugiere capacidades de resolución de tareas de software y uso de herramientas de línea de comandos.
- Razonamiento agéntico multi-paso: el diseño de auto-mejora vía rollouts apunta a tareas con andamiaje y ejecución de varios pasos.
- Soporte de tool calling / function calling: no confirmado explícitamente en la información disponible.
- Capacidades multilingües: limitadas al inglés según la etiqueta `en`.
- Capacidades especiales (modo thinking, visión, audio): no disponibles en la información proporcionada.

## Casos de uso

- Automatización de tareas de terminal: el modelo puede ejecutar y encadenar comandos en un entorno de línea de comandos, dado su rendimiento reportado en Terminal-Bench 2.1, integrándose en flujos de administración de sistemas y scripts.
- Resolución de incidencias de software: con resultados en SWE-bench Verified, es adecuado para localizar y proponer parches en repositorios, dentro de pipelines de revisión asistida.
- Asistente de codificación local en Mac: al ser una conversión MLX de 4 bits (5,1 GB), puede ejecutarse en Apple Silicon sin GPU dedicada, sirviendo para autocompletado y explicación de código en el escritorio del desarrollador.
- Agentes de CI/CD: puede emplearse como motor de razonamiento para tareas de construcción y prueba automatizadas, aprovechando su orientación a andamiajes y ejecución multi-paso.
- Prototipado rápido de agentes: su tamaño contenido permite iterar sobre diseños de harness y recompensas en local antes de escalar a modelos mayores de la familia.
- Educación y experimentación en RL: útil para estudiar bucles de auto-mejora y generación de tareas en un modelo de 9 B desplegable en una sola máquina.
- Chat conversacional en inglés: para asistentes de texto general en inglés, aunque con las cautelas de licencia y sesgos indicadas más abajo.

## Benchmarks y rendimiento

Resultados reportados en la model card (modelo base Ornith-1.5-9B; la conversión MLX de 4 bits puede degradar ligeramente estos valores):

| Benchmark | Ornith-1.5-9B | Ornith-1.0-9B | Qwen3.5-9B | Qwen3.6-35B-A3B | Gemma-4-31B |
|---|---|---|---|---|---|
| Terminal-Bench 2.1 (Terminus-2) | 46,2 | 43,1 | 21,3 | 52,5 | 42,1 |
| Terminal-Bench 2.1 (Claude Code) | 47,0 | 40,6 | 18,9 | 49,2 | no disponible |
| SWE-bench Verified | dato truncado en la información | — | — | — | — |

El dato de SWE-bench Verified aparece cortado en la información proporcionada y no se reproduce para no inventar cifras.

## Requisitos de hardware

- VRAM/memoria unificada: el repo de 4 bits ocupa 5,1 GB, por lo que se necesita al menos ~6 GB de memoria libre para cargar los pesos, más margen para el contexto y el KV cache.
- GPU recomendadas: en el ecosistema MLX, Apple Silicon (series M1/M2/M3/M4, idealmente con 16 GB o más de memoria unificada). Para el modelo base en precisión completa se requeriría una GPU con ~18-20 GB (A100 40 GB, RTX 4090 24 GB, L40S).
- GPU de consumo: sí cabe en GPUs de consumo de 24 GB (RTX 4090) en el modelo base, y en Macs con 8-16 GB de memoria unificada en esta versión de 4 bits.
- Opciones de despliegue: MLX (librería nativa de este repo), y el runtime Basalt v0.11.0 para macOS/Apple Silicon citado en la model card. Para el modelo base, vLLM, TGI o llama.cpp según disponibilidad de conversiones.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Terminal-Bench 2.1 (Terminus-2) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Ornith-1.5-9B | 8,95 B denso | no disponible | 46,2 | no disponible | HF (MLX 4 bits aquí) |
| Ornith-1.0-9B | ~9 B denso | no disponible | 43,1 | no disponible | HF |
| Qwen3.5-9B | ~9 B denso | no disponible | 21,3 | no disponible | HF |
| Qwen3.6-35B-A3B | 35 B (MoE, 3 B activos) | no disponible | 52,5 | no disponible | HF |
| Gemma-4-31B | ~31 B denso | no disponible | 42,1 | no disponible | HF |

Ornith-1.5-9B supera a su predecesor y a Qwen3.5-9B en tareas de terminal, y se acerca a modelos mucho mayores como Gemma-4-31B, aunque queda por debajo del MoE Qwen3.6-35B-A3B.

## Limitaciones y advertencias

- Licencia no disponible: no se puede confirmar el uso comercial; verificar antes de producción.
- Idiomas: soporte declarado únicamente en inglés; el rendimiento en castellano no está garantizado.
- Longitud de contexto no documentada: planificar con cautela para casos de contexto largo.
- Cuantización a 4 bits: puede introducir degradación en razonamiento fino y en la fidelidad de código respecto al modelo base.
- Riesgo de alucinación: inherente a modelos generativos; no se documentan mitigaciones específicas.
- Sesgos: no se detallan evaluaciones de sesgo ni de seguridad en la información disponible.
- Dependencia del ecosistema Apple: esta conversión concreta está atada a MLX y a macOS/Apple Silicon.
- Datos de benchmarks parciales: la tabla original está truncada y no se han podido verificar todos los resultados.

## Enlaces

- Repositorio de esta conversión: https://huggingface.co/goodmai/Ornith-1.5-9B-MLX-4bit
- Repositorio upstream: https://huggingface.co/ornith-ai/Ornith-1.5-9B-MLX-4bit
- Blog de Ornith-1.5: https://ornith.ai/ornith_1_5.html
- Runtime Basalt (GitHub, v0.11.0): https://github.com/goodmai/basalt/releases/tag/v0.11.0
- Sitio de Basalt: https://bas-alt.vercel.app
- Demo de ejecución (Basalt): https://goodmai-run-with-basalt.static.hf.space/?model=goodmai%2FOrnith-1.5-9B-MLX-4bit&role=chat
