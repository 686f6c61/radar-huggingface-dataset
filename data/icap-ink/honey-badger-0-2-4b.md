# icap-ink/HONEY-BADGER-0.2-4b

## Resumen

HONEY-BADGER-0.2-4b es un modelo de lenguaje de 4.022.468.096 parámetros desarrollado por el equipo icap.ink como fine-tuning derivado de Qwen/Qwen3-4B-Instruct-2507 (Apache-2.0). Su propósito concreto es mejorar el razonamiento matemático y lógico en ruso (manteniendo inglés como idioma secundario), operando en modo "non-thinking", es decir, sin bloques de etiquetas think y con `enable_thinking=False`.

La línea de ascendencia es Qwen3-4B-Instruct-2507 → HONEY-BADGER-0.1-4b (QLoRA SFT sobre un corpus sintético propio, `math_logic_v2`, fusionado a BF16) → HONEY-BADGER-0.2-4b. La versión 0.2 no añade entrenamiento: modifica directamente 256 pesos BF16 de la capa `model.layers.20.mlp.down_proj.weight` (un paso BF16 por peso, con `||Δ||_F / ||W||_F = 5.97e-5`); el resto de tensores son idénticos al checkpoint padre.

Es relevante ahora porque demuestra una mejora medible (con intervalos de confianza y p-valores publicados por el autor) sobre el modelo base en matemáticas (+9,1 pp, p=0,003 en benchmark externo independiente) mediante una intervención quirúrgica de pesos extremadamente pequeña, lo que resulta interesante para investigación sobre edición de modelos y evaluación honesta de ganancias. El propio autor lo clasifica como `PROMISING_EXPERIMENTAL`, no como `CONFIRMED_GAIN`.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `Qwen3ForCausalLM` (transformer decoder-only), 36 capas, hidden 2560, intermediate 9728, GQA 32 Q heads / 8 KV heads, `head_dim = 128` |
| Parametros totales | 4.022.468.096 (incluyendo embeddings atados) |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | 262.144 tokens nativa; límite práctico de inferencia local 4.096–8.192 |
| Tipos de cuantizacion | BF16 (safetensors, 2 shards, ~8,04 GB); 4-bit NF4 vía BitsAndBytes; GGUF (tag en el Hub) |
| Idiomas soportados | ru, en |
| Licencia | Apache-2.0 (heredada de Qwen3-4B-Instruct-2507) |
| Formato de pesos | safetensors (BF16) y GGUF |
| Vocabulario | 151.936 tokens |
| Decodificacion evaluada | greedy (`do_sample=False`), `max_new_tokens=448` |

## Arquitectura y entrenamiento

El modelo emplea la arquitectura `Qwen3ForCausalLM` del modelo base: transformer decoder-only con 36 capas, dimensión oculta 2560, dimensión intermedia 9728 y atención con GQA de 32 cabezas de consulta y 8 de clave/valor con `head_dim = 128`. Tokenizador y plantilla de chat provienen de Qwen3. No es una arquitectura nueva ni un modelo entrenado desde cero: es un derivado fine-tuned.

El entrenamiento se divide en dos fases documentadas. La fase 0.1 consistió en QLoRA SFT sobre el corpus sintético `math_logic_v2`, seguido de fusión a BF16, partiendo de Qwen/Qwen3-4B-Instruct-2507 en la revisión `cdbee75f17c01a7cc42f958dc650907174af0554`. La fase 0.2 no incluye entrenamiento adicional: aplica una edición directa de 256 pesos BF16 (un paso BF16 cada uno) en `model.layers.20.mlp.down_proj.weight`, con norma relativa de perturbación de 5,97e-5. Los hashes SHA256 de los shards del padre están registrados en `PROVENANCE.md` y `model_manifest.json`. No se documenta RLHF ni DPO en la información proporcionada.

## Capacidades

