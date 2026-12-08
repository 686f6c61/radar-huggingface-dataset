# johnhalloran/qwenputer-0.8b-chip8-mlx-rl

## Resumen

qwenputer-0.8b-chip8-mlx-rl es un modelo experimental desarrollado por John T. Halloran que combina un LLM compacto (Qwen3.5-0.8B) con un circuito CHIP-8 compilado y diferenciable, sometido después a 100 pasos de GRPO (reinforcement learning) en MLX. El objetivo no es construir un chatbot generalista, sino demostrar que un modelo pequeño puede delegar aritmética exacta en un sustrato simbólico ejecutable (el intérprete CHIP-8 actúa como herramienta interna) y que el RL puede corregir los errores residuales de esa integración.

La relevancia reside en su enfoque híbrido neuro-simbólico: en lugar de pedir al transformer que "aprenda" a sumar, el modelo emite tokens especiales que disparan operaciones del circuito CHIP-8, cuyos resultados vuelven al contexto. Tras el RL, el modelo alcanza 100% de acierto en 440 problemas sintéticos de suma, resta y multiplicación de 2 a 12 dígitos, incluidos los rangos de 7-12 dígitos nunca vistos en entrenamiento. Es un resultado acotado al dominio, pero ilustra una vía para aritmética verificable en modelos pequeños.

El modelo tiene 1.794.664.032 parámetros totales (frente a los 752M del Qwen3.5-0.8B original, por el ensanchamiento de hidden size a 1664 y el vocabulario ampliado a 257.088 tokens), se distribuye en safetensors en bf16 sin cuantizar (repo de 3,7 GB) y usa licencia Apache 2.0. Es un artefacto de investigación, no un modelo de producción general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Qwen3.5 con 13 capas CHIP-8 compiladas antepuestas (híbrido neuro-simbólico), hidden size 1664 |
| Parametros totales | 1.794.664.032 (1,79B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en bf16, sin cuantizar) |
| Idiomas soportados | no disponible (entrenado para aritmética sintética en inglés técnico) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (bf16); adaptador LoRA original en `adapters/` |
| Vocabulario | 257.088 tokens (8.708 tokens CHIP-8 añadidos) |
| Capas | 13 CHIP-8 + 24 Qwen3.5 |
| Modelo base | johnhalloran/qwenputer-0.8b-chip8-mlx |
| Librería | mlx |

## Arquitectura y entrenamiento

El modelo parte de un merge upstream (divagr18/qwenputer, MIT) que antepone 13 capas CHIP-8 compiladas a las 24 capas de Qwen3.5-0.8B, ensancha el hidden size a 1664, añade 8.708 tokens CHIP-8 al vocabulario y silencia a Qwen sobre esos tokens. El circuito implementa suma, resta y multiplicación exactas; el LLM decide cuándo invocarlo emitiendo tokens de traza que el intérprete ejecuta. El merge costó aproximadamente 1h25 en un solo hilo de CPU.

Sobre esa base se aplicó GRPO implementado desde cero en MLX (sin TRL): 8 prompts × 8 muestras por paso, ventajas normalizadas por grupo, policy gradient a nivel de token, sin KL, una actualización on-policy por paso y descarte de grupos con varianza de recompensa nula. Total: 100 pasos, 800 problemas distintos, 6.400 rollouts, semilla 0. Los datos son sintéticos y se generan al vuelo con el formato `Compute {a} {op} {b}.`, con operandos de igual número de dígitos entre 2 y 6 (resta ordenada para resultado no negativo). La recompensa es binaria: 1 si el entero final coincide con la respuesta, 0 en caso contrario.

El detalle técnico clave es la LoRA enmascarada: una LoRA estándar destruye el circuito (los gradientes alcanzan ~6e8 a través de las ganancias de la normalización final), por lo que la adaptación se restringe a las dimensiones propias de Qwen (< 1024), truncando por tamaño las filas de salida de algunas matrices. La LoRA tiene rango 16, escala 4, AdamW con lr 1e-5, grad-clip 1.0, 11,8M parámetros entrenables solo en las 24 capas de Qwen, con las capas CHIP-8 congeladas. Los tokens de traza del circuito se enmascaran de la pérdida (permanecen en contexto). Entrenamiento en un Mac M2: 49,6 s por paso (~83 minutos), pico de 11,1 GB en rollouts y 9,6 GB en entrenamiento, con gradient checkpointing por capa, caché de BIOS y prompt estático, y un Gated-DeltaNet diferenciable por chunks que sustituye el bucle por token de mlx_lm.

