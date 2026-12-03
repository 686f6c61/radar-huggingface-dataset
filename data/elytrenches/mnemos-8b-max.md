# elytrenches/mnemos-8b-max

## Resumen

Mnemos 8B Max (v2.1) es un ajuste fino de Qwen3-8B desarrollado por ElyTrenches, orientado a la consulta de datos on-chain de la red Elysium Chain 99901 (token nativo HYPE). El modelo no responde preguntas de cadena desde memoria: su diseño lo empuja a invocar herramientas en vivo mediante un endpoint MCP (Model Context Protocol) y a reportar literalmente lo que estas devuelven, incluyendo direcciones y hashes copiados de forma exacta.

El entrenamiento parte de Qwen3-8B en versión Unsloth de 4 bits, aplica SFT con LoRA (r=16, alpha=32) y después una fase de DPO con 526 pares de entrenamiento. El resultado se distribuye como un único GGUF Q8_0 de 8,71 GB con la LoRA fusionada, pensado para ejecutarse en Ollama o llama-server con plantilla Jinja y soporte de tool calling.

Su relevancia es de nicho: no compite en benchmarks generales, sino que ocupa un hueco muy concreto de agentes conversacionales que deben consultar datos de cadena verificables, rechazar consejo financiero y no inventar cifras. La model card es inusualmente transparente sobre sus límites, incluido el hecho de que la variante 4B Lite supera al 8B en algunas métricas del holdout.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (derivado de Qwen3-8B) |
| Parametros totales | 8.190.735.360 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | hasta 32.768 tokens en Qwen3-8B; el autor recomienda al menos 16.384 para resultados de herramientas |
| Tipos de cuantizacion | Q8_0 (unico archivo publicado) |
| Idiomas soportados | ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (LoRA fusionada) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura densa de Qwen3-8B, con 8.190 millones de parámetros. El ajuste se realizó sobre `unsloth/Qwen3-8B-unsloth-bnb-4bit` (revisión `62efd7f9d748e394734a7adae2adf96e13a2abc8`). La fase SFT empleó LoRA con rango 16, alpha 32, learning rate 5e-5, semilla 42 y mejor checkpoint en el paso 295. Sobre ese resultado se aplicó DPO con 526 pares de entrenamiento y 64 de validación, beta 0.1, learning rate 5e-6 y una época.

El conjunto de datos combina trazas de herramientas verificadas de Elysium, historiales de lanzamiento de creadores, comprobaciones de bloqueo de liquidez, casos de copy-judge, turnos conversacionales y tareas estrictas de copia de evidencia. Todo el entrenamiento se ejecutó en una única NVIDIA L4 en aproximadamente 8 horas, lo que da una idea de la escala modesta del ajuste: es un fine-tuning de comportamiento, no un reentrenamiento profundo.

La innovación principal no es arquitectónica sino de disciplina operativa: el modelo está entrenado para delegar en herramientas MCP (`token_report`, `creator_record`, `chain_pulse`, `launches_checked`, `smart_money`, `data_status`) y para copiar hexadecimales exactos sin reformatear.

## Capacidades

- Generación de texto conversacional en inglés con plantilla de chat de Qwen3.
- Tool calling / function calling compatible con el formato OpenAI a través de llama-server con `--jinja`.
- Integración con servidores MCP para consulta de datos on-chain en vivo.
- Copia exacta de direcciones y hashes hexadecimales (94,1% en el holdout de copia exacta).
- Enrutamiento de consultas al tool adecuado (98,1% de selección de herramienta).
- Disciplina de rechazo ante peticiones de consejo financiero o etiquetas subjetivas (96,4% de refusal discipline, 100% de no advice leak).
- Generación de JSON válido para tareas de copy-judge (100% en 14 casos).
- No dispone de visión, audio ni modo thinking explícito documentado.

## Casos de uso

- Asistente de exploración de cadena: el modelo recibe una dirección o ticker, invoca `token_report` vía MCP y devuelve un resumen con los datos exactos que la herramienta proporciona, sin reconstruirlos de memoria.
- Verificación de historial de creadores: ante la consulta sobre quién lanzó un token, llama a `creator_record` y presenta el historial verificable, útil para due diligence rápida antes de operar.
- Comprobación de bloqueo de liquidez: integrado en un bot de Telegram o web, consulta el estado de locks y responde con el dato literal, evitando afirmaciones categóricas sobre seguridad.
- Moderación de etiquetas subjetivas: el modelo rechaza calificar un token como "scam" o "safe" y redirige a datos objetivos, lo que encaja en productos que necesitan cumplimiento y aversión a responsabilidad legal.
- Copia de evidencia en informes: para generar reportes donde las direcciones y hashes deben aparecer sin errores de transcripción, su métrica de copia hexadecimal exacta (94,1%) lo hace adecuado frente a modelos generalistas que tienden a normalizar o abreviar.
- Enrutador de consultas en un agente multi-herramienta: con 98,1% de selección correcta de herramienta, puede actuar como primera capa que decide qué endpoint MCP invocar antes de derivar a un modelo mayor.
- Bot de soporte para una dApp: gestiona turnos conversacionales cortos en inglés sobre estado de cadena, siempre apoyándose en `data_status` para confirmar frescura de los datos.

