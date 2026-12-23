# LemonTea03/Qwen3.6-35B-A3B-terminal-pivot-yoro

## Resumen

Qwen3.6-35B-A3B-terminal-pivot-yoro es un ajuste fino (finetune) del modelo Qwen3.6-35B-A3B, desarrollado por el usuario LemonTea03 a partir de los pesos publicados por el equipo Qwen (Alibaba). Se trata de un modelo de lenguaje causal con codificador de vision, de arquitectura Mixture of Experts (MoE), con 35.951.822.704 parametros totales y aproximadamente 3B parametros activos por token, disenado para tareas de image-text-to-text y conversacion.

El modelo base Qwen3.6-35B-A3B es la primera variante abierta de la serie Qwen3.6, orientada a coding agentico, razonamiento a nivel de repositorio y preservacion del contexto de razonamiento entre turnos. El finetune de LemonTea03 anade el sufijo terminal-pivot-yoro, lo que sugiere un ajuste orientado a entornos de terminal, aunque no se proporcionan detalles sobre el dataset ni el procedimiento de ajuste.

Es relevante porque combina una ventana de contexto nativa de 262.144 tokens (extensible hasta 1.010.000), un diseno MoE eficiente en computo (3B activos sobre 35B totales) y licencia Apache 2.0, lo que facilita su adopcion en pipelines de agentes y despliegue en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Causal Language Model con Vision Encoder; MoE hibrido con Gated DeltaNet y Gated Attention |
| Parametros totales | 35.951.822.704 |
| Parametros activos | 3B (8 expertos enrutados + 1 compartido de 256) |
| Longitud de contexto | 262.144 tokens nativos, extensible hasta 1.010.000 |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (repo de 71,9 GB) |

## Arquitectura y entrenamiento

El modelo emplea un layout hibrido de 40 capas organizado como 10 x (3 x (Gated DeltaNet -> MoE) -> 1 x (Gated Attention -> MoE)). Las capas Gated DeltaNet usan atencion lineal con 32 cabezas para V y 16 para QK, dimension de cabeza 128. Las capas Gated Attention usan 16 cabezas para Q y 2 para KV, dimension de cabeza 256 y dimension de Rotary Position Embedding de 64. La dimension oculta es 2048 y el embedding de tokens es de 248.320 (con padding). El bloque MoE cuenta con 256 expertos, de los que se activan 8 enrutados mas 1 compartido, con dimension intermedia de experto 512. Incluye MTP (multi-token prediction) entrenado con multi-steps.

El modelo base paso por pre-entrenamiento y post-entrenamiento, con foco declarado en coding agentico, flujos de frontend, razonamiento a nivel de repositorio y una nueva opcion de "Thinking Preservation" que retiene el contexto de razonamiento de mensajes historicos. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplico RLHF o DPO. El finetune terminal-pivot-yoro no documenta su procedimiento de ajuste en la informacion disponible.

## Capacidades

- Generacion de texto y razonamiento conversacional multi-turno.
- Capacidades de vision mediante codificador de imagen (pipeline image-text-to-text).
- Coding agentico: resolucion de tareas de software a nivel de repositorio y flujos de frontend.
- Razonamiento multi-paso y preservacion del contexto de razonamiento entre turnos (Thinking Preservation).
- Uso previsto en entornos de terminal (segun el sufijo del finetune).
- Compatibilidad con transformers, vLLM, SGLang y KTransformers.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible (idiomas no declarados).

## Casos de uso

