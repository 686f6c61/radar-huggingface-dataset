# FabrykaAI/Wrobel-Cwir-1.7B-v0.6

## Resumen

Wrobel-Cwir-1.7B-v0.6 es un checkpoint de investigación de Fabryka AI / SlayerLab (Arkadiusz Słota) derivado de LiquidAI/LFM3-1.7B en su variante Instruct. Se trata de un ajuste mediante RLVR (RLOO, 250 pasos) sobre 3.000 prompts en polaco e inglés con restricciones de formato verificables por programa, sin modelo de recompensa ni juez LLM. El objetivo es mejorar el seguimiento de instrucciones en polaco preservando las capacidades de tool calling, conocimiento y código del modelo base.

El modelo tiene 1,73 mil millones de parámetros y arquitectura LFM3 híbrida (24 capas con convolución corta con puerta, atención de grupo de consultas y embeddings atados). Es relevante porque es la primera versión de la familia Wróbel-Ćwir construida directamente sobre el Instruct de LiquidAI en lugar de un post-entrenamiento propio del Base, lo que recupera el soporte de tool calling perdido en versiones anteriores (v0.2–v0.5).

El estado de publicación es work-in-progress con una sola semilla de entrenamiento: la regla de publicación preregistrada resultó INCONCLUSIVA. Mejoró IFEVAL-PL en +5,3 pp sin daño medible en tool calling, conocimiento o código, pero no alcanzó los objetivos en benchmarks ingleses fuera de familia (IFBench −0,6 pp frente a objetivo +5 pp; Multi-IF +0,9 pp frente a objetivo +3 pp).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LFM3 (`Lfm3ForCausalLM`), 24 capas: convolución corta con puerta + atención de grupo de consultas, embeddings atados |
| Parametros totales | 1.728.801.536 (1,73B) bf16 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la información proporcionada |
| Tipos de cuantizacion | GGUF (repositorio separado `SlayerLab/Wrobel-Cwir-1.7B-v0.6-GGUF`); pesos principales en bf16 |
| Idiomas soportados | pl, en |
| Licencia | LFM Open License v1.0 (`lfm1.0`, `license: other`) |
| Formato de pesos | safetensors (bf16) |

## Arquitectura y entrenamiento

La arquitectura es la del modelo base LiquidAI/LFM3-1.7B: `Lfm3ForCausalLM` con 24 capas que combinan convolución corta con puerta y atención de grupo de consultas, con embeddings atados y `use_cache` activado. El código, el tokenizador y la plantilla de chat son idénticos a los del base (SHA256 de la plantilla `f45005c5…`). El checkpoint solo funciona en modo no-thinking (`enable_thinking=False`); el modo thinking no fue entrenado ni evaluado.

El entrenamiento consistió en 250 pasos de optimizador con RLOO (leave-one-out, RLVR) sobre 2.000 de los 3.000 prompts del pool `b`, sin repetición, 8 prompts por paso × 8 respuestas muestreadas por prompt, temperatura 1,0 y top-p 1,0 durante el entrenamiento, máximo 768 tokens nuevos y 1.536 tokens de prompt, LR 8e-7 decayendo a 1e-7, weight decay 0,01, penalización KL por token de 0,04 (tope 0,15), gradient clipping 1,0, semilla 20261228, sobre 1× NVIDIA H200 durante aproximadamente 2 h 10 min. La recompensa es binaria (1 si la respuesta cumple todas las restricciones, 0 en caso contrario) y se calcula con checkers deterministas de Python sobre conteos de palabras, frases, párrafos y viñetas, palabras exactas, mayúsculas, prohibiciones de puntuación, salida JSON pura, títulos y posdatas. Los prompts provienen de cpral/polskie-sprawy-v8 (1.160), OpenAssistant/oasst2 (1.011), shefowl/polish-sft-synthetic (702) y CohereLabs/aya_dataset (127), con 2/3 en polaco; se eliminaron prompts con código, URLs o formateo. Se aplicó filtrado de descontaminación con n-gramas de 13 contra 11 fuentes de evaluación. Todos los tokens de entrenamiento fueron generados por el propio modelo durante el RL.

## Capacidades

- Generación de texto conversacional en polaco e inglés, orientada a seguimiento estricto de instrucciones.
- Seguimiento de restricciones de formato verificables: conteo de palabras, frases, párrafos y viñetas; palabras exactas; capitalización; prohibiciones de puntuación; salida exclusivamente JSON; títulos y posdatas.
- Tool calling y function calling (heredados del Instruct base, no perdidos en esta versión).
- Capacidades de conocimiento y código preservadas respecto al base (sin degradación medible según el autor).
- Operación en modo no-thinking únicamente (`enable_thinking=False`).
- Multilingüismo limitado a polaco e inglés.
- No se documenta soporte de visión, audio ni agentes multi-paso más allá del tool calling heredado.

## Casos de uso

- Generación de respuestas con formato estricto en atención al cliente en polaco: el modelo cumple restricciones verificables como número exacto de frases, tono sin signos de exclamación o estructura en viñetas, útil para plantillas de soporte auditables.
- Producción de salida JSON pura para integración en pipelines: la recompensa binaria por JSON-only lo hace adecuado como extractor de datos estructurados en flujos en los que el parseo posterior no tolera texto sobrante.
- Tool calling en agentes locales: al conservar el tool calling del Instruct base, puede integrarse en clientes que exponen funciones vía plantilla de chat (por ejemplo `llama-server --jinja`).
- Ejecución en dispositivos con recursos limitados: con 1,73B y pesos GGUF disponibles, cabe en portátiles y GPUs de consumo para inferencia local en polaco e inglés.
- Generación de contenido editorial con reglas de estilo: control de capitalización, longitud de párrafos y viñetas para borradores de artículos o documentación.
- Evaluación comparativa de métodos de post-entrenamiento RLVR: como checkpoint de investigación con artefactos de evaluación públicos (`SlayerLab/agent-arena`), sirve de referencia reproducible en experimentos de alineación con verificadores deterministas.
- Prototipado de asistentes conversacionales en polaco: el modelo parte del Instruct de LiquidAI, por lo que mantiene conversación multi-turno con la plantilla de chat original.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

