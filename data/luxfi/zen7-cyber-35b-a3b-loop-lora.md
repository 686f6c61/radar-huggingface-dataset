# luxfi/zen7-cyber-35b-a3b-loop-lora

## Resumen

Zen 7 Cyber 35B-A3B · LoRA and recurrence adapters (edición Lux Network) es un paquete de adaptadores publicado por luxfi que se aplica sobre el modelo base `zenlm/zen7-cyber-35b-a3b-loop-lora`, un transformer con arquitectura MoE de 35B de parámetros totales y 3B activos, especializado en ciberseguridad y AppSec. El repositorio no contiene los pesos base: incluye únicamente dos ficheros de adaptadores en formato safetensors para la librería MLX, que suman 44.592.110 bytes (aproximadamente 44,6 MB).

El paquete combina un adaptador LoRA (20.076.542 bytes) y un adaptador de recurrencia o "loop" (24.515.568 bytes), lo que sugiere un ajuste fino orientado a un transformer con mecanismo de iteración recurrente sobre capas. La edición está orientada a nodos L0/L1 de Lux Network, con atestación post-cuántica e inferencia verificable on-chain, y se distribuye bajo licencia Apache-2.0.

Su relevancia es limitada pero específica: permite reproducir el ajuste ciber/AppSec del modelo Zen 7 sobre Apple Silicon mediante MLX sin redistribuir los pesos completos. Al no publicarse benchmarks ni el modelo base estar incluido, la ficha debe entenderse como documentación de un artefacto de adaptadores y no de un modelo autónomo listo para producción.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer MoE con adaptador de recurrencia (looped-transformer) |
| Parámetros totales | 35B nominales (heredados del nombre del modelo base; no verificable en este repo) |
| Parámetros activos | 3B nominales (heredados del nombre del modelo base; no verificable en este repo) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | El modelo base referenciado es Zen 7 MLX 3-bit (según la card); este repo solo distribuye adaptadores |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 (adaptador LoRA); el adaptador de recurrencia se atribuye a sliderforthewin/Looped-Zen 7 35B-A3B bajo MIT |
| Formato de pesos | safetensors (MLX): `adapters.safetensors` y `loop_adapter_mlx.safetensors` |

## Arquitectura y entrenamiento

El modelo subyacente es un transformer con mezcla de expertos (MoE) de 35B de parámetros totales y 3B activos, según la nomenclatura del identificador. Sobre esa base se aplican dos adaptadores: uno LoRA convencional y otro de recurrencia (`loop_adapter_mlx`), lo que apunta a una variante "looped" en la que determinadas capas se ejecutan de forma iterativa para aumentar la capacidad efectiva de cómputo sin incrementar el número de parámetros.

No se detalla la composición del dataset de entrenamiento en esta model card. Se declara como fuente de datos y configuración el repositorio `hanzoai/zen-agentic-dataset` (commit `935aaa93a52055ee78cb96961c42dcf95a9a6533`), lo que indica un ajuste orientado a tareas agénticas. El modelo fundacional de referencia es Zen 7 35B-A3B (commit `c93e56b88723044caa5fb44d752795e41f7a0cc8`). La card indica explícitamente que no se incluye ningún benchmark independiente para el modelo combinado y que la certificación de formatos emparejados no está verificada. No se reporta información sobre RLHF, DPO ni número de tokens de entrenamiento.

## Capacidades

- Generación de texto con pipeline `text-generation`.
- Especialización declarada en ciberseguridad y AppSec (etiquetas `cyber`, `appsec`).
- Orientación agéntica derivada del dataset `zen-agentic-dataset`, aunque no se enumeran capacidades concretas de tool calling.
- Ejecución sobre Apple Silicon mediante MLX.
- Integración con atestación post-cuántica e inferencia verificable on-chain en Lux Network (según la descripción de la edición).
- Capacidades multilingües: no disponible.
- Modo de razonamiento explícito (thinking): no disponible.

## Casos de uso

