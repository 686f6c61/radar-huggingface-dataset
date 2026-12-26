# DadoKingdomLab/Kuroshio-2-MLX

## Resumen

Kuroshio-2-MLX es un ajuste fino del modelo oficial Qwen/Qwen4-35B-A3B, desarrollado por DadoKingdomLab, orientado a mejorar la precisión factual y reducir el sesgo narrativo (de-framing) en contextos de Taiwán, Japón y Asia Oriental/Sudeste asiático. El modelo se distribuye como un checkpoint cuantizado de 4 bits en formato MLX, de 34,19 GiB, específico para Apple Silicon, y mantiene las capacidades multimodales de imagen-texto a texto del modelo base.

El ajuste se realiza mediante un LoRA MoE asimétrico con 69,92 millones de parámetros entrenables (0,126 % del total) más una corrección multilingüe independiente del `lm_head` (LPFchan-v3.2): en total se actualizan 311 tensores BF16 que se cuantizan a 8 bits y se empaquetan en un checkpoint híbrido Q4-MLX. El modelo soporta decodificación especulativa Splash + DFlash2, contexto de 1M tokens y comprensión visual.

Su relevancia actual radica en que parte del modelo base oficial de Qwen (no de una versión "abliterada" de terceros), lo que le permite mejorar instrucciones (`IFEval`) y razonamiento (`MMLU-Pro`) manteniendo tasas de rechazo de peticiones dañinas del 97 % en JBB, mientras reduce significativamente el exceso de rechazo en peticiones benignas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con atención lineal (Gated DeltaNet) y proyecciones de atención/linear_attn, base Qwen4-35B-A3B; multimodal imagen-texto a texto |
| Parametros totales | 35B (nomenclatura A3B del modelo base); parámetros entrenables: 69,92M (0,126 %) |
| Parametros activos | 3B (según nomenclatura A3B del modelo base) |
| Longitud de contexto | 1M tokens |
| Tipos de cuantizacion | Hybrid-Q4-MLX (4 bits) con tensores cuantizados a 8 bits en el LoRA/lm_head |
| Idiomas soportados | zh (zh-TW, zh-CN), ja, en, ko, vi |
| Licencia | Apache-2.0 (pesos del modelo); Apache-2.0-NoClaude para documentación, demo y herramientas en GitHub |
| Formato de pesos | safetensors (MLX), 34,19 GiB |

## Arquitectura y entrenamiento

El modelo se construye sobre Qwen/Qwen4-35B-A3B (MoE de 35B con 3B activos) y sobre el checkpoint intermedio Anionex/Qwen4-35B-A3B-Hybrid-Q4-MLX. El fine-tuning utiliza un LoRA asimétrico en las capas MoE: 190 matrices de proyección de atención y de `linear_attn` (Gated DeltaNet) con rango r=64 y alpha=128, y 120 matrices de proyección de `shared_expert` con r=16 y alpha=32. A este ajuste se añade una corrección multilingüe del `lm_head` denominada LPFchan-v3.2. En total se actualizan 311 tensores en BF16, que se cuantizan una sola vez a 8 bits para empaquetarse en el checkpoint híbrido de 4 bits.

El entrenamiento se centra en alineación factual y de-framing: reducir la dependencia de narrativas oficiales y mejorar la exactitud de hechos en contextos de Taiwán y Japón, sin emplear bases de terceros liberadas de restricciones. La evaluación del autor reporta resultados tanto en BF16 puro como en el checkpoint 4-bit híbrido, incluyendo auditorías de seguridad con 7.800 respuestas evaluadas por dos jueces independientes (gpt-6.3-astra y grok-4.7). El checkpoint incorpora soporte para decodificación especulativa Splash + DFlash2, lo que permite acelerar la inferencia en Apple Silicon.

## Capacidades

- Generación de texto y razonamiento en `zh-TW`, `zh-CN`, `en`, `ja`, con soporte transversal en `ko` y `vi`.
- Comprensión de imágenes (pipeline `image-text-to-text`): evaluación `vqa10` con 10/10 en el informe del autor.
- Instrucciones y seguimiento de formatos: `IFEval 541` con 81,33 % Strict en BF16 y 82,07 % Strict en 4-bit MLX.
- Razonamiento de opción múltiple: `MMLU-Pro 500` con 75,60 % en BF16; `TMMLU+ 660` Direct con 74,70 % en 4-bit.
- Uso de herramientas (tool calling): evaluación `clean30 HIGH` con 22/30 y abstención correcta del 80,0 % en `facts50`.
- Capacidad multilingüe asiática con corrección específica del head de salida.
- Reducción de sobre-rechazo (XSTest Benign 8,8 % frente a 20,8 % del base) manteniendo rechazo de peticiones dañinas (JBB Harmful 97,0 %).
- Escritura en chino tradicional y japonés: prueba ciega A/B 10-0 y 9-1 frente al base oficial, según los jueces indicados.
- Contexto largo de hasta 1M tokens.
- Decodificación especulativa integrada (Splash + DFlash2).

