# mevlanayalcin/halo-patchguard-ministral3-8b-wc-grpo-lora

## Resumen

PatchGuard-Ministral3-8B es un adaptador LoRA de segunda etapa (Stage 2) construido sobre el modelo Mistral Ministral-3-8B-Instruct-2512-BF16. Lo desarrolla el usuario mevlanayalcin en el contexto de la competición White Circle Halo (pista `ft-mistral`) y está entrenado con la herramienta Halo 1.3.0 sin modificaciones. El adaptador se aplica sobre la fusión BF16 del modelo base con un adaptador de primera etapa (SFT), de modo que el pipeline completo requiere componer dos LoRA en secuencia antes de evaluar.

El objetivo declarado es el post-entrenamiento de un modelo de 8.000 millones de parámetros orientado a tareas de seguridad y parcheo de código (PatchGuard), con un entrenamiento de refuerzo GRPO/DAPO sobre políticas de la competición. El adaptador es de atención exclusivamente y ocupa solo 0,1 GB, lo que refleja que se trata de pesos delta de bajo rango, no de un modelo completo.

La relevancia es limitada y muy específica: es un artefacto de competición con 5 descargas y sin licencia declarada, útil como referencia de receta de post-entrenamiento (SFT + GRPO offline con DAPO) más que como modelo de producción. No hay información publicada sobre idiomas, licencia ni benchmarks estándar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (base Ministral-3-8B-Instruct); adaptador LoRA de atención |
| Parametros totales | 8.000 millones (modelo base); adaptador LoRA de bajo rango (tamaño de repo 0,1 GB) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (heredada del base Ministral-3-8B-Instruct-2512-BF16) |
| Tipos de cuantizacion | no disponible (pesos del adaptador en safetensors; el base se distribuye en BF16) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se monta sobre Ministral-3-8B-Instruct-2512-BF16, un transformer decoder-only de 8.000 millones de parámetros. El LoRA es de atención exclusivamente y se compone en dos etapas: primero se fusiona el adaptador Stage 1 (SFT regularizado) sobre el base en BF16 y después se aplica este adaptador Stage 2. El repositorio incluye un script `merge_and_compose.py` que automatiza ambas fusiones y un `evaluate.py` para la evaluación con semillas 42, 1337 y 2026.

El entrenamiento de Stage 2 usó Halo Offline GRPO con DAPO sobre una única GPU Modal B200. Se muestrearon 960 respuestas de 160 prompts, puntuadas con White Circle y comprobaciones de sintaxis, reteniendo 142 grupos. El estado del entrenador registra 107 pasos y un learning rate máximo de 1e-5. La receta embebida dejó `kl_beta` en el valor por defecto de Halo 1.3.0, 0.0. El dataset asociado contiene prompts saneados, pero las respuestas temporales y las recompensas no están disponibles. El autor advierte que un ID de política de calidad del entrenador histórico difiere de la configuración guardada y que el efecto sobre las recompensas históricas es desconocido.

## Capacidades

- Generación de texto y razonamiento heredados del base Ministral-3-8B-Instruct.
- Generación y parcheo de código Python: el evaluador ejecuta el código generado, según indica la model card.
- Resolución de tareas de seguridad y políticas de la competición White Circle (20 políticas).
- Entrenamiento con señales de recompensa verificables (RLVR) mediante GRPO/DAPO.
- Tool calling y function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible de forma explícita.
- Capacidades multilingües: no disponible.
- Modo thinking, visión o audio: no disponible.

## Casos de uso

- Investigación en post-entrenamiento con RL: el adaptador sirve como referencia reproducible de una receta GRPO offline con DAPO sobre un modelo de 8B, útil para estudiar la estabilidad del entrenamiento con `kl_beta=0.0` y pocos pasos (107).
- Evaluación de pipelines de fusión de adaptadores: el script `merge_and_compose.py` permite reproducir la composición de dos LoRA en secuencia, un escenario habitual al apilar SFT y RL.
- Generación de parches de código en entornos controlados: el modelo está orientado a tareas de parcheo y el evaluador ejecuta el código generado, por lo que encaja en bancos de pruebas aislados y desechables.
- Análisis de seguridad de código: las 20 políticas de White Circle apuntan a la detección y corrección de patrones inseguros en código Python, aplicable a revisiones automatizadas en CI con sandbox.
- Estudio de la degradación de capacidades generales: los datos del autor muestran que la puntuación general subió de 78,92 % a 87,19 % tras Stage 1 y se mantuvo tras Stage 2, lo que permite analizar la retención de capacidades tras RL.
- Reproducción de experimentos de competición: con acceso a la rama `ft-mistral` del repositorio Halo, se puede replicar el pipeline completo de entrenamiento y evaluación con las tres semillas indicadas.

