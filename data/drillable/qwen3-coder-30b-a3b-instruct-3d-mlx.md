# drillable/Qwen3-Coder-30B-A3B-Instruct-3D-MLX

## Resumen

Qwen3-Coder-30B-A3B-Instruct-3D-MLX es una compresión profunda del modelo Qwen3-Coder-30B-A3B-Instruct de Alibaba Qwen, publicada por el usuario Drillable. No es un modelo entrenado desde cero, sino un checkpoint derivado que combina tres ejes de compresión simultáneos: poda de expertos (de 128 a 64 expertos por capa), poda de profundidad (de 48 a 44 capas) y cuantización mixta de 3/4 bits (3,84 bits por peso). El resultado ocupa 6,61 GiB en disco y pico de 8,13 GiB de RAM Metal, lo que permite ejecutarlo en un Mac de 16 GB con `mlx-lm` estándar, sin kernels personalizados.

La arquitectura subyacente es un transformer de mezcla de expertos (MoE) con 30B parámetros totales y 3,3B activos por token, heredada del modelo base. La compresión 3D reduce los parámetros totales del checkpoint a 14.746.317.824 (según safetensors), manteniendo el contexto nativo de 256K tokens y el soporte de tool calling del original.

Su relevancia práctica es doble: demuestra que una compresión agresiva multidimensional puede superar a la poda unidimensional de tamaño equivalente (+7,7 pp en su benchmark de 414 tareas Python) y ofrece velocidad interactiva de 40,1 tok/s a contexto 4K en hardware Apple Silicon de gama consumer, un nicho donde las alternativas densas de 14B rondan los 9 tok/s.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (qwen3_moe), compresión 3D (expertos + profundidad + precisión) |
| Parametros totales | 14.746.317.824 (checkpoint comprimido); modelo base original: 30B |
| Parametros activos | 3,3B por token |
| Longitud de contexto | 256K tokens (heredada del modelo base) |
| Tipos de cuantizacion | Mixta 3/4 bits (3,84 bpw); existe variante GGUF Q3KS del mismo autor |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX); variante GGUF disponible en repo separado |

## Arquitectura y entrenamiento

El modelo base Qwen3-Coder-30B-A3B-Instruct es un transformer de mezcla de expertos con 128 expertos por capa y 48 capas. Este checkpoint aplica una compresión conjunta en tres dimensiones: reduce los expertos de 128 a 64 por capa (poda tipo REAP), recorta la profundidad de 48 a 44 capas y aplica cuantización mixta de 3 y 4 bits que promedia 3,84 bits por peso. La compresión se diseñó para funcionar con `mlx-lm` estándar (versión 0.32.2 en las evaluaciones), sin kernels a medida.

No hay información sobre datos de entrenamiento, número de tokens, composición del dataset ni procesos de RLHF/DPO en la información proporcionada; al ser un checkpoint cuantizado y podado, hereda el entrenamiento del modelo base Qwen. La innovación técnica destacable es el enfoque de compresión 3D frente a la poda unidimensional convencional: el autor reporta que supera a un baseline REAP-62% del mismo tamaño (+7,7 pp, p = 0,000058) y queda estadísticamente empatado con un REAP-50 más grande (p = 0,184) siendo un 21% más rápido y 1,98 GiB más ligero en RAM.

## Capacidades

- Generación de código en Python con ejecución verificada contra tests unitarios (75,4% en un benchmark de 414 tareas).
- Razonamiento de múltiples pasos y flujos agénticos en entornos IDE (Cursor, Continue, Cline).
- Tool calling / function calling heredado del modelo base Qwen3-Coder.
- Contexto largo de 256K tokens, adecuado para repositorios completos o conversaciones multi-turno extensas.
- Servido como endpoint compatible con OpenAI mediante `mlx_lm.server`.
- Capacidades multilingües: no disponibles en la información proporcionada.
- No se documentan capacidades de visión ni audio.

## Casos de uso

- Asistente de código interactivo en Mac de 16 GB: con 40,1 tok/s a contexto 4K, permite ciclos de edición rápida en editor (Cursor, Continue, Cline) servido vía `mlx_lm.server` como endpoint compatible con OpenAI, sin depender de la nube.
- Generación de funciones Python con verificación: el modelo resuelve tareas tipo HumanEval y MBPP (83,5% y 73,0% respectivamente) y encaja en pipelines que generan código y lo validan con tests unitarios.
- Depuración de bugs en repositorios: las 25 tareas Repo-Bug del benchmark (48% de éxito) muestran utilidad en corrección de código existente con contexto suficiente, aunque con margen de mejora.
- Agentes de IDE multi-turno: el autor lo posiciona para flujos agénticos donde importa la latencia (7,5 s por respuesta de 300 tokens) más que el acierto al primer intento, con follow-ups rápidos que compensan.
- Prototipado offline en Apple Silicon: desarrolladores que necesitan un asistente de código sin conexión ni GPU dedicada, con 6,61 GiB de disco y 8,13 GiB de pico de RAM.
- Evaluación de técnicas de compresión: sirve como referencia reproducible para investigar poda de expertos y cuantización mixta sobre MoE, con metodología y tests de significancia publicados.
- Despliegue en CI/CD para generación de tests o parches: la variante GGUF (6,54 GiB) permite ejecutarlo en PC con Ollama o LM Studio cuando no hay Apple Silicon.