## Capacidades

- Aritmética exacta de suma, resta y multiplicación con operandos de igual longitud de 2 a 12 dígitos, delegando en el circuito CHIP-8.
- Tool use interno: emisión de tokens que disparan operaciones del intérprete CHIP-8 y reincorporación del resultado al contexto.
- Razonamiento de un solo paso orientado a invocar la herramienta correcta (el RL corrigió principalmente la selección errónea de resta).
- Generalización a longitudes de 7-12 dígitos no vistas en entrenamiento (100% en el set evaluado).
- Generación de texto general: heredada de Qwen3.5-0.8B, pero no evaluada tras el RL.
- Capacidades multilingües: no evaluadas; el entrenamiento es exclusivamente sintético en inglés técnico.
- Modo thinking, visión, audio, agentes multi-paso: no disponibles.

## Casos de uso

- Verificación aritmética en pipelines de datos: usar el modelo como comprobador de sumas, restas y multiplicaciones en registros estructurados, aprovechando el 100% de acierto en el dominio evaluado para detectar discrepancias antes de ingerir datos.
- Investigación en neuro-simbólico: servir de banco de pruebas reproducible para estudiar cómo el RL corrige la interfaz entre un LLM y un intérprete simbólico, con harness y tests públicos en el repositorio del autor.
- Enseñanza de integración LLM-herramienta: ejemplo didáctico de tool calling interno con tokens dedicados y enmascarado de pérdida, útil en cursos de ML aplicado.
- Prototipado de calculadoras verificables: base para extender el enfoque a otras operaciones (división, módulo, gcd) compilando nuevos circuitos y repitiendo el ciclo de GRPO.
- Evaluación de técnicas de RL en hardware de consumo: el run completo cabe en un Mac con 32 GB, lo que permite reproducir experimentos de GRPO sin clúster.
- Estudio de fusión de adaptadores: la rutina `qwenputer_mlx.fuse` y el adaptador original en `adapters/` permiten analizar cómo se preserva el circuito al fusionar la LoRA.
- Benchmark de eficiencia neuro-simbólica: comparar coste por respuesta correcta (GFLOPs, latencia) entre el modo plano y el modo con circuito en distintas cargas.

## Benchmarks y rendimiento

Resultados del autor con decodificación greedy sobre un set fijado por semilla: 40 problemas por longitud de dígitos, de 2 a 12, con suma/resta/multiplicación de operandos de igual longitud (440 problemas). Las longitudes 7-12 no se vieron en entrenamiento.

| Dígitos | Qwen plano antes | Qwen plano tras RL | CHIP-8 antes | CHIP-8 tras RL (este modelo) |
|---|---|---|---|---|
| 2 (visto) | 88% | 92% | 95% | 100% |
| 3 (visto) | 75% | 90% | 95% | 100% |
| 4 (visto) | 55% | 70% | 95% | 100% |
| 5 (visto) | 38% | 68% | 98% | 100% |
| 6 (visto) | 22% | 62% | 100% | 100% |
| 7 (no visto) | 8% | 65% | 90% | 100% |
| 8 (no visto) | 12% | 55% | 95% | 100% |
| 9 (no visto) | 20% | 60% | 92% | 100% |
| 10 (no visto) | 10% | 62% | 75% | 100% |
| 11 (no visto) | 10% | 60% | 68% | 100% |
| 12 (no visto) | 10% | 60% | 68% | 100% |
| Total 440 | 31,6% | 67,7% | 88,2% | 100% (440/440) |
| No vistos 7-12 | 11,7% | 60,4% | 81,2% | 100% |

Coste y velocidad (batch-20 greedy, todas las longitudes; FLOPs = 2 × params × tokens generados, 752M params en plano, 1692M en CHIP-8):

| Run | Tokens/problema | s/problema | s por acierto | GFLOPs por acierto | Precisión |
|---|---|---|---|---|---|
| Plano antes | 503 | 1,21 | 3,85 | 2394 | 31,6% |
| Plano tras RL | 94 | 0,44 | 0,65 | 209 | 67,7% |
| CHIP-8 antes | 225 | 1,32 | 1,49 | 864 | 88,2% |
| CHIP-8 tras RL (este) | 313 | 1,73 | 1,73 | 1059 | 100% |

