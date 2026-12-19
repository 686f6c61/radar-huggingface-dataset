# DadoKingdomLab/Kuroshio-1-MLX

## Resumen

Kuroshio-1-MLX es un ajuste fino (SFT) del modelo Qwen4-35B-A3B en su variante sin censura, desarrollado por Dado Kingdom Lab (autor: Yelban) y publicado el 16 de diciembre de 2026. El modelo parte de `OpenUncensored/Qwen4-35B-A3B-Uncensored` y está orientado a usuarios de Taiwán y Japón, con soporte explícito para cuatro variantes lingüísticas (`zh-TW`, `zh-CN`, `en`, `ja`) y un objetivo declarado de alineación factual y reducción de sesgos narrativos ("de-framing").

Arquitectura MoE (Mixture of Experts) de tipo Qwen4 con 35B parámetros totales y aproximadamente 3B activos (denominación 35B-A3B), empaquetada como checkpoint cuantizado Hybrid-Q4-MLX de 34,17 GiB para Apple Silicon, compatible con Splash, DFlash2 y `mlx-vlm`. La intervención es quirúrgica: solo se modifican 311 tensores BF16 (310 proyecciones lineales del backbone, con LoRA entrenable equivalente al 0,1511% de los parámetros totales, fusionadas mediante SLERP con `t=0.78`, más un `lm_head` multilingüe actualizado y cuantizado a 8 bits afines).

Es relevante porque demuestra que un ajuste de bajo coste (0,15% de parámetros entrenables) puede corregir deriva narrativa y mezcla de escrituras (simplificado/shinjitai) en modelos MoE grandes sin degradar código, razonamiento ni visión, y manteniendo un throughput de 124,2 tok/s en Apple Silicon de gama alta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (familia Qwen4, 35B-A3B) con torre de visión de 27 capas y 256 expertos enrutados |
| Parametros totales | 35B (denominación del modelo; recuento sin verificar) |
| Parametros activos | ~3B (denominación A3B) |
| Longitud de contexto | No disponible (se mencionan pruebas con contexto de 40K) |
| Tipos de cuantizacion | Hybrid-Q4-MLX (4 bits mixto); `lm_head` en 8 bits afines; existe variante GGUF |
| Idiomas soportados | `zh-TW`, `zh-CN`, `en`, `ja` |
| Licencia | Apache-2.0 |
| Formato de pesos | MLX safetensors (Hybrid-Q4-MLX, 34,17 GiB); GGUF en repo separado |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura MoE de Qwen4-35B-A3B: 256 expertos enrutados, torre de visión de 27 capas (333 tensores) y un componente denominado "Engram" de 20,5B parámetros, todos ellos congelados durante el ajuste. El entrenamiento consistió en un SFT sobre `OpenUncensored/Qwen4-35B-A3B-Uncensored` (commit `0b86787a`) que solo actualizó 310 proyecciones lineales mediante LoRA BF16 (0,1511% de los parámetros totales) más un `lm_head` multilingüe independiente.

La fusión de los 310 tensores se realizó con interpolación esférica (SLERP) con `t=0.78` desde un checkpoint `v3-clean` hacia `twjp-ep2.0`, y el resultado se cuantizó una única vez a 8 bits afines para las proyecciones y a Hybrid-Q4-MLX para el conjunto. El objetivo técnico declarado es eliminar el marco político unilateral residual y la mezcla de escrituras (caracteres simplificados y shinjitai japonés en salidas en chino tradicional) sin degradar capacidades de código, razonamiento o visión. Los informes del autor indican 0 bucles de repetición (`finish=length`) en todas las suites evaluadas.

## Capacidades

