# HagridEFF/Qwen3.8-27B-abliterated-W4A16

## Resumen

Qwen3.8-27B-abliterated-W4A16 es una versión cuantizada a 4 bits de los pesos del modelo huihui-ai/Huihui-Qwen3.8-27B-abliterated, una variante "abliterada" (sin la dirección de rechazo en las activaciones) del Qwen3.8-27B. Lo publica el usuario HagridEFF y está pensado para servirse en producción con vLLM sobre una única GPU de 40 GB de VRAM, ya que los pesos pasan de unos 55,6 GB en BF16 a aproximadamente 19,5 GB. La cuantización se ha realizado con AutoRound 0.14.2 en esquema W4A16 (pesos de 4 bits, activaciones de 16 bits) y se exporta en formato compressed-tensors.

El modelo base es un transformer híbrido de 64 capas: 48 capas con atención lineal de tipo gated delta net (memoria constante) y 16 con atención clásica, con hidden size de 5.120, GQA 24/4 y una cabeza MTP (multi-token prediction). Aunque la etiqueta del repositorio indica 27B, el recuento real de parámetros en safetensors es de 6.260.690.960, dato que conviene tener en cuenta al planificar el despliegue.

Su relevancia actual es doble: por un lado, demuestra un flujo de cuantización W4A16 lista para vLLM sin flag de cuantización explícita (detección automática con núcleos Marlin); por otro, ofrece un modelo sin filtros de rechazo con contexto servido de 65.536 tokens (262.144 nativos) y soporte de tool calling compatible con OpenAI. La licencia es Apache-2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido Qwen3.8: 64 capas (48 gated delta net + 16 atención clásica), hidden 5.120, GQA 24/4, cabeza MTP |
| Parametros totales | 6.260.690.960 (según safetensors); la model card lo denomina "27B" |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 65.536 tokens servidos; 262.144 nativos |
| Tipos de cuantizacion | W4A16 (pesos 4 bits, activaciones 16 bits), grupo 128, AutoRound 0.14.2; capas selectivas en BF16 |
| Idiomas soportados | Francés e inglés declarados; multilingüe por herencia del modelo Qwen |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors en formato compressed-tensors (pack-quantized), compatible con vLLM |

## Arquitectura y entrenamiento

La arquitectura es la del Qwen3.8-27B: un transformer híbrido en el que la mayoría de capas (48 de 64) emplean atención lineal gated delta net con memoria constante, mientras que las 16 restantes usan atención clásica. El hidden size es 5.120, con GQA de 24 cabezas de query y 4 de key/value, y una cabeza MTP para decodificación multi-token. Esta variante abliterada elimina la dirección de rechazo de las activaciones conservando las capacidades del modelo original, según declara el autor.

La cuantización se aplicó con AutoRound 0.14.2 en esquema W4A16, grupo de 128, 200 iteraciones sobre 384 muestras de 2.048 tokens extraídas del dataset público NeelNanda/pile-10k; no se usaron datos de clientes. Se mantienen en BF16 el torreón de visión (model.visual, desactivado en servicio), linear_attention.in_proj_a, linear_attention.in_proj_b, la cabeza MTP (mtp.*), los embeddings y las normalizaciones; las proyecciones de atención, los expertos MLP y las cabezas de salida se cuantizan a 4 bits. El export se realizó con llm_compressor en formato compressed-tensors, de modo que vLLM detecta la cuantización automáticamente sin pasar --quantization. No se documentan en la información disponible detalles sobre el dataset de preentrenamiento original, el volumen de tokens ni las etapas de RLHF/DPO del modelo base.

## Capacidades

- Generación de texto conversacional y multilingüe (francés e inglés declarados, con herencia multilingüe de Qwen).
- Razonamiento con modo "thinking" opcional, desactivado por defecto en la configuración de servicio recomendada; se activa con enable_thinking en el chat template.
- Tool calling compatible con OpenAI mediante el parseador qwen3_coder y el reasoning parser qwen3.
- Capacidad de agente y razonamiento multi-paso, apoyada en el soporte de herramientas y en el contexto largo.
- Generación de código (la model card cita una sonda funcional de código Python superada) y salida estructurada en JSON.
- Comprensión de contexto largo: supera una prueba de aguja en 51.000 tokens según el autor.
- Sin filtros de rechazo: tasa de refusión del 0 % en una suite de 12 prompts legítimos (comportamiento esperado de un modelo abliterado).
- El torreón de visión existe en los pesos pero está desactivado en servicio; las salidas son solo de texto.

## Casos de uso

- Asistencia conversacional multi-turno: con 65.536 tokens de contexto servido puede mantener hilos largos de conversación sin perder el hilo, adecuado para atención al cliente o soporte técnico donde el historial crece.
- Agentes con tool calling en producción: el parseador qwen3_coder y el endpoint compatible con OpenAI permiten integrarlo en orquestadores de agentes que ya hablan el protocolo de OpenAI, con function calling nativo.
- Generación de código en pipelines de CI/CD: la sonda de código Python superada y el modo thinking opcional permiten usarlo para revisión de parches, generación de tests o explicación de errores, activando el razonamiento solo cuando aporta.
- Procesamiento de documentos largos: con 65.536 tokens puede resumir contratos, informes o expedientes completos en una sola pasada, útil en entornos jurídicos o administrativos.
- Investigación sobre alineación y robustez: al ser un modelo abliterado con tasa de rechazo del 0 %, sirve para estudiar comportamientos sin filtros, medir sesgos y comparar con la versión censurada del mismo modelo base.
- Despliegue en una sola GPU de 40 GB: el tamaño de ~19,5 GB en W4A16 permite servirlo con vLLM en una A100 40 GB con concurrencia de hasta 256 secuencias, lo que encaja en entornos con presupuesto de hardware limitado.
- Generación de contenido en francés e inglés: los idiomas declarados y la sonda de calidad en francés lo hacen apto para redacción y traducción en esos dos idiomas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. El autor sí reporta métricas de servicio y sondas funcionales:

| Metrica | Valor |
|---|---|
| Tasa de rechazo (12 prompts legítimos) | 0 % |
| Sondas funcionales | 6/6 (instrucción exacta, JSON, código Python, calidad en francés, tool calling, aguja en 51.000 tokens) |
| Débito agregado vía API con proxy, c=8 | 299 tok/s (TTFT p50 1,21 s; latencia p50 3,37 s) |
| Débito agregado vía API con proxy, c=16 | 470 tok/s (TTFT p50 1,94 s; latencia p50 4,34 s) |
| Débito agregado vía API con proxy, c=32 | 618 tok/s (TTFT p50 3,15 s; latencia p50 6,68 s) |
| Débito directo al servidor, c=8 / c=16 / c=32 | 371 / 579 / 789 tok/s |
| Perfil chat largo (2.000 entrada / 512 salida), c=16 | 694 tok/s |

Las mediciones se realizaron con vLLM v0.32.0 sobre A100 40 GB, contexto 65.536 y perfil de chat corto (200 tokens de entrada / 128 de salida) salvo donde se indica.

## Requisitos de hardware

- VRAM estimada: ~19,5 GB de pesos en W4A16; con caché KV y margen de servicio, una GPU de 40 GB es el objetivo declarado (gpu-memory-utilization 0,92).
- GPU recomendadas: A100 40 GB (probado por el autor, SXM4 en las pruebas directas); H100 y L40S son opciones razonables por capacidad, aunque no se han validado en la información disponible.
- GPU de consumo: no se confirma que quepa en RTX 4090 (24 GB) con contexto completo de 65.536; el tamaño de pesos deja poco margen para caché KV, por lo que requeriría reducir max-model-len.
- Opciones de despliegue: vLLM v0.32.0 (probado, imagen CUDA 13); el formato compressed-tensors es específico de vLLM, por lo que llama.cpp, Ollama o TGI no están soportados en esta variante.
- Latencia y throughput: 299-618 tok/s agregados vía API con proxy según concurrencia (c=8 a c=32); hasta 789 tok/s en llamada directa a c=32; TTFT p50 entre 1,21 s y 3,15 s.
- Flags relevantes de servicio: --language-model-only, --enable-prefix-caching, --mamba-ssm-cache-dtype bfloat16, --prefix-match-unit 16, --max-num-seqs 256.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Notas |
|---|---|---|---|---|---|
| HagridEFF/Qwen3.8-27B-abliterated-W4A16 | 6,26 B reales (etiqueta 27B) | 65.536 servido / 262.144 nativo | W4A16, compressed-tensors | Apache-2.0 | Sin filtros de rechazo; solo vLLM |
| huihui-ai/Huihui-Qwen3.8-27B-abliterated (base) | No disponible | 262.144 nativo | BF16 (~55,6 GB) | Apache-2.0 | Misma arquitectura sin cuantizar; requiere más VRAM |
| Qwen3.8-27B original | No disponible | 262.144 nativo | BF16 | Apache-2.0 (según herencia) | Con filtros de rechazo; referencia de calidad |
| Otras variantes abliteradas de Qwen | No disponible | No disponible | Diversas | Apache-2.0 | No se dispone de datos comparativos en la información proporcionada |

No se dispone de benchmarks estandarizados que permitan comparar el rendimiento de este checkpoint con alternativas de la misma categoría; la comparación se limita a parámetros, contexto, licencia y formato.

## Limitaciones y advertencias

- Modelo no censurado: responde sin filtros de rechazo, lo que implica riesgo de generar contenido sensible, ofensivo o potencialmente dañino; se recomienda control humano en aplicaciones sensibles.
- Riesgo de alucinación inherente a los modelos de lenguaje; no hay datos publicados sobre tasas de alucinación en esta variante.
- Sesgos conocidos del modelo base y del proceso de abliteración, que puede alterar el comportamiento en dominios sensibles sin que se hayan documentado evaluaciones específicas.
- Idiomas declarados limitados a francés e inglés; el soporte multilingüe adicional es herencia del modelo Qwen y no está validado en esta ficha.
- Contexto servido reducido a 65.536 tokens frente a los 262.144 nativos, por limitación de VRAM en una tarjeta de 40 GB.
- Formato compressed-tensors específico de vLLM: no es portable a llama.cpp, Ollama ni TGI sin reconversión.
- La etiqueta "27B" no coincide con el recuento real de parámetros en safetensors (6,26 B); conviene verificar el dimensionamiento de hardware con el dato real.
- El torreón de visión está presente en los pesos pero desactivado; no se debe esperar capacidad multimodal en servicio.
- Aunque la licencia es Apache-2.0, el uso comercial de un modelo abliterado conlleva responsabilidad legal y reputacional sobre el contenido generado; la model card exige no realizar usos ilegales.
- El modelo se sirve en producción mediante la API Effrenus según el autor; no se detallan garantías de soporte ni SLA para despliegues propios.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/HagridEFF/Qwen3.8-27B-abliterated-W4A16
- Modelo base: https://huggingface.co/huihui-ai/Huihui-Qwen3.8-27B-abliterated
- AutoRound: https://github.com/intel/auto-round
- Dataset de calibración: https://huggingface.co/datasets/NeelNanda/pile-10k
- API Effrenus: https://effrenus.com/en
- vLLM: https://github.com/vllm-project/vllm