## Benchmarks y rendimiento

Benchmark de 414 tareas Python (HumanEval 164, MBPP 200, Repo-Bug 25, Edge-Stress 25), Apple M4 16 GB, `mlx-lm` 0.32.2, decodificación greedy:

| Modelo | Disco | Pico Metal 4K | Velocidad 4K | HumanEval | MBPP | Total 414 |
|---|---|---|---|---|---|---|
| Drillable-3D MLX (este repo) | 6,61 GiB | 8,13 GiB | 40,1 tok/s | 83,5% | 73,0% | 75,4% (312/414) |
| 1D REAP-62% (mismo tamaño) | 6,51 GiB | 8,07 GiB | 33,2 tok/s | 75,6% | 67,5% | 67,6% (280/414) |
| 1D REAP-50 (referencia mayor) | 8,41 GiB | 10,11 GiB | 33,4 tok/s | 86,0% | 75,0% | 77,8% (322/414) |

Comparación con denso 14B en 122 funciones Python standalone (primer intento `pass@1`):

| Modelo | Tamaño | Params activos | Velocidad 4K | Pass@1 (n=122) |
|---|---|---|---|---|
| Drillable-3D MLX | 6,61 GiB | 3,3B | 40,1 tok/s | 79,5% (97/122) |
| Drillable-3D Q3KS (GGUF) | 6,54 GiB | 3,3B | 27,1 tok/s | 80,3% (98/122) |
| Qwen2.5-Coder-14B-Instruct-IQ3_M | 6,44 GiB | 14,7B | 9,1 tok/s | 90,2% (110/122) |

Desglose del benchmark de 414 tareas: Repo-Bug 48% (12/25), Edge-Stress 68% (17/25). Tests de McNemar pareados: frente a REAP-62% +7,73 pp (p = 0,000058); frente a REAP-50 -2,42 pp (p = 0,184, no significativo); frente a denso 14B en n=122, p = 0,0044.

## Requisitos de hardware

- Disco: 6,61 GiB para el checkpoint MLX; 6,54 GiB para la variante GGUF.
- RAM: pico de 8,13 GiB de Metal a contexto 4K; encaja en Mac de 16 GB con margen.
- GPU: diseñado y evaluado en Apple Silicon (M4 16 GB). No hay datos de rendimiento en NVIDIA/A100/H100 para esta variante MLX.
- Consumer GPU: sí en Mac de 16 GB; para PC/NVIDIA se recomienda la variante GGUF del mismo autor.
- Despliegue: `mlx-lm` (generate y server), Apple Silicon nativo; GGUF para Ollama o LM Studio. No se documenta soporte de vLLM ni TGI para esta variante.
- Rendimiento: 40,1 tok/s a contexto 4K (M4, B=1); 27,1 tok/s para la variante GGUF Q3KS. Latencia estimada de ~7,5 s por respuesta de 300 tokens.

## Comparativa con modelos similares

| Modelo | Params | Contexto | Benchmark 414 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Drillable-3D MLX | 30B totales / 3,3B activos (comprimido a 14,7B) | 256K | 75,4% | Apache 2.0 | HF, MLX |
| 1D REAP-62% | MoE podado 48E × 48L | 256K (heredado) | 67,6% | Apache 2.0 | HF |
| 1D REAP-50 | MoE podado 64E × 48L | 256K (heredado) | 77,8% | Apache 2.0 | HF |
| Qwen2.5-Coder-14B-Instruct-IQ3_M | 14,7B densos | no disponible | 90,2% (n=122) | Apache 2.0 | HF, GGUF |

## Limitaciones y advertencias

- Menor acierto al primer intento que un denso 14B en funciones standalone (79,5% frente a 90,2%), con necesidad de follow-up aproximadamente 1 de cada 10 veces.
- Rendimiento en Repo-Bug bajo (48%), limitado para corrección de bugs complejos en repositorios reales.
- Al ser un checkpoint podado y cuantizado, puede degradar capacidades del modelo base no cubiertas por el benchmark (idiomas, tool calling complejo, razonamiento largo).
- Sesgos conocidos: no documentados en la información proporcionada; hereda los del modelo base Qwen.
- Riesgo de alucinación: no cuantificado en la información disponible.
- Idiomas soportados: no disponibles; verificar antes de usar en producción multilingüe.
- Licencia Apache 2.0 permite uso comercial, pero conviene revisar los términos del modelo base Qwen3-Coder.
- Orientado a Apple Silicon; el rendimiento en otras plataformas requiere la variante GGUF y no está benchmarkeado en esta ficha.
- Fecha de creación del repo (2026-12-08) y bajo número de descargas (99): ecosistema todavía pequeño, poca validación comunitaria independiente.

## Enlaces

- Hugging Face: https://huggingface.co/drillable/Qwen3-Coder-30B-A3B-Instruct-3D-MLX
- Variante GGUF: https://huggingface.co/drillable/Qwen3-Coder-30B-A3B-Instruct-3D-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3-Coder-30B-A3B-Instruct
- Sitio del autor: https://drillable.com