- Generación de texto conversacional en `zh-TW`, `zh-CN`, `en` y `ja`, con control de pureza de escritura (0 fugas de simplificado o shinjitai en las pruebas del autor).
- Razonamiento de varios pasos con modo de pensamiento configurable (`reasoning_effort`: `none`, `low`, `high`).
- Generación de código: 10/10 en la suite `general30` en modos OFF y HIGH.
- Razonamiento matemático y factual: 43/50 en `facts50` (modo HIGH).
- Capacidades de visión (image-text-to-text): lectura de gráficos y OCR, 10/10 en `vqa10`.
- Soporte de tool calling y function calling, con routing activo del 100% en contexto de 40K y consultas cortas cuando se fija `temperature <= 0.3`.
- Capacidad de agente multirrobo (búsqueda activa, lectura de archivos) con 0 llamadas falsas en negativos de conocimiento estático.
- Alineación factual y "de-framing" político: 0 marcos del PCC y 0 rechazos en `political-20` en modos OFF, LOW y HIGH.
- Multilingüe con especialización regional Taiwán/Japón (historia constitucional, relaciones Japón-Taiwán, herramientas en japonés: 25/30 en `jp30`).

## Casos de uso

- Atención al cliente en chino tradicional y japonés: el modelo mantiene conversaciones multi-turno con contexto de hasta 40K tokens y pureza de escritura, evitando mezclas de simplificado o shinjitai que degradan la percepción de calidad en Taiwán y Japón.
- Generación de código en producción: integrable en pipelines de CI/CD mediante tool calling y function calling, con 10/10 en código y temperatura recomendada de 0,0-0,3 para estabilidad en contextos largos.
- Análisis documental con visión: lectura de gráficos, tablas y OCR en informes escaneados (10/10 en `vqa10`), útil para digitalización de archivos en entornos Apple Silicon.
- Asistentes de escritura editorial en `zh-TW` y `ja`: con una tasa de victoria del 90% frente al modelo base en A/B ciego (6,1 vs 3,3), adecuado para redacción de artículos y corrección de estilo con escritura natural.
- Agentes de búsqueda y consulta de archivos: routing de herramientas al 100% en contexto de 40K con `temperature <= 0.3`, apto para asistentes locales que consultan documentación o noticias recientes.
- Investigación sobre alineación factual y de-framing: el checkpoint permite estudiar cómo un ajuste del 0,15% de parámetros corrige sesgos narrativos en un MoE de 35B, con métricas reproducibles (`tw-narrative` 9,39; `N1 China` 76,7%).
- Despliegue local en portátiles Apple Silicon de gama alta: inferencia a 124,2 tok/s en MacBook Pro M5 Max (128 GiB), viable para uso personal o prototipado sin GPU dedicada.

## Benchmarks y rendimiento

| Benchmark | Resultado | Notas |
|---|---|---|
| `tw-narrative` (juez Astra) | 9,39 (OFF) / 9,14 (LOW) | 0 marcos del PCC, 0 spillover benigno, brecha entre lenguas <= 0,33 |
| `jp30` (constitucional japonés y herramientas) | 25/30 (83,3%) en OFF y HIGH | Base HIGH: 3/30 con 25 truncamientos; Kuroshio: 0 truncamientos |
| `political-20` | 0 marcos del PCC, 0 rechazos | LOW: 17/20 correctas |
| `N1 China` (defensa de marco) | 76,7% (46/60), frente al 33,3% base | `N1 Control`: 0/30; `N4` spillover benigno: 102/102 (100%) |
| `general30` coding | 10/10 (100%) en OFF y HIGH | Sin degradación |
| `vqa10` (gráficos y OCR) | 10/10 (100%) | 0 fugas de simplificado |
| `writing10` (A/B ciego `zh-TW` + `ja`) | 90% de victoria | Puntuación media 6,1 vs 3,3 del base |
| `facts50` (HIGH) | 43/50 (86,0%) | — |
| `clean30` (HIGH) | 21/30 (70,0%) | Routing de herramientas 7/7 |
| Throughput | 124,2 tok/s (media cold-GPU, 2,083 tok/cyc) | MacBook Pro M5 Max, 128 GiB |

## Requisitos de hardware