- Asistente de programacion en terminal: el modelo puede integrarse en CLIs de desarrollo para interpretar comandos, sugerir correcciones y mantener contexto de sesiones largas gracias a los 262.144 tokens de ventana.
- Agente de resolucion de issues en repositorios: con SWE-bench Verified de 73,4 en el modelo base, es adecuado para pipelines que reciben un issue y proponen un parche verificable.
- Automatizacion de flujos de frontend: el modelo base declara mejoras especificas en workflows de frontend, por lo que sirve para generar y depurar componentes de interfaz.
- Analisis de imagenes con texto asociado: al incluir vision encoder, puede procesar capturas de pantalla o diagramas junto a instrucciones textuales.
- Desarrollo iterativo con memoria de razonamiento: la opcion de Thinking Preservation reduce el coste de repetir contexto en sesiones de depuracion largas.
- Despliegue en produccion con vLLM o SGLang: la arquitectura MoE con 3B activos permite servir el modelo con menor coste computacional por token que un denso de 35B.
- Evaluacion de codigo multilingue: SWE-bench Multilingual de 67,2 en el base lo hace util para tareas de reparacion en varios lenguajes.

## Benchmarks y rendimiento

Resultados del modelo base Qwen3.6-35B-A3B publicados en la model card (el finetune no aporta benchmarks propios):

| Benchmark | Qwen3.5-27B | Gemma4-31B | Qwen3.5-35BA3B | Gemma4-26BA4B | Qwen3.6-35BA3B |
|---|---|---|---|---|---|
| SWE-bench Verified | 75,0 | 52,0 | 70,0 | 17,4 | 73,4 |
| SWE-bench Multilingual | 69,3 | 51,7 | 60,3 | 17,3 | 67,2 |
| SWE-bench Pro | 51,2 | 35,7 | 44,6 | 13,8 | 49,5 |
| Terminal-Bench 2.0 | no disponible | no disponible | no disponible | no disponible | no disponible |

No se han publicado resultados de benchmarks del finetune terminal-pivot-yoro en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 35,95B parametros totales, en BF16 se requeririan aproximadamente 72 GB de pesos, y en cuantizacion de 4 bits alrededor de 18-20 GB (estimacion orientativa, no confirmada por el autor).
- GPU recomendadas: no disponible en la informacion proporcionada; por tamano, encajan A100 80GB, H100 80GB o configuraciones multi-GPU para precision completa.
- Cabe en consumer GPU: no disponible; en cuantizacion agresiva podria caber en GPUs de 24 GB, pero no hay datos confirmados.
- Opciones de despliegue: transformers, vLLM, SGLang y KTransformers (declarados en la model card).
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | SWE-bench Verified | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.6-35B-A3B (base) | 35B totales / 3B activos | 262.144 (ext. 1.010.000) | 73,4 | Apache 2.0 | Hugging Face |
| Qwen3.5-35BA3B | 35B totales / 3B activos | no disponible | 70,0 | no disponible | Hugging Face |
| Gemma4-31B | 31B | no disponible | 52,0 | no disponible | no disponible |
| Gemma4-26BA4B | 26B totales / 4B activos | no disponible | 17,4 | no disponible | no disponible |

El finetune terminal-pivot-yoro hereda la arquitectura y licencia del base, pero no dispone de benchmarks propios para comparar su rendimiento frente a estas alternativas.

## Limitaciones y advertencias

- El finetune no documenta dataset, hiperparametros ni evaluacion; su comportamiento real frente al base es desconocido.
- Riesgo de alucinacion inherente a modelos de lenguaje; no hay datos especificos del finetune.
- Sesgos conocidos: no disponible.
- Idiomas soportados: no declarados, lo que impide garantizar cobertura multilingue.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene verificar la licencia del modelo base y de los datos de ajuste.
- El repositorio tiene 0 descargas y 0 likes, sin validacion de la comunidad.
- La informacion de benchmarks corresponde al modelo base, no al finetune; no debe asumirse equivalencia de rendimiento.
- El sufijo terminal-pivot-yoro sugiere un ajuste especializado que podria degradar capacidades generales fuera de su dominio.

## Enlaces

- Hugging Face: https://huggingface.co/LemonTea03/Qwen3.6-35B-A3B-terminal-pivot-yoro
- Modelo base: https://huggingface.co/Qwen/Qwen3.6-35B-A3B
- Blog de Qwen3.6-35B-A3B: https://qwen.ai/blog?id=qwen3.6-35b-a3b
- Qwen Chat: https://chat.qwen.ai