## Benchmarks y rendimiento

| Metrica | Base | Stage 1 (SFT) | Stage 2 (GRPO LoRA) |
|---|---|---|---|
| Tareas de evaluación superadas (79 tareas, 3 semillas) | 110/237 (46,41 %) | 237/237 | 237/237 |
| Puntuación de capacidad general | 78,92 % | 87,19 % | 87,19 % |
| Sonda de selección de seguridad | 8/16 | no disponible | 7/16 |

El autor advierte que las tareas de evaluación comparten ocho familias con el entrenamiento y que la selección estuvo informada, por lo que los resultados no son comparables con benchmarks estándar como MMLU o HumanEval. Stage 2 no aportó ganancia incremental medible sobre Stage 1 en la métrica principal.

## Requisitos de hardware

- El adaptador pesa 0,1 GB; el modelo base en BF16 requiere aproximadamente 16 GB de VRAM solo para pesos.
- Para la fusión y evaluación se necesita una GPU con al menos 24 GB de VRAM (RTX 4090, A100 40 GB, H100) para trabajar en BF16 sin cuantizar.
- El entrenamiento original se realizó en una Modal B200; no se dispone de datos de latencia ni throughput.
- Cabe en GPU de consumo (RTX 4090) si se cuantiza el base fusionado a 8 o 4 bits, aunque el adaptador debe fusionarse antes en BF16.
- Opciones de despliegue: PEFT sobre transformers para cargar el adaptador; tras la fusión, vLLM, TGI o llama.cpp con GGUF del modelo fusionado. No se han publicado configuraciones específicas.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| PatchGuard-Ministral3-8B (este) | 8B (base) + LoRA | no disponible | no disponible | Hugging Face, 5 descargas |
| Ministral-3-8B-Instruct-2512-BF16 | 8B | no disponible | no disponible | Hugging Face (modelo base) |
| Mistral 7B Instruct | 7B | 32k (según versión) | Apache 2.0 (versiones abiertas) | Hugging Face, amplia adopción |
| Llama 3.1 8B Instruct | 8B | 128k | Llama 3.1 Community License | Hugging Face, amplia adopción |

La comparación con alternativas de la misma categoría es limitada porque no hay benchmarks estándar publicados para este adaptador y su licencia no está declarada.

## Limitaciones y advertencias

- Licencia no declarada: no se puede asumir uso comercial permitido; hay que contactar con el autor o revisar la licencia del base.
- Resultados de evaluación sesgados: las tareas comparten familias con el entrenamiento y la selección fue informada, por lo que el 100 % de acierto no es extrapolable.
- Stage 2 no aportó mejora medible sobre Stage 1 en la métrica principal y la sonda de seguridad bajó de 8/16 a 7/16.
- Un ID de política de calidad del entrenador histórico difiere de la configuración guardada; el impacto en las recompensas es desconocido.
- Las respuestas y recompensas del entrenamiento no están disponibles, lo que dificulta la auditoría del proceso.
- El replay opcional puede realizar hasta 960 llamadas de pago por intento de worker, con cargos repetidos si hay reinicios.
- El evaluador ejecuta código Python generado: debe usarse en entornos aislados y desechables, sin credenciales ni montajes privados.
- Riesgo de alucinación y sesgos: no evaluado en la información disponible.
- Idiomas soportados no declarados; no se recomienda su uso multilingüe sin validación previa.

## Enlaces

- Adaptador en Hugging Face: https://huggingface.co/mevlanayalcin/halo-patchguard-ministral3-8b-wc-grpo-lora
- Adaptador Stage 1: https://huggingface.co/mevlanayalcin/halo-patchguard-ministral3-8b-lora
- Dataset: https://huggingface.co/datasets/mevlanayalcin/halo-patchguard-ministral3-8b-dataset
- Modelo base: https://huggingface.co/mistralai/Ministral-3-8B-Instruct-2512-BF16
- Rama ft-mistral del repositorio Halo: https://github.com/mevlanayalcin/halo/tree/ft-mistral
- Receta y limitaciones (SUBMISSION.md): https://github.com/mevlanayalcin/halo/blob/ft-mistral/competition/SUBMISSION.md