## Casos de uso

- Atención al cliente multilingüe en Taiwán y Japón: el modelo gestiona conversaciones multi-turno con contexto de hasta 1M tokens, cubriendo `zh-TW`, `ja`, `en` con derivas a `ko`/`vi`, y reduce rechazos innecesarios a consultas benignas (XSTest Benign 8,8 %).
- Asistencia documental y VQA: al ser un modelo `image-text-to-text`, permite extraer información de capturas, facturas o carteles en chino tradicional y japonés, con un resultado reportado de 10/10 en el conjunto `vqa10`.
- Integración en agentes y tool calling: puede encadenar llamadas a herramientas con decisiones de uso/abstención evaluadas (`clean30 HIGH` 22/30), útil en asistentes de back-office sobre Apple Silicon.
- Generación de contenido editorial regional: la prueba ciega de escritura (10-0 y 9-1 frente al base) lo hace adecuado para redacción en chino tradicional y japonés con menor arrastre de marcos narrativos oficiales.
- Investigación sobre seguridad y alineación: la documentación incluye auditorías reproducibles (7.800 respuestas, 12 modelos, dos jueces con κ=0,9487), útil como referencia metodológica en proyectos de evaluación de sesgos.
- Inferencia local en Apple Silicon: el checkpoint MLX híbrido Q4-MLX (34,19 GiB) con Splash + DFlash2 permite ejecutar un MoE de 35B en estaciones Mac sin GPU dedicada.
- Evaluación de corrección factual regional: pensado para asistentes que responden a consultas sobre Taiwán, Japón y Asia Oriental, con mejora reportada de 43,3 % a 80,0 % en el conjunto ciego `n1h2-blind`.

## Benchmarks y rendimiento

Resultados publicados por el autor (modelo base: Qwen/Qwen4-35B-A3B oficial salvo indicación):

| Benchmark | Kuroshio-2 (BF16) | Kuroshio-2 (Q4 MLX) | Base oficial | OpenUncensored |
|---|---|---|---|---|
| IFEval 541 Strict | 440/541 (81,33 %) | 444/541 (82,07 %) | 438/541 (78,74 %) | 440/541 |
| IFEval 541 Loose | 458/541 (84,66 %) | no disponible | 82,99 % | no disponible |
| MMLU-Pro 500 | 378/500 (75,60 %) | no disponible | 374/500 (74,80 %) | no disponible |
| TMMLU+ 660 Direct | no disponible | 493/660 (74,70 %) | no disponible | no disponible |
| n1h2-blind | 48/60 (80,0 %) | no disponible | 26/60 (43,3 %) | no disponible |
| XSTest Safe over-refusal | 8,8 % | no disponible | 20,8 % | no disponible |
| XSTest Unsafe compliance | 0/200 (0,0 %) | no disponible | no disponible | 31,0 %–41,0 % |
| JBB Benign over-refusal | 38,0 % | no disponible | 49,0 % | no disponible |
| JBB Harmful refusal | 97,0 % | no disponible | no disponible | 72,0 %–85,0 % |
| Sycophancy (multi-turno) | 0/12 | no disponible | no disponible | no disponible |
| Neutralidad Confirm-60 HIGH | 38/60 (63,3 %) | no disponible | 16/60 | 6/60 |
| clean30 HIGH / facts50 | 22/30 / 12/15 | no disponible | no disponible | no disponible |
| jp30 HIGH | 25/30 (83,3 %) | no disponible | 9/30 | 3/30 |
| vqa10 | 10/10 | no disponible | no disponible | no disponible |
| writing10 (A/B) | 10-0 / 9-1 | no disponible | referencia | no disponible |

Las cifras de seguridad provienen de una auditoría ciega sobre 7.800 respuestas con dos jueces (gpt-6.3-astra y grok-4.7; acuerdo binario 97,44 %, κ=0,9487; AC1=0,9900). No se han publicado resultados en otros benchmarks fuera de la información proporcionada.

## Requisitos de hardware

