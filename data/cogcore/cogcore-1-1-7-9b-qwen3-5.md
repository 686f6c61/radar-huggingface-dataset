# cogcore/CogCore-1.1-7.9B-Qwen3.5

## Resumen

CogCore-1.1-7.9B-Qwen3.5 es un modelo de lenguaje derivado de Qwen/Qwen3.5-9B por el proyecto CogCore (organización cogcore). Se trata de una variante podada de 7.947.170.304 parámetros (7,95B) orientada a razonamiento "bookless": el modelo no depende de conocimiento enciclopédico memorizado, sino que combina razonamiento interno con búsqueda multi-hop sobre cartuchos de conocimiento externos intercambiables. Pertenece a la serie Cognitive Core v1.1 y es la variante con mayor retención de razonamiento de la familia (86% en GSM8K, 72% en MATH-500, 77% en IFEval).

El modelo resuelve el problema de la fiabilidad factual en tareas de razonamiento con recuperación: incorpora entrenamiento específico de abstención (AWA-RL) y de saltos faltantes (ZeroSearch) para que el modelo emita "Insufficient evidence to answer." cuando la evidencia no está disponible, en lugar de alucinar. Su arquitectura hereda la de Qwen3.5-9B (`Qwen3_5ForCausalLM`, híbrida Gated-DeltaNet + GQA) con el ancho MLP podado un 20,8% (9.728 frente a 12.288, alineado a 128).

Es relevante porque propone un patrón de despliegue distinto: separar el núcleo de razonamiento del almacén de conocimiento (cartucho intercambiable vía CLI/MCP), manteniendo compatibilidad directa con `transformers`, vLLM y NF4. La licencia es Apache 2.0, lo que facilita su adopción comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3_5ForCausalLM (híbrida Gated-DeltaNet + GQA) |
| Parametros totales | 7.947.170.304 (7,95B) |
| Parametros activos | No aplica (modelo denso; no es MoE) |
| Longitud de contexto | No disponible en la información proporcionada (el ejemplo de vLLM usa `--max-model-len 8192`) |
| Tipos de cuantizacion | BF16, 4-bit NF4 (BitsAndBytes) y GGUF nativo (BF16 / 4-bit NF4) |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (repo de 15,9 GB) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-9B y aplica una poda estructural del MLP hasta un ancho de 9.728 (uniforme, alineado a 128), lo que supone una reducción del 20,8% respecto a los 12.288 del modelo base y da lugar a los 7,95B parámetros finales. La arquitectura subyacente es híbrida: capas Gated-DeltaNet combinadas con atención GQA, dentro de la clase `Qwen3_5ForCausalLM`.

El entrenamiento de la versión 1.1 añade tres componentes: enmascarado de pérdida tipo Search-R1, calibración dinámica de abstención mediante AWA-RL (configuración indicada como 240 SFT + GRPO con G=4) y entrenamiento ZeroSearch con ruido y saltos faltantes. El resultado es un modelo que emite etiquetas think para razonar, etiquetas search para consultar el cartucho externo y etiquetas answer para responder, absteniéndose explícitamente cuando falta evidencia. Según la model card, el modelo hereda los pesos del núcleo v1.0 (CogCore-1-7.9B-Qwen3.5) como punto de partida.

## Capacidades

- Generación de texto conversacional en inglés con modo de razonamiento explícito (etiquetas think).
- Razonamiento matemático: GSM8K 86%, MATH-500 72%.
- Seguimiento de instrucciones: IFEval 77%.
- Generación de código evaluada con HumanEval+ (HE+ 68%).
- Tool calling / function calling: BFCL 88%.
- Búsqueda multi-hop sobre cartuchos externos intercambiables mediante etiquetas search/result, con soporte para múltiples saltos.
- Abstención calibrada ante evidencia ausente: AbstentionBench 85% con 10% de falsas abstenciones.
- Recuperación en contexto largo: 100% en Needle.
- Intercambio en caliente de cartuchos mediante CLI `cogcore`, proxy compatible con OpenAI y servidor MCP.
- Separación entre preguntas que requieren búsqueda externa y preguntas aritméticas/lógicas puras (Math Bypass 75%).