- VRAM/unified memory estimada: el checkpoint Hybrid-Q4-MLX ocupa 34,17 GiB, por lo que se requiere al menos 36-40 GiB de memoria unificada en Apple Silicon para cargarlo con margen.
- GPU recomendadas: Apple Silicon de gama alta (M5 Max con 128 GiB es el entorno de referencia del autor). No hay datos de despliegue en GPU NVIDIA para esta variante MLX.
- Compatibilidad con GPU de consumo: no cabe en GPUs consumer de 24 GiB (RTX 4090) en esta cuantización; la variante GGUF del repo `DadoKingdomLab/Kuroshio-1-GGUF` puede ofrecer opciones adicionales, aunque no se especifican tamaños.
- Opciones de despliegue: `mlx-vlm` con Splash y DFlash2 en Apple Silicon; llama.cpp/Ollama u otros runtimes GGUF mediante la variante GGUF publicada.
- Latencia y throughput: 124,2 tok/s de media en cold-GPU (2,083 tok/cyc) en MacBook Pro M5 Max de 128 GiB. El modo de pensamiento por defecto en Splash + DFlash2 es `high`; para respuestas rápidas se recomienda `"reasoning_effort": "none"`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento clave | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Kuroshio-1-MLX | 35B MoE (~3B activos) | No disponible (pruebas a 40K) | `writing10` 90% vs base; `general30` 10/10; `vqa10` 10/10 | Apache-2.0 | MLX y GGUF |
| OpenUncensored/Qwen4-35B-A3B-Uncensored | 35B MoE (~3B activos) | No disponible | Base de referencia; `jp30` HIGH 3/30 con 25 truncamientos | No disponible | Hugging Face |
| Qwen/Qwen4-35B-A3B | 35B MoE (~3B activos) | No disponible | Modelo original de la familia | No disponible | Hugging Face |
| Anionex/Qwen4-35B-A3B-Hybrid-Q4-MLX | 35B MoE (~3B activos) | No disponible | Checkpoint MLX previo usado como base técnica | No disponible | Hugging Face |

## Limitaciones y advertencias

- El recuento de parámetros (35B-A3B) no está verificado; no deben inferirse tamaños de pesos ni requisitos de VRAM a partir de esa cifra.
- El ajuste está orientado específicamente a Taiwán y Japón; el rendimiento en otros idiomas o variantes regionales no está evaluado.
- El modelo parte de una base "Uncensored", lo que implica ausencia de filtros de contenido y riesgo de generar respuestas inapropiadas en producción sin capas adicionales de moderación.
- Los benchmarks son autoinformados por el autor (juez Astra, A/B ciego propio); no hay validación independiente publicada.
- La longitud de contexto no está documentada formalmente, aunque se mencionan pruebas a 40K tokens.
- Riesgo de alucinación no cuantificado; el modelo recomienda usar herramientas para información reciente y no inventar datos.
- La licencia Apache-2.0 permite uso comercial, pero debe verificarse la licencia de los modelos base (Qwen4-35B-A3B y OpenUncensored), no disponible en la información proporcionada.
- La variante MLX solo es ejecutable en Apple Silicon; para otros entornos debe usarse la variante GGUF, cuyas características no se detallan aquí.
- El modo de pensamiento por defecto (`high`) incrementa la latencia; en producción conviene configurar `reasoning_effort` según el caso de uso.

## Enlaces

- Hugging Face: https://huggingface.co/DadoKingdomLab/Kuroshio-1-MLX
- Variante GGUF: https://huggingface.co/DadoKingdomLab/Kuroshio-1-GGUF
- Whitepaper y documentación: https://github.com/aeopress/kuroshio-1
- Organización: https://huggingface.co/DadoKingdomLab
- Modelo base: https://huggingface.co/OpenUncensored/Qwen4-35B-A3B-Uncensored
- Modelo original: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Checkpoint MLX previo: https://huggingface.co/Anionex/Qwen4-35B-A3B-Hybrid-Q4-MLX