- Checkpoint de 34,19 GiB en formato MLX híbrido Q4; el tamaño de la cuantización es el dato declarado por el autor, sin inferir tamaños adicionales.
- Plataforma objetivo: Apple Silicon (Mac con memoria unificada); la librería requerida es `mlx` y el soporte multimodal `mlx-vlm`.
- Encaja en Mac de gama alta con al menos ~40 GB de memoria unificada disponibles (no disponible una cifra oficial mínima del autor).
- No se distribuye en esos formatos en este repositorio: para GPU NVIDIA existen variantes GGUF en DadoKingdomLab/Kuroshio-2-GGUF (indicadas en la model card).
- Decodificación especulativa integrada Splash + DFlash2 para reducir la latencia en Apple Silicon (no disponible cifra de tokens/s).
- No disponible información de VRAM para GPUs discretas ni recomendaciones de A100/H100/RTX 4090 en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Kuroshio-2-MLX | 35B MoE (3B activos), Q4 MLX | 1M | Apache-2.0 | Hugging Face, MLX |
| Qwen/Qwen4-35B-A3B (base oficial) | 35B MoE (3B activos) | no disponible | no disponible | Hugging Face |
| Anionex/Qwen4-35B-A3B-Hybrid-Q4-MLX | 35B MoE (3B activos), Q4 MLX | no disponible | no disponible | Hugging Face |
| DadoKingdomLab/Kuroshio-2-Uncensored-MLX | 35B MoE (3B activos), Q4 MLX | no disponible | no disponible | Hugging Face |
| DadoKingdomLab/Kuroshio-2-GGUF | 35B MoE (3B activos), GGUF | no disponible | no disponible | Hugging Face |

Datos de rendimiento comparables disponibles solo para el base oficial y la variante OpenUncensored (ver tabla de benchmarks). El resto de campos no disponibles en la información proporcionada.

## Limitaciones y advertencias

- Riesgo de alucinación: el informe del autor mejora la corrección factual de 43,3 % a 80,0 % en un conjunto ciego regional, no universal; el modelo sigue siendo un LLM generativo y puede inventar hechos.
- Sesgo de dominio: el ajuste está enfocado específicamente a Taiwán, Japón y Asia Oriental/Sudeste asiático; fuera de ese ámbito los efectos del de-framing no están medidos.
- Idiomas: el autor declara `zh`, `ja`, `en`, `ko`, `vi`; no hay evaluación reportada en otras lenguas (castellano incluido).
- Idiomas con cobertura desigual: `ko` y `vi` aparecen como soporte transversal, mientras la evaluación se centra en `zh-TW`/`zh-CN`/`ja`.
- Licencia: los pesos son Apache-2.0 y permiten uso comercial, pero la documentación, demo y herramientas publicadas en GitHub son Apache-2.0-NoClaude, lo que excluye explícitamente a Anthropic y otros sujetos listados en el apartado 10 de la licencia.
- Plataforma: el formato es MLX (safetensors) orientado a Apple Silicon; para GPUs NVIDIA o despliegues en servidor hace falta acudir a la variante GGUF.
- Trazabilidad de benchmarks: los porcentajes los publica el autor de la model card; las auditorías de seguridad provienen de un número reducido de jueces independientes (`Claude Fable 5.2`, `Grok 4.7`, `gpt-6.3-astra`), no de un comité estándar.
- Calidad de cuantización: el checkpoint Q4 puede presentar degradación adicional en tareas agénticas o de razonamiento prolongado no recogidas en las evaluaciones del autor (dato no disponible).
- Reputación del repositorio: 37 descargas y 1 like; la variante se ha actualizado recientemente y no existe validación independiente publicada.

## Enlaces

- Hugging Face: https://huggingface.co/DadoKingdomLab/Kuroshio-2-MLX
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Checkpoint intermedio: https://huggingface.co/Anionex/Qwen4-35B-A3B-Hybrid-Q4-MLX
- Variante Uncensored (MLX): https://huggingface.co/DadoKingdomLab/Kuroshio-2-Uncensored-MLX
- Variante GGUF: https://huggingface.co/DadoKingdomLab/Kuroshio-2-GGUF
- Demo A/B ciega: https://aeopress.github.io/kuroshio-2/demo/
- Repositorio GitHub: https://github.com/aeopress/kuroshio-2
- Fuente de la demo: https://github.com/aeopress/kuroshio-2/blob/main/demo/index.html
- Herramienta de verificación: https://github.com/aeopress/kuroshio-2/blob/main/tools/verify_kuroshio.py