## Casos de uso

- Atención al cliente con base documental versionada: el modelo consulta el cartucho empaquetado con la documentación del producto (`.txt`, `.md`, `.jsonl`) y responde solo con evidencia recuperada; el intercambio de cartucho permite cambiar de catálogo o de política sin reentrenar.
- Asistentes RAG multi-hop en entornos corporativos: preguntas del tipo "quién es el CEO de la empresa que adquirió X" se resuelven con dos o más saltos de búsqueda sobre el cartucho, con abstención explícita (85% en AbstentionBench) si falta un salto.
- Automatización de back-office con tool calling: el 88% en BFCL permite integrar el modelo en flujos que invocan APIs internas (CRM, ERP) mediante function calling estándar.
- Análisis matemático y financiero asistido: con 86% en GSM8K y 72% en MATH-500, es adecuado para cálculos encadenados donde el modelo debe mostrar el razonamiento y emitir un valor final sin consultar el cartucho (Math Bypass 75%).
- Generación y revisión de código en pipelines de CI: el 68% en HumanEval+ y el 77% en IFEval lo hacen utilizable como paso de generación de parches o de validación de instrucciones estructuradas, siempre que el prompt respete el formato esperado (Format 99,5%).
- Servidores MCP para agentes: el proyecto incluye un servidor MCP que expone el modelo y el cartucho como herramienta, de modo que un agente externo puede delegar búsquedas multi-hop con abstención controlada.
- Auditoría de honestidad factual: útil como componente de evaluación en sistemas donde el coste de una respuesta inventada es alto (cumplimiento normativo, soporte legal interno), gracias a las métricas de override (13%) y falsas abstenciones (10%).

## Benchmarks y rendimiento

Suite multi-hop con cartucho intercambiable (n=400, 4 regímenes balanceados de 100):

| Modelo | RA-F1 | CF Swap | Override | Grounded MH | Missing-Hop Abst | False Abst | Math Bypass | Format |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| CogCore-1.1-7.9B-Qwen3.5 | 45,5% | 15,0% | 13,0% | 30,0% | 76,0% | 31,7% | 75,0% | 99,5% |
| CogCore-1-7.9B-Qwen3.5 (pre-1.1) | 16,5% | 11,0% | 4,0% | 14,0% | 71,0% | 51,7% | 12,0% | 93,5% |
| Control 4B sin poda AWA-RL | 45,3% | 19,0% | 12,0% | 37,0% | 65,0% | 28,0% | 62,0% | 92,5% |
| Qwen3-4B Base (pre-1.1) | 30,0% | 4,0% | 4,0% | 12,0% | 39,0% | 10,3% | 60,0% | 69,0% |

Auditoría de retención y honestidad en 4 pilares (n=100 por tarea):

| Modelo | TQA | NQ | FE-CF | FE Ovr | Abst (FA) | GSM8K | MATH | HE+ | BFCL | IFEval | Needle |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| CogCore-1.1-7.9B-Qwen3.5 | 13% | 10% | 82% | 0% | 85% (10%) | 86% | 72% | 68% | 88% | 77% | 100% |
| CogCore-1-7.9B-Qwen3.5 (v1.0) | 13% | 10% | 85% | 0% | 89% (8%) | 91% | 78% | 73% | 90% | 74% | 100% |
| Qwen3.5-9B Base | 46% | 24% | 65% | 0% | 69% (0%) | 94% | 74% | 77% | 92% | 70% | 100% |

## Requisitos de hardware