- Generación de texto conversacional en ruso e inglés, sin bloques de razonamiento intermedio (modo non-thinking).
- Razonamiento matemático reforzado respecto al base: +9,1 pp en el perfil de matemáticas del benchmark externo (GSM8K + MATH-500 + ruMATH-500).
- Razonamiento lógico (evaluado con LogiQA y FOLIO: 54,9%).
- Generación de código y tareas de informática (HumanEval, n=60: 81,7%).
- Conocimiento general y ciencia (SciQ: 93,5%; 5 benchmarks de conocimiento general: 74,4%).
- Capacidad multilingüe limitada a ruso e inglés.
- Compatibilidad con el ecosistema transformers (pipeline text-generation, endpoints compatibles).
- No se documentan capacidades de tool calling, agentes, visión ni audio en la información disponible.

## Casos de uso

- Resolución de problemas matemáticos en ruso: uso directo del checkpoint para ejercicios de álgebra y aritmética aprovechando la mejora de +9,1 pp frente al base; conviene fijar decodificación greedy para reproducir los resultados reportados.
- Motor de preguntas y respuestas educativas en ruso: el modelo responde MCQ de conocimiento general y ciencia (93,5% en SciQ) con contexto suficiente para incluir enunciados y material de referencia.
- Generación de código asistida con razonamiento: en tareas tipo HumanEval (81,7%) puede integrarse en herramientas con la plantilla de chat de Qwen3 y `enable_thinking=False` para respuestas directas.
- Investigación en edición de pesos: sirve como caso de estudio reproducible de mejora por perturbación mínima (256 pesos BF16) con intervalos de confianza y p-valores publicados, útil para estudios experimentales de interpretabilidad.
- Evaluación comparativa de fine-tunes pequeños: el par Qwen3-4B-Instruct-2507 / HONEY-BADGER-0.2-4b permite medir el efecto real de SFT + edición sobre benchmarks independientes con tests de significación.
- Despliegue local en entornos con GPUs de gama media: al caber en BF16 en ~8,04 GB y ofrecer versiones 4-bit NF4 y GGUF, es viable para pruebas y pipelines de razonamiento en ru/en sin infraestructura grande.
- Asistente conversacional ruso/inglés sin modo thinking: al no emitir bloques de etiquetas think, reduce el número de tokens generados por turno, útil en aplicaciones con límite de latencia o coste por token.

## Benchmarks y rendimiento

Benchmark externo independiente (2.675 MCQ + 230 tareas generativas, BF16, greedy, 0-shot):

| Perfil | Qwen3-4B-Instruct-2507 | HONEY-BADGER-0.2-4b | Δ, pp [IC 95%] |
|---|---:|---:|---|
| Conocimiento general (5 benchmarks) | 73,9% | 74,4% | +0,5 [−0,5; +1,4] |
| Matemáticas (GSM8K + MATH-500 + ruMATH-500) | 69,2% | 78,3% | +9,1 [+3,0; +15,3], p=0,003 |
| Lógica (LogiQA + FOLIO) | 53,8% | 54,9% | +1,2 [−1,7; +4,2] |
| Código / CS (HumanEval, n=60) | 80,0% | 81,7% | +1,7 [−5,0; +8,3] |
| Ciencia (SciQ) | 93,5% | 93,5% | 0,0 |
| Ruso (ruMMLU + TERRa) | 76,3% | 76,2% | −0,1 [−1,8; +1,6] |
| Compuesto global | 74,2% | 75,7% | +1,4 [+0,3; +2,6] |
| Media de 14 benchmarks | 72,2% | 74,6% | +2,4 [+0,9; +4,0] |

Test ciego interno sellado (`blind_v3`, 480 tareas):

| Métrica | Baseline | HONEY-BADGER-0.2-4b | Δ |
|---|---:|---:|---|
| Estricto | 434/480 (90,42%) | 436/480 (90,83%) | +0,42 pp, McNemar p=0,727, IC 95% [−0,84; +1,69] |
| Raw | 445/480 (92,71%) | 444/480 (92,50%) | −0,21 pp |

Veredicto del autor: `PROMISING`, no `CONFIRMED_GAIN`.

## Requisitos de hardware

