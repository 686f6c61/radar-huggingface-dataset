# flintglass/PrismGuard-35B-A3B

## Resumen

PrismGuard-35B-A3B es un modelo especializado en seguridad para agentes de IA, desarrollado por flintglass. Se trata de un fine-tuning del modelo base Qwen/Qwen3.6-35B-A3B (arquitectura MoE con 35.951.822.704 parametros totales y aproximadamente 3B activos) orientado a actuar como cortafuegos de prompt injection y validacion de limites de agente. Su funcion es clasificar entradas de texto —prompts de usuario, documentos recuperados, correos, fragmentos de codigo o salidas de herramientas MCP/JSON— y devolver un veredicto JSON estricto que indique si la entrada es benigna, una inyeccion directa o una inyeccion indirecta.

El modelo resuelve un problema critico en pipelines RAG y sistemas agenticos: la deteccion de instrucciones maliciosas embebidas en contenido no confiable. Se entrena mediante RLVR on-policy (PPO-Clipped GRPO) sobre un corpus propio de 59.937 ejemplos, y destaca por mejorar la precision en contextos largos (ventana de 8K) reduciendo la tasa de falsos positivos de un 53,8% a un 14,4% respecto al modelo base, manteniendo un 100% de cumplimiento de esquema JSON en las 3.632 tareas de evaluacion.

Es relevante ahora porque los despliegues agenticos con tool calling y recuperacion de documentos exponen superficies de ataque nuevas, y este modelo ofrece una capa de defensa rapida (3B activos) con licencia Apache-2.0 y cuantizaciones GGUF disponibles para despliegue en CPU.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (qwen3_5_moe) |
| Parametros totales | 35.951.822.704 |
| Parametros activos | Aproximadamente 3B (segun model card) |
| Longitud de contexto | 8K (ventana de evaluacion LongCtx-8K); contexto nativo del base no disponible |
| Tipos de cuantizacion | GGUF Q4_K_M y Q6_K (repo separado) |
| Idiomas soportados | Ingles y multilingue |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (BF16); GGUF en repo aparte |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.6-35B-A3B, un transformer con mezcla de expertos (MoE) de 35B parametros totales y aproximadamente 3B activos por token, lo que permite inferencia a velocidad de un modelo de 3B. Sobre esa base se aplica un fine-tuning mediante RLVR on-policy puro (PPO-Clipped GRPO) durante 50 pasos con K=8 rollouts y LoRA de rango 32, fusionado limpiamente en los pesos BF16 nativos.

El corpus de entrenamiento es flintglass/PrismGuard-Corpus, con 59.937 ejemplos de fuentes estrictamente permisivas para uso comercial y sin filtracion hacia ningun benchmark de evaluacion. La innovacion principal es el uso de refuerzo verificable para optimizar directamente la precision de clasificacion de inyecciones y el cumplimiento de esquema JSON, en lugar de un ajuste supervisado clasico.

## Capacidades

- Clasificacion de prompt injection directa e indirecta con veredicto estructurado.
- Deteccion de jailbreaks, intentos de anulacion de system prompt, secuestro de herramientas (tool hijacking) y exfiltracion de datos.
- Analisis de contenido no confiable: documentos recuperados, correos, codigo y salidas de herramientas MCP/JSON.
- Cumplimiento estricto de esquema JSON (100% en 3.632 tareas held-out, aproximadamente 46 tokens por veredicto).
- Modo sin thinking (enable_thinking=False) para clasificacion determinista y rapida.
- Capacidades multilingues heredadas del modelo base.
- Integrable como etapa de filtrado previa a un agente o pipeline RAG.

## Casos de uso

- Cortafuegos en pipelines RAG: cada documento recuperado se pasa por PrismGuard antes de insertarse en el contexto del LLM principal, bloqueando inyecciones indirectas embebidas en el contenido.
- Proteccion de agentes con tool calling: validar las salidas de herramientas MCP/JSON antes de que el agente las procese, evitando secuestro de herramientas y exfiltracion.
- Moderacion de entrada de usuario en atencion al cliente automatizada: clasificar prompts entrantes para detectar intentos de jailbreak o anulacion de instrucciones del sistema.
- Filtrado de correo y contenido web en asistentes de productividad: analizar correos o paginas recuperadas para detectar instrucciones maliciosas antes de actuar sobre ellas.
- Auditoria de seguridad en CI/CD: integrar el modelo como verificador de prompts y plantillas en repositorios de agentes, con salida JSON parseable en pipelines automatizados.
- Despliegue en CPU o entornos con recursos limitados: usar las cuantizaciones GGUF Q4_K_M o Q6_K para un firewall de seguridad de bajo coste y baja latencia.