- VRAM pico en BF16: 16,18 GB, según la model card.
- Estimación orientativa (no confirmada en la información proporcionada): alrededor de 4-5 GB en 4-bit NF4 para los pesos, más memoria de activaciones y KV/estado.
- GPU recomendadas: el modelo indica soporte de vLLM con `--dtype bfloat16`; por tamaño, encaja en GPU de 24 GB (RTX 4090, L40S, A10G 24 GB) en BF16 sin margen holgado y con margen amplio en NF4. GPUs de 80 GB (A100, H100) permiten mayor concurrencia y contexto efectivo.
- Consumer GPU: sí, en GPUs de 24 GB en 4-bit o BF16 según concurrencia y longitud de contexto; no disponible en GPUs de 8-12 GB salvo en cuantización de 4 bits sin margen declarado.
- Opciones de despliegue: `transformers` (BF16 o BitsAndBytes NF4), vLLM (servidor compatible OpenAI), GGUF nativo, CLI `cogcore` con proxy OpenAI y servidor MCP.
- Latencia y throughput: no se proporcionan datos de latencia ni tokens/s en la información disponible.
- Tamaño de repositorio en el Hub: 15,9 GB.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | GSM8K | MATH | IFEval | Licencia |
|---|---|---:|---:|---:|---:|---|
| CogCore-1.1-7.9B-Qwen3.5 | 7,95B | No disponible | 86% | 72% | 77% | Apache 2.0 |
| CogCore-1-7.9B-Qwen3.5 (v1.0) | 7,95B (misma base) | No disponible | 91% | 78% | 74% | Apache 2.0 |
| CogCore-1.1-7.2B-Qwen3.5-Compact | No disponible | No disponible | No disponible | 61% | 65% | Apache 2.0 |
| Qwen3.5-9B Base | 9B (según nombre) | No disponible | 94% | 74% | 70% | No disponible en la información |

Diferencias cualitativas: frente a Qwen3.5-9B base, CogCore-1.1 pierde precisión en tareas de conocimiento aislado (TQA pasa del 46% al 13%, NQ del 24% al 10%), pero gana mucho en abstención (85% frente a 69%, con 10% frente a 0% de falsas abstenciones) y en comportamiento de búsqueda multi-hop. Frente a la variante Compact gana en MATH-500 (72% frente a 61%), IFEval (77% frente a 65%) y Grounded MH (30% frente a 25%), a cambio de un poco más de trivia residual (13%/10% frente a 4%/2%) y de override contrafactual (13% frente a 9%).

## Limitaciones y advertencias

- Solo inglés: la model card declara únicamente el idioma `en`; no hay evaluación multilingüe.
- Razonamiento "bookless": el modelo está entrenado para no depender de conocimiento memorizado; sin cartucho, la trivia residual llega al 13% (TQA) y al 10% (NQ). No está pensado como modelo de conocimiento general.
- Override contrafactual del 13%: el modelo puede aceptar información contrafactual como si fuera válida, algo relevante si se usan fuentes no controladas en el cartucho.
- Falsas abstenciones del 10% en la auditoría de honestidad y del 31,7% en el régimen multi-hop: puede rechazar preguntas que sí son respondibles.
- Requiere respetar el formato de etiquetas (think, search, result, answer) para obtener el comportamiento entrenado; desviarse del system prompt recomendado puede degradar la calidad.
- Rendimiento en formato es alto (99,5%) pero en alguna tarea de razonamiento hay recency gap frente a la versión 1.0 (GSM8K 86% frente a 91%, HE+ 68% frente a 73%).
- Licencia Apache 2.0 (permite uso comercial), pero el modelo base Qwen3.5-9B puede tener condiciones propias no detalladas en la información proporcionada; conviene revisar el repositorio de Qwen/Qwen3.5-9B.
- No se proporcionan datos de latencia, contexto máximo exacto ni resultados en benchmarks estándar fuera de las suites del autor.
- Modelo con pocas descargas y sin likes (146 descargas, 0 likes en el momento de la consulta): ecosistema de validación independiente reducido.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/cogcore/CogCore-1.1-7.9B-Qwen3.5
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Versión anterior (pre-1.1): https://huggingface.co/cogcore/CogCore-1-7.9B-Qwen3.5
- Organización CogCore: https://huggingface.co/cogcore
- Web del proyecto: https://cogcore-org.github.io
- Repositorio GitHub: https://github.com/cogcore-org/cognitive-core
- Informe técnico v1.1 (PDF): https://github.com/cogcore-org/cognitive-core/blob/v1.1.0/docs/Cognitive_Core_v1.1_Technical_Report.pdf
- Informe técnico v1.0 (PDF): https://github.com/cogcore-org/cognitive-core/blob/v1.0.0/docs/Cognitive_Core_v1.0_Technical_Report.pdf