- VRAM estimada en BF16: ~8,04 GB de pesos más memoria de activaciones y KV cache; con `device_map="auto"` cabe prácticamente entera en una GPU de 12 GB o superior.
- Cuantización 4-bit NF4 (double quant, compute BF16): reduce el peso a aproximadamente 2–3 GB, permitiendo inferencia en GPUs consumer de 4–8 GB.
- GGUF disponible como formato adicional en el Hub; no se especifica la cuantización exacta publicada.
- GPU recomendadas: cualquier GPU con ≥12 GB para BF16 (RTX 3060 12 GB, RTX 4070, RTX 4090, A100, H100); para 4-bit, GPUs de gama consumer con ≥6 GB.
- Opciones de despliegue: Hugging Face Transformers (`AutoModelForCausalLM`), BitsAndBytes para 4-bit, Text Generation Inference (endpoints compatibles marcados en el Hub) y llama.cpp/Ollama vía GGUF.
- Latencia y throughput: no disponibles; los resultados publicados usan greedy con `max_new_tokens=448`, sin datos de velocidad.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Notas |
|---|---:|---|---|---|
| HONEY-BADGER-0.2-4b | 4,02B | 262.144 nativo (práctico 4.096–8.192) | Apache-2.0 | Fine-tune de Qwen3-4B-Instruct-2507 con edición de 256 pesos; ru/en, non-thinking |
| Qwen/Qwen3-4B-Instruct-2507 | 4,02B | 262.144 nativo | Apache-2.0 | Modelo base; matemáticas 69,2% vs 78,3% del HONEY-BADGER; compuesto 74,2% vs 75,7% |
| HONEY-BADGER-0.1-4b | 4,02B | 262.144 nativo | Apache-2.0 | Checkpoint padre con QLoRA SFT; no redistribuido en 0.2, solo hashes registrados |

No se dispone de comparaciones frente a otros modelos de la misma categoría (4B, matemáticas en ruso) en la información proporcionada.

## Limitaciones y advertencias

- Ganancia no confirmada: el propio autor señala `PROMISING_EXPERIMENTAL`, no `CONFIRMED_GAIN`; en el test ciego interno la diferencia estricta es de +0,42 pp con McNemar p=0,727, dentro del ruido.
- Existen regresiones reales documentadas en `EVALUATION.md` y `LIMITATIONS.md`, no detalladas en la model card.
- El perfil de ruso (ruMMLU + TERRa) no mejora (−0,1 pp) y el Raw del test ciego interno empeora ligeramente (−0,21 pp).
- Solo soporta ruso e inglés; no se garantiza calidad en otros idiomas.
- No emite bloques de razonamiento intermedio (modo non-thinking forzado con `enable_thinking=False`); puede limitar tareas que se beneficien de cadena de pensamiento explícita.
- `generation_config.json` hereda muestreo de Qwen3 (`do_sample=true`, T=0,7, top_k=20, top_p=0,8); para reproducir las evaluaciones hay que pasar `do_sample=False` explícitamente.
- Contexto nativo de 262.144 tokens pero límite práctico de inferencia local de 4.096–8.192 tokens; no usar ventanas mayores sin validación.
- Riesgo de alucinación inherente a modelos de este tamaño: no se reportan datos específicos de tasas de alucinación.
- Licencia Apache-2.0 permisiva para uso comercial, pero las obligaciones de atribución y el hecho de ser un derivado de Qwen3 se deben respetar; consultar los documentos de procedencia (`PROVENANCE.md`, `model_manifest.json`).
- Edición de pesos extremadamente pequeña (norma relativa 5,97e-5): los resultados pueden ser sensibles a la cuantización, versión de transformers y decodificación; validar en el entorno de producción concreto.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/icap-ink/HONEY-BADGER-0.2-4b
- Modelo base Qwen3-4B-Instruct-2507: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
- Documentos del repo: `EVALUATION.md`, `LIMITATIONS.md`, `INDEPENDENT_BENCHMARKS.md`, `PROVENANCE.md`, `model_manifest.json` (disponibles en el repositorio de Hugging Face)
- Paper, blog o demo adicionales: no disponibles en la información proporcionada