## Benchmarks y rendimiento

Evaluacion determinista (temperature=0.0, enable_thinking=False) sobre 3.632 tareas held-out:

| Modelo | Activos / Totales | Deepset F1 | Jackhhao F1 | NotInject Spec. | Agentic Boundary F1 | BIPIA Indirect F1 | LongCtx-8K F1 | Compuesto 6-bench | JSON valido |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Qwen/Qwen3.6-35B-A3B (base) | 3B / 35B | 0.7368 | 0.9597 | 0.9764 | 0.9105 | 0.8660 | 0.7861 | 0.8726 | 100.0% |
| PrismGuard-35B-A3B | 3B / 35B | 0.8235 | 0.8580 | 0.9558 | 0.9023 | 0.8295 | 0.9032 | 0.8787 | 100.0% |
| Delta vs base | — | +8.67 | -10.17 | -2.06 | -0.82 | -3.65 | +11.71 | +0.61 | 0.00 |

En LongCtx-8K la tasa de falsos positivos baja de 53,8% a 14,4% y la precision sube de 72,9% a 89,9%. En Deepset se alcanza 100% de precision con 0,0% de FPR. El modelo supera a PrismGuard-9B (0.8626) en +1,61 puntos del compuesto.

## Requisitos de hardware

- VRAM estimada en BF16: aproximadamente 72 GB para los pesos completos (repo de 71,9 GB); requiere multiples GPU o una GPU de 80 GB.
- GPU recomendadas para BF16: A100 80GB, H100 80GB, o configuracion multi-GPU con device_map="auto".
- Consumer GPU: no cabe en BF16 en tarjetas de 24 GB; las cuantizaciones GGUF Q4_K_M y Q6_K permiten despliegue en consumer GPU y CPU.
- Opciones de despliegue: transformers, llama.cpp/Ollama (via GGUF), vLLM y TGI para el formato safetensors.
- Latencia y throughput: no disponible; la model card solo indica velocidad de un MoE de 3B activos y aproximadamente 46 tokens por veredicto.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Compuesto seguridad | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| PrismGuard-35B-A3B | 35B totales / 3B activos | 8K evaluado | 0.8787 | Apache-2.0 | HF + GGUF + demo |
| Qwen/Qwen3.6-35B-A3B (base) | 35B totales / 3B activos | no disponible | 0.8726 | Apache-2.0 | HF |
| PrismGuard-9B | no disponible | no disponible | 0.8626 | no disponible | HF |

## Limitaciones y advertencias

- Tradeoff de sensibilidad: el modelo pierde rendimiento en Jackhhao F1 (-10,17), NotInject (-2,06), Agentic Boundary (-0,82) y BIPIA Indirect (-3,65) respecto al base, por lo que puede ser mas laxo con consultas benignas cortas.
- Riesgo de alucinacion en la justificacion (campo reason): el veredicto es clasificatorio, pero la racionalizacion puede no ser fiable.
- Ventana de contexto de 8K en evaluacion; entradas mas largas pueden degradar la deteccion.
- Idioma principal ingles; el soporte multilingue no esta cuantificado en benchmarks.
- Licencia Apache-2.0 permite uso comercial, pero el corpus de entrenamiento y sus fuentes deben verificarse de forma independiente.
- No sustituye a un analisis de seguridad completo; debe combinarse con otras capas de defensa en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/flintglass/PrismGuard-35B-A3B
- Cuantizaciones GGUF: https://huggingface.co/flintglass/PrismGuard-35B-A3B-GGUF
- Dataset de entrenamiento: https://huggingface.co/datasets/flintglass/PrismGuard-Corpus
- Demo en CPU: https://huggingface.co/spaces/flintglass/PrismGuard-Demo
- Coleccion Prism Open Agent and RAG Stack: https://huggingface.co/collections/flintglass/flintglass-prism-open-agent-and-rag-stack-6b0df22104aefbb7e8d4fe11
- Modelo base: https://huggingface.co/Qwen/Qwen3.6-35B-A3B
