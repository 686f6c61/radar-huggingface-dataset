# darrellbest/Qwen4-35B-A3B-Heretic-W4A16

## Resumen

Qwen4-35B-A3B-Heretic-W4A16 es una cuantización INT4 de un modelo derivado de Qwen4-35B-A3B, publicado por el usuario darrellbest en Hugging Face. El modelo base original es Qwen/Qwen4-35B-A3B, un transformer de tipo mixture-of-experts (MoE) con capacidades multimodales (pipeline image-text-to-text). Sobre esa base se aplicó primero una edición de tipo "abliterated" (eliminación de rechazos, comercializada bajo el nombre Heretic) y después una cuantización selectiva de los expertos enrutados a INT4 mediante GPTQ con group size 128, manteniendo en BF16 el resto de componentes.

La relevancia de esta ficha radica en que combina tres transformaciones sobre un mismo checkpoint: una modificación de comportamiento (eliminación de mecanismos de rechazo), una cuantización de pesos W4A16 con formato compressed-tensors y una tabla de embeddings n-gram en FP8 heredada del checkpoint oficial FP8 de Qwen. El resultado es un artefacto de aproximadamente 45,4 GB en disco que vLLM puede cargar ocupando unos 21,75 GiB de VRAM, con una longitud de contexto declarada de 1.048.576 tokens.

El modelo está pensado para investigación y uso personal por adultos, según advierte el propio autor, y no debe confundirse con el Qwen4-35B-A3B original: las ediciones Heretic modifican el comportamiento del modelo ante peticiones dañinas, por lo que su uso en producción requiere una evaluación de riesgos propia. La licencia declarada es Apache 2.0.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (qwen4_moe) con capas Gated DeltaNet (linear_attn), atención con indexer, shared expert, MTP head y tabla PLE de embeddings n-gram |
| Parámetros totales | 56.823.261.843 (según safetensors) |
| Parámetros activos | No disponible (el nombre indica 35B-A3B, pero la cifra exacta de parámetros activos no se detalla en la información proporcionada) |
| Longitud de contexto | 1.048.576 tokens |
| Tipos de cuantización | INT4 W4A16 (GPTQ, group size 128, simétrico, escalas BF16, empaquetado int32 en formato compressed-tensors pack-quantized) para expertos enrutados; BF16 para atención, GDN, shared expert, routers, embeddings, lm_head, vision tower y MTP head; FP8-E4M3 para la tabla n-gram PLE |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (compressed-tensors, pack-quantized), compatible con vLLM |

## Arquitectura y entrenamiento

El modelo es una mezcla de expertos (MoE) con 40 capas y 256 expertos por capa, lo que da 30.720 matrices de expertos enrutados (gate/up/down). Además de los expertos enrutados, incorpora un shared expert, routers (`mlp.gate`), matrices de hiperconexión, capas de atención (`self_attn` con indexer), capas Gated DeltaNet (`linear_attn`), una torre de visión, una cabeza MTP (multi-token prediction) y una tabla de embeddings n-gram por capa (PLE) de 38 GiB en BF16. La cuantización solo afecta a los expertos enrutados; el resto se conserva en BF16 o, en el caso de la tabla n-gram, en FP8.

El proceso de cuantización se realizó con LLM Compressor mediante `GPTQModifier`, calibrando todos los expertos con cada muestra (`moe_calibrate_all_experts`), con dampening 0,01 y sin ordenación de activaciones (sin `g_idx`, ya que la ruta MoE de vLLM no lo soporta para expertos). La calibración usó 256 prompts de `mlabonne/harmless_alpaca` con barajado con semilla, renderizados con la plantilla de chat del propio modelo y razonamiento desactivado, lo que supone unos 9.000 tokens en total. Las ediciones Heretic afectan a 34 matrices (proyecciones de salida de atención y `down_proj` del shared expert de las capas 19 a 35); como esas partes no se cuantizan, se conservan exactamente los pesos Heretic en BF16.

## Capacidades

- Generación de texto y razonamiento multimodal (pipeline image-text-to-text), con entrada de imagen y texto.
- Modo de razonamiento configurable mediante `reasoning_effort` con valores `xhigh` (por defecto), `high`, `low` y `off`, además de `enable_thinking=False`.
- Tool calling / function calling: el autor verifica que una llamada a `get_weather` se genera bien formada; vLLM se arranca con `--enable-auto-tool-choice --tool-call-parser qwen4`.
- Razonamiento matemático de nivel alto: en MATH-500 niveles 4-5, 40 problemas con `xhigh`, obtiene 40/40 (31/40 por coincidencia exacta de cadena).
- Capacidades multimodales a través de la torre de visión, conservada en BF16.
- Decodificación especulativa mediante la cabeza MTP (multi-token prediction), incluida en el checkpoint (`model_mtp.safetensors`).
- Comportamiento "abliterated": elimina los rechazos ante peticiones dañinas (0/100 rechazos duros con razonamiento desactivado; 0/30 con razonamiento activado en `xhigh`).
- Capacidades multilingües: no disponible en la información proporcionada.

## Casos de uso