Los únicos datos cuantitativos reportados por el autor son relativos al modelo base Instruct y proceden de su espacio de evaluación:

| Metrica | Diferencia frente al base | Objetivo preregistrado | Estado |
|---|---|---|---|
| IFEVAL-PL | +5,3 pp | — | mejora |
| IFBench | −0,6 pp | +5 pp | no alcanzado |
| Multi-IF | +0,9 pp | +3 pp | no alcanzado |
| Tool calling | sin daño medible | no degradar | cumplido |
| Conocimiento | sin daño medible | no degradar | cumplido |
| Código | sin daño medible | no degradar | cumplido |

## Requisitos de hardware

- VRAM para inferencia en bf16: aproximadamente 3,5 GB de pesos (el repositorio ocupa 3,5 GB), por lo que el pico realista con caché KV y overhead ronda 4–5 GB; en cuantizaciones GGUF baja de forma proporcional (no se publican cifras exactas por nivel).
- GPU recomendadas: el entrenamiento se realizó en 1× NVIDIA H200; para inferencia bastan tarjetas con ≥6 GB de VRAM en bf16 y ≥3–4 GB en cuantizaciones GGUF.
- Cabe en GPU de consumo: sí, en RTX 3060/4060 y superiores en bf16 y en portátiles con cuantización GGUF; el modelo base corresponde a un tamaño de 1,7B.
- Opciones de despliegue: `transformers` con `trust_remote_code=True` (requiere código personalizado LFM3), `llama.cpp` / `llama-server` con `--jinja --chat-template-kwargs '{"enable_thinking": false}'` y los GGUF de `SlayerLab/Wrobel-Cwir-1.7B-v0.6-GGUF`. Soporte de vLLM, TGI u Ollama: no confirmado en la información proporcionada.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas relevantes |
|---|---|---|---|---|
| Wrobel-Cwir-1.7B-v0.6 | 1,73B | no disponible | LFM Open License v1.0 | RLVR (RLOO, 250 pasos) sobre LFM3-1.7B Instruct; pl/en; no-thinking |
| LiquidAI/LFM3-1.7B (Instruct) | 1,73B | no disponible | LFM Open License v1.0 | Modelo base; checkpoint de referencia para las métricas de la ficha |
| LiquidAI/LFM3-1.7B-Base | 1,73B | no disponible | LFM Open License v1.0 | Base sin instrucciones; base de versiones anteriores v0.2–v0.5 |
| Wrobel-Cwir-1.7B (v0.2–v0.5) | 1,7B | no disponible | no disponible en la ficha | Post-entrenamiento propio sobre Base; perdieron tool calling según el autor |

## Limitaciones y advertencias

- Checkpoint work-in-progress con una única semilla de entrenamiento y regla de publicación preregistrada INCONCLUSIVA: los objetivos en IFBench y Multi-IF no se cumplieron.
- Solo soporta modo no-thinking; `enable_thinking=True` no fue entrenado ni evaluado, por lo que su comportamiento en ese modo es impredecible.
- Idiomas limitados a polaco e inglés; no hay evaluación en castellano ni en otras lenguas.
- Riesgo de alucinación y sesgos no cuantificados: no se reportan evaluaciones de seguridad, sesgo ni veracidad.
- Las mejoras se concentran en restricciones de formato verificables por reglas; no hay evidencia de mejora en razonamiento general ni en matemáticas más allá del mantenimiento del base.
- Licencia LFM Open License v1.0: antes de uso comercial debe revisarse `LICENSE` (copiado del base); no es una licencia permisiva estándar.
- Requiere código personalizado (`trust_remote_code=True`) y la plantilla de chat original para funcionar correctamente; desviaciones pueden romper el seguimiento de instrucciones.
- Los datos provienen de datasets públicos (Apache-2.0, CC-BY-4.0) y de respuestas generadas por el propio modelo durante RL, no de outputs de otros modelos; no se detalla la composición íntegra tras el filtrado de descontaminación.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/FabrykaAI/Wrobel-Cwir-1.7B-v0.6
- Pesos cuantizados GGUF: https://huggingface.co/SlayerLab/Wrobel-Cwir-1.7B-v0.6-GGUF
- Evaluaciones (Agent Arena): https://huggingface.co/spaces/SlayerLab/agent-arena
- Modelo base: https://huggingface.co/LiquidAI/LFM3-1.7B
- Dataset cpral/polskie-sprawy-v8: https://huggingface.co/datasets/cpral/polskie-sprawy-v8
- Dataset OpenAssistant/oasst2: https://huggingface.co/datasets/OpenAssistant/oasst2
- Dataset shefowl/polish-sft-synthetic: https://huggingface.co/datasets/shefowl/polish-sft-synthetic
- Dataset CohereLabs/aya_dataset: https://huggingface.co/datasets/CohereLabs/aya_dataset
- Licencia LFM Open License v1.0: https://huggingface.co/FabrykaAI/Wrobel-Cwir-1.7B-v0.6/blob/main/LICENSE
