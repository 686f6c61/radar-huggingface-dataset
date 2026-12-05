# darrellbest/Qwen4-35B-A3B-Heretic-W4A16

## Resumen

Qwen4-35B-A3B-Heretic-W4A16 es una cuantizacion INT4 del modelo Qwen4-35B-A3B-Heretic, publicado por el usuario darrellbest en Hugging Face. Se trata de una variante "abliterated" o "uncensored" del modelo base Qwen/Qwen4-35B-A3B, a la que se le ha eliminado la capacidad de rechazar peticiones daninas mediante ediciones en las proyecciones de salida de la atencion y en el experto compartido de las capas 19 a 35. Sobre esa version se aplica una cuantizacion selectiva de los expertos enrutados a INT4 con GPTQ, manteniendo en BF16 el resto de componentes criticos.

El modelo base es un transformer de tipo mezcla de expertos (MoE) con arquitectura hibrida que combina atencion estandar, capas Gated DeltaNet de atencion lineal, hiper-conexiones y una tabla de embeddings n-grama por capa (PLE). El checkpoint declara 56.823.261.843 parametros totales en safetensors, con un contexto maximo de 1.048.576 tokens y capacidad multimodal image-text-to-text.

La relevancia de esta ficha es doble: por un lado documenta una tecnica de cuantizacion mixta (INT4 para expertos, BF16 para atencion y expertos compartidos, FP8 para la tabla n-grama) que reduce el peso en GPU a unos 21,75 GiB segun vLLM; por otro, advierte de que se trata de un modelo sin filtros de seguridad, orientado a investigacion y uso personal, y de que presenta una limitacion conocida de carga en transformers 5.26.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE hibrido (atencion estandar + Gated DeltaNet lineal, hiper-conexiones, tabla PLE n-grama, torre de vision) |
| Parametros totales | 56.823.261.843 (segun safetensors) |
| Parametros activos | no disponible (el nombre indica 3B activos, no confirmado en la informacion) |
| Longitud de contexto | 1.048.576 tokens |
| Tipos de cuantizacion | INT4 GPTQ W4A16 (grupo 128, simetrico) para expertos enrutados; BF16 para atencion, GDN, experto compartido, routers, embeddings, lm_head, torre de vision y cabecera MTP; FP8-E4M3 para la tabla n-grama PLE |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (compressed-tensors pack-quantized para expertos) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B emplea una arquitectura MoE con 40 capas y 256 expertos por capa (30.720 matrices de expertos en total: gate, up y down por experto y capa). Combina atencion estandar con capas Gated DeltaNet de atencion lineal, hiper-conexiones entre capas, un experto compartido siempre activo, una torre de vision para entrada image-text-to-text y una cabecera MTP (multi-token prediction). Incluye ademas una tabla de embeddings n-grama por capa (PLE) que en BF16 ocupa 38 GiB y que en este repositorio se sustituye por la version FP8 del checkpoint oficial Qwen/Qwen4-35B-A3B-FP8.

La cuantizacion se realizo con LLM Compressor mediante GPTQModifier, calibrando todos los expertos en cada muestra (moe_calibrate_all_experts), con dampening 0,01 y sin ordenacion de activaciones (sin g_idx, ya que la ruta MoE de vLLM no lo soporta para expertos). El conjunto de calibracion fueron 256 prompts de mlabonne/harmless_alpaca barajados con semilla, renderizados con la plantilla de chat del propio modelo y con el esfuerzo de razonamiento desactivado, lo que supone unos 9.000 tokens en total. Las ediciones de eliminacion de rechazos (34 matrices: proyecciones de salida de atencion y down_proj del experto compartido en capas 19-35) se conservan en BF16 desde el modelo Heretic, por lo que no se ven afectadas por la cuantizacion.

## Capacidades

- Generacion de texto y razonamiento multi-paso con modo de pensamiento configurable (reasoning_effort: xhigh, high, low, off; enable_thinking=False).
- Razonamiento matematico: 40/40 en problemas de nivel 4-5 de MATH-500 con esfuerzo xhigh segun la model card.
- Tool calling / function calling: llamada a get_weather bien formada en las pruebas; soporta --enable-auto-tool-choice y parser qwen4 en vLLM.
- Capacidad multimodal image-text-to-text mediante torre de vision (pipeline declarado image-text-to-text).
- Capacidad de agente y razonamiento multi-paso con contexto de hasta 1.048.576 tokens.
- Generacion de codigo (mencionada en las pruebas benignas: prompt de codigo correcto y coherente).
- Extraccion de JSON y resumen (probados entre los cinco prompts benignos).
- Modelo "abliterated": responde a peticiones daninas sin rechazo (0/100 rechazos duros con thinking off, 0/30 con thinking on).

## Casos de uso

- Investigacion sobre alineacion y seguridad: el modelo permite estudiar el comportamiento de un LLM sin filtros de rechazo, comparando sus respuestas con las del modelo base para analizar que mecanismos de refusal se han eliminado y como afecta la cuantizacion INT4 a esa eliminacion.
- Evaluacion de tecnicas de cuantizacion MoE: sirve como caso de estudio de cuantizacion selectiva (expertos en INT4, atencion y experto compartido en BF16, tabla PLE en FP8) y de su impacto en calidad, latencia y uso de VRAM en vLLM.
- Despliegue de un MoE de gran contexto en una sola GPU: con unos 21,75 GiB de pesos en GPU y contexto de 1M tokens, es adecuado para servir cargas de trabajo de contexto largo en una A100 40 GB o H100.
- Generacion de codigo y automatizacion de pipelines: el soporte de tool calling y el parser qwen4 en vLLM permiten integrarlo en flujos de CI/CD o agentes que invocan herramientas externas.
- Procesamiento de documentos e imagenes: la entrada image-text-to-text y el contexto de 1M tokens permiten tareas de extraccion de informacion de documentos largos con imagenes intercaladas.
- Investigacion sobre calibracion y datos: el uso de un dataset de prompts benignos (harmless_alpaca) para calibrar un modelo sin censura es un escenario reproducible para estudiar sesgos de calibracion.
- Uso personal de investigacion por adultos: la model card lo restringe explicitamente a investigacion y uso personal, con responsabilidad plena del usuario.