Latencia batch-1: CHIP-8 tras RL 47 tok/s y 7,68 s por respuesta correcta; plano tras RL 77 tok/s y 2,14 s. El autor advierte que las ramas no son comparables de forma limpia (difieren en prompt, tamaño y límites de tokens) y que no se evaluaron GSM8K, división/módulo/gcd ni calidad de texto general.

## Requisitos de hardware

- VRAM estimada para inferencia: ~3,6 GB en bf16 (1,79B parámetros × 2 bytes); no se publican pesos cuantizados.
- GPU recomendadas: cualquier GPU con ≥8 GB para bf16; el autor usa MLX sobre Apple Silicon (M2 con 32 GB).
- Cabe en GPU de consumo: sí, en RTX 3060/4060 (12/8 GB), RTX 4090, y en Macs con memoria unificada ≥16 GB.
- Despliegue: el runtime es MLX (librería `mlx`), por lo que el soporte nativo está en Apple Silicon; vLLM, llama.cpp, Ollama y TGI no están documentados para este modelo en la información disponible.
- Latencia y throughput medidos por el autor en M2: 47 tok/s (batch-1, modo CHIP-8) y 77 tok/s (modo plano); 1,73 s por problema en batch-20 con circuito.
- Entrenamiento reproducible: 83 minutos y pico de 11,1 GB en un M2 de 32 GB.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Precisión aritmética (dominio) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| qwenputer-0.8b-chip8-mlx-rl | 1,79B | no disponible | 100% en 440 problemas de 2-12 dígitos | Apache 2.0 | Hugging Face, MLX |
| qwenputer-0.8b-chip8-mlx (base) | 1,79B | no disponible | 88,2% en el mismo set | Apache 2.0 | Hugging Face, MLX |
| Qwen3.5-0.8B plano tras RL | 752M | no disponible | 67,7% en el mismo set | Apache 2.0 (presunta, no confirmada) | Hugging Face |
| Qwen3.5-0.8B plano original | 752M | no disponible | 31,6% en el mismo set | Apache 2.0 (presunta, no confirmada) | Hugging Face |

No se dispone de comparación con modelos generalistas en benchmarks estándar (MMLU, GSM8K, HumanEval) porque el autor no los evaluó.

## Limitaciones y advertencias

- El 100% corresponde a un dominio estrecho: el formato de la tarea coincide exactamente con las herramientas del compilador, por lo que dice poco sobre problemas verbales o aritmética contextualizada.
- Una sola semilla y una sola ejecución por rama; muchos pasos tardíos de entrenamiento CHIP-8 tuvieron todas las muestras correctas y, por tanto, gradiente nulo.
- Las ramas comparadas difieren en prompt, tamaño de modelo y límites de tokens; no es una prueba limpia del compilador aislado.
- El RL no enseñó operaciones nuevas: solo corrigió la selección errónea de resta. División, módulo y gcd no están soportados ni evaluados.
- La rama plana tras RL gana sobre todo en brevedad (503 → 94 tokens); su precisión en multiplicación se queda en 15% a 12 dígitos.
- No evaluados: GSM8K, calidad de texto general, capacidades multilingües, sesgos y alucinación fuera del dominio aritmético.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base upstream (divagr18/qwenputer) es MIT y requiere atribución según `NOTICE.md`.
- El despliegue está atado a MLX; no hay pesos GGUF ni integración documentada con vLLM, llama.cpp u Ollama.
- La LoRA enmascarada es frágil: una LoRA estándar destruye el circuito, así que cualquier fine-tuning adicional debe replicar el enmascarado por tamaño.
- El modelo está pensado como artefacto de investigación; no se recomienda su uso en producción generalista.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/johnhalloran/qwenputer-0.8b-chip8-mlx-rl
- Modelo base: https://huggingface.co/johnhalloran/qwenputer-0.8b-chip8-mlx
- Repositorio del autor (código, harness, tests, resultados): https://github.com/johnhalloran321/qwenputer-rl
- Circuito upstream y método de merge (MIT, Divyansh Agrawal): https://github.com/divagr18/qwenputer