- Auditoría estática de código con foco en seguridad: aplicar el adaptador sobre el base Zen 7 (3-bit MLX) para revisar repositorios y señalar patrones de vulnerabilidad en entornos Apple Silicon locales, gracias a su ajuste AppSec específico.
- Asistencia a revisión de pull requests: desplegar el paquete en un Mac Studio/Mac Pro vía MLX y exponer un endpoint local que ejecute resúmenes y alertas sobre diffs, evitando enviar código sensible a servicios en la nube.
- Investigación en transformadores recurrentes: el adaptador `loop_adapter_mlx.safetensors` permite reproducir experimentos de looped-transformer sobre un MoE 35B-A3B sin reentrenar desde cero, útil en estudios de eficiencia de profundidad efectiva.
- Inferencia verificable on-chain en nodos Lux Network: usar los adaptadores junto con el base cuantizado y los mecanismos de atestación post-cuántica de Lux para servir respuestas auditables a consumidores en cadena.
- Generación de reglas y firmas de detección: fine-tune ligero para producir YARA/Sigma rules a partir de descripciones textuales, aprovechando la especialización cyber.
- Banchmarking de la interacción LoRA + recurrencia: emplear el repo como punto de partida reproducible en pipelines de evaluación interna de precisión y latencia en distintas cuantizaciones MLX.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card advierte explícitamente de que no se incluye ningún benchmark independiente para el modelo combinado.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible con precisión; el base referenciado es de 35B parámetros en cuantización 3-bit MLX, lo que suele situar el peso en el entorno de decenas de GB sin incluir KV cache.
- GPU recomendadas: Apple Silicon (MLX) como plataforma objetivo declarada; modelos con memoria unificada amplia (Mac Studio/Mac Pro de 64 GB o más) como escenario habitual para un MoE 3-bit de este tamaño.
- Cabe en consumer GPU: no está confirmado; en GPU NVIDIA no se ofrece soporte directo en este repo (formato MLX). En Apple Silicon consumer equivalente a MacBook Pro de gama alta puede ser ajustado y depende de la cuantización.
- Opciones de despliegue: MLX (`mlx-lm` y similares); vLLM, llama.cpp, Ollama o TGI no se mencionan ni se garantizan para este paquete.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| zenlm/zen7-cyber-35b-a3b-loop-lora | 35B (3B activos, según nombre) | No disponible | Apache-2.0 (según card) | Hugging Face (Zen LM) | Modelo base sobre el que se aplican los adaptadores |
| zenlm/zen7-35b-a3b-mlx-3bit | 35B MoE 3-bit | No disponible | No disponible en esta ficha | Hugging Face (Zen LM) | Base cuantizado referenciado en la card |
| sliderforthewin/Looped-Zen 7 35B-A3B | 35B MoE con recurrencia | No disponible | MIT | Hugging Face | Autor original del adaptador de recurrencia |

No se dispone de datos de rendimiento para establecer comparaciones cuantitativas con alternativas de la misma categoría.

## Limitaciones y advertencias

- El repositorio no incluye los pesos base; el ajuste solo es utilizable si se dispone del modelo Zen 7 35B-A3B MLX 3-bit en la revisión correcta (`0616102dbedf4746b6f5174344029de1a59f9a6e`). Una revisión distinta puede contener pesos incompatibles.
- No se han publicado benchmarks; el rendimiento real del modelo combinado no está verificado.
- La card reconoce que no existe certificación de formatos emparejados y no incluye un fichero LICENSE independiente en el repo.
- La licencia Apache-2.0 se declara para el adaptador LoRA, mientras que el adaptador de recurrencia se atribuye a un tercero bajo MIT; conviene revisar la NOTICE antes de uso comercial.
- Formato exclusivamente MLX: no hay soporte documentado para GGUF, vLLM o llama.cpp en este repositorio.
- Riesgo de alucinación y sesgos: no evaluados en la información disponible, por lo que deben medirse en despliegues propios.
- Idiomas soportados y longitud de contexto no declarados; no asumir capacidades multilingües ni ventanas largas sin validación empírica.
- Especialización AppSec/cyber: no sustituye auditorías humanas; cualquier salida debe revisarse antes de aplicar en producción.

## Enlaces

- [Hugging Face: luxfi/zen7-cyber-35b-a3b-loop-lora](https://huggingface.co/luxfi/zen7-cyber-35b-a3b-loop-lora)
- [Modelo base: zenlm/zen7-cyber-35b-a3b-loop-lora](https://huggingface.co/zenlm/zen7-cyber-35b-a3b-loop-lora)
- [Base cuantizado: zenlm/zen7-35b-a3b-mlx-3bit](https://huggingface.co/zenlm/zen7-35b-a3b-mlx-3bit)
- [NOTICE del repositorio original](https://huggingface.co/zenlm/zen7-cyber-35b-a3b-loop-lora/raw/main/NOTICE)
- [SHA256SUMS](https://huggingface.co/zenlm/zen7-cyber-35b-a3b-loop-lora/raw/main/SHA256SUMS)
- [Lux Network](https://lux.network)
- [Zen LM](https://zenlm.io)
- [Hanzo AI](https://hanzo.ai)
- [Zoo Labs Foundation](https://zoo.ngo)