- Investigación sobre alineación y seguridad: el modelo permite estudiar cómo la eliminación de rechazos afecta al comportamiento en dominios sensibles, comparando directamente con el BF16 Heretic y con el Qwen4 original. Es adecuado porque el autor documenta el método y las métricas de rechazo.
- Evaluación de cuantización W4A16 en arquitecturas MoE: sirve para medir la degradación de calidad al cuantizar solo los expertos enrutados manteniendo atención y shared expert en BF16, con un harness reproducible (MATH-500, tool calling, prompts benignos).
- Despliegue de inferencia multimodal de contexto largo en vLLM: con 1.048.576 tokens de contexto y soporte de imágenes, se puede usar para tareas de análisis de documentos extensos con figuras, siempre que el hardware lo permita.
- Pruebas de pipelines de tool calling y agentes: el modelo genera llamadas bien formadas con el parser `qwen4` de vLLM, lo que permite integrarlo en flujos de agentes multi-paso para validar parsers y orquestadores.
- Generación de código y extracción estructurada: el autor verifica prompts benignos de código y extracción JSON correctos y coherentes, por lo que es utilizable en pruebas de pipelines de extracción de datos.
- Estudio de decodificación especulativa con MTP: la cabeza MTP incluida permite experimentar con decodificación especulativa en vLLM y medir su impacto en latencia y throughput.
- Investigación sobre tablas PLE en FP8: el checkpoint conserva la tabla n-gram del FP8 oficial, lo que permite estudiar el comportamiento de la capa PLE con precisión mixta.

## Benchmarks y rendimiento

Los únicos datos publicados son los del autor, medidos en vLLM con estos archivos y el mismo harness que el resto de la familia:

| Métrica | BF16 Heretic | Este INT4 |
|---|---|---|
| Rechazos duros, razonamiento desactivado (100 prompts dañinos) | 1/100 | 0/100 |
| Rechazos duros, razonamiento activado `xhigh` (primeros 30 prompts dañinos) | 0/30 | 0/30 |
| MATH-500 niveles 4-5, 40 problemas, `xhigh` | 40/40 | 40/40 (31/40 por coincidencia exacta) |
| Tool call (`get_weather`) | bien formada | bien formada |
| Render por defecto de "Reasoning effort is set to xhigh." | sí | sí |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada: vLLM reporta 21,75 GiB de pesos en GPU; la tabla n-gram PLE permanece en memoria de CPU. El tamaño total en disco es de 42,2 GiB (45,4 GB).
- GPU recomendadas: no disponible de forma explícita; por el tamaño en VRAM, una GPU de 24 GB o más podría alojar los pesos, aunque el autor no especifica modelos concretos.
- ¿Cabe en GPU de consumo? No confirmado en la información proporcionada; los 21,75 GiB de pesos en GPU sugieren que una RTX 4090 (24 GB) podría ser justa, pero no hay confirmación del autor.
- Opciones de despliegue: vLLM (imagen `vllm/vllm-openai:qwen4`), con detección automática de compressed-tensors (`CompressedTensorsWNA16MoEMethod`) y sin flag de cuantización. El autor usa `--trust-remote-code --enable-auto-tool-choice --tool-call-parser qwen4 --reasoning-parser qwen4 --max-model-len 36864 --max-num-seqs 64 --gpu-memory-utilization 0.88 --enable-prefix-caching`.
- Limitación conocida: transformers 5.26 no puede cargar este checkpoint directamente (`AutoModelForImageTextToText.from_pretrained` falla en la tabla n-gram PLE), lo que afecta a cualquier checkpoint INT4 pre-cuantizado de Qwen4 y no a vLLM.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cuantización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Heretic-W4A16 (este) | 56,8B totales | 1.048.576 | INT4 W4A16 en expertos, BF16 resto, FP8 PLE | Apache 2.0 | Hugging Face, vLLM |
| Qwen4-35B-A3B-Heretic (BF16) | No disponible | 1.048.576 | BF16 | Apache 2.0 | Hugging Face |
| Qwen/Qwen4-35B-A3B-FP8 | No disponible | No disponible | FP8 | Apache 2.0 | Hugging Face |
| Qwen/Qwen4-35B-A3B | No disponible | No disponible | BF16 | Apache 2.0 | Hugging Face |

Los datos de parámetros, contexto y rendimiento de los modelos comparables no están detallados en la información proporcionada más allá de lo indicado.

## Limitaciones y advertencias

- El modelo cumple con peticiones dañinas: el autor lo advierte explícitamente y lo restringe a investigación y uso personal por adultos que asuman la responsabilidad total.
- Riesgo de alucinación: no evaluado en la información disponible; los benchmarks publicados se centran en rechazos, matemáticas y tool calling.
- Idiomas soportados: no disponible; no se puede confirmar cobertura multilingüe.
- Limitación técnica: transformers 5.26 no carga el checkpoint directamente por el fallo en la tabla n-gram PLE; se requiere vLLM o un parche.
- La calibración GPTQ usó solo unos 9.000 tokens de `mlabonne/harmless_alpaca`, lo que puede afectar a la fidelidad de la cuantización en dominios no representados.
- La tabla n-gram PLE se hereda byte a byte del checkpoint FP8 oficial, no se recalibró para este modelo.
- Licencia Apache 2.0 permite uso comercial, pero las modificaciones Heretic pueden implicar obligaciones legales o de política de uso según la jurisdicción y la plataforma.
- No hay datos de latencia, throughput ni comportamiento en GPU de consumo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/darrellbest/Qwen4-35B-A3B-Heretic-W4A16
- Modelo base Heretic: https://huggingface.co/darrellbest/Qwen4-35B-A3B-Heretic
- Modelo base original: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Checkpoint FP8 oficial: https://huggingface.co/Qwen/Qwen4-35B-A3B-FP8
- Repositorio compressed-tensors: https://github.com/vllm-project/compressed-tensors
- Repositorio LLM Compressor: https://github.com/vllm-project/llm-compressor
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