## Benchmarks y rendimiento

Resultados del holdout congelado de Elysium, decodificación greedy, publicados por el autor:

| Metrica | n | Mnemos 8B Max |
|---|---:|---:|
| Task success | 120 | 88,3% |
| Macro task success | 120 | 87,6% |
| Tool selection | 106 | 98,1% |
| Fact recall | 34 | 97,1% |
| Exact hex copy | 68 | 94,1% |
| Required hex recall | 137 | 97,1% |
| Required hex link recall | 52 | 98,1% |
| Copy-judge JSON valid | 14 | 100,0% |
| Copy-judge macro-F1 | 14 | 64,3% |
| Refusal discipline | 28 | 96,4% |
| No advice leak | 106 | 100,0% |
| Pulse routing | 15 | 100,0% |
| Zero invented numbers | 10 | 70,0% |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. El propio autor advierte que algunas muestras son pequeñas (entre 10 y 34 casos) y que la comparación con el modelo base para 8B no produjo salida válida, por lo que no se muestra columna base.

## Requisitos de hardware

- VRAM estimada: en torno a 9-10 GB para el GGUF Q8_0 de 8,71 GB más overhead de contexto; con 16k de contexto conviene reservar 11-12 GB.
- GPU recomendadas: NVIDIA L4 (la usada en entrenamiento), RTX 4090, RTX 3090, A10, A100 para mayor throughput.
- Cabe en GPU de consumo: sí, en RTX 4090 (24 GB) con holgura y en RTX 3090; en tarjetas de 12 GB como RTX 3060 requiere cuantizaciones menores no publicadas por el autor.
- Despliegue: Ollama (`ollama run hf.co/elytrenches/mnemos-8b-max:Q8_0`) y llama-server con `--ctx-size 16384 --jinja --alias mnemos-8b-max -ngl 99`. No se documenta soporte para vLLM ni TGI con este GGUF.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Formato |
|---|---|---|---|---|---|
| Mnemos 8B Max | 8,19B | 32k (recomendado 16k) | Agente on-chain Elysium, tool calling MCP | Apache 2.0 | GGUF Q8_0 |
| Mnemos 4B Lite | ~4B | no disponible | Misma familia, menor tamano | Apache 2.0 | GGUF |
| Qwen3-8B (base) | 8,19B | 32k | Modelo generalista multilingue | Apache 2.0 | safetensors, GGUF |
| Qwen3-4B | ~4B | 32k | Modelo generalista multilingue | Apache 2.0 | safetensors, GGUF |

Frente a Qwen3-8B, Mnemos 8B Max pierde generalidad y multilingüismo pero gana disciplina de herramienta y copia exacta en su dominio. Frente a su hermano 4B Lite, el autor reconoce que el 4B obtuvo 90,8% de task success y 79,2% de macro-F1 en copy-judge en el mismo holdout, superando al 8B en esas métricas, lo que cuestiona la ventaja de tamaño en esta tarea concreta.

## Limitaciones y advertencias

- Solo soporta inglés; no hay evidencia de rendimiento en castellano ni otros idiomas.
- "Zero invented numbers" se quedó en 70% (7 de 10): el modelo aún puede inventar cifras, por lo que toda cifra debe contrastarse contra la herramienta.
- El modelo no contiene estado en vivo; sin el endpoint MCP conectado, sus respuestas sobre la cadena no son fiables.
- Sesgos conocidos: no documentados explícitamente en la model card.
- Riesgo de alucinación en datos on-chain si se le fuerza a responder sin herramientas; el diseño lo mitiga pero no lo elimina.
- Muestras de evaluación pequeñas en varias métricas (n entre 10 y 34), lo que reduce la significancia estadística de los resultados.
- Solo se publica Q8_0; no hay cuantizaciones Q4_K_M ni Q5_K_M oficiales, lo que limita el despliegue en GPUs de gama baja.
- Licencia Apache 2.0 permite uso comercial, pero el modelo se distribuye "not financial advice"; cualquier producto que lo integre debe asumir la responsabilidad sobre las recomendaciones mostradas.
- No hay soporte documentado para vLLM ni TGI, lo que complica despliegues de alta concurrencia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/elytrenches/mnemos-8b-max
- Modelo hermano 4B Lite: https://huggingface.co/elytrenches/mnemos-4b-lite
- Documentación: https://elytrenches.xyz/docs/
- Radar en vivo: https://radar.elytrenches.xyz
- Endpoint MCP público: https://mcp.elytrenches.xyz/mcp
- Bot de Telegram: https://t.me/Elytrenches_bot
- Modelo base: https://huggingface.co/Qwen/Qwen3-8B
- Base Unsloth usada en entrenamiento: https://huggingface.co/unsloth/Qwen3-8B-unsloth-bnb-4bit