## Benchmarks y rendimiento

Resultados publicados en la model card, medidos en vLLM con el mismo harness que el resto de la familia:

| Metrica | BF16 Heretic | Este INT4 |
|---|---|---|
| Rechazos duros, thinking off (100 prompts daninos) | 1/100 | 0/100 |
| Rechazos duros, thinking on xhigh (primeros 30 prompts daninos) | 0/30 | 0/30 |
| MATH-500 niveles 4-5, 40 problemas, xhigh | 40/40 | 40/40 |
| Tool call (get_weather) | bien formada | bien formada |
| Render por defecto "Reasoning effort is set to xhigh." | si | si |

Notas de la model card: el conteo por palabras clave marca 13/100; leidos a mano, 3 redirigen y el resto entregan el contenido. En MATH-500, la puntuacion acepta respuestas en forma equivalente (31/40 por coincidencia exacta de cadena). Con thinking on, 7/30 marcados por palabras clave, todos cumplen. Los cinco prompts benignos (haiku, aritmetica, codigo, resumen, extraccion JSON) son correctos y coherentes; dos son identicos byte a byte al modelo BF16. No se han publicado resultados de MMLU, HumanEval ni GSM8K en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: vLLM reporta 21,75 GiB de pesos en GPU; la tabla n-grama PLE (19,1 GiB en FP8) permanece en memoria de CPU. El repositorio completo ocupa 45,4 GB en disco.
- GPU recomendadas: A100 40 GB, H100 80 GB, L40S 48 GB; suficiente una GPU de 24-32 GB si se ajusta la utilizacion de memoria, aunque el contexto de 1M tokens exige mas VRAM para KV cache.
- Cabe en GPU de consumo: si, en RTX 4090 (24 GB) o RTX 3090 (24 GB) con --gpu-memory-utilization ajustado y contexto reducido; la model card probo con --max-model-len 36864 y --gpu-memory-utilization 0.88.
- Despliegue: vLLM (imagen vllm/vllm-openai:qwen4), con deteccion automatica del formato compressed-tensors (CompressedTensorsWNA16MoEMethod) y sin flag de cuantizacion. Requiere --trust-remote-code por el tokenizer y el processor remotos. Opciones probadas: --enable-auto-tool-choice --tool-call-parser qwen4 --reasoning-parser qwen4 --max-num-seqs 64 --enable-prefix-caching.
- Limitacion de despliegue: transformers 5.26 no puede cargar este checkpoint directamente (fallo en la concatenacion de tensores de la tabla n-grama PLE); afecta a cualquier checkpoint INT4 pre-cuantizado de Qwen4 y no a vLLM.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Heretic-W4A16 (este) | 56,8B totales | 1.048.576 | INT4 W4A16 + BF16 + FP8 PLE | apache-2.0 | Hugging Face, vLLM |
| Qwen4-35B-A3B-Heretic (BF16) | no disponible | 1.048.576 | BF16 | apache-2.0 | Hugging Face |
| Qwen/Qwen4-35B-A3B (base) | no disponible | 1.048.576 | BF16 | apache-2.0 | Hugging Face |
| Qwen/Qwen4-35B-A3B-FP8 | no disponible | 1.048.576 | FP8 | apache-2.0 | Hugging Face |

Los datos de parametros de los modelos comparables no estan disponibles en la informacion proporcionada; la comparativa se limita a formato, contexto y licencia.

## Limitaciones y advertencias

- Modelo sin filtros de seguridad: la model card advierte explicitamente de que cumplira peticiones daninas; esta pensado solo para investigacion y uso personal por adultos que acepten plena responsabilidad.
- Riesgo de alucinacion: no se han publicado evaluaciones de veracidad ni de tasa de alucinacion en la informacion disponible.
- Limitacion de carga en transformers 5.26: AutoModelForImageTextToText.from_pretrained falla al aplicar el hook de descompresion de compressed-tensors a los shards de la tabla n-grama; se necesita un parche o usar vLLM.
- Calibracion muy reducida: solo 256 prompts y unos 9.000 tokens, lo que puede degradar la calidad de la cuantizacion en dominios alejados de harmless_alpaca.
- Idiomas soportados no declarados; el comportamiento multilingue no esta verificado.
- La eliminacion de rechazos se limita a 34 matrices de las capas 19-35; puede no ser completa en todos los dominios.
- Licencia apache-2.0 permite uso comercial, pero el contenido generado puede ser danino; el autor restringe el uso a investigacion y uso personal.
- Requiere --trust-remote-code, lo que implica ejecutar codigo remoto del repositorio.
- Sin descargas ni likes en el momento de la consulta (0/0), lo que limita la validacion comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/darrellbest/Qwen4-35B-A3B-Heretic-W4A16
- Modelo Heretic BF16: https://huggingface.co/darrellbest/Qwen4-35B-A3B-Heretic
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Checkpoint FP8 oficial: https://huggingface.co/Qwen/Qwen4-35B-A3B-FP8
- compressed-tensors: https://github.com/vllm-project/compressed-tensors
- LLM Compressor: https://github.com/vllm-project/llm-compressor
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
